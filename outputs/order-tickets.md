# 模拟订单条件（研究用，需人工确认）

生成：2026-12-07T19:22；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 5.0%；模拟买入 1，模拟试探仓 5，等待 17，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $61.28 | $70.06 | $50.86 | 1.0%（1.0%） | Price $61.28 is inside the order range (consider at or below $70.06) |
| **模拟试探仓** | CAI | $17.39 | $33.12 | $23.38 | 0.5%（0.5%） | Price $17.39 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $24.59 | $29.26 | $25.24 | 1.0%（1.0%） | Price $24.59 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.55 | $9.54 | $7.62 | 0.5%（0.5%） | Price $6.55 is below the safety floor $7.62: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $11.15 | $14.49 | $12.51 | 1.0%（1.0%） | Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $119.33 | $149.39 | $88.21 | 1.0%（1.0%） | Price $119.33 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $44.81 | $37.36 | $23.56 | — | Price $44.81 is 20% above $37.36; it implies 23% growth a year against 19% in the base case |
| **等待** | CBLL | $29.15 | $26.48 | $17.17 | — | Price $29.15 is 10% above $26.48; it implies 19% growth a year against 16% in the base case |
| **等待** | ISRG | $419.28 | $315.84 | $188.47 | — | Price $419.28 is 33% above $315.84; it implies 19% growth a year against 12% in the base case |
| **等待** | GEHC | $83.76 | $50.51 | $47.67 | — | Price $83.76 is 66% above $50.51; it implies 15% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $299.64 | $171.20 | $111.49 | — | Price $299.64 is 75% above $171.2; it implies 32% growth a year against 18% in the base case |
| **等待** | RDNT | $72.19 | $48.33 | $28.54 | — | Price $72.19 is 49% above $48.33; it implies 18% growth a year against 9% in the base case |
| **等待** | GH | $162.42 | $85.62 | $53.27 | — | Evidence incomplete: primary-source completeness 48 is below the bar |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $4.61 | $2.42 | $0.68 | — | Price $4.61 is 90% above the rNPV base value $2.42; it implies $2,377M peak sales for the lead asset |
| **等待** | GLUE | $10.34 | $6.76 | $2.94 | — | Price $10.34 is 53% above net cash $6.76 a share: the market pays $306M for the pipeline and platform (1.9 years of burn) |
| **等待** | IAM | $18.79 | $3.33 | $2.62 | — | Price $18.79 is 464% above the rNPV base value $3.33; it implies $7,277M peak sales for the lead asset |
| **等待** | ODTX | $19.71 | $6.78 | $0.29 | — | Price $19.71 is 191% above net cash $6.78 a share: the market pays $622M for the pipeline and platform (4.0 years of burn) |
| **等待** | CARL | $25.79 | $16.64 | $13.46 | — | Price $25.79 is 55% above $16.64; it implies 32% growth a year against 29% in the base case |
| **等待** | GRAL | $107.68 | $21.09 | $21.09 | — | Price $107.68 is 411% above $21.09; it implies 53% growth a year against 4% in the base case |
| **等待** | OABI | $4.89 | $0.34 | $0.34 | — | Price $4.89 is 1338% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $9.11 | $1.62 | $0.21 | — | Price $9.11 is 462% above net cash $1.62 a share: the market pays $835M for the business (10.7 years of burn) |
| **回避** | IQV | $263.13 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $61.28 is inside the order range (consider at or below $70.06)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $165.08, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $17.39 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-31.6%、XBI +5.6%、同行中位数-3.2%（个股单独下跌）；60交易日：个股-29.1%、XBI +2.9%、同行中位数+3.1%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Caris Life Sciences Reports Third Quarter 2026 Financial Results and Increases 2026 Revenue Guidance Revenue growth of 27% driven by strong performance in molecular profiling services, including approximately 61,500 clinical cases, consisting of over 358,000 total oncology tests Raises 2026 revenue guidance to $1.04 to $1.05 billion, representing growth of 28% to 29% IRVING, Texas, November 04, 20）。
  - 2026-11-04 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000067/cai-20261104.htm)
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $24.59 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-18.6%、XBI +5.6%、同行中位数-3.2%（个股单独下跌）；60交易日：个股+27.5%、XBI +2.9%、同行中位数+1.7%（无法判断下跌归因）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Schrödinger Reports Third Quarter 2026 Financial Results Third Quarter ACV of $45 Million, Representing 17% Growth Increases Full-Year 2026 ACV and Drug Discovery Revenue Guidance New York, November 4, 2026 – Schrödinger, Inc. (Nasdaq: SDGR) today announced financial results for the quarter ended September 30, 2026.）。
  - 2026-11-04 [8-K (2.02,7.01,9.01)](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20261104.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.55 is below the safety floor $7.62: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-8.3%、XBI +5.6%、同行中位数-3.2%（个股单独下跌）；60交易日：个股-16.8%、XBI +2.9%、同行中位数+3.1%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-03 季报预计达到指引上沿（原文：The company now expects full-year 2026 revenue to be at the upper end of its previously issued guidance range of $94 million to $96 million, reflecting strong business performance partially offset by the impact of foreign exchange rate movements at the end of the third quarter, which, if sustained would be a headwind to fourth-quarter revenue.）。
  - 2026-11-03 [6-K (Item 未提供)](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/q32026sophiageneticssa6-k.htm)
- 仓位调整：market value $451M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.84, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $11.15 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股-7.3%、XBI +5.6%、同行中位数-3.2%（个股单独下跌）；60交易日：个股+47.9%、XBI +2.9%、同行中位数+1.7%（无法判断下跌归因）；近45天：8-K 1条，新闻 0条；2026-11-05 季报收窄全年指引（原文：With nine months of results reported, we are narrowing our 2026 full year revenue growth range to 2% to 3%.” Third Quarter 2026 and Recent Corporate Updates）。
  - 2026-11-05 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000034/certara-20261105.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $119.33 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
