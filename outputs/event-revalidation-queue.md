# 事件驱动重新验证队列

生成日期：2026-12-24

> 事件只触发重新研究，不会自动改变评级、仓位或创建交易。发布时间、发现时间或as-of不一致的事件会被隔离，不能使Serenity门槛失效。

## 事件日历

| 股票 | 事件 | 日期 | 状态 | 重新检查 |
| --- | --- | --- | --- | --- |
| ABCL | Q3 2026 earnings | 2026-11-09 | evidence-received | earnings_validation, cash_runway, dilution, partner_economics |
| NVDA | Independent board investigation | 2026-11-10 | evidence-received | management_governance, reputation_risk, counter_thesis |
| NVDA | CEO transition and permanent successor search | 2026-11-12 | evidence-received | management_governance, counter_thesis, earnings_validation |
| NVDA | Q3 FY2027 earnings and management outlook | 2026-11-17 | evidence-received | earnings_validation, valuation, customer_dependency, cash_generation |
| TEM | Personalis shareholder vote | 2026-11-30 | overdue-awaiting-evidence | integration_execution, data_chokepoint, valuation |
| TEM | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, valuation, cash_generation |
| SDGR | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, hosted_margin, cash_runway |
| RXRX | REC-4881 FDA path | 待公布 | unscheduled | clinical_validation, regulatory_path, valuation |
| RXRX | REC-1245 expansion data | 待公布 | unscheduled | clinical_validation, cash_runway, falsifiers |
| ABCL | ABCL575 top-line data | 待公布 | unscheduled | clinical_validation, platform_validation, falsifiers |
| CERT | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, software_growth, customer_dependency, valuation |
| NTRA | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, cash_generation, test_volume, valuation |
| NTRA | Diagnostic coverage and regulatory updates | 待公布 | unscheduled | customer_dependency, regulatory_path, falsifiers |
| SOPH | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, cash_runway, customer_dependency, valuation |
| GH | Q4/FY 2026 earnings | 待公布 | unscheduled | earnings_validation, cash_generation, test_volume, valuation |
| GH | Shield coverage and regulatory updates | 待公布 | unscheduled | customer_dependency, regulatory_path, falsifiers |
| GEHC | FDA AI imaging device additions | 待公布 | unscheduled | chokepoint_evidence, customer_dependency, earnings_validation |
| GEHC | AI product adoption and imaging growth update | 待公布 | unscheduled | earnings_validation, pure_play, customer_dependency |
| RDNT | DeepHealth FDA device additions | 待公布 | unscheduled | chokepoint_evidence, multi_node_control, customer_dependency |
| RDNT | DeepHealth revenue and imaging integration update | 待公布 | unscheduled | earnings_validation, pure_play, cash_generation |
| ISRG | AI-enabled surgical workflow authorization | 待公布 | unscheduled | chokepoint_evidence, multi_node_control, customer_dependency |
| ISRG | procedure growth and recurring instrument revenue | 待公布 | unscheduled | earnings_validation, customer_dependency, valuation |
| IQV | AI clinical-development customer adoption | 待公布 | unscheduled | customer_dependency, chokepoint_evidence, multi_node_control |
| IQV | technology and analytics growth update | 待公布 | unscheduled | earnings_validation, pure_play, valuation |
| HTFL | commercial adoption, reimbursement and cash update | 待公布 | unscheduled | earnings_validation, customer_dependency, cash_generation, valuation |
| HTFL | FDA and CPT/reimbursement update | 待公布 | unscheduled | chokepoint_evidence, customer_dependency, counter_thesis |
| CBLL | hospital adoption, recurring revenue and cash update | 待公布 | unscheduled | earnings_validation, customer_dependency, cash_generation, valuation |
| CBLL | FDA and Medicare NTAP update | 待公布 | unscheduled | chokepoint_evidence, customer_dependency, counter_thesis |
| CAI | molecular profiling volume, pharma revenue and cash update | 待公布 | unscheduled | earnings_validation, customer_dependency, cash_generation, valuation |
| CAI | biopharma data and companion diagnostic adoption | 待公布 | unscheduled | customer_dependency, chokepoint_evidence, multi_node_control |

## 待重新验证任务

### NVDA · 85/100
- [NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：leadership, governance
- 信息可用：2026-11-17T21:46:55.510620+00:00；最早进入研究：2026-11-18
- 日期校验：verified-ordering
- 重新检查：counter_thesis, earnings_validation, management_governance, reputation_risk
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：leadership, governance；官方或监管来源

### NVDA · 80/100
- [NVIDIA Announces Expanded National Security and Export Controls Compliance Programs](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：integration
- 信息可用：2026-11-30T19:00:12.067580+00:00；最早进入研究：2026-12-01
- 日期校验：verified-ordering
- 重新检查：integration_execution, valuation
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：integration；官方或监管来源

### NVDA · 75/100
- [NVIDIA Announces Financial Results for Third Quarter Fiscal 2027](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)（公司一手发布）
- 同一事件的报道：7 篇；[Yahoo Finance](https://news.google.com/rss/articles/CBMiqwFBVV95cUxOUGhYaS1ZSloxYlVnRV9hQ0MyWVdfZU44cnI3dmRqRXAwSURBS2VxeGJZcExTV003YUxoMjNrelRscG9mWGVZM19yRmpRN0JhU09OWWc1bUZYZU1vRlBFeG0xM2VfVGRiLXBIS0lwZTZLd0ZBaldWVVJUS05BWU1sQkdFTU1yM3lIaTMzVnh3cVo0MmpRS2s3WDFmbGpTNzhWaVdGdlB0LW9JVUE?oc=5)；[CNBC](https://news.google.com/rss/articles/CBMiiwFBVV95cUxQUDhQMU5rWGhWemtOTG9CLWY2Q0tCWVVJejRxYU50bXo0U3N5cFE1R0JkQWpPN3RvakZtOERpVk5WSmJIbVlfaVlfTGdZY001TWRqV1ZaTk5yME5TdVQyek81TXVza2REZFNfRnJ5LW9rUmNRT21wNy1FVEZBdUlZaGdINXVqdlkzSzlz0gGQAUFVX3lxTE1hOFNxWkE1WDFjYTgzQVNPNE9MUEIwSmwxazl1QXlpaEo5SGlfSUVJdFJFWjZ4eGF6cXVVQkhoRU5pTmpJVF9jMFJEYjVabW9BMU5Fc0lpNGVXbURhVU4zLTlVQ1E4S0ZRX3hubnRDN0l3QThkS3NienJxZm9oT1BYMUk3M25wZ3lNbDZaY1RTSg?oc=5)；[CNN](https://news.google.com/rss/articles/CBMilAFBVV95cUxQX05adF9NVmRmbVFrTEE1NmZfMXhnYkNPbzl6WEd2Q0tfMkY3eEdZNmZDcUJtdlhqYURpRDZXTkQ4eWJBcXpDaFdGRGl0cjhUN010akJOdm1IdDZla2ZmUjZmbkdEOF9BeXY5WXlCbk15VGFud0o5Q0J3WjlOVlRveUpKZlg0VEk0dVlDa0JpTmhXRS1y?oc=5)；[The New York Times](https://news.google.com/rss/articles/CBMihAFBVV95cUxNdFFIYV9qR0U3Q3Q5bFNVM2VscDYtYU01YkxpSDFVRUkxNkYyX0l1NlNDYmRDU25NaHhJR0JvV0tnMDQxRHBvYkx5Y21WaDVwVDA5MjdaNndERWNmZlp2dzVIdm8ySG40RzJRWGVfY1RCdTNkd2NmVlN2Q3JURVpfNWptNDk?oc=5)；[CNN](https://news.google.com/rss/articles/CBMilAFBVV95cUxQX05adF9NVmRmbVFrTEE1NmZfMXhnYkNPbzl6WEd2Q0tfMkY3eEdZNmZDcUJtdlhqYURpRDZXTkQ4eWJBcXpDaFdGRGl0cjhUN010akJOdm1IdDZla2ZmUjZmbkdEOF9BeXY5WXlCbk15VGFud0o5Q0J3WjlOVlRveUpKZlg0VEk0dVlDa0JpTmhXRS1y?oc=5)；[SiliconANGLE](https://news.google.com/rss/articles/CBMiqgFBVV95cUxOWFUzTFFzeW1OQi11OGFDaWVXdkhYUzJDXzY4Tk9IWklxU1dXSjcybk5wWkRpQ0UtZk9ZYmRfYjFwMmJBUXloMXlFbDRoSmRWcXlsRE1EaWJkOG45LUhQWWx1WE1kQndhME5sbm1pRFh6SEtZVGYxQ0U1UmdGQy0xa1pPWUpMOGNjWjRoS0lldVhkY2JWMWpxcURFOEQ0OXBJS2dJZkJfV0h3Zw?oc=5)
- 事件类型：earnings, clinical, partnership, financing, integration, leadership
- 信息可用：2026-11-17T21:46:55.510325+00:00；最早进入研究：2026-11-18
- 日期校验：verified-ordering
- 重新检查：cash_generation, cash_runway, clinical_validation, counter_thesis, customer_dependency, dilution, earnings_validation, falsifiers, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 触发原因：产品名 + 公司名匹配；股票代码直接匹配；重大事件关键词：earnings, clinical, partnership, financing, integration, leadership

### NVDA · 70/100
- [Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)（公司一手发布）
- 同一事件的报道：2 篇；[Barchart.com](https://news.google.com/rss/articles/CBMiigJBVV95cUxPVjhFV25qTkx1YnVKRXoxY0lKZkNWZWhtd3JUZ3VnRUlsZkNiNkpIOThmVFVqbnBjczgxVnY3TnQ2Z0FRcWMtRUQ2LTE2X0hnaXZVcHBVMm9mU0lyZEhMMV9KaDRCNnhYSEtVWkxQQ21vaGVtYVVHbFAyQTB5YklzbnA0eTJ4eWotSUJnaFZYTnVDN1lQUDVleWVSRjFnMjRfbnZjVHFmckZ5LUpIU25LUmFPQUhxOF9SbFN3cVdRMnAwbTNWUUI1RFlpZjVCQkFwWXRlTlZWUW1GS04wMGJNR2h4MVBuTWg0NzFKYkRCcXN3UTZMYmRWUUpFYmpWRDdLVlFIazQyaVdjUQ?oc=5)
- 事件类型：partnership, financing
- 信息可用：2026-12-01T17:35:57.289758+00:00；最早进入研究：2026-12-02
- 日期校验：verified-ordering
- 重新检查：cash_runway, customer_dependency, dilution, partner_economics, valuation
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：partnership, financing

### NVDA · 70/100
- [Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill](https://news.google.com/rss/articles/CBMimgFBVV95cUxPS2RhQmxVTmItNkxnR1ZiYzFUWm10MGhsNS1tc0ZxLU81RGRteDBPanZMemFybkxOQUw0MFdSOHVVQnJxSDQtS2NRaGpuTkFHTF9KMGFLWGhHcXYyUno4V2xKNHFvUmlScFpkU1U0MnRiOXJFNjNpTFd5S0JKMkw5MkRiOE5vMkZpRS14YXJ5WTdybTdjWHdmVzRB0gGfAUFVX3lxTFBXLTFGazlhY2hQTDB2aXAyYUVQc1RHTWI0MHpzRUM5UGVvYnlhSThhd0pnVlg1RDlMODY3bXZiN3puM1FDRHAybHNBenFDa0FfWGFPREM4TmZQTllSRm1YdG9ER2x0SXFKcGRLancwVGV4QjlIV0RJY1hFOHFCY0xHMjkwbjk4bGhQT291eFNxRWxvUEFLNVRwcFdTUUpHUQ?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：1 篇
- 事件类型：reputational
- 信息可用：2026-11-27T19:51:44.757554+00:00；最早进入研究：2026-11-30
- 日期校验：verified-ordering
- 重新检查：counter_thesis, management_governance, reputation_risk
- 触发原因：公司名称直接匹配；重大事件关键词：reputational；官方或监管来源

### NVDA · 70/100
- [NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)（公司一手发布）
- 同一事件的报道：3 篇；[Yahoo Finance](https://news.google.com/rss/articles/CBMimAFBVV95cUxQOXN0TUVMd3I0Sy1tTVg2RkdxSjlaSzRqS0h5VEFab1VmajZ3Z2xTWUhOSjN3TDIzSWZpOGRnclc2NXFaRGdjT25TNzhlZ09pN05KeDF6SEhFMkpXWEI4THRZa2NDc011TjhlRTc1ZENkU3dTTjRNS3RMOTluaUY1MmhIRHRLVnRyVDFUZkhqcGM4YmZMem45cg?oc=5)；[CBS News](https://news.google.com/rss/articles/CBMihAFBVV95cUxNWTN3bmdNV3NVS2liaHp3a1BkWlQweUhxc0ZQT0Z1RTItR3dLTzd0OXU4SktsZ1lpRmNWMmloVS1NeFZoTFA4Sm5qcUc3MnpZU3hGTjJsUEpDZUlIQlVxTEY3ajlJU2hyX19GU0JFLTdmLXNsRHl1UnFzUmZJSVNVcjJKdE0?oc=5)
- 事件类型：leadership, governance
- 信息可用：2026-11-23T18:15:17.000793+00:00；最早进入研究：2026-11-24
- 日期校验：verified-ordering
- 重新检查：counter_thesis, earnings_validation, management_governance, reputation_risk
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：leadership, governance

### NVDA · 70/100
- [Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNY0IwMTh0cnVtSFEtamprcXFCbWJISEc3ZE5EcHBWODdYa1NMOXRCb05za2NDVUVGTHNiR3g4cnBnbE02VkZKMU81dnFMa3pTRmgyWWhXQklJRGh2Um9PZzJRUzFJWjB1RFNzMkx1dEtTVGY2RnRGMkdoU3FqdkFwbkJmcGRLaDZvUnIxeVhTamtNMTh1amZHbFhMMjE4c3J3akNld2lld0ROZ2F0am50WnhwSXhURkpuNTdwdDFFa3FDelU?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：1 篇
- 事件类型：reputational
- 信息可用：2026-11-18T22:07:31.593211+00:00；最早进入研究：2026-11-19
- 日期校验：verified-ordering
- 重新检查：counter_thesis, management_governance, reputation_risk
- 触发原因：公司名称直接匹配；重大事件关键词：reputational；官方或监管来源

### NVDA · 70/100
- [NVIDIA Announces CEO Transition](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)（公司一手发布）
- 同一事件的报道：5 篇；[CNBC](https://news.google.com/rss/articles/CBMif0FVX3lxTE5EcnlNdzFRY2RtTFNiaVYxeFhDSnJIck5qckxaeE4wLVRVYWFFSkZoc2tJNjRmLWxXSGxQMXFuYi1YeHpYbGNjOW5CMy1rNHNTaDlCWEpfUEpvYkprUEVkZjBJTTl6SmZRLWtNd1B3czh3ckl2ejlYcHFUN1FUODTSAYQBQVVfeXFMUHpzWXc5ZVl0T3JVSHlPT3NGUzh2cTFtd1hVbjRqbFNDQm5CclZwSmgtQ0I0akV6WHExSG9iZHptd0MxZ1RTOVhQYjlHbHNid2g3M0docFZBMmVCWGRjSzdIZjlFbFE1V3JjVHkyUmcxQWxFaDNsTHl2UUxHMTVxTlNvcDF2?oc=5)；[CNBC](https://news.google.com/rss/articles/CBMiiAFBVV95cUxPWjJRY2daaGR0MlE5NzU0bndocWZPVF9qODRlRlBzUUVLN1dyNkE2VXlJeUdGanF2NkQ5OGVZMmJTYk9xY244NU9sUHppeFU2dVlHcVRwWFptNG9CSUN6ay1Ic3NVdFJRZTNkY05nQzJJUFJsSVp1N21LRElnSHotZmZyYVR2a25v0gGOAUFVX3lxTE5Ldzk4eUYyX0FWR3NfeDhpME5oOW5oSTZCQmFsUDFyMGUyRjZLSmJsOE0wYVlrRVFsZldKbDEzd0JIUVRTMlkwYXFLZFFBSTl1UXo3c2N2VUJPbjRHeURyRHpKbVpWMHI1d1NHMURuZFJJY1FOM1l2MHlVM2o5Vkl5eU9WSGdZT0piQXBwaWc?oc=5)；[CBS News](https://news.google.com/rss/articles/CBMihAFBVV95cUxNWTN3bmdNV3NVS2liaHp3a1BkWlQweUhxc0ZQT0Z1RTItR3dLTzd0OXU4SktsZ1lpRmNWMmloVS1NeFZoTFA4Sm5qcUc3MnpZU3hGTjJsUEpDZUlIQlVxTEY3ajlJU2hyX19GU0JFLTdmLXNsRHl1UnFzUmZJSVNVcjJKdE0?oc=5)；[Yahoo Finance](https://news.google.com/rss/articles/CBMi4AFBVV95cUxQZzNYVy04Z1l4VlFPaDZDbW5wb0M2d1RTbFJVaWEwTGdSU0oxZkM5UG1aWlkzaVFIZGE5ZmpnaE5EOWZXdnl3Y3dYWmZrZ3l0Q2ItUU5EU1o4dHhYczFuRElaV2ZhcGNhVWlqTkdiWGIwUzNCVG5yRzR0VXJHMVlFT2xmX3ZzbU9SVEdrYzJBczh1eFZPYnduVXNCY21YOE9SMS1jRUtCdnRIckt4VkttOFRrZzNMLWhFUFRyc1k3dkhHMDJNbUFGLWtldmtOcENSbFpXYkNfSFFjRWFJdTFJVg?oc=5)
- 事件类型：earnings, leadership
- 信息可用：2026-11-13T14:14:57.120196+00:00；最早进入研究：2026-11-16
- 日期校验：verified-ordering
- 重新检查：cash_generation, cash_runway, counter_thesis, customer_dependency, earnings_validation, management_governance, reputation_risk, valuation
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：earnings, leadership

### NVDA · 65/100
- [NVIDIA and US Technology Leaders Make Agents Faster and Safer](https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：partnership, integration, governance
- 信息可用：2026-12-02T15:49:09.807677+00:00；最早进入研究：2026-12-03
- 日期校验：verified-ordering
- 重新检查：counter_thesis, customer_dependency, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：partnership, integration, governance

### NVDA · 65/100
- [NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout](https://nvidianews.nvidia.com/news/nvidia-expands-commitments-with-supply-chain-partners-to-support-ai-infrastructure-buildout)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：partnership, integration, leadership
- 信息可用：2026-11-18T22:07:32.773155+00:00；最早进入研究：2026-11-19
- 日期校验：verified-ordering
- 重新检查：counter_thesis, customer_dependency, earnings_validation, integration_execution, management_governance, partner_economics, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：partnership, integration, leadership

### NVDA · 65/100
- [Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey](https://news.google.com/rss/articles/CBMi2wFBVV95cUxQbFpyOHl5Wjh4NXVBZzF6WkpLS3VxNjBhcGw5NGFCM05RRDZXa1p6ZTE1WlNCSlZiMWZzTzJtaWk4X1pLRmtxSk4zWHZJRzNUbnEyajlhUVl3VXZhTTJaX0R3QUYxMWtGVVplQ0dJTHFXUUFVMVFMd2psSklhZjhjR0ZXZ0JYcmd2MG9uNVJSdHM0a2M2TGppMVJqd0dIRU02SHRxTlNhTEFKSkEzMW8xRFJkeHhsdUZDbHJTcG14aHY3bENNXzM1Nm1zTTVtWFhvOHU1NVZVb2tNYU0?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：1 篇
- 事件类型：integration
- 信息可用：2026-11-03T14:44:58.023943+00:00；最早进入研究：2026-11-04
- 日期校验：verified-ordering
- 重新检查：integration_execution, valuation
- 触发原因：公司名称直接匹配；股票代码直接匹配；重大事件关键词：integration

### NVDA · 60/100
- [Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxNUVdpLTN2OGtDTDNzM0ZPaTRRV3lOWGowdHM3UzBZelZJWW1JQmtHX3JOU2RjLTg1VVpOVmlCRGhUd3QwTmFmUEZLRTctS1dVR25mMER4cFBYMU5LUXJ1VlM3cW5ENkFQZUlrZEJIZVkxOG1DTzl2X3EtUjR3MXlnUlNwSFVYc1pweEJCMjRmQUpBanU5Y0dFbDVrLTI?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：2 篇；[Fortune](https://news.google.com/rss/articles/CBMinAFBVV95cUxOdG90MEVqZmRNY1ZWSnQ1d2dXckRURzd2SXVpSnZKeGNYQkxxYlEtU2hhdHphOEQ5UHYteUdaeVh1dlBKOFdOZGl4azhzOWVON0wweG1aMUJhSm9EVFN0dVhCcDgycThZcllFNV9ZdGtpcnNPUk9DeHEyelpmUDRRc2d1d3A1elFaLTJaeFltbzRNZTctVFl6amM5T0E?oc=5)
- 事件类型：leadership, reputational
- 信息可用：2026-12-14T18:56:37.127328+00:00；最早进入研究：2026-12-15
- 日期校验：verified-ordering
- 重新检查：counter_thesis, earnings_validation, falsifiers, management_governance, regulatory_path, reputation_risk
- 触发原因：公司名称直接匹配；重大事件关键词：leadership, reputational

### NVDA · 60/100
- [The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business](https://news.google.com/rss/articles/CBMivwFBVV95cUxQaXZEdkg2c205UDNYMmU0V29iSFR1VTFmcVdseldyMTNwVGd6czBvSkNsNVZ6dWJFQ2t2cnZrRElmZnFGdGdsQ2ViRjN5R3RCVXlRejBsSTNva25OSkxjZWlYcEhWM1VGU2RnN3JYcWJJSmZKSmtKMUpORElPZjJvWEJOTzB0UTN4NjBfbGVydWF6djFTYUFpUkREWW4zZnBoanlUNE81eXJ2LVNjb2NsWVB1cGt3d19TNlFhSXVDRdIBxAFBVV95cUxOajdDaVA2OFR1YXF6emVxZE1lWVl3UzFCYTQ4ejVFWlhReHZrU2RFdVh4NE1KSS12VmRWSjQ1Q1VRaUVyMU5jbTV5TmhBZFN2VFhwX0dzYlpTLTE1RVFEbklQRno0b2dEMi0xWnhUWldDTFFDX2JYblRsQVBmQ3A3eDJuSjNEQVlMV1FLMS1WNDlXUi1OTjYtRXhoMndVQlJ2WklESDRiajZMRlZTcS14RFdIRjZXdFUzNDljUmU4cGdlUGlF?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：4 篇；[AP News](https://news.google.com/rss/articles/CBMirwFBVV95cUxOMXV5YnFkUE10NXl3SjktNHV6dmVoeVBkd3puRjl3V3F1TVM3NVhFNWxHSnY5ckJHNkdfeFA2MEN0R1Y3UVduaUZuZWdDOXRKTll4UkhJLWhlMnRpTE9DWC0wVXFVb1UySmdXYjh4WW1Vd1oteWtScGREOHhUSHBjTEUzUnQ4ajlGQjZnalNtYmxkeU5DSkpVVTNHOUx5QjRLaXFEcFhhZ2NLZm5Ca2d3?oc=5)；[CBS News](https://news.google.com/rss/articles/CBMihwFBVV95cUxOQU94UUJFM09SVlp0NjNZdVllYXh5cVhQcVlSX3lqX3B5bjBxdktEdjdhSzRkWVpDQjdQZWFfVWV0eGs0T1lVOEZ2M0FHWnV6eXNvdENaRm0xZlpWNGEyUnJuQVR2NWJ5VWFtTjBZbjR3cUgyY3JKT3FFOGo1ckJoeGZ3aERva1U?oc=5)；[The New York Times](https://news.google.com/rss/articles/CBMilAFBVV95cUxPd3VPQ2o0UEZUOUJNeWlFVXQ0VzVFSjR5bnFpYXdQZHY3eDBLejhEd01YM3NQUndHa3cycVo5TV9JV1doZ3U0cUJPLXJkZEg2QUtGajNvMExieVd4ZXQyWkppS2J2Z0hUeHdVZlZwaUpiLXE3X05aaWNYck9BZUpzbXoyQkx2SWVNY3VQWklOS0EtT1M5?oc=5)
- 事件类型：leadership, reputational
- 信息可用：2026-12-02T15:49:09.405468+00:00；最早进入研究：2026-12-03
- 日期校验：verified-ordering
- 重新检查：counter_thesis, earnings_validation, falsifiers, management_governance, regulatory_path, reputation_risk
- 触发原因：公司名称直接匹配；重大事件关键词：leadership, reputational

### NVDA · 60/100
- [NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers](https://nvidianews.nvidia.com/news/nvidia-and-partners-expand-us-manufacturing-create-jobs-and-invest-in-american-workers)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：earnings, integration
- 信息可用：2026-12-01T17:35:57.291103+00:00；最早进入研究：2026-12-02
- 日期校验：verified-ordering
- 重新检查：cash_generation, cash_runway, customer_dependency, earnings_validation, integration_execution, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：earnings, integration

### NVDA · 60/100
- [NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：partnership, integration
- 信息可用：2026-12-01T17:35:57.290793+00:00；最早进入研究：2026-12-02
- 日期校验：verified-ordering
- 重新检查：customer_dependency, integration_execution, partner_economics, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：partnership, integration

### NVDA · 60/100
- [NVIDIA Open Models Advance Frontier for Enterprises and Industries](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：earnings, partnership
- 信息可用：2026-12-01T17:35:57.290633+00:00；最早进入研究：2026-12-02
- 日期校验：verified-ordering
- 重新检查：cash_generation, cash_runway, customer_dependency, earnings_validation, partner_economics, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：earnings, partnership

### NVDA · 60/100
- [NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing](https://nvidianews.nvidia.com/news/nvidia-announces-collaboration-with-ibm-and-fermi-national-accelerator-laboratory-to-launch-quantum-classical-codesign-platform-plus-error-correction-breakthrough-to-advance-practical-quantum-computing)（公司一手发布）
- 同一事件的报道：1 篇
- 事件类型：partnership, integration
- 信息可用：2026-11-17T21:46:55.511466+00:00；最早进入研究：2026-11-18
- 日期校验：verified-ordering
- 重新检查：customer_dependency, integration_execution, partner_economics, valuation
- 触发原因：公司名称直接匹配；重大事件关键词：partnership, integration

### NVDA · 60/100
- [Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times](https://news.google.com/rss/articles/CBMi5wFBVV95cUxNaGctWjNodnZlbGFEYmQzZGEtN3hCeFhOeG4weUtJTGVsVGI2YUFVeVRfME9OZ3FtUmgtU0RUWGRrOFVBb2dMckhOVjRLY0NDQ09ST0lnZXBzSHdvdTYyeFVCYlltXzA0UWliMmVoelFIejJTZXk0Y1BWYXpLbjNDSXd1XzZOM0k4cjVjVGFSdXFvVDFvVkRRcFR0LWlpV2ZJOTVzcmdFZUxOVDI1cTFfazZEeEdEd0FCVmhLYzJidkRvU2NJd1VmdHNzeVU3Y2NCM0kyb0cyN29NLUVjbWpHMWV3ejlIZW8?oc=5)（媒体报道，无对应公司发布）
- 同一事件的报道：1 篇
- 事件类型：governance, reputational
- 信息可用：2026-11-20T20:46:45.823947+00:00；最早进入研究：2026-11-23
- 日期校验：verified-ordering
- 重新检查：counter_thesis, management_governance, reputation_risk
- 触发原因：公司名称直接匹配；重大事件关键词：governance, reputational


## 日期异常隔离

- NVDA · [S&P downgrades Nvidia credit rating over Jensen Huang scandal - South China Morning Post](https://news.google.com/rss/articles/CBMiyAFBVV95cUxQX1lWSFYtTTBMMDZUMjJOODdFVFBkVGU4ZHpmblV1UmFYMDFoY09aRHhmQmlSclQ2ZUlzS1dXREFlNUZJUHNpUFdrUEZTUHFDUW9TTElXT2Y0LTh1cDB2UDRfMDFwTFc3Q0s2MUpzemdRUU50ekcxOEo2MUJaZDEwcjA2WmE3eERwcEJzWHpOWFhTaEJpQWJvMklMYWtLT2J2ZHhTQUtoeVBIT1NueWNNZkJVYzRYVU5fN2FxOUlEdUJqbjZtQThVOdIByAFBVV95cUxPeTV1cDhMbnlGcjQzaG4yVkhCYk1uRWppOXZvU2hTZ0h1WEdpdkd5SXV4T0xQajhNcFlBSmxjd09fWF90VTR6cER0TXJrSmwzVjRIUHRYMXgxdVhGd0Fkb3lqazdDdHlVS2x5YzhxMFZhR1BzVnJCTk96NU9pd2VWSGxwNUlRX2liYXhFczR5dGlMam01Qy10X0VGUFo1elVtUG9XMTNWRW9EWm5QVjBUa2p3aHM0TmFseVBpRklWaE03cmt4dUVKaQ?oc=5) · discovered-after-as-of
- NVDA · [Nvidia May Have a Big Problem (And No It Has Nothing to Do With the Jensen Huang Scandal or Violating Export Controls) - The Motley Fool](https://news.google.com/rss/articles/CBMi8AFBVV95cUxPaEpabmsyVWVDUERlcjI1RjEtMC1nX1JQMEozTHNjcW9LcjdSX2wxd0I0MjNOX2x5U2ZudWNrMHhTbWxtaF9RZUtkMm9nWWFQTUxONi1CXzZ3X0pUd1dQZEZpUDlqVHJfWWxhY2JDUjBEM3RFMURKakxtNmtPNU5LRV9sQWVwQkZsM1pucnEwR2xKdVgyUWV4aERzeVFkdTdkdEJTbU9taElSazBwNnpTSm1tSnJqME1IdmQyd0ltMWxIWHNmV3c3UHE5NEdYSUhmYkhKeFFmSlpHM1ItZTBwMXh5eHAzWFlxcE5Mdl9pcHk?oc=5) · discovered-after-as-of
