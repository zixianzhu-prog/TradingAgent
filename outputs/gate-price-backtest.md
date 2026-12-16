# 门槛 + 价格区间回测

生成时间：2026-12-16T15:47:15+00:00

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- Only SEC XBRL facts filed on or before the date. Revenue basis: the latest quarter x 4 (Q4 = fiscal year less the
  first nine months); start growth: the lower of the latest quarter year over year and the latest fiscal year.
- Growth paths, case multiples and the limit formula are today's (calibrate_growth.growth_paths; base case at least 12%
  a year, bear case no worse than -10% a year, the lower of the two prices). Industry: Damodaran "Healthcare
  Information and Technology" for all (fundamental growth 5.32%, P/S 4.7x, today's table). Base multiple: the AI-medicine
  peer median P/S on June 30 of that year (state/exit-multiple-history.json); bear multiple 4.7x.
- Dilution: yearly growth of cover-page shares over about two years before the date, split-adjusted, 0-25%, 3% if
  unknown. Net debt: interest-bearing debt less cash and short-term investments on the latest balance sheet.
- Annualized revenue under $20M: net cash method, in range only if market value is at most net cash.
- Primary test: research-ready and in range vs specialist-fund new positions public within 91 days of the date, 120
  trading days vs XBI (backtest ledger). Secondary: research-ready in range vs research-ready above the range.

## 结论

- research-ready 且在区间内（Agent 会下单的）：31 次（17 家），120 个交易日相对 XBI 中位数 -0.0%，跑赢 48%，最大回撤中位数 -38.3%。
- research-ready 但高于限价（Agent 会等待的）：50 次，中位数 -17.0%，跑赢 32%。
- 同期基金新建仓：1496 次，中位数 -7.3%，跑赢 42%。
- 主检验（在区间内 vs 同期基金）p = 0.4406；次要（在区间内 vs 高于限价）p = 0.0802。
- 算不出限价的：79 次（缺股价、缺股数、缺增速、外币申报，或市值和股数对不上）。

- 第一次运行后补了两条数据检查（不改规则）：多类股公司没有封面总股数时改用当季加权平均股数；市值低于 500 万美元或市销率不在 0.05–200 倍之间的视为股价和股数对不上，剔除（BBLNF、IBIO）。

## 各组（120 个交易日；1 年）

| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 | 1 年中位数 | 1 年跑赢 |
|---|---:|---:|---:|---:|---:|---:|---:|
| research-ready / in range | 31 | 17 | -0.0% | 48% | -38.3% | -4.6% | 45% |
| research-ready / above range | 50 | 21 | -17.0% | 32% | -45.6% | -22.6% | 26% |
| watch / in range | 14 | 11 | -5.8% | 50% | -30.2% | +32.2% | 64% |
| watch / above range | 47 | 26 | -23.6% | 28% | -49.7% | -42.6% | 30% |
| 同期基金新建仓 | 1496 | 489 | -7.3% | 42% | -34.1% | -16.5% | 38% |

## 门槛有没有增量

research-ready 在区间内 vs 其他在区间内的公司：p = 0.2299。

| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 | 1 年中位数 |
|---|---:|---:|---:|---:|---:|---:|
| 其他公司（watch、reject、非 AI 医疗）在区间内 | 30 | 20 | -11.0% | 33% | -41.1% | -12.1% |
| 只用价格区间：筛到的全部公司在区间内 | 61 | 32 | -7.0% | 41% | -39.2% | -7.5% |
| 筛到的全部公司高于限价 | 118 | 44 | -17.1% | 35% | -46.4% | -26.7% |
| 最简单的基准：每个时点市销率最便宜的三分之一 | 37 | 22 | -7.6% | 35% | -39.2% | -7.5% |

## 两段时期（120 个交易日）

| 组 | 2019–2022 样本 | 中位数 | 跑赢 | 2023–2025 样本 | 中位数 | 跑赢 |
|---|---:|---:|---:|---:|---:|---:|
| research-ready / in range | 14 | +3.5% | 50% | 17 | -0.0% | 47% |
| research-ready / above range | 24 | -16.6% | 38% | 26 | -17.6% | 27% |
| watch / in range | 6 | +14.0% | 67% | 8 | -16.6% | 38% |
| watch / above range | 15 | -21.6% | 13% | 32 | -24.6% | 34% |
| 其他公司（watch、reject、非 AI 医疗）在区间内 | 15 | -1.3% | 40% | 15 | -20.3% | 27% |
| 只用价格区间：筛到的全部公司在区间内 | 29 | -1.3% | 45% | 32 | -17.2% | 38% |
| 筛到的全部公司高于限价 | 49 | -16.2% | 37% | 69 | -19.2% | 33% |
| 最简单的基准：每个时点市销率最便宜的三分之一 | 18 | -7.3% | 39% | 19 | -12.9% | 32% |
| same-window fund new positions | 786 | -8.8% | 42% | 710 | -5.9% | 43% |

## 新增时点（规则冻结后打分的全新检验）

已打分的新时点：1 个（2019-03-31）。

| 公式 | 在区间内 | 中位数 | 跑赢 | 高于限价 | 中位数 | 同期基金 | 中位数 | p（对基金） | p（对高于限价） |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 | 0 | — | — | 1 | +16.3% | 85 | -0.1% | — | — |
| v2 | 0 | — | — | 1 | +16.3% | 85 | -0.1% | — | — |

## 案例：最好和最差各 3 家（规则选出，不挑）

research-ready 且在限价以内的公司，按 120 个交易日超额排序，每家公司只取一次，取最好 3 家和最差 3 家。

### GLUE（2025-06-30，最好）

- 当时的 AI 原文：We combine our artificial intelligence or “AI” / machine learning or “ML” engines with multiple proprietary experimental tools to identify therapeutically relevant target proteins amenable to degradation by our MGDs.
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=unknown；multi_node_control=partial；counter_thesis=pass
- 限价：年化收入 340 百万美元（quarter x 4，2025-03-31），起始增速 +150.0%，基准倍数 7.96 倍，稀释 +11.6%/年，净负债 -83 百万美元；限价对应市值 3,490 百万美元，当时市值 277 百万美元（低于限价 -92.1%）
- 之后 120 个交易日相对 XBI +188.5%，持有期最大回撤 -29.7%；1 年 +331.1%。

### LNTH（2022-12-31，最好）

- 当时的 AI 原文：PYLARIFY AI is artificial intelligence medical device software developed to assist with the reading and quantification of PYLARIFY scans.
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=pass；multi_node_control=pass；counter_thesis=pass
- 限价：年化收入 957 百万美元（quarter x 4，2022-09-30），起始增速 +25.3%，基准倍数 7.81 倍，稀释 +1.6%/年，净负债 -91 百万美元；限价对应市值 7,308 百万美元，当时市值 3,508 百万美元（低于限价 -52.0%）
- 之后 120 个交易日相对 XBI +64.9%，持有期最大回撤 -15.7%；1 年 +17.2%。

### RDNT（2023-12-31，最好）

- 当时的 AI 原文：We have also established an Artificial Intelligence (AI) division, that develops and deploys AI suites to enhance radiologist interpretations of breast, lung and prostate images.
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=partial；multi_node_control=partial；counter_thesis=pass
- 限价：年化收入 1,608 百万美元（quarter x 4，2023-09-30），起始增速 +8.7%，基准倍数 8.45 倍，稀释 +11.8%/年，净负债 522 百万美元；限价对应市值 5,924 百万美元，当时市值 2,361 百万美元（低于限价 -60.2%）
- 之后 120 个交易日相对 XBI +63.6%，持有期最大回撤 -9.6%；1 年 +101.4%。

### DRIO（2025-06-30，最差）

- 当时的 AI 原文：AI and Data-Driven Personalization Our proprietary AI and machine learning algorithms deliver highly personalized health insights and interventions, ensuring relevance and efficacy for each user.
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=partial；multi_node_control=partial；counter_thesis=pass
- 限价：年化收入 27 百万美元（quarter x 4，2025-03-31），起始增速 +17.3%，基准倍数 7.96 倍，稀释 +25.0%/年，净负债 -9 百万美元；限价对应市值 66 百万美元，当时市值 29 百万美元（低于限价 -55.5%）
- 之后 120 个交易日相对 XBI -67.3%，持有期最大回撤 -57.1%；1 年 -142.8%。

### LNTH（2025-06-30，最差）

- 当时的 AI 原文：• aPROMISE, or PYLARIFY AI, is artificial intelligence medical device software that is designed to allow HCPs and researchers to perform standardized quantitative assessment of PSMA PET/CT images in prostate cancer, including those images obtained by using PYLARIFY.
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=pass；multi_node_control=partial；counter_thesis=pass
- 限价：年化收入 1,491 百万美元（quarter x 4，2025-03-31），起始增速 +0.8%，基准倍数 7.96 倍，稀释 +0.7%/年，净负债 -374 百万美元；限价对应市值 6,966 百万美元，当时市值 5,664 百万美元（低于限价 -18.7%）
- 之后 120 个交易日相对 XBI -65.6%，持有期最大回撤 -40.2%；1 年 -55.7%。

### CLOV（2022-06-30，最差）

- 当时的 AI 原文：The Clover Assistant platform synthesizes comprehensive, longitudinal sets of data directly available to us as a health plan, generates clinically-focused machine learning, artificial intelligence, and rules-based insights, and drives action by surfacing the most relevant, personalized information t
- 门槛：customer_dependency=pass；supply_chain_map=pass；earnings_validation=pass；chokepoint_evidence=partial；multi_node_control=partial；counter_thesis=pass
- 限价：年化收入 3,498 百万美元（quarter x 4，2022-03-31），起始增速 +118.8%，基准倍数 7.81 倍，稀释 +3.0%/年，净负债 -331 百万美元；限价对应市值 48,365 百万美元，当时市值 1,012 百万美元（低于限价 -97.9%）
- 之后 120 个交易日相对 XBI -64.6%，持有期最大回撤 -71.7%；1 年 -70.5%。


## 每一次（research-ready）

| 时点 | 公司 | 方法 | 年化收入（百万） | 起始增速 | 基准倍数 | 稀释 | 市值（百万） | 限价对应市值（百万） | 离限价 | 在区间 | 120 日超额 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 2019-03-31 | GH | scenario | 131 | +64.3% | 4.13 | +3.0% | 6,591 | 1,112 | +492.6% | 否 | +16.3% |
| 2019-06-30 | GH | scenario | 147 | +81.8% | 4.13 | +3.0% | 7,520 | 1,517 | +395.7% | 否 | -17.1% |
| 2019-06-30 | VCYT | scenario | 118 | +27.9% | 4.13 | +12.5% | 1,187 | 315 | +276.7% | 否 | -8.0% |
| 2020-06-30 | CSTL | scenario | 70 | +99.8% | 8.36 | +3.0% | 649 | 1,017 | -36.2% | 是 | +50.2% |
| 2020-06-30 | GH | scenario | 270 | +84.2% | 8.36 | +3.0% | 7,673 | 4,062 | +88.9% | 否 | +21.8% |
| 2020-06-30 | SDGR | no-shares | — | — | — | — | — | — | — | no-shares | -44.6% |
| 2020-06-30 | VCYT | scenario | 124 | +5.4% | 8.36 | +14.9% | 1,296 | 427 | +203.9% | 否 | +58.4% |
| 2021-06-30 | ABCL | scenario | 811 | +150.0% | 7.98 | +3.0% | 5,960 | 13,173 | -54.8% | 是 | -7.6% |
| 2021-06-30 | GH | scenario | 315 | +16.5% | 7.98 | +4.9% | 12,558 | 2,144 | +485.8% | 否 | -4.5% |
| 2021-06-30 | GRTS | no-price | — | — | — | — | — | — | — | no-price | — |
| 2021-06-30 | OM | scenario | 92 | +150.0% | 7.98 | +3.0% | 2,298 | 1,786 | +28.7% | 否 | +7.2% |
| 2021-06-30 | SDGR | scenario | 129 | +22.7% | 7.98 | +3.0% | 5,016 | 1,209 | +314.9% | 否 | -36.2% |
| 2021-06-30 | VCYT | scenario | 147 | -2.4% | 7.98 | +22.9% | 2,689 | 275 | +876.4% | 否 | +24.0% |
| 2021-12-31 | ABCL | scenario | 22 | -41.2% | 7.98 | +3.0% | 4,027 | 259 | +1451.9% | 否 | +6.1% |
| 2021-12-31 | CSTL | scenario | 94 | +20.8% | 7.98 | +25.0% | 1,085 | 307 | +253.7% | 否 | -17.0% |
| 2021-12-31 | GH | scenario | 379 | +27.1% | 7.98 | +4.5% | 10,168 | 2,793 | +264.1% | 否 | -22.3% |
| 2021-12-31 | GRTS | no-price | — | — | — | — | — | — | — | no-price | — |
| 2021-12-31 | LNTH | scenario | 408 | -2.3% | 7.98 | +25.0% | 1,956 | 524 | +273.2% | 否 | +159.3% |
| 2021-12-31 | OM | scenario | 105 | +91.3% | 7.98 | +3.0% | 2,171 | 1,869 | +16.1% | 否 | -32.1% |
| 2021-12-31 | SDGR | scenario | 119 | +15.7% | 7.98 | +3.0% | 2,465 | 1,026 | +140.4% | 否 | +15.3% |
| 2021-12-31 | VCYT | scenario | 241 | -2.4% | 7.98 | +25.0% | 2,927 | 348 | +742.1% | 否 | -17.2% |
| 2022-06-30 | ABCL | scenario | 1,266 | +56.1% | 7.81 | +3.0% | 3,030 | 14,817 | -79.5% | 是 | -8.3% |
| 2022-06-30 | ABSI | net cash | 3 | — | — | — | 308 | 250 | +23.1% | 否 | -34.6% |
| 2022-06-30 | AUGX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2022-06-30 | CLOV | scenario | 3,498 | +118.8% | 7.81 | +3.0% | 1,012 | 48,365 | -97.9% | 是 | -64.6% |
| 2022-06-30 | DRIO | scenario | 32 | +124.2% | 7.81 | +25.0% | 135 | 201 | -33.0% | 是 | -40.4% |
| 2022-06-30 | GH | scenario | 384 | +22.2% | 7.81 | +1.4% | 4,112 | 2,701 | +52.2% | 否 | -38.3% |
| 2022-06-30 | MRNA | scenario | 24,264 | +150.0% | 7.81 | +0.3% | 56,820 | 431,858 | -86.8% | 是 | +32.2% |
| 2022-06-30 | OM | scenario | 122 | +33.3% | 7.81 | +3.0% | 710 | 1,142 | -37.8% | 是 | +60.9% |
| 2022-06-30 | RLAY | net cash | 2 | — | — | — | 1,820 | 122 | +1391.5% | 否 | -26.0% |
| 2022-06-30 | RXRX | scenario | 21 | +108.2% | 7.81 | +3.0% | 1,370 | 790 | +73.4% | 否 | -16.2% |
| 2022-06-30 | SDGR | scenario | 195 | +27.6% | 7.81 | +3.0% | 1,869 | 1,696 | +10.2% | 否 | -38.4% |
| 2022-06-30 | VCYT | scenario | 271 | +84.7% | 7.81 | +21.7% | 1,422 | 1,549 | -8.2% | 是 | +21.4% |
| 2022-12-31 | ABCL | scenario | 406 | +60.9% | 7.81 | +3.0% | 2,898 | 5,140 | -43.6% | 是 | -34.8% |
| 2022-12-31 | AUGX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2022-12-31 | BTAI | no-price | — | — | — | — | — | — | — | no-price | — |
| 2022-12-31 | CLOV | scenario | 3,427 | +100.6% | 7.81 | +3.0% | 444 | 45,070 | -99.0% | 是 | -12.8% |
| 2022-12-31 | GH | scenario | 470 | +23.9% | 7.81 | +1.2% | 2,786 | 3,462 | -19.5% | 是 | +34.8% |
| 2022-12-31 | GRTS | no-price | — | — | — | — | — | — | — | no-price | — |
| 2022-12-31 | LNTH | scenario | 957 | +25.3% | 7.81 | +1.6% | 3,508 | 7,308 | -52.0% | 是 | +64.9% |
| 2022-12-31 | MRNA | scenario | 13,456 | -32.3% | 7.81 | +0.0% | 69,006 | 13,230 | +421.6% | 否 | -34.3% |
| 2022-12-31 | OM | scenario | 111 | +5.5% | 7.81 | +3.3% | 1,247 | 655 | +90.4% | 否 | -17.1% |
| 2022-12-31 | RXRX | scenario | 53 | +150.0% | 7.81 | +3.0% | 1,298 | 1,468 | -11.6% | 是 | -3.2% |
| 2022-12-31 | SDGR | scenario | 148 | +23.9% | 7.81 | +25.0% | 1,331 | 478 | +178.1% | 否 | +128.1% |
| 2022-12-31 | TALK | no-price | — | — | — | — | — | — | — | no-price | — |
| 2022-12-31 | VCYT | scenario | 302 | +25.2% | 7.81 | +4.1% | 1,703 | 2,110 | -19.3% | 是 | +10.2% |
| 2023-06-30 | AUGX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-06-30 | BBLNF | scenario | 1,244 | +16.8% | 8.45 | +3.0% | 2 | 8,102 | -100.0% | implausible | -102.0% |
| 2023-06-30 | BFLY | scenario | 62 | -0.6% | 8.45 | +3.0% | 466 | 345 | +35.0% | 否 | -58.6% |
| 2023-06-30 | GEHC | scenario | 18,828 | +8.4% | 8.45 | +3.0% | 36,938 | 103,017 | -64.1% | 是 | -6.4% |
| 2023-06-30 | GRTS | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-06-30 | KYMR | scenario | 38 | -35.7% | 8.45 | +4.7% | 1,272 | 195 | +553.1% | 否 | +5.2% |
| 2023-06-30 | LNTH | scenario | 1,203 | +44.0% | 8.45 | +0.6% | 5,734 | 14,040 | -59.2% | 是 | -31.2% |
| 2023-06-30 | MRNA | scenario | 7,448 | -50.0% | 8.45 | +0.0% | 46,317 | 6,191 | +648.2% | 否 | -27.2% |
| 2023-06-30 | OM | scenario | 134 | +9.6% | 8.45 | +3.6% | 1,077 | 830 | +29.7% | 否 | -74.4% |
| 2023-06-30 | OPRX | scenario | 52 | -50.0% | 8.45 | +0.0% | 245 | 50 | +393.3% | 否 | -1.8% |
| 2023-06-30 | RDNT | scenario | 1,562 | +8.7% | 8.45 | +5.5% | 1,903 | 7,592 | -74.9% | 是 | +9.0% |
| 2023-06-30 | RLAY | net cash | 1 | — | — | — | 1,527 | 164 | +832.2% | 否 | -17.1% |
| 2023-06-30 | RXRX | scenario | 49 | +127.5% | 8.45 | +3.0% | 1,257 | 1,385 | -9.2% | 是 | +31.2% |
| 2023-06-30 | SDGR | scenario | 259 | +31.2% | 8.45 | +3.0% | 3,568 | 2,458 | +45.1% | 否 | -30.6% |
| 2023-06-30 | TRXDW | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-06-30 | VCYT | scenario | 330 | +21.6% | 8.45 | +4.1% | 1,844 | 2,338 | -21.1% | 是 | +10.3% |
| 2023-12-31 | AUGX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-12-31 | BFLY | scenario | 62 | -21.4% | 8.45 | +25.0% | 223 | 58 | +286.4% | 否 | -15.0% |
| 2023-12-31 | BTAI | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-12-31 | GEHC | scenario | 19,288 | +5.4% | 8.45 | +3.0% | 35,199 | 99,632 | -64.7% | 是 | -0.0% |
| 2023-12-31 | HYPR | net cash | 9 | — | — | — | 80 | 86 | -6.9% | 是 | -32.5% |
| 2023-12-31 | IBIO | net cash | 0 | — | — | — | 2 | 5 | -59.6% | implausible | +48.2% |
| 2023-12-31 | LNTH | scenario | 1,280 | +33.7% | 8.45 | +0.0% | 4,246 | 13,137 | -67.7% | 是 | +26.5% |
| 2023-12-31 | MRNA | scenario | 7,324 | -45.6% | 8.45 | +0.0% | 37,919 | 5,987 | +533.4% | 否 | +19.0% |
| 2023-12-31 | RDNT | scenario | 1,608 | +8.7% | 8.45 | +11.8% | 2,361 | 5,924 | -60.2% | 是 | +63.6% |
| 2023-12-31 | RNLX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2023-12-31 | RXRX | scenario | 42 | -20.0% | 8.45 | +3.0% | 1,660 | 251 | +560.9% | 否 | -8.2% |
| 2023-12-31 | TRXDW | no-price | — | — | — | — | — | — | — | no-price | — |
| 2024-06-30 | AUGX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2024-06-30 | BIAF | net cash | 10 | — | — | — | 25 | 2 | +936.2% | 否 | -43.4% |
| 2024-06-30 | GLUE | net cash | 4 | — | — | — | 189 | 105 | +80.6% | 否 | +68.7% |
| 2024-06-30 | HYPR | net cash | 13 | — | — | — | 61 | 63 | -3.3% | 是 | +4.7% |
| 2024-06-30 | IBIO | net cash | 0 | — | — | — | 18 | 6 | +182.9% | 否 | +23.9% |
| 2024-06-30 | KYMR | scenario | 41 | +8.7% | 6.94 | +10.2% | 1,832 | 319 | +473.6% | 否 | +29.9% |
| 2024-06-30 | LNTH | scenario | 1,480 | +23.0% | 6.94 | +0.5% | 5,565 | 10,229 | -45.6% | 是 | +18.4% |
| 2024-06-30 | MRNA | scenario | 668 | -50.0% | 6.94 | +0.0% | 45,510 | 4,930 | +823.2% | 否 | -62.4% |
| 2024-06-30 | OM | scenario | 113 | -15.8% | 6.94 | +4.3% | 199 | 167 | +19.2% | 否 | -66.5% |
| 2024-06-30 | RXRX | scenario | 55 | +11.9% | 6.94 | +3.0% | 1,262 | 424 | +198.0% | 否 | -14.9% |
| 2024-06-30 | TRXDW | no-price | — | — | — | — | — | — | — | no-price | — |
| 2024-06-30 | VIR | scenario | 226 | -50.0% | 6.94 | +1.5% | 1,211 | 640 | +89.1% | 否 | -15.6% |
| 2025-06-30 | ABSI | net cash | 5 | — | — | — | 328 | 63 | +416.7% | 否 | -18.1% |
| 2025-06-30 | BDSX | scenario | 72 | +21.2% | 7.96 | +25.0% | 41 | 180 | -77.0% | 是 | -32.1% |
| 2025-06-30 | CBLL | scenario | 82 | +42.3% | 7.96 | +3.0% | 677 | 863 | -21.5% | 是 | -34.4% |
| 2025-06-30 | DRIO | scenario | 27 | +17.3% | 7.96 | +25.0% | 29 | 66 | -55.5% | 是 | -67.3% |
| 2025-06-30 | GLUE | scenario | 340 | +150.0% | 7.96 | +11.6% | 277 | 3,490 | -92.1% | 是 | +188.5% |
| 2025-06-30 | HYPR | net cash | 9 | — | — | — | 55 | 34 | +62.5% | 否 | +11.5% |
| 2025-06-30 | LNTH | scenario | 1,491 | +0.8% | 7.96 | +0.7% | 5,664 | 6,966 | -18.7% | 是 | -65.6% |
| 2025-06-30 | LTRN | net cash | — | — | — | — | 34 | 20 | +72.8% | 否 | -45.1% |
| 2025-06-30 | ME | no-price | — | — | — | — | — | — | — | no-price | — |
| 2025-06-30 | MRNA | scenario | 432 | -50.0% | 7.96 | +0.9% | 10,670 | 3,298 | +223.5% | 否 | -30.8% |
| 2025-06-30 | NRIX | scenario | 74 | -29.1% | 7.96 | +25.0% | 868 | 34 | +2470.2% | 否 | +9.6% |
| 2025-06-30 | OM | scenario | 119 | -12.8% | 7.96 | +25.0% | 340 | 106 | +219.9% | 否 | -130.8% |
| 2025-06-30 | RNLX | no-price | — | — | — | — | — | — | — | no-price | — |
| 2025-06-30 | RXRX | scenario | 59 | +6.9% | 7.96 | +3.0% | 852 | 548 | +55.4% | 否 | -65.6% |
| 2025-06-30 | SDGR | scenario | 238 | -4.2% | 7.96 | +1.7% | 1,470 | 1,064 | +38.1% | 否 | -62.9% |
| 2025-06-30 | VIR | net cash | 12 | — | — | — | 697 | 885 | -21.3% | 是 | -35.9% |

说明：限价公式和今天的单子相同，但 Damodaran 行业表用的是今天的（轻微前视）；门槛回测本身也有前视偏差。样本小，只看方向。
