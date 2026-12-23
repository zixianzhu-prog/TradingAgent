# 组合对组合：13F 照抄组合 vs Agent 组合

生成时间：2026-12-23T20:39:05+00:00

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- 13F clone: at the first close after each 13F is public, rebalance to the 13F's value weights (holdings with a price
  only, re-normalized; the covered share of 13F value is recorded) and hold until the next 13F is public. A stock that
  stops trading is held at its last close until the next rebalance. Composites: all 26 funds equal-weighted, and the
  five top funds equal-weighted.
- Agent: at each graded gate-backtest date, equal weights in the research-ready companies whose price was within the
  limit (v1, scripts/gate_price_backtest.py), bought at the first close after the date and held to the next date; with
  none, the portfolio holds XBI.
- From 2019-06-30 to the latest close. Annualized return, annualized excess over XBI, maximum drawdown, calendar-year
  returns, and profit concentration (the share of all positive contributions that came from the top 10% of stocks).
Descriptive only. Until the new quarterly gate dates are graded, the agent portfolio uses the graded dates.

## 总表

期间 2019-07-01 至 2026-12-14。XBI 年化 +8.1%。

| 组合 | 年化收益 | 相对 XBI 年化 | 最大回撤 | 累计 | 利润集中度（前 10% 股票占正贡献） | 13F 市值覆盖 |
|---|---:|---:|---:|---:|---:|---:|
| TCG Crossover Management | +32.8% | +20.2% | -60.5% | +291.6% | 64% | 71% |
| Vestal Point Capital | +23.4% | +2.2% | -29.9% | +81.2% | 70% | 77% |
| Fairmount Funds Management | +16.2% | +8.9% | -60.9% | +179.4% | 62% | 64% |
| Adage Capital | +13.7% | +5.6% | -35.2% | +160.4% | 81% | 87% |
| Viking Global Investors | +12.5% | +4.4% | -44.2% | +140.2% | 67% | 90% |
| Avoro Capital | +10.5% | +2.5% | -45.5% | +110.9% | 90% | 57% |
| Baker Bros. Advisors | +9.8% | +1.7% | -62.5% | +100.4% | 92% | 67% |
| Deerfield Management | +7.6% | -0.4% | -61.0% | +72.8% | 98% | 51% |
| RTW Investments | +6.9% | -1.2% | -60.7% | +64.1% | 83% | 75% |
| Rock Springs Capital | +5.2% | -2.9% | -50.0% | +45.5% | 78% | 75% |
| **26 家专业基金等权** | +5.1% | -3.1% | -64.5% | +44.8% | — | — |
| **Agent 门槛 + 价格区间组合** | +4.9% | -3.1% | -85.4% | +43.1% | 61% | — |
| Great Point Partners | +4.3% | -3.8% | -78.8% | +36.7% | 73% | 66% |
| Boxer Capital | +3.3% | -4.8% | -76.1% | +27.2% | 82% | 50% |
| OrbiMed Advisors | +3.1% | -5.0% | -55.0% | +25.5% | 75% | 68% |
| Commodore Capital | +3.0% | +3.5% | -62.2% | +19.0% | 72% | 66% |
| Casdin Capital | +2.2% | -5.9% | -78.0% | +17.4% | 88% | 59% |
| **五家顶级基金等权** | +1.4% | -6.8% | -71.4% | +10.9% | — | — |
| Perceptive Advisors | -0.5% | -8.6% | -78.9% | -3.8% | 84% | 50% |
| Redmile Group | -1.1% | -9.2% | -79.2% | -8.2% | 82% | 64% |
| Logos Global Management | -2.2% | -9.5% | -83.4% | -14.3% | 81% | 71% |
| Samsara BioCapital | -3.0% | -11.1% | -86.7% | -20.4% | 80% | 48% |
| RA Capital Management | -7.3% | -15.4% | -77.0% | -43.4% | 93% | 68% |
| EcoR1 Capital | -7.4% | -15.5% | -85.0% | -43.8% | 88% | 62% |
| Cormorant Asset Management | -7.9% | -16.0% | -83.2% | -45.9% | 79% | 58% |
| Vivo Capital | -8.6% | -16.7% | -85.4% | -49.0% | 77% | 52% |
| Octagon Capital | -10.8% | -10.4% | -78.3% | -48.5% | 86% | 64% |
| Darwin Global Management | -11.7% | -11.3% | -75.3% | -51.6% | 88% | 78% |
| Ally Bridge Group | -16.4% | -16.0% | -72.9% | -64.7% | 73% | 67% |

## 逐年

| 组合 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 26 家专业基金等权 | +8.4% | +43.9% | -27.5% | -25.7% | +4.5% | +1.3% | +53.0% | +6.2% |
| Agent 门槛 + 价格区间组合 | +7.8% | +94.9% | -27.0% | -31.3% | -50.9% | +96.7% | -7.9% | +52.5% |
| 五家顶级基金等权 | +15.3% | +36.6% | -35.8% | -30.0% | +9.7% | -3.6% | +42.7% | +3.8% |
| XBI | +7.8% | +48.3% | -20.4% | -25.9% | +7.6% | +1.0% | +35.9% | +28.0% |

## Agent 组合的持仓和稳健性

| 调仓日 | 持仓（没有符合的就持有 XBI） |
|---|---|
| 2019-07-01 | XBI |
| 2019-10-01 | XBI |
| 2020-01-02 | XBI |
| 2020-04-01 | XBI |
| 2020-07-01 | CSTL |
| 2020-10-01 | XBI |
| 2021-01-04 | XBI |
| 2021-04-01 | XBI |
| 2021-07-01 | ABCL |
| 2021-10-01 | XBI |
| 2022-01-03 | XBI |
| 2022-04-01 | LNTH |
| 2022-07-01 | ABCL、CLOV、DRIO、MRNA、OM、VCYT |
| 2022-10-03 | HTGMQ、LNTH、VCYT |
| 2023-01-03 | ABCL、CLOV、GH、LNTH、RXRX、VCYT |
| 2023-04-03 | BBLNF、BFLY、HTGMQ、MRAI、RXRX |
| 2023-07-03 | GEHC、LNTH、RDNT、RXRX、VCYT |
| 2023-10-02 | BFLY、GEHC、OM、VCYT |
| 2024-01-02 | GEHC、HYPR、LNTH、RDNT |
| 2024-04-01 | HYPR、LNTH、OM、VCYT |
| 2024-07-01 | HYPR、LNTH |
| 2024-10-01 | LNTH、OM、RDNT、SDGR |
| 2025-01-02 | LNTH、OM |
| 2025-04-01 | BDSX、CBLL、IQV、LNTH |
| 2025-07-01 | BDSX、CBLL、DRIO、GLUE、LNTH、VIR |
| 2025-10-01 | BDSX、CAI、CBLL、GLUE、HNGE、IQV、LNTH、OPRX、RXRX |
| 2026-01-02 | BDSX、HNGE、LNTH、OM |

去掉贡献最大的一只（CSTL）后：年化 +1.2%，相对 XBI -6.9%，最大回撤 -85.4%。早期每个时点只有 0–1 家符合条件，组合等于押单只股票，结果很大程度上取决于运气；新增的季度时点打分完成后持仓会更分散。

说明：Agent 组合用的是门槛回测已打分的时点（2019-03-31、2019-06-30、2019-09-30、2019-12-31、2020-03-31、2020-06-30、2020-09-30、2020-12-31、2021-03-31、2021-06-30、2021-09-30、2021-12-31、2022-03-31、2022-06-30、2022-09-30、2022-12-31、2023-03-31、2023-06-30、2023-09-30、2023-12-31、2024-03-31、2024-06-30、2024-09-30、2024-12-31、2025-03-31、2025-06-30、2025-09-30、2025-12-31），每个时点等权买入当时 research-ready 且在限价以内的公司；门槛回测有前视偏差，Agent 一行偏乐观。13F 照抄组合只含查得到股价的持仓，看不到私募、期权和做空。
