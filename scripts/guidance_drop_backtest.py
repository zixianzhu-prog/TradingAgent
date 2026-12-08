"""Backtest: a health-care company raises full-year guidance, yet its stock falls hard against XBI. What happens next?

Today CAI and SDGR both raised guidance in their Q3 releases and then fell 20-30% (order_tickets.belowFloorContext).
This tests whether that pattern has historically been an opportunity, using only SEC text and prices, no model:

1. Events: SEC full-text search for earnings 8-Ks (Item 2.02) from 2021 to 2025 with guidance-raise wording, kept to
   health-care SIC codes. Each press release is read and its direction checked with the same rule the order tickets
   use (order_tickets.guidance_from_text); only "raised" counts.
2. Signal: over the 20 trading days after the filing, the stock trails XBI by at least DROP (15%).
3. Outcome: excess return over XBI from day 20's close to +63, +126 and +252 trading days (about 3, 6 and 12 months).
   Control: raised-guidance events without that drop, measured from the same day 20.
Medians with a bootstrap 90% interval. Delisted companies often have no price history in Yahoo (survivorship bias).

    SEC_USER_AGENT="Name email" PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/guidance_drop_backtest.py
"""
from __future__ import annotations

import html
import json
import os
import random
import re
import statistics
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beneficiary_mapper as mapper  # noqa: E402
import order_tickets as ot  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "state/guidance-backtest"
REPORT = ROOT / "outputs/guidance-drop-backtest.md"
QUERIES = ('"raises full year" guidance', '"increases full year" guidance', '"raising" "revenue guidance"',
           '"raises" "revenue guidance"', '"raised" "full year" guidance', '"increasing" "full year" guidance',
           '"raises 2021"', '"raises 2022"', '"raises 2023"', '"raises 2024"', '"raises 2025"')
START, END = "2021-01-01", "2025-09-30"
DROP = -0.15
SIGNAL_DAY = 20
HORIZONS = (63, 126, 252)
BUCKETS = (("跌 15% 以上", -9, -0.15), ("跌 0–15%", -0.15, 0.0), ("涨 0–15%", 0.0, 0.15), ("涨 15% 以上", 0.15, 9))


def health_sic(sics: list) -> bool:
    for s in sics or []:
        try:
            v = int(s)
        except (TypeError, ValueError):
            continue
        if 2833 <= v <= 2836 or v == 3826 or 3841 <= v <= 3845 or v == 3851 or v in (5047, 5122) or 8000 <= v <= 8099 or v in (8731, 8734):
            return True
    return False


def ticker_of(display: str) -> str | None:
    m = re.search(r"\(([A-Z][A-Z.\-]{0,6})(?:,\s*[A-Z.\-]+)*\)\s*\(CIK", display or "")
    return m.group(1) if m else None


def search(agent: str, fetch=mapper.http_json, queries=QUERIES, item: str | None = "2.02") -> list[dict]:
    seen, out = set(), []
    for q in queries:
        offset = 0
        while offset < 10000:
            params = {"q": q, "forms": "8-K", "dateRange": "custom", "startdt": START, "enddt": END, "from": offset}
            data = fetch(mapper.EFTS + "?" + urllib.parse.urlencode(params), agent).get("hits", {})
            page = data.get("hits", [])
            for h in page:
                src = h.get("_source", {})
                if (item and item not in (src.get("items") or [])) or not health_sic(src.get("sics")):
                    continue
                ticker = ticker_of((src.get("display_names") or [""])[0])
                key = (src.get("adsh"), h["_id"])
                if ticker and key not in seen:
                    seen.add(key)
                    out.append({"ticker": ticker, "cik": int(src["ciks"][0]), "filed": src["file_date"], "id": h["_id"],
                                "company": (src.get("display_names") or [""])[0].split("  (")[0]})
            offset += len(page)
            total = data.get("total", {}).get("value", 0)
            if not page or offset >= total:
                break
            time.sleep(0.15)
    return out


def confirm(events: list[dict], agent: str, cache: dict, direction: str = "raised") -> list[dict]:
    """Read each press release; keep it only if the order-ticket rule gives this direction (raised by default)."""
    kept = []
    for e in events:
        key = e["id"]
        if key not in cache or "sentences" not in cache[key]:
            adsh, name = key.split(":", 1)
            url = f"https://www.sec.gov/Archives/edgar/data/{e['cik']}/{adsh.replace('-', '')}/{name}"
            try:
                text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mapper.http_text(url, agent))))
                # keep only sentences with a guidance word, so a rule change can be re-run without fetching again
                cache[key] = {"url": url, "sentences": " ".join(x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z•“\"])|•", text)
                                                                if ot.GUIDANCE_WORD.search(x))}
            except Exception as exc:   # unreadable filing: retried on the next run
                cache[key] = {"url": url, "error": str(exc)[:120]}
            time.sleep(0.12)
        c = cache[key]
        if "sentences" in c:
            g = ot.guidance_from_text(c["sentences"])
            c["direction"], c["quote"] = g and g["direction"], g and g["quote"]
        if c.get("direction") == direction:
            kept.append({**e, "url": c["url"], "quote": c["quote"]})
    # one event per company per filing date (the release can match several queries)
    unique = {}
    for e in kept:
        unique.setdefault((e["ticker"], e["filed"]), e)
    return sorted(unique.values(), key=lambda e: (e["filed"], e["ticker"]))


def prices(tickers: list[str]) -> dict:
    import yfinance as yf
    frame = yf.download(sorted(set(tickers) | {"XBI"}), start="2020-12-01", end=date.today().isoformat(),
                        auto_adjust=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for t in set(tickers) | {"XBI"}:
        try:
            s = frame[t]["Close"].dropna()
        except KeyError:
            continue
        if len(s):
            out[t] = {d.date().isoformat(): float(v) for d, v in s.items()}
    return out


def outcome(event: dict, px: dict) -> dict | None:
    s, x = px.get(event["ticker"]), px.get("XBI")
    if not s or not x:
        return None
    days = sorted(d for d in s if d in x)
    before = [d for d in days if d < event["filed"]]
    after = [d for d in days if d >= event["filed"]]
    if not before or len(after) <= SIGNAL_DAY:
        return None
    d0, d20 = before[-1], after[SIGNAL_DAY]
    move = (s[d20] / s[d0] - 1) - (x[d20] / x[d0] - 1)
    row = {"ticker": event["ticker"], "filed": event["filed"], "signalDay": d20, "move20": round(move, 4), "drop": move <= DROP,
           "url": event["url"], "quote": event["quote"], "company": event["company"]}
    i20 = days.index(d20)
    for h in HORIZONS:
        if i20 + h < len(days):
            dh = days[i20 + h]
            row[str(h)] = round((s[dh] / s[d20] - 1) - (x[dh] / x[d20] - 1), 4)
    return row


def summary(values: list[float], seed: int = 7) -> dict:
    if not values:
        return {"n": 0}
    rng = random.Random(seed)
    meds = sorted(statistics.median(rng.choices(values, k=len(values))) for _ in range(2000))
    return {"n": len(values), "median": statistics.median(values), "mean": statistics.fmean(values),
            "beatXbi": sum(v > 0 for v in values) / len(values), "ci90": (meds[100], meds[1899])}


def render(rows: list[dict], events: int, generated: str) -> str:
    drop = [r for r in rows if r["drop"]]
    rest = [r for r in rows if not r["drop"]]
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    lines = ["# 回测：指引上调但股价大跌", "",
             f"生成：{generated}。事件：2021-01 至 2025-09 医疗公司季报 8-K（Item 2.02）里上调全年指引的 {events} 次（按单子同一规则逐份确认为\"上调\"）；有股价可算的 {len(rows)} 次。", "",
             f"信号：上调后 {SIGNAL_DAY} 个交易日内相对 XBI 跌 {abs(DROP):.0%} 以上（{len(drop)} 次）。对照：上调后没有大跌（{len(rest)} 次）。都从第 {SIGNAL_DAY} 个交易日收盘起算之后相对 XBI 的超额收益。", "",
             "| 期限 | 组 | 样本 | 中位超额 | 平均超额 | 跑赢 XBI 比例 | 中位数 90% 区间 |", "|---|---|---:|---:|---:|---:|---|"]
    for h in HORIZONS:
        for name, group in (("指引上调 + 大跌", drop), ("指引上调、没大跌", rest)):
            s = summary([r[str(h)] for r in group if str(h) in r])
            if s["n"]:
                lines.append(f"| {h} 交易日 | {name} | {s['n']} | {pct(s['median'])} | {pct(s['mean'])} | {s['beatXbi']:.0%} | {pct(s['ci90'][0])} 至 {pct(s['ci90'][1])} |")
            else:
                lines.append(f"| {h} 交易日 | {name} | 0 | — | — | — | — |")
    lines += ["", "## 按上调后 20 个交易日的走势分档", "",
              "所有分档都是负的：单只医疗股的中位数本来就跑输 XBI（基准水平见\"全部\"一行），所以要和基准比，而不是和 0 比。", "",
              "| 上调后 20 日相对 XBI | 样本 | 之后 63 日中位 | 126 日中位 | 252 日中位 | 252 日 90% 区间 | 252 日跑赢比例 |", "|---|---:|---:|---:|---:|---|---:|"]
    for name, lo, hi in BUCKETS + (("全部", None, None),):
        grp = rows if lo is None else [r for r in rows if (r["move20"] > lo if lo > -9 else True) and r["move20"] <= hi]
        cells = [summary([r[str(h)] for r in grp if str(h) in r]) for h in HORIZONS]
        last = cells[-1]
        if not last["n"]:
            continue
        lines.append(f"| {name} | {len(grp)} | {pct(cells[0].get('median'))} | {pct(cells[1].get('median'))} | {pct(last['median'])} | "
                     f"{pct(last['ci90'][0])} 至 {pct(last['ci90'][1])} | {last['beatXbi']:.0%} |")
    lines += ["", "## 结论", "", conclusion(drop, rest), "",
              "## 局限", "",
              "- 已退市、被收购的公司在 Yahoo 常常没有股价，样本偏向活下来的公司，结果可能偏乐观。",
              "- 指引方向只按新闻稿措辞判断（与单子同一规则），没有区分上调幅度，也没有对比分析师预期。",
              "- 同一公司可能多次出现；样本按事件计，不是按公司计。",
              "", "## 信号事件明细（指引上调 + 大跌）", "",
              "| 公司 | 申报日 | 20 日相对 XBI | 之后 63 日 | 126 日 | 252 日 | 原文 |", "|---|---|---:|---:|---:|---:|---|"]
    for r in sorted(drop, key=lambda r: r["filed"]):
        lines.append(f"| {r['ticker']} | {r['filed']} | {pct(r['move20'])} | {pct(r.get('63'))} | {pct(r.get('126'))} | {pct(r.get('252'))} | [8-K]({r['url']}) |")
    return "\n".join(lines) + "\n"


def conclusion(drop: list[dict], rest: list[dict]) -> str:
    parts = []
    for h in HORIZONS:
        a = summary([r[str(h)] for r in drop if str(h) in r])
        b = summary([r[str(h)] for r in rest if str(h) in r])
        if a["n"] < 15:
            parts.append(f"{h} 交易日：信号样本只有 {a['n']} 个，不下结论")
            continue
        diff = a["median"] - b["median"]
        sure = a["ci90"][0] > 0 or a["ci90"][1] < 0
        parts.append(f"{h} 交易日：大跌组中位超额 {a['median']:+.1%}（90% 区间 {a['ci90'][0]:+.1%} 至 {a['ci90'][1]:+.1%}{'，不跨 0' if sure else '，跨 0'}），比没大跌组 {diff:+.1%}")
    return "；".join(parts) + "。只有区间不跨 0、且样本足够时，才能当作买入依据；否则只作研究提示。"


def main() -> None:
    agent = os.environ.get("SEC_USER_AGENT")
    if not agent:
        raise SystemExit("SEC_USER_AGENT is required; nothing was run.")
    CACHE.mkdir(parents=True, exist_ok=True)
    hits_path, docs_path = CACHE / "hits.json", CACHE / "docs.json"
    hits = json.loads(hits_path.read_text()) if hits_path.exists() else search(agent)
    hits_path.write_text(json.dumps(hits, ensure_ascii=False))
    print(f"{len(hits)} health-care earnings 8-K hits", flush=True)
    docs = json.loads(docs_path.read_text()) if docs_path.exists() else {}
    events = confirm(hits, agent, docs)
    docs_path.write_text(json.dumps(docs, ensure_ascii=False))
    print(f"{len(events)} confirmed guidance raises", flush=True)
    px = prices([e["ticker"] for e in events])
    rows = [r for r in (outcome(e, px) for e in events) if r]
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (CACHE / "results.json").write_text(json.dumps({"generatedAt": generated, "events": len(events), "rows": rows}, ensure_ascii=False, indent=1))
    REPORT.write_text(render(rows, len(events), generated), encoding="utf-8")
    print(f"{len(rows)} with prices; {sum(r['drop'] for r in rows)} signals", flush=True)


if __name__ == "__main__":
    main()
