# 卖出纪律回放

生成时间：2026-12-20T23:59:30+00:00

Every research-ready pick within the v1 limit in the gate backtest is held for up to 120 trading days from the first close
after its date. After a sale the money sits in XBI, so the excess is the excess up to the sale.
  H1 (existing rule): sell after the close is above the limit for 5 trading days in a row (limit price = entry close x
     limit equity / market value), as a ticket that turns to "wait" is held at most 5 suggestion days.
  H2 (risk sale): sell at the next close after a new 10-K/10-Q (XBRL filed date) shows cash runway under 12 months or
     falling revenue, the distress_watch definitions (the going-concern text is not checked here).
  H3: H1 and H2 together. Main test: H3 vs buy-and-hold, paired sign-flip permutation; old dates and the six 2024-2025
  dates reported apart.

| 时点 | 买入持有 | H1 高于限价 5 日卖出 | H2 濒危卖出 | H3 两者 | p（H3 vs 持有） | p（H2 vs 持有） |
|---|---:|---:|---:|---:|---:|---:|
| old dates | -4.8%（44） | -0.5%（44） | -4.8%（44） | +3.5%（44） | 0.009 | 0.104 |
| 2024-2025 six dates | +24.1%（4） | +31.9%（4） | +53.1%（4） | +53.1%（4） | 0.506 | 1.000 |
| all | -3.8%（48） | +3.1%（48） | -2.1%（48） | +6.4%（48） | 0.004 | 0.046 |

## 每次选股

| 时点 | 公司 | 买入持有 | H3 | H3 卖出原因 | 持有天数 |
|---|---|---:|---:|---|---:|
| 2020-06-30 | CSTL | +50.2% | +50.2% | held | 120 |
| 2021-06-30 | ABCL | -7.6% | -18.0% | risk | 93 |
| 2022-03-31 | LNTH | +34.9% | +45.4% | above limit | 41 |
| 2022-06-30 | ABCL | -8.3% | -8.3% | held | 120 |
| 2022-06-30 | CLOV | -64.6% | -64.6% | held | 120 |
| 2022-06-30 | DRIO | -40.4% | -40.4% | held | 120 |
| 2022-06-30 | MRNA | +32.2% | +1.2% | risk | 88 |
| 2022-06-30 | OM | +60.9% | +14.2% | risk | 22 |
| 2022-06-30 | VCYT | +21.4% | +11.7% | above limit | 5 |
| 2022-09-30 | HTGMQ | -45.2% | -25.2% | risk | 29 |
| 2022-09-30 | LNTH | +14.3% | +14.3% | held | 120 |
| 2022-09-30 | VCYT | +34.5% | +38.6% | above limit | 27 |
| 2022-12-31 | ABCL | -34.8% | -10.0% | risk | 34 |
| 2022-12-31 | CLOV | -12.8% | -10.6% | risk | 88 |
| 2022-12-31 | GH | +34.8% | +29.8% | above limit | 114 |
| 2022-12-31 | LNTH | +64.9% | +64.9% | held | 120 |
| 2022-12-31 | RXRX | -3.2% | +6.6% | above limit | 24 |
| 2022-12-31 | VCYT | +10.2% | +10.2% | held | 120 |
| 2023-03-31 | BBLNF | -93.3% | -88.4% | risk | 27 |
| 2023-03-31 | BFLY | -31.2% | +50.5% | above limit | 5 |
| 2023-03-31 | HTGMQ | -82.6% | -15.1% | risk | 28 |
| 2023-03-31 | MRAI | -75.7% | -43.7% | risk | 27 |
| 2023-03-31 | RXRX | +18.3% | +86.8% | above limit | 72 |
| 2023-06-30 | GEHC | -6.4% | -6.4% | held | 120 |
| 2023-06-30 | LNTH | -31.2% | -31.2% | held | 120 |
| 2023-06-30 | RDNT | +9.0% | +9.0% | held | 120 |
| 2023-06-30 | RXRX | +31.2% | +81.5% | above limit | 10 |
| 2023-06-30 | VCYT | +10.3% | +10.3% | held | 120 |
| 2023-09-30 | BFLY | -38.3% | -7.5% | risk | 26 |
| 2023-09-30 | GEHC | -0.9% | -0.9% | held | 120 |
| 2023-09-30 | OM | -111.0% | -99.7% | risk | 98 |
| 2023-09-30 | VCYT | -35.6% | -35.6% | held | 120 |
| 2023-12-31 | GEHC | -0.0% | +5.8% | risk | 83 |
| 2023-12-31 | HYPR | -32.5% | -32.5% | held | 120 |
| 2023-12-31 | LNTH | +26.5% | +26.5% | held | 120 |
| 2023-12-31 | RDNT | +63.6% | +63.6% | held | 120 |
| 2024-03-31 | HYPR | -4.4% | +11.3% | above limit | 77 |
| 2024-03-31 | LNTH | +74.7% | +74.7% | held | 120 |
| 2024-03-31 | OM | -80.9% | +53.7% | risk | 29 |
| 2024-03-31 | VCYT | +52.5% | +52.5% | held | 120 |
| 2024-06-30 | HYPR | +4.7% | +6.3% | above limit | 5 |
| 2024-06-30 | LNTH | +18.4% | +18.4% | held | 120 |
| 2025-06-30 | BDSX | -32.1% | +36.9% | risk | 27 |
| 2025-06-30 | CBLL | -34.4% | -34.4% | held | 120 |
| 2025-06-30 | DRIO | -67.3% | -44.4% | risk | 30 |
| 2025-06-30 | GLUE | +188.5% | +188.5% | held | 120 |
| 2025-06-30 | LNTH | -65.6% | -33.6% | risk | 26 |
| 2025-06-30 | VIR | -35.9% | -17.6% | risk | 26 |
