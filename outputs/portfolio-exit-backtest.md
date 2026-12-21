# Agent 组合：加上卖出纪律

生成时间：2026-12-21T03:55:23+00:00

At the first close after each fully graded gate date, research-ready companies within the v1 limit get min(1/n, 20%)
each and the rest sits in XBI (all XBI when none qualify), held to the next graded date.
  P0 equal weight, held (the earlier agent portfolio); P1 the 20% cap; P2 = P1 + sell after the close is above the limit
  for 5 trading days in a row; P3 = P2 + sell at the next close after a new 10-K/10-Q shows under 12 months of cash or
  falling revenue. A sold position moves to XBI until the next rebalance.
Compared with the 13F clone portfolios (fund_13f_clone), description only.

已完整打分的时点：23 个。

| 版本 | 年化 | 相对 XBI | 最大回撤 | 2019-07 至 2024-03 相对 XBI | 2024-04 以后相对 XBI |
|---|---:|---:|---:|---:|---:|
| P0 equal weight, held | +2.8% | -5.1% | -85.4% | -16.3% | +23.6% |
| P1 20% cap | -2.2% | -10.2% | -85.7% | -19.6% | +13.8% |
| P2 cap + sell above the limit | +6.9% | -1.1% | -78.9% | -12.6% | +28.2% |
| P3 cap + both sell rules | +11.2% | +3.2% | -68.4% | -3.0% | +17.6% |

## 和照抄基金 13F 的组合放在一起（按相对 XBI 年化排序，起点不同，只作描述）

| 排名 | 组合 | 年化 | 相对 XBI | 最大回撤 |
|---:|---|---:|---:|---:|
| 1 | TCG Crossover Management | +32.8% | +20.2% | -60.5% |
| 2 | Fairmount Funds Management | +16.2% | +8.9% | -60.9% |
| 3 | Adage Capital | +13.7% | +5.6% | -35.2% |
| 4 | Viking Global Investors | +12.5% | +4.4% | -44.2% |
| 5 | Commodore Capital | +3.0% | +3.5% | -62.2% |
| 6 | P3 cap + both sell rules | +11.2% | +3.2% | -68.4% |
| 7 | Avoro Capital | +10.5% | +2.5% | -45.5% |
| 8 | Vestal Point Capital | +23.4% | +2.2% | -29.9% |
| 9 | Baker Bros. Advisors | +9.8% | +1.7% | -62.5% |
| 10 | Deerfield Management | +7.6% | -0.4% | -61.0% |
| 11 | P2 cap + sell above the limit | +6.9% | -1.1% | -78.9% |
| 12 | RTW Investments | +6.9% | -1.2% | -60.7% |
| 13 | Rock Springs Capital | +5.2% | -2.9% | -50.0% |
| 14 | 26 家专业基金等权 | +5.0% | -3.2% | -64.5% |
| 15 | Boxer Capital | +3.3% | -4.8% | -76.1% |
| 16 | P0 equal weight, held | +2.8% | -5.1% | -85.4% |
| 17 | Great Point Partners | +2.8% | -5.3% | -78.8% |
| 18 | OrbiMed Advisors | +2.7% | -5.3% | -55.1% |
| 19 | Casdin Capital | +2.2% | -5.9% | -78.0% |
| 20 | 五家顶级基金等权 | +1.3% | -6.9% | -71.4% |
| 21 | Perceptive Advisors | -0.5% | -8.6% | -78.9% |
| 22 | Redmile Group | -1.1% | -9.2% | -79.2% |
| 23 | Logos Global Management | -2.3% | -9.5% | -83.4% |
| 24 | P1 20% cap | -2.2% | -10.2% | -85.7% |
| 25 | Octagon Capital | -10.8% | -10.4% | -78.3% |
| 26 | Samsara BioCapital | -3.0% | -11.1% | -86.7% |
| 27 | Darwin Global Management | -11.7% | -11.3% | -75.3% |
| 28 | RA Capital Management | -7.3% | -15.4% | -77.0% |
| 29 | EcoR1 Capital | -7.4% | -15.4% | -85.0% |
| 30 | Ally Bridge Group | -16.4% | -16.0% | -72.9% |
| 31 | Cormorant Asset Management | -8.4% | -16.5% | -83.2% |
| 32 | Vivo Capital | -8.6% | -16.7% | -85.4% |
