# 组合对组合：13F 照抄组合 vs Agent 组合

生成时间：2026-12-31T01:28:24+00:00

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

期间 2019-07-01 至 2026-12-29。XBI 年化 +7.9%。

| 组合 | 年化收益 | 相对 XBI 年化 | 最大回撤 | 累计 | 利润集中度（前 10% 股票占正贡献） | 13F 市值覆盖 |
|---|---:|---:|---:|---:|---:|---:|
| TCG Crossover Management | +32.1% | +19.8% | -60.5% | +285.4% | 65% | 71% |
| Vestal Point Capital | +22.2% | +1.8% | -29.9% | +78.0% | 71% | 77% |
| Fairmount Funds Management | +15.7% | +8.5% | -60.9% | +172.7% | 64% | 64% |
| Adage Capital | +14.4% | +6.5% | -35.2% | +175.0% | 81% | 87% |
| Viking Global Investors | +12.9% | +5.0% | -44.2% | +148.6% | 66% | 90% |
| Avoro Capital | +10.4% | +2.5% | -45.5% | +110.2% | 90% | 57% |
| Baker Bros. Advisors | +9.3% | +1.4% | -62.5% | +94.9% | 92% | 67% |
| Deerfield Management | +7.6% | -0.3% | -61.0% | +73.5% | 98% | 51% |
| RTW Investments | +7.0% | -0.9% | -60.7% | +65.7% | 83% | 75% |
| **Agent 门槛 + 价格区间组合** | +5.5% | -2.4% | -85.4% | +49.1% | 63% | — |
| Rock Springs Capital | +5.1% | -2.9% | -50.2% | +44.7% | 78% | 75% |
| **26 家专业基金等权** | +4.9% | -3.1% | -64.5% | +43.1% | — | — |
| Commodore Capital | +4.2% | +4.7% | -62.3% | +27.0% | 75% | 66% |
| Boxer Capital | +3.4% | -4.6% | -75.9% | +28.0% | 82% | 50% |
| Casdin Capital | +3.0% | -4.9% | -78.0% | +24.6% | 86% | 59% |
| OrbiMed Advisors | +2.7% | -5.2% | -55.0% | +22.4% | 74% | 69% |
| **五家顶级基金等权** | +1.3% | -6.7% | -71.5% | +10.5% | — | — |
| Great Point Partners | +1.3% | -6.6% | -78.9% | +9.9% | 72% | 66% |
| Perceptive Advisors | -0.5% | -8.4% | -78.9% | -3.9% | 83% | 50% |
| Redmile Group | -1.8% | -9.7% | -79.1% | -12.5% | 82% | 64% |
| Logos Global Management | -2.5% | -9.6% | -83.4% | -15.8% | 81% | 71% |
| Samsara BioCapital | -3.4% | -11.3% | -86.7% | -22.6% | 80% | 48% |
| RA Capital Management | -7.3% | -15.2% | -76.9% | -43.3% | 93% | 68% |
| EcoR1 Capital | -7.5% | -15.4% | -85.0% | -44.3% | 88% | 62% |
| Cormorant Asset Management | -7.9% | -15.8% | -83.2% | -46.0% | 77% | 58% |
| Vivo Capital | -8.9% | -16.8% | -85.0% | -50.3% | 78% | 52% |
| Octagon Capital | -10.6% | -10.1% | -78.3% | -48.3% | 87% | 64% |
| Darwin Global Management | -11.8% | -11.2% | -75.3% | -52.0% | 88% | 78% |
| Ally Bridge Group | -17.1% | -16.5% | -72.9% | -66.6% | 74% | 67% |

## 逐年

| 组合 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Agent 门槛 + 价格区间组合 | +7.8% | +94.9% | -27.0% | -31.3% | -50.9% | +96.7% | -7.9% | +58.9% |
| 26 家专业基金等权 | +8.4% | +43.9% | -27.5% | -25.7% | +4.6% | +1.4% | +52.5% | +5.3% |
| 五家顶级基金等权 | +15.3% | +36.6% | -35.8% | -30.0% | +9.7% | -3.5% | +42.8% | +3.4% |
| XBI | +7.8% | +48.3% | -20.4% | -25.9% | +7.6% | +1.0% | +35.9% | +27.0% |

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

去掉贡献最大的一只（HNGE）后：年化 +1.5%，相对 XBI -6.4%，最大回撤 -85.4%。早期每个时点只有 0–1 家符合条件，组合等于押单只股票，结果很大程度上取决于运气；新增的季度时点打分完成后持仓会更分散。

说明：Agent 组合用的是门槛回测已打分的时点（2019-03-31、2019-06-30、2019-09-30、2019-12-31、2020-03-31、2020-06-30、2020-09-30、2020-12-31、2021-03-31、2021-06-30、2021-09-30、2021-12-31、2022-03-31、2022-06-30、2022-09-30、2022-12-31、2023-03-31、2023-06-30、2023-09-30、2023-12-31、2024-03-31、2024-06-30、2024-09-30、2024-12-31、2025-03-31、2025-06-30、2025-09-30、2025-12-31），每个时点等权买入当时 research-ready 且在限价以内的公司；门槛回测有前视偏差，Agent 一行偏乐观。13F 照抄组合只含查得到股价的持仓，看不到私募、期权和做空。
