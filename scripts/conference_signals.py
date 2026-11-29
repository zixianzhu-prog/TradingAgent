"""Conference signals from the companies' own 8-K press releases: who presents at which medical or investor meeting.

Peter asked to follow key people at industry meetings (docs/peter-requirements.md, "行业的会"). Companies announce their
JPM Healthcare presentations and their ASH / ASCO / AACR / ESMO / SABCS / RSNA data in 8-K press releases, so SEC full-text
search finds them without scraping conference sites. For each hit from a covered company the script keeps:

* the conference and its kind: scientific (data presented) or investor (management presents the company);
* the sentence naming the conference, quoted exactly from the filing;
* each key person (state/key-people.json) whose first and last name appear in the release, with the sentence that names
  them: a person-level conference signal.

Many companies send meeting announcements only to newswires. Those are added from Google News headlines that contain the
full name of a covered company, marked "newswire, not SEC-verified", and skipped when an 8-K already records the same
company and meeting.

No model is used. A presentation is visibility, not evidence of value; data at a scientific meeting is the stronger signal.

    SEC_USER_AGENT="Name email" python3 scripts/conference_signals.py
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import beneficiary_mapper as mapper
import prepare_claude_review as pcr

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "state/conference-signals.json"
REPORT = ROOT / "outputs/conference-signals.md"
KEY_PEOPLE = ROOT / "state/key-people.json"
FILTER = ROOT / "state/candidate-filter.json"
SMALL = ROOT / "state/small-cap-stage.json"
LOOKBACK = 90
# Search phrase -> (display name, kind). Phrases are what companies write in their releases.
CONFERENCES = {
    "J.P. Morgan Healthcare Conference": ("J.P. Morgan Healthcare Conference", "investor"),
    "ASH Annual Meeting": ("ASH Annual Meeting", "scientific"),
    "American Society of Hematology": ("ASH Annual Meeting", "scientific"),
    "ASCO Annual Meeting": ("ASCO Annual Meeting", "scientific"),
    "American Society of Clinical Oncology": ("ASCO Annual Meeting", "scientific"),
    "AACR Annual Meeting": ("AACR Annual Meeting", "scientific"),
    "ESMO Congress": ("ESMO Congress", "scientific"),
    "San Antonio Breast Cancer Symposium": ("San Antonio Breast Cancer Symposium", "scientific"),
    "Radiological Society of North America": ("RSNA Annual Meeting", "scientific"),
    "BIO International Convention": ("BIO International Convention", "investor"),
}
# Headlines use short names ("ASH", "SABCS 2026"); each meeting is recognised by its full name or its usual abbreviation.
HEADLINE = {
    "J.P. Morgan Healthcare Conference": re.compile(r"J\.?\s?P\.?\s?Morgan Healthcare|\bJPM\s?(?:20)?2\d\b", re.I),
    "ASH Annual Meeting": re.compile(r"\bASH\b|American Society of Hematology"),
    "ASCO Annual Meeting": re.compile(r"\bASCO\b|American Society of Clinical Oncology"),
    "AACR Annual Meeting": re.compile(r"\bAACR\b"),
    "ESMO Congress": re.compile(r"\bESMO\b"),
    "San Antonio Breast Cancer Symposium": re.compile(r"\bSABCS\b|San Antonio Breast Cancer", re.I),
    "RSNA Annual Meeting": re.compile(r"\bRSNA\b|Radiological Society of North America"),
    "BIO International Convention": re.compile(r"BIO International Convention", re.I),
}
NEWS_QUERIES = [*CONFERENCES, "ASH 2026", "SABCS 2026", "RSNA 2026", "ESMO 2026", "JPM 2027"]
PRESENT = re.compile(r"\b(?:present|presents|presented|presentation|poster|oral|abstract|fireside chat|keynote|participate)\b", re.I)


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


SUFFIX = re.compile(r",?\s+(?:Inc|Incorporated|Corp|Corporation|Co|Ltd|Limited|plc|N\.V|S\.A|SA|AG|Holdings?|Group)\.?$", re.I)


def company_names() -> dict[str, str]:
    """Ticker -> full company name without the legal suffix, for headline matching."""
    names = {}
    flt = load(FILTER, {}).get("companies", {})
    for t, c in (flt.items() if isinstance(flt, dict) else []):
        if c.get("company"):
            names[t] = c["company"]
    for t, c in load(KEY_PEOPLE, {}).get("companies", {}).items():
        names.setdefault(t, c.get("company") or "")
    for r in load(SMALL, {}).get("companies", []):
        if r.get("ticker") and r.get("company"):
            names.setdefault(r["ticker"], r["company"])
    out = {}
    for t, n in names.items():
        short = n
        for _ in range(2):
            short = SUFFIX.sub("", short.strip()).strip()
        if len(short) >= 6 and " " in short or len(short) >= 8:   # one short word ("Generate") matches too much
            out[t] = short
    return out


def news_feed(phrase: str) -> list[dict]:
    import sys
    sys.path.insert(0, str(ROOT / "trend-agent/src"))
    from trend_agent.feeds import fetch_feed  # noqa: E402
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": f'"{phrase}" when:{LOOKBACK}d', "hl": "en-US", "gl": "US", "ceid": "US:en"})
    try:
        return [a.as_dict() for a in fetch_feed(url, "Google News", 100)]
    except Exception:   # one failed search must not stop the rest
        return []


def published_day(raw: str | None) -> str | None:
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(raw).date().isoformat()
    except (TypeError, ValueError):
        return (raw or "")[:10] if re.match(r"\d{4}-\d{2}-\d{2}", raw or "") else None


def newswire_events(names: dict[str, str], have: set[tuple], feed=news_feed) -> list[dict]:
    out, seen = [], set()
    patterns = {t: re.compile(rf"\b{re.escape(n)}\b", re.I) for t, n in names.items()}
    kinds = {name: kind for name, kind in CONFERENCES.values()}
    articles = {}
    for query in NEWS_QUERIES:
        for a in feed(query):
            articles.setdefault(a.get("url") or a.get("title"), a)
    for a in articles.values():
        title = a.get("title") or ""
        head, _, outlet = title.rpartition(" - ")
        head = head or title
        for conference, kind in kinds.items():
            if not HEADLINE[conference].search(head):
                continue
            for t, pat in patterns.items():
                if (t, conference) in have or (t, conference) in seen or not pat.search(head):
                    continue
                seen.add((t, conference))
                out.append({"ticker": t, "company": names[t], "conference": conference, "kind": kind,
                            "filed": published_day(a.get("published_at")), "url": a.get("url"), "quote": head.strip(),
                            "presentation": bool(PRESENT.search(head)), "people": [],
                            "source": f"newswire ({outlet.strip() or 'Google News'}), not SEC-verified"})
    return out


def covered() -> dict[str, list[dict]]:
    """Tickers we follow, each with its key people (possibly none)."""
    people = {t: c.get("people", []) for t, c in load(KEY_PEOPLE, {}).get("companies", {}).items()}
    flt = load(FILTER, {}).get("companies", {})
    for t in (flt if isinstance(flt, dict) else {}):
        people.setdefault(t, [])
    for r in load(SMALL, {}).get("companies", []):
        if r.get("ticker"):
            people.setdefault(r["ticker"], [])
    return people


def search(phrase: str, start: date, end: date, agent: str, fetch=mapper.http_json, max_hits: int = 300) -> list[dict]:
    hits, offset = [], 0
    while offset < max_hits:
        q = urllib.parse.urlencode({"q": f'"{phrase}"', "dateRange": "custom", "startdt": start.isoformat(),
                                    "enddt": end.isoformat(), "forms": "8-K", "from": offset})
        page = fetch(f"{mapper.EFTS}?{q}", agent).get("hits", {})
        rows = page.get("hits", [])
        hits += rows
        offset += len(rows)
        if not rows or offset >= page.get("total", {}).get("value", 0):
            break
        time.sleep(0.2)
    return hits


def sentence_with(text: str, pattern: re.Pattern) -> str | None:
    m = pattern.search(text)
    if not m:
        return None
    left = max(text.rfind(". ", 0, m.start()) + 2, m.start() - 300, 0)
    right = text.find(". ", m.end())
    right = min(right + 1 if right >= 0 else len(text), m.end() + 300)
    return re.sub(r"\s+", " ", text[left:right]).strip()


def name_pattern(name: str) -> re.Pattern | None:
    parts = [p for p in re.split(r"[\s,]+", re.sub(r"\b(?:Dr|Mr|Ms|Mrs|Jr|Sr|Ph\.?D|M\.?D)\.?", " ", name or "")) if len(p) > 1 and "." not in p]
    if len(parts) < 2:
        return None
    return re.compile(rf"\b{re.escape(parts[0])}\b.{{0,20}}?\b{re.escape(parts[-1])}\b")


def match_people(text: str, people: list[dict]) -> list[dict]:
    out = []
    for p in people:
        pat = name_pattern(p.get("name", ""))
        quote = sentence_with(text, pat) if pat else None
        if quote:
            out.append({"name": p["name"], "title": p.get("title"), "founder": bool(p.get("founder")),
                        "scientist": bool(p.get("scientist")), "quote": quote})
    return out


def build(today: date, agent: str, fetch=mapper.http_json, text_of=lambda url: pcr.filing_text(url, True), feed=news_feed) -> dict:
    universe = covered()
    start = today - timedelta(days=LOOKBACK)
    events: dict[tuple, dict] = {}
    for phrase, (conference, kind) in CONFERENCES.items():
        for hit in search(phrase, start, today, agent, fetch):
            src = hit.get("_source", {})
            names = src.get("display_names") or []
            who = mapper.parse_display_name(names[0]) if names else {}
            ticker = who.get("ticker")
            if not ticker or ticker not in universe:
                continue
            adsh, _, filename = hit["_id"].partition(":")
            key = (ticker, conference, adsh)
            if key in events:
                continue
            url = f"https://www.sec.gov/Archives/edgar/data/{who['cik']}/{adsh.replace('-', '')}/{filename}"
            text = text_of(url) or ""
            quote = sentence_with(text, re.compile(re.escape(phrase), re.I))
            if not quote:
                continue
            events[key] = {"ticker": ticker, "company": who.get("name"), "conference": conference, "kind": kind,
                           "filed": src.get("file_date"), "url": url, "quote": quote, "source": "SEC 8-K",
                           "presentation": bool(PRESENT.search(quote)), "people": match_people(text, universe[ticker])}
    sec_rows = list(events.values())
    news_rows = newswire_events(company_names(), {(r["ticker"], r["conference"]) for r in sec_rows}, feed)
    rows = sorted(sec_rows + news_rows, key=lambda r: (r["filed"] or "", r["ticker"]), reverse=True)
    return {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "lookbackDays": LOOKBACK,
            "method": __doc__.split("\n\n")[1].strip(), "events": rows,
            "summary": {"events": len(rows), "companies": len({r["ticker"] for r in rows}),
                        "scientific": sum(r["kind"] == "scientific" for r in rows),
                        "investor": sum(r["kind"] == "investor" for r in rows),
                        "peopleSignals": sum(len(r["people"]) for r in rows),
                        "fromSec": len(sec_rows), "fromNewswire": len(news_rows)}}


def render(payload: dict) -> str:
    s = payload["summary"]
    lines = ["# 行业会议信号（公司 8-K 新闻稿）", "", f"生成：{payload['generatedAt']}；近 {payload['lookbackDays']} 天。", "",
             f"{s['companies']} 家公司、{s['events']} 条会议记录（学术会议 {s['scientific']}，投资者会议 {s['investor']}）；"
             f"其中点名到核心人物 {s['peopleSignals']} 人次。来自 SEC 8-K {s.get('fromSec', 0)} 条，来自新闻通稿 {s.get('fromNewswire', 0)} 条（未经 SEC 文件核实）。"
             "会议露面只是曝光，学术会议上报告数据才是更强的信号。", "",
             "| 日期 | 公司 | 会议 | 类型 | 核心人物 | 来源 | 原文 |", "|---|---|---|---|---|---|---|"]
    for r in payload["events"]:
        who = "；".join(f"{p['name']}（{p.get('title') or ''}）" for p in r["people"]) or "—"
        kind = "学术" if r["kind"] == "scientific" else "投资者"
        src = "8-K" if r.get("source", "SEC 8-K") == "SEC 8-K" else "新闻通稿（未核实）"
        lines.append(f"| {r['filed']} | {r['ticker']} | {r['conference']} | {kind} | {who} | {src} | [{r['quote'][:120].replace('|', '/')}]({r['url']}) |")
    return "\n".join(lines) + "\n"


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        raise SystemExit("Set SEC_USER_AGENT to your own contact (SEC fair-access policy)")
    payload = build(date.today(), agent)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"]))


if __name__ == "__main__":
    main()
