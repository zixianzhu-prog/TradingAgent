"""Backtest of the position-sizing rules: does sizing the way the tickets do beat buying every signal equally?

Signals: the order-rule backtest's buy decisions (state/order-rule-backtest.json, 10-K filed 2014-2026, price in the
order range; both the old rule "in range" and the current rule "in range and growth not slowing"). Three ways to
size the same signals, each judged on the 1-year and 3-year excess return over XBI:
  1. equal weight (control);
  2. the ticket rules (order_tickets): 1% each, halved when the worst day in the prior 6 months was -20% or worse,
     at most 0.5% under a $1B market value (market value = revenue x price/sales on the signal date);
  3. inverse volatility: weight proportional to 1 / annualized volatility of the prior 60 trading days.
For each cohort year the weighted mean excess is computed; results show the average over years, the worst year,
and the share of weight that went to the signals that later lost 60%+ against XBI. No model; prices from Yahoo.

    PYTHONPATH=scripts ai-fund-lab/.venv/bin/python scripts/sizing_backtest.py -> state/sizing-backtest.json, outputs/sizing-backtest.md
"""
from __future__ import annotations

import json
import statistics
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/sizing-backtest.json"
REPORT = ROOT / "outputs/sizing-backtest.md"
DRAWDOWN_DAY, SMALL_CAP_M = -0.20, 1000.0


def risk_inputs(series: dict[str, float], day: str) -> tuple[float | None, float | None]:
    """Worst daily move in the prior ~126 sessions and annualized volatility of the prior 60, before `day`."""
    days = sorted(d for d in series if d < day)[-127:]
    if len(days) < 61:
        return None, None
    rets = [series[b] / series[a] - 1 for a, b in zip(days, days[1:])]
    return min(rets), statistics.pstdev(rets[-60:]) * 252 ** 0.5


def weights(rows: list[dict]) -> dict[str, list[float]]:
    ticket, inv = [], []
    for r in rows:
        w = 0.01
        if r.get("worstDay") is not None and r["worstDay"] <= DRAWDOWN_DAY:
            w /= 2
        if r.get("marketCapM") is not None and r["marketCapM"] < SMALL_CAP_M:
            w = min(w, 0.005)
        ticket.append(w)
        inv.append(1 / r["vol"] if r.get("vol") else 0.0)
    return {"等权": [1.0] * len(rows), "现在的仓位规则": ticket, "按波动率反比": inv}


def evaluate(rows: list[dict], horizon: str) -> dict[str, dict]:
    rows = [r for r in rows if r.get(f"excess{horizon}") is not None and r.get("vol")]
    years = sorted({r["date"][:4] for r in rows})
    out = {}
    for name in ("等权", "现在的仓位规则", "按波动率反比"):
        per_year, bad_share = [], []
        for y in years:
            grp = [r for r in rows if r["date"][:4] == y]
            w = weights(grp)[name]
            if sum(w) <= 0:
                continue
            per_year.append(sum(wi * r[f"excess{horizon}"] for wi, r in zip(w, grp)) / sum(w))
            bad = sum(wi for wi, r in zip(w, grp) if r[f"excess{horizon}"] <= -0.6)
            bad_share.append(bad / sum(w))
        out[name] = {"years": len(per_year), "signals": len(rows), "meanByYear": statistics.fmean(per_year) if per_year else None,
                     "medianByYear": statistics.median(per_year) if per_year else None, "worstYear": min(per_year) if per_year else None,
                     "badWeightShare": statistics.fmean(bad_share) if bad_share else None}
    return out


def render(res: dict, n: dict, generated: str) -> str:
    pct = lambda v: "—" if v is None else f"{v:+.1%}"
    lines = ["# 仓位规则回测：按我们的规则分配仓位，比每只一样多更好吗", "",
             f"生成：{generated}。信号来自下单规则回测（2014–2026 年医疗公司年报公布次日，现价落在下单区间内）。"
             "同一批信号用三种方式分配仓位：等权；现在的规则（每只 1%，过去 6 个月最差一天跌 20% 以上减半，市值 10 亿以下最多 0.5%）；"
             "按 60 日波动率反比。每个信号年份算一次加权平均超额（相对 XBI），再看各年平均、最差一年，以及之后跑输 XBI 60% 以上的信号拿走了多少仓位。", ""]
    for label, key in (("旧规则：在下单区间内", "inRange"), ("现在的规则：在区间内且增速未放缓", "filtered")):
        lines += [f"## {label}（信号 {n[key]} 个）", "",
                  "| 期限 | 仓位方式 | 各年平均超额 | 各年中位 | 最差一年 | 大亏信号占的仓位 |", "|---|---|---:|---:|---:|---:|"]
        for h in ("1y", "3y"):
            for name, s in res[key][h].items():
                bad = "—" if s["badWeightShare"] is None else f"{s['badWeightShare']:.0%}"
                lines.append(f"| {h} | {name} | {pct(s['meanByYear'])} | {pct(s['medianByYear'])} | {pct(s['worstYear'])} | {bad} |")
        lines.append("")
    lines += ["## 局限", "",
              "- 样本小（每年只有几个到十几个信号），年份之间差异大，只能看方向。",
              "- 只检验了最差单日减半、小市值上限两条；成交额上限、组合总仓位等规则没有纳入。",
              "- 已退市公司缺股价，样本偏向幸存公司；市值用收入 × 市销率近似。", ""]
    return "\n".join(lines)


def main() -> None:
    import yfinance as yf
    rows = json.loads((ROOT / "state/order-rule-backtest.json").read_text(encoding="utf-8"))["rows"]
    tickers = sorted({r["ticker"] for r in rows})
    frame = yf.download(tickers, start="2013-01-01", end=date.today().isoformat(), auto_adjust=True, progress=False, group_by="ticker", threads=True)
    px = {}
    for t in tickers:
        try:
            s = frame[t]["Close"].dropna()
        except KeyError:
            continue
        px[t] = {d.date().isoformat(): float(v) for d, v in s.items()}
    for r in rows:
        r["worstDay"], r["vol"] = risk_inputs(px.get(r["ticker"], {}), r["date"])
        r["marketCapM"] = r["revenueM"] * r["ps"] if r.get("revenueM") and r.get("ps") else None
    res, n = {}, {}
    for key in ("inRange", "filtered"):
        sel = [r for r in rows if r.get(key)]
        n[key] = len(sel)
        res[key] = {h: evaluate(sel, h) for h in ("1y", "3y")}
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "results": res, "signals": n}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(res, n, generated), encoding="utf-8")
    print(json.dumps({k: {h: {m: round(v["meanByYear"], 3) if v["meanByYear"] is not None else None for m, v in d.items()} for h, d in res[k].items()} for k in res}, ensure_ascii=False))


if __name__ == "__main__":
    main()
