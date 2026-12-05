# Serenity 门槛历史回测

生成：2026-12-05T22:47:57+00:00。时点：2021-06-30、2022-06-30、2023-06-30；只用当时已提交的 10-K/10-Q。

Groups: research-ready, watch, reject, and not-AI-medicine (the screen found them, the AI check did not admit them),
pooled over the three dates. For each 1/2/3-year horizon: the stock's return minus XBI's over the same dates, the
share that beat XBI, and the median. Companies whose price history is missing (often delisted or acquired; Yahoo keeps
no history for many of them) are counted per group, not silently dropped, because leaving them out flatters the
result. Fewer than 30 in a group: shown, marked "样本不足". No model calls.

| 期限 | 组别 | 样本 | 平均超额（对 XBI） | 中位数超额 | 跑赢 XBI 比例 | 中途停止交易 | 缺行情 | 未到期 | 判断 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 年 | research-ready | 23 | -26% | -23% | 17% | 0 | 3 | 0 | 样本不足 |
| 1 年 | watch | 15 | -26% | -41% | 40% | 0 | 13 | 0 | 样本不足 |
| 1 年 | reject | 0 | — | — | — | 0 | 0 | 0 | 样本不足 |
| 1 年 | 非 AI 医疗（对照组） | 11 | +7% | -39% | 36% | 0 | 3 | 0 | 样本不足 |
| 2 年 | research-ready | 23 | -39% | -34% | 17% | 0 | 3 | 0 | 样本不足 |
| 2 年 | watch | 15 | -37% | -48% | 20% | 0 | 13 | 0 | 样本不足 |
| 2 年 | reject | 0 | — | — | — | 0 | 0 | 0 | 样本不足 |
| 2 年 | 非 AI 医疗（对照组） | 11 | +48% | -55% | 27% | 0 | 3 | 0 | 样本不足 |
| 3 年 | research-ready | 23 | -36% | -50% | 26% | 0 | 3 | 0 | 样本不足 |
| 3 年 | watch | 15 | +2% | -65% | 33% | 0 | 13 | 0 | 样本不足 |
| 3 年 | reject | 0 | — | — | — | 0 | 0 | 0 | 样本不足 |
| 3 年 | 非 AI 医疗（对照组） | 11 | +110% | -60% | 36% | 0 | 3 | 0 | 样本不足 |

缺行情（多为后来退市或被收购，雅虎不保留其历史价格；没有算进收益）：AUGX@2022、BTAI@2021、BTAI@2022、FNCH@2022、GRTS@2021、GRTS@2022、KNW@2022、KNW@2023、MTTR@2022、MTTR@2023、NHIQ@2021、POAI@2021、POAI@2023、TALK@2022、THAR@2022、THAR@2023、TRXDW@2021、TRXDW@2022、TRXDW@2023

说明：样本少于 30 的组只能看方向，不能下结论。治理门槛没有按历史判分；反方门槛没有当时的估值模型，估值一项按已检验处理。
