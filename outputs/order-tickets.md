# 模拟订单条件（研究用，需人工确认）

生成：2026-12-21T17:58；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 4.0%，现在可买 3.5%；模拟买入 1，模拟试探仓 4，等待 21，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | SDGR | $26.62 | $29.26 | $25.24 | 1.0%（1.0%） | Price $26.62 is inside the order range (consider at or below $29.26) |
| **模拟试探仓** | CAI | $17.21 | $33.12 | $23.38 | 0.5%（0.5%） | Price $17.21 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.98 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.98 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $11.15 | $14.49 | $12.51 | 1.0%（1.0%） | Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $133.35 | $149.39 | $88.21 | 1.0%（0.5%） | Price $133.35 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $42.29 | $37.11 | $23.33 | — | Price $42.29 is 14% above $37.11; it implies 22% growth a year against 19% in the base case |
| **等待** | CBLL | $31.93 | $26.59 | $17.27 | — | Price $31.93 is 20% above $26.59; it implies 21% growth a year against 16% in the base case |
| **等待** | ISRG | $426.45 | $315.84 | $188.47 | — | Price $426.45 is 35% above $315.84; it implies 20% growth a year against 12% in the base case |
| **等待** | GEHC | $78.04 | $50.51 | $47.67 | — | Price $78.04 is 55% above $50.51; it implies 13% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $328.83 | $171.20 | $111.49 | — | Price $328.83 is 92% above $171.2; it implies 34% growth a year against 18% in the base case |
| **等待** | TEM | $71.83 | $68.25 | $47.90 | — | Price $71.83 is 5% above $68.25; it implies 13% growth a year against 12% in the base case |
| **等待** | RDNT | $63.45 | $45.21 | $26.69 | — | Price $63.45 is 40% above $45.21; it implies 15% growth a year against 9% in the base case |
| **等待** | GH | $178.87 | $85.62 | $53.27 | — | Price $178.87 is 109% above $85.62; it implies 36% growth a year against 17% in the base case |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $5.89 | $2.42 | $0.68 | — | Price $5.89 is 143% above the rNPV base value $2.42; it implies $3,323M peak sales for the lead asset |
| **等待** | GLUE | $9.56 | $6.76 | $2.94 | — | Price $9.56 is 41% above net cash $6.76 a share: the market pays $239M for the pipeline and platform (1.5 years of burn) |
| **等待** | ODTX | $18.74 | $6.78 | $0.29 | — | Price $18.74 is 176% above net cash $6.78 a share: the market pays $575M for the pipeline and platform (3.7 years of burn) |
| **等待** | CARL | $26.61 | $18.12 | $15.03 | — | Price $26.61 is 47% above $18.12; it implies 29% growth a year against 29% in the base case |
| **等待** | GRAL | $93.22 | $19.74 | $19.38 | — | Price $93.22 is 372% above $19.74; it implies 55% growth a year against 4% in the base case |
| **等待** | OABI | $5.30 | $0.34 | $0.34 | — | Price $5.3 is 1459% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $10.57 | $1.62 | $0.21 | — | Price $10.57 is 552% above net cash $1.62 a share: the market pays $998M for the business (12.8 years of burn) |
| **等待** | IAM | $24.13 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | BFLY | $6.47 | $2.97 | $2.45 | — | Price $6.47 is 118% above $2.97; it implies 29% growth a year against 12% in the base case |
| **等待** | CV | $6.67 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | IRTC | $119.01 | $64.33 | $64.33 | — | Price $119.01 is 85% above $64.33; it implies 22% growth a year against 10% in the base case |
| **回避** | IQV | $272.49 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## SDGR · 模拟买入 1.0%（$1,000）

- 理由：Price $26.62 is inside the order range (consider at or below $29.26)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $17.21 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-2.1%、XBI +13.3%、同行中位数+14.9%（个股单独下跌）；60交易日：个股-46.2%、XBI +2.4%、同行中位数-7.7%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.98 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股+12.0%、XBI +13.3%、同行中位数+14.9%（无法判断下跌归因）；60交易日：个股-16.3%、XBI +2.4%、同行中位数-7.7%（个股单独下跌）；近45天没有公司公告或新闻。
- 仓位调整：market value $437M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股+5.7%、XBI +13.3%、同行中位数+14.9%（无法判断下跌归因）；60交易日：个股+22.4%、XBI +2.4%、同行中位数-8.6%（无法判断下跌归因）；近45天没有公司公告或新闻。
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $133.35 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-09: buy half now
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
