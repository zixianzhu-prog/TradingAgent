# Agent 样本外基准验证

> 评测队列：`ai-medicine`。

> 使用真实交易日日线回填。SPY、XLV、XBI、固定种子的随机股票和20日动量作为独立基准；样本不足时不宣称有效。

| 后续交易日 | 股票-日期观察 | 独立预测日 | Agent股票 | XBI | 超额XBI | 持有期最大回撤 | XBI最大回撤 | 方向命中 | 状态 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 488 | 34 | -0.20% | +0.02% | -0.21% | -1.70% | -0.70% | +51.02% | 可进行描述性评估 |
| 5 | 425 | 30 | -0.53% | +1.04% | -1.57% | -5.17% | -2.27% | +56.94% | 可进行描述性评估 |
| 20 | 187 | 15 | -1.75% | +4.23% | -5.98% | -10.81% | -3.50% | +49.20% | 可进行描述性评估 |
| 60 | 0 | 0 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 样本不足 |
| 120 | 0 | 0 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 等待数据 | 样本不足 |

## 评分有效性：横截面 Rank IC

> 每个预测日计算冻结分数与之后收益的 Spearman 相关（当天至少 5 只股票），再对日期取平均。综合分只有在 IC 显著大于 0 **且** 高于“20日动量基线”时，才说明新闻、Serenity 和 Kronos 带来了增量信息。

| 后续交易日 | 信号 | 有效预测日 | 平均IC | IC标准差 | t值 | IC>0占比 |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 综合分 | 31 | -0.032 | 0.364 | -0.49 | 42% |
| 1 | 新闻分 | 27 | -0.027 | 0.308 | -0.45 | 48% |
| 1 | 技术分 | 31 | -0.029 | 0.426 | -0.38 | 55% |
| 1 | Kronos分 | 31 | +0.055 | 0.274 | +1.12 | 55% |
| 1 | 20日动量基线 | 31 | -0.041 | 0.378 | -0.61 | 52% |
| 5 | 综合分 | 27 | -0.018 | 0.361 | -0.25 | 48% |
| 5 | 新闻分 | 25 | -0.030 | 0.280 | -0.53 | 40% |
| 5 | 技术分 | 27 | -0.025 | 0.363 | -0.36 | 48% |
| 5 | Kronos分 | 27 | +0.160 | 0.252 | +3.31 | 78% |
| 5 | 20日动量基线 | 27 | -0.068 | 0.353 | -1.00 | 37% |
| 20 | 综合分 | 12 | -0.340 | 0.174 | -6.78 | 8% |
| 20 | 新闻分 | 11 | -0.290 | 0.249 | -3.86 | 18% |
| 20 | 技术分 | 12 | -0.213 | 0.189 | -3.91 | 17% |
| 20 | Kronos分 | 12 | +0.010 | 0.208 | +0.17 | 42% |
| 20 | 20日动量基线 | 12 | -0.164 | 0.262 | -2.17 | 25% |
| 60 | 全部信号 | 0 | 等待数据 | — | — | — |
| 120 | 全部信号 | 0 | 等待数据 | — | — | — |

> 有效预测日少于 10 个时不显示 t 值。后续交易日大于 1 时观察窗口互相重叠，t 值会被高估，只能作方向参考。

## 综合分高低三分位价差

| 后续交易日 | 有效预测日 | 高分1/3减低分1/3平均收益 | 价差>0占比 |
| ---: | ---: | ---: | ---: |
| 1 | 31 | -0.30% | 42% |
| 5 | 27 | -1.18% | 52% |
| 20 | 12 | -6.66% | 8% |
| 60 | 0 | 等待数据 | — |
| 120 | 0 | 等待数据 | — |

## Serenity 决策分层（相对 XBI 超额收益）

> 90% 区间按预测日整体重抽样（固定种子 2000 次），同日股票的共同波动不会被当作独立样本。区间跨过 0 表示尚无法区分。

| 后续交易日 | 决策 | 观察 | 预测日 | 平均超额XBI | 90%区间 |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | research-ready | 171 | 28 | +0.10% | [-0.57%, +0.69%] |
| 1 | watch | 296 | 34 | -0.40% | [-1.18%, +0.37%] |
| 1 | reject | 21 | 21 | -0.07% | [-0.78%, +0.53%] |
| 5 | research-ready | 143 | 24 | -0.64% | [-2.25%, +0.92%] |
| 5 | watch | 264 | 30 | -2.31% | [-3.98%, -0.49%] |
| 5 | reject | 18 | 18 | +1.98% | [+0.71%, +3.13%] |
| 20 | research-ready | 38 | 9 | -9.54% | [-15.79%, -3.77%] |
| 20 | watch | 144 | 15 | -5.54% | [-8.55%, -2.20%] |
| 20 | reject | 5 | 5 | +8.50% | [+5.32%, +11.29%] |
| 60 | 等待数据 | 0 | 0 | 等待数据 | — |
| 120 | 等待数据 | 0 | 0 | 等待数据 | — |

## 判定规则

- 少于30个股票-日期观察，或少于10个独立预测日：只展示，不作有效性结论。
- AI Medicine 至少30个观察、10个预测日且同时跑赢SPY、XLV、XBI与随机基线：初步有效，仍需跨市场阶段验证。
- 至少100个观察、30个预测日并覆盖上涨、下跌和震荡阶段：才允许讨论稳定预测能力。
- 所有基准按同一预测日与交易日周期计算，禁止事后挑选起点。
- 综合分要宣称“有增量价值”，必须在同一周期上 IC t 值>2、高于20日动量基线 IC，且 research-ready 组超额 XBI 的90%区间下限>0。

## 未命中样本的同期事件事实

> 仅列冻结日至目标日内已记录的事实与链接，作为待调查候选；不表示事件导致预测失败。

### NVDA · 2026-11-02 · 5日
- 2026-11-03 · Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey（TradingKey，[来源](https://news.google.com/rss/articles/CBMi2wFBVV95cUxQbFpyOHl5Wjh4NXVBZzF6WkpLS3VxNjBhcGw5NGFCM05RRDZXa1p6ZTE1WlNCSlZiMWZzTzJtaWk4X1pLRmtxSk4zWHZJRzNUbnEyajlhUVl3VXZhTTJaX0R3QUYxMWtGVVplQ0dJTHFXUUFVMVFMd2psSklhZjhjR0ZXZ0JYcmd2MG9uNVJSdHM0a2M2TGppMVJqd0dIRU02SHRxTlNhTEFKSkEzMW8xRFJkeHhsdUZDbHJTcG14aHY3bENNXzM1Nm1zTTVtWFhvOHU1NVZVb2tNYU0?oc=5)）
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）

### NVDA · 2026-11-02 · 20日
- 2026-11-03 · Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey（TradingKey，[来源](https://news.google.com/rss/articles/CBMi2wFBVV95cUxQbFpyOHl5Wjh4NXVBZzF6WkpLS3VxNjBhcGw5NGFCM05RRDZXa1p6ZTE1WlNCSlZiMWZzTzJtaWk4X1pLRmtxSk4zWHZJRzNUbnEyajlhUVl3VXZhTTJaX0R3QUYxMWtGVVplQ0dJTHFXUUFVMVFMd2psSklhZjhjR0ZXZ0JYcmd2MG9uNVJSdHM0a2M2TGppMVJqd0dIRU02SHRxTlNhTEFKSkEzMW8xRFJkeHhsdUZDbHJTcG14aHY3bENNXzM1Nm1zTTVtWFhvOHU1NVZVb2tNYU0?oc=5)）
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### ABCL · 2026-11-04 · 5日
- 2026-11-09 · Q3 2026 earnings（event-revalidation，[来源](https://investors.abcellera.com/news/news-releases/2026/AbCellera-Reports-Q3-2026-Business-Results/default.aspx)）

### NVDA · 2026-11-04 · 5日
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）

### NVDA · 2026-11-04 · 20日
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### SDGR · 2026-11-04 · 20日
- 2026-11-04 · On November 4, 2026, the American Society of Hematology published the Company’s abstract reporting data from a Phase 1 study of SGR-1505, the Company’s MALT1 inhibitor (the “abstract”).（SEC 8-K，[来源](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20261104.htm)）

### TEM · 2026-11-04 · 20日
- 2026-11-30 · Personalis shareholder vote（event-revalidation，无链接）
- 2026-12-02 · Jacob Mercer: Tempus AI Studies Selected for SABCS 2026 Poster Spotlight Presentations（newswire (Oncodaily), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMia0FVX3lxTE0yQV9zbjFTdUtfY0VqWF9TZ3lUU0tGOTdGUHVKSUhrNEtDTGNDRjJCUUMwSW1FZEVtWHp0WDE4eVFKcHZxT05XbWlyNjJlQzhybDVLTnpXTVU5Yk5zcGIxbWg5djhRdHAwaGNN?oc=5)）

### ABCL · 2026-11-09 · 5日
- 2026-11-09 · Q3 2026 earnings（event-revalidation，[来源](https://investors.abcellera.com/news/news-releases/2026/AbCellera-Reports-Q3-2026-Business-Results/default.aspx)）

### ABCL · 2026-11-09 · 20日
- 2026-11-09 · Q3 2026 earnings（event-revalidation，[来源](https://investors.abcellera.com/news/news-releases/2026/AbCellera-Reports-Q3-2026-Business-Results/default.aspx)）

### NVDA · 2026-11-09 · 1日
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）

### NVDA · 2026-11-09 · 5日
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）

### NVDA · 2026-11-09 · 20日
- 2026-11-09 · Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times（Los Angeles Times，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)）
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-11-10 · 5日
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）

### NVDA · 2026-11-10 · 20日
- 2026-11-10 · Independent board investigation（event-revalidation，无链接）
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### TEM · 2026-11-10 · 20日
- 2026-11-30 · Personalis shareholder vote（event-revalidation，无链接）
- 2026-12-02 · Jacob Mercer: Tempus AI Studies Selected for SABCS 2026 Poster Spotlight Presentations（newswire (Oncodaily), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMia0FVX3lxTE0yQV9zbjFTdUtfY0VqWF9TZ3lUU0tGOTdGUHVKSUhrNEtDTGNDRjJCUUMwSW1FZEVtWHp0WDE4eVFKcHZxT05XbWlyNjJlQzhybDVLTnpXTVU5Yk5zcGIxbWg5djhRdHAwaGNN?oc=5)）

### GH · 2026-11-11 · 20日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### NVDA · 2026-11-11 · 1日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）

### NVDA · 2026-11-11 · 5日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）

### NVDA · 2026-11-11 · 20日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### TEM · 2026-11-11 · 20日
- 2026-11-30 · Personalis shareholder vote（event-revalidation，无链接）
- 2026-12-02 · Jacob Mercer: Tempus AI Studies Selected for SABCS 2026 Poster Spotlight Presentations（newswire (Oncodaily), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMia0FVX3lxTE0yQV9zbjFTdUtfY0VqWF9TZ3lUU0tGOTdGUHVKSUhrNEtDTGNDRjJCUUMwSW1FZEVtWHp0WDE4eVFKcHZxT05XbWlyNjJlQzhybDVLTnpXTVU5Yk5zcGIxbWg5djhRdHAwaGNN?oc=5)）

### GH · 2026-11-12 · 20日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### NVDA · 2026-11-12 · 1日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）

### NVDA · 2026-11-12 · 5日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）

### NVDA · 2026-11-12 · 20日
- 2026-11-12 · CEO transition and permanent successor search（event-revalidation，无链接）
- 2026-11-12 · NVIDIA Announces CEO Transition（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### CAI · 2026-11-13 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### NVDA · 2026-11-13 · 1日
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）

### NVDA · 2026-11-13 · 5日
- 2026-11-16 · Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes（Forbes，[来源](https://news.google.com/rss/articles/CBMi6wFBVV95cUxNWEdFUWJ0eWdGV2Y4VFZrVEt1dE4zejdOQ3BkVVRDLTBwNFkteExzb2M0YzRQbEZXcVFRUzlDQnVWR2JteUdYbmFDaEk1ZmNzeFFLa0RVZC1nbFhhckl4ZlFXRVphdWFFbVU3NWdGZzBxZHFPNkdEUFVHZ0ZzS3NlcWYtaVUxQmY1amNaS01WSTFYUFpGanNxQ0hsTWNmc01yRFNIZ2I2c3B5aUZ3aGVhcUVmZFRWckZVTVlMenRNdmppUXhhNUo2YklXYU5JbFgtYXJQSmdOb1dDclNxUVF6U3ktbldVVW9ZWmhZ?oc=5)）
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）

### NVDA · 2026-11-13 · 20日
- 2026-11-16 · NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)）
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### TEM · 2026-11-13 · 20日
- 2026-11-30 · Personalis shareholder vote（event-revalidation，无链接）

### CAI · 2026-11-17 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### GEHC · 2026-11-17 · 20日
- 2026-11-24 · What Is GE HealthCare Technologies (GEHC) Signaling With Its RSNA 2026 AI Push?（newswire (Yahoo Finance), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMipAFBVV95cUxNV2pkdlhMaDMzN3otdWQzVjdYbnd2cW9qVjhDSFQtV0tVOXdHN3pacWtxa2ZiUWc5dTJIQlFhamJMQzdXb2VDWXpOdjUtRk5qQzRaMmExcWFla2dHZ2R0b0VndW1VX1U2ZHJKN2pic1ZFX3RVX0Q3T2ExNzhIdHZyRHJZSFFvQmJ4X05jdEZ0V3RxRHNHUS15QmVPdmpCYzNZc2V3cw?oc=5)）

### NVDA · 2026-11-17 · 1日
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）

### NVDA · 2026-11-17 · 5日
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）

### NVDA · 2026-11-17 · 20日
- 2026-11-17 · Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS（PBS，[来源](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)）
- 2026-11-17 · NVIDIA Announces Financial Results for Third Quarter Fiscal 2027（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)）
- 2026-11-17 · NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)）
- 2026-11-17 · NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)）
- 2026-11-17 · Q3 FY2027 earnings and management outlook（event-revalidation，无链接）
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### TEM · 2026-11-17 · 20日
- 2026-11-30 · Personalis shareholder vote（event-revalidation，无链接）

### CAI · 2026-11-18 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### NVDA · 2026-11-18 · 5日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）

### NVDA · 2026-11-18 · 20日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-19 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### GEHC · 2026-11-19 · 20日
- 2026-11-24 · What Is GE HealthCare Technologies (GEHC) Signaling With Its RSNA 2026 AI Push?（newswire (Yahoo Finance), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMipAFBVV95cUxNV2pkdlhMaDMzN3otdWQzVjdYbnd2cW9qVjhDSFQtV0tVOXdHN3pacWtxa2ZiUWc5dTJIQlFhamJMQzdXb2VDWXpOdjUtRk5qQzRaMmExcWFla2dHZ2R0b0VndW1VX1U2ZHJKN2pic1ZFX3RVX0Q3T2ExNzhIdHZyRHJZSFFvQmJ4X05jdEZ0V3RxRHNHUS15QmVPdmpCYzNZc2V3cw?oc=5)）

### NVDA · 2026-11-19 · 20日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-20 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）
- 2026-12-18 · Caris Life Sciences to Present Six Oncology Studies Utilizing Proprietary Multimodal Data at the AACR Annual Meeting 2026（newswire (WFMZ.com), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMiqwJBVV95cUxQNFBmUmN2cDIxT1h0SDlOazRrZTVJb0NvMjB1NkxNbTc5Q0l2Y3ZPam1vZmJ6MVZZLW9BUEpYMWVSMktLbU40NVZYTW8zSHMzV2ROdnBFNnFDa2h4Uk04aVZBMFpuUFZSREpVd05Day03cmFvZDlqN0pHamd4cHFFaXJwWnBvc3MtU2xwS2NMUFlucXo2b29Zc19RLVNPWTA0Umd4bHdWZHIzanY2TUViSFpwbXRfenBlMlI2eGNTcm5jVjVfMHhFYXladlNjMWNqaTJHQ1MtcFVCNC1NREFrdVdVYzNvd0lxV09neTBOQnk3RkMwUVdGdnZHMzZqLTRmQnVST1NoWHNxNU10S3gxSHd4YmZlaDZ2b1k3YkI3eXFZdXhRR0VnZU9vaw?oc=5)）

### CAI · 2026-11-23 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）
- 2026-12-18 · Caris Life Sciences to Present Six Oncology Studies Utilizing Proprietary Multimodal Data at the AACR Annual Meeting 2026（newswire (WFMZ.com), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMiqwJBVV95cUxQNFBmUmN2cDIxT1h0SDlOazRrZTVJb0NvMjB1NkxNbTc5Q0l2Y3ZPam1vZmJ6MVZZLW9BUEpYMWVSMktLbU40NVZYTW8zSHMzV2ROdnBFNnFDa2h4Uk04aVZBMFpuUFZSREpVd05Day03cmFvZDlqN0pHamd4cHFFaXJwWnBvc3MtU2xwS2NMUFlucXo2b29Zc19RLVNPWTA0Umd4bHdWZHIzanY2TUViSFpwbXRfenBlMlI2eGNTcm5jVjVfMHhFYXladlNjMWNqaTJHQ1MtcFVCNC1NREFrdVdVYzNvd0lxV09neTBOQnk3RkMwUVdGdnZHMzZqLTRmQnVST1NoWHNxNU10S3gxSHd4YmZlaDZ2b1k3YkI3eXFZdXhRR0VnZU9vaw?oc=5)）

### NVDA · 2026-11-23 · 1日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）

### NVDA · 2026-11-23 · 5日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-11-23 · 20日
- 2026-11-23 · NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)）
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-24 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）
- 2026-12-18 · Caris Life Sciences to Present Six Oncology Studies Utilizing Proprietary Multimodal Data at the AACR Annual Meeting 2026（newswire (WFMZ.com), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMiqwJBVV95cUxQNFBmUmN2cDIxT1h0SDlOazRrZTVJb0NvMjB1NkxNbTc5Q0l2Y3ZPam1vZmJ6MVZZLW9BUEpYMWVSMktLbU40NVZYTW8zSHMzV2ROdnBFNnFDa2h4Uk04aVZBMFpuUFZSREpVd05Day03cmFvZDlqN0pHamd4cHFFaXJwWnBvc3MtU2xwS2NMUFlucXo2b29Zc19RLVNPWTA0Umd4bHdWZHIzanY2TUViSFpwbXRfenBlMlI2eGNTcm5jVjVfMHhFYXladlNjMWNqaTJHQ1MtcFVCNC1NREFrdVdVYzNvd0lxV09neTBOQnk3RkMwUVdGdnZHMzZqLTRmQnVST1NoWHNxNU10S3gxSHd4YmZlaDZ2b1k3YkI3eXFZdXhRR0VnZU9vaw?oc=5)）

### GEHC · 2026-11-24 · 1日
- 2026-11-24 · What Is GE HealthCare Technologies (GEHC) Signaling With Its RSNA 2026 AI Push?（newswire (Yahoo Finance), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMipAFBVV95cUxNV2pkdlhMaDMzN3otdWQzVjdYbnd2cW9qVjhDSFQtV0tVOXdHN3pacWtxa2ZiUWc5dTJIQlFhamJMQzdXb2VDWXpOdjUtRk5qQzRaMmExcWFla2dHZ2R0b0VndW1VX1U2ZHJKN2pic1ZFX3RVX0Q3T2ExNzhIdHZyRHJZSFFvQmJ4X05jdEZ0V3RxRHNHUS15QmVPdmpCYzNZc2V3cw?oc=5)）

### GEHC · 2026-11-24 · 5日
- 2026-11-24 · What Is GE HealthCare Technologies (GEHC) Signaling With Its RSNA 2026 AI Push?（newswire (Yahoo Finance), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMipAFBVV95cUxNV2pkdlhMaDMzN3otdWQzVjdYbnd2cW9qVjhDSFQtV0tVOXdHN3pacWtxa2ZiUWc5dTJIQlFhamJMQzdXb2VDWXpOdjUtRk5qQzRaMmExcWFla2dHZ2R0b0VndW1VX1U2ZHJKN2pic1ZFX3RVX0Q3T2ExNzhIdHZyRHJZSFFvQmJ4X05jdEZ0V3RxRHNHUS15QmVPdmpCYzNZc2V3cw?oc=5)）

### NVDA · 2026-11-24 · 1日
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）

### NVDA · 2026-11-24 · 5日
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-11-24 · 20日
- 2026-11-24 · Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill（The Hill，[来源](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)）
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-25 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）
- 2026-12-18 · Caris Life Sciences to Present Six Oncology Studies Utilizing Proprietary Multimodal Data at the AACR Annual Meeting 2026（newswire (WFMZ.com), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMiqwJBVV95cUxQNFBmUmN2cDIxT1h0SDlOazRrZTVJb0NvMjB1NkxNbTc5Q0l2Y3ZPam1vZmJ6MVZZLW9BUEpYMWVSMktLbU40NVZYTW8zSHMzV2ROdnBFNnFDa2h4Uk04aVZBMFpuUFZSREpVd05Day03cmFvZDlqN0pHamd4cHFFaXJwWnBvc3MtU2xwS2NMUFlucXo2b29Zc19RLVNPWTA0Umd4bHdWZHIzanY2TUViSFpwbXRfenBlMlI2eGNTcm5jVjVfMHhFYXladlNjMWNqaTJHQ1MtcFVCNC1NREFrdVdVYzNvd0lxV09neTBOQnk3RkMwUVdGdnZHMzZqLTRmQnVST1NoWHNxNU10S3gxSHd4YmZlaDZ2b1k3YkI3eXFZdXhRR0VnZU9vaw?oc=5)）

### NVDA · 2026-11-25 · 20日
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-27 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### NVDA · 2026-11-27 · 5日
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-11-27 · 20日
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-11-30 · 5日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### CAI · 2026-11-30 · 20日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### GH · 2026-11-30 · 20日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### NVDA · 2026-11-30 · 5日
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-11-30 · 20日
- 2026-11-30 · NVIDIA Announces Expanded National Security and Export Controls Compliance Programs（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)）
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### GH · 2026-12-01 · 5日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### NVDA · 2026-12-01 · 1日
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### NVDA · 2026-12-01 · 5日
- 2026-12-01 · Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)）
- 2026-12-01 · NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)）
- 2026-12-01 · NVIDIA Open Models Advance Frontier for Enterprises and Industries（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)）
- 2026-12-01 · NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)）
- 2026-12-01 · NVIDIA and US Technology Leaders Make Agents Faster and Safer（NVIDIA News，[来源](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)）
- 2026-12-01 · The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business（Fox Business，[来源](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)）

### GH · 2026-12-02 · 5日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### GH · 2026-12-03 · 5日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### CAI · 2026-12-04 · 1日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### CAI · 2026-12-04 · 5日
- 2026-12-04 · Caris Life Sciences to Present Featured Research at the 2026 San Antonio Breast Cancer Symposium（newswire (PR Newswire), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi5wFBVV95cUxPdHJKSkEzSFZoRTFsUnFGUG1jamg0dVRUQVdDakxTdjZhQi1md1BKenpielRLWkthU0c5WkhNTG11RkRQNG9PT1hhYWltNHBLNzFjOWpQU0d2eDZFNUktYVFwV1Rvc2dab0piV0dXTFdHZmEtQjdycUVXVlNFTDVHWWF4OXpSRjNNLXpIQlVKanV4NEprdnpUQlQtSWNhd1RmVV82VDNZdVJNT04zaVh2TkpsX3NPd21xeE9KWHBsNGtZNS1IVDkxblBiRXV6NjFFNWc0Z2N1c0E1NHVNc3VxeTR1d29GQ00?oc=5)）

### GH · 2026-12-04 · 5日
- 2026-12-07 · Guardant Health Highlights Depth of Breast Cancer Research with 29 Abstracts at the 2026 San Antonio Breast Cancer Symposium（newswire (BioSpace), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMi9wFBVV95cUxQbFI4OU5TUWNHTFNmQVc2aHdSaldxRDhRYVJsZnBSSXQ1bTRzcUxrN0dkTEY2cmN6ZGlOQVo2OHZTaHFNOU1HZnhlUnhRMVh3UXVUNFItVnlqSVhaUGRobXR5dWlna3JVRFlRTHZ0d3RnSjV0NWhoUDZfUGJTQkFnUkoyOU1aZXdqY2Zfc18wTzlDdjhrUzBWOHpoS0FuZnczTm9ObDVERjZVclo1cVNGX2JsWjZxX2pDMEZtak1YSWZDU2Ffak9aazFpbjF4aG5SVHh5Zy1nM1VHVFc3ZlZvVXNYNUdVSTktQnU0SXVRUnlRay16LWFv?oc=5)）

### NVDA · 2026-12-07 · 5日
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### NVDA · 2026-12-08 · 5日
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### NVDA · 2026-12-09 · 5日
- 2026-12-12 · Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance（Yahoo Finance，[来源](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)）

### CAI · 2026-12-18 · 1日
- 2026-12-18 · Caris Life Sciences to Present Six Oncology Studies Utilizing Proprietary Multimodal Data at the AACR Annual Meeting 2026（newswire (WFMZ.com), not SEC-verified，[来源](https://news.google.com/rss/articles/CBMiqwJBVV95cUxQNFBmUmN2cDIxT1h0SDlOazRrZTVJb0NvMjB1NkxNbTc5Q0l2Y3ZPam1vZmJ6MVZZLW9BUEpYMWVSMktLbU40NVZYTW8zSHMzV2ROdnBFNnFDa2h4Uk04aVZBMFpuUFZSREpVd05Day03cmFvZDlqN0pHamd4cHFFaXJwWnBvc3MtU2xwS2NMUFlucXo2b29Zc19RLVNPWTA0Umd4bHdWZHIzanY2TUViSFpwbXRfenBlMlI2eGNTcm5jVjVfMHhFYXladlNjMWNqaTJHQ1MtcFVCNC1NREFrdVdVYzNvd0lxV09neTBOQnk3RkMwUVdGdnZHMzZqLTRmQnVST1NoWHNxNU10S3gxSHd4YmZlaDZ2b1k3YkI3eXFZdXhRR0VnZU9vaw?oc=5)）
