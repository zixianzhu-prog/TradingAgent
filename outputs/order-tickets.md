# 模拟订单条件（研究用，需人工确认）

生成：2026-12-27T18:29；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 3.0%，现在可买 1.8%；模拟买入 0，模拟试探仓 4，等待 23，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟试探仓** | CAI | $16.93 | $31.54 | $22.30 | 0.5%（0.2%） | Price $16.93 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $24.27 | $30.42 | $26.14 | 1.0%（0.5%） | Price $24.27 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.62 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.62 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.80 | $16.79 | $14.52 | 1.0%（0.5%） | Price $10.8 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **等待** | HTFL | $44.22 | $30.64 | $19.48 | — | Price $44.22 is 44% above $30.64; it implies 28% growth a year against 19% in the base case |
| **等待** | CBLL | $31.10 | $24.90 | $16.31 | — | Price $31.1 is 25% above $24.9; it implies 22% growth a year against 16% in the base case |
| **等待** | ISRG | $438.28 | $300.42 | $179.69 | — | Price $438.28 is 46% above $300.42; it implies 22% growth a year against 12% in the base case |
| **等待** | GEHC | $79.63 | $49.40 | $46.56 | — | Price $79.63 is 61% above $49.4; it implies 14% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $313.89 | $165.02 | $107.59 | — | Price $313.89 is 90% above $165.02; it implies 34% growth a year against 18% in the base case |
| **等待** | TEM | $66.57 | $65.19 | $46.01 | — | Price $66.57 is 2% above $65.19; it implies 13% growth a year against 12% in the base case |
| **等待** | RDNT | $62.95 | $45.21 | $26.69 | — | Price $62.95 is 39% above $45.21; it implies 15% growth a year against 9% in the base case |
| **等待** | GH | $176.51 | $80.14 | $49.76 | — | Price $176.51 is 120% above $80.14; it implies 37% growth a year against 17% in the base case |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $5.98 | $2.42 | $0.68 | — | Price $5.98 is 147% above the rNPV base value $2.42; it implies $3,167M peak sales for the lead asset |
| **等待** | GLUE | $9.28 | $6.76 | $2.94 | — | Price $9.28 is 37% above net cash $6.76 a share: the market pays $215M for the pipeline and platform (1.3 years of burn) |
| **等待** | ODTX | $18.15 | $6.78 | $0.29 | — | Price $18.15 is 168% above net cash $6.78 a share: the market pays $547M for the pipeline and platform (3.5 years of burn) |
| **等待** | CARL | $26.56 | $15.74 | $13.17 | — | Price $26.56 is 69% above $15.74; it implies 33% growth a year against 29% in the base case |
| **等待** | GRAL | $90.39 | $21.63 | $21.09 | — | Price $90.39 is 318% above $21.63; it implies 51% growth a year against 4% in the base case |
| **等待** | OABI | $4.67 | $0.33 | $0.33 | — | Price $4.67 is 1315% above $0.33; it implies 38% growth a year against -29% in the base case |
| **等待** | FRNM | $10.33 | $1.62 | $0.21 | — | Price $10.33 is 538% above net cash $1.62 a share: the market pays $971M for the business (12.4 years of burn) |
| **等待** | IAM | $21.75 | $3.58 | $1.20 | — | Price $21.75 is 508% above net cash $3.58 a share: the market pays $889M for the pipeline and platform (15.3 years of burn) |
| **等待** | BFLY | $5.68 | $2.95 | $2.43 | — | Price $5.68 is 92% above $2.95; it implies 29% growth a year against 12% in the base case |
| **等待** | HNGE | $131.26 | $128.35 | $75.79 | — | Price $131.26 is 2% above $128.35; it implies 18% growth a year against 23% in the base case |
| **等待** | CV | $6.23 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | IRTC | $123.25 | $63.53 | $63.53 | — | Price $123.25 is 94% above $63.53; it implies 22% growth a year against 10% in the base case |
| **等待** | NRIX | $16.00 | — | — | — | No citation-checked Serenity memo yet: gate reviews exist, the deep memo does not |
| **回避** | IQV | $276.67 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $16.93 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-5.1%、XBI +0.3%、同行中位数+5.5%（个股单独下跌）；60交易日：个股-44.7%、XBI -0.3%、同行中位数-9.9%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $73.68, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $24.27 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-0.5%、XBI +0.3%、同行中位数+5.5%（个股单独下跌）；60交易日：个股-21.8%、XBI -0.3%、同行中位数-9.9%（个股单独下跌）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-24: buy half now
- 减仓：consider trimming above $67.09, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.62 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股+5.5%、XBI +0.3%、同行中位数+4.4%（无法判断下跌归因）；60交易日：个股-21.0%、XBI -0.3%、同行中位数-9.9%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：market value $456M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.8 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股+0.1%、XBI +0.3%、同行中位数+5.5%（无法判断下跌归因）；60交易日：个股+17.4%、XBI -0.3%、同行中位数-14.7%（无法判断下跌归因）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $40.2, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
