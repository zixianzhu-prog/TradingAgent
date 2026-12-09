"""Is the limit price believable? Three independent checks on each revenue company's order range.

The limit price rests on two assumptions: 5-year growth and an exit price/sales multiple (8.6x, the median of
AI-medicine peers). This checks it three ways, none of which needs a new forecast:

  1. Reverse DCF (Rappaport & Mauboussin, "Expectations Investing"): the yearly revenue growth today's price
     already assumes for the policy 12% return, at the peer multiple and at the Damodaran industry multiple, next to
     the company's own latest growth. Few assumptions; the question becomes "is that growth plausible?".
  2. Industry multiple: the limit if the exit multiple is Damodaran's industry price/sales (January 2026, the bear
     case's multiple in state/ai-medicine-financial-scenarios.json) instead of the peer median, base-case growth kept.
  3. Street view: the analysts' mean target price and their number (yfinance), an outside reference only.
Same arithmetic as build_financial_scenarios: terminal equity = revenue in year 5 x multiple - net debt, divided by
the dilution factor, discounted at 12% for 5 years. No model.

    ai-fund-lab/.venv/bin/python scripts/valuation_crosscheck.py   -> state/valuation-crosscheck.json, outputs/valuation-crosscheck.md
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "state/valuation-crosscheck.json"
REPORT = ROOT / "outputs/valuation-crosscheck.md"
POLICY = 0.12


def implied_growth(price: float, shares_m: float, net_debt: float, dilution: float, multiple: float, revenue0: float, years: int) -> float | None:
    """Yearly revenue growth that makes today's price earn exactly the policy return at this exit multiple."""
    equity_needed = price * shares_m * (1 + POLICY) ** years * dilution      # terminal equity, in $M
    revenue_needed = (equity_needed + net_debt) / multiple
    if revenue_needed <= 0 or revenue0 <= 0:
        return None
    return (revenue_needed / revenue0) ** (1 / years) - 1


def limit_at(multiple: float, revenue5: float, net_debt: float, dilution: float, shares_m: float, years: int) -> float:
    equity = revenue5 * multiple - net_debt
    return max(0.0, equity / dilution / (1 + POLICY) ** years / shares_m)


def street(tickers: list[str]) -> dict:
    out = {}
    try:
        import yfinance as yf
    except ImportError:
        return out
    for t in tickers:
        try:
            info = yf.Ticker(t).info
            out[t] = {"target": info.get("targetMeanPrice"), "analysts": info.get("numberOfAnalystOpinions"),
                      "low": info.get("targetLowPrice"), "high": info.get("targetHighPrice"), "rating": info.get("recommendationKey")}
        except Exception:
            out[t] = {}
    return out


def build() -> list[dict]:
    tickets = {t["ticker"]: t for t in json.loads((ROOT / "state/order-tickets.json").read_text(encoding="utf-8"))["tickets"]}
    fin = {c["ticker"]: c for c in json.loads((ROOT / "state/ai-medicine-financial-scenarios.json").read_text(encoding="utf-8"))["companies"]}
    rows = []
    for t, tk in tickets.items():
        c = fin.get(t)
        m = (c or {}).get("scenario_model") or {}
        base, bear = (m.get("cases") or {}).get("base"), (m.get("cases") or {}).get("bear")
        if not (c and base and bear and c.get("shares") and tk.get("price")) or m.get("metric") != "sales":   # EBITDA-multiple models differ
            continue
        years, rev0 = m["horizon_years"], m["revenue_basis_m"]
        shares_m, net_debt, dil = c["shares"] / 1e6, m.get("net_debt_assumption_m") or 0.0, base["diluted_share_factor"]
        price = tk["price"]
        growth_now = (m.get("growth_source") or {}).get("start")
        row = {"ticker": t, "action": tk["action"], "price": round(price, 2), "limit": tk.get("limitPrice"), "floor": tk.get("safetyFloor"),
               "peerMultiple": base["terminal_multiple"], "industryMultiple": bear["terminal_multiple"],
               "industryBasis": bear.get("terminal_multiple_basis"), "baseGrowth": base["revenue_cagr"], "growthNow": growth_now,
               "impliedGrowthPeer": implied_growth(price, shares_m, net_debt, dil, base["terminal_multiple"], rev0, years),
               "impliedGrowthIndustry": implied_growth(price, shares_m, net_debt, dil, bear["terminal_multiple"], rev0, years),
               "limitIndustry": round(limit_at(bear["terminal_multiple"], base["future_revenue_m"], net_debt, dil, shares_m, years), 2)}
        rows.append(row)
    st = street([r["ticker"] for r in rows])
    for r in rows:
        r["street"] = st.get(r["ticker"]) or {}
    return rows


def render(rows: list[dict], generated: str) -> str:
    pct = lambda v: "—" if v is None else f"{v:.0%}"
    buyish = [r for r in rows if r["action"] in ("buy", "starter")]
    holds = [r for r in buyish if r["price"] <= r["limitIndustry"]]
    lines = ["# 限价靠不靠谱：三个独立角度的交叉核对", "",
             f"生成：{generated}。限价来自 5 年情景模型：基准增长 × 退出市销率（AI 医疗同行中位数），倒推出年化 12% 回报时今天最多能付的价格。"
             "这里不做新的预测，而是从三个角度检验：", "",
             "1. **反向 DCF**（Rappaport 与 Mauboussin《Expectations Investing》）：今天的价格已经隐含了公司未来 5 年每年要增长多少，才能赚到 12%。和公司最近的实际增速比，比给一个目标价需要的假设少。",
             "2. **换成行业倍数**：退出倍数从同行中位数换成 Damodaran 行业市销率（2026 年 1 月），基准增长不变，限价变成多少。",
             "3. **华尔街一致目标价**：分析师平均目标价，只作外部参照。", "",
             f"结论：{len(buyish)} 张买入或试探仓单子里，换成行业倍数后现价仍低于限价的有 {len(holds)} 张（{'、'.join(r['ticker'] for r in holds) or '无'}）。"
             "同行倍数（约 8.6 倍）明显高于 Damodaran 的医疗行业倍数（约 4–5 倍），所以现有限价偏宽松；行业倍数下的限价可以看作更保守的价格。", "",
             "| 公司 | 动作 | 现价 | 限价（同行倍数） | 限价（行业倍数） | 安全底线 | 价格隐含年增长：同行倍数 / 行业倍数 | 公司最近增速 | 基准假设增速 | 分析师平均目标价（人数） |",
             "|---|---|---:|---:|---:|---:|---|---:|---:|---|"]
    for r in sorted(rows, key=lambda r: ({"buy": 0, "starter": 1}.get(r["action"], 2), r["ticker"])):
        s = r["street"]
        st = f"${s['target']:.2f}（{s.get('analysts') or '?'} 人）" if s.get("target") else "—"
        lines.append(f"| {r['ticker']} | {r['action']} | ${r['price']:.2f} | ${r['limit']:.2f} | ${r['limitIndustry']:.2f} | ${(r['floor'] or 0):.2f} | "
                     f"{pct(r['impliedGrowthPeer'])} / {pct(r['impliedGrowthIndustry'])} | {pct(r['growthNow'])} | {pct(r['baseGrowth'])} | {st} |")
    lines += ["", "## 怎么读", "",
              "- 价格隐含增长低于公司最近增速：市场预期比公司现在的表现保守，价格有余地；高于最近增速：要公司加速才划算。",
              "- 行业倍数下现价仍低于限价：在更保守的倍数下也成立，说服力更强。",
              "- 分析师目标价只是参照：卖方目标价通常偏乐观，也不按 12% 回报要求计算。",
              f"- 行业倍数来源：{rows[0]['industryBasis'] if rows else '—'} 等，见 state/ai-medicine-financial-scenarios.json。", ""]
    return "\n".join(lines)


def main() -> None:
    rows = build()
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.write_text(json.dumps({"generatedAt": generated, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    REPORT.write_text(render(rows, generated), encoding="utf-8")
    print(json.dumps({"rows": len(rows)}))


if __name__ == "__main__":
    main()
