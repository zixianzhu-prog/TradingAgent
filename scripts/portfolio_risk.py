"""Read-only portfolio risk report for paper-only order tickets.

This module does not alter positions or order rules.  It measures what the
individually-sized tickets look like together: correlation, drawdown, historical
VaR, overnight gaps, liquidity and shared event exposure.
"""
from __future__ import annotations

import argparse
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
BENCHMARKS = ("XBI", "IHI", "SPY")
CATALYSTS = {
    "Diagnostics": ["FDA diagnostic guidance", "CMS/reimbursement policy", "payer coverage", "clinical validation"],
    "Imaging & devices": ["FDA device clearance", "CMS/reimbursement policy", "hospital capital budgets"],
    "Drug discovery": ["FDA clinical guidance", "trial readout", "pharma R&D budgets", "partner milestone"],
    "Clinical data & software": ["health-data regulation", "payer coverage", "customer retention"],
}


def read(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def selected_tickets(payload: dict) -> list[dict]:
    return [row for row in payload.get("tickets", []) if row.get("action") in {"buy", "starter"} and row.get("positionPct", 0) > 0]


def download_ohlcv(tickers: list[str], start: str, end: str) -> dict[str, list[dict]]:
    import yfinance as yf

    output = {}
    for ticker in tickers:
        frame = yf.download(ticker, start=start, end=end, auto_adjust=False, progress=False)
        rows = []
        if not frame.empty:
            for index, row in frame.iterrows():
                def scalar(name):
                    value = row[name]
                    return float(value.iloc[0] if getattr(value, "ndim", 0) else value)
                rows.append({"date": index.date().isoformat(), "open": scalar("Open"),
                             "close": scalar("Close"), "volume": scalar("Volume")})
        output[ticker] = rows
    return output


def daily_returns(rows: list[dict]) -> dict[str, float]:
    ordered = sorted(rows, key=lambda row: row["date"])
    return {ordered[i]["date"]: ordered[i]["close"] / ordered[i - 1]["close"] - 1
            for i in range(1, len(ordered)) if ordered[i - 1]["close"]}


def pearson(left: dict[str, float], right: dict[str, float]) -> float | None:
    dates = sorted(set(left) & set(right))
    if len(dates) < 3:
        return None
    xs, ys = [left[d] for d in dates], [right[d] for d in dates]
    mx, my = mean(xs), mean(ys)
    numerator = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    denominator = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return numerator / denominator if denominator else None


def correlation_report(series: dict[str, dict[str, float]], selected: list[str]) -> dict:
    names = [*selected, *[ticker for ticker in BENCHMARKS if ticker in series]]
    matrix = {left: {right: pearson(series[left], series[right]) for right in names} for left in names}
    high = []
    for i, left in enumerate(selected):
        for right in selected[i + 1:]:
            value = matrix[left][right]
            if value is not None and value >= 0.6:
                high.append({"left": left, "right": right, "correlation": value})
    benchmark = {ticker: {bench: matrix[ticker].get(bench) for bench in BENCHMARKS} for ticker in selected}
    return {"matrix": matrix, "highCorrelationPairs": high, "benchmarkCorrelation": benchmark}


def portfolio_returns(series: dict[str, dict[str, float]], weights: dict[str, float]) -> dict[str, float]:
    available = [set(series[ticker]) for ticker in weights if series.get(ticker)]
    if not available:
        return {}
    dates = sorted(set.intersection(*available))
    # Weights are shares of the whole paper portfolio.  Uninvested cash earns 0,
    # so the 5% proposed sleeve is not rescaled to 100%.
    return {day: sum(weights[ticker] * series[ticker][day] for ticker in weights) for day in dates}


def max_drawdown(returns: dict[str, float]) -> dict:
    wealth = peak = 1.0
    worst = 0.0
    peak_day = trough_day = None
    current_peak_day = None
    for day, value in sorted(returns.items()):
        wealth *= 1 + value
        if wealth >= peak:
            peak, current_peak_day = wealth, day
        drawdown = wealth / peak - 1
        if drawdown < worst:
            worst, peak_day, trough_day = drawdown, current_peak_day, day
    return {"maxDrawdown": worst, "peakDate": peak_day, "troughDate": trough_day}


def historical_var(returns: dict[str, float], confidence: float = 0.95) -> float | None:
    values = sorted(returns.values())
    if not values:
        return None
    index = max(0, math.ceil((1 - confidence) * len(values)) - 1)
    return max(0.0, -values[index])


def window_metrics(returns: dict[str, float], sessions: int | None) -> dict:
    rows = dict(sorted(returns.items())[-sessions:]) if sessions else returns
    return {**max_drawdown(rows), "var95OneDay": historical_var(rows),
            "worstDays": [{"date": day, "return": value} for day, value in sorted(rows.items(), key=lambda item: item[1])[:5]],
            "sessions": len(rows)}


def gap_report(price_rows: dict[str, list[dict]], tickers: list[str], sessions: int = 252) -> dict:
    output = {}
    for ticker in tickers:
        rows = sorted(price_rows.get(ticker, []), key=lambda row: row["date"])[-(sessions + 1):]
        gaps = []
        for index in range(1, len(rows)):
            if rows[index - 1]["close"]:
                gaps.append({"date": rows[index]["date"], "gap": rows[index]["open"] / rows[index - 1]["close"] - 1})
        values = sorted(item["gap"] for item in gaps)
        output[ticker] = {
            "observations": len(values), "gap10PctCount": sum(abs(value) >= 0.10 for value in values),
            "worstGap": values[0] if values else None, "bestGap": values[-1] if values else None,
        }
    return output


def liquidity_report(price_rows: dict[str, list[dict]], tickets: list[dict], portfolio_usd: float) -> dict:
    output = {}
    for ticket in tickets:
        rows = price_rows.get(ticket["ticker"], [])[-60:]
        adv = mean(row["close"] * row["volume"] for row in rows) if rows else None
        amount = portfolio_usd * float(ticket["positionPct"])
        output[ticket["ticker"]] = {"suggestedUsd": amount, "averageDollarVolume60d": adv,
                                    "shareOfAverageDollarVolume": amount / adv if adv else None}
    return output


def exposure_report(tickets: list[dict], company_rows: dict[str, dict]) -> dict:
    segments: dict[str, list[str]] = {}
    catalysts: dict[str, list[str]] = {}
    for ticket in tickets:
        ticker = ticket["ticker"]
        segment = company_rows.get(ticker, {}).get("segment") or "Unclassified"
        segments.setdefault(segment, []).append(ticker)
        for catalyst in CATALYSTS.get(segment, ["company-specific evidence"]):
            catalysts.setdefault(catalyst, []).append(ticker)
    return {"segments": segments,
            "sharedCatalysts": {key: value for key, value in catalysts.items() if len(value) >= 2}}


def build(tickets_payload: dict, price_rows: dict[str, list[dict]], company_rows: dict[str, dict]) -> dict:
    tickets = selected_tickets(tickets_payload)
    tickers = [row["ticker"] for row in tickets]
    returns = {ticker: daily_returns(price_rows.get(ticker, [])) for ticker in [*tickers, *BENCHMARKS]}
    weights = {row["ticker"]: float(row["positionPct"]) for row in tickets}
    portfolio = portfolio_returns(returns, weights)
    missing = [ticker for ticker in [*tickers, *BENCHMARKS] if len(price_rows.get(ticker, [])) < 2]
    return {
        "generatedAt": datetime.now(timezone.utc).isoformat(), "paperOnly": True,
        "dataStatus": "complete" if not missing else "partial", "missingPriceHistory": missing,
        "portfolioUsd": tickets_payload.get("portfolioUsd"), "totalProposedWeight": sum(weights.values()),
        "positions": [{"ticker": row["ticker"], "action": row["action"], "weight": row["positionPct"]} for row in tickets],
        "correlations": correlation_report(returns, tickers),
        "risk": {"oneYear": window_metrics(portfolio, 252), "threeYear": window_metrics(portfolio, 756)},
        "gaps": gap_report(price_rows, tickers),
        "liquidity": liquidity_report(price_rows, tickets, float(tickets_payload.get("portfolioUsd") or 0)),
        "eventExposure": exposure_report(tickets, company_rows),
        "limitations": ["Historical risk is not a forecast.", "The uninvested portfolio share is treated as zero-return cash.",
                        "Shared catalysts are rule-based labels, not causal estimates."],
    }


def pct(value) -> str:
    return "—" if value is None else f"{value:.1%}"


def corr(value) -> str:
    return "—" if value is None else f"{value:.2f}"


def write_markdown(payload: dict, path: Path) -> None:
    lines = ["# 纸面组合风险", "", "> 只读报告：不调整仓位、不连接券商。未投资部分按零收益现金处理。", "",
             f"建议总仓位：**{pct(payload['totalProposedWeight'])}**；假设组合：${payload['portfolioUsd']:,.0f}。", "",
             "## 高相关组合（≥0.6）", ""]
    pairs = payload["correlations"]["highCorrelationPairs"]
    lines += [f"- {row['left']} / {row['right']}：{row['correlation']:.2f}" for row in pairs] or ["- 暂无"]
    lines += ["", "## 组合历史风险", "", "| 窗口 | 交易日 | 最大回撤 | 95% 单日 VaR |", "| --- | ---: | ---: | ---: |"]
    for key, label in (("oneYear", "1 年"), ("threeYear", "3 年")):
        row = payload["risk"][key]
        lines.append(f"| {label} | {row['sessions']} | {pct(row['maxDrawdown'])} | {pct(row['var95OneDay'])} |")
    lines += ["", "最差的5个组合交易日（按可用共同历史）：", ""]
    for row in payload["risk"]["threeYear"]["worstDays"]:
        lines.append(f"- {row['date']}：{pct(row['return'])}")
    lines += ["", "## 与行业及市场基准的相关性", "", "| 股票 | XBI | IHI | SPY |", "| --- | ---: | ---: | ---: |"]
    for position in payload["positions"]:
        ticker = position["ticker"]
        row = payload["correlations"]["benchmarkCorrelation"][ticker]
        lines.append(f"| {ticker} | {corr(row.get('XBI'))} | {corr(row.get('IHI'))} | {corr(row.get('SPY'))} |")
    lines += ["", "## 跳空与流动性", "", "| 股票 | ≥10% 跳空次数 | 最差跳空 | 建议金额/60日均成交额 |", "| --- | ---: | ---: | ---: |"]
    for position in payload["positions"]:
        ticker = position["ticker"]
        lines.append(f"| {ticker} | {payload['gaps'][ticker]['gap10PctCount']} | {pct(payload['gaps'][ticker]['worstGap'])} | "
                     f"{payload['liquidity'][ticker]['shareOfAverageDollarVolume']:.4%} |")
    lines += ["", "## 共同事件暴露", ""]
    for catalyst, tickers in payload["eventExposure"]["sharedCatalysts"].items():
        lines.append(f"- {catalyst}：{', '.join(tickers)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only risk report for paper order tickets")
    parser.add_argument("--tickets", default=str(ROOT / "state/order-tickets.json"))
    parser.add_argument("--json-output", default=str(ROOT / "state/portfolio-risk.json"))
    parser.add_argument("--markdown-output", default=str(ROOT / "outputs/portfolio-risk.md"))
    args = parser.parse_args()
    tickets_payload = read(Path(args.tickets), {})
    tickets = selected_tickets(tickets_payload)
    end = date.today() + timedelta(days=1)
    start = end - timedelta(days=3 * 366 + 15)
    prices = download_ohlcv([row["ticker"] for row in tickets] + list(BENCHMARKS), start.isoformat(), end.isoformat())
    if not any(prices.get(row["ticker"]) for row in tickets):
        raise RuntimeError("No position price history downloaded; refusing to write an empty risk report")
    companies = read(ROOT / "state/candidate-filter.json", {}).get("companies", {})
    payload = build(tickets_payload, prices, companies)
    Path(args.json_output).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(payload, Path(args.markdown_output))
    print(json.dumps({"positions": len(payload["positions"]), "weight": payload["totalProposedWeight"],
                      "highCorrelationPairs": len(payload["correlations"]["highCorrelationPairs"])}))


if __name__ == "__main__":
    main()
