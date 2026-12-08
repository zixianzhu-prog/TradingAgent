"""Forward event calendar: the dates in the next 90 days that can move each company we hold or watch.

Sources (no model):
  * earnings: the market-data calendar (order_tickets.earnings_calendar), an estimate until the company confirms it;
  * PDUFA dates, data readouts, conference presentations: sentences in the company's own 8-K / 6-K press releases from the
    last 180 days that name a future date next to an event word, quoted verbatim with the filing link;
  * clinical trials: ClinicalTrials.gov studies led by the company whose primary completion date falls in the window
    (the sponsor's own estimate; results usually follow later).
Covers order tickets (buy, starter, wait) and research-ready companies. Writes state/event-calendar.json and
outputs/event-calendar.md; the brief shows the next events.

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/event_calendar.py
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/event-calendar.json"
REPORT = ROOT / "outputs/event-calendar.md"
WINDOW = 90
LOOKBACK = 180
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE = re.compile(rf"\b({MONTHS})\s+(\d{{1,2}}),\s+(20\d\d)\b")
KINDS = (   # first match wins
    ("FDA 审批截止日", re.compile(r"\bPDUFA\b|target action date|goal date", re.I)),
    ("FDA 顾问委员会", re.compile(r"advisory committee", re.I)),
    ("数据读出", re.compile(r"\btopline\b|top-line|data readout|read ?out|interim (?:analysis|data)|results? (?:are|is) expected", re.I)),
    ("大会报告", re.compile(r"\bpresent(?:ation|s|ed|ing)?\b.{0,80}\b(?:conference|congress|meeting|symposium|summit|forum)\b|\b(?:conference|congress|symposium)\b.{0,80}\bpresent", re.I)),
    ("投资者活动", re.compile(r"investor day|R&D day|capital markets day|fireside chat", re.I)),
)
ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待"}


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def future_mentions(text: str, today: date, window: int = WINDOW) -> list[dict]:
    """Sentences that name a date within the window next to an event word. Dates before today are history, not events."""
    out = []
    text = re.sub(r"\s+", " ", text or "")
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])", text):
        if re.search(r"forward-looking|safe harbor", sentence, re.I):
            continue
        kind = next((k for k, pat in KINDS if pat.search(sentence)), None)
        if not kind:
            continue
        for m in DATE.finditer(sentence):
            try:
                day = datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%B %d %Y").date()
            except ValueError:
                continue
            if today <= day <= today + timedelta(days=window):
                out.append({"date": day.isoformat(), "kind": kind, "quote": sentence.strip()[:400]})
    return out


def filing_events(ticker: str, cik: int, today: date, agent: str) -> list[dict]:
    import beneficiary_mapper as mapper
    recent = mapper.http_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)["filings"]["recent"]
    found = []
    for i, form in enumerate(recent.get("form", [])):
        day = recent["filingDate"][i]
        if form not in ("8-K", "6-K") or day < (today - timedelta(days=LOOKBACK)).isoformat():
            continue
        base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{recent['accessionNumber'][i].replace('-', '')}"
        try:
            names = [x["name"] for x in mapper.http_json(base + "/index.json", agent)["directory"]["item"]
                     if re.search(r"ex[-_a-z]{0,3}99", x["name"], re.I) and x["name"].endswith((".htm", ".html"))]
        except Exception:
            names = []
        for name in names or [recent["primaryDocument"][i]]:
            url = f"{base}/{name}"
            try:
                text = html.unescape(re.sub(r"<[^>]+>", " ", mapper.http_text(url, agent)))
            except Exception:
                continue
            for e in future_mentions(text, today):
                found.append({**e, "ticker": ticker, "source": f"{form} {day}", "url": url})
            time.sleep(0.12)
    return found


def trial_events(ticker: str, company: str, today: date) -> list[dict]:
    import small_cap_stage as scs
    query = scs.sponsor_query(company)
    params = urllib.parse.urlencode({"query.spons": query, "pageSize": 100, "filter.overallStatus": "RECRUITING|ACTIVE_NOT_RECRUITING|ENROLLING_BY_INVITATION|NOT_YET_RECRUITING",
                                     "fields": "NCTId,BriefTitle,Phase,OverallStatus,PrimaryCompletionDate,LeadSponsorName"})
    try:
        with scs._opener().open(urllib.request.Request(f"https://clinicaltrials.gov/api/v2/studies?{params}",
                                                       headers={"User-Agent": "serenity-research-agent"}), timeout=30) as resp:
            studies = json.loads(resp.read()).get("studies", [])
    except Exception:
        return []
    key = query.lower().split()[0]
    out = []
    for s in studies:
        p = s.get("protocolSection", {})
        sponsor = p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("name", "")
        pc = (p.get("statusModule", {}).get("primaryCompletionDateStruct") or {}).get("date", "")
        if key not in sponsor.lower() or len(pc) < 7:
            continue
        day = pc if len(pc) == 10 else pc + "-28"   # month-only dates: treat as month end
        if today.isoformat() <= day <= (today + timedelta(days=WINDOW)).isoformat():
            nct = p.get("identificationModule", {}).get("nctId")
            phase = "/".join(p.get("designModule", {}).get("phases", []) or []) or "phase n/a"
            out.append({"ticker": ticker, "date": day, "kind": "临床试验主要完成", "source": f"ClinicalTrials.gov {nct}（{phase}）",
                        "quote": p.get("identificationModule", {}).get("briefTitle", ""), "url": f"https://clinicaltrials.gov/study/{nct}",
                        "estimate": True})
    time.sleep(0.2)
    return out


def build(today: date, agent: str | None) -> dict:
    import order_tickets as ot
    tickets = load(ROOT / "state/order-tickets.json", {}).get("tickets", [])
    flt = load(ROOT / "state/candidate-filter.json", {}).get("companies", {})
    wanted = {t["ticker"]: t for t in tickets if t["action"] in ("buy", "starter", "wait")}
    for t, c in flt.items():
        if c.get("serenity") == "research-ready":
            wanted.setdefault(t, {"ticker": t, "action": None, "company": c.get("company")})
    registry = load(ROOT / "state/sec-company-tickers.json", {})
    rows = registry.values() if isinstance(registry, dict) else registry
    ciks = {str(r["ticker"]).upper(): int(r["cik_str"]) for r in rows}
    names = {str(r["ticker"]).upper(): r.get("title", "") for r in rows}
    events = []
    for t, (day) in ot.earnings_calendar(list(wanted)).items():
        if today.isoformat() <= day <= (today + timedelta(days=WINDOW)).isoformat():
            events.append({"ticker": t, "date": day, "kind": "财报", "source": "市场日历（预估，以公司公告为准）", "quote": "", "url": None, "estimate": True})
    for t in wanted:
        if agent and t in ciks:
            try:
                events += filing_events(t, ciks[t], today, agent)
            except Exception as exc:
                print(f"{t}: filings not read ({type(exc).__name__})")
        company = (wanted[t].get("company") or names.get(t) or "").strip()
        if company:
            events += trial_events(t, company, today)
    unique = {}
    for e in events:
        unique.setdefault((e["ticker"], e["date"], e["kind"], e.get("quote", "")[:80]), e)
    events = sorted(unique.values(), key=lambda e: (e["date"], e["ticker"]))
    for e in events:
        tk = wanted.get(e["ticker"], {})
        e["action"] = tk.get("action")
        e["daysAway"] = (date.fromisoformat(e["date"]) - today).days
    return {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "asOf": today.isoformat(),
            "windowDays": WINDOW, "companies": sorted(wanted), "events": events}


def render(data: dict) -> str:
    lines = ["# 未来 90 天关键日期", "",
             f"截至 {data['asOf']}，覆盖 {len(data['companies'])} 家（单子上的公司和 research-ready）。财报日和试验完成日是预估；"
             "FDA 日期、数据读出和大会报告摘自公司自己的 8-K/6-K 原文。", "",
             "| 日期 | 距今 | 公司 | 动作 | 事件 | 来源 | 原文 |", "|---|---:|---|---|---|---|---|"]
    for e in data["events"]:
        src = f"[{e['source']}]({e['url']})" if e.get("url") else e["source"]
        quote = (e.get("quote") or "").replace("|", "/")[:200]
        lines.append(f"| {e['date']} | {e['daysAway']} 天 | {e['ticker']} | {ACTION_ZH.get(e.get('action'), '观察')} | {e['kind']} | {src} | {quote} |")
    if not data["events"]:
        lines.append("| — | — | — | — | 未来 90 天没有找到事件 | — | — |")
    lines += ["", "事件前后怎么做：财报、FDA 日期和数据读出前，试探仓不加仓；事件后按单子的认错条件复核，再决定加仓、维持或退出。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    data = build(date.today(), os.environ.get("SEC_USER_AGENT"))
    STATE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    REPORT.write_text(render(data), encoding="utf-8")
    print(json.dumps({"companies": len(data["companies"]), "events": len(data["events"])}))


if __name__ == "__main__":
    main()
