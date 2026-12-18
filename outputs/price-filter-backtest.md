# 买入层过滤回测（濒危、下跌中、高风险离任）

生成时间：2026-12-18T17:30:38+00:00

Every company screened on every gate-backtest date (graded or not) gets the historical limit from gate_price_backtest.
Those within the limit then pass three filters; any one turns "within the limit" into "review", not a buy:
  A. distress: a 10-K/10-Q filed in the 12 months before the date with a sentence holding both "substantial doubt" and
     "going concern" (SEC full-text search, then the sentence checked in the document); or cash and short-term investments
     cover less than 12 months of the latest operating cash outflow; or revenue falling (lower of quarter and fiscal-year
     growth below 0); or a market value under 30% of the limit.
  B. falling: the close under its 200-day average and 126-trading-day return at least 30 points behind XBI.
  C. high-risk departure: a CEO/CFO/president departure scored 3 or more (departure backtest) in the 180 days before.
Tests: filtered in-range vs same-window fund new positions (all dates; ledger), the six dates not graded yet as a clean
test, kept vs filtered out, and research-ready within the limit after the filters.

覆盖：716 家次，算出限价 507，在区间内 168（其中持续经营检查没查到的 0）。

主检验（过滤后 vs 同期基金）p = 0.798；干净检验 p = 0.167；过滤后 vs 被过滤 p = 0.880。

## 全部 28 个时点（120 个交易日，相对 XBI）

| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 |
|---|---:|---:|---:|---:|---:|
| kept (in range, no flag) | 67 | 24 | -7.6% | 40% | -38.5% |
| filtered out | 101 | 39 | -7.0% | 46% | -42.5% |
| all in range | 168 | 45 | -7.5% | 44% | -39.4% |
| above the limit | 339 | 51 | -15.5% | 37% | -45.1% |
| research-ready, kept | 20 | 8 | +7.4% | 55% | -36.2% |
| research-ready, filtered out | 24 | 19 | -31.6% | 33% | -44.1% |
| same-window fund new positions | 2173 | 595 | -9.0% | 40% | -35.8% |

## 干净检验：六个未打分时点（2024–2025）

| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 |
|---|---:|---:|---:|---:|---:|
| kept (in range, no flag) | 24 | 15 | -23.5% | 38% | -36.8% |
| filtered out | 36 | 22 | +5.8% | 53% | -48.2% |
| all in range | 60 | 30 | -6.0% | 47% | -41.9% |
| above the limit | 117 | 37 | -21.6% | 34% | -47.4% |
| same-window fund new positions | 845 | 355 | -9.5% | 40% | -30.6% |

## 每条过滤拦下的（可重叠）

| 组 | 样本 | 公司数 | 120 日中位数 | 跑赢 | 回撤中位数 |
|---|---:|---:|---:|---:|---:|
| going concern | 20 | 11 | -53.4% | 15% | -66.5% |
| runway < 12 months | 18 | 9 | -36.2% | 28% | -50.1% |
| revenue falling | 29 | 12 | -45.2% | 28% | -51.6% |
| far below limit | 36 | 19 | +4.0% | 53% | -39.4% |
| falling vs XBI | 65 | 30 | -6.1% | 46% | -47.1% |
| high-risk departure | 1 | 1 | -38.3% | 0% | -32.8% |

## 被过滤掉的

| 时点 | 公司 | 门槛 | 离限价 | 原因 | 120 日超额 |
|---|---|---|---:|---|---:|
| 2019-03-31 | VERI | not-ai-medicine | -52.7% | falling vs XBI | -21.6% |
| 2019-12-31 | GE | watch | -48.9% | revenue falling | -62.9% |
| 2019-12-31 | VERI | not-ai-medicine | -60.2% | falling vs XBI | +543.6% |
| 2020-03-31 | GE | watch | -66.4% | revenue falling | -65.1% |
| 2020-03-31 | MGNI | not-ai-medicine | -49.4% | falling vs XBI | -31.3% |
| 2020-06-30 | CSTL | research-ready | -36.2% | going concern | +50.2% |
| 2020-06-30 | GE | watch | -76.3% | revenue falling、far below limit、falling vs XBI | +26.7% |
| 2020-09-30 | GE | watch | -18.3% | revenue falling、falling vs XBI | +86.3% |
| 2020-12-31 | GE | watch | -24.1% | revenue falling | +27.5% |
| 2021-09-30 | CLOV | watch | -87.8% | going concern、far below limit | -24.4% |
| 2021-12-31 | CLOV | not-ai-medicine | -94.1% | runway < 12 months、far below limit、falling vs XBI | -7.0% |
| 2022-03-31 | CLOV | watch | -93.9% | far below limit | -25.0% |
| 2022-03-31 | DRIO | watch | -19.1% | runway < 12 months | -14.7% |
| 2022-03-31 | HTGMQ | watch | -37.1% | going concern、falling vs XBI | -35.4% |
| 2022-03-31 | MRNA | watch | -85.7% | far below limit | -12.2% |
| 2022-06-30 | ABCL | research-ready | -79.5% | far below limit | -8.3% |
| 2022-06-30 | CLOV | research-ready | -97.9% | far below limit | -64.6% |
| 2022-06-30 | DRIO | research-ready | -33.0% | runway < 12 months | -40.4% |
| 2022-06-30 | HTGMQ | watch | -49.5% | going concern、runway < 12 months、revenue falling、falling vs XBI | -62.2% |
| 2022-06-30 | MRNA | research-ready | -86.8% | far below limit | +32.2% |
| 2022-06-30 | OM | research-ready | -37.8% | falling vs XBI | +60.9% |
| 2022-06-30 | RDNT | watch | -84.3% | far below limit | +1.4% |
| 2022-09-30 | CLOV | watch | -98.2% | far below limit、falling vs XBI | -45.7% |
| 2022-09-30 | HTGMQ | research-ready | -43.9% | going concern、runway < 12 months、revenue falling、falling vs XBI | -45.2% |
| 2022-09-30 | MRAI | watch | -92.0% | going concern、runway < 12 months、far below limit、falling vs XBI | -6.1% |
| 2022-09-30 | NAUT | watch | -12.0% | falling vs XBI | +23.0% |
| 2022-09-30 | RDNT | watch | -80.1% | far below limit | +23.6% |
| 2022-12-31 | CLOV | research-ready | -99.0% | far below limit、falling vs XBI | -12.8% |
| 2022-12-31 | DH | not-ai-medicine | -39.4% | falling vs XBI | -7.4% |
| 2022-12-31 | GH | research-ready | -19.5% | falling vs XBI | +34.8% |
| 2022-12-31 | NAUT | watch | -13.3% | falling vs XBI | +88.8% |
| 2022-12-31 | RDNT | watch | -81.3% | far below limit | +75.6% |
| 2022-12-31 | TSPH | not-ai-medicine | -68.2% | falling vs XBI | +42.8% |
| 2023-03-31 | BBLNF | research-ready | -99.2% | going concern、runway < 12 months、far below limit、falling vs XBI | -93.3% |
| 2023-03-31 | BFLY | research-ready | -7.9% | revenue falling、falling vs XBI | -31.2% |
| 2023-03-31 | CLOV | watch | -99.2% | far below limit、falling vs XBI | +36.3% |
| 2023-03-31 | DH | not-ai-medicine | -42.1% | falling vs XBI | -15.5% |
| 2023-03-31 | EVLV | not-ai-medicine | -71.1% | far below limit | +65.3% |
| 2023-03-31 | GH | watch | -29.6% | falling vs XBI | +15.9% |
| 2023-03-31 | HTGMQ | research-ready | -51.0% | going concern、runway < 12 months、revenue falling、falling vs XBI | -82.6% |
| 2023-03-31 | MRAI | research-ready | -90.8% | going concern、runway < 12 months、far below limit | -75.7% |
| 2023-03-31 | RDNT | watch | -78.9% | far below limit | +18.9% |
| 2023-03-31 | RXRX | research-ready | -31.4% | falling vs XBI | +18.3% |
| 2023-03-31 | TSPH | not-ai-medicine | -71.5% | far below limit、falling vs XBI | +6.7% |
| 2023-03-31 | XMTR | not-ai-medicine | -81.1% | far below limit、falling vs XBI | +12.4% |
| 2023-06-30 | RDNT | research-ready | -74.9% | far below limit | +9.0% |
| 2023-09-30 | BFLY | research-ready | -28.0% | revenue falling、high-risk departure | -38.3% |
| 2023-09-30 | GEHC | research-ready | -70.1% | far below limit | -0.9% |
| 2023-09-30 | OM | research-ready | -42.0% | falling vs XBI | -111.0% |
| 2023-09-30 | TSPH | ungraded | -57.3% | revenue falling | -97.1% |
| 2023-12-31 | HYPR | research-ready | -6.9% | revenue falling、falling vs XBI | -32.5% |
| 2023-12-31 | LNTH | research-ready | -67.7% | falling vs XBI | +26.5% |
| 2023-12-31 | OM | watch | -63.3% | falling vs XBI | -26.2% |
| 2023-12-31 | TSPH | not-ai-medicine | -74.0% | revenue falling、far below limit、falling vs XBI | -74.6% |
| 2024-03-31 | G | ungraded | -75.6% | far below limit、falling vs XBI | +11.2% |
| 2024-03-31 | HYPR | ungraded | -5.7% | falling vs XBI | -4.4% |
| 2024-03-31 | LNTH | ungraded | -71.1% | far below limit、falling vs XBI | +74.7% |
| 2024-03-31 | OM | ungraded | -73.8% | revenue falling、far below limit、falling vs XBI | -80.9% |
| 2024-03-31 | VCYT | ungraded | -43.3% | falling vs XBI | +52.5% |
| 2024-06-30 | BFLY | watch | -2.4% | revenue falling | +246.0% |
| 2024-06-30 | DH | not-ai-medicine | -31.3% | falling vs XBI | -19.4% |
| 2024-06-30 | EVLV | not-ai-medicine | -15.1% | falling vs XBI | +47.3% |
| 2024-06-30 | OPRX | not-ai-medicine | -51.5% | falling vs XBI | -49.0% |
| 2024-09-30 | ALUR | ungraded | -21.2% | going concern、runway < 12 months、revenue falling、falling vs XBI | -65.5% |
| 2024-09-30 | DH | ungraded | -44.6% | falling vs XBI | -20.3% |
| 2024-09-30 | GRAL | ungraded | -72.3% | far below limit | +127.4% |
| 2024-09-30 | OM | ungraded | -60.2% | revenue falling、falling vs XBI | +31.8% |
| 2024-09-30 | OPRX | ungraded | -61.5% | falling vs XBI | +34.5% |
| 2024-09-30 | SDGR | ungraded | -1.1% | falling vs XBI | +28.9% |
| 2024-09-30 | VIR | ungraded | -12.3% | revenue falling、falling vs XBI | +0.3% |
| 2024-12-31 | ANRO | ungraded | -33.7% | falling vs XBI | -38.0% |
| 2024-12-31 | OM | ungraded | -78.0% | revenue falling、far below limit、falling vs XBI | +18.0% |
| 2024-12-31 | OPRX | ungraded | -77.4% | far below limit、falling vs XBI | +171.1% |
| 2025-03-31 | ANRO | ungraded | -63.1% | falling vs XBI | +79.6% |
| 2025-03-31 | BDSX | ungraded | -62.6% | going concern、runway < 12 months、falling vs XBI | -57.2% |
| 2025-03-31 | CLVT | ungraded | -55.4% | revenue falling | -23.1% |
| 2025-03-31 | DRIO | ungraded | -69.5% | going concern、runway < 12 months | -49.6% |
| 2025-03-31 | GRAL | ungraded | -30.1% | runway < 12 months | +63.3% |
| 2025-03-31 | NAUT | ungraded | -17.0% | falling vs XBI | -36.5% |
| 2025-03-31 | OPRX | ungraded | -70.7% | far below limit | +109.1% |
| 2025-06-30 | BDSX | research-ready | -77.0% | going concern、runway < 12 months、far below limit、falling vs XBI | -32.1% |
| 2025-06-30 | CDIO | watch | -35.4% | going concern、revenue falling、falling vs XBI | -59.1% |
| 2025-06-30 | CLVT | watch | -50.5% | revenue falling | -71.2% |
| 2025-06-30 | DRIO | research-ready | -55.5% | going concern | -67.3% |
| 2025-06-30 | GLUE | research-ready | -92.1% | runway < 12 months、far below limit | +188.5% |
| 2025-06-30 | NAUT | watch | -34.6% | falling vs XBI | +117.1% |
| 2025-06-30 | VIR | research-ready | -21.3% | revenue falling | -35.9% |
| 2025-09-30 | BDSX | ungraded | -66.9% | going concern、runway < 12 months、falling vs XBI | +74.9% |
| 2025-09-30 | CBLL | ungraded | -49.8% | falling vs XBI | +39.7% |
| 2025-09-30 | CDIO | ungraded | -11.3% | going concern、revenue falling、falling vs XBI | -74.0% |
| 2025-09-30 | CLVT | ungraded | -59.5% | revenue falling | -57.0% |
| 2025-09-30 | GLUE | ungraded | -52.1% | runway < 12 months | +86.8% |
| 2025-09-30 | LNTH | ungraded | -38.0% | revenue falling、falling vs XBI | +23.9% |
| 2025-09-30 | RXRX | ungraded | -6.3% | falling vs XBI | -60.5% |
| 2025-12-31 | BDSX | ungraded | -74.5% | going concern、runway < 12 months、far below limit | +233.3% |
| 2025-12-31 | BIAF | ungraded | -60.3% | going concern、revenue falling、falling vs XBI | -60.0% |
| 2025-12-31 | CLVT | ungraded | -70.4% | revenue falling、far below limit、falling vs XBI | -62.3% |
| 2025-12-31 | IBIO | ungraded | -12.9% | going concern | -45.3% |
| 2025-12-31 | LNTH | ungraded | -39.8% | falling vs XBI | +35.2% |
| 2025-12-31 | OM | ungraded | -34.8% | revenue falling、falling vs XBI | -4.2% |
| 2025-12-31 | OPRX | ungraded | -70.0% | far below limit、falling vs XBI | -86.8% |
