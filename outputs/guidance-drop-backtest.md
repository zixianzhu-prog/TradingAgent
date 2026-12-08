# 回测：指引上调但股价大跌

生成：2026-12-08T03:23:37+00:00。事件：2021-01 至 2025-09 医疗公司季报 8-K（Item 2.02）里上调全年指引的 1075 次（按单子同一规则逐份确认为"上调"）；有股价可算的 942 次。

信号：上调后 20 个交易日内相对 XBI 跌 15% 以上（109 次）。对照：上调后没有大跌（833 次）。都从第 20 个交易日收盘起算之后相对 XBI 的超额收益。

| 期限 | 组 | 样本 | 中位超额 | 平均超额 | 跑赢 XBI 比例 | 中位数 90% 区间 |
|---|---|---:|---:|---:|---:|---|
| 63 交易日 | 指引上调 + 大跌 | 109 | -3.8% | -0.4% | 49% | -11.0% 至 +4.5% |
| 63 交易日 | 指引上调、没大跌 | 833 | -0.7% | -0.9% | 48% | -2.6% 至 +0.6% |
| 126 交易日 | 指引上调 + 大跌 | 109 | -1.8% | +13.4% | 49% | -13.2% 至 +10.3% |
| 126 交易日 | 指引上调、没大跌 | 833 | -3.3% | -1.1% | 45% | -5.6% 至 -0.9% |
| 252 交易日 | 指引上调 + 大跌 | 109 | -15.1% | +10.4% | 41% | -23.8% 至 -3.1% |
| 252 交易日 | 指引上调、没大跌 | 833 | -9.2% | -5.5% | 43% | -12.6% 至 -5.6% |

## 按上调后 20 个交易日的走势分档

所有分档都是负的：单只医疗股的中位数本来就跑输 XBI（基准水平见"全部"一行），所以要和基准比，而不是和 0 比。

| 上调后 20 日相对 XBI | 样本 | 之后 63 日中位 | 126 日中位 | 252 日中位 | 252 日 90% 区间 | 252 日跑赢比例 |
|---|---:|---:|---:|---:|---|---:|
| 跌 15% 以上 | 109 | -3.8% | -1.8% | -15.1% | -23.8% 至 -3.1% | 41% |
| 跌 0–15% | 302 | -1.4% | -4.6% | -9.6% | -15.5% 至 -2.0% | 43% |
| 涨 0–15% | 328 | +0.3% | -0.8% | -3.8% | -9.8% 至 +1.0% | 47% |
| 涨 15% 以上 | 203 | -1.8% | -6.9% | -21.8% | -30.3% 至 -12.2% | 38% |
| 全部 | 942 | -0.8% | -3.0% | -10.1% | -12.9% 至 -6.9% | 43% |

## 结论

63 交易日：大跌组中位超额 -3.8%（90% 区间 -11.0% 至 +4.5%，跨 0），比没大跌组 -3.1%；126 交易日：大跌组中位超额 -1.8%（90% 区间 -13.2% 至 +10.3%，跨 0），比没大跌组 +1.5%；252 交易日：大跌组中位超额 -15.1%（90% 区间 -23.8% 至 -3.1%，不跨 0），比没大跌组 -5.9%。只有区间不跨 0、且样本足够时，才能当作买入依据；否则只作研究提示。

## 局限

- 已退市、被收购的公司在 Yahoo 常常没有股价，样本偏向活下来的公司，结果可能偏乐观。
- 指引方向只按新闻稿措辞判断（与单子同一规则），没有区分上调幅度，也没有对比分析师预期。
- 同一公司可能多次出现；样本按事件计，不是按公司计。

## 信号事件明细（指引上调 + 大跌）

| 公司 | 申报日 | 20 日相对 XBI | 之后 63 日 | 126 日 | 252 日 | 原文 |
|---|---|---:|---:|---:|---:|---|
| IRWD | 2021-01-11 | -26.9% | +32.5% | +55.6% | +52.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1446847/000110465921002706/tm212238d1_ex99-1.htm) |
| INSP | 2021-05-04 | -21.6% | +26.4% | +39.2% | +48.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1609550/000160955021000019/insp2021-q1pressreleaseex9.htm) |
| TCMD | 2021-08-02 | -17.4% | -43.3% | -21.6% | -43.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1027838/000155837021009802/tcmd-20210802xex99d1.htm) |
| JAZZ | 2021-08-03 | -30.0% | +3.5% | +49.0% | +54.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1232524/000123252421000044/a2q21financialpr.htm) |
| AXGN | 2021-08-04 | -20.8% | -28.7% | -11.0% | -9.3% | [8-K](https://www.sec.gov/Archives/edgar/data/805928/000080592821000159/a2021q2financialresultspre.htm) |
| RDNT | 2021-08-10 | -17.6% | +7.1% | +3.9% | +2.5% | [8-K](https://www.sec.gov/Archives/edgar/data/790526/000168316821003371/radnet_ex9901.htm) |
| CDNA | 2021-10-28 | -32.7% | +13.7% | +0.9% | -39.0% | [8-K](https://www.sec.gov/Archives/edgar/data/1217234/000121723421000233/cdna-q3fy21earningsrelease.htm) |
| TTOO | 2021-11-05 | -15.2% | -3.8% | -33.4% | +203.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1492674/000119312521321575/d248372dex992.htm) |
| TCMD | 2021-11-08 | -32.4% | +13.4% | -25.7% | -21.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1027838/000155837021015016/tcmd-20211108xex99d1.htm) |
| IRIX | 2021-11-12 | -18.9% | -8.0% | -13.0% | -39.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1006045/000156459021056379/irix-ex991_7.htm) |
| SONX | 2021-12-09 | -36.8% | -33.0% | -46.6% | -44.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1407973/000095017021005115/sonx-ex99_1.htm) |
| ANIK | 2022-03-08 | -33.9% | +3.9% | +13.3% | +35.7% | [8-K](https://www.sec.gov/Archives/edgar/data/898437/000117184322001706/exh_991.htm) |
| ATEC | 2022-05-05 | -24.6% | -18.8% | +18.5% | +83.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1350653/000156459022018290/atec-ex991_6.htm) |
| MXCT | 2022-05-09 | -16.6% | +20.0% | +11.7% | -19.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1287098/000155837022007826/mxct-20220509xex99d1.htm) |
| BAX | 2022-07-28 | -17.5% | +3.8% | -24.3% | -17.1% | [8-K](https://www.sec.gov/Archives/edgar/data/10456/000162828022019638/bax-20220630xex991.htm) |
| FLGT | 2022-08-04 | -34.8% | -11.5% | -22.0% | -18.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1674930/000095017022014811/flgt-ex99_1.htm) |
| HYPR | 2022-08-10 | -23.4% | -29.4% | +30.5% | +53.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1833769/000095017022016480/hypr-ex99_1.htm) |
| TNDM | 2022-11-02 | -24.2% | +1.2% | -47.5% | -45.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1438133/000143813322000220/exhibit991-pressreleaseq32.htm) |
| LNTH | 2022-11-03 | -16.6% | +22.3% | +43.5% | +26.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1521036/000162828022027982/exhibit991q32022earningspr.htm) |
| MIRM | 2022-11-09 | -25.7% | +28.4% | +49.7% | +79.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1759425/000115752322001569/a52964746ex99_1.htm) |
| MXCT | 2022-11-09 | -18.8% | -22.0% | -21.1% | -7.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1287098/000155837022017166/mxct-20221109xex99d1.htm) |
| FULC | 2023-03-09 | -56.6% | +45.0% | +81.7% | +235.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1680581/000095017023006834/fulc-ex99_1.htm) |
| TTOO | 2023-03-16 | -24.9% | -83.9% | -68.4% | -101.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1492674/000119312523072553/d487064dex991.htm) |
| CLVR | 2023-03-30 | -34.6% | -30.7% | -53.6% | -87.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1819615/000181961523000026/clvr-q4andfy2022earnings.htm) |
| ENSG | 2023-04-26 | -17.1% | +15.3% | +33.5% | +27.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1125376/000112537623000089/q12023pressrelease.htm) |
| ABBV | 2023-04-27 | -19.6% | +12.8% | +14.0% | +9.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1551152/000155115223000019/abbv-20230331xexhibit991.htm) |
| BAX | 2023-04-27 | -15.6% | +7.0% | +0.2% | -22.4% | [8-K](https://www.sec.gov/Archives/edgar/data/10456/000162828023013356/bax-20230331xex991.htm) |
| KIDS | 2023-05-01 | -19.9% | -5.9% | -13.2% | -28.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1425450/000142545023000066/kidsq12023earningsrelease.htm) |
| INCY | 2023-05-02 | -20.6% | +11.1% | -1.3% | -12.3% | [8-K](https://www.sec.gov/Archives/edgar/data/879169/000087916923000014/incy-q12023xexx991.htm) |
| OPCH | 2023-05-03 | -20.7% | +32.5% | +18.5% | +0.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1014739/000101473923000015/exhibit9912023033110-q.htm) |
| NPCE | 2023-05-04 | -19.3% | +123.4% | +126.5% | +51.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1528287/000152828723000024/exhibit991_q12023earningsr.htm) |
| HIMS | 2023-05-08 | -26.9% | -15.5% | +6.8% | +129.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1773751/000177375123000123/hims-20230331x8xkearningre.htm) |
| SKIN | 2023-05-10 | -22.0% | -24.8% | -56.8% | -83.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1818093/000162828023017025/ex991-2023q1xearnings.htm) |
| INSP | 2023-08-01 | -15.0% | -29.1% | -45.5% | -46.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1609550/000160955023000049/insp2023-q2pressreleaseex9.htm) |
| LUNG | 2023-08-02 | -18.9% | +11.4% | -39.7% | -58.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1127537/000112753723000032/lung2q23earningsrelease080.htm) |
| FLGT | 2023-08-04 | -18.4% | -11.7% | -51.4% | -55.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1674930/000095017023038312/flgt-ex99_1.htm) |
| AQST | 2023-08-07 | -19.1% | +50.3% | +179.1% | +133.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1398733/000162828023027834/aqst63023ex991earningsre.htm) |
| IRWD | 2023-08-08 | -25.0% | +20.5% | -20.9% | -69.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1446847/000110465923088584/tm2323024d1_ex99-1.htm) |
| STIM | 2023-08-08 | -17.3% | +23.2% | +124.4% | -72.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1227636/000155837023013750/stim-20230808xex99d1.htm) |
| TMCI | 2023-08-08 | -27.4% | -40.4% | -37.5% | -86.3% | [8-K](https://www.sec.gov/Archives/edgar/data/1630627/000095017023039795/tmci-ex99_1.htm) |
| LFST | 2023-08-09 | -16.0% | -9.0% | -25.9% | -28.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1845257/000095017023040033/lfst-ex99_2.htm) |
| BMY | 2023-10-26 | -24.6% | -37.0% | -37.8% | -8.6% | [8-K](https://www.sec.gov/Archives/edgar/data/14272/000001427223000179/q32023ex991-filing.htm) |
| PTCT | 2023-10-26 | -19.4% | -9.1% | +47.3% | +65.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1070081/000107008123000063/tmb-20231026xex99d1.htm) |
| BLCO | 2023-11-01 | -18.6% | -26.1% | -21.2% | -5.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1860742/000186074223000026/ex991q3-2023.htm) |
| CORT | 2023-11-01 | -23.3% | -38.6% | +1.8% | +100.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1088856/000162828023035979/exhibit991pressrelease11-0.htm) |
| GKOS | 2023-11-01 | -20.3% | +5.2% | +57.9% | +86.0% | [8-K](https://www.sec.gov/Archives/edgar/data/1192448/000155837023017235/gkos-20231101xex99d2.htm) |
| LIVN | 2023-11-01 | -22.6% | -8.9% | +13.1% | -15.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1639691/000163969123000108/a3q2023earningspressrelease.htm) |
| NVST | 2023-11-01 | -16.5% | -41.9% | -38.2% | -33.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1757073/000175707323000070/nvst-exhibit991x92923.htm) |
| DCGO | 2023-11-06 | -18.2% | -57.2% | -59.9% | -49.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1822359/000182235923000031/ex991-earningsrelease.htm) |
| GH | 2023-11-06 | -18.1% | -50.2% | -7.9% | +16.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1576280/000157628023000186/gh-09302023xexhibit991.htm) |
| VRTX | 2023-11-06 | -16.1% | -9.5% | +19.3% | +6.2% | [8-K](https://www.sec.gov/Archives/edgar/data/875320/000087532023000029/ex-991_q32023.htm) |
| INSP | 2023-11-07 | -21.5% | +6.4% | -10.9% | +2.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1609550/000160955023000061/insp2023-q3pressreleaseex9.htm) |
| ANIP | 2023-11-08 | -36.0% | +15.4% | +19.1% | -3.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1023024/000102302423000041/anip-20231108xexx991.htm) |
| ECOR | 2023-11-08 | -15.6% | -1.7% | +1.1% | +112.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1560258/000121390023084755/ex991_1.htm) |
| JAZZ | 2023-11-08 | -23.2% | -22.7% | -23.1% | -21.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1232524/000123252423000051/a3q23financialpr.htm) |
| SUPN | 2023-11-08 | -31.9% | +20.9% | -6.1% | -49.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1356576/000135657623000070/ex99111-08x2023.htm) |
| VCEL | 2023-11-08 | -18.8% | +10.0% | +12.9% | +42.4% | [8-K](https://www.sec.gov/Archives/edgar/data/887359/000162828023037567/vcel-20231108.htm) |
| WRBY | 2023-11-08 | -35.7% | -11.6% | +39.1% | +91.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1504776/000150477623000022/warbyparkerincearningsrele.htm) |
| BDX | 2023-11-09 | -23.1% | -18.5% | -14.6% | -26.1% | [8-K](https://www.sec.gov/Archives/edgar/data/10795/000001079523000087/ex99109302023.htm) |
| CLVR | 2023-11-09 | -25.4% | +42.4% | +35.0% | -121.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1819615/000181961523000139/clvr-q32023earningsrelease.htm) |
| TELA | 2023-11-09 | -18.7% | -24.4% | -15.3% | -69.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1561921/000110465923116264/tm2330287d1_ex99-1.htm) |
| ANIP | 2023-11-15 | -21.1% | +19.1% | +10.8% | -4.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1023024/000102302423000045/exhibit991investordeckno.htm) |
| DGX | 2024-02-01 | -19.1% | +26.7% | +27.4% | +54.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1022079/000102207924000009/dgx123120238-kexhibit991.htm) |
| TMCI | 2024-02-27 | -15.1% | -44.8% | -59.1% | -17.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1630627/000095017024021152/tmci-ex99_2.htm) |
| CMPS | 2024-02-29 | -26.2% | -25.2% | -22.0% | -49.0% | [8-K](https://www.sec.gov/Archives/edgar/data/1816590/000162828024007788/q42023pressrelease.htm) |
| BMRN | 2024-04-24 | -25.8% | +9.0% | -20.3% | -10.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1048477/000104847724000066/earningsrelease-24apr24ex9.htm) |
| WST | 2024-04-25 | -21.2% | -21.6% | -7.9% | -23.8% | [8-K](https://www.sec.gov/Archives/edgar/data/105770/000010577024000025/westq12024aprilfinal.htm) |
| BRKR | 2024-05-02 | -19.2% | -11.0% | -23.3% | -34.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1109354/000095017024051560/brkr-ex99_1.htm) |
| ATEC | 2024-05-07 | -29.1% | -37.4% | -4.0% | +30.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1350653/000095017024054549/atec-ex99_1.htm) |
| INSP | 2024-05-07 | -43.5% | +25.8% | +24.8% | +0.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1609550/000160955024000024/insp2024-q1pressreleaseex9.htm) |
| NPCE | 2024-05-08 | -53.4% | +5.8% | +67.2% | +105.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1528287/000152828724000010/exhibit991_q12024earningsr.htm) |
| SONX | 2024-05-08 | -16.3% | -31.1% | -89.2% | -85.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1407973/000095017024055640/sonx-ex99_1.htm) |
| LFST | 2024-05-09 | -21.6% | +16.1% | +21.3% | +6.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1845257/000095017024056089/lfst-ex99_2.htm) |
| ATEC | 2024-07-31 | -38.3% | +55.4% | +111.2% | +158.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1350653/000095017024088609/atec-ex99_1.htm) |
| HIMS | 2024-08-05 | -19.8% | +112.1% | +148.9% | +237.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1773751/000177375124000246/hims-20240630x8xkearningsr.htm) |
| GH | 2024-08-07 | -28.2% | +55.9% | +59.4% | +147.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1576280/000157628024000189/gh-06302024xexhibit991.htm) |
| SONX | 2024-08-07 | -15.8% | -79.3% | -74.2% | -96.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1407973/000095017024092768/sonx-ex99_1.htm) |
| HYPR | 2024-08-08 | -24.1% | +8.2% | +10.3% | +49.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1833769/000095017024093965/hypr-ex99_1.htm) |
| NUS | 2024-08-08 | -27.8% | -4.0% | +15.2% | +50.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1021561/000114036124036406/ef20033803_ex99-1.htm) |
| STIM | 2024-08-12 | -58.9% | +47.3% | +477.7% | +304.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1227636/000119312524198986/d761494dex991.htm) |
| SONX | 2024-10-10 | -61.3% | -41.4% | -51.3% | -105.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1407973/000095017024113952/sonx-ex99_1.htm) |
| KIDS | 2024-11-06 | -19.2% | +22.8% | +8.3% | -45.2% | [8-K](https://www.sec.gov/Archives/edgar/data/1425450/000142545024000090/kidsq32024earningsrelease.htm) |
| SGHT | 2024-11-07 | -20.9% | -18.4% | +23.2% | +95.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1531177/000095017024123336/sght-ex99_1.htm) |
| ALUR | 2024-11-13 | -45.1% | -63.6% | -57.6% | -111.7% | [8-K](https://www.sec.gov/Archives/edgar/data/1964979/000095017024125959/alur-ex99_1.htm) |
| ARAY | 2025-02-05 | -15.5% | -11.8% | -27.2% | -119.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1138723/000095017025014445/aray-ex99_2.htm) |
| GKOS | 2025-02-20 | -30.9% | +4.4% | -27.5% | -34.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1192448/000155837025001217/gkos-20250220xex99d2.htm) |
| USNA | 2025-02-25 | -16.3% | +21.9% | -1.8% | -77.0% | [8-K](https://www.sec.gov/Archives/edgar/data/896264/000089626425000054/q42024managementcommentary.htm) |
| TELA | 2025-03-20 | -46.3% | +94.0% | +18.0% | -115.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1561921/000110465925026142/tm259858d1_ex99-1.htm) |
| IRWD | 2025-04-25 | -32.9% | +110.5% | +406.8% | +480.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1446847/000110465925039013/tm2513134d1_ex99-1.htm) |
| GH | 2025-04-30 | -20.4% | +55.0% | +126.9% | +168.3% | [8-K](https://www.sec.gov/Archives/edgar/data/1576280/000157628025000135/gh-3312025xexhibit991.htm) |
| WGS | 2025-04-30 | -38.4% | +72.1% | +83.9% | -92.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1818331/000181833125000070/q12025pressrelease.htm) |
| IRWD | 2025-05-07 | -45.7% | +87.9% | +505.1% | +421.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1446847/000110465925045310/tm2514185d1_ex99-1.htm) |
| MXCT | 2025-05-07 | -26.2% | -50.1% | -75.8% | -102.6% | [8-K](https://www.sec.gov/Archives/edgar/data/1287098/000155837025006739/mxct-20250507xex99d2.htm) |
| VCYT | 2025-05-07 | -18.7% | +4.5% | +26.4% | +19.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1384101/000138410125000058/vcyt-05x07x20258xkearnings.htm) |
| PGNY | 2025-05-08 | -16.4% | -6.7% | -35.7% | -37.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1551306/000155130625000092/exhibit991q12025.htm) |
| ANIP | 2025-05-09 | -19.7% | +43.1% | -18.1% | -23.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1023024/000102302425000044/anip-20250509xexx991.htm) |
| NPCE | 2025-05-13 | -17.7% | -28.8% | -2.9% | -27.0% | [8-K](https://www.sec.gov/Archives/edgar/data/1528287/000152828725000012/exhibit991_q12025earningsr.htm) |
| LFWD | 2025-05-15 | -33.1% | -60.7% | -85.8% | -110.1% | [8-K](https://www.sec.gov/Archives/edgar/data/1607962/000117891325001811/exhibit_99-1.htm) |
| DXCM | 2025-07-30 | -19.7% | -53.7% | -45.4% | -61.8% | [8-K](https://www.sec.gov/Archives/edgar/data/1093557/000109355725000241/dxcm06302025-exhibit991.htm) |
| BAX | 2025-07-31 | -17.7% | -58.1% | -59.3% | -73.3% | [8-K](https://www.sec.gov/Archives/edgar/data/10456/000162828025036835/bax-20250630xex991.htm) |
| TGTX | 2025-08-04 | -23.2% | -22.6% | -38.4% | +12.5% | [8-K](https://www.sec.gov/Archives/edgar/data/1001316/000143774925024480/ex_846995.htm) |
| TWST | 2025-08-04 | -30.2% | -15.3% | +46.6% | +320.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1581280/000158128025000006/twst-20250630xex991.htm) |
| VRTX | 2025-08-04 | -21.3% | -22.9% | -17.4% | -40.0% | [8-K](https://www.sec.gov/Archives/edgar/data/875320/000087532025000213/ex-991_q22025.htm) |
| CBLL | 2025-08-05 | -31.6% | +18.6% | +21.3% | +35.3% | [8-K](https://www.sec.gov/Archives/edgar/data/1861107/000095017025103052/cbll-ex99_1.htm) |
| MXCT | 2025-08-06 | -41.6% | -18.6% | -75.6% | -81.9% | [8-K](https://www.sec.gov/Archives/edgar/data/1287098/000155837025010523/mxct-20250806xex99d2.htm) |
| TNDM | 2025-08-06 | -25.8% | +30.5% | +37.5% | -15.4% | [8-K](https://www.sec.gov/Archives/edgar/data/1438133/000143813325000155/ex991-q2earningsrelease2025.htm) |
| HRTX | 2025-08-08 | -40.0% | -30.0% | -59.3% | -144.2% | [8-K](https://www.sec.gov/Archives/edgar/data/818033/000095017025105474/hrtx-ex99_1.htm) |
| TELA | 2025-08-11 | -18.2% | -59.6% | -84.8% | -109.3% | [8-K](https://www.sec.gov/Archives/edgar/data/1561921/000110465925076153/tm2522957d1_ex99-1.htm) |
| CAH | 2025-08-12 | -15.6% | +4.0% | +16.6% | -8.3% | [8-K](https://www.sec.gov/Archives/edgar/data/721371/000072137125000075/a25q4_x063025xex991xnewsre.htm) |
