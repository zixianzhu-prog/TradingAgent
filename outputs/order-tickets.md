# 模拟订单条件（研究用，需人工确认）

生成：2026-12-22T16:39；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 4.5%；模拟买入 1，模拟试探仓 5，等待 20，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $68.59 | $68.25 | $47.90 | 1.0%（1.0%） | Price $68.59 is less than 1% above $68.25: place a limit order at $68.25 |
| **模拟试探仓** | CAI | $17.03 | $33.12 | $23.38 | 0.5%（0.5%） | Price $17.03 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $25.19 | $29.26 | $25.24 | 1.0%（1.0%） | Price $25.19 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.71 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.71 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.89 | $14.49 | $12.51 | 1.0%（1.0%） | Price $10.89 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $132.64 | $149.39 | $88.21 | 1.0%（0.5%） | Price $132.64 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $42.62 | $37.11 | $23.33 | — | Price $42.62 is 15% above $37.11; it implies 22% growth a year against 19% in the base case |
| **等待** | CBLL | $31.74 | $26.59 | $17.27 | — | Price $31.74 is 19% above $26.59; it implies 21% growth a year against 16% in the base case |
| **等待** | ISRG | $429.99 | $315.84 | $188.47 | — | Price $429.99 is 36% above $315.84; it implies 20% growth a year against 12% in the base case |
| **等待** | GEHC | $78.75 | $50.51 | $47.67 | — | Price $78.75 is 56% above $50.51; it implies 13% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $316.43 | $171.20 | $111.49 | — | Price $316.43 is 85% above $171.2; it implies 33% growth a year against 18% in the base case |
| **等待** | RDNT | $63.18 | $45.21 | $26.69 | — | Price $63.18 is 40% above $45.21; it implies 15% growth a year against 9% in the base case |
| **等待** | GH | $176.55 | $85.62 | $53.27 | — | Price $176.55 is 106% above $85.62; it implies 35% growth a year against 17% in the base case |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $5.79 | $2.42 | $0.68 | — | Price $5.79 is 139% above the rNPV base value $2.42; it implies $3,323M peak sales for the lead asset |
| **等待** | GLUE | $9.44 | $6.76 | $2.94 | — | Price $9.44 is 40% above net cash $6.76 a share: the market pays $229M for the pipeline and platform (1.4 years of burn) |
| **等待** | ODTX | $17.84 | $6.78 | $0.29 | — | Price $17.84 is 163% above net cash $6.78 a share: the market pays $532M for the pipeline and platform (3.4 years of burn) |
| **等待** | CARL | $26.15 | $18.65 | $15.46 | — | Price $26.15 is 40% above $18.65; it implies 28% growth a year against 29% in the base case |
| **等待** | GRAL | $89.07 | $19.74 | $19.38 | — | Price $89.07 is 351% above $19.74; it implies 55% growth a year against 4% in the base case |
| **等待** | OABI | $5.17 | $0.34 | $0.34 | — | Price $5.17 is 1421% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $10.28 | $1.62 | $0.21 | — | Price $10.28 is 535% above net cash $1.62 a share: the market pays $966M for the business (12.3 years of burn) |
| **等待** | IAM | $20.57 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | BFLY | $5.98 | $2.97 | $2.45 | — | Price $5.98 is 101% above $2.97; it implies 29% growth a year against 12% in the base case |
| **等待** | CV | $6.65 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | IRTC | $122.30 | $64.33 | $64.33 | — | Price $122.3 is 90% above $64.33; it implies 22% growth a year against 10% in the base case |
| **回避** | IQV | $271.98 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $68.59 is less than 1% above $68.25: place a limit order at $68.25
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $163.17, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $17.03 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-10.3%、XBI +6.2%、同行中位数+7.2%（个股单独下跌）；60交易日：个股-46.3%、XBI -0.2%、同行中位数-12.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $25.19 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股+3.3%、XBI +6.2%、同行中位数+7.2%（无法判断下跌归因）；60交易日：个股-14.6%、XBI -0.2%、同行中位数-12.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.71 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股+4.2%、XBI +6.2%、同行中位数+7.2%（无法判断下跌归因）；60交易日：个股-20.6%、XBI -0.2%、同行中位数-12.0%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：market value $437M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.89 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股+1.6%、XBI +6.2%、同行中位数+7.2%（无法判断下跌归因）；60交易日：个股+19.2%、XBI -0.2%、同行中位数-14.4%（无法判断下跌归因）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $132.64 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-09: buy half now
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
