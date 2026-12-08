"""Compare specialist-fund disclosures with contemporaneous Serenity decisions.

Fund signals become visible on the SEC filing date, never the 13F period end.
Serenity uses only a review whose reviewed_at date is on or before that filing
date.  Returns are measured 20/60/120 trading sessions later versus XBI.  This is
an evaluation report, not a trading rule.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from statistics import mean

from benchmark_evaluator import (
    download_prices,
    future_return,
    holding_max_drawdown,
    load_reason_events,
    possible_reason_events,
)

ROOT = Path(__file__).resolve().parents[1]
OPINIONS = ROOT / "state/opinion-benchmark.json"
ASSESSMENTS = ROOT / "state/serenity-auto-assessments.json"
STATE = ROOT / "state/fund-vs-serenity.json"
REPORT = ROOT / "outputs/fund-vs-serenity.md"
HORIZONS = (20, 60, 120)
RANDOM_SEED = 1729
MIN_MATURE = 30
POSITIVE = "bullish"
NEGATIVE = "bearish"
NEUTRAL = "neutral"


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def stable_id(parts: list[str]) -> str:
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:20]


def fund_direction(row: dict, source: str) -> str:
    if source == "13f":
        return {"new": POSITIVE, "added": POSITIVE, "trimmed": NEGATIVE, "exited": NEGATIVE}.get(
            str(row.get("change") or "").lower(), NEUTRAL
        )
    form = str(row.get("form") or "").upper().replace("SCHEDULE ", "")
    # An initial ownership filing is a newly visible stake. Amendments do not
    # disclose enough purchase/sale detail to infer direction.
    if row.get("initial") and form in {"13D", "13G", "SC 13D", "SC 13G"}:
        return POSITIVE
    return NEUTRAL


def normalize_signals(opinion: dict) -> list[dict]:
    out = []
    for row in opinion.get("fundSignals", []):
        visible = str(row.get("filed") or "")[:10]
        if not visible or not row.get("ticker"):
            continue
        direction = fund_direction(row, "13d-g")
        out.append({"signalId": stable_id(["13d-g", row.get("fund", ""), row["ticker"], visible,
                                            row.get("form", ""), str(row.get("percent"))]),
                    "source": "13D/13G", "fund": row.get("fund"), "ticker": row["ticker"],
                    "visibleDate": visible, "direction": direction, "url": row.get("url"),
                    "detail": row.get("form"), "period": None, "cik": row.get("cik"), "company": row.get("company") or row.get("companyName")})
    for row in opinion.get("fund13FSignals", []):
        visible = str(row.get("filed") or "")[:10]
        if not visible or not row.get("ticker"):
            continue
        direction = fund_direction(row, "13f")
        out.append({"signalId": stable_id(["13f", row.get("fund", ""), row["ticker"], visible,
                                            row.get("change", ""), str(row.get("shares"))]),
                    "source": "13F", "fund": row.get("fund"), "ticker": row["ticker"],
                    "visibleDate": visible, "direction": direction, "url": row.get("url"),
                    "detail": row.get("change"), "period": row.get("period"), "cik": row.get("cik"), "company": row.get("company") or row.get("companyName")})
    return sorted(out, key=lambda row: (row["visibleDate"], row["ticker"], row.get("fund") or "", row["source"]))


def reviewed_day(row: dict) -> str | None:
    for key in ("reviewed_at", "reviewedAt", "generated_at", "generatedAt", "as_of", "asOf"):
        value = row.get(key)
        if value:
            return str(value)[:10]
    return None


def serenity_direction(decision: str | None) -> str:
    return {"research-ready": POSITIVE, "reject": NEGATIVE, "watch": NEUTRAL}.get(
        str(decision or "").lower(), NEUTRAL
    )


def assessment_at(assessments: dict, ticker: str, visible: str) -> dict | None:
    eligible = []
    for row in assessments.get("companies", []):
        day = reviewed_day(row)
        if row.get("ticker") == ticker and day and day <= visible:
            eligible.append((day, row))
    return max(eligible, key=lambda item: item[0])[1] if eligible else None


def registry_index(registry: dict) -> dict:
    entries = list(registry.values()) if isinstance(registry, dict) else registry
    tickers, names = {}, {}
    for entry in entries:
        try:
            identifier = str(int(entry.get("cik_str") or entry.get("cik")))
        except (ValueError, TypeError):
            continue
        ticker = str(entry.get("ticker") or "").upper().strip()
        name = re.sub(r"[^a-z0-9]+", " ", str(entry.get("title") or entry.get("name") or "").lower()).strip()
        if ticker: tickers.setdefault(ticker, set()).add(identifier)
        if name: names.setdefault(name, set()).add(identifier)
    return {"tickers": tickers, "names": names}


def company_key(row: dict, registry: dict) -> tuple[str, str]:
    """Resolve only unambiguous exact SEC identifiers or exact company names."""
    index = registry if "tickers" in registry and "names" in registry else registry_index(registry)
    try:
        return ("cik", str(int(row.get("cik") or row.get("cik_str"))))
    except (ValueError, TypeError):
        pass
    ticker = str(row.get("ticker") or "").upper().strip()
    ids = index["tickers"].get(ticker, set())
    if len(ids) == 1: return ("cik", next(iter(ids)))
    name = re.sub(r"[^a-z0-9]+", " ", str(row.get("company") or row.get("companyName") or row.get("name") or "").lower()).strip()
    ids = index["names"].get(name, set())
    if len(ids) == 1: return ("cik", next(iter(ids)))
    return ("ticker", ticker)


def market_holidays(year: int) -> set[date]:
    """Regular NYSE full-day holidays; extraordinary closures are not inferred."""
    def observed(d):
        return d - timedelta(days=1) if d.weekday() == 5 else d + timedelta(days=1) if d.weekday() == 6 else d
    def nth(month, weekday, n):
        d = date(year, month, 1)
        return d + timedelta(days=(weekday - d.weekday()) % 7 + 7 * (n - 1))
    # Gregorian Easter, used for Good Friday.
    a = year % 19; b = year // 100; c = year % 100
    d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19*a + b - d - g + 15) % 30; i = c // 4; k = c % 4
    l = (32 + 2*e + 2*i - h - k) % 7; m = (a + 11*h + 22*l) // 451
    easter = date(year, (h+l-7*m+114)//31, (h+l-7*m+114)%31+1)
    memorial = date(year, 5, 31) - timedelta(days=(date(year, 5, 31).weekday()) % 7)
    days = {observed(date(year, 1, 1)), nth(2, 0, 3), easter-timedelta(days=2), memorial,
            observed(date(year, 7, 4)), nth(9, 0, 1), nth(11, 3, 4), observed(date(year, 12, 25))}
    if year >= 1998: days.add(nth(1, 0, 3))
    if year >= 2022: days.add(observed(date(year, 6, 19)))
    # NYSE remains open on the Friday preceding a Saturday New Year's Day.
    days.discard(date(year, 12, 31))
    return days


def trading_days_after(start: str, end: str) -> int:
    day, last = date.fromisoformat(start), date.fromisoformat(end)
    count = 0
    while day < last:
        day += timedelta(days=1)
        if day.weekday() < 5 and day not in market_holidays(day.year):
            count += 1
    return count


def matched_assessment(signal: dict, assessments: dict, registry: dict) -> tuple[dict | None, str | None]:
    key = company_key(signal, registry)
    rows = [r for r in assessments.get("companies", []) if company_key(r, registry) == key
            and reviewed_day(r) and r.get("serenity_decision") is not None]
    prior = [r for r in rows if reviewed_day(r) <= signal["visibleDate"]]
    if prior:
        return max(prior, key=reviewed_day), "prior"
    later = [r for r in rows if reviewed_day(r) > signal["visibleDate"]
             and trading_days_after(signal["visibleDate"], reviewed_day(r)) <= 10]
    if later:
        return min(later, key=reviewed_day), "post10"
    # Historical re-grade (fund_signal_regrade.py): filings up to the signal date, graded later; reported separately.
    regrade = [r for r in assessments.get("regrades", []) if company_key(r, registry) == key and reviewed_day(r) == signal["visibleDate"]]
    return (regrade[0], "regrade") if regrade else (None, None)


def price_outcome(ticker: str, visible: str, direction: str, horizon: int,
                  prices: dict[str, dict[str, float]],
                  reason_events: dict[str, list[dict]] | None = None) -> dict | None:
    stock = future_return(prices.get(ticker, {}), visible, horizon)
    xbi = future_return(prices.get("XBI", {}), visible, horizon)
    if not stock or not xbi:
        return None
    excess = stock[2] - xbi[2]
    signed = excess if direction == POSITIVE else -excess
    hit = signed > 0
    return {"ticker": ticker, "horizon": horizon, "startDate": visible, "targetDate": stock[0],
            "stockReturn": stock[2], "xbiReturn": xbi[2], "excessXbi": excess,
            "signedExcessXbi": signed, "directionHit": hit,
            "maxDrawdown": holding_max_drawdown(prices.get(ticker, {}), visible, horizon),
            "xbiMaxDrawdown": holding_max_drawdown(prices.get("XBI", {}), visible, horizon),
            "possibleReasons": possible_reason_events(reason_events or {}, ticker, visible, stock[0]) if not hit else []}


def random_ticker(universe: list[str], excluded: str, key: str) -> str | None:
    choices = sorted(ticker for ticker in universe if ticker != excluded)
    if not choices:
        return None
    digest = hashlib.sha256(f"{RANDOM_SEED}|{key}".encode()).hexdigest()
    return choices[int(digest[:12], 16) % len(choices)]


def group_metrics(rows: list[dict]) -> dict:
    return {"samples": len(rows),
            "hitRate": mean(row["directionHit"] for row in rows) if rows else None,
            "meanExcessXbi": mean(row["excessXbi"] for row in rows) if rows else None,
            "meanSignedExcessXbi": mean(row["signedExcessXbi"] for row in rows) if rows else None,
            "meanMaxDrawdown": mean(row["maxDrawdown"] for row in rows if row["maxDrawdown"] is not None) if rows else None,
            "meanXbiMaxDrawdown": mean(row["xbiMaxDrawdown"] for row in rows if row["xbiMaxDrawdown"] is not None) if rows else None}


def build(opinion: dict, assessments: dict, prices: dict[str, dict[str, float]], generated_at: datetime,
          reason_events: dict[str, list[dict]] | None = None, registry: dict | None = None) -> dict:
    registry = registry_index(registry or {})
    signals = normalize_signals(opinion)
    universe = sorted({row["ticker"] for row in signals})
    observations = []
    for signal in signals:
        assessment, match_type = matched_assessment(signal, assessments, registry)
        s_decision = assessment.get("serenity_decision") if assessment else None
        s_direction = serenity_direction(s_decision)
        base = {**signal, "serenityReviewedAt": reviewed_day(assessment) if assessment else None,
                "serenityDecision": s_decision, "serenityDirection": s_direction, "pairingType": match_type, "horizons": {}}
        for horizon in HORIZONS:
            fund = price_outcome(signal["ticker"], signal["visibleDate"], signal["direction"], horizon, prices, reason_events) \
                if signal["direction"] != NEUTRAL else None
            serenity = price_outcome(signal["ticker"], signal["visibleDate"], s_direction, horizon, prices, reason_events) \
                if s_direction != NEUTRAL else None
            choice = random_ticker(universe, signal["ticker"], f"{signal['signalId']}|{horizon}")
            random_result = price_outcome(choice, signal["visibleDate"], signal["direction"], horizon, prices, reason_events) \
                if choice and signal["direction"] != NEUTRAL else None
            base["horizons"][str(horizon)] = {"status": "mature" if fund or serenity else "waiting",
                                               "fund": fund, "serenity": serenity,
                                               "random": random_result, "randomTicker": choice}
        observations.append(base)

    by_horizon = {}
    for horizon in HORIZONS:
        fund_rows, serenity_rows, random_rows, both_bullish, conflicts = [], [], [], [], []
        for row in observations:
            result = row["horizons"][str(horizon)]
            if result["fund"]:
                fund_rows.append(result["fund"])
            if result["serenity"] and row["pairingType"] == "prior":
                serenity_rows.append(result["serenity"])
            if result["random"]:
                random_rows.append(result["random"])
            if result["fund"] and result["serenity"] and row["pairingType"] == "prior":
                if row["direction"] == POSITIVE and row["serenityDirection"] == POSITIVE:
                    both_bullish.append(result["fund"])
                elif row["direction"] != row["serenityDirection"]:
                    conflicts.append(result["fund"])
        groups = {"fund": group_metrics(fund_rows), "serenity": group_metrics(serenity_rows),
                  "random": group_metrics(random_rows), "bothBullish": group_metrics(both_bullish),
                  "directionConflict": group_metrics(conflicts)}
        mature = min(groups["fund"]["samples"], groups["serenity"]["samples"])
        by_horizon[str(horizon)] = {"groups": groups, "verdict": "样本不足" if mature < MIN_MATURE else "可进行描述性比较",
                                    "minimumRequired": MIN_MATURE}
    return {"schemaVersion": 1, "generatedAt": generated_at.isoformat(timespec="seconds"),
            "method": "SEC filed-date freeze; prior and subsequent 10 trading day Serenity separated; 20/60/120 trading sessions; XBI excess and holding-period drawdown; fixed-seed random baseline",
            "limits": ["13F uses filed date, not quarter-end period", "13D/13G amendments are neutral because direction is not inferable",
                       "saved Serenity history may be incomplete; subsequent reviews are retrospective and not predictive", "regular NYSE holidays used; exceptional closures not modeled", "fewer than 30 mature paired observations means no conclusion"],
            "summary": {"signals": len(signals), "directionalFundSignals": sum(r["direction"] != NEUTRAL for r in signals),
                        "withContemporaneousSerenity": sum(r["pairingType"] == "prior" for r in observations),
                        "withPost10Serenity": sum(r["pairingType"] == "post10" for r in observations),
                        "withHistoricalRegrade": sum(r["pairingType"] == "regrade" for r in observations)},
            "horizons": by_horizon, "pairingMetrics": {kind: {str(h): group_metrics([r["horizons"][str(h)]["serenity"] for r in observations if r["pairingType"] == kind and r["horizons"][str(h)]["serenity"]]) for h in HORIZONS} for kind in ("prior", "post10", "regrade")}, "observations": observations}


def render(payload: dict) -> str:
    summary = payload["summary"]
    lines = ["# 专业基金行为 vs Serenity 同截止时间对比", "",
             f"> 生成：{payload['generatedAt']}。基金信号 {summary['signals']} 条，其中有方向 {summary['directionalFundSignals']} 条；"
             f"信号当日或之前存在 Serenity 评级 {summary['withContemporaneousSerenity']} 条；事后 10 个交易日内 {summary['withPost10Serenity']} 条。", "",
             "> 13F 一律从 SEC 申报日开始计算，不使用季度末日期。13D/13G 修订没有足够交易方向信息，保持中性。所有交易均为纸面评测。", ""]
    lines += ["## 配对分栏", "", "| 指标 | 事前配对 | 事后 10 日内评级 | 历史重评 |", "|---|---:|---:|---:|", f"| 信号数 | {summary['withContemporaneousSerenity']} | {summary['withPost10Serenity']} | {summary.get('withHistoricalRegrade', 0)} |"]
    for h in HORIZONS:
        lines.append(f"| {h} 日 Serenity 成熟方向样本 | {payload['pairingMetrics']['prior'][str(h)]['samples']} | {payload['pairingMetrics']['post10'][str(h)]['samples']} | {payload['pairingMetrics'].get('regrade', {}).get(str(h), {}).get('samples', 0)} |")
    lines += ["", "事后评级仅供回顾，不代表申报时已知，交易日按纽约证券交易所常规休市日计算。历史重评只用信号日当天或之前提交的 10-K/10-Q，按同一规则事后重算，是重建结果而不是当时有人看到的评级，不并入事前配对。重评时摘录引文的模型可能已经知道后来的结果（前视偏差），模型只摘原文、由代码判分，影响较小但不能排除。", ""]
    for kind, title in (("prior", "事前配对"), ("post10", "事后 10 日内评级"), ("regrade", "历史重评（只用信号日前的文件）")):
        lines += [f"### {title}", "", "| 公司 | 信号日期 | 冻结评级日期 | 评级 |", "|---|---|---|---|"]
        for row in payload["observations"]:
            if row["pairingType"] == kind:
                lines.append(f"| {row['ticker']} | {row['visibleDate']} | {row['serenityReviewedAt']} | {row['serenityDecision']} |")
        lines.append("")
    fmt = lambda value: "—" if value is None else f"{value:+.1%}"
    hit = lambda value: "—" if value is None else f"{value:.0%}"
    names = {"fund": "专业基金", "serenity": "Serenity", "random": "固定种子随机组合",
             "bothBullish": "两者都看多", "directionConflict": "方向相反"}
    for horizon in HORIZONS:
        block = payload["horizons"][str(horizon)]
        lines += [f"## {horizon} 个交易日", "", f"> 结论：**{block['verdict']}**（成熟配对样本至少需要 {block['minimumRequired']}）。", "",
                  "| 分组 | 成熟样本 | 方向命中率 | 平均超额 XBI | 方向调整后平均超额 | 最大回撤 | XBI最大回撤 |", "|---|---:|---:|---:|---:|---:|---:|"]
        for key in ("fund", "serenity", "random", "bothBullish", "directionConflict"):
            row = block["groups"][key]
            lines.append(f"| {names[key]} | {row['samples']} | {hit(row['hitRate'])} | {fmt(row['meanExcessXbi'])} | {fmt(row['meanSignedExcessXbi'])} | {fmt(row['meanMaxDrawdown'])} | {fmt(row['meanXbiMaxDrawdown'])} |")
        lines.append("")
    lines += ["## 等待成熟与审计边界", "", "- 没有足够未来交易日价格的信号保留为 `waiting`。",
              "- 事后评级单列，不计入事前结果；不会倒填为申报时已知。", "- watch 与 13D/13G 修订均为中性，不计入方向命中率。",
              "- 基金披露和 Serenity 都不是自动买卖信号；样本不足时不比较谁更准。"]
    misses = []
    for observation in payload["observations"]:
        for horizon, block in observation["horizons"].items():
            for label in ("fund", "serenity"):
                outcome = block.get(label)
                if outcome and outcome.get("possibleReasons"):
                    misses.append((observation["ticker"], observation["visibleDate"], horizon, label, outcome["possibleReasons"]))
    lines += ["", "## 未命中样本的同期事件事实", "",
              "> 只列持有期内已经记录的事实和链接，作为可能原因候选，不作因果判断。", ""]
    if not misses:
        lines.append("暂无可列事件。")
    for ticker, visible, horizon, label, events in misses:
        lines.append(f"### {ticker} · {visible} · {horizon}日 · {names[label]}")
        for event in events:
            source = f"[来源]({event['url']})" if event.get("url") else "无链接"
            lines.append(f"- {event['date']} · {event['title']}（{source}）")
        lines.append("")
    return "\n".join(lines) + "\n"


HISTORY_DB = ROOT / "state/investment-score-history.db"


def frozen_ratings(path: Path = HISTORY_DB) -> list[dict]:
    """Serenity decisions frozen each day by performance_tracker.py (append-only predictions table, from 2026-11-02).
    The latest-assessment file holds only today's grade, so without these rows no fund signal could be paired."""
    import sqlite3
    if not path.exists():
        return []
    con = sqlite3.connect(path)
    try:
        rows = con.execute("SELECT ticker, as_of, serenity_decision FROM predictions").fetchall()
    except sqlite3.Error:
        return []
    finally:
        con.close()
    return [{"ticker": t, "as_of": a, "serenity_decision": d, "source": "frozen daily ledger"} for t, a, d in rows]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--no-market", action="store_true", help="write waiting rows without downloading prices")
    args = parser.parse_args()
    opinion, assessments = load(OPINIONS, {}), load(ASSESSMENTS, {"companies": []})
    import fund_signal_regrade
    assessments = {"companies": frozen_ratings(), "regrades": fund_signal_regrade.as_assessments(fund_signal_regrade.load())}
    signals = normalize_signals(opinion)
    prices = {}
    if signals and not args.no_market:
        start = (date.fromisoformat(min(row["visibleDate"] for row in signals)) - timedelta(days=7)).isoformat()
        tickers = sorted({row["ticker"] for row in signals} | {"XBI"})
        prices = download_prices(tickers, start, (date.today() + timedelta(days=2)).isoformat())
    payload = build(opinion, assessments, prices, datetime.now(timezone.utc), load_reason_events(), load(ROOT / "state/sec-company-tickers.json", {}))
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    REPORT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
