# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 37 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.083847` → `0.100244`
### SDGR
- `forecastReturn`：`-0.036778` → `-0.031233`
### RXRX
- `forecastReturn`：`0.048669` → `0.041786`
### ABCL
- `forecastReturn`：`0.028538` → `0.04519`
### CERT
- `forecastReturn`：`0.056615` → `0.029336`
### NTRA
- `forecastReturn`：`0.004408` → `0.025967`
### SOPH
- `forecastReturn`：`0.047259` → `0.043823`
### GH
- `forecastReturn`：`0.041523` → `0.046656`
### GEHC
- `forecastReturn`：`0.03337` → `0.035096`
### RDNT
- `forecastReturn`：`0.013945` → `0.005544`
### ISRG
- `forecastReturn`：`0.010693` → `-0.007536`
### IQV
- `forecastReturn`：`0.010469` → `0.01342`
### NVDA
- `completenessScore`：`0` → `17`
- `forecastReturn`：`0.098358` → `0.073276`
- 关联事件：NVIDIA Board of Directors Establishes National Security and Export Control Oversight Committee；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：NVIDIA Announces Expanded National Security and Export Controls Compliance Programs；影响门槛：integration_execution, valuation
- 关联事件：NVIDIA Announces Financial Results for Third Quarter Fiscal 2027；影响门槛：cash_generation, cash_runway, clinical_validation, counter_thesis, customer_dependency, dilution, earnings_validation, falsifiers, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference；影响门槛：cash_runway, customer_dependency, dilution, partner_economics, valuation
- 关联事件：Reporters grill Blanche over handling of Huang affair, Nvidia chip exports - The Hill；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Board Reinstates Jensen Huang as President, CEO and Board Director；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：Ex-CEO Jensen Huang signals interest in returning to Nvidia after resigning amid scandal - PBS；影响门槛：counter_thesis, management_governance, reputation_risk
- 关联事件：NVIDIA Announces CEO Transition；影响门槛：cash_generation, cash_runway, counter_thesis, customer_dependency, earnings_validation, management_governance, reputation_risk, valuation
- 关联事件：NVIDIA and US Technology Leaders Make Agents Faster and Safer；影响门槛：counter_thesis, customer_dependency, integration_execution, management_governance, partner_economics, reputation_risk, valuation
- 关联事件：NVIDIA Expands Commitments With Supply Chain Partners to Support AI Infrastructure Buildout；影响门槛：counter_thesis, customer_dependency, earnings_validation, integration_execution, management_governance, partner_economics, valuation
- 关联事件：Nvidia-Favored Marvell and Lumentum Announce Merger: What Does This Mean for NVDA? - TradingKey；影响门槛：integration_execution, valuation
- 关联事件：The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business；影响门槛：counter_thesis, earnings_validation, falsifiers, management_governance, regulatory_path, reputation_risk
- 关联事件：NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, integration_execution, valuation
- 关联事件：NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：NVIDIA Open Models Advance Frontier for Enterprises and Industries；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, partner_economics, valuation
- 关联事件：NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times；影响门槛：counter_thesis, management_governance, reputation_risk
### HTFL
- `forecastReturn`：`0.054999` → `0.040351`
### CBLL
- `forecastReturn`：`0.009774` → `0.008416`
### CAI
- `forecastReturn`：`0.049008` → `0.09725`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | +10.02% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -3.12% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +2.93% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +2.60% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | +4.18% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +4.38% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | +4.67% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +4.52% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +3.51% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +0.55% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -0.75% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +1.34% |
| NVDA | None | revalidate | 17 | premium; execution-sensitive | low | +7.33% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +4.04% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | +0.84% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +9.72% |

## 决策引用记忆

- **TEM：** `mem_9953d93ec562`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_17cccf06303a`, `mem_0375a9e40f41`, `mem_5f8237f5c946`
- **SDGR：** `mem_21abb1e00808`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_0e4d3c3993e9`, `mem_e3ef38be057a`, `mem_fe3309222268`
- **CERT：** `mem_360a5fd6ec71`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_4865a523c173`, `mem_efdb10decc05`, `mem_8ba3a93502e0`
- **NTRA：** `mem_29fa38d8ec23`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_b56a7f25f0a8`, `mem_a9e50b72db60`, `mem_e85f735a8aaf`
- **RXRX：** `mem_625e53902751`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_631966a26790`, `mem_cbcf46e9f161`, `mem_eaadb00dc3ce`
- **SOPH：** `mem_3bc72a766585`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_6106019fd533`, `mem_2fe91c5356b0`, `mem_6ab0f135422b`
- **GH：** `mem_323cc22f3e94`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_6cb552ed1a7d`, `mem_65fd9c7358c4`, `mem_f3592e97c4f5`
- **ABCL：** `mem_162e49e734ef`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_467cb7030d27`, `mem_1cce16874f56`, `mem_be156b7d3cc5`
- **GEHC：** `mem_1c9a92b7c3a0`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_24cc3da18c92`, `mem_bea6e6148538`
- **RDNT：** `mem_5599c9c46c10`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_f40f975b06b1`, `mem_eab0e4505c58`
- **ISRG：** `mem_cef2a7ccd30d`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_87c5e1d897ed`, `mem_92fd0d846c7e`
- **IQV：** `mem_6765552f1618`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_dee88895cc71`, `mem_9e3f50b82d5f`
- **NVDA：** `mem_bf5cc4de341d`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_5508477d4b82`, `mem_58366024df82`, `mem_e31155a5d1a8`
- **HTFL：** `mem_ef5d3f160174`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_70b2cd4b8f4f`, `mem_5948732356b8`
- **CBLL：** `mem_2251a7e2eb17`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_6ef7af0074d7`, `mem_959eb14050b8`
- **CAI：** `mem_4c88843d1484`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_907ead503c38`, `mem_75759e31e088`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -4.66% | -4.64% | -4.99% | -4.88% | 否 |
| TEM | 5 | -14.38% | -10.99% | -11.60% | -9.72% | 是 |
| TEM | 20 | -29.40% | -22.30% | -25.35% | -33.11% | 是 |
| SDGR | 1 | -4.60% | -4.58% | -4.93% | -4.82% | 是 |
| SDGR | 5 | -11.11% | -7.72% | -8.33% | -6.45% | 否 |
| SDGR | 20 | -27.42% | -20.32% | -23.37% | -31.14% | 否 |
| CERT | 1 | -2.19% | -2.17% | -2.51% | -2.40% | 否 |
| CERT | 5 | -10.41% | -7.02% | -7.63% | -5.75% | 否 |
| CERT | 20 | -15.38% | -8.28% | -11.33% | -19.10% | 是 |
| NTRA | 1 | -2.73% | -2.71% | -3.06% | -2.95% | 否 |
| NTRA | 5 | -7.23% | -3.84% | -4.45% | -2.57% | 否 |
| NTRA | 20 | -13.43% | -6.33% | -9.38% | -17.15% | 是 |
| RXRX | 1 | -4.18% | -4.16% | -4.50% | -4.40% | 否 |
| RXRX | 5 | -12.39% | -8.99% | -9.60% | -7.72% | 是 |
| RXRX | 20 | -13.96% | -6.86% | -9.91% | -17.68% | 是 |
| SOPH | 1 | -2.78% | -2.76% | -3.10% | -3.00% | 否 |
| SOPH | 5 | -4.83% | -1.44% | -2.05% | -0.17% | 否 |
| SOPH | 20 | -19.85% | -12.75% | -15.80% | -23.56% | 否 |
| GH | 1 | -2.45% | -2.43% | -2.77% | -2.67% | 否 |
| GH | 5 | -6.27% | -2.88% | -3.49% | -1.61% | 否 |
| GH | 20 | -0.26% | +6.84% | +3.79% | -3.98% | 否 |
| ABCL | 1 | -2.90% | -2.88% | -3.22% | -3.11% | 否 |
| ABCL | 5 | -12.35% | -8.95% | -9.57% | -7.69% | 是 |
| ABCL | 20 | -6.24% | +0.86% | -2.19% | -9.96% | 是 |
| GEHC | 1 | +0.28% | +0.30% | -0.04% | +0.07% | 是 |
| GEHC | 5 | -7.33% | -3.94% | -4.55% | -2.67% | 是 |
| RDNT | 1 | +0.51% | +0.53% | +0.19% | +0.29% | 是 |
| RDNT | 5 | -6.09% | -2.70% | -3.31% | -1.43% | 是 |
| ISRG | 1 | +0.32% | +0.34% | -0.01% | +0.10% | 是 |
| ISRG | 5 | -6.86% | -3.47% | -4.08% | -2.20% | 是 |
| IQV | 1 | -0.05% | -0.03% | -0.37% | -0.26% | 否 |
| IQV | 5 | -2.71% | +0.68% | +0.07% | +1.95% | 是 |
| NVDA | 1 | -1.12% | -1.10% | -1.44% | -1.34% | 否 |
| NVDA | 5 | -10.11% | -6.71% | -7.33% | -5.45% | 否 |
| NVDA | 20 | -24.81% | -17.71% | -20.76% | -28.52% | 否 |
| HTFL | 1 | -0.08% | -0.07% | -0.41% | -0.30% | 否 |
| HTFL | 5 | -10.74% | -7.35% | -7.96% | -6.08% | 是 |
| CBLL | 1 | -0.21% | -0.19% | -0.53% | -0.43% | 否 |
| CBLL | 5 | -4.42% | -1.03% | -1.64% | +0.24% | 是 |
| CAI | 1 | -1.03% | -1.01% | -1.35% | -1.25% | 否 |
| CAI | 5 | -8.46% | -5.07% | -5.68% | -3.80% | 否 |
