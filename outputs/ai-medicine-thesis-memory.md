# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 26 个不同状态快照；本次 16 家发生变化，共 19 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.00361` → `-0.019332`
### SDGR
- `serenityDecision`：`research-ready` → `revalidate`
- `completenessScore`：`90` → `50`
- `forecastReturn`：`0.03377` → `-0.007025`
- 关联事件：NVIDIA and US Technology Leaders Make Agents Faster and Safer；影响门槛：counter_thesis, customer_dependency, integration_execution, management_governance, partner_economics, reputation_risk, valuation
### RXRX
- `forecastReturn`：`-0.043373` → `-0.078639`
### ABCL
- `forecastReturn`：`-0.003175` → `-0.029634`
### CERT
- `forecastReturn`：`0.029351` → `0.027302`
### NTRA
- `forecastReturn`：`-0.024019` → `-0.028252`
### SOPH
- `forecastReturn`：`0.047895` → `0.006921`
### GH
- `forecastReturn`：`-0.003889` → `-0.015038`
### GEHC
- `forecastReturn`：`-0.00265` → `-0.016079`
### RDNT
- `forecastReturn`：`-0.005198` → `0.020997`
### ISRG
- `forecastReturn`：`-0.009141` → `0.013798`
### IQV
- `forecastReturn`：`0.00622` → `-0.002089`
### NVDA
- `completenessScore`：`22` → `0`
- `forecastReturn`：`0.063068` → `0.012802`
- 关联事件：NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：NVIDIA Announces Expanded National Security and Export Controls Compliance Programs；影响门槛：integration_execution, valuation
- 关联事件：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027；影响门槛：cash_generation, cash_runway, clinical_validation, counter_thesis, customer_dependency, dilution, earnings_validation, falsifiers, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference；影响门槛：cash_runway, customer_dependency, dilution, partner_economics, valuation
- 关联事件：Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：Jensen Huang’s Net Worth Is Now Down 16% Since Start Of Last Week’s Affairs Scandal - Forbes；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Announces CEO Transition；影响门槛：cash_generation, cash_runway, counter_thesis, customer_dependency, earnings_validation, management_governance, reputation_risk, valuation
- 关联事件：NVIDIA and US Technology Leaders Make Agents Faster and Safer；影响门槛：counter_thesis, customer_dependency, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout；影响门槛：counter_thesis, customer_dependency, earnings_validation, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey；影响门槛：integration_execution, valuation
- 关联事件：NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, integration_execution, valuation
- 关联事件：NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：NVIDIA Open Models Advance Frontier for Enterprises and Industries；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, partner_economics, valuation
- 关联事件：NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times；影响门槛：counter_thesis, management_governance, reputation_risk
### HTFL
- `forecastReturn`：`0.013835` → `0.022853`
### CBLL
- `forecastReturn`：`-0.027278` → `-0.03816`
### CAI
- `forecastReturn`：`0.015688` → `-0.006402`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -1.93% |
| SDGR | 2 | revalidate | 50 | premium; execution-sensitive | medium | -0.70% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +2.73% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -2.83% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -7.86% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +0.69% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | -1.50% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -2.96% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -1.61% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +2.10% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +1.38% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | -0.21% |
| NVDA | None | revalidate | 0 | premium; execution-sensitive | low | +1.28% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +2.29% |
| CBLL | None | research-ready | 95 | premium; execution-sensitive | high | -3.82% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -0.64% |

## 决策引用记忆

- **TEM：** `mem_5c0f766530f2`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_c18ce7c288df`, `mem_839e38f0cfee`
- **SDGR：** `mem_c7d63dcd37f8`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_f325070fd48e`, `mem_4b5359404480`, `mem_dd6f3cfe939a`
- **CERT：** `mem_4f116c37be04`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_d7f237708c6f`, `mem_21597286d8f3`
- **NTRA：** `mem_2724344a6fe9`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_532e02acc311`, `mem_3ec03a4fe4cc`
- **RXRX：** `mem_08f9fde7fa17`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_b67a0cbc318e`, `mem_bef1b5433848`
- **SOPH：** `mem_76ee723d73d8`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_a56b1b8686c5`, `mem_729d1db5cefd`
- **GH：** `mem_61b06633afd6`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_7f38eb54e1eb`, `mem_ae6c2c225637`
- **ABCL：** `mem_babb44a9b226`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_978ef8b2ad53`, `mem_4034b6b3c624`
- **GEHC：** `mem_a414832ee78b`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_35108dd25a89`, `mem_ffdd600577b1`
- **RDNT：** `mem_e86b031db988`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_d0dae7bc4ea2`, `mem_8cecea64771e`
- **ISRG：** `mem_5b9e7a1efd6e`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_810d50251015`, `mem_b3a24a504e91`
- **IQV：** `mem_2ba762e18b72`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_1c689055321c`, `mem_84084c297090`
- **NVDA：** `mem_80f21c3187e4`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_7f9b383aa469`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_811c04bf0ce0`, `mem_90d4523b3386`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_62dc88e81f0a`, `mem_74d039ac2c24`, `mem_f6d506cea66c`
- **HTFL：** `mem_c87e54f63f68`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_b6ed25305eb8`, `mem_444c71dbb1be`
- **CBLL：** `mem_0f473b5a83e4`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_addd3f01b3df`, `mem_6bab6b4d9c96`
- **CAI：** `mem_bff81deeed93`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_adccc8dc8f47`, `mem_b68b35416ef0`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +10.13% | +9.34% | +10.61% | +9.57% | 是 |
| TEM | 5 | +11.89% | +9.62% | +10.22% | +2.38% | 是 |
| SDGR | 1 | +6.55% | +5.77% | +7.04% | +6.00% | 是 |
| SDGR | 5 | +9.54% | +7.27% | +7.87% | +0.03% | 是 |
| CERT | 1 | -0.49% | -1.28% | -0.01% | -1.05% | 否 |
| CERT | 5 | +2.73% | +0.46% | +1.06% | -6.78% | 是 |
| NTRA | 1 | +1.97% | +1.18% | +2.45% | +1.41% | 否 |
| NTRA | 5 | +10.84% | +8.57% | +9.17% | +1.33% | 是 |
| RXRX | 1 | +15.87% | +15.08% | +16.35% | +15.31% | 否 |
| RXRX | 5 | +26.08% | +23.81% | +24.41% | +16.57% | 是 |
| SOPH | 1 | +1.14% | +0.36% | +1.63% | +0.59% | 是 |
| SOPH | 5 | -0.82% | -3.09% | -2.49% | -10.33% | 否 |
| GH | 1 | +0.02% | -0.76% | +0.51% | -0.53% | 否 |
| GH | 5 | +4.50% | +2.24% | +2.84% | -5.00% | 是 |
| ABCL | 1 | +10.86% | +10.08% | +11.35% | +10.31% | 否 |
| ABCL | 5 | +12.71% | +10.44% | +11.04% | +3.20% | 是 |
| GEHC | 1 | +0.93% | +0.15% | +1.42% | +0.38% | 否 |
| GEHC | 5 | +4.07% | +1.80% | +2.40% | -5.44% | 是 |
| RDNT | 1 | -4.73% | -5.51% | -4.24% | -5.28% | 是 |
| RDNT | 5 | -2.79% | -5.06% | -4.46% | -12.30% | 是 |
| ISRG | 1 | -1.71% | -2.49% | -1.22% | -2.26% | 是 |
| ISRG | 5 | +1.23% | -1.04% | -0.44% | -8.28% | 是 |
| IQV | 1 | +0.71% | -0.07% | +1.20% | +0.16% | 是 |
| IQV | 5 | +1.56% | -0.71% | -0.10% | -7.94% | 是 |
| NVDA | 1 | +4.52% | +3.73% | +5.00% | +3.96% | 是 |
| NVDA | 5 | -4.70% | -6.97% | -6.37% | -14.21% | 否 |
| NVDA | 20 | -22.05% | -20.26% | -20.86% | -28.03% | 否 |
| HTFL | 1 | +0.90% | +0.11% | +1.38% | +0.34% | 是 |
| HTFL | 5 | -3.53% | -5.79% | -5.19% | -13.03% | 是 |
| CBLL | 1 | +1.46% | +0.67% | +1.94% | +0.90% | 否 |
| CBLL | 5 | +4.01% | +1.75% | +2.35% | -5.49% | 否 |
| CAI | 1 | +4.51% | +3.72% | +4.99% | +3.95% | 是 |
| CAI | 5 | -2.14% | -4.40% | -3.80% | -11.64% | 否 |
