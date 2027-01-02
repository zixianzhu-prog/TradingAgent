# 模拟订单条件（研究用，需人工确认）

生成：2027-01-02T19:31；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 4.0%，现在可买 2.0%；模拟买入 1，模拟试探仓 4，等待 24，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $64.15 | $65.06 | $45.87 | 1.0%（0.5%） | Price $64.15 is inside the order range (consider at or below $65.06) |
| **模拟试探仓** | CAI | $16.48 | $31.54 | $22.30 | 0.5%（0.2%） | Price $16.48 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $24.06 | $30.42 | $26.14 | 1.0%（0.5%） | Price $24.06 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.30 | $9.25 | $7.11 | 0.5%（0.2%） | Price $6.3 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.64 | $16.79 | $14.52 | 1.0%（0.5%） | Price $10.64 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **等待** | CBLL | $30.82 | $24.87 | $16.28 | — | Price $30.82 is 24% above $24.87; it implies 22% growth a year against 16% in the base case |
| **等待** | HTFL | $43.15 | $30.62 | $19.47 | — | Price $43.15 is 41% above $30.62; it implies 27% growth a year against 19% in the base case |
| **等待** | ISRG | $430.44 | $300.42 | $179.69 | — | Price $430.44 is 43% above $300.42; it implies 21% growth a year against 12% in the base case |
| **等待** | GEHC | $79.07 | $49.40 | $46.56 | — | Price $79.07 is 60% above $49.4; it implies 14% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $307.75 | $165.02 | $107.59 | — | Price $307.75 is 86% above $165.02; it implies 34% growth a year against 18% in the base case |
| **等待** | RDNT | $58.17 | $45.21 | $26.69 | — | Price $58.17 is 29% above $45.21; it implies 13% growth a year against 9% in the base case |
| **等待** | GH | $174.37 | $80.14 | $49.76 | — | Price $174.37 is 118% above $80.14; it implies 37% growth a year against 17% in the base case |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $5.64 | $2.33 | $0.65 | — | Price $5.64 is 142% above the rNPV base value $2.33; it implies $3,202M peak sales for the lead asset |
| **等待** | GLUE | $9.63 | $6.76 | $2.94 | — | Price $9.63 is 42% above net cash $6.76 a share: the market pays $245M for the pipeline and platform (1.5 years of burn) |
| **等待** | IAM | $17.93 | $3.58 | $1.20 | — | Price $17.93 is 401% above net cash $3.58 a share: the market pays $702M for the business (12.1 years of burn) |
| **等待** | ODTX | $16.59 | $6.78 | $0.29 | — | Price $16.59 is 145% above net cash $6.78 a share: the market pays $472M for the business (3.0 years of burn) |
| **等待** | GRAL | $83.20 | $21.38 | $20.74 | — | Price $83.2 is 289% above $21.38; it implies 51% growth a year against 4% in the base case |
| **等待** | CARL | $24.96 | $15.26 | $12.78 | — | Price $24.96 is 64% above $15.26; it implies 34% growth a year against 29% in the base case |
| **等待** | OABI | $4.60 | $0.33 | $0.33 | — | Price $4.6 is 1294% above $0.33; it implies 38% growth a year against -29% in the base case |
| **等待** | FRNM | $10.64 | $1.62 | $0.21 | — | Price $10.64 is 557% above net cash $1.62 a share: the market pays $1,006M for the business (12.9 years of burn) |
| **等待** | BFLY | $5.11 | $2.95 | $2.43 | — | Price $5.11 is 73% above $2.95; it implies 29% growth a year against 12% in the base case |
| **等待** | NRIX | $15.27 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | HNGE | $130.89 | $128.35 | $75.79 | — | Price $130.89 is 2% above $128.35; it implies 18% growth a year against 23% in the base case |
| **等待** | BRKR | $55.89 | $26.90 | $26.79 | — | Price $55.89 is 108% above $26.9; it implies 15% growth a year against 2% in the base case |
| **等待** | IRTC | $120.66 | $61.51 | $61.51 | — | Price $120.66 is 96% above $61.51; it implies 23% growth a year against 10% in the base case |
| **等待** | CV | $6.08 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | GENB | $11.27 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **回避** | IQV | $272.96 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $64.15 is inside the order range (consider at or below $65.06)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-23: buy half now
- 减仓：consider trimming above $154.63, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $16.48 is below the safety floor $22.3: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-9.7%、XBI -7.5%、同行中位数-5.1%（与板块同跌）；60交易日：个股-40.0%、XBI +0.7%、同行中位数-8.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $73.68, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $24.06 is below the safety floor $26.14: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-16.5%、XBI -7.5%、同行中位数-5.1%（与板块同跌）；60交易日：个股-16.7%、XBI +0.7%、同行中位数-8.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-24: buy half now
- 减仓：consider trimming above $67.09, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.3 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-10.4%、XBI -7.5%、同行中位数-5.1%（与板块同跌）；60交易日：个股-14.6%、XBI +0.7%、同行中位数-8.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：market value $427M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-03-02: buy half now
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.64 is below the safety floor $14.52: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股-9.6%、XBI -7.5%、同行中位数-5.1%（与板块同跌）；60交易日：个股+14.8%、XBI +0.7%、同行中位数-9.7%（无法判断下跌归因）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-25: buy half now
- 减仓：consider trimming above $40.2, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
