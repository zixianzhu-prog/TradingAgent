"""Discover ticker-specific public-commentary candidates for human verification.

This script does not infer stance and never freezes a benchmark call.  It
searches recent Google News RSS results for the configured biotech opinion
leaders, maps headlines to companies already in the deep-review universe, and
creates a review queue.  A person must open the original source and copy an
exact quote, publication time, stance, thesis and falsifier into
trend-agent/opinion-calls.json before opinion_benchmark.py accepts the call.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.parse
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "trend-agent/opinion-leaders.json"
FILTER = ROOT / "state/candidate-filter.json"
STATE = ROOT / "state/opinion-review-queue.json"
REPORT = ROOT / "outputs/opinion-review-queue.md"
LOOKBACK_DAYS = 45


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def feed(query: str) -> list[dict]:
    sys.path.insert(0, str(ROOT / "trend-agent/src"))
    from trend_agent.feeds import fetch_feed  # noqa: E402

    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": f'{query} when:{LOOKBACK_DAYS}d', "hl": "en-US", "gl": "US", "ceid": "US:en"}
    )
    try:
        return [article.as_dict() for article in fetch_feed(url, "Google News", 50)[:80]]
    except Exception:
        return []


def published_day(article: dict) -> str | None:
    raw = article.get("published_at") or article.get("published") or ""
    try:
        return parsedate_to_datetime(raw).date().isoformat()
    except (TypeError, ValueError):
        return raw[:10] or None


# Ordinary words are unsafe as standalone company names, even when a legal
# suffix in the SEC record makes the full name look distinctive.
COMMON_WORDS = {"guardant", "shield", "ion", "panorama", "prospera", "recursion",
                "tempus", "summit", "tango", "revolution", "vertex", "beam",
                "adaptive", "exact", "precision", "foundation", "personal",
                "guard", "spring", "relay", "legend", "bridge", "compass",
                "standard", "modern", "clarity", "insight", "intuitive", "example"}


def company_aliases(ticker: str, company: str) -> list[str]:
    clean = re.sub(
        r"(?:[,\s]+(?:Inc(?:orporated)?|Corp(?:oration)?|Ltd|Limited|plc|N\.?V\.?|S\.?A\.?|Holdings?|Company|Co))\.?$",
        "", company.strip(), flags=re.I,
    ).strip(" ,.")
    aliases = {company.strip(), clean}
    # A distinctive first word is a useful abbreviation for multiword names.
    words = re.findall(r"[A-Za-z0-9]+", clean)
    if len(words) > 1:
        aliases.add(words[0])
    return sorted({a for a in aliases if a and (len(a.split()) > 1 or
                  (len(a) >= 4 and a.casefold() not in COMMON_WORDS))}, key=len, reverse=True)


def map_tickers(text: str, companies: dict, universe: set[str], sec_companies=None, watchlist=None) -> list[str]:
    sec_names = {}
    for row in (sec_companies or {}).values():
        if isinstance(row, dict) and row.get("ticker"):
            sec_names.setdefault(row["ticker"].upper(), []).append(str(row.get("title") or ""))
    watch = {row.get("ticker"): row for row in (watchlist or {}).get("companies", [])}
    matched = []
    for ticker in sorted(universe):
        names = [str((companies.get(ticker) or {}).get("company") or ""), *sec_names.get(ticker, [])]
        # Explicit names are safe to consider; legacy untyped aliases may be
        # products or people's names and therefore cannot independently match.
        names.extend(watch.get(ticker, {}).get("names", []))
        aliases = {alias for name in names for alias in company_aliases(ticker, name)}
        cash_tag = r"(?<![\w$])\$" + re.escape(ticker) + r"(?![\w])"
        entry = watch.get(ticker, {})
        products = entry.get("products", entry.get("aliases", []))
        product_with_ticker = (re.search(r"(?<![\w$])" + re.escape(ticker) + r"(?![\w])", text)
                               and any(re.search(r"(?<![\w])" + re.escape(product) + r"(?![\w])", text, re.I)
                                       for product in products if product and product.upper() != ticker))
        if product_with_ticker or re.search(cash_tag, text, re.I) or any(
            re.search(r"(?<![\w])" + re.escape(alias) + r"(?![\w])", text, re.I)
            for alias in aliases
        ):
            matched.append(ticker)
    return matched


def candidate_id(leader_id: str, article: dict) -> str:
    stable = "|".join((leader_id, str(article.get("url") or ""), str(article.get("title") or "")))
    return hashlib.sha256(stable.encode()).hexdigest()[:20]


def build(config: dict, candidate_filter: dict, previous: dict, now: datetime, fetch=feed,
          sec_companies=None, watchlist=None) -> dict:
    companies = candidate_filter.get("companies", {})
    universe = set(candidate_filter.get("deepReview", []))
    old = {row["candidateId"]: row for row in previous.get("candidates", []) if row.get("candidateId")}
    rows, seen, unmapped, leader_results = [], set(), [], {}
    for leader in config.get("publicOpinion", []):
        query = f'"{leader["name"]}" biotech OR biopharma'
        articles = fetch(query)
        leader_results[leader["id"]] = len(articles)
        for article in articles:
            title = str(article.get("title") or "").rpartition(" - ")[0] or str(article.get("title") or "")
            text = " ".join((title, str(article.get("content") or "")))
            tickers = map_tickers(text, companies, universe, sec_companies, watchlist)
            if not tickers:
                unmapped.append({"leaderId": leader["id"], "leader": leader["name"],
                                 "publishedAt": published_day(article), "headline": title.strip(),
                                 "sourceUrl": article.get("url")})
                continue
            cid = candidate_id(leader["id"], article)
            if cid in seen:
                continue
            seen.add(cid)
            prior = old.get(cid, {})
            rows.append({
                "candidateId": cid,
                "leaderId": leader["id"],
                "leader": leader["name"],
                "role": leader.get("role"),
                "publishedAt": published_day(article),
                "discoveredAt": prior.get("discoveredAt") or now.isoformat(timespec="seconds"),
                "tickers": tickers,
                "headline": title.strip(),
                "source": article.get("source"),
                "sourceUrl": article.get("url"),
                "reviewStatus": prior.get("reviewStatus", "needs-human-quote"),
                "reviewNote": prior.get("reviewNote", ""),
            })
    # Keep previously discovered candidates inside the append-only review queue,
    # even when they age out of the search window. Human review status survives.
    for cid, row in old.items():
        if cid not in seen:
            rows.append(row)
    rows.sort(key=lambda row: (row.get("publishedAt") or "", row.get("leader") or ""), reverse=True)
    pending = [row for row in rows if row.get("reviewStatus") == "needs-human-quote"]
    new_ids = {row["candidateId"] for row in rows} - set(old)
    scanned = sum(leader_results.values())
    return {
        "schemaVersion": 1,
        "generatedAt": now.isoformat(timespec="seconds"),
        "method": "Google News discovery; deep-review company mapping; human exact-quote verification required",
        "summary": {"articlesScanned": scanned, "candidates": len(rows), "newCandidates": len(new_ids),
                    "pendingReview": len(pending), "unmappedArticles": len(unmapped)},
        "leaderResults": leader_results,
        "candidates": rows,
        "unmappedExamples": unmapped[:20],
    }


def render(payload: dict) -> str:
    summary = payload["summary"]
    lines = [
        "# 公开观点人工核验队列", "",
        f"> 生成：{payload['generatedAt']}。扫描 {summary.get('articlesScanned', 0)} 条；可映射候选 {summary['candidates']} 条；新增 {summary['newCandidates']} 条；待核验 {summary['pendingReview']} 条。", "",
        "> 这里只负责发现，不判断观点方向，也不自动形成买卖信号。必须打开原始来源，确认确切原文、发布时间、股票、方向和证伪条件后，才能写入 opinion-calls.json 并开始前瞻计分。", "",
        "| 发布日 | 评论者 | 可能相关股票 | 标题 | 状态 |", "|---|---|---|---|---|",
    ]
    for row in payload.get("candidates", []):
        lines.append(
            f"| {row.get('publishedAt') or '—'} | {row['leader']} | {', '.join(row.get('tickers', [])) or '—'} | "
            f"[{row['headline']}]({row.get('sourceUrl') or ''}) | {row.get('reviewStatus', 'needs-human-quote')} |"
        )
    if not payload.get("candidates"):
        lines.append("| — | 暂无匹配 | — | — | — |")
    lines += ["", "## 搜索覆盖诊断", "", "| 评论者 | RSS 返回 |", "|---|---:|"]
    for leader, count in payload.get("leaderResults", {}).items():
        lines.append(f"| {leader} | {count} |")
    if payload.get("unmappedExamples"):
        lines += ["", "以下内容被发现，但未提到当前深审公司，因此不能冒充可计分的个股观点：", ""]
        for row in payload["unmappedExamples"][:8]:
            lines.append(f"- {row.get('publishedAt') or '—'} · {row['leader']} · [{row['headline']}]({row.get('sourceUrl') or ''})")
    lines += ["", "## 人工核验后需要记录", "", "- 原始页面可见的逐字引用（至少 20 个字符）", "- 原始发布时间和首次发现时间", "- 明确的股票代码与 positive / negative / neutral 方向", "- 观点理由与一个可验证的证伪条件", "- 不能从采访嘉宾的观点推断主持人的观点"]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--today", help="ISO date/time for reproducible runs")
    args = parser.parse_args()
    now = datetime.fromisoformat(args.today).replace(tzinfo=timezone.utc) if args.today else datetime.now(timezone.utc)
    payload = build(load(CONFIG, {}), load(FILTER, {}), load(STATE, {}), now,
                    sec_companies=load(ROOT / "state/sec-company-tickers.json", {}),
                    watchlist=load(ROOT / "trend-agent/event-watchlist.json", {}))
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
