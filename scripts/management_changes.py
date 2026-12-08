"""Management changes for the names we hold, have a ticket on, or keep in the deep-review queue: who joined, who
left, in what role. One place for what was spread over four reports, so a CEO or CFO departure is never buried.

Sources, all by rule (no model), quotes kept verbatim:
  1. 8-K Item 5.02: the filing (main document and EX-99) is read; each sentence naming an officer or director role
     with a leave or join verb becomes an event.
  2. Form 3: an insider's first filing. A new officer or director (not a 10% holder) is a join.
  3. The company's own leadership page (scripts/page_watch.py, state/page-changes.json): added lines that name a role
     and an appointment. Marked "官网，未经 SEC 文件核实".
Level: 高 = CEO, CFO or president leaving (or a sudden interim appointment); 中 = another C-level officer leaving, or
a new CEO/CFO; 低 = other joins and board changes. Events are kept 90 days in state/management-changes.json.

    SEC_USER_AGENT="Name email" python3 -I scripts/management_changes.py   -> outputs/management-changes.md
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beneficiary_mapper as mapper  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/management-changes.json"
REPORT = ROOT / "outputs/management-changes.md"
LOOKBACK_DAYS = 60
KEEP_DAYS = 90

TOP = re.compile(r"\b(?:chief executive officer|ceo|chief financial officer|cfo|president)\b", re.I)
ROLE = re.compile(r"\b(?:chief [a-z]+(?: [a-z]+)? officer|c[efmost]o|president|general counsel|(?:member of the )?board of directors|director|chair(?:man|woman|person)?)\b", re.I)
LEAVE = re.compile(r"\b(?:resign(?:s|ed|ation)?|retire(?:s|d|ment)?|step(?:s|ped)? down|depart(?:s|ed|ure)?|terminat(?:e|ed|ion)|"
                   r"separat(?:e|ed|ion)|will (?:leave|no longer serve)|not (?:to )?stand for re-?election|ceased? to serve)\b", re.I)
JOIN = re.compile(r"\b(?:appoint(?:s|ed|ment)?|nam(?:es|ed)|hire[sd]?|elect(?:s|ed)?|join(?:s|ed)?|promot(?:es|ed|ion)|succeed(?:s|ed)?)\b", re.I)
INTERIM = re.compile(r"\b(?:interim|acting)\b", re.I)
NOISE = re.compile(r"forward-looking|safe harbor|compensation committee|indemnification agreement|offer letter provides|/s/|"
                   r"\baward|\bvest|qualifying termination|good reason|without .?cause|severance|change in control|"
                   r"\bif (?:the|his|her)\b|employment agreement|Item 404|arrangement or understanding", re.I)
SEGMENT = re.compile(r"\b(?:president|ceo|chief executive officer)(?: and (?:ceo|chief executive officer))?, [A-Z][A-Za-z]+", re.I)
NEAR = 100     # the role and the leave/join verb must sit this close


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def watched() -> dict[str, str]:
    out = {}
    for t in load(ROOT / "state/candidate-filter.json", {}).get("deepReview", []):
        out[t.upper()] = "深审队列"
    for t in load(ROOT / "state/order-tickets.json", {}).get("tickets", []):
        if t.get("action") in ("buy", "starter", "wait"):
            out[t["ticker"].upper()] = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待"}[t["action"]]
    try:
        for line in (ROOT / "outputs/real-fills.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                out[json.loads(line)["ticker"].upper()] = "真实持仓"
    except (OSError, ValueError, KeyError):
        pass
    return out


def level(kind: str, sentence: str) -> str:
    top = bool(TOP.search(sentence)) and not SEGMENT.search(sentence)    # a segment's "President and CEO, X" is not the company's
    if kind == "leave":
        return "高" if top else "中" if re.search(r"\bchief\b|\bc[mos]o\b|general counsel", sentence, re.I) else "低"
    if top and INTERIM.search(sentence):
        return "高"     # an interim CEO/CFO usually means someone left suddenly
    return "中" if top else "低"


def events_from_text(text: str) -> list[dict]:
    """Sentences of a 5.02 filing that name a role together with a leave or join verb."""
    text = re.sub(r"\s+", " ", text or "")
    out, seen = [], set()
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])", text):
        sentence = re.sub(r"^.*Exhibit 99\.\d+\s*(?:NEWS RELEASE\s*)?", "", sentence)   # drop filing headers glued on
        if len(sentence) < 30 or len(sentence) > 600 or NOISE.search(sentence) or not ROLE.search(sentence):
            continue
        roles = [m.start() for m in ROLE.finditer(sentence)]
        close = lambda pattern: any(abs(v.start() - r) <= NEAR for v in pattern.finditer(sentence) for r in roles)
        kind = "leave" if close(LEAVE) else "join" if close(JOIN) else None
        if not kind:
            continue
        quote = sentence[:320].strip()
        if quote in seen:
            continue
        seen.add(quote)
        out.append({"kind": kind, "level": level(kind, sentence), "quote": quote})
    order = {"高": 0, "中": 1, "低": 2}
    out.sort(key=lambda e: (order[e["level"]], e["kind"] != "leave"))
    best = {}
    for e in out:              # one leave and one join per filing: the most senior of each
        best.setdefault(e["kind"], e)
    return list(best.values())


def form3_event(xml: str) -> dict | None:
    def tag(name):
        m = re.search(rf"<{name}>\s*(?:<value>)?\s*([^<]+?)\s*(?:</value>)?\s*</{name}>", xml or "", re.S)
        return html.unescape(m.group(1)).strip() if m else ""
    name = tag("rptOwnerName")
    officer = tag("isOfficer") in ("1", "true")
    director = tag("isDirector") in ("1", "true")
    if not name or not (officer or director):
        return None     # a 10% holder or other owner is not a management change
    role = tag("officerTitle") if officer else "Director"
    quote = f"{name}, {role or 'Officer'} (Form 3: first insider filing)"
    top = TOP.search(role or "") and not re.search(r"\b(?:ceo|president)\s*[,-]\s*\w", role or "", re.I)   # "CEO, Patient Care" is a segment head
    return {"kind": "join", "level": "中" if top else "低", "quote": quote, "person": name, "role": role}


def sec_events(ticker: str, cik: int, agent: str, today: date, known: set, fetch_json=mapper.http_json,
               fetch_text=mapper.http_text) -> list[dict]:
    recent = fetch_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", agent)["filings"]["recent"]
    since = (today - timedelta(days=LOOKBACK_DAYS)).isoformat()
    out = []
    for i, form in enumerate(recent.get("form", [])):
        day, acc = recent["filingDate"][i], recent["accessionNumber"][i]
        if day < since or acc in known:
            continue
        items = (recent.get("items") or [""] * (i + 1))[i] if i < len(recent.get("items") or []) else ""
        doc = recent["primaryDocument"][i]
        base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}"
        if form in ("8-K", "8-K/A") and "5.02" in items:
            texts = []
            try:
                names = [x["name"] for x in fetch_json(base + "/index.json", agent)["directory"]["item"]
                         if re.search(r"ex(?:hibit)?[-_a-z]{0,3}99", x["name"], re.I) and x["name"].endswith((".htm", ".html"))]
            except Exception:
                names = []
            for name in [doc] + names:   # the 5.02 text first; the press release only if the 8-K body had nothing
                if texts and events_from_text(" ".join(texts)):
                    break
                try:
                    texts.append(html.unescape(re.sub(r"<[^>]+>", " ", fetch_text(f"{base}/{name}", agent))))
                except Exception:
                    continue
                time.sleep(0.12)
            found = events_from_text(" ".join(texts))
            if not found:
                found = [{"kind": "unknown", "level": "中", "quote": "8-K Item 5.02 (no role sentence matched: read the filing)"}]
            for n, e in enumerate(found):
                out.append({**e, "ticker": ticker, "date": day, "source": "8-K 5.02", "id": f"{acc}#{n}", "accession": acc,
                            "url": f"{base}/{doc}"})
        elif form == "3":
            try:
                raw_doc = re.sub(r"^xsl[^/]+/", "", doc)     # the xsl path renders HTML; the raw XML sits beside it
                xml = fetch_text(f"{base}/{raw_doc}", agent)
            except Exception:
                continue
            e = form3_event(xml)
            if e:
                out.append({**e, "ticker": ticker, "date": day, "source": "Form 3", "id": acc, "accession": acc, "url": f"{base}/{doc}"})
            time.sleep(0.12)
        known.add(acc)
    # three or more first filings on one day is a listing or spin-off batch (every insider files), not new hires
    batch = {}
    for e in out:
        if e["source"] == "Form 3":
            batch[e["date"]] = batch.get(e["date"], 0) + 1
    return [e for e in out if not (e["source"] == "Form 3" and batch[e["date"]] >= 3)]


def site_events(today: date) -> list[dict]:
    data = load(ROOT / "state/page-changes.json", {})
    day = (data.get("checkedAt") or today.isoformat())[:10]
    out = []
    for p in data.get("pages", []):
        if p.get("type") != "leadership" or p.get("status") != "changed":
            continue
        for line in p.get("added", []):
            if ROLE.search(line) and JOIN.search(line):
                out.append({"kind": "join", "level": level("join", line), "quote": line[:320], "ticker": p["ticker"], "date": day,
                            "source": "官网（未经 SEC 文件核实）", "id": f"site:{p['ticker']}:{line[:80]}", "url": p["url"]})
            elif ROLE.search(line) and LEAVE.search(line):
                out.append({"kind": "leave", "level": level("leave", line), "quote": line[:320], "ticker": p["ticker"], "date": day,
                            "source": "官网（未经 SEC 文件核实）", "id": f"site:{p['ticker']}:{line[:80]}", "url": p["url"]})
    return out


KIND = {"leave": "离任", "join": "新任", "unknown": "人事变动"}


def render(events: list[dict], names: dict, checked: str) -> str:
    lines = ["# 管理层变化", "",
             f"检查时间：{checked}。关注 {len(names)} 家（单子、真实持仓和深审队列），近 {LOOKBACK_DAYS} 天。来源：8-K Item 5.02 原文、"
             "Form 3（新任高管或董事的首次申报）、公司官网管理层页面。只按措辞分类，原文逐字引用；"
             "CEO、CFO、总裁离任为\"高\"，会重新打开治理门槛，需人工读原文。", ""]
    if not events:
        return "\n".join(lines + ["近期没有管理层变化。"]) + "\n"
    order = {"高": 0, "中": 1, "低": 2}
    lines += ["| 日期 | 公司 | 关注原因 | 级别 | 变化 | 来源 | 原文 |", "|---|---|---|---|---|---|---|"]
    for e in sorted(events, key=lambda e: (order[e["level"]], e["date"]), reverse=False):
        lines.append(f"| {e['date']} | {e['ticker']} | {names.get(e['ticker'], '—')} | {e['level']} | {KIND[e['kind']]} | "
                     f"[{e['source']}]({e['url']}) | {e['quote'].replace('|', '/')} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    today = date.today()
    names = watched()
    state = load(STATE, {})
    ciks = {v.get("ticker", "").upper(): int(v["cik_str"]) for v in load(ROOT / "state/sec-company-tickers.json", {}).values() if v.get("ticker")}
    known = set(state.get("readAccessions", []))
    found = []
    for ticker in sorted(names):
        if ticker not in ciks:
            continue
        try:
            found += sec_events(ticker, ciks[ticker], agent, today, known)
        except Exception as exc:
            print(f"{ticker}: {str(exc)[:80]}", file=sys.stderr)
        time.sleep(0.12)
    found += site_events(today)
    cutoff = (today - timedelta(days=KEEP_DAYS)).isoformat()
    events = {e["id"]: e for e in state.get("events", []) if e["date"] >= cutoff}
    for e in found:
        events.setdefault(e["id"], e)
    checked = datetime.now(timezone.utc).isoformat(timespec="seconds")
    state = {"checkedAt": checked, "events": sorted(events.values(), key=lambda e: (e["date"], e["ticker"]), reverse=True),
             "readAccessions": sorted(known)[-3000:]}
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render([e for e in state["events"] if e["ticker"] in names], names, checked), encoding="utf-8")
    high = [e for e in found if e["level"] == "高"]
    print(f"{len(found)} new management events, {len(high)} high")


if __name__ == "__main__":
    main()
