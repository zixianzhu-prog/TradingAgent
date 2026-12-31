# 专业基金实际持有期：持有多久、赚还是赔

生成时间：2026-12-31T01:24:23+00:00

Method (pre-registered 2026-12-16, before reading the results; see docs/agent-memory.md):
- A holding: the same fund and issuer (first 6 characters of the CUSIP) in consecutive 13F filings (at most about a
  quarter apart), starting with a new position (at least 0.5% of the 13F book, the new-position rule) and ending at the
  last quarter it is still held. Exit is visible when the first 13F without it is filed. Still held in the latest 13F:
  open, marked at the latest close.
- Fund's estimated return: close at the end of the entry quarter to close at the end of the last quarter held (trades
  inside a quarter are invisible). Follower's return: first close after the entry 13F is public to first close after the
  exit 13F is public (what an outsider could copy). Both against XBI over the same dates.
- Per fund: holdings, median quarters held, share that made money (return above 0), share that beat XBI, median excess,
  and an estimated gain or loss in dollars (the 13F value at entry times the fund's estimated return; adds and trims are
  ignored). Entries in 2018-2022 and from 2023 apart. Descriptive only; the benchmark's qualification rule is unchanged.

## 结论

- 3989 段持有（已退出 3306、仍持有 683），有股价 2669 段。持有季度中位数 3。
- 基金估计收益（季度末到季度末）：赚钱的 43%，跑赢 XBI 的 36%，收益中位数 -6.9%，超额中位数 -15.6%。按建仓时持仓市值估算合计盈亏 +15,550 百万美元（赚 +94,193、赔 -78,643）。
- 跟随者（13F 公开后买、退出 13F 公开后卖）：2669 段，超额中位数 -13.4%，跑赢 37%。
- 与预注册的差异：预注册把卖出价定在最后一个还持有的季度末，结果只持有一个季度的都恰好是 0（占已退出的约 27%），所以改为把卖出价定在卖出那个季度的季度末（和买入一样，都按交易发生那个季度的季度末计）；预注册版本仍保存在 fundReturnPrereg。另外，部分基金在 2023 年前已用美元申报（如 Casdin 2019 年中），单位按组合总额判断。
- 局限：13F 只看到季度末持仓，季度内的买卖、加减仓都看不到；查不到股价的多是后来退市或被收购的公司（幸存者偏差）。

## 两段时期

| 建仓时期 | 持有段数 | 持有季度中位数 | 赚钱 | 跑赢 XBI | 超额中位数 | 跟随者超额中位数 | 估算盈亏（百万美元） |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2018–2022 | 2233 | 4 | 39% | 38% | -14.4% | -13.6% | +4,048 |
| 2023 起 | 1756 | 2.0 | 46% | 35% | -16.7% | -12.9% | +11,502 |

## 按持有时长（已退出的）

| 持有时长 | 段数 | 赚钱 | 跑赢 XBI | 超额中位数 | 估算盈亏（百万美元） |
|---|---:|---:|---:|---:|---:|
| 1 个季度 | 909 | 46% | 38% | -6.4% | +378 |
| 2–3 个季度 | 1010 | 40% | 34% | -17.0% | +6,576 |
| 4–7 个季度 | 752 | 42% | 35% | -22.7% | +8,440 |
| 8 个季度以上 | 635 | 36% | 38% | -31.4% | +1,139 |

说明：持有越久，超额中位数越差：一个可能的原因是亏损的仓位拿着不卖，赚钱的仓位更早兑现或被收购。持有时长是事后才知道的，不能用来事先挑股票。
去掉 Viking（偏综合型、规模大）后，估算盈亏合计 -1,443 百万美元。

## 每家基金

| 基金 | 持有段数 | 仍持有 | 持有季度中位数 | 赚钱 | 跑赢 XBI | 超额中位数 | 跟随者超额中位数 | 估算盈亏（百万美元） |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Viking Global Investors | 360 | 51 | 2.0 | 59% | 50% | +0.4% | +0.9% | +16,993 |
| Adage Capital | 8 | 6 | 11.5 | 100% | 83% | +37.1% | +40.4% | +2,515 |
| Baker Bros. Advisors | 10 | 6 | 10.0 | 75% | 62% | +84.4% | +55.2% | +1,441 |
| TCG Crossover Management | 89 | 41 | 4 | 59% | 50% | +0.5% | -4.5% | +1,031 |
| Avoro Capital | 90 | 15 | 4.0 | 43% | 28% | -26.4% | -23.3% | +1,026 |
| Fairmount Funds Management | 57 | 11 | 4 | 61% | 56% | +9.0% | +3.9% | +780 |
| Commodore Capital | 123 | 26 | 3 | 41% | 36% | -23.9% | -11.7% | +709 |
| Deerfield Management | 198 | 32 | 4.5 | 50% | 35% | -19.4% | -14.8% | +524 |
| Vestal Point Capital | 124 | 24 | 2.0 | 57% | 46% | -3.6% | -2.9% | +499 |
| Great Point Partners | 308 | 39 | 2.0 | 35% | 33% | -18.0% | -12.6% | +366 |
| Logos Global Management | 362 | 39 | 2.0 | 45% | 39% | -8.7% | -9.5% | +159 |
| Perceptive Advisors | 157 | 30 | 4 | 40% | 32% | -21.8% | -17.9% | +144 |
| Octagon Capital | 135 | 24 | 3 | 38% | 36% | -21.1% | -24.8% | +114 |
| Darwin Global Management | 59 | 5 | 1 | 23% | 26% | -12.6% | -6.0% | +86 |
| Samsara BioCapital | 102 | 23 | 7.0 | 30% | 28% | -52.1% | -49.5% | -151 |
| Rock Springs Capital | 71 | 20 | 6 | 48% | 37% | -17.9% | -12.9% | -326 |
| Casdin Capital | 106 | 27 | 5.0 | 29% | 20% | -27.1% | -20.2% | -338 |
| RTW Investments | 151 | 31 | 5 | 37% | 34% | -29.7% | -27.6% | -380 |
| Vivo Capital | 178 | 38 | 5.0 | 41% | 30% | -23.5% | -27.0% | -477 |
| EcoR1 Capital | 204 | 21 | 3.0 | 36% | 32% | -18.2% | -18.9% | -577 |
| Boxer Capital | 148 | 0 | 5.0 | 35% | 31% | -27.3% | -27.9% | -593 |
| Cormorant Asset Management | 224 | 44 | 4.0 | 36% | 36% | -23.5% | -18.0% | -651 |
| Redmile Group | 175 | 28 | 4 | 41% | 37% | -10.4% | -11.1% | -733 |
| OrbiMed Advisors | 162 | 45 | 5.0 | 45% | 34% | -18.5% | -9.2% | -1,236 |
| RA Capital Management | 199 | 43 | 4 | 29% | 24% | -32.8% | -32.2% | -2,528 |
| Ally Bridge Group | 189 | 14 | 2 | 38% | 34% | -18.4% | -19.9% | -2,846 |

## 我们的 research-ready 公司：基金现在的持有

| 公司 | 基金 | 建仓季度 | 已持有季度 | 建仓以来（基金估计） | 相对 XBI |
|---|---|---|---:|---:|---:|
| CAI | OrbiMed Advisors | 2025-06-30 | 6 | -37.8% | -125.2% |
| CAI | Rock Springs Capital | 2025-06-30 | 6 | -37.8% | -125.2% |
| CBLL | Redmile Group | 2024-12-31 | 8 | +21.0% | -51.6% |
| FRNM | RA Capital Management | 2026-09-30 | 1 | -34.9% | -33.0% |
| FRNM | Perceptive Advisors | 2026-09-30 | 1 | -34.9% | -33.0% |
| FRNM | Cormorant Asset Management | 2026-09-30 | 1 | -34.9% | -33.0% |
| FRNM | Rock Springs Capital | 2026-09-30 | 1 | -34.9% | -33.0% |
| GLUE | Casdin Capital | 2021-06-30 | 22 | -59.0% | -74.0% |
| GLUE | TCG Crossover Management | 2025-12-31 | 4 | -40.6% | -67.6% |
| GRAL | Casdin Capital | 2026-03-31 | 3 | +66.0% | +44.8% |
| TEM | Deerfield Management | 2026-09-30 | 1 | -20.8% | -18.9% |
| TEM | Casdin Capital | 2026-09-30 | 1 | -20.8% | -18.9% |
