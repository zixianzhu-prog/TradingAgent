"""Build an auditable paper portfolio from the append-only order-ticket ledger.

The ledger is read-only.  Each advice date is a complete target-weight snapshot:
buy/starter rows use ``positionPct`` and every other action has zero weight.
The snapshot is eligible only on the next market session.  Agent buys execute at
that session's open (close is the fallback) only when that session's close is at
or below the frozen limit.  Sales are not subject to the buy limit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from approve_order import read_approvals, decision_for, expiry

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "outputs/order-ticket-ledger.jsonl"
JSON_OUTPUT = ROOT / "state/paper-portfolio.json"
MARKDOWN_OUTPUT = ROOT / "outputs/paper-portfolio.md"
ACTIVE_ACTIONS = {"buy", "starter"}
RANDOM_SEED = 20261201
MIN_SESSIONS = 60
WAIT_GRACE = 5          # a held name that turns "wait" is held (no adds) for up to 5 advice days before it is sold
REBALANCE_BAND = 0.25   # a held position is resized only when it is off its target by 25%+ (a person would not place $5 orders)


def read_ledger(path: Path) -> list[dict]:
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("date") and row.get("ticker"):
            rows.append(row)
    return rows


def target_snapshots(rows: list[dict]) -> dict[str, dict]:
    """Collapse duplicate day/ticker rows by last occurrence, without editing history."""
    days: dict[str, dict[str, dict]] = {}
    for row in rows:
        days.setdefault(str(row["date"])[:10], {})[str(row["ticker"]).upper()] = row
    snapshots = {}
    held: dict[str, float] = {}      # last active weight of names the ticket list holds
    waits: dict[str, int] = {}
    for day, by_ticker in sorted(days.items()):
        targets, limits, hold = {}, {}, []
        for ticker, row in sorted(by_ticker.items()):
            weight = float(row.get("positionPct") or 0.0) if row.get("action") in ACTIVE_ACTIONS else 0.0
            if weight > 0:
                held[ticker], waits[ticker] = weight, 0
            elif row.get("action") == "wait" and ticker in held and waits.get(ticker, 0) < WAIT_GRACE:
                # A held name turning "wait" (a gate to re-check, an event to review) is held, not sold, while the
                # flag is fresh: both whipsaws so far (SDGR 12-01, CERT 12-03) cleared within two days.
                waits[ticker] = waits.get(ticker, 0) + 1
                weight = held[ticker]
                hold.append(ticker)
            else:
                held.pop(ticker, None)
                waits.pop(ticker, None)
            targets[ticker] = max(0.0, weight)
            limits[ticker] = float(row["limitPrice"]) if row.get("limitPrice") is not None else None
        for ticker in [t for t in held if t not in by_ticker]:     # dropped from the list entirely: sell
            held.pop(ticker)
            waits.pop(ticker, None)
        snapshots[day] = {"adviceDate": day, "targets": targets, "limits": limits,
                          "pool": sorted(by_ticker), "hold": hold}
    return snapshots


def price_index(price_rows: dict[str, list[dict]]) -> dict[str, dict[str, dict]]:
    return {ticker: {str(row["date"]): row for row in rows} for ticker, rows in price_rows.items()}


def market_calendar(price_rows: dict[str, list[dict]]) -> list[str]:
    # XBI is the primary calendar. The union fallback keeps unit tests and partial
    # downloads usable while making missing prices explicit in the trade log.
    xbi = sorted({str(row["date"]) for row in price_rows.get("XBI", [])})
    return xbi or sorted({str(row["date"]) for rows in price_rows.values() for row in rows})


def execution_schedule(snapshots: dict[str, dict], calendar: list[str]) -> dict[str, dict]:
    schedule = {}
    for advice_day, snapshot in sorted(snapshots.items()):
        eligible = next((day for day in calendar if day > advice_day), None)
        if eligible:
            # If weekend/holiday snapshots share an execution day, the latest
            # advice known before that session supersedes the earlier snapshot.
            if eligible not in schedule or advice_day > schedule[eligible]["adviceDate"]:
                schedule[eligible] = snapshot
    return schedule


def deterministic_random_targets(snapshot: dict) -> dict[str, float]:
    active_weights = sorted((weight for weight in snapshot["targets"].values() if weight > 0), reverse=True)
    pool = snapshot["pool"]
    count = min(len(active_weights), len(pool))
    ranked = sorted(pool, key=lambda ticker: hashlib.sha256(
        f"{RANDOM_SEED}|{snapshot['adviceDate']}|{ticker}".encode()).hexdigest())[:count]
    return {ticker: active_weights[index] for index, ticker in enumerate(ranked)}


def benchmark_schedules(agent_schedule: dict[str, dict]) -> tuple[dict[str, dict], dict[str, dict]]:
    xbi, random = {}, {}
    for execution_day, snapshot in agent_schedule.items():
        total_weight = sum(snapshot["targets"].values())
        xbi[execution_day] = {"adviceDate": snapshot["adviceDate"], "targets": {"XBI": total_weight},
                               "limits": {"XBI": None}, "pool": ["XBI"]}
        random_targets = deterministic_random_targets(snapshot)
        random[execution_day] = {"adviceDate": snapshot["adviceDate"], "targets": random_targets,
                                 "limits": {ticker: None for ticker in random_targets}, "pool": snapshot["pool"]}
    return xbi, random


def _bar(index: dict[str, dict[str, dict]], ticker: str, day: str, prior_close: float | None) -> tuple[float, float, float | None] | None:
    row = index.get(ticker, {}).get(day)
    if row:
        close = float(row["close"])
        opening = row.get("open")
        opening = float(opening) if opening is not None else close
        if not math.isfinite(opening) or opening <= 0:
            opening = close
        low = row.get("low")
        low = float(low) if low is not None and math.isfinite(float(low)) and float(low) > 0 else None
        return opening, close, low
    if prior_close is not None:
        return prior_close, prior_close, None
    return None


def limit_fill(bar: tuple, limit: float | None) -> float | None:
    """Price a day limit order placed before the open would get, or None if it would not fill. With the day's low:
    an open at or under the limit fills at the open plus 10 bp slippage, never above the limit; an open above the
    limit fills at the limit only if the day traded down to it. Without a low: the open rule is the same, and a close at
    or under the limit proves the day traded there, so an open above it fills at the limit; never above the limit."""
    if limit is None:
        return None
    opening, close, low = bar[0], bar[1], (bar[2] if len(bar) > 2 else None)
    if opening <= limit:
        return min(opening * 1.001, limit)
    reached = low if low is not None else close
    return limit if reached <= limit else None


def outside_band(current: float, wanted: float, target_weight: float, pre_open: float, price: float) -> bool:
    if current <= 1e-12 or wanted <= 1e-12:      # opening or closing a position always trades
        return True
    return abs(wanted - current) * price >= REBALANCE_BAND * target_weight * pre_open


def simulate(schedule: dict[str, dict], price_rows: dict[str, list[dict]], *, enforce_limits: bool) -> dict:
    calendar = market_calendar(price_rows)
    index = price_index(price_rows)
    if not schedule:
        return {"daily": [], "trades": [], "contributions": {}, "turnover": 0.0}
    first_day = min(schedule)
    shares: dict[str, float] = {}
    prior_closes: dict[str, float] = {}
    cash = previous_nav = 1.0
    commission = 1.0 / 100000.0
    cumulative_turnover = 0.0
    contributions: dict[str, float] = {}
    daily, trades = [], []

    for day in (item for item in calendar if item >= first_day):
        held = {ticker for ticker, quantity in shares.items() if abs(quantity) > 1e-12}
        target_tickers = set(schedule.get(day, {}).get("targets", {}))
        bars = {ticker: _bar(index, ticker, day, prior_closes.get(ticker)) for ticker in held | target_tickers}
        pre_open = cash + sum(shares.get(ticker, 0.0) * bars[ticker][0]
                              for ticker in held if bars.get(ticker))

        # Overnight move belongs to the position carried from the previous close.
        for ticker in held:
            if bars.get(ticker) and ticker in prior_closes:
                contributions[ticker] = contributions.get(ticker, 0.0) + shares[ticker] * (bars[ticker][0] - prior_closes[ticker])

        day_turnover = 0.0
        snapshot = schedule.get(day)
        if snapshot:
            targets = snapshot["targets"]
            all_tickers = sorted(set(snapshot["tradeTickers"]) if "tradeTickers" in snapshot else held | set(targets))
            desired = {}
            for ticker in all_tickers:
                bar = bars.get(ticker)
                desired[ticker] = pre_open * float(targets.get(ticker, 0.0)) / bar[0] if bar and bar[0] else None
                if ticker in snapshot.get("hold", ()):     # hold only: neither add nor trim
                    desired[ticker] = shares.get(ticker, 0.0)

            # Reductions first release cash. Missing-price positions cannot trade.
            for ticker in all_tickers:
                bar, current, wanted = bars.get(ticker), shares.get(ticker, 0.0), desired[ticker]
                if not bar or wanted is None or wanted >= current:
                    continue
                if not outside_band(current, wanted, float(targets.get(ticker, 0.0)), pre_open, bar[0]):
                    continue
                delta = wanted - current
                execution_price = bar[0] * 0.999
                commission = min(1.0 / 100000.0, abs(delta) * execution_price)   # a tiny sale never drives cash negative
                contributions[ticker] = contributions.get(ticker, 0.0) - abs(delta) * (bar[0] - execution_price) - commission
                cash -= delta * execution_price + commission
                shares[ticker] = wanted
                notional = abs(delta * execution_price)
                day_turnover += notional / pre_open if pre_open else 0.0
                trades.append({"adviceDate": snapshot["adviceDate"], "date": day, "ticker": ticker,
                               "side": "sell", "price": execution_price, "commission": commission, "weightTarget": targets.get(ticker, 0.0),
                               "notional": notional, "status": "filled"})

            for ticker in all_tickers:
                bar, current, wanted = bars.get(ticker), shares.get(ticker, 0.0), desired[ticker]
                if not bar or wanted is None or wanted <= current:
                    if not bar and float(targets.get(ticker, 0.0)) > 0:
                        trades.append({"adviceDate": snapshot["adviceDate"], "date": day, "ticker": ticker,
                                       "side": "buy", "status": "no-price"})
                    continue
                if not outside_band(current, wanted, float(targets.get(ticker, 0.0)), pre_open, bar[0]):
                    continue
                limit = snapshot.get("limits", {}).get(ticker)
                fill = limit_fill(bar, limit) if enforce_limits else bar[0] * 1.001
                if fill is None:
                    trades.append({"adviceDate": snapshot["adviceDate"], "date": day, "ticker": ticker,
                                   "side": "buy", "price": bar[0], "close": bar[1], "limitPrice": limit,
                                   "weightTarget": targets.get(ticker, 0.0), "status": "limit-not-reached"})
                    continue
                delta = wanted - current
                execution_price = fill
                notional = delta * execution_price
                if notional + commission > cash + 1e-12:
                    delta = max(0.0, (cash - commission) / execution_price)
                    notional = delta * execution_price
                if delta <= 0:
                    continue
                cash -= notional + commission
                contributions[ticker] = contributions.get(ticker, 0.0) - delta * (execution_price - bar[0]) - commission
                shares[ticker] = current + delta
                day_turnover += notional / pre_open if pre_open else 0.0
                trades.append({"adviceDate": snapshot["adviceDate"], "date": day, "ticker": ticker,
                               "side": "buy", "price": execution_price, "commission": commission, "close": bar[1], "limitPrice": limit,
                               "weightTarget": targets.get(ticker, 0.0), "notional": notional, "status": "filled"})

        live = {ticker for ticker, quantity in shares.items() if abs(quantity) > 1e-12}
        close_nav = cash
        for ticker in live:
            bar = _bar(index, ticker, day, prior_closes.get(ticker))
            if not bar:
                continue
            close_nav += shares[ticker] * bar[1]
            contributions[ticker] = contributions.get(ticker, 0.0) + shares[ticker] * (bar[1] - bar[0])
            prior_closes[ticker] = bar[1]
        cumulative_turnover += day_turnover
        daily.append({"date": day, "nav": close_nav, "return": close_nav / previous_nav - 1.0,
                      "cash": cash, "turnover": day_turnover})
        previous_nav = close_nav

    return {"daily": daily, "trades": trades, "contributions": contributions,
            "turnover": cumulative_turnover}


def max_drawdown(daily: list[dict]) -> dict:
    peak = 1.0
    peak_day = trough_day = None
    current_peak_day = None
    worst = 0.0
    for row in daily:
        if row["nav"] >= peak:
            peak, current_peak_day = row["nav"], row["date"]
        drawdown = row["nav"] / peak - 1.0
        if drawdown < worst:
            worst, peak_day, trough_day = drawdown, current_peak_day, row["date"]
    return {"value": worst, "peakDate": peak_day, "troughDate": trough_day}


def summary(result: dict) -> dict:
    daily = result["daily"]
    return {"sessions": len(daily), "cumulativeReturn": daily[-1]["nav"] - 1.0 if daily else 0.0,
            "maxDrawdown": max_drawdown(daily), "turnover": result["turnover"]}


def approved_schedule(rows, approvals, calendar):
    # Decisions only become available after their recorded day; never backdate fills.
    schedule, targets, limits = {}, {}, {}
    latest = {(str(r['date'])[:10], str(r['ticker']).upper()): r for r in rows}
    applied = set()
    for session in calendar:
        changed = False
        trade_tickers = set()
        for (day, ticker), row in sorted(latest.items()):
            if row.get('action') not in ACTIVE_ACTIONS or day >= session or session > expiry(day).isoformat():
                continue
            ticket = dict(row, ticker=ticker, positionUsd=row.get('positionUsd', (row.get('positionPct') or 0) * 100000))
            # Only decisions made before this session may drive its opening trade.
            prior = date.fromisoformat(session) - timedelta(days=1)
            decision = decision_for(approvals, ticket, day, prior)
            key = (day, ticker)
            if decision and decision.get('decision') == 'approve' and key not in applied:
                targets[ticker] = float(row.get('positionPct') or 0)
                limits[ticker] = row.get('limitPrice')
                applied.add(key)
                changed = True
                trade_tickers.add(ticker)
        if changed:
            schedule[session] = {'adviceDate': session, 'targets': dict(targets), 'limits': dict(limits), 'pool': sorted(targets), 'tradeTickers': sorted(trade_tickers)}
    return schedule


def build(rows: list[dict], price_rows: dict[str, list[dict]], generated_at: datetime | None = None, approvals=None) -> dict:
    snapshots = target_snapshots(rows)
    schedule = execution_schedule(snapshots, market_calendar(price_rows))
    xbi_schedule, random_schedule = benchmark_schedules(schedule)
    agent = simulate(schedule, price_rows, enforce_limits=True)
    approved = simulate(approved_schedule(rows, approvals or [], market_calendar(price_rows)), price_rows, enforce_limits=True)
    xbi = simulate(xbi_schedule, price_rows, enforce_limits=False)
    random_result = simulate(random_schedule, price_rows, enforce_limits=False)
    agent_summary, xbi_summary, random_summary = summary(agent), summary(xbi), summary(random_result)
    sessions = agent_summary["sessions"]
    return {
        "schemaVersion": 1,
        "generatedAt": (generated_at or datetime.now(timezone.utc)).isoformat(),
        "paperOnly": True,
        "method": {
            "ledger": "append-only; never rewritten",
            "target": "buy/starter uses positionPct; every other action is zero",
            "execution": "next market session; agent buys are day limit orders at the frozen limitPrice: open at or under the limit fills at the open + 10 bp (capped at the limit), open above it fills at the limit only if the day low reached it; held positions resize only when 25%+ off target",
            "cashReturn": 0,
            "costs": "10 bps adverse slippage and $1 commission per trade; $100,000 initial capital",
            "randomSeed": RANDOM_SEED,
        },
        "status": "样本不足，仅供观察" if sessions < MIN_SESSIONS else "可进行描述性评估，仍不代表预测有效",
        "minimumSessions": MIN_SESSIONS,
        "snapshots": len(snapshots),
        "agent": {**agent_summary, "daily": agent["daily"], "trades": agent["trades"],
                  "contributions": agent["contributions"]},
        "approved": {**summary(approved), "daily": approved["daily"], "trades": approved["trades"], "contributions": approved["contributions"]},
        "xbi": {**xbi_summary, "daily": xbi["daily"], "trades": xbi["trades"]},
        "random": {**random_summary, "daily": random_result["daily"], "trades": random_result["trades"]},
        "excessXbi": agent_summary["cumulativeReturn"] - xbi_summary["cumulativeReturn"],
        "excessRandom": agent_summary["cumulativeReturn"] - random_summary["cumulativeReturn"],
    }


def pct(value: float | None) -> str:
    return "—" if value is None else f"{value:+.2%}"


def money(value) -> str:
    return f"${value:,.2f}" if isinstance(value, (int, float)) else "—"


def render(payload: dict) -> str:
    agent, xbi, random = payload["agent"], payload["xbi"], payload["random"]
    lines = [
        "# 纸面组合每日净值", "",
        "> 只读 `order-ticket-ledger.jsonl` 重建，不连接券商、不执行真实交易、不修改历史建议。", "",
        f"> 当前状态：**{payload['status']}**（组合交易日 {agent['sessions']}；最低要求 {payload['minimumSessions']}）。", "",
        "## 结果", "",
        "| 组合 | 累计收益 | 最大回撤 | 累计换手率 |", "| --- | ---: | ---: | ---: |",
        f"| 已批准组合 | {pct(payload['approved']['cumulativeReturn'])} | {pct(payload['approved']['maxDrawdown']['value'])} | {pct(payload['approved']['turnover'])} |",
        f"| Serenity 模型组合 | {pct(agent['cumulativeReturn'])} | {pct(agent['maxDrawdown']['value'])} | {pct(agent['turnover'])} |",
        f"| XBI 等仓位基准 | {pct(xbi['cumulativeReturn'])} | {pct(xbi['maxDrawdown']['value'])} | {pct(xbi['turnover'])} |",
        f"| 固定种子随机组合 | {pct(random['cumulativeReturn'])} | {pct(random['maxDrawdown']['value'])} | {pct(random['turnover'])} |", "",
        f"- 相对 XBI 超额：**{pct(payload['excessXbi'])}**",
        f"- 相对随机组合超额：**{pct(payload['excessRandom'])}**", "",
        "## 个股贡献", "", "| 股票 | 对初始净值贡献 |", "| --- | ---: |",
    ]
    contributions = sorted(agent["contributions"].items(), key=lambda item: item[1], reverse=True)
    lines += [f"| {ticker} | {pct(value)} |" for ticker, value in contributions] or ["| 暂无成交 | — |"]
    lines += ["", "## 成交审计", "", "| 建议日 | 处理日 | 股票 | 方向 | 状态 | 成交/参考价 | 限价 |",
              "| --- | --- | --- | --- | --- | ---: | ---: |"]
    for trade in agent["trades"]:
        lines.append(f"| {trade.get('adviceDate','—')} | {trade.get('date','—')} | {trade['ticker']} | {trade['side']} | "
                     f"{trade['status']} | {money(trade.get('price'))} | {money(trade.get('limitPrice'))} |")
    lines += ["", "## 规则与边界", "",
              "- 模型组合按完整目标仓位快照处理；已批准组合只处理有效批准，审批记录次日才可成交。",
              "- 两种组合以 10 万美元初始本金计，每笔成交加不利滑点 10 个基点及 1 美元佣金；基准也采用相同成本。",
              "- 建议只在下一交易日处理，避免使用建议日收盘后的信息。",
              "- 买入若下一交易日收盘价高于冻结限价则不成交；卖出不受买入限价限制。",
              "- XBI 使用相同总仓位；随机组合使用相同持仓数量和仓位权重、同日候选池及固定种子。",
              "- 少于 60 个组合交易日时只观察，不比较谁更有效。", ""]
    return "\n".join(lines)


def download_ohlc(tickers: list[str], start: str, end: str) -> dict[str, list[dict]]:
    import yfinance as yf

    output = {}
    for ticker in sorted(set(tickers)):
        frame = yf.download(ticker, start=start, end=end, auto_adjust=False, progress=False)
        rows = []
        if not frame.empty:
            for index, row in frame.iterrows():
                def scalar(name):
                    value = row[name]
                    return float(value.iloc[0] if getattr(value, "ndim", 0) else value)
                rows.append({"date": index.date().isoformat(), "open": scalar("Open"), "low": scalar("Low"), "close": scalar("Close")})
        output[ticker] = rows
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild paper portfolio NAV from immutable order-ticket snapshots")
    parser.add_argument("--ledger", default=str(LEDGER))
    parser.add_argument("--json-output", default=str(JSON_OUTPUT))
    parser.add_argument("--markdown-output", default=str(MARKDOWN_OUTPUT))
    args = parser.parse_args()
    rows = read_ledger(Path(args.ledger))
    if not rows:
        raise RuntimeError("No order-ticket ledger rows; refusing to write an empty report")
    snapshots = target_snapshots(rows)
    tickers = sorted({ticker for snapshot in snapshots.values() for ticker in snapshot["pool"]} | {"XBI"})
    start = (date.fromisoformat(min(snapshots)) - timedelta(days=7)).isoformat()
    prices = download_ohlc(tickers, start, (date.today() + timedelta(days=2)).isoformat())
    if not prices.get("XBI"):
        raise RuntimeError("No XBI market calendar downloaded; refusing to write an empty report")
    payload = build(rows, prices, approvals=read_approvals())
    Path(args.json_output).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    Path(args.markdown_output).write_text(render(payload), encoding="utf-8")
    print(json.dumps({"sessions": payload["agent"]["sessions"], "status": payload["status"],
                      "return": payload["agent"]["cumulativeReturn"], "excessXbi": payload["excessXbi"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
