# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 25 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.023396` → `0.00361`
### SDGR
- `forecastReturn`：`0.054776` → `0.03377`
### RXRX
- `forecastReturn`：`0.011503` → `-0.043373`
### ABCL
- `forecastReturn`：`0.003623` → `-0.003175`
### CERT
- `forecastReturn`：`0.026588` → `0.029351`
### NTRA
- `forecastReturn`：`-0.005712` → `-0.024019`
### SOPH
- `forecastReturn`：`0.016486` → `0.047895`
### GH
- `forecastReturn`：`0.013868` → `-0.003889`
### GEHC
- `forecastReturn`：`-0.018763` → `-0.00265`
### RDNT
- `forecastReturn`：`0.009433` → `-0.005198`
### ISRG
- `forecastReturn`：`-0.004836` → `-0.009141`
### IQV
- `forecastReturn`：`0.0207` → `0.00622`
### NVDA
- `completenessScore`：`17` → `22`
- `forecastReturn`：`0.082423` → `0.063068`
- 关联事件：NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：NVIDIA Announces Expanded National Security and Export Controls Compliance Programs；影响门槛：integration_execution, valuation
- 关联事件：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027；影响门槛：cash_generation, cash_runway, clinical_validation, counter_thesis, customer_dependency, dilution, earnings_validation, falsifiers, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Announces CEO Transition；影响门槛：cash_generation, cash_runway, counter_thesis, customer_dependency, earnings_validation, management_governance, reputation_risk, valuation
- 关联事件：Jensen Huang Is Back as Nvidia CEO. His $500 Billion AI Financing Plan Still Hasn’t Deployed a Single Dollar. What It Means for NVDA Stock. - Barchart.com；影响门槛：cash_runway, dilution, valuation
- 关联事件：NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout；影响门槛：counter_thesis, customer_dependency, earnings_validation, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey；影响门槛：integration_execution, valuation
- 关联事件：NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times；影响门槛：counter_thesis, management_governance, reputation_risk
### HTFL
- `forecastReturn`：`0.005266` → `0.013835`
### CBLL
- `forecastReturn`：`-0.044579` → `-0.027278`
### CAI
- `forecastReturn`：`0.027915` → `0.015688`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | +0.36% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +3.38% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +2.94% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -2.40% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -4.34% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +4.79% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | -0.39% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -0.32% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -0.27% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | -0.52% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -0.91% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.62% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | +6.31% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +1.38% |
| CBLL | None | research-ready | 95 | premium; execution-sensitive | high | -2.73% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +1.57% |

## 决策引用记忆

- **TEM：** `mem_e10397323da2`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_cbcd0cf30861`, `mem_04431540b118`
- **SDGR：** `mem_83d09ddc4d8e`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_fa46c144476a`, `mem_df6ae9764286`
- **CERT：** `mem_6cff4120b6c5`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_434890d6d443`, `mem_46a80fa39151`
- **NTRA：** `mem_7a1c33c8062d`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_702d93084d87`, `mem_d9cb166e0b20`
- **RXRX：** `mem_8ed20ea3196e`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_05b1c052c74d`, `mem_9019edb9c7a7`
- **SOPH：** `mem_b5b49806be3c`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_6bbd0b890a51`, `mem_3481fe9f0d45`
- **GH：** `mem_e391d3488e1b`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_eb567c1b5995`, `mem_7d68722d31d4`
- **ABCL：** `mem_ae2f90a753b5`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_4735a11e0660`, `mem_f459a6a4da6f`
- **GEHC：** `mem_c46a7e1465dd`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_d4005c8e4766`, `mem_06333bdfa680`
- **RDNT：** `mem_756944d04d69`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_9d31ef0d5043`, `mem_45ece6581a82`
- **ISRG：** `mem_c11fa05abdbe`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_6129bac49ae5`, `mem_323116f2672f`
- **IQV：** `mem_49074207b2e3`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_8c3af89c2719`, `mem_dd58f9d0b2e8`
- **NVDA：** `mem_b9af36e519a1`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_7f9b383aa469`, `mem_d6431821612b`, `mem_88f578f1fdf0`, `mem_811c04bf0ce0`, `mem_90d4523b3386`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_bee2e7052802`, `mem_990b46dca672`
- **HTFL：** `mem_0d0e4fc1538c`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_d3fa192b3ff7`, `mem_8c03b4b2328e`
- **CBLL：** `mem_fee079e7d26a`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_3dbf3f3a96fa`, `mem_45a91773ebf3`
- **CAI：** `mem_3499b537ae65`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_c9133a12e911`, `mem_014fef05ea16`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +4.35% | +3.66% | +4.54% | +3.99% | 是 |
| TEM | 5 | +8.10% | +1.79% | +4.37% | -5.38% | 是 |
| SDGR | 1 | +5.06% | +4.38% | +5.25% | +4.70% | 是 |
| SDGR | 5 | +10.87% | +4.57% | +7.15% | -2.60% | 是 |
| CERT | 1 | +2.37% | +1.69% | +2.57% | +2.01% | 是 |
| CERT | 5 | +6.05% | -0.25% | +2.33% | -7.43% | 是 |
| NTRA | 1 | +4.76% | +4.07% | +4.95% | +4.40% | 否 |
| NTRA | 5 | +16.16% | +9.86% | +12.44% | +2.69% | 是 |
| RXRX | 1 | +8.30% | +7.62% | +8.50% | +7.94% | 是 |
| RXRX | 5 | +18.59% | +12.28% | +14.86% | +5.11% | 是 |
| SOPH | 1 | +1.77% | +1.08% | +1.96% | +1.41% | 是 |
| SOPH | 5 | +6.51% | +0.21% | +2.79% | -6.96% | 是 |
| GH | 1 | +4.68% | +4.00% | +4.87% | +4.32% | 是 |
| GH | 5 | +12.80% | +6.50% | +9.08% | -0.67% | 是 |
| ABCL | 1 | +1.43% | +0.75% | +1.63% | +1.07% | 是 |
| ABCL | 5 | +12.80% | +6.49% | +9.07% | -0.68% | 是 |
| GEHC | 1 | -1.42% | -2.10% | -1.22% | -1.78% | 是 |
| GEHC | 5 | +3.19% | -3.11% | -0.53% | -10.28% | 是 |
| RDNT | 1 | +1.41% | +0.73% | +1.61% | +1.05% | 是 |
| RDNT | 5 | +5.90% | -0.40% | +2.18% | -7.57% | 是 |
| ISRG | 1 | -0.06% | -0.74% | +0.14% | -0.42% | 是 |
| ISRG | 5 | +6.98% | +0.68% | +3.26% | -6.49% | 是 |
| IQV | 1 | +2.57% | +1.89% | +2.77% | +2.21% | 是 |
| IQV | 5 | +3.45% | -2.86% | -0.28% | -10.03% | 是 |
| NVDA | 1 | -0.01% | -0.70% | +0.18% | -0.37% | 否 |
| NVDA | 5 | +17.04% | +10.74% | +13.32% | +3.57% | 是 |
| HTFL | 1 | -1.58% | -2.27% | -1.39% | -1.94% | 否 |
| HTFL | 5 | +1.05% | -5.26% | -2.68% | -12.43% | 否 |
| CBLL | 1 | -1.22% | -1.90% | -1.02% | -1.58% | 是 |
| CBLL | 5 | +10.17% | +3.86% | +6.44% | -3.31% | 是 |
| CAI | 1 | -0.17% | -0.85% | +0.03% | -0.53% | 否 |
| CAI | 5 | +2.33% | -3.97% | -1.39% | -11.14% | 是 |
