"""Sell discipline replayed on the agent's historical buys (pre-registered 2026-12-20, docs/agent-memory.md).

Every research-ready pick within the v1 limit in the gate backtest is held for up to 120 trading days from the first close
after its date. After a sale the money sits in XBI, so the excess is the excess up to the sale.
  H1 (existing rule): sell after the close is above the limit for 5 trading days in a row (limit price = entry close x
     limit equity / market value), as a ticket that turns to "wait" is held at most 5 suggestion days.
  H2 (risk sale): sell at the next close after a new 10-K/10-Q (XBRL filed date) shows cash runway under 12 months or
     falling revenue, the distress_watch definitions (the going-concern text is not checked here).
  H3: H1 and H2 together. Main test: H3 vs buy-and-hold, paired sign-flip permutation; old dates and the six 2024-2025
  dates reported apart.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/exit_rule_backtest.py
"""
from __future__ import annotations

import json
import os
import random
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402
import gate_price_backtest as gp  # noqa: E402
import price_filter_backtest as pf  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/exit-rule-backtest.json"
REPORT = ROOT / "outputs/exit-rule-backtest.md"
HORIZON, ABOVE_DAYS = 120, 5
CLEAN6 = gp.CLEAN6


def filing_dates(facts: dict, start: str, end: str) -> list[str]:
    out = set()
    for tag in facts.get("facts", {}).get("us-gaap", {}).values():
        for rows in tag.get("units", {}).values():
            for x in rows:
                if x.get("form") in ("10-Q", "10-K", "10-Q/A", "10-K/A") and start < x.get("filed", "") <= end:
                    out.add(x["filed"])
    return sorted(out)


def distressed(facts: dict, as_of: str) -> bool:
    nd = gp.net_debt_v3(facts, as_of)
    rw = pf.runway_months(facts, as_of, nd)
    basis = gp.revenue_basis(facts, as_of)
    return (rw is not None and rw < pf.RUNWAY_MONTHS) or bool(basis and basis.get("start") is not None and basis["start"] < 0)


def replay(series: dict, xbi: dict, visible: str, limit_price: float | None, risk_days: list[str], use_h1: bool, use_h2: bool) -> dict | None:
    days = [d for d in sorted(series) if d > visible and d in xbi]
    if len(days) < HORIZON + 1:
        return None
    window = days[:HORIZON + 1]
    entry = window[0]
    above, exit_day, why = 0, window[-1], "held"
    risk = sorted(risk_days)
    for d in window[1:]:
        if use_h2 and risk and risk[0] < d:
            exit_day, why = d, "risk"
            break
        if use_h1 and limit_price:
            above = above + 1 if series[d] > limit_price else 0
            if above >= ABOVE_DAYS:
                exit_day, why = d, "above limit"
                break
    excess = series[exit_day] / series[entry] - 1 - (xbi[exit_day] / xbi[entry] - 1)
    return {"excess": round(excess, 4), "exit": exit_day, "why": why, "sessions": window.index(exit_day)}


def paired_p(a: list[float], b: list[float], shuffles: int = 5000, seed: int = 11) -> float | None:
    diffs = [x - y for x, y in zip(a, b)]
    if len(diffs) < 3:
        return None
    obs = abs(statistics.mean(diffs))
    rng = random.Random(seed)
    hits = sum(1 for _ in range(shuffles) if abs(statistics.mean([d if rng.random() < 0.5 else -d for d in diffs])) >= obs - 1e-12)
    return (hits + 1) / (shuffles + 1)


def summary(vals: list[float]) -> dict:
    return {"n": len(vals), "median": round(statistics.median(vals), 4) if vals else None,
            "hit": round(sum(v > 0 for v in vals) / len(vals), 3) if vals else None}


def main() -> None:
    import backtest_ledger as bl  # noqa: F401  (ledger reads this file)

    agent = os.getenv("SEC_USER_AGENT", "")
    picks = [r for r in json.loads(gp.STATE.read_text(encoding="utf-8"))["picks"]
             if r.get("group") == "research-ready" and r.get("status") == "ok" and r.get("inRange")]
    cik_of = {c["ticker"]: c.get("cik") for d in gb.DATES if gb.snapshot_path(d).exists() for c in gb.load_snapshot(d)["companies"]}
    prices = fh.prices(sorted({r["ticker"] for r in picks}))
    xbi = prices.get("XBI", {})
    rows = []
    for r in picks:
        series = prices.get(r["ticker"]) or {}
        days = [d for d in sorted(series) if d > r["visible"]]
        if not series or not days:
            continue
        limit_price = series[days[0]] * r["upperEquity"] / r["marketCap"] if r.get("upperEquity") and r.get("marketCap") else None
        facts = gp.facts_for(r["ticker"], cik_of.get(r["ticker"]), agent)
        end = days[min(len(days), HORIZON + 1) - 1]
        risk = [f for f in filing_dates(facts, r["visible"], end) if distressed(facts, f)]
        out = {k: replay(series, xbi, r["visible"], limit_price, risk, h1, h2)
               for k, h1, h2 in (("hold", False, False), ("H1", True, False), ("H2", False, True), ("H3", True, True))}
        if not out["hold"]:
            continue
        rows.append({"visible": r["visible"], "ticker": r["ticker"], "clean": r["visible"] in CLEAN6, **out})
    groups = {}
    for name, keep in (("old dates", lambda x: not x["clean"]), ("2024-2025 six dates", lambda x: x["clean"]), ("all", lambda x: True)):
        sub = [x for x in rows if keep(x)]
        groups[name] = {k: summary([x[k]["excess"] for x in sub]) for k in ("hold", "H1", "H2", "H3")}
        groups[name]["pH3"] = paired_p([x["H3"]["excess"] for x in sub], [x["hold"]["excess"] for x in sub])
        groups[name]["pH2"] = paired_p([x["H2"]["excess"] for x in sub], [x["hold"]["excess"] for x in sub])
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "groups": groups, "rows": rows,
               "test": {"old": {"n": groups["old dates"]["hold"]["n"], "p": groups["old dates"]["pH3"],
                                "H3": groups["old dates"]["H3"]["median"], "hold": groups["old dates"]["hold"]["median"]},
                        "clean": {"n": groups["2024-2025 six dates"]["hold"]["n"], "p": groups["2024-2025 six dates"]["pH3"],
                                  "H3": groups["2024-2025 six dates"]["H3"]["median"], "hold": groups["2024-2025 six dates"]["hold"]["median"]}}}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    # Only the old dates are printed; the six 2024-2025 dates are read once their grading is complete.
    v = groups["old dates"]
    print(json.dumps({"old dates": {h: (v[h]["n"], v[h]["median"]) for h in ("hold", "H1", "H2", "H3")} | {"pH3": v["pH3"], "pH2": v["pH2"]}}))


def render(p: dict) -> str:
    pct = lambda x: "—" if x is None else f"{x:+.1%}"
    fmt = lambda x: "—" if x is None else f"{x:.3f}"
    lines = ["# 卖出纪律回放", "", f"生成时间：{p['generatedAt']}", "", p["method"], "",
             "| 时点 | 买入持有 | H1 高于限价 5 日卖出 | H2 濒危卖出 | H3 两者 | p（H3 vs 持有） | p（H2 vs 持有） |", "|---|---:|---:|---:|---:|---:|---:|"]
    for name, g in p["groups"].items():
        cell = lambda k: f"{pct(g[k]['median'])}（{g[k]['n']}）"
        lines.append(f"| {name} | {cell('hold')} | {cell('H1')} | {cell('H2')} | {cell('H3')} | {fmt(g['pH3'])} | {fmt(g['pH2'])} |")
    lines += ["", "## 每次选股", "", "| 时点 | 公司 | 买入持有 | H3 | H3 卖出原因 | 持有天数 |", "|---|---|---:|---:|---|---:|"]
    for x in sorted(p["rows"], key=lambda x: (x["visible"], x["ticker"])):
        lines.append(f"| {x['visible']} | {x['ticker']} | {pct(x['hold']['excess'])} | {pct(x['H3']['excess'])} | {x['H3']['why']} | {x['H3']['sessions']} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
