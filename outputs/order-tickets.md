# 模拟订单条件（研究用，需人工确认）

生成：2026-12-11T14:46；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 4.5%；模拟买入 1，模拟试探仓 5，等待 20，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $53.22 | $68.83 | $48.51 | 1.0%（1.0%） | Price $53.22 is inside the order range (consider at or below $68.83) |
| **模拟试探仓** | CAI | $16.28 | $33.12 | $23.38 | 0.5%（0.5%） | Price $16.28 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $22.30 | $29.26 | $25.24 | 1.0%（1.0%） | Price $22.3 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.30 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.3 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.08 | $14.49 | $12.51 | 1.0%（1.0%） | Price $10.08 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $116.32 | $149.39 | $88.21 | 1.0%（0.5%） | Price $116.32 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $40.99 | $37.25 | $23.46 | — | Price $40.99 is 10% above $37.25; it implies 21% growth a year against 19% in the base case |
| **等待** | CBLL | $28.73 | $26.35 | $17.05 | — | Price $28.73 is 9% above $26.35; it implies 18% growth a year against 16% in the base case |
| **等待** | ISRG | $397.82 | $315.84 | $188.47 | — | Price $397.82 is 26% above $315.84; it implies 18% growth a year against 12% in the base case |
| **等待** | GEHC | $78.13 | $50.51 | $47.67 | — | Price $78.13 is 55% above $50.51; it implies 13% growth a year against 5% in the base case |
| **等待** | RXRX | $3.20 | $1.20 | — | — | Price $3.2 is 167% above net cash $1.2 a share: the market pays $1,249M for the pipeline and platform (2.6 years of burn) |
| **等待** | NTRA | $279.57 | $171.20 | $111.49 | — | Price $279.57 is 63% above $171.2; it implies 30% growth a year against 18% in the base case |
| **等待** | RDNT | $67.74 | $45.21 | $26.69 | — | Price $67.74 is 50% above $45.21; it implies 16% growth a year against 9% in the base case |
| **等待** | GH | $154.00 | $85.62 | $53.27 | — | Evidence incomplete: primary-source completeness 48 is below the bar |
| **等待** | ABCL | $11.23 | $2.44 | $1.43 | — | Price $11.23 is 360% above net cash $2.44 a share: the market pays $2,849M for the pipeline and platform (17.5 years of burn) |
| **等待** | IRD | $4.95 | $2.42 | $0.68 | — | Price $4.95 is 104% above the rNPV base value $2.42; it implies $2,377M peak sales for the lead asset |
| **等待** | GLUE | $11.27 | $6.76 | $2.94 | — | Price $11.27 is 67% above net cash $6.76 a share: the market pays $386M for the pipeline and platform (2.4 years of burn) |
| **等待** | IAM | $18.61 | $3.33 | $2.62 | — | Price $18.61 is 459% above the rNPV base value $3.33; it implies $7,277M peak sales for the lead asset |
| **等待** | ODTX | $18.26 | $6.78 | $0.29 | — | Price $18.26 is 169% above net cash $6.78 a share: the market pays $552M for the pipeline and platform (3.5 years of burn) |
| **等待** | CARL | $23.90 | $16.14 | $13.07 | — | Price $23.9 is 48% above $16.14; it implies 32% growth a year against 29% in the base case |
| **等待** | GRAL | $95.93 | $21.15 | $21.15 | — | Price $95.93 is 354% above $21.15; it implies 53% growth a year against 4% in the base case |
| **等待** | OABI | $4.58 | $0.34 | $0.34 | — | Price $4.58 is 1247% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $8.92 | $1.62 | $0.21 | — | Price $8.92 is 451% above net cash $1.62 a share: the market pays $814M for the business (10.4 years of burn) |
| **等待** | BFLY | $5.68 | $2.97 | $2.45 | — | Price $5.68 is 91% above $2.97; it implies 29% growth a year against 12% in the base case |
| **等待** | CV | $6.16 | — | — | — | No valuation range (no 5-year scenario model), so no limit price |
| **等待** | IRTC | $110.54 | $62.22 | $62.22 | — | Price $110.54 is 78% above $62.22; it implies 22% growth a year against 10% in the base case |
| **回避** | IQV | $255.79 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $53.22 is inside the order range (consider at or below $68.83)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $163.86, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $16.28 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-32.2%、XBI +3.7%、同行中位数-8.3%（个股单独下跌）；60交易日：个股-47.5%、XBI -0.9%、同行中位数-10.5%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Caris Life Sciences Reports Third Quarter 2026 Financial Results and Increases 2026 Revenue Guidance Revenue growth of 27% driven by strong performance in molecular profiling services, including approximately 61,500 clinical cases, consisting of over 358,000 total oncology tests Raises 2026 revenue guidance to $1.04 to $1.05 billion, representing growth of 28% to 29% IRVING, Texas, November 04, 20）。
  - 2026-11-04 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000067/cai-20261104.htm)
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $22.3 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-27.6%、XBI +3.7%、同行中位数-8.3%（个股单独下跌）；60交易日：个股-26.1%、XBI -0.9%、同行中位数-10.5%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Schrödinger Reports Third Quarter 2026 Financial Results Third Quarter ACV of $45 Million, Representing 17% Growth Increases Full-Year 2026 ACV and Drug Discovery Revenue Guidance New York, November 4, 2026 – Schrödinger, Inc. (Nasdaq: SDGR) today announced financial results for the quarter ended September 30, 2026.）。
  - 2026-11-04 [8-K (2.02,7.01,9.01)](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20261104.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.3 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-19.8%、XBI +3.7%、同行中位数-8.3%（个股单独下跌）；60交易日：个股-26.1%、XBI -0.9%、同行中位数-10.5%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-03 季报预计达到指引上沿（原文：The company now expects full-year 2026 revenue to be at the upper end of its previously issued guidance range of $94 million to $96 million, reflecting strong business performance partially offset by the impact of foreign exchange rate movements at the end of the third quarter, which, if sustained would be a headwind to fourth-quarter revenue.）。
  - 2026-11-03 [6-K (Item 未提供)](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/q32026sophiageneticssa6-k.htm)
- 仓位调整：market value $451M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.08 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股-15.3%、XBI +3.7%、同行中位数-8.3%（个股单独下跌）；60交易日：个股+17.5%、XBI -0.9%、同行中位数-13.3%（无法判断下跌归因）；近45天：8-K 1条，新闻 0条；2026-11-05 季报收窄全年指引（原文：With nine months of results reported, we are narrowing our 2026 full year revenue growth range to 2% to 3%.” Third Quarter 2026 and Recent Corporate Updates）。
  - 2026-11-05 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000034/certara-20261105.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $116.32 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose. Next earnings 2027-02-09: buy half now
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
