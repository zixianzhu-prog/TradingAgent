# 模拟订单条件（研究用，需人工确认）

生成：2026-12-07T14:43；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 5.0%；模拟买入 1，模拟试探仓 5，等待 17，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $61.28 | $65.99 | $45.44 | 1.0%（1.0%） | Price $61.28 is inside the order range (consider at or below $65.99) |
| **模拟试探仓** | CAI | $17.39 | $33.12 | $23.38 | 0.5%（0.5%） | Price $17.39 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $24.59 | $29.26 | $25.24 | 1.0%（1.0%） | Price $24.59 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.55 | $9.54 | $7.62 | 0.5%（0.5%） | Price $6.55 is below the safety floor $7.62: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $11.15 | $14.49 | $12.51 | 1.0%（1.0%） | Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $119.54 | $149.39 | $88.21 | 1.0%（1.0%） | Price $119.54 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $44.81 | $33.91 | $20.90 | — | Price $44.81 is 32% above $33.91; it implies 26% growth a year against 19% in the base case |
| **等待** | CBLL | $29.15 | $25.76 | $16.11 | — | Price $29.15 is 13% above $25.76; it implies 19% growth a year against 16% in the base case |
| **等待** | ISRG | $419.28 | $315.84 | $188.47 | — | Price $419.28 is 33% above $315.84; it implies 19% growth a year against 12% in the base case |
| **等待** | GEHC | $83.76 | $50.51 | $47.67 | — | Price $83.76 is 66% above $50.51; it implies 15% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $299.64 | $171.20 | $111.49 | — | Price $299.64 is 75% above $171.2; it implies 32% growth a year against 18% in the base case |
| **等待** | RDNT | $72.19 | $48.33 | $28.54 | — | Price $72.19 is 49% above $48.33; it implies 18% growth a year against 9% in the base case |
| **等待** | GH | $162.42 | $85.62 | $53.27 | — | Evidence incomplete: primary-source completeness 48 is below the bar |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $4.53 | $2.42 | $0.68 | — | Price $4.53 is 87% above the rNPV base value $2.42; it implies $2,377M peak sales for the lead asset |
| **等待** | GLUE | $10.40 | $6.76 | $2.94 | — | Price $10.4 is 54% above net cash $6.76 a share: the market pays $311M for the pipeline and platform (1.9 years of burn) |
| **等待** | IAM | $19.14 | $3.33 | $2.62 | — | Price $19.14 is 475% above the rNPV base value $3.33; it implies $7,277M peak sales for the lead asset |
| **等待** | ODTX | $20.97 | $6.78 | $0.29 | — | Price $20.97 is 209% above net cash $6.78 a share: the market pays $683M for the pipeline and platform (4.4 years of burn) |
| **等待** | CARL | $25.84 | $16.89 | $13.44 | — | Price $25.84 is 53% above $16.89; it implies 31% growth a year against 29% in the base case |
| **等待** | GRAL | $106.04 | $24.23 | $24.23 | — | Price $106.04 is 338% above $24.23; it implies 48% growth a year against 4% in the base case |
| **等待** | OABI | $5.11 | $0.34 | $0.34 | — | Price $5.11 is 1403% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $9.48 | $1.62 | $0.21 | — | Price $9.48 is 485% above net cash $1.62 a share: the market pays $876M for the business (11.2 years of burn) |
| **回避** | IQV | $264.48 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $61.28 is inside the order range (consider at or below $65.99)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $156.28, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $17.39 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $24.59 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.55 is below the safety floor $7.62: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 仓位调整：market value $451M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.84, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $119.54 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
