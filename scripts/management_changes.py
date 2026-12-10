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
            for e in found:
                if e["kind"] == "leave":
                    e["context"] = {"wording": wording_checks(" ".join(texts), day), "person": departing_name(e["quote"])}
                    near = nearby(recent, day)
                    e["context"]["nearby"] = near["events"]
                    sells = buys = planned = 0
                    for acc4, doc4 in near["form4"][:15]:
                        try:
                            raw4 = re.sub(r"^xsl[^/]+/", "", doc4)
                            codes = form4_codes(fetch_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc4.replace('-', '')}/{raw4}", agent))
                        except Exception:
                            continue
                        sells += codes.count("S")
                        planned += codes.count("S10b5")
                        buys += codes.count("P")
                        time.sleep(0.12)
                    e["context"]["sells"], e["context"]["buys"], e["context"]["plannedSells"] = sells, buys, planned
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

# --- context for a departure: Peter's checklist, by rule ---------------------------------------------------------
MONTHS = "january|february|march|april|may|june|july|august|september|october|november|december"
EFFECTIVE_DATE = re.compile(rf"effective (?:as of |on )?((?:{MONTHS}) \d{{1,2}}, \d{{4}})", re.I)
NEARBY_ITEMS = {"2.02": "季报", "1.02": "终止重大协议", "2.05": "重组或裁员", "2.06": "重大减值", "3.01": "退市通知", "4.02": "财报不可依赖", "1.03": "破产"}
BAD_ITEMS = {"1.02", "2.05", "2.06", "3.01", "4.02", "1.03"}
NAME_BEFORE = re.compile(r"((?:[A-Z][a-zA-Z.'\-]+ ){1,3}[A-Z][a-zA-Z'\-]+)(?:,| notified| informed| resigned| will resign| has resigned| retired| will retire| tendered| stepped| will step| advised)")


def departing_name(quote: str) -> str | None:
    m = NAME_BEFORE.search(quote)
    if not m:
        return None
    name = re.sub(r"^(?:On|Mr\.|Ms\.|Dr\.|The|Resignation of|Retirement of|Departure of)\s+", "", m.group(1)).strip()
    return name if len(name.split()) >= 2 else None


def wording_checks(text: str, filed: str) -> dict:
    """Reason, timing, successor and disagreement from the filing's own words."""
    out = {}
    if re.search(r"\bfor cause\b|\bterminated\b|\bremoved\b|\bdismiss", text, re.I):
        out["reason"] = "被解职"
    elif re.search(r"\bretire", text, re.I):
        out["reason"] = "退休"
    elif re.search(r"personal reasons|family reasons|to spend (?:more )?time with (?:his|her) family|health reasons|medical reasons", text, re.I):
        out["reason"] = "个人原因"
    elif re.search(r"\bresign|step(?:s|ped)? down", text, re.I):
        out["reason"] = "辞职"
    if re.search(r"effective immediately|immediately effective|with immediate effect", text, re.I):
        out["timing"] = "立即生效"
    else:
        dates = []
        for d in EFFECTIVE_DATE.findall(text):
            try:
                dates.append(datetime.strptime(d.title(), "%B %d, %Y").date())
            except ValueError:
                continue
        if dates:
            gap = (max(dates) - date.fromisoformat(filed)).days
            out["timing"] = f"提前 {gap} 天宣布" if gap > 14 else "两周内生效"
    if re.search(r"\b(?:interim|acting)\b", text, re.I):
        out["successor"] = "临时接任"
    elif re.search(r"search for (?:a|his|her|its) (?:successor|replacement|permanent)|(?:initiated|commenced|begun) a search", text, re.I):
        out["successor"] = "正在寻找继任者"
    elif re.search(r"\b(?:appoint|named|succeed|will (?:also )?serve as|to serve as)", text, re.I):
        out["successor"] = "已有继任安排"
    if re.search(r"not (?:the )?(?:a )?result of any disagreement|no disagreement", text, re.I):
        out["disagreement"] = "公司称没有分歧"
    return out


def nearby(recent: dict, filed: str, days: int = 30) -> dict:
    """Other filings within 30 days of the departure: earnings, bad 8-K items, offerings; insider Form 4 accessions."""
    d0 = date.fromisoformat(filed)
    events, form4 = [], []
    for i, form in enumerate(recent.get("form", [])):
        day = recent["filingDate"][i]
        gap = (date.fromisoformat(day) - d0).days
        if abs(gap) > days:
            continue
        items = (recent.get("items") or [""] * (i + 1))[i] if i < len(recent.get("items") or []) else ""
        if form.startswith("8-K"):
            for code in re.findall(r"\d\.\d\d", items):
                if code in NEARBY_ITEMS:
                    events.append({"date": day, "what": NEARBY_ITEMS[code], "bad": code in BAD_ITEMS})
        elif form.startswith(("424B", "S-3", "S-1")):
            events.append({"date": day, "what": "发行或注册（可能融资）", "bad": True})
        elif form.startswith("NT 10"):
            events.append({"date": day, "what": "财报延迟", "bad": True})
        elif form == "4":
            form4.append((recent["accessionNumber"][i], recent["primaryDocument"][i]))
    seen, uniq = set(), []
    for e in events:
        if (e["date"], e["what"]) not in seen:
            seen.add((e["date"], e["what"]))
            uniq.append(e)
    return {"events": uniq, "form4": form4}


def form4_codes(xml: str) -> list[str]:
    """Open-market purchases (P) and sales (S) in one Form 4; grants, exercises and tax withholding are ignored. A sale
    in a filing that cites a Rule 10b5-1 plan or a sale to cover taxes on vesting is returned as 'S10b5' (set up in
    advance or mechanical, weaker evidence)."""
    flag = re.search(r"<aff10b5One>\s*(\w+)\s*</aff10b5One>", xml or "")      # the Form 4 checkbox (since 2023)
    tax = bool(re.search(r"sell[- ]to[- ]cover|tax withholding|satisfy (?:the )?(?:tax|withholding)", xml or "", re.I))
    planned = (flag.group(1).lower() in ("1", "true") if flag else bool(re.search(r"10b5-1", xml or "", re.I))) or tax
    codes = [c for c in re.findall(r"<transactionCode>\s*([A-Z])\s*</transactionCode>", xml or "") if c in ("P", "S")]
    return ["S10b5" if c == "S" and planned else c for c in codes]


# Points per signal, fixed from the 2021-2023 half of the departure backtest only (outputs/departure-backtest.md) and
# checked on 2024-2025: integer weights by severity, not fitted magnitudes. Founder, scientist and insider-trade points
# are priors (the backtest could not measure them).
NEARBY_POINTS = {"退市或不符合上市标准通知": 3, "退市通知": 3, "破产": 3, "财报不可依赖": 3, "财报延迟": 2, "发行或注册（可能融资）": 1,
                 "终止重大协议": 1, "重组或裁员": 1, "重大减值": 1}
TIERS = ((0, "像有序交接", "低风险"), (2, "需复核", "中风险"))     # score <= 0 low, 1-2 medium, 3+ high


def assess(event: dict, ctx: dict, roster: list[dict], prior_leaves: int) -> dict:
    """Peter's checklist as a points score; the verdict is a review priority for a human, not a call on the company.
    Backtest (2021-2025, 724 CEO/CFO/president departures): the high tier did clearly worse over the next 3 and 6 months
    in both halves; low vs medium held in 2021-2023 but not clearly in 2024-2025."""
    red, green, notes, score = [], [], [], 0
    def add(points, text):
        nonlocal score
        score += points
        (red if points > 0 else green).append(f"{text}（{points:+d}）")
    w = ctx.get("wording", {})
    reason, timing, succ = w.get("reason"), w.get("timing"), w.get("successor")
    if reason == "被解职":
        add(1, "被解职")
    elif reason == "退休":
        add(-1, "退休")
    elif reason:
        notes.append(reason)
    if timing in ("立即生效", "两周内生效"):
        add(1, timing)
    elif timing:
        add(-1, timing)
    if succ in ("临时接任", "正在寻找继任者"):
        add(1, succ)
    elif succ:
        add(-1, succ)
    if w.get("disagreement"):
        # Backtest: departures with the "no disagreement" sentence did worse (6-month median -27.5% vs -17.0%, 103 vs 621); it follows resignations, not dismissals, and comes with twice the share of nearby delisting notices (17% vs 9%).
        add(1, "特别声明没有分歧（回测中更差）")
    for what in sorted({e["what"] for e in ctx.get("nearby", []) if e["bad"]}):
        add(NEARBY_POINTS.get(what, 1), f"前后 30 天有{what}")
    plain = [e for e in ctx.get("nearby", []) if not e["bad"]]
    if plain:
        notes.append("前后 30 天有" + "、".join(sorted({e["what"] for e in plain})))
    if prior_leaves:
        add(1, f"近 180 天另有 {prior_leaves} 人离任")
    name = ctx.get("person")
    if name:
        last = name.split()[-1].lower()
        hit = next((p for p in roster if last in p.get("name", "").lower()), None)
        if hit and hit.get("founder"):
            add(1, "离任者是创始人")
        elif hit and hit.get("scientist"):
            add(1, "离任者是核心科学家")
    founders = [p["name"] for p in roster if p.get("founder") and (not name or name.split()[-1].lower() not in p["name"].lower())]
    if founders:
        notes.append("仍在名单的创始人：" + "、".join(founders[:3]))
    sells, buys = ctx.get("sells", 0), ctx.get("buys", 0)
    if sells:
        add(1, f"前后 30 天内部人公开市场卖出 {sells} 笔（未注明 10b5-1 计划或代扣税）")
    if ctx.get("plannedSells"):
        notes.append(f"前后 30 天按 10b5-1 预设计划或为缴税卖出 {ctx['plannedSells']} 笔")
    if buys:
        add(-1, f"前后 30 天内部人买入 {buys} 笔")
    verdict, tier = next(((v, t) for cut, v, t in TIERS if score <= cut), ("需重点复核", "高风险"))
    return {"red": red, "green": green, "notes": notes, "verdict": verdict, "tier": tier, "score": score}


def context_text(e: dict) -> str:
    a = e.get("assessment")
    if not a:
        return "—"
    return a["verdict"] + ("：" + "、".join(a["red"][:3]) if a["red"] else "：" + "、".join(a["green"][:3]) if a["green"] else "")


def render(events: list[dict], names: dict, checked: str) -> str:
    lines = ["# 管理层变化", "",
             f"检查时间：{checked}。关注 {len(names)} 家（单子、真实持仓和深审队列），近 {LOOKBACK_DAYS} 天。来源：8-K Item 5.02 原文、"
             "Form 3（新任高管或董事的首次申报）、公司官网管理层页面。只按措辞分类，原文逐字引用；"
             "CEO、CFO、总裁离任为\"高\"，会重新打开治理门槛，需人工读原文。", ""]
    if not events:
        return "\n".join(lines + ["近期没有管理层变化。"]) + "\n"
    order = {"高": 0, "中": 1, "低": 2}
    lines += ["| 日期 | 公司 | 关注原因 | 级别 | 变化 | 背景核查 | 来源 | 原文 |", "|---|---|---|---|---|---|---|---|"]
    for e in sorted(events, key=lambda e: (order[e["level"]], e["date"]), reverse=False):
        lines.append(f"| {e['date']} | {e['ticker']} | {names.get(e['ticker'], '—')} | {e['level']} | {KIND[e['kind']]} | "
                     f"{context_text(e)} | [{e['source']}]({e['url']}) | {e['quote'].replace('|', '/')} |")
    leaves = [e for e in events if e.get("assessment")]
    if leaves:
        lines += ["", "## 离任背景核查（按 Peter 的清单）", "",
                  "离任不等于公司变差。每条离任都按同一张清单检查：退休还是辞职或解职；立即生效还是提前宣布；有没有继任者；"
                  "公司是否说明没有分歧；前后 30 天有没有季报、融资、重组、退市通知等事件；近 180 天是否多人离任；离任者是不是创始人或核心科学家；"
                  "前后 30 天内部人有没有公开市场买卖（只算 Form 4 的 P/S，不算授予、行权和代扣税）。结论只是复核优先级，不是对公司的判断。", ""]
        for e in leaves:
            a = e["assessment"]
            lines.append(f"- **{e['ticker']} {e['date']}（{a['verdict']}）**：{e['quote'][:200]}")
            lines.append(f"  - 风险信号：{'；'.join(a['red']) or '无'}")
            lines.append(f"  - 缓和信号：{'；'.join(a['green']) or '无'}")
            if a["notes"]:
                lines.append(f"  - 其他：{'；'.join(a['notes'])}")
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
    roster = load(ROOT / "state/key-people.json", {}).get("companies", {})
    for e in events.values():
        if e["kind"] == "leave" and "context" in e:
            people = (roster.get(e["ticker"]) or {}).get("people", []) if isinstance(roster, dict) else []
            prior = sum(1 for x in events.values() if x["ticker"] == e["ticker"] and x["kind"] == "leave" and x["id"] != e["id"]
                        and 0 <= (date.fromisoformat(e["date"]) - date.fromisoformat(x["date"])).days <= 180)
            e["assessment"] = assess(e, e["context"], people, prior)
    checked = datetime.now(timezone.utc).isoformat(timespec="seconds")
    state = {"checkedAt": checked, "events": sorted(events.values(), key=lambda e: (e["date"], e["ticker"]), reverse=True),
             "readAccessions": sorted(known)[-3000:]}
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render([e for e in state["events"] if e["ticker"] in names], names, checked), encoding="utf-8")
    high = [e for e in found if e["level"] == "高"]
    print(f"{len(found)} new management events, {len(high)} high")


if __name__ == "__main__":
    main()
