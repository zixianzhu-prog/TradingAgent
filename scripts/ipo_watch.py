"""Day-one watch on AI-medicine IPO filings and new listings: earlier than any screen that needs a ticker.

Peter wants companies found earlier and smaller ("新的研究领域 → 新公司 → 融到钱了"). A company is most fully described,
and least followed, in its registration statement. Each day this script searches the last 30 days of S-1, F-1 (and
amendments), 424B4 prospectuses and de-SPAC 8-Ks (Items 2.01 / 5.06) for first-person AI language ("our machine
learning", "our AI platform"), keeps health-care filers (SIC), and quotes the sentence where the company describes its
own AI. Filers without a ticker are pre-IPO and go on a watch list; when a ticker appears they are marked as now trading
and the weekly screen sends them through the usual hard filter. No model is used.

    SEC_USER_AGENT="Name email" python3 scripts/ipo_watch.py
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
import ai_medicine_universe_screen
import universe_sources

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "state/ipo-watch.json"
REPORT = ROOT / "outputs/ipo-watch.md"
WINDOW = 180   # the recent IPO cohort; each day's additions are marked "new"
# Root forms: the full-text search matches amendments (S-1/A, F-1/A) under their root form; "S-1/A" itself finds nothing.
FORMS = "S-1,F-1,424B4,8-K"
# The AI-medicine topic pairs of the market-wide screen plus first-person AI language; the quote check below then keeps
# only filers that describe AI as their own product.
QUERIES = [q for q, _ in ai_medicine_universe_screen.QUERIES] + ai_medicine_universe_screen.OWNERSHIP_QUERIES
# The company's own AI product: "our proprietary AI platform", "our machine learning models", "our AI-powered software".
# "our AI diagnostic partners" or "we rely on third-party AI providers" describe someone else's AI and do not count.
OWN_AI = re.compile(r"[^.]{0,200}\bour (?:proprietary |own )?(?:artificial intelligence|machine learning|deep learning|AI)"
                    r"(?:[- ](?:powered|enabled|based|driven))?[ -](?:platform|engine|models?|algorithms?|technology|software|systems?|tools?)\b[^.]{0,200}\.", re.I)
NOT_OWN = re.compile(r"third[- ]party|partners?\b|vendors?\b|providers?\b|licen[cs]ed from", re.I)
DESPAC_ITEMS = {"2.01", "5.06"}


def search(query: str, start: date, end: date, agent: str, fetch=mapper.http_json, max_hits: int = 200) -> list[dict]:
    hits, offset = [], 0
    while offset < max_hits:
        q = urllib.parse.urlencode({"q": query, "dateRange": "custom", "startdt": start.isoformat(), "enddt": end.isoformat(),
                                    "forms": FORMS, "from": offset})
        page = fetch(f"{mapper.EFTS}?{q}", agent).get("hits", {})
        rows = page.get("hits", [])
        hits += rows
        offset += len(rows)
        if not rows or offset >= page.get("total", {}).get("value", 0):
            break
        time.sleep(0.2)
    return hits


def listing_hits(hits: list[dict]) -> list[dict]:
    """Registration statements and prospectuses, plus only those 8-Ks that complete a de-SPAC."""
    out = []
    for h in hits:
        s = h.get("_source", {})
        form = s.get("form") or (s.get("root_forms") or [""])[0]
        if form == "8-K" and not (set(s.get("items") or []) & DESPAC_ITEMS):
            continue
        if universe_sources.is_health_sic(s.get("sics") or []):
            out.append(h)
    return out


RISK_WORDS = re.compile(r"\bmay\b|\bmight\b|\bcould\b|\brisks?\b|\bfail", re.I)


def ai_quote(text: str) -> str | None:
    """A sentence describing the company's own AI product; a plain description beats a risk-factor sentence."""
    own = [re.sub(r"\s+", " ", m.group()).strip() for m in OWN_AI.finditer(text or "")]
    own = [x for x in own if not NOT_OWN.search(x)]
    return next((x for x in own if not RISK_WORDS.search(x)), own[0] if own else None)


def current_tickers(agent: str, fetch=mapper.http_json) -> dict[str, str]:
    """CIK -> ticker today. A registration statement carries no ticker, so a company that has since listed would
    otherwise stay "pre-IPO" (Carlsmed's S-1 has none; it trades as CARL)."""
    try:
        rows = fetch("https://www.sec.gov/files/company_tickers.json", agent).values()
    except Exception:
        return {}
    return {str(int(r["cik_str"])): str(r["ticker"]).upper() for r in rows}


def build(today: date, agent: str, previous: dict, fetch=mapper.http_json, text_of=lambda url: pcr.filing_text(url, True),
          tickers: dict[str, str] | None = None) -> dict:
    start = today - timedelta(days=WINDOW)
    tickers = current_tickers(agent, fetch) if tickers is None else tickers
    hits = [h for q in QUERIES for h in listing_hits(search(q, start, today, agent, fetch))]
    known = {r["cik"]: r for r in previous.get("companies", [])}
    rows = {}
    for cik, c in mapper.aggregate(hits).items():
        filings = sorted(c.get("filings", {}).values(), key=lambda f: f.get("filed") or "", reverse=True)
        if not filings:
            continue
        latest = filings[0]
        quote = ai_quote(text_of(latest["url"]) or "")
        if not quote:
            continue   # first-person AI language is in an exhibit or a risk factor, not a description of its own product
        before = known.get(c.get("cik") or cik, {})
        ticker = c.get("ticker") or tickers.get(str(int(c["cik"]))) if c.get("cik") else c.get("ticker")
        status = "listed" if ticker else "pre-IPO"
        if ticker and before.get("status") == "pre-IPO":
            status = "now trading"
        rows[c.get("cik") or cik] = {
            "cik": c.get("cik") or cik, "company": c.get("name"), "ticker": ticker, "status": status,
            "forms": sorted({f["form"] for f in filings}), "latestFiled": latest.get("filed"), "url": latest["url"],
            "aiQuote": quote, "firstSeen": before.get("firstSeen") or today.isoformat(),
            "new": not before}
    companies = sorted(rows.values(), key=lambda r: r["latestFiled"] or "", reverse=True)          # newest filing first
    companies.sort(key=lambda r: (r["status"] != "now trading", r["status"] != "pre-IPO"))       # then: now trading, pre-IPO, listed
    return {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "windowDays": WINDOW,
            "method": __doc__.split("\n\n")[1].strip(), "companies": companies,
            "summary": {"companies": len(companies), "preIpo": sum(r["status"] == "pre-IPO" for r in companies),
                        "listed": sum(r["status"] in ("listed", "now trading") for r in companies),
                        "new": sum(r["new"] for r in companies)}}


def render(payload: dict) -> str:
    s = payload["summary"]
    status_zh = {"pre-IPO": "尚未上市", "listed": "已上市", "now trading": "刚开始交易"}
    lines = ["# AI 医疗上市观察（S-1 / F-1 / 424B4 / SPAC 合并）", "", f"生成：{payload['generatedAt']}；近 {payload['windowDays']} 天的注册文件。", "",
             f"{s['companies']} 家医疗公司在注册文件里用第一人称描述自己的 AI；尚未上市 {s['preIpo']} 家，已上市 {s['listed']} 家，本次新出现 {s['new']} 家。"
             "这是观察名单，不是推荐：已上市的会在每周筛选时进入硬过滤。", "",
             "| 状态 | 公司 | 代码 | 最新文件 | 描述自己 AI 的原文 |", "|---|---|---|---|---|"]
    for r in payload["companies"]:
        lines.append(f"| {status_zh.get(r['status'], r['status'])}{'（新）' if r['new'] else ''} | {r['company']} | {r['ticker'] or '—'} | "
                     f"[{'/'.join(r['forms'])} {r['latestFiled']}]({r['url']}) | {r['aiQuote'][:160].replace('|', '/')} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    agent = os.getenv("SEC_USER_AGENT", "")
    if "@" not in agent:
        raise SystemExit("Set SEC_USER_AGENT to your own contact (SEC fair-access policy)")
    previous = json.loads(OUTPUT.read_text(encoding="utf-8")) if OUTPUT.exists() else {}
    payload = build(date.today(), agent, previous)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"]))


if __name__ == "__main__":
    main()
