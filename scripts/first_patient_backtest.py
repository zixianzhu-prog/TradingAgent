"""Backtest Peter's stage signal: a health-care company announces its first patient dosed. Does the stock beat XBI?

The small-cap stage list treats "first patient dosed" as the step from preparation into a running trial. This tests
whether buying the day after that 8-K has historically paid, using only SEC text and prices, no model:

1. Events: SEC full-text search for 8-Ks from 2021 to 2025 with first-patient wording, kept to health-care SIC codes.
   One event per company per 90 days (a company often repeats the news in a later release).
2. Reaction: excess return over XBI from the close before the filing to the next session's close.
3. After: excess return from that next session's close to +20, +63, +126 and +252 trading days.
   Base: the same companies on random dates in the same years (3 per company, fixed seed), measured the same way,
   because a single small biotech's median trails XBI anyway; the question is whether the event adds anything.
Medians with a bootstrap 90% interval. Delisted companies often have no price history in Yahoo (survivorship bias,
which flatters both groups).

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/first_patient_backtest.py
"""
from __future__ import annotations

import json
import html
import re
import time
import os
import random
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guidance_drop_backtest as gb  # noqa: E402
import beneficiary_mapper as mapper  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "state/first-patient-backtest"
REPORT = ROOT / "outputs/first-patient-backtest.md"
QUERIES = ('"first patient dosed"', '"dosed the first patient"', '"first patient has been dosed"',
           '"first patient was dosed"', '"dosing of the first patient"', '"first subject dosed"')
HORIZONS = (20, 63, 126, 252)
GAP_DAYS = 90
SEED = 20261208


# All SEC traffic, including search pagination, shares a single rate limiter.
_last_request = 0.0
def sec_fetch(url, agent, json_response=False):
    global _last_request
    delay = 0.2 - (time.monotonic() - _last_request)
    if delay > 0:
        time.sleep(delay)
    _last_request = time.monotonic()
    return (mapper.http_json if json_response else mapper.http_text)(url, agent)

FIRST = re.compile(r"(?:first\s+(?:patient|subject).{0,100}?(?:dos(?:ed|ing)|receiv(?:ed|ing))|(?:dos(?:ed|ing)|receiv(?:ed|ing)).{0,100}?first\s+(?:patient|subject))", re.I)
PHASE = re.compile(r"\bphase\s*(1\s*/\s*2|i\s*/\s*ii|1|2|3|iii|ii|i)\b", re.I)

def matched_sentences(text):
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z•“\"])|•", text) if FIRST.search(s)]

def phase_for(sentences):
    choices = []
    for sentence in sentences:
        for first in FIRST.finditer(sentence):
            for phase in PHASE.finditer(sentence):
                distance = max(0, max(first.start(), phase.start()) - min(first.end(), phase.end()))
                choices.append((distance, phase.start(), phase.group(1).lower().replace(" ", "")))
    if not choices:
        return "unknown"
    value = min(choices)[2]
    return {"i": "1", "ii": "2", "iii": "3", "i/ii": "1/2"}.get(value, value)

def confirm(hits, agent, cache, fetch=sec_fetch, cache_path=None):
    confirmed = []
    for e in hits:
        adsh = e["id"].split(":", 1)[0]
        key = f"{e['cik']}:{adsh}"
        if key not in cache:
            base = f"https://www.sec.gov/Archives/edgar/data/{e['cik']}/{adsh.replace('-', '')}/"
            try:
                index = fetch(base + "index.json", agent, True)
                items = index.get("directory", {}).get("item", [])
                names = [x["name"] for x in items if x.get("name", "").lower().endswith((".htm", ".html"))]
                # Filing index identifies document types, including the primary 8-K and EX-99.
                filing = fetch(base + adsh + "-index.html", agent)
                types = re.findall(r'<tr[^>]*>(.*?)</tr>', filing, re.I | re.S)
                selected = []
                for row in types:
                    cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.I | re.S)
                    if len(cells) >= 4 and re.search(r'^\s*(?:8-K|EX-99(?:\.\d+)?)\s*$', re.sub(r'<[^>]+>', '', cells[3]), re.I):
                        m = re.search(r'href="[^"]*/([^/"?#]+)', cells[2], re.I)
                        if m and m.group(1) in names:
                            selected.append(m.group(1))
                if not selected:
                    raise ValueError("filing index has no 8-K or EX-99 documents")
                docs = []
                for name in dict.fromkeys(selected):
                    sentences = matched_sentences(fetch(base + name, agent))
                    if sentences:
                        docs.append({"url": base + name, "sentences": sentences})
                cache[key] = {"documents": docs}
                if cache_path is not None:
                    cache_path.write_text(json.dumps(cache, ensure_ascii=False))
            except Exception as exc:
                print(f"Unable to read filing {key}: {type(exc).__name__}", file=sys.stderr)
                continue
        docs = cache[key].get("documents", [])
        sentences = [s for d in docs for s in d["sentences"]]
        if sentences:
            confirmed.append({**e, "phase": phase_for(sentences), "url": docs[0]["url"], "quote": sentences[0]})
    return confirmed

def shares_before(facts, filed):
    namespaces = facts.get("facts", {})
    for ns, tag in (("dei", "EntityCommonStockSharesOutstanding"), ("us-gaap", "CommonStockSharesOutstanding")):
        entries = namespaces.get(ns, {}).get(tag, {}).get("units", {}).get("shares", [])
        valid = [x for x in entries if x.get("end", "") <= filed and x.get("filed", "") <= filed and x.get("val", 0) > 0]
        if valid:
            x = max(valid, key=lambda x: (x["end"], x["filed"]))
            return x["val"], x["end"], tag
    return None

def market_cap(facts, filed, prices):
    shares = shares_before(facts, filed)
    dates = sorted(d for d in prices if d < filed)
    if not shares or not dates:
        return None
    return shares[0] * prices[dates[-1]]

def cap_group(cap):
    if cap is None:
        return "unknown"
    return "<3亿" if cap < 300_000_000 else "3–10亿" if cap <= 1_000_000_000 else ">10亿"

def group_table(rows, field, groups):
    lines = ["| 分组 | 252 日样本 | 中位超额 | 90% 区间 | 状态 |", "|---|---:|---:|---|---|"]
    for group in groups:
        s = gb.summary([r["252"] for r in rows if r.get(field, "unknown") == group and "252" in r])
        if s["n"]:
            lines.append(f"| {group} | {s['n']} | {s['median']:+.1%} | {s['ci90'][0]:+.1%} 至 {s['ci90'][1]:+.1%} | {'样本不足' if s['n'] < 30 else '—'} |")
        else:
            lines.append(f"| {group} | 0 | — | — | 样本不足 |")
    return lines

def ai_tickers(data):
    if isinstance(data, list):
        return {str(x.get("ticker", "")).upper() for x in data if isinstance(x, dict) and str(x.get("track", "")).lower() == "ai"}
    if isinstance(data, dict):
        return set().union(*(ai_tickers(v) for v in data.values())) if data else set()
    return set()

def dedupe(hits: list[dict]) -> list[dict]:
    out, last = [], {}
    for h in sorted(hits, key=lambda h: (h["ticker"], h["filed"])):
        prev = last.get(h["ticker"])
        if prev and (date.fromisoformat(h["filed"]) - date.fromisoformat(prev)).days < GAP_DAYS:
            continue
        last[h["ticker"]] = h["filed"]
        out.append(h)
    return sorted(out, key=lambda h: (h["filed"], h["ticker"]))


def measure(ticker: str, start: str, px: dict) -> dict | None:
    s, x = px.get(ticker), px.get("XBI")
    if not s or not x:
        return None
    days = sorted(d for d in s if d in x)
    before = [d for d in days if d < start]
    after = [d for d in days if d >= start]
    if not before or len(after) < 2:
        return None
    d0 = before[-1]
    d1 = after[1] if after[0] == start else after[0]
    rel = lambda a, b: (s[b] / s[a] - 1) - (x[b] / x[a] - 1)
    row = {"ticker": ticker, "filed": start, "entryDay": d1, "price": round(s[d0], 2), "reaction": round(rel(d0, d1), 4)}
    i1 = days.index(d1)
    for h in HORIZONS:
        if i1 + h < len(days):
            row[str(h)] = round(rel(d1, days[i1 + h]), 4)
    return row


def placebo(tickers: list[str], px: dict, per: int = 3) -> list[dict]:
    rng = random.Random(SEED)
    out = []
    for t in sorted(set(tickers)):
        days = sorted(d for d in px.get(t, {}) if "2021-02-01" <= d <= "2025-09-30" and d in px.get("XBI", {}))
        for d in rng.sample(days, min(per, len(days))):
            r = measure(t, d, px)
            if r:
                out.append(r)
    return out


def render(events: list[dict], base: list[dict], hits: int, generated: str, ai_events=None) -> str:
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    react = gb.summary([r["reaction"] for r in events])
    lines = ["# 回测：宣布首位患者给药之后，股价会跑赢吗", "",
             f"生成：{generated}。事件：2021-01 至 2025-09 医疗公司 8-K 里宣布首位患者给药的 {hits} 次（同一公司 90 天内只算一次），"
             f"有股价可算的 {len(events)} 次。对照：同一批公司在同期随机日期（每家 3 个，固定随机种子）的 {len(base)} 个样本，同样方法计算。", "",
             f"- **公告反应**：公告前一日收盘到下一个交易日收盘，相对 XBI 中位 {pct(react.get('median'))}"
             + (f"（90% 区间 {pct(react['ci90'][0])} 至 {pct(react['ci90'][1])}）。" if react["n"] else "。"),
             "- **之后**：从下一个交易日收盘买入起算，相对 XBI 的超额收益。", "",
             "| 期限 | 组 | 样本 | 中位超额 | 平均超额 | 跑赢 XBI 比例 | 中位数 90% 区间 |", "|---|---|---:|---:|---:|---:|---|"]
    for h in HORIZONS:
        for name, group in (("首位患者给药", events), ("同公司随机日期（对照）", base)):
            s = gb.summary([r[str(h)] for r in group if str(h) in r])
            if s["n"]:
                lines.append(f"| {h} 交易日 | {name} | {s['n']} | {pct(s['median'])} | {pct(s['mean'])} | {s['beatXbi']:.0%} | {pct(s['ci90'][0])} 至 {pct(s['ci90'][1])} |")
    lines += ["", "## 按阶段", ""] + group_table(events, "phase", ["1", "1/2", "2", "3", "unknown"])
    lines += ["", "## 按市值（美元）", ""] + group_table(events, "capGroup", ["<3亿", "3–10亿", ">10亿", "unknown"])
    lines += ["", "## 我们追踪的 AI 医疗公司", "", "| 代码 | 申报日 | 阶段 | 原文 |", "|---|---|---|---|"]
    for r in (ai_events if ai_events is not None else events):
        if r.get("trackedAI"):
            lines.append(f"| {r['ticker']} | {r['filed']} | {r['phase']} | [原文]({r['url']}) |")
    lines += ["", "## 结论", "", conclusion(events, base), "", "## 局限", "",
              "- 已退市、被收购的公司在 Yahoo 常常没有股价，样本偏向幸存公司。",
              "- 阶段按命中句的措辞抽取，可能无法识别或关联到错误试验；市值使用申报前可获得的股数和未复权收盘价近似。",
              "- 同一批公司的随机日期并非完全独立。", ""]
    return "\n".join(lines)


def verdict(events: list[dict], base: list[dict], h: int = 252) -> dict:
    a = gb.summary([r[str(h)] for r in events if str(h) in r])
    b = gb.summary([r[str(h)] for r in base if str(h) in r])
    if a["n"] < 30 or b["n"] < 30:
        return {"horizon": h, "n": a["n"], "better": None}
    return {"horizon": h, "n": a["n"], "median": a["median"], "ci90": a["ci90"], "baseMedian": b["median"], "baseCi90": b["ci90"],
            "better": a["ci90"][0] > b["ci90"][1], "worse": a["ci90"][1] < b["ci90"][0]}


def conclusion(events: list[dict], base: list[dict]) -> str:
    parts = []
    for h in HORIZONS:
        v = verdict(events, base, h)
        if v["better"] is None:
            parts.append(f"{h} 交易日：样本不足")
            continue
        tag = "明显好于对照" if v["better"] else "明显差于对照" if v["worse"] else "与对照的区间重叠"
        parts.append(f"{h} 交易日：事件组中位 {v['median']:+.1%}（{v['ci90'][0]:+.1%} 至 {v['ci90'][1]:+.1%}），对照 {v['baseMedian']:+.1%}，{tag}")
    v = verdict(events, base)
    tail = ("首位患者给药之后买入，一年里比同类公司平常表现好，可以作为加分信号。" if v.get("better") else
            "首位患者给药之后买入，一年里比同类公司平常表现差，不能当买入信号。" if v.get("worse") else
            "首位患者给药本身不带来超额收益，只能说明公司进入了临床阶段，买入仍要看价格和门槛。" if v.get("better") is False else "样本不足，不下结论。")
    return "；".join(parts) + "。" + tail


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    CACHE.mkdir(parents=True, exist_ok=True)
    hits_path = CACHE / "hits.json"
    hits = json.loads(hits_path.read_text()) if hits_path.exists() else gb.search(agent, fetch=lambda url, a: sec_fetch(url, a, True), queries=QUERIES, item=None)
    hits_path.write_text(json.dumps(hits, ensure_ascii=False))
    unique = {}
    for h in hits:
        unique.setdefault((h["ticker"], h["filed"]), h)
    docs_path = CACHE / "docs.json"
    docs = json.loads(docs_path.read_text()) if docs_path.exists() else {}
    events = dedupe(confirm(list(unique.values()), agent, docs, cache_path=docs_path))
    docs_path.write_text(json.dumps(docs, ensure_ascii=False))
    print(f"{len(hits)} hits, {len(events)} events", flush=True)
    px = gb.prices([e["ticker"] for e in events])
    facts_cache = {}
    tracked = ai_tickers(json.loads((ROOT / "state/candidate-filter.json").read_text()))
    for e in events:
        e["trackedAI"] = e["ticker"] in tracked
    # Market capitalization requires unadjusted historical closes, not total-return prices.
    import yfinance as yf
    raw = yf.download(sorted({e["ticker"] for e in events}), start="2020-12-01", end="2025-10-01",
                      auto_adjust=False, progress=False, group_by="ticker", threads=True) if events else None
    raw_prices = {}
    for ticker in {e["ticker"] for e in events}:
        try:
            series = raw[ticker]["Close"].dropna()
            raw_prices[ticker] = {d.date().isoformat(): float(v) for d, v in series.items()}
        except (KeyError, TypeError):
            pass
    rows = []
    for e in events:
        row = measure(e["ticker"], e["filed"], px)
        if not row:
            continue
        cik = e["cik"]
        if cik not in facts_cache:
            try:
                facts_cache[cik] = sec_fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", agent, True)
            except Exception as exc:
                print(f"Unable to read companyfacts for {cik}: {type(exc).__name__}", file=sys.stderr)
                facts_cache[cik] = {}
        cap = market_cap(facts_cache[cik], e["filed"], raw_prices.get(e["ticker"], {}))
        row.update(phase=e["phase"], url=e["url"], quote=e["quote"], marketCap=cap,
                   capGroup=cap_group(cap), trackedAI=e["ticker"] in tracked)
        rows.append(row)
    base = placebo([r["ticker"] for r in rows], px)
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (CACHE / "results.json").write_text(json.dumps({"generatedAt": generated, "events": len(events), "rows": rows,
                                                    "baseCount": len(base), "verdict": verdict(rows, base),
                                                    "baseRows": [{k: r.get(k) for k in ("ticker", "filed", "20", "63", "126", "252")} for r in base]}, ensure_ascii=False, indent=1))
    REPORT.write_text(render(rows, base, len(events), generated, events), encoding="utf-8")
    print(f"{len(rows)} with prices; base {len(base)}", flush=True)


if __name__ == "__main__":
    main()
