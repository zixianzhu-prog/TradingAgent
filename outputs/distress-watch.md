# 濒危提醒（只提醒，单子不变）

检查日期：2027-01-02。

Three checks from SEC filings, the ones that caught losers in the buy-layer backtest:
  - the latest 10-K/10-Q (filed within 12 months) has "substantial doubt" and "going concern" in one sentence; only the
    latest counts, so a doubt later resolved, or a SPAC shell's boilerplate before the merger (FRNM), does not flag;
  - cash and short-term investments cover less than 12 months of the latest operating cash outflow;
  - revenue falling (lower of the latest quarter's and the fiscal year's growth below 0).
It only reminds; tickets do not change. Each run appends every company's flags, whether it is within the limit and the
close to outputs/distress-ledger.jsonl (append-only), so the rule can be tested forward on data nobody has seen.

| 公司 | 动作 | 在限价以内 | 提醒 | 现金跑道（月） | 收入增速 |
|---|---|---|---|---:|---:|
| CV | wait | — | 持续经营存疑 | — | +1% |
| GENB | wait | — | 持续经营存疑、收入下滑 | 19 | -56% |
| IRD | wait | 否 | 收入下滑 | 21 | -63% |
| NRIX | wait | — | 持续经营存疑 | — | +54% |
| OABI | wait | 否 | 收入下滑 | — | -29% |
| ODTX | wait | 否 | 收入下滑 | 30 | -100% |
| ABCL | wait | 否 | — | — | +19% |
| BFLY | wait | 否 | — | 35 | +19% |
| BRKR | wait | 否 | — | — | +2% |
| CAI | starter | 是 | — | — | +27% |
| CARL | wait | 否 | — | 18 | +65% |
| CBLL | wait | 否 | — | 23 | +30% |
| CERT | starter | 是 | — | — | +4% |
| FRNM | wait | 否 | — | 67 | +17628% |
| GEHC | wait | 否 | — | — | +5% |
| GH | wait | 否 | — | 132 | +33% |
| GLUE | wait | 否 | — | 42 | +64% |
| GRAL | wait | 否 | — | 30 | +4% |
| HNGE | wait | 否 | — | — | +51% |
| HTFL | wait | 否 | — | 65 | +40% |
| IAM | wait | 否 | — | 52 | +142% |
| IQV | avoid | — | — | — | +6% |
| IRTC | wait | 否 | — | — | +15% |
| ISRG | wait | 否 | — | — | +21% |
| NTRA | wait | 否 | — | — | +34% |
| RDNT | wait | 否 | — | — | +12% |
| RXRX | wait | 否 | — | 19 | +27% |
| SDGR | starter | 是 | — | 35 | +19% |
| SOPH | starter | 是 | — | — | +19% |
| TEM | buy | 是 | — | 74 | +23% |

## 管线驱动：估值方法不适用

药企收入在下滑或一年不到 2000 万美元，价值主要在临床管线；Agent 按收入估值的方法不适用，只跟踪事件日历，不据此给买卖建议。

- 单子里：IRD、OABI
- 候选池里（没有单子）：ALEC、ANTX、AVXL、CBIO、CGEM、ELDN、FATE、HURA、IBIO、JANX、MGTX、MRNA、NVCT、PALI、PBLS、PRME、SCTX、SGMT、TECX、WVE
