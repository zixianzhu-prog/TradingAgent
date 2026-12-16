# Agent 和专业基金同场比较

生成时间：2026-12-16T15:42:33+00:00

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- Agent picks: the research-ready companies of the Serenity gate backtest at its 10 dates (2019-2025), graded only on
  filings dated on or before each date. Entry: the first close after the date. Watch companies are shown as a second
  row; every company the screen looked at is the agent's base rate.
- Fund picks: the new positions of the 13F track records (state/fund-13f-history.json). Entry: the first close after
  the 13F went public.
- Same arithmetic for both (fund_13f_history.outcome): return minus XBI over 120 (primary) and 252 trading days; a
  stock that stopped trading is carried at its last close. Also the maximum drawdown of the stock over the holding
  period (from the entry close to each later close's fall below its running peak).
- (1) League table: the agent placed among the 26 funds, by median 120-day excess; descriptive only.
- (2) Same window: agent research-ready vs fund new positions that went public within 91 days of the gate date,
  permutation test, into the backtest ledger.
- (3) Drawdown: median maximum drawdown, descriptive only.
- (4) Who came first: for each research-ready company, any specialist fund new position in the same company within a
  year either side of the agent's first research-ready date.

## 结论

- Agent research-ready：83 次（28 家公司），120 个交易日相对 XBI 中位数 -14.9%（按公司重抽样 90% 区间 -18.1% 至 -3.2%），跑赢 37%，持有期最大回撤中位数 -43.2%。
- 同期（门槛日期前后 91 天公开）的基金新建仓：1454 次，中位数 -7.4%，跑赢 42%，回撤中位数 -34.2%。置换检验 p = 0.2102（进回测总账）。
- 全部基金新建仓：2446 次，中位数 -8.4%，跑赢 40%。
- 排行榜（样本至少 20）：Agent research-ready 排第 22 / 29。
- Agent 门槛 + 价格区间（research-ready 且当时价格在限价以内，见 outputs/gate-price-backtest.md）：31 次，中位数 -0.0%，跑赢 48%，排第 2。
- 价格规则买入信号（看到上面结果后才加，事后补充、只作描述，用的是今天覆盖的公司，幸存者偏差大）：64 次，中位数 -7.4%，跑赢 41%。
- 前视偏差：门槛回测的模型可能知道后来的结果，Agent 这一行偏乐观；两边都缺退市公司。

## 排行榜（120 个交易日，相对 XBI）

| 名次 | 谁 | 样本 | 公司数 | 中位数 | 平均 | 跑赢 | 最大回撤中位数 | 缺股价 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | TCG Crossover Management | 56 | 53 | +11.1% | +20.8% | 55% | -36.0% | 21 |
| 2 | **Agent 门槛 + 价格区间** | 31 | 17 | -0.0% | +4.8% | 48% | -38.3% | 0 |
| 3 | Deerfield Management | 116 | 103 | -1.2% | +0.4% | 49% | -32.5% | 77 |
| 4 | Viking Global Investors | 294 | 206 | -3.1% | -3.2% | 47% | -21.1% | 36 |
| 5 | Rock Springs Capital | 48 | 48 | -4.3% | -6.1% | 46% | -27.5% | 17 |
| 6 | OrbiMed Advisors | 97 | 76 | -6.0% | +5.2% | 43% | -26.0% | 50 |
| 7 | RTW Investments | 97 | 83 | -6.0% | -7.2% | 43% | -35.9% | 51 |
| 8 | Perceptive Advisors | 92 | 81 | -6.1% | -5.3% | 44% | -35.9% | 54 |
| 9 | Vivo Capital | 87 | 77 | -7.1% | +2.8% | 42% | -41.0% | 79 |
| 10 | **价格规则买入信号（事后补充）** | 64 | 33 | -7.4% | -1.4% | 41% | -29.9% | 0 |
| 11 | Great Point Partners | 181 | 139 | -7.4% | +0.0% | 42% | -38.5% | 112 |
| 12 | Samsara BioCapital | 48 | 45 | -7.7% | +0.7% | 44% | -42.5% | 49 |
| 13 | Redmile Group | 105 | 84 | -10.4% | -9.4% | 35% | -31.2% | 63 |
| 14 | Logos Global Management | 212 | 131 | -10.8% | -2.5% | 39% | -36.0% | 130 |
| 15 | Avoro Capital | 50 | 40 | -11.0% | -8.5% | 32% | -39.1% | 37 |
| 16 | Commodore Capital | 75 | 70 | -11.0% | -8.7% | 39% | -38.5% | 38 |
| 17 | Vestal Point Capital | 97 | 79 | -11.0% | -4.7% | 43% | -22.6% | 21 |
| 18 | Darwin Global Management | 38 | 32 | -11.2% | -10.2% | 42% | -36.0% | 20 |
| 19 | Boxer Capital | 76 | 63 | -12.0% | -6.0% | 32% | -41.3% | 72 |
| 20 | Casdin Capital | 73 | 65 | -13.0% | -2.0% | 38% | -37.4% | 29 |
| 21 | Cormorant Asset Management | 118 | 101 | -13.8% | +0.5% | 41% | -43.8% | 91 |
| 22 | **Agent research-ready** | 83 | 28 | -14.9% | -6.1% | 37% | -43.2% | 18 |
| 23 | RA Capital Management | 119 | 108 | -15.0% | -4.7% | 36% | -44.1% | 66 |
| 24 | **Agent 筛到的全部公司** | 190 | 60 | -16.3% | -5.8% | 35% | -45.1% | 64 |
| 25 | EcoR1 Capital | 122 | 96 | -17.2% | -11.3% | 34% | -41.2% | 71 |
| 26 | Ally Bridge Group | 110 | 90 | -19.3% | -13.1% | 31% | -44.0% | 65 |
| 27 | Fairmount Funds Management | 34 | 31 | -19.4% | -4.3% | 29% | -38.5% | 21 |
| 28 | Octagon Capital | 88 | 81 | -21.1% | -13.7% | 31% | -44.7% | 42 |
| 29 | **Agent watch** | 68 | 37 | -22.6% | -11.8% | 31% | -48.3% | 40 |
| — | Baker Bros. Advisors | 8 | 8 | +6.3% | +21.1% | 50% | -40.6% | 2 |
| — | Adage Capital | 5 | 5 | -39.1% | -24.7% | 40% | -15.3% | 2 |

## 上线以来的真实记录（未成熟，只是中期数字）

每日快照从 2026-11-30 起冻结每张单子。买入或试探仓第一次出现后，从下一个收盘价起算；基金用 2026-11 起公开的 13F 新建仓。满 20/60/120 个交易日的单子：0/0/0 张。

至今相对 XBI：Agent 6 张中位数 -7.3%；基金新建仓 115 次中位数 -1.0%。

| 首次出现 | 公司 | 动作 | 限价 | 已过交易日 | 至今相对 XBI |
|---|---|---|---:|---:|---:|
| 2026-11-30 | CAI | starter | 33.12 | 10 | -8.2% |
| 2026-11-30 | CERT | starter | 13.79 | 10 | -6.4% |
| 2026-11-30 | HNGE | starter | 149.39 | 10 | +11.2% |
| 2026-11-30 | SDGR | buy | 27.93 | 10 | -14.3% |
| 2026-11-30 | SOPH | buy | 8.32 | 10 | +0.0% |
| 2026-11-30 | TEM | buy | 65.99 | 10 | -8.6% |

## 1 年（252 个交易日）

| 组 | 样本 | 中位数 | 平均 | 跑赢 |
|---|---:|---:|---:|---:|
| Agent 门槛 + 价格区间 | 31 | -4.6% | +8.5% | 45% |
| Agent research-ready | 83 | -19.0% | -6.8% | 32% |
| Agent watch | 68 | -44.6% | -31.9% | 34% |
| 价格规则买入信号（事后补充） | 51 | -1.1% | +0.8% | 47% |
| 同期基金新建仓 | 1454 | -16.6% | +0.6% | 38% |
| 全部基金新建仓 | 2201 | -16.9% | -0.8% | 37% |

## 谁先发现

Agent 首次判为 research-ready 前后一年内，有专业基金新建仓的：Agent 先 1 家，基金先 12 家，期间没有基金新建仓 22 家。

| 公司 | Agent 首次 research-ready | 结论 | 前后一年内的基金新建仓（13F 公开日） |
|---|---|---|---|
| ABCL | 2021-06-30 | 基金先 | Baker Bros. Advisors 2021-02-16；OrbiMed Advisors 2021-02-16；Logos Global Management 2021-02-16；Viking Global Investors 2021-02-16 |
| ABSI | 2022-06-30 | 基金先 | Casdin Capital 2021-11-15；Redmile Group 2021-11-15 |
| AUGX | 2022-06-30 | 基金先 | Redmile Group 2022-02-14 |
| BBLNF | 2023-06-30 | 没有基金新建仓 | — |
| BDSX | 2025-06-30 | 没有基金新建仓 | — |
| BFLY | 2023-06-30 | 没有基金新建仓 | — |
| BIAF | 2024-06-30 | 没有基金新建仓 | — |
| BTAI | 2022-12-31 | 没有基金新建仓 | — |
| CBLL | 2025-06-30 | 基金先 | Redmile Group 2025-02-14 |
| CLOV | 2022-06-30 | 没有基金新建仓 | — |
| CSTL | 2020-06-30 | 基金先 | RTW Investments 2019-11-14 |
| DRIO | 2022-06-30 | 没有基金新建仓 | — |
| GEHC | 2023-06-30 | 没有基金新建仓 | — |
| GH | 2019-06-30 | 基金先 | OrbiMed Advisors 2019-02-14；Viking Global Investors 2019-11-13；Redmile Group 2020-02-14 |
| GLUE | 2024-06-30 | 没有基金新建仓 | — |
| GRTS | 2021-06-30 | 没有基金新建仓 | — |
| HYPR | 2023-12-31 | 没有基金新建仓 | — |
| IBIO | 2023-12-31 | 没有基金新建仓 | — |
| KYMR | 2023-06-30 | 基金先 | EcoR1 Capital 2022-11-14 |
| LNTH | 2021-12-31 | 基金先 | Great Point Partners 2021-05-17；Ally Bridge Group 2022-02-14 |
| LTRN | 2025-06-30 | 没有基金新建仓 | — |
| ME | 2025-06-30 | 没有基金新建仓 | — |
| MRNA | 2022-06-30 | 没有基金新建仓 | — |
| NRIX | 2025-06-30 | 基金先 | Vestal Point Capital 2024-08-14；Commodore Capital 2024-11-14；Boxer Capital 2024-11-14；Logos Global Management 2026-02-17 |
| OM | 2021-06-30 | 没有基金新建仓 | — |
| OPRX | 2023-06-30 | 没有基金新建仓 | — |
| RDNT | 2023-06-30 | 没有基金新建仓 | — |
| RLAY | 2022-06-30 | Agent 先 | Great Point Partners 2023-05-15 |
| RNLX | 2023-12-31 | 没有基金新建仓 | — |
| RXRX | 2022-06-30 | 基金先 | Casdin Capital 2021-08-16；Samsara BioCapital 2021-08-17 |
| SDGR | 2020-06-30 | 基金先 | Deerfield Management 2020-05-15 |
| TALK | 2022-12-31 | 没有基金新建仓 | — |
| TRXDW | 2023-06-30 | 没有基金新建仓 | — |
| VCYT | 2019-06-30 | 没有基金新建仓 | — |
| VIR | 2024-06-30 | 基金先 | Logos Global Management 2023-08-14；Octagon Capital 2023-08-14 |

说明：门槛回测只有 10 个固定时点（每半年到一年一次），Agent 的"首次"最早只能落在这些时点上，比较对基金有利；Agent 先发现也不等于判断对。这一节主要说明两边是不是在看同一批公司：大多数 Agent 选中的 AI 医疗公司，专业生物医药基金在同期并没有新建仓。
