"""The agent as a portfolio, with its sell discipline (pre-registered 2026-12-20, docs/agent-memory.md).

At the first close after each fully graded gate date, research-ready companies within the v1 limit get min(1/n, 20%)
each and the rest sits in XBI (all XBI when none qualify), held to the next graded date.
  P0 equal weight, held (the earlier agent portfolio); P1 the 20% cap; P2 = P1 + sell after the close is above the limit
  for 5 trading days in a row; P3 = P2 + sell at the next close after a new 10-K/10-Q shows under 12 months of cash or
  falling revenue. A sold position moves to XBI until the next rebalance.
Compared with the 13F clone portfolios (fund_13f_clone), description only.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/portfolio_exit_backtest.py
"""
from __future__ import annotations

import bisect
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import exit_rule_backtest as er  # noqa: E402
import fund_13f_clone as fc  # noqa: E402
import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402
import gate_price_backtest as gp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/portfolio-exit-backtest.json"
REPORT = ROOT / "outputs/portfolio-exit-backtest.md"
START, SPLIT, CAP = "2019-07-01", "2024-04-01", 0.20


def graded_dates() -> list[str]:
    out = []
    for d in gb.DATES:
        if gb.snapshot_path(d).exists():
            cs = gb.load_snapshot(d)["companies"]
            if cs and all((c.get("gates") or {}).get("decision") not in (None, "incomplete") for c in cs):
                out.append(d)
    return out


def run(plan: list[tuple[str, list[dict]]], prices: fc.Prices, calendar: list[str], cap: bool, h1: bool, h2: bool) -> dict[str, float]:
    """plan: [(rebalance day, [{ticker, limitPrice, risk: [days]}])]. Returns NAV by day."""
    nav, out = 1.0, {}
    for i, (day, picks) in enumerate(plan):
        end = plan[i + 1][0] if i + 1 < len(plan) else calendar[-1]
        live = [p for p in picks if prices.at(p["ticker"], day, 7)]
        w = (min(1 / len(live), CAP) if cap else 1 / len(live)) if live else 0.0
        units = {p["ticker"]: nav * w / prices.at(p["ticker"], day) for p in live}
        xbi_units = (nav - nav * w * len(live)) / prices.at("XBI", day)
        above = {t: 0 for t in units}
        lo, hi = bisect.bisect_left(calendar, day), bisect.bisect_right(calendar, end)
        for d in calendar[lo + 1:hi]:
            for p in live:
                t = p["ticker"]
                if t not in units:
                    continue
                px = prices.at(t, d)
                sell = False
                if h2 and any(r < d for r in p["risk"]):
                    sell = True
                if h1 and p.get("limitPrice"):
                    above[t] = above[t] + 1 if px > p["limitPrice"] else 0
                    sell = sell or above[t] >= er.ABOVE_DAYS
                if sell:
                    xbi_units += units.pop(t) * px / prices.at("XBI", d)
            nav = sum(u * prices.at(t, d) for t, u in units.items()) + xbi_units * prices.at("XBI", d)
            out[d] = nav
    return out


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    picks = [r for r in json.loads(gp.STATE.read_text(encoding="utf-8"))["picks"]
             if r.get("group") == "research-ready" and r.get("status") == "ok" and r.get("inRange")]
    dates = graded_dates()
    cik_of = {c["ticker"]: c.get("cik") for d in dates for c in gb.load_snapshot(d)["companies"]}
    raw = fh.prices(sorted({r["ticker"] for r in picks}))
    xbi = raw["XBI"]
    calendar = sorted(d for d in xbi if d >= "2018-01-01")
    prices = fc.Prices(raw)
    plan = []
    for i, d in enumerate(dates):
        k = bisect.bisect_right(calendar, d)
        if k >= len(calendar):
            continue
        day = calendar[k]
        nxt = calendar[min(bisect.bisect_right(calendar, dates[i + 1]), len(calendar) - 1)] if i + 1 < len(dates) else calendar[-1]
        rows = []
        for r in (r for r in picks if r["visible"] == d):
            entry = prices.at(r["ticker"], day, 7)
            if not entry:
                continue
            facts = gp.facts_for(r["ticker"], cik_of.get(r["ticker"]), agent)
            risk = [f for f in er.filing_dates(facts, d, nxt) if er.distressed(facts, f)]
            lp = entry * r["upperEquity"] / r["marketCap"] if r.get("upperEquity") and r.get("marketCap") else None
            rows.append({"ticker": r["ticker"], "limitPrice": lp, "risk": risk})
        plan.append((day, rows))
    first = bisect.bisect_right(calendar, START)
    before = [p for p in plan if p[0] <= calendar[first]]
    plan = [(calendar[first], before[-1][1] if before else [])] + [p for p in plan if p[0] > calendar[first]]
    versions = {"P0 equal weight, held": (False, False, False), "P1 20% cap": (True, False, False),
                "P2 cap + sell above the limit": (True, True, False), "P3 cap + both sell rules": (True, True, True)}
    table, navs = [], {}
    for name, (cap, h1, h2) in versions.items():
        navs[name] = run(plan, prices, calendar, cap, h1, h2)
        early = {d: v for d, v in navs[name].items() if d < SPLIT}
        late = {d: v for d, v in navs[name].items() if d >= SPLIT}
        table.append({"name": name, "kind": "agent", **fc.metrics(navs[name], xbi),
                      "early": fc.metrics(early, xbi), "late": fc.metrics(late, xbi)})
    clone = json.loads((ROOT / "state/fund-13f-clone.json").read_text(encoding="utf-8"))
    others = [r for r in clone["table"] if r["kind"] in ("fund", "composite")]
    league = sorted(table + others, key=lambda r: -(r.get("excessCagr") or -9))
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "dates": dates, "agent": table, "league": [{k: r.get(k) for k in ("name", "kind", "cagr", "excessCagr", "maxDrawdown", "from")} for r in league],
               "holdings": [{"day": d, "tickers": [p["ticker"] for p in ps]} for d, ps in plan],
               # Weekly curves (Fridays and the last day) for charts.
               "curves": {name: {d: round(v, 4) for d, v in nav.items() if datetime.fromisoformat(d).weekday() == 4 or d == max(nav)}
                          for name, nav in {**navs, "XBI": {d: xbi[d] / xbi[min(navs[next(iter(navs))])] for d in navs[next(iter(navs))]}}.items()}}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    # Only 2019-07 to 2024-03 is printed; the later period waits for the six 2024-2025 dates.
    print(json.dumps({r["name"]: {k: r["early"].get(k) for k in ("cagr", "xbiCagr", "excessCagr", "maxDrawdown")} for r in table}))


def render(p: dict) -> str:
    pct = lambda x: "—" if x is None else f"{x:+.1%}"
    lines = ["# Agent 组合：加上卖出纪律", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", f"已完整打分的时点：{len(p['dates'])} 个。", "",
             "| 版本 | 年化 | 相对 XBI | 最大回撤 | 2019-07 至 2024-03 相对 XBI | 2024-04 以后相对 XBI |", "|---|---:|---:|---:|---:|---:|"]
    for r in p["agent"]:
        lines.append(f"| {r['name']} | {pct(r.get('cagr'))} | {pct(r.get('excessCagr'))} | {pct(r.get('maxDrawdown'))} | "
                     f"{pct(r['early'].get('excessCagr'))} | {pct(r['late'].get('excessCagr'))} |")
    lines += ["", "## 和照抄基金 13F 的组合放在一起（按相对 XBI 年化排序，起点不同，只作描述）", "",
              "| 排名 | 组合 | 年化 | 相对 XBI | 最大回撤 |", "|---:|---|---:|---:|---:|"]
    for i, r in enumerate(p["league"], 1):
        lines.append(f"| {i} | {r['name']} | {pct(r.get('cagr'))} | {pct(r.get('excessCagr'))} | {pct(r.get('maxDrawdown'))} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
