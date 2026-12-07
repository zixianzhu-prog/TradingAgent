# 下单前数据核对

自动交叉核对不等于人工核验；限价重算不验证模型假设。金额单位为百万美元（限价和收盘价除外）。

| 代码 | 项目 | 来源 A | 来源 B | 差异 | 结果 |
|---|---|---|---|---|---|
| TEM | 收盘价 | yfinance 未复权收盘价: 63.09000015258789 (2026-12-04) | Nasdaq 收盘价: 63.09 (2026-12-04) | 0.00% | 通过 |
| TEM | 流通股数 | SEC us-gaap:WeightedAverageNumberOfSharesOutstandingBasic: 181311 | yfinance sharesOutstanding: 194917240 | — | 无法核对 两边数值相差 50 倍以上，疑似单位或口径不同（如千股），无法核对 |
| TEM | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 599.989 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 854.4 (2026-09-30) | 42.40% | **不通过 🔴** |
| TEM | 过去12个月收入 | SEC XBRL TTM（百万美元）: 1509.35 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 1602.5 (日期未知) | 6.17% | 通过 |
| TEM | 限价 | 单子 limitPrice: 68.41 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 68.41 (日期未知) | 0.00% | 通过 |
| CAI | 收盘价 | yfinance 未复权收盘价: 17.709999084472656 (2026-12-04) | Nasdaq 收盘价: 17.71 (2026-12-04) | 0.00% | 通过 |
| CAI | 流通股数 | SEC dei:EntityCommonStockSharesOutstanding: 286784504 (2026-11-02) | yfinance sharesOutstanding: 286784504 (日期未知) | 0.00% | 通过 |
| CAI | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 825.705 | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 769.2 | — | 无法核对 其中权益类证券 0.00 百万美元，价格会波动，不应当作现金 |
| CAI | 过去12个月收入 | SEC XBRL TTM（百万美元）: 1048.129 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 1101.6 (日期未知) | 5.10% | 通过 |
| CAI | 限价 | 单子 limitPrice: 33.12 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 33.12 (日期未知) | 0.00% | 通过 |
| SDGR | 收盘价 | yfinance 未复权收盘价: 25.469999313354492 (2026-12-04) | Nasdaq 收盘价: 25.47 (2026-12-04) | 0.00% | 通过 |
| SDGR | 流通股数 | SEC us-gaap:CommonStockSharesOutstanding: 62977316 | yfinance sharesOutstanding: 65913601 | — | 无法核对 SEC 最新数据截至 2023-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值 |
| SDGR | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 373.37800000000004 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 373.0 (2026-09-30) | 0.10% | 通过 |
| SDGR | 过去12个月收入 | SEC XBRL TTM（百万美元）: 269.202 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 258.0 (日期未知) | 4.16% | 通过 |
| SDGR | 限价 | 单子 limitPrice: 29.26 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 29.26 (日期未知) | 0.00% | 通过 |
| SOPH | 收盘价 | yfinance 未复权收盘价: 6.449999809265137 (2026-12-04) | Nasdaq 收盘价: 6.45 (2026-12-04) | 0.00% | 通过 |
| SOPH | 流通股数 | SEC dei:EntityCommonStockSharesOutstanding: 68486338 | yfinance sharesOutstanding: 85658321 | — | 无法核对 SEC 最新数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值 |
| SOPH | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: None | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 93.7 | — | 无法核对 其中权益类证券 0.00 百万美元，价格会波动，不应当作现金 |
| SOPH | 过去12个月收入 | SEC XBRL TTM（百万美元）: 77.271 | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 95.0 | — | 无法核对 SEC 收入数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值 |
| SOPH | 限价 | 单子 limitPrice: 9.25 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 9.25 (日期未知) | 0.00% | 通过 |
| CERT | 收盘价 | yfinance 未复权收盘价: 11.149999618530273 (2026-12-04) | Nasdaq 收盘价: 11.15 (2026-12-04) | 0.00% | 通过 |
| CERT | 流通股数 | SEC dei:EntityCommonStockSharesOutstanding: 152543402 (2026-11-01) | yfinance sharesOutstanding: 152543402 (日期未知) | 0.00% | 通过 |
| CERT | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 214.932 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 214.9 (2026-09-30) | 0.01% | 通过 |
| CERT | 过去12个月收入 | SEC XBRL TTM（百万美元）: 425.76 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 379.6 (日期未知) | 10.84% | 通过 |
| CERT | 限价 | 单子 limitPrice: 14.49 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 14.49 (日期未知) | 0.00% | 通过 |
| HNGE | 收盘价 | yfinance 未复权收盘价: 118.72000122070312 (2026-12-04) | Nasdaq 收盘价: 118.72 (2026-12-04) | 0.00% | 通过 |
| HNGE | 流通股数 | SEC us-gaap:CommonStockSharesOutstanding: 0 | yfinance sharesOutstanding: 68485043 | — | 无法核对 SEC 最新数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值 |
| HNGE | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 358.47900000000004 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 354.197 (2026-09-30) | 1.19% | 通过 |
| HNGE | 过去12个月收入 | SEC XBRL TTM（百万美元）: 800.82 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 939.9 (日期未知) | 17.37% | 通过 |
| HNGE | 限价 | 单子 limitPrice: 149.39 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 149.39 (日期未知) | 0.00% | 通过 |
| HTFL | 收盘价 | yfinance 未复权收盘价: 44.79999923706055 (2026-12-04) | Nasdaq 收盘价: 44.8 (2026-12-04) | 0.00% | 通过 |
| HTFL | 流通股数 | SEC dei:EntityCommonStockSharesOutstanding: 87887561 (2026-10-31) | yfinance sharesOutstanding: 87887561 (日期未知) | 0.00% | 通过 |
| HTFL | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 177.141 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 167.7 (2026-09-30) | 5.33% | **不通过 🔴** |
| HTFL | 过去12个月收入 | SEC XBRL TTM（百万美元）: 238.656 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 291.6 (日期未知) | 22.18% | 通过 |
| HTFL | 限价 | 单子 limitPrice: 37.36 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 37.36 (日期未知) | 0.00% | 通过 |
| CBLL | 收盘价 | yfinance 未复权收盘价: 29.530000686645508 (2026-12-04) | Nasdaq 收盘价: 29.53 (2026-12-04) | 0.00% | 通过 |
| CBLL | 流通股数 | SEC dei:EntityCommonStockSharesOutstanding: 38835010 (2026-10-30) | yfinance sharesOutstanding: 38835010 (日期未知) | 0.00% | 通过 |
| CBLL | 现金及短期投资 | SEC XBRL 现金及短期投资（百万美元）: 117.46699999999998 (2026-09-30) | state/ai-medicine-financial-scenarios.json: cash_and_securities_m: 117.5 (2026-09-30) | 0.03% | 通过 |
| CBLL | 过去12个月收入 | SEC XBRL TTM（百万美元）: 108.717 (2026-09-30) | state/ai-medicine-financial-scenarios.json: scenario_model.revenue_basis_m: 117.2 (日期未知) | 7.80% | 通过 |
| CBLL | 限价 | 单子 limitPrice: 26.48 (日期未知) | state/ai-medicine-financial-scenarios.json: scenario_model: 26.48 (日期未知) | 0.00% | 通过 |

- TEM 流通股数：两边数值相差 50 倍以上，疑似单位或口径不同（如千股），无法核对
- TEM 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=590.48、RestrictedCashAndCashEquivalents=4.75、RestrictedCashNoncurrent=4.75；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- TEM 过去12个月收入：SEC 最近一季 ×4（百万美元）: 1646.0（2026-09-30）；模型用前瞻口径，高出 TTM 6.2%
- CAI 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=819.90、RestrictedCash=3.49、MarketableSecuritiesCurrent=2.31；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- CAI 过去12个月收入：SEC 最近一季 ×4（百万美元）: 1101.6（2026-09-30）；模型 = 最近一季 ×4（1,101.6）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
- SDGR 流通股数：SEC 最新数据截至 2023-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值
- SDGR 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=246.98、RestrictedCashCurrent=7.02、MarketableSecuritiesCurrent=119.38；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- SDGR 过去12个月收入：SEC 最近一季 ×4（百万美元）: 258.0（2026-09-30）；模型 = 最近一季 ×4（258.0）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
- SOPH 流通股数：SEC 最新数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值
- SOPH 现金及短期投资：其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- SOPH 过去12个月收入：SEC 最近一季 ×4（百万美元）: 73.2（2025-06-30）；SEC 收入数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值
- CERT 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=214.93；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- CERT 过去12个月收入：SEC 最近一季 ×4（百万美元）: 379.6（2026-09-30）；模型 = 最近一季 ×4（379.6）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
- HNGE 流通股数：SEC 最新数据截至 2025-12-31，已超过 150 天（外国公司通常只有年报），无法核对当前值
- HNGE 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=211.55、RestrictedCashAndCashEquivalents=4.28、AvailableForSaleSecuritiesDebtSecuritiesCurrent=83.10、AvailableForSaleSecuritiesDebtSecuritiesNoncurrent=59.54；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- HNGE 过去12个月收入：SEC 最近一季 ×4（百万美元）: 940.0（2026-09-30）；模型 = 最近一季 ×4（940.0）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
- HTFL 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=31.65、RestrictedCash=4.70、RestrictedCashNoncurrent=4.70、ShortTermInvestments=136.09；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- HTFL 过去12个月收入：SEC 最近一季 ×4（百万美元）: 291.6（2026-09-30）；模型 = 最近一季 ×4（291.6）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
- CBLL 现金及短期投资：SEC 分项：CashAndCashEquivalentsAtCarryingValue=41.99、MarketableSecuritiesCurrent=75.48；其中权益类证券 0.00 百万美元，价格会波动，不应当作现金
- CBLL 过去12个月收入：SEC 最近一季 ×4（百万美元）: 117.2（2026-09-30）；模型 = 最近一季 ×4（117.2）；与 TTM 的差异多来自增长或已剥离业务（终止经营仍在 TTM 里）
