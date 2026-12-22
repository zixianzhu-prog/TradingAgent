# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 47 个不同状态快照；本次 16 家发生变化，共 16 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.030216` → `0.012737`
### SDGR
- `forecastReturn`：`-0.058616` → `-0.027204`
### RXRX
- `forecastReturn`：`-0.065893` → `-0.045287`
### ABCL
- `forecastReturn`：`-0.00926` → `-0.004359`
### CERT
- `forecastReturn`：`0.02339` → `0.044236`
### NTRA
- `forecastReturn`：`-0.055773` → `-0.004941`
### SOPH
- `forecastReturn`：`-0.025842` → `0.023609`
### GH
- `forecastReturn`：`-0.009988` → `0.006731`
### GEHC
- `forecastReturn`：`0.023482` → `0.0158`
### RDNT
- `forecastReturn`：`0.0185` → `0.016586`
### ISRG
- `forecastReturn`：`-0.008739` → `0.001933`
### IQV
- `forecastReturn`：`0.003493` → `0.003669`
### NVDA
- `forecastReturn`：`0.008327` → `0.004716`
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
- 关联事件：Nvidia Cuts Jensen Huang’s Salary to $1 After Affair Scandal and Brief Resignation - Yahoo Finance；影响门槛：counter_thesis, earnings_validation, falsifiers, management_governance, regulatory_path, reputation_risk
- 关联事件：The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business；影响门槛：counter_thesis, earnings_validation, falsifiers, management_governance, regulatory_path, reputation_risk
- 关联事件：NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, integration_execution, valuation
- 关联事件：NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：NVIDIA Open Models Advance Frontier for Enterprises and Industries；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, partner_economics, valuation
- 关联事件：NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times；影响门槛：counter_thesis, management_governance, reputation_risk
### HTFL
- `forecastReturn`：`-0.008569` → `0.009445`
### CBLL
- `forecastReturn`：`-0.025293` → `-0.013273`
### CAI
- `forecastReturn`：`-0.048623` → `-0.062761`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | +1.27% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -2.72% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +4.42% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -0.49% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -4.53% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +2.36% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | +0.67% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -0.44% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +1.58% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +1.66% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +0.19% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.37% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | +0.47% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +0.94% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -1.33% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -6.28% |

## 决策引用记忆

- **TEM：** `mem_b567357e0751`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_34b758505501`, `mem_3cae722bc914`, `mem_74e9b78a4f74`
- **SDGR：** `mem_fda41b8bbadd`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_c93afc1f911b`, `mem_2b20a71ef9ac`, `mem_af2b5eb85cf7`
- **CERT：** `mem_3ddb73a5d9cc`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_95a508f003c3`, `mem_7ff0d21e7d69`, `mem_c8b7c4b13d12`
- **NTRA：** `mem_441d354c097d`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_8355b9529a01`, `mem_8c2f537ca109`, `mem_a3dd37bfcc92`
- **RXRX：** `mem_6b53e2f68203`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_23102b8ff8bc`, `mem_79db891559c1`, `mem_1390bf3c77c7`
- **SOPH：** `mem_306804d25914`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_4a97c966932b`, `mem_afc586fd4ec7`, `mem_e15aac006f6f`
- **GH：** `mem_6f2f59e3eb75`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_673a0bd25a41`, `mem_cfe5c369f924`, `mem_be495cdfe5c6`
- **ABCL：** `mem_e238fc546edb`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_da82a866e11f`, `mem_faaa4ff0be82`, `mem_afb5e376061c`
- **GEHC：** `mem_eb2bf64a0e76`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_3e61a720d3dd`, `mem_54a8ca503968`, `mem_8de268c30c80`
- **RDNT：** `mem_b62cda23c4da`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_d780d012afcd`, `mem_045f524de485`, `mem_cbe64b4b6bfb`
- **ISRG：** `mem_689f2d6942bf`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_2111a7be132a`, `mem_40d4bfb975f4`, `mem_ae47a1404731`
- **IQV：** `mem_8170827e3ff8`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_165518c4a667`, `mem_5527dbd6c318`, `mem_dafb6d7e1677`
- **NVDA：** `mem_7cef2fa82266`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_8a21755ed313`, `mem_4688a0d5e353`, `mem_168383209c3c`
- **HTFL：** `mem_dc17c50d4af1`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_a08e486fd09e`, `mem_62af623b2963`, `mem_78a545c3d50f`
- **CBLL：** `mem_cd7a98286b3c`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_9952ed4a8c8f`, `mem_a9a420d60b03`, `mem_947f7188d20e`
- **CAI：** `mem_9c9cf5144dd4`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_76cc718bc521`, `mem_50d630cf3bae`, `mem_f97b19730cc4`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -4.69% | -3.99% | -5.11% | -3.47% | 是 |
| TEM | 5 | +24.84% | +19.00% | +22.77% | +24.07% | 是 |
| TEM | 20 | +19.64% | +18.75% | +19.58% | +13.50% | 是 |
| SDGR | 1 | -6.02% | -5.32% | -6.45% | -4.81% | 是 |
| SDGR | 5 | +11.14% | +5.30% | +9.06% | +10.37% | 否 |
| SDGR | 20 | +0.74% | -0.16% | +0.67% | -5.40% | 是 |
| CERT | 1 | -2.38% | -1.68% | -2.80% | -1.16% | 否 |
| CERT | 5 | +9.84% | +4.00% | +7.76% | +9.07% | 是 |
| CERT | 20 | +0.79% | -0.11% | +0.72% | -5.36% | 是 |
| NTRA | 1 | -3.76% | -3.07% | -4.19% | -2.55% | 是 |
| NTRA | 5 | +6.35% | +0.51% | +4.27% | +5.58% | 否 |
| NTRA | 20 | +8.93% | +8.04% | +8.87% | +2.79% | 是 |
| RXRX | 1 | -7.95% | -7.26% | -8.38% | -6.74% | 是 |
| RXRX | 5 | +11.90% | +6.06% | +9.82% | +11.13% | 否 |
| RXRX | 20 | +12.95% | +12.05% | +12.88% | +6.80% | 是 |
| SOPH | 1 | -4.23% | -3.53% | -4.65% | -3.01% | 是 |
| SOPH | 5 | +4.78% | -1.06% | +2.71% | +4.01% | 是 |
| SOPH | 20 | -0.22% | -1.12% | -0.29% | -6.37% | 否 |
| GH | 1 | -1.36% | -0.67% | -1.79% | -0.15% | 是 |
| GH | 5 | +5.45% | -0.38% | +3.38% | +4.69% | 否 |
| GH | 20 | +13.62% | +12.72% | +13.55% | +7.47% | 是 |
| ABCL | 1 | -2.77% | -2.07% | -3.19% | -1.55% | 是 |
| ABCL | 5 | +6.64% | +0.80% | +4.56% | +5.87% | 是 |
| ABCL | 20 | +6.55% | +5.66% | +6.49% | +0.41% | 是 |
| GEHC | 1 | +0.97% | +1.67% | +0.55% | +2.19% | 是 |
| GEHC | 5 | +3.78% | -2.06% | +1.71% | +3.01% | 是 |
| GEHC | 20 | -2.81% | -3.71% | -2.88% | -8.96% | 否 |
| RDNT | 1 | +0.00% | +0.70% | -0.43% | +1.21% | 是 |
| RDNT | 5 | -1.57% | -7.40% | -3.64% | -2.34% | 否 |
| RDNT | 20 | -12.48% | -13.38% | -12.55% | -18.62% | 是 |
| ISRG | 1 | +1.08% | +1.77% | +0.65% | +2.29% | 否 |
| ISRG | 5 | +7.12% | +1.28% | +5.04% | +6.35% | 否 |
| ISRG | 20 | +3.37% | +2.48% | +3.31% | -2.77% | 是 |
| IQV | 1 | -0.17% | +0.52% | -0.60% | +1.04% | 否 |
| IQV | 5 | +6.24% | +0.40% | +4.16% | +5.47% | 否 |
| IQV | 20 | +7.62% | +6.72% | +7.55% | +1.47% | 是 |
| NVDA | 1 | -4.85% | -4.16% | -5.28% | -3.64% | 否 |
| NVDA | 5 | +13.26% | +7.42% | +11.18% | +12.49% | 是 |
| NVDA | 20 | -18.31% | -19.21% | -18.38% | -24.45% | 否 |
| HTFL | 1 | +0.59% | +1.29% | +0.16% | +1.80% | 否 |
| HTFL | 5 | +2.05% | -3.79% | -0.03% | +1.28% | 是 |
| HTFL | 20 | -13.15% | -14.05% | -13.22% | -19.30% | 是 |
| CBLL | 1 | -0.56% | +0.13% | -0.99% | +0.65% | 是 |
| CBLL | 5 | +4.79% | -1.05% | +2.71% | +4.02% | 否 |
| CBLL | 20 | +10.34% | +9.44% | +10.27% | +4.20% | 否 |
| CAI | 1 | -1.10% | -0.41% | -1.53% | +0.11% | 是 |
| CAI | 5 | +7.85% | +2.01% | +5.77% | +7.08% | 是 |
| CAI | 20 | -11.25% | -12.15% | -11.32% | -17.39% | 否 |
