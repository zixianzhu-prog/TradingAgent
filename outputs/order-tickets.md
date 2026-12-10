# 模拟订单条件（研究用，需人工确认）

生成：2026-12-10T15:17；假设组合规模 $100,000。只在模拟盘执行，真实交易关闭。

> 规则对每家公司相同：动作由 Serenity 结论和价格相对下单区间决定；仓位按 Serenity 分档（试探 1%、标准 5%、单只上限 10%），再按单日回撤、日成交额和现金跑道下调；只在财报、客户或合作披露验证后加仓；不设紧止损，论点被证伪才退出。

合计目标仓位 5.0%，现在可买 5.0%；模拟买入 1，模拟试探仓 5，等待 20，回避 1。

| 动作 | 股票 | 价格 | 限价 | 安全底线 | 仓位（现在） | 理由 |
|---|---|---:|---:|---:|---:|---|
| **模拟买入** | TEM | $58.61 | $68.83 | $48.51 | 1.0%（1.0%） | Price $58.61 is inside the order range (consider at or below $68.83) |
| **模拟试探仓** | CAI | $16.93 | $33.12 | $23.38 | 0.5%（0.5%） | Price $16.93 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SDGR | $23.69 | $29.26 | $25.24 | 1.0%（1.0%） | Price $23.69 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | SOPH | $6.52 | $9.25 | $7.11 | 0.5%（0.5%） | Price $6.52 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | CERT | $10.38 | $14.49 | $12.51 | 1.0%（1.0%） | Price $10.38 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out |
| **模拟试探仓** | HNGE | $119.22 | $149.39 | $88.21 | 1.0%（1.0%） | Price $119.22 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the  |
| **等待** | HTFL | $42.72 | $37.25 | $23.46 | — | Price $42.72 is 15% above $37.25; it implies 24% growth a year against 19% in the base case |
| **等待** | CBLL | $29.31 | $26.35 | $17.05 | — | Price $29.31 is 11% above $26.35; it implies 19% growth a year against 16% in the base case |
| **等待** | ISRG | $401.92 | $315.84 | $188.47 | — | Price $401.92 is 27% above $315.84; it implies 20% growth a year against 12% in the base case |
| **等待** | GEHC | $78.16 | $50.51 | $47.67 | — | Price $78.16 is 55% above $50.51; it implies 14% growth a year against 5% in the base case |
| **等待** | RXRX | $3.08 | $1.20 | — | — | Price $3.08 is 157% above net cash $1.2 a share: the market pays $1,172M for the pipeline and platform (2.5 years of burn) |
| **等待** | NTRA | $285.86 | $171.20 | $111.49 | — | Price $285.86 is 67% above $171.2; it implies 33% growth a year against 18% in the base case |
| **等待** | RDNT | $68.74 | $45.21 | $26.69 | — | Price $68.74 is 52% above $45.21; it implies 18% growth a year against 9% in the base case |
| **等待** | GH | $159.34 | $85.62 | $53.27 | — | Evidence incomplete: primary-source completeness 48 is below the bar |
| **等待** | ABCL | $11.52 | $2.44 | $1.43 | — | Price $11.52 is 372% above net cash $2.44 a share: the market pays $2,942M for the pipeline and platform (18.0 years of burn) |
| **等待** | IRD | $4.99 | $2.42 | $0.68 | — | Price $4.99 is 106% above the rNPV base value $2.42; it implies $2,377M peak sales for the lead asset |
| **等待** | GLUE | $11.07 | $6.76 | $2.94 | — | Price $11.07 is 64% above net cash $6.76 a share: the market pays $369M for the pipeline and platform (2.3 years of burn) |
| **等待** | IAM | $17.31 | $3.33 | $2.62 | — | Price $17.31 is 420% above the rNPV base value $3.33; it implies $7,277M peak sales for the lead asset |
| **等待** | ODTX | $19.66 | $6.78 | $0.29 | — | Price $19.66 is 190% above net cash $6.78 a share: the market pays $620M for the pipeline and platform (4.0 years of burn) |
| **等待** | CARL | $24.26 | $16.64 | $13.46 | — | Price $24.26 is 46% above $16.64; it implies 32% growth a year against 29% in the base case |
| **等待** | GRAL | $105.19 | $21.15 | $21.15 | — | Price $105.19 is 397% above $21.15; it implies 53% growth a year against 4% in the base case |
| **等待** | OABI | $4.82 | $0.34 | $0.34 | — | Price $4.82 is 1318% above $0.34; it implies 36% growth a year against -29% in the base case |
| **等待** | FRNM | $8.68 | $1.62 | $0.21 | — | Price $8.68 is 436% above net cash $1.62 a share: the market pays $787M for the business (10.1 years of burn) |
| **等待** | BFLY | $5.87 | $2.97 | $2.45 | — | Price $5.87 is 98% above $2.97; it implies 29% growth a year against 12% in the base case |
| **等待** | CV | $6.37 | — | — | — | No citation-checked Serenity memo yet: gate reviews exist, the deep memo does not |
| **等待** | IRTC | $104.84 | $180.34 | $130.82 | — | No citation-checked Serenity memo yet: gate reviews exist, the deep memo does not |
| **回避** | IQV | $257.38 | — | — | — | Serenity verdict is reject: a gate is contradicted by a primary source |

## TEM · 模拟买入 1.0%（$1,000）

- 理由：Price $58.61 is inside the order range (consider at or below $68.83)
- Serenity：research-ready，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $163.86, where even the bull case earns less than 12% a year
- 认错条件：Diagnostic volume growth stalls for two consecutive reported quarters；Data-and-services growth materially trails total company growth；Gross margin or cash-flow progress deteriorates despite higher volume；open counter-point: related-party revenue (~20% of data revenue from Pathos)；open counter-point: debt exceeds cash

## CAI · 模拟试探仓 0.5%（$500）

- 理由：Price $16.93 is below the safety floor $23.38: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-30.8%、XBI +1.2%、同行中位数-6.3%（个股单独下跌）；60交易日：个股-40.0%、XBI +2.6%、同行中位数-4.3%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Caris Life Sciences Reports Third Quarter 2026 Financial Results and Increases 2026 Revenue Guidance Revenue growth of 27% driven by strong performance in molecular profiling services, including approximately 61,500 clinical cases, consisting of over 358,000 total oncology tests Raises 2026 revenue guidance to $1.04 to $1.05 billion, representing growth of 28% to 29% IRVING, Texas, November 04, 20）。
  - 2026-11-04 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000067/cai-20261104.htm)
- 仓位调整：worst day in 6 months -22%: halved for the drawdown budget
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $77.4, where even the bull case earns less than 12% a year
- 认错条件：The material weakness is not remediated by the next annual report；Revenue growth falls below 15%；Pharma services revenue declines；open counter-point: material weakness in internal control；open counter-point: $400M term loan; sole-source sequencers

## SDGR · 模拟试探仓 1.0%（$1,000）

- 理由：Price $23.69 is below the safety floor $25.24: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-24.8%、XBI +1.2%、同行中位数-6.3%（个股单独下跌）；60交易日：个股-1.0%、XBI +2.6%、同行中位数-6.2%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-04 季报上调全年指引（原文：Schrödinger Reports Third Quarter 2026 Financial Results Third Quarter ACV of $45 Million, Representing 17% Growth Increases Full-Year 2026 ACV and Drug Discovery Revenue Guidance New York, November 4, 2026 – Schrödinger, Inc. (Nasdaq: SDGR) today announced financial results for the quarter ended September 30, 2026.）。
  - 2026-11-04 [8-K (2.02,7.01,9.01)](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20261104.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $64.41, where even the bull case earns less than 12% a year
- 认错条件：Software ACV or retention weakens for two consecutive reported periods；Software gross margin fails to recover during the hosted transition；Major pharmaceutical collaborations contract without replacement；open counter-point: software growth slowed to 6%

## SOPH · 模拟试探仓 0.5%（$500）

- 理由：Price $6.52 is below the safety floor $7.11: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：research-ready，分档 starter
- 跌破底线背景：20交易日：个股-12.7%、XBI +1.2%、同行中位数-6.3%（个股单独下跌）；60交易日：个股-18.2%、XBI +2.6%、同行中位数-4.3%（个股单独下跌）；近45天：8-K 1条，新闻 0条；2026-11-03 季报预计达到指引上沿（原文：The company now expects full-year 2026 revenue to be at the upper end of its previously issued guidance range of $94 million to $96 million, reflecting strong business performance partially offset by the impact of foreign exchange rate movements at the end of the third quarter, which, if sustained would be a headwind to fourth-quarter revenue.）。
  - 2026-11-03 [6-K (Item 未提供)](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/q32026sophiageneticssa6-k.htm)
- 仓位调整：market value $451M, under $1B: smaller cap
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $22.52, where even the bull case earns less than 12% a year
- 认错条件：Revenue growth falls below the mid-teens before profitability；Adjusted EBITDA improvement stalls or reverses；Cash runway falls below two years without financing；open counter-point: repeated dilution；open counter-point: high-cost debt

## CERT · 模拟试探仓 1.0%（$1,000）

- 理由：Price $10.38 is below the safety floor $12.51: cheaper than the bear case, so a starter only until a fundamental problem is ruled out
- Serenity：watch，分档 starter
- 跌破底线背景：20交易日：个股-11.5%、XBI +1.2%、同行中位数-6.3%（个股单独下跌）；60交易日：个股+27.7%、XBI +2.6%、同行中位数-6.2%（无法判断下跌归因）；近45天：8-K 1条，新闻 0条；2026-11-05 季报收窄全年指引（原文：With nine months of results reported, we are narrowing our 2026 full year revenue growth range to 2% to 3%.” Third Quarter 2026 and Recent Corporate Updates）。
  - 2026-11-05 [8-K (2.02,9.01)](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000034/certara-20261105.htm)
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $34.76, where even the bull case earns less than 12% a year
- 认错条件：Organic software growth falls back below high single digits for two consecutive quarters；Bookings or retention weaken despite new AI products；Customers can replace core workflows without meaningful switching cost；open counter-point: modest growth；open counter-point: $295.5M credit-agreement debt

## HNGE · 模拟试探仓 1.0%（$1,000）

- 理由：Price $119.22 is inside the order range (consider at or below $149.39)；Serenity verdict is watch (gates still open): starter only until the upgrade condition in the memo is met
- Serenity：watch，分档 starter
- 加仓：add after earnings, a customer or a deal confirms the thesis, up to 5%; never because the price rose
- 减仓：consider trimming above $363.02, where even the bull case earns less than 12% a year
- 认错条件：open counter-point: Partner concentration unchecked: 82% of revenue flows through non-exclusive partner channels; loss of any top-three payer is material with no structural lock-in shown；open counter-point: No chokepoint: AI MSK care platforms face low barriers to replication; no supply concentration or switching-cost evidence in the record

## 局限

- 仓位规则来自 Serenity 的公开方法，没有经过本项目自己的回测；下单区间规则也还没有回测。
- 组合层面的相关性还没考虑：几只同方向的股票可能一起跌。下一步用 Riskfolio-Lib 控制。
- 这是研究建议，不是投资建议；每张单都需要人看过再执行。
