"""Match cards: our top choices next to the top funds, and the top funds' biggest holdings next to the agent.

Peter's goal: "match some of our top choices to some of the top funds." For each research-ready company this puts the
funds that hold it on one card: when each fund came in, how (IPO, follow-on offering, private placement or the open
market, read from the company's own SEC filings in the entry quarter), its estimated entry price against our limit,
how the position has done since, the fund's own track record, and who came first, the agent or the fund. The reverse
table takes the largest positions of the top funds and says whether the agent saw each company and, if not, why.

Entry route is inferred from filings dated inside the fund's entry quarter: the company's first 424B4 (IPO), any other
424B4/424B5 (registered offering), an 8-K with Item 3.02 (unregistered sale, usually a PIPE); none of these means the
fund most likely bought in the open market. This is an inference, not the fund's disclosure. No model calls.

    SEC_USER_AGENT="Name email" ai-fund-lab/.venv/bin/python -I scripts/fund_match_cards.py
"""
from __future__ import annotations

import json
import os
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops PYTHONPATH

import fund_13f as f13  # noqa: E402
import fund_13f_history as fh  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/fund-match-cards.json"
REPORT = ROOT / "outputs/fund-match-cards.md"
ROUTES = ROOT / "state/fund-entry-routes.json"
# Generalist funds in the 13F list: their largest positions are mostly outside health care, so they are left out of the
# reverse table (they stay in every other comparison).
GENERALIST = {"Adage Capital", "Viking Global Investors"}


def load(path: str, default):
    p = ROOT / path
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def first_research_ready() -> dict[str, str]:
    """Earliest date each company was research-ready in the frozen records (memo calls, then daily snapshots)."""
    out = {}
    db = ROOT / "state/investment-score-history.db"
    if db.exists():
        con = sqlite3.connect(db)
        for t, d in con.execute("select ticker, min(called_on) from serenity_calls group by ticker"):
            out[t] = d
    for p in sorted((ROOT / "state/daily-snapshots").glob("*.json")):
        snap = json.loads(p.read_text(encoding="utf-8"))
        for t in snap.get("researchReady", []):
            out[t] = min(out.get(t, snap["date"]), snap["date"])
    return out


def entry_route(cik: int, period: str, agent: str, cache: dict) -> dict:
    """Route of an entry in the quarter ending `period`, from the company's filings dated inside that quarter."""
    key = f"{cik}:{period}"
    if key in cache:
        return cache[key]
    subs = f13.get_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)
    rows = []
    blocks = [subs.get("filings", {}).get("recent", {})]
    for extra in subs.get("filings", {}).get("files", []):
        try:
            blocks.append(f13.get_json("https://data.sec.gov/submissions/" + extra["name"], agent))
        except Exception:
            continue
    for b in blocks:
        for form, filed, items, acc in zip(b.get("form", []), b.get("filingDate", []), b.get("items", [""] * len(b.get("form", []))), b.get("accessionNumber", [])):
            rows.append((form, filed, items or "", acc))
    first_424b4 = min((f for form, f, _, _ in rows if form == "424B4"), default=None)
    end = date.fromisoformat(period)
    start = (end - timedelta(days=92)).isoformat()
    inside = [(form, f, items, acc) for form, f, items, acc in rows if start < f <= period]
    routes = []
    if first_424b4 and start < first_424b4 <= period:
        routes.append("IPO")
    if any(form in ("424B4", "424B5") and f != first_424b4 for form, f, _, _ in inside):
        routes.append("registered offering")
    if any(form.startswith("8-K") and "3.02" in items for form, _, items, _ in inside):
        routes.append("private placement (8-K 3.02)")
    out = {"routes": routes or ["open market (inferred)"], "firstOffering": first_424b4}
    cache[key] = out
    return out


def close_at(series: dict, day: str) -> float | None:
    d = max((x for x in series if x <= day), default=None)
    return series[d] if d and (date.fromisoformat(day) - date.fromisoformat(d)).days <= 7 else None


def fund_name(*names):
    """Match curated fund aliases on word boundaries, including reporting persons."""
    import re
    text = " ".join(str(n or "") for n in names).lower()
    return next((name for name, alias in f13.FUNDS.items()
                 if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", text)), None)


def fast_signals(ticker, filings, funds, today):
    found = []
    for row in filings:
        form = row.get("form", "").upper()
        if row.get("ticker", "").upper() != ticker.upper() or not __import__("re").search(r"(?:SC|SCHEDULE)\s+13[DG](?:/A)?$", form):
            continue
        try:
            day = date.fromisoformat(row.get("filed", ""))
        except ValueError:
            continue
        if not today - timedelta(days=365) <= day <= today:
            continue
        name = fund_name(row.get("specialistFund"), row.get("reportingPerson"), *(row.get("otherReportingPersons") or []))
        if not row.get("specialistFund") and not name:
            continue
        found.append({"filer": row.get("reportingPerson"), "form": form, "filed": day.isoformat(),
                      "url": row.get("url"), "top5": name in fh.TOP5,
                      "notIn13F": not name or name not in funds})
    return sorted(found, key=lambda r: r["filed"], reverse=True)


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    tickets = load("state/order-tickets.json", {}).get("tickets", [])
    ready = [t for t in tickets if t.get("serenityDecision") == "research-ready"]
    holding = load("state/fund-13f-holding.json", {})
    hist = load("state/fund-13f-history.json", {})
    clone = {r["name"]: r for r in load("state/fund-13f-clone.json", {}).get("table", [])}
    status = {f: r.get("status") for f, r in (hist.get("funds") or {}).items()}
    firsts = first_research_ready()
    px = json.loads(fh.PRICES.read_text(encoding="utf-8"))
    cik_of = {}
    if agent:
        tick = f13.get_json("https://www.sec.gov/files/company_tickers.json", agent)
        cik_of = {v["ticker"].upper(): int(v["cik_str"]) for v in tick.values()}
    cache = load("state/fund-entry-routes.json", {})
    cards = []
    filings = load("state/institutional-ownership.json", {}).get("filings", [])
    for t in sorted(ready, key=lambda x: (x.get("rank") or 99, x["ticker"])):
        tk = t["ticker"]
        rows = []
        eps = {e["fund"]: e for e in holding.get("episodes", []) if e.get("ticker") == tk and e["status"] == "open"}
        for h in (hist.get("topChoices") or {}).get(tk, []):
            if h["fund"] not in eps:   # held, but not since a new position we can date (before 2018, or under 0.5% at entry)
                c = clone.get(h["fund"], {})
                rows.append({"fund": h["fund"], "entryPeriod": None, "entryVisible": None, "quarters": None, "entryWeight": None,
                             "weightNow": h.get("weight"), "route": ["unknown"], "entryPrice": None, "sinceEntry": None, "sinceEntryVsXbi": None,
                             "fundStatus": status.get(h["fund"]), "fundCloneCagr": c.get("cagr"), "fundCloneExcess": c.get("excessCagr"),
                             "top5": h["fund"] in fh.TOP5})
        for e in eps.values():
            route = {"routes": ["unknown"]}
            if cik_of.get(tk) and agent:
                try:
                    route = entry_route(cik_of[tk], e["entryPeriod"], agent, cache)
                except Exception:
                    pass
            entry_px = close_at(px.get(tk, {}), e["entryPeriod"])
            c = clone.get(e["fund"], {})
            rows.append({"fund": e["fund"], "entryPeriod": e["entryPeriod"], "entryVisible": e["entryVisible"], "quarters": e["quarters"],
                         "entryWeight": e.get("entryWeight"), "route": route["routes"], "entryPrice": round(entry_px, 2) if entry_px else None,
                         "sinceEntry": e.get("fundReturn"), "sinceEntryVsXbi": e.get("fundExcess"), "fundStatus": status.get(e["fund"]),
                         "fundCloneCagr": c.get("cagr"), "fundCloneExcess": c.get("excessCagr"), "top5": e["fund"] in fh.TOP5})
        first = firsts.get(tk)
        for r in rows:
            # The fund had bought by the end of its entry quarter (the 13F only shows it 45 days later).
            r["first"] = None if not r["entryPeriod"] else ("agent" if first and first < r["entryPeriod"] else "fund")
        cards.append({"ticker": tk, "company": t.get("company"), "rank": t.get("rank"), "action": t.get("action"), "price": t.get("price"),
                      "limit": t.get("limitPrice"), "agentFirst": first, "fastSignals": fast_signals(tk, filings, {r["fund"] for r in rows}, date.today()), "funds": sorted(rows, key=lambda r: r["entryPeriod"] or "0")})
    ROUTES.write_text(json.dumps(cache, indent=0), encoding="utf-8")

    # Reverse: the largest current positions of the top funds, and what the agent did with each company.
    stored = json.loads(fh.HOLDINGS.read_text(encoding="utf-8"))
    tmap = hist.get("tickerMap") or {}
    best_clones = [r["name"] for r in sorted((r for r in clone.values() if r.get("kind") == "fund" and r["name"] not in GENERALIST),
                                             key=lambda r: -(r.get("cagr") or -9))[:5]]
    watch_funds = sorted(set(fh.TOP5) | set(best_clones))
    cf = load("state/candidate-filter.json", {}).get("companies", {})
    universe = {c["ticker"] for c in load("state/ai-medicine-universe-screen.json", {}).get("companies", [])}
    reverse = []
    for fund in watch_funds:
        data = stored["funds"].get(fund)
        if not data or not data["quarters"]:
            continue
        period = max(data["quarters"])
        q = data["quarters"][period]
        top = sorted(q["positions"].items(), key=lambda kv: -kv[1]["value"])[:10]
        for k, pos in top:
            tk = tmap.get(k)
            c = cf.get(tk or "", {})
            if c:
                seen = (f"research-ready" if c.get("serenity") == "research-ready" else
                        f"screened: {c.get('serenity') or 'not reviewed'}" if c.get("pass") else f"screened, dropped at {c.get('firstFailure')}")
            elif tk in universe:
                seen = "in the AI-medicine screen, not in the candidate filter"
            else:
                seen = "not in the agent's screen"
            reverse.append({"fund": fund, "period": period, "ticker": tk, "issuer": pos["issuer"], "weight": round(pos["value"] / q["total"], 4),
                            "agent": seen, "aiVerdict": ((c.get("aiProduct") or {}).get("verdict")) if c else None})
    seen_any = sum(1 for r in reverse if r["agent"] != "not in the agent's screen")
    payload = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "method": __doc__.split("\n\n")[1].strip(),
               "cards": cards, "reverseFunds": watch_funds, "reverse": reverse,
               "summary": {"choices": len(cards), "withFund": sum(1 for c in cards if c["funds"]),
                           "withTop5": sum(1 for c in cards if any(r["top5"] for r in c["funds"])),
                           "agentFirst": sum(1 for c in cards for r in c["funds"] if r["first"] == "agent"), "generalistsLeftOut": sorted(GENERALIST),
                           "fundFirst": sum(1 for c in cards for r in c["funds"] if r["first"] == "fund"),
                           "reversePositions": len(reverse), "reverseSeen": seen_any,
                           "reverseResearchReady": sum(1 for r in reverse if r["agent"] == "research-ready")}}
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"]))


def pct(x):
    return "—" if x is None else f"{x:+.1%}"


ROUTE_ZH = {"IPO": "IPO", "registered offering": "公开增发", "private placement (8-K 3.02)": "私募（8-K 3.02）",
            "open market (inferred)": "二级市场（推断）", "unknown": "未知"}


def render(p: dict) -> str:
    s = p["summary"]
    lines = ["# 我们的首选 vs 顶级基金：对照卡", "", f"生成时间：{p['generatedAt']}", "", p["method"], "", "## 结论", "",
             f"- {s['choices']} 家 research-ready 公司里，{s['withFund']} 家有专业基金持有，其中 {s['withTop5']} 家有五家顶级基金之一。",
             f"- 谁先：Agent 先 {s['agentFirst']} 次，基金先 {s['fundFirst']} 次（Agent 的冻结记录从 2026 年 11 月才开始，对基金有利）。",
             f"- 反方向：顶级基金最大的 {s['reversePositions']} 个持仓里，Agent 看到过 {s['reverseSeen']} 个，判为 research-ready 的 {s['reverseResearchReady']} 个。", ""]
    for c in p["cards"]:
        lines += [f"## {c['ticker']}（{c.get('company') or ''}）", "",
                  f"Agent：动作 {c['action']}，现价 {c.get('price')}，限价 {c.get('limit') or '—'}，首次 research-ready {c.get('agentFirst') or '—'}。", ""]
        if not c["funds"]:
            lines += ["最新 13F 里没有专业基金持有。", ""]
            continue
        lines += ["| 基金 | 建仓季度 | 怎么进的（推断） | 季度末价格 | 已持有季度 | 建仓以来 | 相对 XBI | 基金照抄组合年化 | 基金历史结论 | 谁先 |",
                  "|---|---|---|---:|---:|---:|---:|---:|---|---|"]
        for r in c["funds"]:
            lines.append(f"| {r['fund']}{'（顶级）' if r['top5'] else ''} | {r['entryPeriod'] or '2018 年前或小仓位起步'} | {'、'.join(ROUTE_ZH.get(x, x) for x in r['route'])} | "
                         f"{r.get('entryPrice') or '—'} | {r['quarters'] or '—'} | {pct(r.get('sinceEntry'))} | {pct(r.get('sinceEntryVsXbi'))} | "
                         f"{pct(r.get('fundCloneCagr'))} | {r.get('fundStatus') or '—'} | {'—' if r['first'] is None else ('Agent' if r['first'] == 'agent' else '基金')} |")
        lines.append("")
    lines += ["## 反方向：顶级基金最大的持仓，Agent 看到了没有", "", "| 基金 | 公司 | 占组合 | Agent |", "|---|---|---:|---|"]
    for r in p["reverse"]:
        lines.append(f"| {r['fund']} | {r.get('ticker') or r['issuer']} | {r['weight']:.1%} | {r['agent']} |")
    lines += ["", f"综合型基金（{'、'.join(s['generalistsLeftOut'])}）的重仓多是科技股，不放进这张表。",
              "说明：顶级基金的重仓大多是新药公司，不在 AI 医疗的范围里；Agent 没看到不等于漏掉。"
              "谁先：基金在建仓季度末已经买入（13F 晚 45 天才公开），所以按季度末比较。进场方式是按公司在建仓季度内的文件推断的，不是基金自己披露的。"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
