"""Daily distress reminder on every ticket (pre-registered 2026-12-18 as a forward test, docs/agent-memory.md).

Three checks from SEC filings, the ones that caught losers in the buy-layer backtest:
  - the latest 10-K/10-Q (filed within 12 months) has "substantial doubt" and "going concern" in one sentence; only the
    latest counts, so a doubt later resolved, or a SPAC shell's boilerplate before the merger (FRNM), does not flag;
  - cash and short-term investments cover less than 12 months of the latest operating cash outflow;
  - revenue falling (lower of the latest quarter's and the fiscal year's growth below 0).
It only reminds; tickets do not change. Each run appends every company's flags, whether it is within the limit and the
close to outputs/distress-ledger.jsonl (append-only), so the rule can be tested forward on data nobody has seen.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/distress_watch.py
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import beneficiary_mapper as mapper  # noqa: E402
import gate_price_backtest as gp  # noqa: E402
import price_filter_backtest as pf  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/distress-watch.json"
REPORT = ROOT / "outputs/distress-watch.md"
LEDGER = ROOT / "outputs/distress-ledger.jsonl"
# Securities many filers tag outside gate_price_backtest.SHORT_TERM (GRAL, GLUE); a data fix, not a rule change.
LIQUID = gp.SHORT_TERM + ("DebtSecuritiesAvailableForSaleExcludingAccruedInterestCurrent", "DebtSecuritiesAvailableForSaleExcludingAccruedInterest",
                          "AvailableForSaleSecuritiesDebtSecurities", "MarketableSecurities", "AvailableForSaleSecurities")
DRUG_SEGMENTS = ("Drug discovery", "Drug developer")
PIPELINE_NOTE = "pipeline-driven: revenue falling or under $20M, value mainly in the clinical pipeline; the agent's revenue-based valuation does not apply, events tracked only"
LABELS = {"going concern": "持续经营存疑", "runway < 12 months": "现金跑道不足 12 个月", "revenue falling": "收入下滑"}


def check(facts: dict, today: str, gc: bool | None) -> dict:
    nd = gp.net_debt(facts, today)
    if nd:
        nd = {**nd, "shortTerm": max(nd["shortTerm"], gp._instant(facts, LIQUID, today).get(nd["date"], 0.0))}
    basis = gp.revenue_basis(facts, today)
    rw = pf.runway_months(facts, today, nd)
    flags = []
    if gc:
        flags.append("going concern")
    if rw is not None and rw < pf.RUNWAY_MONTHS:
        flags.append("runway < 12 months")
    if basis and basis.get("start") is not None and basis["start"] < 0:
        flags.append("revenue falling")
    return {"flags": flags, "runwayMonths": None if rw is None else round(rw, 1),
            "revenueGrowth": None if not basis or basis.get("start") is None else round(basis["start"], 4),
            "goingConcernChecked": gc is not None}


def latest_going_concern(cik: int, today: str, agent: str) -> bool | None:
    import html
    import re
    try:
        r = mapper.http_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)["filings"]["recent"]
        for form, filed, acc, doc in zip(r["form"], r["filingDate"], r["accessionNumber"], r["primaryDocument"]):
            if form in ("10-K", "10-Q", "10-K/A"):
                if gp._days(filed, today) > 365:
                    return False
                raw = mapper.http_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}", agent, timeout=60)
                return pf.sentence_hit(re.sub(r"\s+", " ", html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))))
        return False
    except Exception:
        return None


def pipeline_driven(segment: str | None, facts: dict, today: str) -> bool:
    """Decided 2026-12-21 (user, Claude): drug companies whose revenue is falling or under $20M a year are outside the
    revenue-multiple valuation. Marked, not priced or traded on that basis; the event calendar still tracks them."""
    if segment not in DRUG_SEGMENTS:
        return False
    basis = gp.revenue_basis(facts, today)
    return basis is None or basis["basis"] < gp.MIN_REVENUE or (basis.get("start") is not None and basis["start"] < 0)


def in_range(t: dict) -> bool | None:
    price, limit = t.get("price"), t.get("limitPrice")
    return None if not price or not limit else price <= limit


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        sys.exit("Set SEC_USER_AGENT with your contact email (SEC fair-access policy).")
    today = date.today().isoformat()
    tickets = json.loads((ROOT / "state/order-tickets.json").read_text(encoding="utf-8"))["tickets"]
    names = mapper.http_json("https://www.sec.gov/files/company_tickers.json", agent)
    cik_of = {v["ticker"].upper(): int(v["cik_str"]) for v in names.values()}
    segments = {k: v.get("segment") for k, v in json.loads((ROOT / "state/candidate-filter.json").read_text(encoding="utf-8")).get("companies", {}).items()}
    rows = []
    for t in tickets:
        cik = cik_of.get(t["ticker"].upper())
        if not cik:
            rows.append({"ticker": t["ticker"], "action": t["action"], "status": "no-cik"})
            continue
        try:
            facts = mapper.http_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", agent, timeout=60)
        except Exception:
            facts = {}
        time.sleep(0.2)
        gc = latest_going_concern(cik, today, agent)
        time.sleep(0.2)
        rows.append({"ticker": t["ticker"], "action": t["action"], "price": t.get("price"), "limitPrice": t.get("limitPrice"),
                     "inRange": in_range(t), "status": "ok" if facts else "no-facts", **check(facts, today, gc),
                     "pipelineDriven": bool(facts) and pipeline_driven(segments.get(t["ticker"]), facts, today)})
    # Drug companies in the candidate pool without a ticket (e.g. MRNA): only the pipeline mark, no distress checks.
    have = {t["ticker"] for t in tickets}
    pool = []
    for tk, seg in sorted(segments.items()):
        if tk in have or seg not in DRUG_SEGMENTS or not cik_of.get(tk.upper()):
            continue
        try:
            facts = mapper.http_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik_of[tk.upper()]:010d}.json", agent, timeout=60)
        except Exception:
            continue
        time.sleep(0.2)
        if pipeline_driven(seg, facts, today):
            pool.append(tk)
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "date": today, "rows": rows,
               "flagged": [r["ticker"] for r in rows if r.get("flags")],
               "pipelineDriven": [r["ticker"] for r in rows if r.get("pipelineDriven")], "pipelineDrivenPool": pool, "pipelineNote": PIPELINE_NOTE}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    with LEDGER.open("a", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps({"date": today, **{k: r.get(k) for k in ("ticker", "action", "price", "limitPrice", "inRange", "flags", "status")}},
                                ensure_ascii=False) + "\n")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({"tickets": len(rows), "flagged": payload["flagged"], "pipelineDriven": payload["pipelineDriven"], "pool": pool}))


def render(p: dict) -> str:
    lines = ["# 濒危提醒（只提醒，单子不变）", "", f"检查日期：{p['date']}。", "", __doc__.split("\n\n")[1].strip(), "",
             "| 公司 | 动作 | 在限价以内 | 提醒 | 现金跑道（月） | 收入增速 |", "|---|---|---|---|---:|---:|"]
    for r in sorted(p["rows"], key=lambda r: (not r.get("flags"), r["ticker"])):
        flags = "、".join(LABELS[f] for f in r.get("flags") or []) or ("—" if r.get("status") == "ok" else r.get("status", "—"))
        rng = {True: "是", False: "否"}.get(r.get("inRange"), "—")
        rw = "—" if r.get("runwayMonths") is None else f"{r['runwayMonths']:.0f}"
        g = "—" if r.get("revenueGrowth") is None else f"{r['revenueGrowth']:+.0%}"
        lines.append(f"| {r['ticker']} | {r['action']} | {rng} | {flags} | {rw} | {g} |")
    lines += ["", "## 管线驱动：估值方法不适用", "",
              "药企收入在下滑或一年不到 2000 万美元，价值主要在临床管线；Agent 按收入估值的方法不适用，只跟踪事件日历，不据此给买卖建议。", "",
              f"- 单子里：{'、'.join(p.get('pipelineDriven') or []) or '无'}",
              f"- 候选池里（没有单子）：{'、'.join(p.get('pipelineDrivenPool') or []) or '无'}"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
