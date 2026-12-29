# 模拟订单条件（研究用，需人工确认）

生成：2026-12-29T14:29；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 4.0%，现在可买 2.2%；模拟买入 1，模拟试探仓 4，等待 22，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $65.79 | $65.19 | $46.01 | 1.0%（0.5%） | Price $65.79 is less than 1% above $65.19: place a limit order at $65.19 |
| **模拟试探仓** | CAI | $16.94 | $31.54 | $22.30 | 0.5%（0.2%） | Price $16.94 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $24.24 | $30.42 | $26.14 | 1.0%（0.5%） | Price $24.24 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.40 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.4 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.72 | $16.79 | $14.52 | 1.0%（0.5%） | Price $10.72 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **等待** | HTFL | $43.45 | $30.64 | $19.48 | — | Price $43.45 is 42% above $30.64; it implies 28% growth a year against 19% in the base case |
| **等待** | CBLL | $30.50 | $24.90 | $16.31 | — | Price $30.5 is 22% above $24.9; it implies 21% growth a year against 16% in the base case |
| **等待** | ISRG | $436.40 | $300.42 | $179.69 | — | Price $436.4 is 45% above $300.42; it implies 21% growth a year against 12% in the base case |
| **等待** | GEHC | $80.40 | $49.40 | $46.56 | — | Price $80.4 is 63% above $49.4; it implies 14% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $307.99 | $165.02 | $107.59 | — | Price $307.99 is 87% above $165.02; it implies 34% growth a year against 18% in the base case |
| **等待** | RDNT | $62.16 | $45.21 | $26.69 | — | Price $62.16 is 38% above $45.21; it implies 15% growth a year against 9% in the base case |
| **等待** | GH | $175.23 | $80.14 | $49.76 | — | Price $175.23 is 119% above $80.14; it implies 37% growth a year against 17% in the base case |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $5.92 | $2.42 | $0.68 | — | Price $5.92 is 145% above the rNPV base value $2.42; it implies $3,167M peak sales for the lead asset |
| **等待** | GLUE | $9.27 | $6.76 | $2.94 | — | Price $9.27 is 37% above net cash $6.76 a share: the market pays $215M for the pipeline and platform (1.3 years of burn) |
| **等待** | ODTX | $18.25 | $6.78 | $0.29 | — | Price $18.25 is 169% above net cash $6.78 a share: the market pays $552M for the pipeline and platform (3.5 years of burn) |
| **等待** | CARL | $26.53 | $15.74 | $13.17 | — | Price $26.53 is 69% above $15.74; it implies 33% growth a year against 29% in the base case |
| **等待** | GRAL | $88.47 | $21.63 | $21.09 | — | Price $88.47 is 309% above $21.63; it implies 51% growth a year against 4% in the base case |
| **等待** | OABI | $4.68 | $0.33 | $0.33 | — | Price $4.68 is 1318% above $0.33; it implies 38% growth a year against -29% in the base case |
| **等待** | FRNM | $10.31 | $1.62 | $0.21 | — | Price $10.31 is 536% above net cash $1.62 a share: the market pays $969M for the business (12.4 years of burn) |
| **等待** | IAM | $20.89 | $3.58 | $1.20 | — | Price $20.89 is 484% above net cash $3.58 a share: the market pays $847M for the pipeline and platform (14.6 years of burn) |
| **等待** | BFLY | $5.01 | $2.95 | $2.43 | — | Price $5.01 is 70% above $2.95; it implies 29% growth a year against 12% in the base case |
| **等待** | HNGE | $130.76 | $128.35 | $75.79 | — | Price $130.76 is 2% above $128.35; it implies 18% growth a year against 23% in the base case |
| **等待** | CV | $6.20 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | IRTC | $120.82 | $63.53 | $63.53 | — | Price $120.82 is 90% above $63.53; it implies 22% growth a year against 10% in the base case |
| **等待** | NRIX | $15.70 | — | — | — | No citation-checked Serenity memo yet: gate reviews exist, the deep memo does not |
| **回避** | IQV | $275.40 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $65.79 is less than 1% above $65.19: place a limit order at $65.19
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-23: buy half now
- 减仓：consider trimming above $154.79, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $16.94 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-5.9%、XBI -2.0%、同行中位数+3.0%（与板块同跌）；60交易日：个股-40.2%、XBI +0.5%、同行中位数-9.4%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $73.68, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $24.24 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-1.1%、XBI -2.0%、同行中位数+3.0%（与板块同跌）；60交易日：个股-20.4%、XBI +0.5%、同行中位数-9.4%（个股单独下跌）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-24: buy half now
- 减仓：consider trimming above $67.09, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.4 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-1.7%、XBI -2.0%、同行中位数+3.0%（与板块同跌）；60交易日：个股-20.3%、XBI +0.5%、同行中位数-9.4%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：market value $456M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.72 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股-2.2%、XBI -2.0%、同行中位数+3.0%（与板块同跌）；60交易日：个股+14.8%、XBI +0.5%、同行中位数-10.9%（无法判断下跌归因）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $40.2, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
