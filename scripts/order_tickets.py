"""Order tickets: turn the research into a concrete, reviewable suggestion per company.

Each ticket answers: what to do (buy / starter / wait / avoid), at what limit price, how big,
when to add, and what would prove the thesis wrong. Every rule is fixed and the same for each
company; nothing here places an order (paper trading only, a person approves every ticket).

Sources, all already produced by the pipeline:
  state/ai-medicine-top5.json         ranking, Serenity decision and tier, order range, open events, falsifiers
  state/ai-medicine-financial-scenarios.json   bull case (for the trim cue)
  state/small-cap-stage.json          cash runway (financing risk)
  state/event-revalidation.json       open re-check tasks, FDA rejection letters
  state/early-signals.json            key departures, insider buys
  state/pharma-deals-ind.json         IND clearances and big-pharma deals (scale-up cues)
  prices (yfinance)                   worst single day in 6 months, 60-day average dollar volume

Sizing follows the Serenity position-sizing and risk skill files (~/.codex/skills/aleabit-*):
  starter 1% (0.5-1% for small caps) / standard 5% / cap 10% per name, scale only on validation
  (earnings, customer or deal disclosure), never on price; halve if a -20% day happened in the
  last 6 months (the skill's drawdown budget); never more than 2% of a day's trading; cash runway
  under 12 months caps the position at a starter; no tight stops: the exit is a broken thesis.

    ai-fund-lab/.venv/bin/python scripts/order_tickets.py --portfolio 100000
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
from statistics import median
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RANKING = ROOT / "state/ai-medicine-top5.json"
FINANCIALS = ROOT / "state/ai-medicine-financial-scenarios.json"
SMALL_CAPS = ROOT / "state/small-cap-stage.json"
EVENTS = ROOT / "state/event-revalidation.json"
EARLY = ROOT / "state/early-signals.json"
DEALS = ROOT / "state/pharma-deals-ind.json"
WATCHLIST = ROOT / "trend-agent/event-watchlist.json"
OUTPUT = ROOT / "state/order-tickets.json"
REPORT = ROOT / "outputs/order-tickets.md"

STARTER, SMALL_STARTER, STANDARD, CAP = 0.01, 0.005, 0.05, 0.10
DRAWDOWN_DAY, ADV_SHARE, RUNWAY_MONTHS, POLICY_RETURN = -0.20, 0.02, 12, 0.12


def read(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def tier_of(row: dict) -> str:
    """Serenity's own tier word from the memo verdict; 'starter' unless it says standard."""
    text = str((row.get("serenityVerdict") or {}).get("tier") or "").lower()
    return "standard" if text.startswith("standard") else "starter"


def bull_price(financial: dict) -> float | None:
    """Today's price at which even the bull case only earns the 12% policy return."""
    model = financial.get("scenario_model") or {}
    bull = (model.get("cases") or {}).get("bull") or {}
    shares, equity = financial.get("shares"), bull.get("terminal_equity_value_m")
    if not shares or not equity:
        return None
    years = model.get("horizon_years") or 5
    return round(equity * 1e6 / (bull.get("diluted_share_factor") or 1) / (1 + POLICY_RETURN) ** years / shares, 2)


def price_risk(tickers: list[str]) -> dict[str, dict]:
    import yfinance as yf

    out = {}
    frame = yf.download(tickers, period="7mo", auto_adjust=False, progress=False, group_by="ticker", threads=True)
    for t in tickers:
        try:
            sub = (frame[t] if len(tickers) > 1 else frame).dropna(subset=["Close"])
            daily = sub["Close"].pct_change().dropna().tail(126)
            out[t] = {"worstDay": round(float(daily.min()), 3), "advUsd": float((sub["Close"] * sub["Volume"]).tail(60).mean()),
                      "price": round(float(sub["Close"].iloc[-1]), 2), "priceDate": str(sub.index[-1].date())}
        except Exception:
            continue
    return out


def context_prices(tickers: list[str]) -> dict:
    """Adjusted closes on common trading dates; missing histories stay unavailable."""
    import yfinance as yf
    try:
        frame = yf.download(tickers, period="5mo", auto_adjust=True, progress=False,
                            group_by="ticker", threads=True)
        series = {}
        for t in tickers:
            try:
                sub = frame[t] if len(tickers) > 1 else frame
                series[t] = sub["Close"].dropna()
            except (KeyError, TypeError):
                continue
        return series
    except Exception:
        return {}


def market_context(ticker: str, peers: list[str], prices: dict) -> dict:
    result = {}
    for days in (20, 60):
        stock, benchmark = prices.get(ticker), prices.get("XBI")
        returns = {}
        if stock is not None and benchmark is not None:
            common = stock.index.intersection(benchmark.index).sort_values()
            if len(common) > days:
                start, end = common[-days - 1], common[-1]
                for name in [ticker, "XBI"] + [p for p in peers if p != ticker and p != "XBI"]:
                    values = prices.get(name)
                    if values is not None and start in values.index and end in values.index:
                        a, b = float(values.loc[start]), float(values.loc[end])
                        if a > 0:
                            returns[name] = b / a - 1
                peer_returns = [returns[p] for p in peers if p != ticker and p != "XBI" and p in returns]
                result[str(days)] = {"stockReturn": returns.get(ticker), "xbiReturn": returns.get("XBI"),
                                     "peerMedianReturn": median(peer_returns) if peer_returns else None,
                                     "peerCount": len(peer_returns), "startDate": str(start)[:10], "endDate": str(end)[:10]}
                stock_return, xbi = returns.get(ticker), returns.get("XBI")
                result[str(days)]["assessment"] = ("与板块同跌" if xbi < 0 and stock_return >= xbi - 0.10 else "个股单独下跌") if stock_return is not None and xbi is not None and stock_return < 0 else "无法判断下跌归因"
                continue
        result[str(days)] = {"stockReturn": None, "xbiReturn": None, "peerMedianReturn": None,
                             "peerCount": 0, "assessment": "行情不足，无法判断"}
    return result


def recent_company_news(company: str, ticker: str, today: date, path: Path | None = None) -> tuple[list, str]:
    path = path or ROOT / "trend-agent/state/daily-news.db"
    if not path.exists():
        return [], "unavailable"
    try:
        with sqlite3.connect(f"file:{path}?mode=ro", uri=True) as db:
            rows = db.execute("SELECT title, url, published_at FROM articles WHERE substr(published_at,1,10) >= ? AND substr(published_at,1,10) <= ?", ((today - timedelta(days=CONTEXT_DAYS)).isoformat(), today.isoformat())).fetchall()
        terms = [x for x in (company, ticker) if x]
        found = [{"title": title, "url": url, "date": published[:10]} for title, url, published in rows
                 if any(re.search(r"(?<![\w])" + re.escape(term) + r"(?![\w])", title, re.I) for term in terms)]
        return found, "ok"
    except sqlite3.Error:
        return [], "unavailable"


def recent_8k(ticker: str, today: date) -> tuple[list, str]:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        return [], "unavailable"
    try:
        import beneficiary_mapper as mapper
        mapping = read(ROOT / "state/sec-company-tickers.json", {})
        cik = next((v["cik_str"] for v in mapping.values() if v.get("ticker", "").upper() == ticker.upper()), None)
        if cik is None:
            return [], "unavailable"
        recent = mapper.http_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json", agent)["filings"]["recent"]
        found = []
        for i, form in enumerate(recent.get("form", [])):
            day = recent["filingDate"][i]
            if form not in ("8-K", "8-K/A", "6-K", "6-K/A") or not ((today - timedelta(days=CONTEXT_DAYS)).isoformat() <= day <= today.isoformat()):
                continue
            accession = recent["accessionNumber"][i].replace("-", "")
            items = (recent.get("items") or [])[i] if i < len(recent.get("items") or []) else ""
            found.append({"title": f"{form} ({items or 'Item 未提供'})", "items": items,
                          "date": day, "url": f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession}/{recent['primaryDocument'][i]}"})
        return found, "ok"
    except Exception:
        return [], "unavailable"


GUIDANCE_WORD = re.compile(r"\b(?:guidance|outlook|now expects|full[- ]year (?:\d{4} )?(?:\w+ ){0,3}range)\b", re.I)
GUIDANCE_DIRECTION = (   # first match wins: a cut outranks a raise in the same sentence
    ("lowered", re.compile(r"\b(?:lower(?:s|ed|ing)?|reduc(?:es|ed|ing)|cut(?:s|ting)?)\b", re.I)),
    ("raised", re.compile(r"\b(?:rais(?:es|ed|ing)|increas(?:es|ed|ing)|boost(?:s|ed)?)\b", re.I)),
    ("withdrawn", re.compile(r"\b(?:withdr[ae]w(?:s|n|ing)?|suspend(?:s|ed|ing)?|discontinu(?:es|ed|ing) providing)\b", re.I)),
    ("narrowed", re.compile(r"\bnarrow(?:s|ed|ing)?\b", re.I)),
    ("upper end", re.compile(r"\bupper end\b", re.I)),
    ("reaffirmed", re.compile(r"\b(?:reaffirm(?:s|ed|ing)?|reiterat(?:es|ed|ing)|maintain(?:s|ed|ing)?)\b", re.I)),
)
GUIDANCE_ZH = {"raised": "上调全年指引", "lowered": "下调全年指引", "withdrawn": "撤回全年指引", "narrowed": "收窄全年指引", "upper end": "预计达到指引上沿", "reaffirmed": "维持全年指引"}


GUIDANCE_NEAR = 80     # a direction word before the guidance word may sit this far from it in the same clause
GUIDANCE_AFTER = 30    # after it, only a short gap ("guidance range narrowed and lowered")
NOT_A_DIRECTION = re.compile(r"^\W*(?:end|half|portion|bound|than|average|share|tax|interest|borrowing|cost|debt|the risk|and upper|or upper|\$)", re.I)
EXPENSE = re.compile(r"\b(?:expenses?|opex|r&d|sg&a|costs?|loss(?:es)?|burn|tax|interest|borrowing|debt|share count|capital expenditures?|capex|leverage|"
                     r"spend(?:ing)?|cash (?:outflow|use)|free cash|salar(?:y|ies)|wages|benefits)\b", re.I)
TOP_LINE = re.compile(r"\b(?:revenues?|sales|top[- ]line)\b", re.I)
NEGATED = re.compile(r"\b(?:not|n't|no longer|without|never)\b[^.;]{0,20}$", re.I)
QUARTERLY = re.compile(r"\b(?:quarter(?:ly)?|[1-4]Q|Q[1-4])\b", re.I)
ANNUAL = re.compile(r"\b(?:full[- ]year|annual|fiscal(?: year)?|year|20\d\d)\b", re.I)
CLAUSE_BREAK = re.compile(r";|\s(?:while|although|whereas|but|as well as|despite)\s", re.I)


def _direction_hits(sentence: str):
    """(direction, top_line) for each direction word that is about full-year guidance itself: in the same clause as a
    guidance word (before it, or right after it), not negated, not part of a fixed phrase ("lower end", "lower share
    count", "reducing the risk"), not about expenses, spending or losses (a cut to expense guidance is not a guidance
    cut) and not about a quarter only. A raise to the lower end of a range is still a raise."""
    anchors = [m.span() for m in GUIDANCE_WORD.finditer(sentence)]
    breaks = [m.start() for m in CLAUSE_BREAK.finditer(sentence)]
    for direction, pattern in GUIDANCE_DIRECTION:
        for hit in pattern.finditer(sentence):
            if direction in ("lowered", "raised") and NOT_A_DIRECTION.match(sentence[hit.end():hit.end() + 12]):
                continue
            if NEGATED.search(sentence[max(0, hit.start() - 30):hit.start()]):
                continue
            near = [(gs, ge) for gs, ge in anchors
                    if (0 <= gs - hit.end() <= GUIDANCE_NEAR or 0 <= hit.start() - ge <= GUIDANCE_AFTER)
                    and not any(min(gs, hit.start()) < b < max(ge, hit.end()) for b in breaks)]
            if not near:
                continue
            gs, ge = min(near, key=lambda g: abs(g[0] - hit.start()))
            lo, hi = min(gs, hit.start()), max(ge, hit.end())
            span = sentence[lo:hi]
            wide = sentence[max(0, lo - 25):hi + 40]
            top = bool(TOP_LINE.search(wide))
            if direction in ("lowered", "raised") and EXPENSE.search(wide) and not TOP_LINE.search(span):
                continue
            if QUARTERLY.search(wide) and not ANNUAL.search(span):
                continue
            yield direction, top, hit


MONEY_RANGE = r"\$\s?([\d,.]+)\s?(?:million|billion|[MB])?\s?(?:to|-|–|—)\s?\$?\s?([\d,.]+)"
RANGE_UPDATE = re.compile(r"(?:updat|revis)\w*[^.]{0,80}?(?:guidance|outlook)[^$]{0,120}?" + MONEY_RANGE +
                          r"[^$]{0,200}?(?:prior|previous(?:ly)?|from)[^$]{0,60}?" + MONEY_RANGE, re.I)


def _range_update(text: str) -> dict | None:
    """'Updating full-year revenue guidance to $49 to $51 million ... prior guidance of $48 to $50 million': both
    ends moved the same way gives the direction; mixed or equal ends abstain."""
    for m in RANGE_UPDATE.finditer(text):
        try:
            new_lo, new_hi, old_lo, old_hi = (float(x.replace(",", "").rstrip(".")) for x in m.groups())
        except ValueError:
            continue
        if new_lo > old_lo and new_hi > old_hi:
            direction = "raised"
        elif new_lo < old_lo and new_hi < old_hi:
            direction = "lowered"
        else:
            continue
        return {"direction": direction, "quote": m.group(0)[:400].strip(), "top": bool(TOP_LINE.search(m.group(0)))}
    return None


def guidance_from_text(text: str) -> dict | None:
    """The earnings release's own guidance sentence and its direction, by wording only (no model). The quote is kept
    verbatim so a reader can check it; a direction is only a pointer to what to read, not a verdict on the business.
    The strongest direction anywhere in the release wins (a headline "Raises guidance" beats a body "reaffirms").
    Revenue guidance outranks other lines (a revenue raise with an EPS cut reads as raised); a cut outranks a raise
    on the same line. Among sentences with that direction a body sentence (with "expects" or a range) is quoted first."""
    text = re.sub(r"\s+", " ", text or "")
    head = re.search(r"Exhibit 99\.\d+\s*", text[:400])
    text = text[head.end():] if head else text
    rank = {d: i for i, (d, _) in enumerate(GUIDANCE_DIRECTION)}
    found = []
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z•“\"])|•", text):
        if not GUIDANCE_WORD.search(sentence) or re.search(r"forward-looking|safe harbor", sentence, re.I) or sentence.rstrip().endswith("?"):
            continue   # a question (an analyst on a call transcript) is not the company's guidance
        hits = list(_direction_hits(sentence))
        if not hits:
            continue
        direction, top, hit = min(hits, key=lambda h: (rank[h[0]] >= 3, not h[1], rank[h[0]]))
        body = bool(re.search(r"\bexpects?\b|\brange\b", sentence, re.I))
        start = max(0, hit.start() - 160)
        start = sentence.rfind(" ", 0, start) + 1 if start else 0
        key = (rank[direction] >= 3, not top, rank[direction], not body)
        found.append((key, {"direction": direction, "quote": sentence[start:start + 400].strip()}))
    moved = _range_update(text)
    if moved:
        found.append(((rank[moved["direction"]] >= 3, not moved["top"], rank[moved["direction"]], False),
                      {"direction": moved["direction"], "quote": moved["quote"]}))
    return min(found, key=lambda f: f[0])[1] if found else None


def earnings_guidance(filings: list[dict]) -> dict | None:
    agent = os.environ.get("SEC_USER_AGENT")
    reports = [f for f in filings if "2.02" in (f.get("items") or "") or (f.get("title") or "").startswith("6-K")]
    if not agent or not reports:
        return None
    try:
        import html as htmlmod
        import beneficiary_mapper as mapper
        for f in sorted(reports, key=lambda f: f["date"], reverse=True):
            base = f["url"].rsplit("/", 1)[0]
            names = [i["name"] for i in mapper.http_json(base + "/index.json", agent)["directory"]["item"]
                     if re.search(r"ex[-_a-z]{0,3}99", i["name"], re.I) and i["name"].endswith((".htm", ".html"))]
            for name in names:
                raw = mapper.http_text(f"{base}/{name}", agent)
                found = guidance_from_text(htmlmod.unescape(re.sub(r"<[^>]+>", " ", raw)))
                if found:
                    return {**found, "date": f["date"], "url": f"{base}/{name}"}
    except Exception:
        return None
    return None


CHASE_MOVE = 0.15   # guidance_drop_backtest: raised guidance then +15% vs XBI in 20 days -> median -19% vs XBI over a year (base -8%)


def chase_check(tickets: list[dict], today: date, prices: dict | None = None) -> None:
    """Warn on buy/wait tickets that just raised guidance and then ran up 15%+ against XBI: historically the worst
    bucket (outputs/guidance-drop-backtest.md). A warning only; it does not change the action."""
    names = [x["ticker"] for x in tickets if x["action"] in ("buy", "wait")]
    if not names or not os.environ.get("SEC_USER_AGENT"):
        return
    prices = prices if prices is not None else context_prices(list(dict.fromkeys(names + ["XBI"])))
    for x in tickets:
        if x["action"] not in ("buy", "wait"):
            continue
        m = market_context(x["ticker"], [], prices).get("20") or {}
        if m.get("stockReturn") is None or m.get("xbiReturn") is None or m["stockReturn"] - m["xbiReturn"] < CHASE_MOVE:
            continue
        filings, _ = recent_8k(x["ticker"], today)
        g = earnings_guidance(filings)
        if g and g["direction"] == "raised":
            x["chaseWarning"] = {"move20": round(m["stockReturn"] - m["xbiReturn"], 4), "guidance": g,
                                 "note": "上调指引后 20 个交易日相对 XBI 涨了 15% 以上；历史上这一档之后 12 个月比其他上调事件差（多重检验校正后的结论见 outputs/backtest-ledger.md）"
                                         "（outputs/guidance-drop-backtest.md），不要追涨"}


def context_summary(context: dict) -> str:
    def pct(value):
        return "数据不足" if value is None else f"{value:+.1%}"
    parts = []
    for days in ("20", "60"):
        row = context["market"][days]
        parts.append(f"{days}交易日：个股{pct(row['stockReturn'])}、XBI {pct(row['xbiReturn'])}、同行中位数{pct(row['peerMedianReturn'])}（{row['assessment']}）")
    filings, news = context["filings"], context["news"]
    if not filings and not news and context["filingsStatus"] == context["newsStatus"] == "ok":
        parts.append(f"近{CONTEXT_DAYS}天没有公司公告或新闻")
    else:
        parts.append(f"近{CONTEXT_DAYS}天：8-K {len(filings)}条，新闻 {len(news)}条" + ("（部分来源不可用）" if "unavailable" in (context["filingsStatus"], context["newsStatus"]) else ""))
    g = context.get("guidance")
    if g:
        parts.append(f"{g['date']} 季报{GUIDANCE_ZH[g['direction']]}（原文：{g['quote']}）")
    return "；".join(parts) + "。"


def flip_points(o: dict, rnpv: dict | None) -> list[str]:
    """What would have to change for today's call to flip: the assumption a reader should argue with."""
    if not o or not o.get("price") or not o.get("upper"):
        return []
    out, price, upper = [], o["price"], o["upper"]
    if o.get("impliedGrowth") is not None and o.get("baseGrowth") is not None:
        room = o["baseGrowth"] - o["impliedGrowth"]
        if room >= 0:
            out.append(f"base-case growth can fall {room * 100:.1f} points a year (from {o['baseGrowth']:.1%} to {o['impliedGrowth']:.1%}) "
                       "before today's price leaves the range")
            # The policy price is proportional to the terminal multiple.
            out.append(f"the terminal sales multiple can shrink {1 - price / upper:.0%} before the price leaves the range")
        else:
            out.append(f"base-case growth would have to be {-room * 100:.1f} points a year higher ({o['impliedGrowth']:.1%}) to justify today's price")
    elif o.get("method") == "rNPV" and (rnpv or {}).get("impliedPeakSalesM"):
        out.append(f"the call flips if you believe peak sales of the lead asset below ${rnpv['impliedPeakSalesM']:,.0f}M "
                   "(what today's price implies)")
    return out


def small_cap_rows(covered: set[str]) -> list[dict]:
    """Small caps (Peter's under-$1B list) enter the tickets once they have a citation-checked Serenity memo and a
    usable rNPV range; the same rules apply (watch -> starter at most, small-cap and runway caps)."""
    rnpv = {r["ticker"]: r for r in read(ROOT / "state/rnpv-valuations.json", {}).get("companies", [])}
    small = {r["ticker"]: r for r in read(SMALL_CAPS, {}).get("companies", [])}
    status = read(ROOT / "state/serenity-review-status.json", {}).get("companies", {})
    assess = {r["ticker"]: r for r in read(ROOT / "state/serenity-auto-assessments.json", {}).get("companies", [])}
    gates = {r["ticker"]: r for r in read(ROOT / "state/serenity-gate-results.json", {}).get("companies", [])}
    verdicts = {r["ticker"]: r for r in read(ROOT / "state/serenity-claude-verdicts.json", {}).get("companies", [])}
    events: dict[str, list] = {}
    for task in read(EVENTS, {}).get("revalidationTasks", []):
        events.setdefault(task["ticker"], []).append({"title": task["title"]})
    rows = []
    for t, r in rnpv.items():
        reviewed = (status.get(t, {}).get("claudeMemo") == "citation-checked"
                    and "-claude-" in str(assess.get(t, {}).get("review_path", "")))
        if t in covered or t not in small or not r.get("rangeUsable") or not reviewed:
            continue
        g = gates.get(t, {})
        rows.append({"ticker": t, "company": small[t]["company"], "rank": None, "serenityReviewed": True,
                     "gateDecision": g.get("decision", "unreviewed"), "evidence": g.get("substantiatedScore", 0),
                     "openEvents": events.get(t, []), "lowEvidence": False, "orderRange": dict(r["orderRange"]),
                     "rnpv": {"phase": r.get("phase"), "impliedPeakSalesM": r.get("impliedPeakSalesM"), "platform": bool(r.get("netCashOnly"))},
                     "serenityVerdict": verdicts.get(t), "falsifiers": [], "source": "small-cap"})
    return rows


def queue_rows(covered: set[str], financials: dict) -> list[dict]:
    """Deep-review companies (AI, chosen by candidate_filter) outside the ranked list. Before this they never reached the
    tickets even when research-ready with a valuation model, so a sub-$1B company could not be ordered. Same rules: the
    range comes from the 5-year scenario model (else a usable rNPV range), and the Serenity verdict caps the action."""
    from build_top5_brief import order_range
    queue = read(ROOT / "state/candidate-filter.json", {}).get("deepReview", [])
    companies = read(ROOT / "state/candidate-filter.json", {}).get("companies", {})
    rnpv = {r["ticker"]: r for r in read(ROOT / "state/rnpv-valuations.json", {}).get("companies", [])}
    status = read(ROOT / "state/serenity-review-status.json", {}).get("companies", {})
    assess = {r["ticker"]: r for r in read(ROOT / "state/serenity-auto-assessments.json", {}).get("companies", [])}
    gates = {r["ticker"]: r for r in read(ROOT / "state/serenity-gate-results.json", {}).get("companies", [])}
    verdicts = {r["ticker"]: r for r in read(ROOT / "state/serenity-claude-verdicts.json", {}).get("companies", [])}
    events: dict[str, list] = {}
    for task in read(EVENTS, {}).get("revalidationTasks", []):
        events.setdefault(task["ticker"], []).append({"title": task["title"]})
    rows = []
    for t in queue:
        if t in covered:
            continue
        r = rnpv.get(t) or {}
        o = order_range(financials[t]) if financials.get(t) else None
        if not o and r.get("rangeUsable"):
            o = dict(r["orderRange"])
        reviewed = (status.get(t, {}).get("claudeMemo") == "citation-checked"
                    and "-claude-" in str(assess.get(t, {}).get("review_path", "")))
        g = gates.get(t, {})
        rows.append({"ticker": t, "company": (companies.get(t) or {}).get("company", t), "rank": None, "serenityReviewed": reviewed,
                     "gateDecision": g.get("decision", "unreviewed"), "evidence": g.get("substantiatedScore", 0),
                     "openEvents": events.get(t, []), "lowEvidence": False, "orderRange": o,
                     "rnpv": {"phase": r.get("phase"), "impliedPeakSalesM": r.get("impliedPeakSalesM"), "platform": bool(r.get("platform"))} if r else None,
                     "serenityVerdict": verdicts.get(t), "falsifiers": [], "source": "deep-review queue"})
    return rows


def growth_trends(tickers: list[str]) -> dict:
    """Fiscal-year revenue growth trend from cached SEC companyfacts (scripts/backtest_order_rule.py)."""
    import backtest_order_rule as bt
    out = {}
    for t in tickers:
        path = ROOT / f"state/serenity-source-cache/xbrl/companyfacts-{t}.json"
        if path.exists():
            out[t] = bt.growth_trend(json.loads(path.read_text(encoding="utf-8")))
    return out


def next_earnings(ticker: str, watch: dict, today: date, fallback: dict | None = None) -> str | None:
    for company in watch.get("companies", []):
        if company["ticker"] == ticker:
            for e in company.get("events", []):
                if e.get("type") == "earnings" and e.get("date") and e["date"] >= today.isoformat():
                    return e["date"]
    # Not in the hand-kept watchlist: the market-data calendar's estimate (earnings_calendar), if it is in the future.
    day = (fallback or {}).get(ticker)
    return day if day and day >= today.isoformat() else None


def earnings_calendar(tickers: list[str]) -> dict:
    """Next earnings date per ticker from the yfinance calendar (an estimate until the company confirms it)."""
    out = {}
    try:
        import yfinance as yf
    except ImportError:
        return out
    for t in dict.fromkeys(tickers):
        try:
            days = (yf.Ticker(t).calendar or {}).get("Earnings Date") or []
            if days:
                out[t] = min(days).isoformat()
        except Exception:
            continue
    return out


# Filings and news window for a below-floor ticket: covers the 20-trading-day return window (about 28 calendar days)
# plus the days before it, so an earnings 8-K that started the drop is not just outside the window (CAI, 11-04 vs 12-07).
CONTEXT_DAYS = 45
DILUTION_FLAG = 0.30  # equity raised in 24 months / market value (scripts/equity_raises.py)


def recent_crls(crl: dict, today: date, days: int = 365) -> dict[str, list[dict]]:
    """FDA rejection letters to listed companies in the last year, with the severity graded from the letter."""
    since = (today - timedelta(days=days)).isoformat()
    out: dict[str, list[dict]] = {}
    for r in crl.get("rows", []):
        t = (r.get("listed") or {}).get("ticker")
        if t and (r.get("issued") or "") >= since:
            out.setdefault(t, []).append({"issued": r["issued"], "severity": r.get("severity"), "drug": r.get("drug"),
                                          "quote": r.get("newTrialQuote")})
    return out


def patent_liens(uspto: dict) -> dict[str, list[tuple[str, str]]]:
    """Lender and latest recorded date per company, from USPTO security-interest assignments."""
    out: dict[str, list[tuple[str, str]]] = {}
    for c in uspto.get("companies", []):
        latest: dict[str, str] = {}
        for r in c.get("securityInterests", []):
            latest[r["assignee"]] = max(latest.get(r["assignee"], ""), (r.get("recordedAt") or "")[:10])
        if latest:
            out[c["ticker"]] = sorted(latest.items(), key=lambda x: x[1], reverse=True)
    return out


def refresh_range(o: dict, risk: dict, range_date: str | None) -> dict:
    """Re-place a newer price in the order range. Upper and floor come from the scenarios only, so they hold;
    the scenario returns stay as computed at the range's price date."""
    price, day = risk.get("price"), risk.get("priceDate")
    if not o or not o.get("upper") or not price or not day or (range_date and day <= range_date):
        return {**o, "priceDate": range_date} if o else o
    upper, floor = o["upper"], o.get("floor") or 0
    status = ("below-floor" if price <= floor else "in-range" if price <= upper
              else "at-top" if price / upper - 1 < 0.01 else "above")
    out = {**o, "price": round(price, 2), "status": status, "gapToUpper": round(price / upper - 1, 3), "priceDate": day}
    if o.get("method") == "net cash" and o.get("sharesM"):
        # What the market pays for the pipeline and platform moves with the price.
        ev = (price - upper) * o["sharesM"]
        out["pipelineValueM"] = round(ev, 0)
        out["pipelineBurnYears"] = round(ev / o["burnPerYearM"], 1) if o.get("burnPerYearM") else None
    return out


# Drug-discovery platforms: revenue is partner payments and the value sits in many early assets, so neither a sales multiple
# nor a one-asset rNPV gives a usable range. The ticket states what today's price implies instead.
PLATFORMS = {"RXRX", "ABCL"}


def platform_note(fin: dict, price: float | None) -> str | None:
    shares, cash = fin.get("shares"), fin.get("cash_and_securities_m")
    if not price or not shares or cash is None:
        return None
    cap = price * shares / 1e6
    ev = cap - cash
    revenue = (fin.get("quarterly_revenue_m") or 0) * 4
    burn = -(fin.get("quarterly_operating_cash_flow_m") or 0) * 4
    parts = [f"market value ${cap:,.0f}M less cash ${cash:,.0f}M leaves ${ev:,.0f}M paid for the platform and pipeline"]
    if revenue > 0:
        parts.append(f"{ev / revenue:,.0f}x annualized partner revenue (${revenue:,.0f}M)")
    if burn > 0:
        parts.append(f"cash covers {cash / burn:.1f} years of operating burn (${burn:,.0f}M a year)")
    return ("No valuation range: discovery platform; a sales multiple or one-asset rNPV would mislead. Today's price: "
            + "; ".join(parts) + ". A range needs verified partner milestones and per-asset value.")


def ticket(row: dict, ctx: dict, portfolio: float, today: date) -> dict:
    t = row["ticker"]
    risk = ctx["risk"].get(t, {})
    o = refresh_range(row.get("orderRange") or {}, risk, (ctx.get("rangeDates") or {}).get(t))
    small = ctx["small"].get(t)
    screen = (ctx.get("screen") or {}).get(t, {})
    cap_m = (small or {}).get("marketCapM")
    if cap_m is None:
        cap_m = screen.get("marketCapM")
    micro = bool(row.get("microCap") or screen.get("microCap") or (cap_m is not None and 50 <= cap_m < 300))
    reasons, adjustments = [], []
    decision = row.get("gateDecision")
    open_events = row.get("openEvents") or []
    # 1. Action from research state, then from price against the order range.
    if decision == "reject":
        action, reasons = "avoid", ["Serenity verdict is reject: a gate is contradicted by a primary source"]
    elif open_events or row.get("lowEvidence") or decision == "revalidate" or not row.get("serenityReviewed"):
        action = "wait"
        if open_events:
            reasons.append("Open re-check: " + "; ".join(str(e.get("title", e))[:60] for e in open_events[:2]))
        elif decision == "revalidate":
            reasons.append("Serenity verdict is revalidate: a material event reopened gates")
        elif not row.get("serenityReviewed"):
            reasons.append("No citation-checked Serenity memo yet: gate reviews exist, the deep memo does not")
        else:
            reasons.append(f"Evidence incomplete: primary-source completeness {row.get('evidence', 0)} is below the bar")
    elif decision not in ("research-ready", "watch"):
        action = "wait"
        reasons.append(
            f"Serenity verdict is {decision or 'unknown'}: valuation cannot upgrade an unverified research thesis"
        )
    elif not o:
        rn = row.get("rnpv") or {}
        note = platform_note((ctx.get("financials") or {}).get(t, {}), risk.get("price")) if t in PLATFORMS else None
        if note:
            action, reasons = "wait", [note]
        elif rn.get("platform"):
            action, reasons = "wait", [f"No valuation range: discovery platform, a one-asset rNPV understates it" + (f"; today's price implies ${rn['impliedPeakSalesM']:,.0f}M peak sales for the lead asset" if rn.get("impliedPeakSalesM") else "")]
        else:
            action, reasons = "wait", ["No valuation range (no 5-year scenario model), so no limit price"]
    elif o["status"] == "in-range":
        action = "buy"
        reasons.append(f"Price ${o['price']} is inside the order range (consider at or below ${o['upper']})")
    elif o["status"] == "at-top":
        action = "buy"
        reasons.append(f"Price ${o['price']} is less than 1% above ${o['upper']}: place a limit order at ${o['upper']}")
    elif o["status"] == "below-floor":
        action = "starter"
        reasons.append(f"Price ${o['price']} is below the safety floor ${o['floor']}: cheaper than the bear case, so a starter only until a fundamental problem is ruled out")
    else:
        action = "wait"
        if o.get("method") == "net cash":
            reasons.append(f"Price ${o['price']} is {o['gapToUpper']:.0%} above net cash ${o['upper']} a share: the market pays "
                           f"${o.get('pipelineValueM', 0):,.0f}M for {o.get('subject') or 'the pipeline and platform'}"
                           + (f" ({o['pipelineBurnYears']} years of burn)" if o.get("pipelineBurnYears") is not None else ""))
        elif o.get("method") == "rNPV":
            implied = (row.get("rnpv") or {}).get("impliedPeakSalesM")
            reasons.append(f"Price ${o['price']} is {o['gapToUpper']:.0%} above the rNPV base value ${o['upper']}"
                           + (f"; it implies ${implied:,.0f}M peak sales for the lead asset" if implied else ""))
        else:
            reasons.append(f"Price ${o['price']} is {o['gapToUpper']:.0%} above ${o['upper']}; it implies {o['impliedGrowth']:.0%} growth a year against {o['baseGrowth']:.0%} in the base case")
    # A watch verdict has a citation-checked memo but open gates: price can justify a starter, never a full buy.
    if decision == "watch" and action == "buy":
        action = "starter"
        reasons.append("Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met")
    # Adversarial second review (scripts/claude_adversarial_review.py): a verified quote that would fail a hard gate
    # sends the ticket back to a human before any money moves.
    adv = ctx.get("adversarial", {}).get(t) or {}
    if action in ("buy", "starter") and adv.get("blocking"):
        b = adv["blocking"][0]
        action = "wait"
        reasons.append(f"Adversarial review ({adv.get('model', 'opus')}) would fail {b['gate']}: {b['argument'][:160]}")
    # FDA rejection letter asking for a new trial (outputs/crl-drift-study.md): such stocks kept lagging XBI by a
    # median 20 points over the next year, while letters asking for label or manufacturing fixes barely did.
    heavy = [c for c in ctx.get("crls", {}).get(t, []) if c["severity"] == "heavy"]
    if action in ("buy", "starter") and heavy:
        action = "wait"
        c = heavy[0]
        reasons.append(f"FDA rejection letter {c['issued']} ({c['drug']}) asks for a new trial: in the 2012-2026 study such stocks "
                       "lagged XBI by a median 20 points over the next year")
    # Backtest, confirmed out of sample (outputs/order-rule-backtest-oos.md): when the price implies growth more than
    # 20 points below the base case, outcomes were the worst of any bucket; the market usually knows something.
    if action in ("buy", "starter") and o and o.get("impliedGrowth") is not None and o.get("baseGrowth") is not None \
            and o["impliedGrowth"] - o["baseGrowth"] < -0.20:
        action = "wait"
        reasons.append(f"Deep discount: the price implies {o['impliedGrowth']:.0%} growth against {o['baseGrowth']:.0%} in the base case. "
                       "In the 2014-2026 backtests (both samples) this bucket had the worst returns; find out what the market knows first")
    # Backtest (outputs/order-rule-backtest.md): stocks in range while revenue growth was slowing had about twice
    # the rate of severe losses; a cheap price there usually means the market already sees the slowdown.
    trend = ctx.get("trends", {}).get(t)
    if action in ("buy", "starter") and trend and trend.get("slowing"):
        action = "wait"
        reasons.append(f"Revenue growth slowed from {trend['previousGrowth']:.0%} to {trend['growth']:.0%} (fiscal {trend['fiscalEnd'][:4]}): "
                       "in the 2014-2026 backtest, in-range stocks with slowing growth had about twice the severe losses")
    # 2. Size: Serenity tier, then the risk caps.
    tier = tier_of(row)
    size = STANDARD if tier == "standard" else STARTER
    if small and small.get("marketCapM", 1e9) < 1000:
        size = min(size, SMALL_STARTER if tier == "starter" else STARTER * 3)
        adjustments.append(f"market value ${small['marketCapM']}M, under $1B: smaller cap")
    if action == "starter":
        size = min(size, STARTER)
    if risk.get("worstDay") is not None and risk["worstDay"] <= DRAWDOWN_DAY:
        size /= 2
        adjustments.append(f"worst day in 6 months {risk['worstDay']:.0%}: halved for the drawdown budget")
    raised = (ctx.get("raises", {}).get(t) or {}).get("totalUsdM") or 0
    if small and small.get("marketCapM") and raised / small["marketCapM"] >= DILUTION_FLAG:
        adjustments.append(f"sold ${raised:,.0f}M of new shares in 24 months, {raised / small['marketCapM']:.0%} of today's market value: "
                           "expect more dilution while the company burns cash")
    if small and small.get("runwayMonths") is not None and small["runwayMonths"] < RUNWAY_MONTHS:
        size = min(size, STARTER)
        adjustments.append(f"cash for {small['runwayMonths']:.0f} months: a share sale is likely, starter only")
    if risk.get("advUsd"):
        liquidity_cap = ADV_SHARE * risk["advUsd"] / portfolio
        if liquidity_cap < size:
            size = liquidity_cap
            adjustments.append(f"daily trading ${risk['advUsd'] / 1e6:.1f}M: at most 2% of a day's volume")
    position_cap = CAP / 2 if micro else CAP
    if micro:
        adjustments.append("micro-cap: maximum position halved to 5%")
    size = round(min(size, position_cap), 4) if action in ("buy", "starter") else 0.0
    # 3. Timing: split around the next earnings print; scale only on validation.
    earnings = next_earnings(t, ctx["watch"], today, ctx.get("earningsCalendar"))
    near = earnings and (date.fromisoformat(earnings) - today).days <= 60
    now_part = round(size / 2, 4) if near and size else size
    target = round(min(position_cap, (STANDARD if tier == "starter" else CAP)), 4)
    deal_cues = [f"{r['filed']} {('IND clearance' if r['kind'] == 'ind' else 'big-pharma deal')}" for r in ctx["deals"].get(t, [])]
    scale = (f"add after earnings, a customer or a deal confirms the thesis, up to {target:.0%}; never because the price rose"
             + (f". Next earnings {earnings}: buy half now" if near else ""))
    # 4. What would prove it wrong, and when to trim.
    falsifiers = [str(f) for f in (row.get("falsifiers") or [])][:3]
    counters = [str(c) for c in ((row.get("serenityVerdict") or {}).get("countersHolding") or [])][:2]
    crl = [e["title"] for e in ctx["events"].get(t, []) if "complete_response" in e.get("eventTypes", [])]
    departures = ctx["departures"].get(t, [])
    trim = ctx["bull"].get(t)
    return {
        "ticker": t, "company": row.get("company"), "rank": row.get("rank"), "potential": row.get("potential"),
        "action": action, "reasons": reasons, "serenityDecision": decision, "serenityTier": tier, "microCap": micro,
        "price": o.get("price") or risk.get("price"), "priceDate": o.get("priceDate") or risk.get("priceDate"), "limitPrice": o.get("upper") if action in ("buy", "starter", "wait") and o else None,
        "safetyFloor": o.get("floor"), "positionPct": size, "buyNowPct": now_part, "positionUsd": round(size * portfolio),
        "sizeAdjustments": adjustments, "scalePlan": scale, "scaleCues": deal_cues, "nextEarnings": earnings,
        "invalidation": falsifiers + [f"open counter-point: {c}" for c in counters] + [f"FDA rejection letter: {c}" for c in crl]
                        + [f"key departure: {d}" for d in departures]
                        + [f"FDA rejection letter {c['issued']} ({c['severity']}): {c['drug']}"
                           for c in ctx.get("crls", {}).get(t, []) if c["severity"] != "heavy"]
                        + [f"patents pledged to {who} (USPTO, recorded {when}): a default hands the IP to the lender"
                           for who, when in ctx.get("liens", {}).get(t, [])],
        "flipPoints": flip_points(o, row.get("rnpv")),
        "adversarial": {k: adv.get(k) for k in ("verdict", "overall", "model", "downgrades")} if adv else None,
        "trimAbove": trim, "trimRule": f"consider trimming above ${trim}, where even the bull case earns less than 12% a year" if trim else None,
        "risk": risk,
    }


def build(portfolio: float, price_fn=price_risk) -> dict:
    today = date.today()
    ranking = read(RANKING, {}).get("ranking", [])
    financials = {r["ticker"]: r for r in read(FINANCIALS, {}).get("companies", [])}
    events: dict[str, list] = {}
    for task in read(EVENTS, {}).get("revalidationTasks", []):
        events.setdefault(task["ticker"], []).append(task)
    departures: dict[str, list] = {}
    for d in (read(EARLY, {}).get("people") or {}).get("keyDepartures", []):
        if d.get("ticker"):
            departures.setdefault(d["ticker"], []).append(f"{d.get('filed', '')} {d.get('role') or d.get('summary') or ''}".strip())
    deals: dict[str, list] = {}
    for r in read(DEALS, {}).get("filings", []):
        f = r.get("facts") or {}
        if r.get("ticker") and (f.get("isNewDeal") is True or f.get("isIndClearance") is True):
            deals.setdefault(r["ticker"], []).append(r)
    ctx = {"financials": financials, "rangeDates": {t: (c or {}).get("asOf") for t, c in read(ROOT / "state/market-validation.json", {}).get("companies", {}).items()},
           "risk": price_fn([r["ticker"] for r in ranking]) if ranking else {},
           "small": {r["ticker"]: r for r in read(SMALL_CAPS, {}).get("companies", [])},
           "screen": {r["ticker"]: r for r in read(ROOT / "state/ai-medicine-universe-screen.json", {}).get("companies", [])},
           "events": events, "departures": departures, "deals": deals, "watch": read(WATCHLIST, {}),
           "trends": growth_trends([r["ticker"] for r in ranking]),
           "adversarial": read(ROOT / "state/serenity-adversarial.json", {}).get("companies", {}),
           "bull": {t: bull_price(f) for t, f in financials.items()},
           "crls": recent_crls(read(ROOT / "state/fda-crl-reasons.json", {}), today),
           "raises": read(ROOT / "state/equity-raises.json", {}).get("companies", {}),
           "liens": patent_liens(read(ROOT / "state/uspto-assignment-validation.json", {}))}
    small_rows = small_cap_rows({r["ticker"] for r in ranking})
    if small_rows:
        ctx["risk"].update(price_fn([r["ticker"] for r in small_rows]))
        ctx["trends"].update(growth_trends([r["ticker"] for r in small_rows]))
    queue_extra = queue_rows({r["ticker"] for r in ranking} | {r["ticker"] for r in small_rows}, financials)
    if queue_extra:
        ctx["risk"].update(price_fn([r["ticker"] for r in queue_extra]))
        ctx["trends"].update(growth_trends([r["ticker"] for r in queue_extra]))
    ctx["earningsCalendar"] = earnings_calendar([r["ticker"] for r in ranking + small_rows + queue_extra])
    tickets = [ticket(r, ctx, portfolio, today) for r in ranking + small_rows + queue_extra]
    below = [x for x in tickets if x["action"] == "starter" and any("is below the safety floor" in reason for reason in x["reasons"])]
    if below:
        peers = [x["ticker"] for x in tickets]
        prices = context_prices(list(dict.fromkeys(peers + ["XBI"])))
        for x in below:
            filings, filing_status = recent_8k(x["ticker"], today)
            news, news_status = recent_company_news(x.get("company") or "", x["ticker"], today)
            x["belowFloorContext"] = {"market": market_context(x["ticker"], peers, prices), "filings": filings,
                                      "filingsStatus": filing_status, "news": news, "newsStatus": news_status,
                                      "guidance": earnings_guidance(filings)}
    chase_check(tickets, today)
    order = {"buy": 0, "starter": 1, "wait": 2, "avoid": 3}
    tickets.sort(key=lambda x: (order[x["action"]], x.get("rank") or 99))
    return {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "portfolioUsd": portfolio,
            "method": __doc__.split("\n\n")[2].strip(), "tickets": tickets,
            "pricesAsOf": min((x["priceDate"] for x in tickets if x.get("priceDate")), default=None),  # the oldest price a ticket uses
            "totals": {"positionPct": round(sum(x["positionPct"] for x in tickets), 4),
                       "buyNowPct": round(sum(x["buyNowPct"] for x in tickets), 4),
                       "byAction": {a: sum(x["action"] == a for x in tickets) for a in order}}}


ACTION_ZH = {"buy": "模拟买入", "starter": "模拟试探仓", "wait": "等待", "avoid": "回避"}


def report(payload: dict) -> str:
    t = payload["totals"]
    lines = ["# 模拟订单条件（研究用，需人工确认）", "",
             f"生成：{payload['generatedAt'][:16]}；假设组合规模 ${payload['portfolioUsd']:,.0f}。只在模拟盘执行，真实交易关闭。", "",
             "> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），"
             "再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。", "",
             f"合计目标仓位 {t['positionPct']:.1%}，现在可买 {t['buyNowPct']:.1%}；" + "，".join(f"{ACTION_ZH[k]} {v}" for k, v in t["byAction"].items()) + "。", "",
             "| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |", "|---|---|---:|---:|---:|---:|---|"]
    for x in payload["tickets"]:
        money = lambda v: f"${v:,.2f}" if v else "—"
        size = f"{x['positionPct']:.1%}（{x['buyNowPct']:.1%}）" if x["positionPct"] else "—"
        lines.append(f"| **{ACTION_ZH[x['action']]}** | {x['ticker']} | {money(x['price'])} | {money(x['limitPrice'])} | "
                     f"{money(x['safetyFloor'])} | {size} | {'；'.join(x['reasons'])[:140]} |")
    for x in payload["tickets"]:
        if x["action"] not in ("buy", "starter"):
            continue
        lines += ["", f"## {x['ticker']} · {ACTION_ZH[x['action']]} {x['positionPct']:.1%}（${x['positionUsd']:,}）", ""]
        lines += [f"- 理由：{'；'.join(x['reasons'])}", f"- Serenity：{x['serenityDecision']}，分档 {x['serenityTier']}"]
        if x.get("belowFloorContext"):
            context = x["belowFloorContext"]
            lines.append("- 跌破底线背景：" + context_summary(context))
            for item in context["filings"] + context["news"]:
                lines.append(f"  - {item['date']} [{item['title']}]({item['url']})")
        if x.get("chaseWarning"):
            c = x["chaseWarning"]
            lines.append(f"- 追涨提醒：{c['note']}（20 日相对 XBI {c['move20']:+.0%}；[季报原文]({c['guidance']['url']})）")
        if x["sizeAdjustments"]:
            lines.append(f"- 仓位调整：{'；'.join(x['sizeAdjustments'])}")
        lines.append(f"- 加仓：{x['scalePlan']}" + (f"（近期信号：{'、'.join(x['scaleCues'])}）" if x["scaleCues"] else ""))
        if x["trimRule"]:
            lines.append(f"- 减仓：{x['trimRule']}")
        lines.append("- 认错条件：" + ("；".join(x["invalidation"]) or "（待补充）"))
    lines += ["", "## 局限", "",
              "- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。",
              "- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。",
              "- 这是研究建议，不是投资建议；每张单都需要人看过再执行。"]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--portfolio", type=float, default=100_000)
    args = parser.parse_args()
    payload = build(args.portfolio)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(report(payload), encoding="utf-8")
    print(json.dumps(payload["totals"], ensure_ascii=False))


if __name__ == "__main__":
    main()
