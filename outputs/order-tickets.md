# 模拟订单条件（研究用，需人工确认）

生成：2026-12-01T22:59；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 5.0%；模拟买入 3，模拟试探仓 3，等待 19，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | SDGR | $27.40 | $27.93 | $23.59 | 1.0%（1.0%） | Price $27.4 is inside the order range (consider at or below $27.93) |
| **模拟买入** | SOPH | $6.64 | $8.32 | $5.77 | 0.5%（0.5%） | Price $6.64 is inside the order range (consider at or below $8.32) |
| **模拟买入** | TEM | $64.08 | $65.99 | $45.44 | 1.0%（1.0%） | Price $64.08 is inside the order range (consider at or below $65.99) |
| **模拟试探仓** | CAI | $18.78 | $33.12 | $23.38 | 0.5%（0.5%） | Price $18.78 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $11.06 | $13.79 | $13.06 | 1.0%（1.0%） | Price $11.06 is below the safety floor $13.06: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $108.39 | $149.39 | $88.21 | 1.0%（1.0%） | Price $108.39 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $47.42 | $33.91 | $20.90 | — | Price $47.42 is 40% above $33.91; it implies 27% growth a year against 19% in the base case |
| **等待** | CBLL | $29.93 | $25.76 | $16.11 | — | Price $29.93 is 16% above $25.76; it implies 20% growth a year against 16% in the base case |
| **等待** | ISRG | $421.66 | $315.84 | $247.15 | — | Price $421.66 is 34% above $315.84; it implies 19% growth a year against 12% in the base case |
| **等待** | GEHC | $84.35 | $50.51 | $50.51 | — | Price $84.35 is 67% above $50.51; it implies 15% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $321.48 | $212.17 | $131.59 | — | Price $321.48 is 52% above $212.17; it implies 28% growth a year against 18% in the base case |
| **等待** | RDNT | $70.52 | $58.63 | $34.62 | — | Price $70.52 is 20% above $58.63; it implies 13% growth a year against 9% in the base case |
| **等待** | GH | $162.18 | $92.78 | $55.00 | — | Evidence incomplete: primary-source completeness 48 is below the bar |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $4.56 | $2.42 | $0.68 | — | Price $4.56 is 88% above the rNPV base value $2.42; it implies $2,377M peak sales for the lead asset |
| **等待** | GLUE | $10.24 | $6.76 | $2.94 | — | Price $10.24 is 52% above net cash $6.76 a share: the market pays $298M for the pipeline and platform (1.8 years of burn) |
| **等待** | IAM | $18.99 | $3.33 | $2.62 | — | Price $18.99 is 470% above the rNPV base value $3.33; it implies $7,277M peak sales for the lead asset |
| **等待** | ODTX | $20.73 | $6.78 | $0.29 | — | Price $20.73 is 206% above net cash $6.78 a share: the market pays $671M for the pipeline and platform (4.3 years of burn) |
| **等待** | GRAL | $106.88 | $24.23 | $24.23 | — | Price $106.88 is 341% above $24.23; it implies 48% growth a year against 4% in the base case |
| **等待** | CARL | $20.57 | $30.34 | $17.91 | — | Price $20.57 is inside the order range (consider at or below $30.34)；Serenity verdict is watch (gates still open): starter only until the up |
| **等待** | GENB | $12.53 | $3.13 | — | — | Price $12.53 is 300% above net cash $3.13 a share: the market pays $1,214M for the pipeline and platform (3.5 years of burn) |
| **等待** | OABI | $5.28 | $0.46 | $0.46 | — | Price $5.28 is 1048% above $0.46; it implies 29% growth a year against -29% in the base case |
| **等待** | FRNM | $9.77 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | PBLS | $36.71 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **回避** | IQV | $252.39 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## SDGR · 模拟买入 1.0%（$1,000）

- 理由：Price $27.4 is inside the order range (consider at or below $27.93)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $62.96, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟买入 0.5%（$500）

- 理由：Price $6.64 is inside the order range (consider at or below $8.32)
- Serenity：research-ready，分档 starter
- 仓位调整：market value $451M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $19.96, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $64.08 is inside the order range (consider at or below $65.99)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $156.28, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $18.78 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $11.06 is below the safety floor $13.06: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $108.39 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
