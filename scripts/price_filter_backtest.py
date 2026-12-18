"""Buy-layer filters on top of the historical limit price (pre-registered 2026-12-18, docs/agent-memory.md).

Every company screened on every gate-backtest date (graded or not) gets the historical limit from gate_price_backtest.
Those within the limit then pass three filters; any one turns "within the limit" into "review", not a buy:
  A. distress: a 10-K/10-Q filed in the 12 months before the date with a sentence holding both "substantial doubt" and
     "going concern" (SEC full-text search, then the sentence checked in the document); or cash and short-term investments
     cover less than 12 months of the latest operating cash outflow; or revenue falling (lower of quarter and fiscal-year
     growth below 0); or a market value under 30% of the limit.
  B. falling: the close under its 200-day average and 126-trading-day return at least 30 points behind XBI.
  C. high-risk departure: a CEO/CFO/president departure scored 3 or more (departure backtest) in the 180 days before.
Tests: filtered in-range vs same-window fund new positions (all dates; ledger), the six dates not graded yet as a clean
test, kept vs filtered out, and research-ready within the limit after the filters.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/price_filter_backtest.py
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import agent_vs_funds as avf  # noqa: E402
import beneficiary_mapper as mapper  # noqa: E402
import fund_13f_history as fh  # noqa: E402
import gate_backtest as gb  # noqa: E402
import gate_price_backtest as gp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/price-filter-backtest.json"
REPORT = ROOT / "outputs/price-filter-backtest.md"
GC_CACHE = ROOT / "state/gate-backtest/going-concern.json"
CLEAN = ("2024-03-31", "2024-09-30", "2024-12-31", "2025-03-31", "2025-09-30", "2025-12-31")
OCF = ("NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations")
RUNWAY_MONTHS, DEEP_GAP, LAG_XBI = 12, -0.70, -0.30


def runway_months(facts: dict, as_of: str, nd: dict | None) -> float | None:
    """Months of cash at the latest operating outflow; None when cash flow is positive or unknown."""
    rows = [x for x in gp._known(facts, OCF, as_of) if x.get("start")]
    if not rows or not nd:
        return None
    end = max(x["end"] for x in rows)
    latest = max((x for x in rows if x["end"] == end), key=lambda x: (gp._days(x["start"], x["end"]), x["filed"]))
    months = gp._days(latest["start"], latest["end"]) / 30.44
    if months < 2 or latest["val"] >= 0:
        return None
    return (nd["cash"] + nd["shortTerm"]) / (-latest["val"] / months)


def sentence_hit(text: str) -> bool:
    for s in re.split(r"(?<=[.;])\s+", text):
        low = s.lower()
        if "substantial doubt" in low and "going concern" in low:
            return True
    return False


def going_concern(cik: str, as_of: str, agent: str, cache: dict) -> bool | None:
    key = f"{cik}|{as_of}"
    if key in cache:
        return cache[key]
    start = (date.fromisoformat(as_of) - timedelta(days=365)).isoformat()
    q = urllib.parse.urlencode({"q": '"substantial doubt" "going concern"', "dateRange": "custom", "startdt": start,
                                "enddt": as_of, "forms": "10-K,10-Q", "ciks": f"{int(cik):010d}"})
    try:
        hits = mapper.http_json(f"{mapper.EFTS}?{q}", agent).get("hits", {}).get("hits", [])
        found = False
        for h in hits[:3]:
            adsh, _, name = h["_id"].partition(":")
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{adsh.replace('-', '')}/{name}"
            raw = mapper.http_text(url, agent, timeout=60)
            text = re.sub(r"\s+", " ", html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw)))
            time.sleep(0.2)
            if sentence_hit(text):
                found = True
                break
    except Exception:
        return None
    cache[key] = found
    time.sleep(0.2)
    return found


def momentum(series: dict[str, float], xbi: dict[str, float], as_of: str) -> dict | None:
    days = sorted(d for d in series if d <= as_of)
    if len(days) < 200 or gp._days(days[-1], as_of) > 7:
        return None
    last = series[days[-1]]
    ma = sum(series[d] for d in days[-200:]) / 200
    then = days[-127]
    xd = sorted(d for d in xbi if d <= as_of)
    xthen = max((d for d in xd if d <= then), default=None)
    if not xd or not xthen:
        return None
    rel = (last / series[then] - 1) - (xbi[xd[-1]] / xbi[xthen] - 1)
    return {"belowMa200": last < ma, "rel126": round(rel, 4), "falling": last < ma and rel <= LAG_XBI}


def departures(rows: list[dict], ticker: str, as_of: str) -> bool:
    lo = (date.fromisoformat(as_of) - timedelta(days=180)).isoformat()
    return any(r["ticker"] == ticker and lo <= r["filed"] <= as_of and r.get("score", 0) >= 3 for r in rows)


def flags(row: dict, facts: dict, gc: bool | None, mom: dict | None, dep: bool, as_of: str) -> list[str]:
    out = []
    basis = gp.revenue_basis(facts, as_of)
    nd = gp.net_debt(facts, as_of)
    if gc:
        out.append("going concern")
    rw = runway_months(facts, as_of, nd)
    if rw is not None and rw < RUNWAY_MONTHS:
        out.append("runway < 12 months")
    if basis and basis.get("start") is not None and basis["start"] < 0:
        out.append("revenue falling")
    if row.get("gap") is not None and row["gap"] <= DEEP_GAP:
        out.append("far below limit")
    if mom and mom["falling"]:
        out.append("falling vs XBI")
    if dep:
        out.append("high-risk departure")
    return out


def main() -> None:
    import backtest_ledger as bl

    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    snaps = [gb.load_snapshot(d) for d in gb.DATES if gb.snapshot_path(d).exists()]
    picks_in = [(s["as_of"], c) for s in snaps for c in s["companies"]]
    tickers = sorted({c["ticker"] for _, c in picks_in})
    px = gp.closes_with_splits(tickers)
    multiples = json.loads((ROOT / "state/exit-multiple-history.json").read_text(encoding="utf-8"))["years"]
    adj = fh.prices(tickers)
    xbi = adj.get("XBI", {})
    dep_rows = json.loads((ROOT / "state/departure-backtest/results.json").read_text(encoding="utf-8"))["rows"]
    cache = json.loads(GC_CACHE.read_text(encoding="utf-8")) if GC_CACHE.exists() else {}
    facts, picks = {}, []
    for as_of, c in picks_in:
        t = c["ticker"]
        if t not in facts:
            facts[t] = gp.facts_for(t, c.get("cik"), agent)
        c2 = {**c, "gates": {"decision": (c.get("gates") or {}).get("decision") or "ungraded"}}
        row = gp.evaluate_pick(c2, as_of, facts[t], px.get(t), gp.peer_multiple(multiples, as_of))
        if row.get("status") == "ok" and row.get("inRange"):
            gc = going_concern(str(c["cik"]), as_of, agent, cache) if c.get("cik") else None
            mom = momentum(adj.get(t, {}), xbi, as_of)
            row["flags"] = flags(row, facts[t], gc, mom, departures(dep_rows, t, as_of), as_of)
            row["goingConcernChecked"] = gc is not None
        picks.append(row)
    GC_CACHE.write_text(json.dumps(cache, indent=1), encoding="utf-8")
    avf.score(picks, adj)
    funds = json.loads(fh.STATE.read_text(encoding="utf-8"))["events"]
    avf.score(funds, adj)
    ok = [r for r in picks if r.get("status") == "ok"]
    inr = [r for r in ok if r["inRange"]]
    kept = [r for r in inr if not r["flags"]]
    dropped = [r for r in inr if r["flags"]]
    window = avf.same_window(ok, funds)
    clean = lambda rows: [r for r in rows if r["visible"] in CLEAN]
    win_clean = avf.same_window(clean(ok), funds)
    rr = lambda rows: [r for r in rows if r["group"] == "research-ready"]
    groups = {"kept (in range, no flag)": kept, "filtered out": dropped, "all in range": inr,
              "above the limit": [r for r in ok if not r["inRange"]], "research-ready, kept": rr(kept),
              "research-ready, filtered out": rr(dropped), "same-window fund new positions": window}
    clean_groups = {"kept (in range, no flag)": clean(kept), "filtered out": clean(dropped), "all in range": clean(inr),
                    "above the limit": [r for r in clean(ok) if not r["inRange"]], "same-window fund new positions": win_clean}
    by_flag = {}
    for f in ("going concern", "runway < 12 months", "revenue falling", "far below limit", "falling vs XBI", "high-risk departure"):
        by_flag[f] = avf.summary([r for r in dropped if f in r["flags"]])
    v = fh.values
    tests = {"primary": {"p": bl.permutation_p(v(kept), v(window)), "kept": v(kept), "funds": v(window)},
             "clean": {"p": bl.permutation_p(v(clean(kept)), v(win_clean)), "kept": v(clean(kept)), "funds": v(win_clean)},
             "keptVsDropped": {"p": bl.permutation_p(v(kept), v(dropped))}}
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "groups": {k: avf.summary(g) for k, g in groups.items()}, "year": {k: avf.summary(g, 252) for k, g in groups.items()},
               "clean": {k: avf.summary(g) for k, g in clean_groups.items()}, "byFlag": by_flag, "tests": tests,
               "coverage": {"companyDates": len(picks), "ok": len(ok), "inRange": len(inr),
                            "goingConcernUnchecked": sum(1 for r in inr if not r.get("goingConcernChecked"))},
               "dropped": [{k: r.get(k) for k in ("visible", "ticker", "group", "gap", "flags")} | {"excess120": ((r.get("outcomes") or {}).get("120") or {}).get("excess")}
                           for r in sorted(dropped, key=lambda r: (r["visible"], r["ticker"]))],
               "kept": [{k: r.get(k) for k in ("visible", "ticker", "group", "gap")} | {"excess120": ((r.get("outcomes") or {}).get("120") or {}).get("excess")}
                        for r in sorted(kept, key=lambda r: (r["visible"], r["ticker"]))]}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({"groups": {k: [g["n"], g["median"]] for k, g in payload["groups"].items()},
                      "clean": {k: [g["n"], g["median"]] for k, g in payload["clean"].items()},
                      "tests": {k: t["p"] for k, t in tests.items()}, "coverage": payload["coverage"]}))


def render(p: dict) -> str:
    pct = lambda x: "—" if x is None else f"{x:+.1%}"
    row = lambda k, g: f"| {k} | {g['n']} | {g.get('companies', '—')} | {pct(g['median'])} | {'—' if g.get('hit') is None else format(g['hit'], '.0%')} | {pct(g.get('drawdown'))} |"
    head = ["| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 |", "|---|---:|---:|---:|---:|---:|"]
    t = p["tests"]
    lines = ["# 买入层过滤回测（濒危、下跌中、高风险离任）", "", f"生成时间：{p['generatedAt']}", "", p["method"], "",
             f"覆盖：{p['coverage']['companyDates']} 家次，算出限价 {p['coverage']['ok']}，在区间内 {p['coverage']['inRange']}"
             f"（其中持续经营检查没查到的 {p['coverage']['goingConcernUnchecked']}）。", "",
             f"主检验（过滤后 vs 同期基金）p = {t['primary']['p']:.3f}；干净检验 p = {t['clean']['p']:.3f}；过滤后 vs 被过滤 p = {t['keptVsDropped']['p']:.3f}。", "",
             "## 全部 28 个时点（120 个交易日，相对 XBI）", "", *head, *[row(k, g) for k, g in p["groups"].items()], "",
             "## 干净检验：六个未打分时点（2024–2025）", "", *head, *[row(k, g) for k, g in p["clean"].items()], "",
             "## 每条过滤拦下的（可重叠）", "", *head, *[row(k, g) for k, g in p["byFlag"].items()], "",
             "## 被过滤掉的", "", "| 时点 | 公司 | 门槛 | 离限价 | 原因 | 120 日超额 |", "|---|---|---|---:|---|---:|"]
    lines += [f"| {r['visible']} | {r['ticker']} | {r['group']} | {pct(r['gap'])} | {'、'.join(r['flags'])} | {pct(r['excess120'])} |" for r in p["dropped"]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
