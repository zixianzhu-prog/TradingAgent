# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 53 个不同状态快照；本次 16 家发生变化，共 16 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.082561` → `0.076781`
### SDGR
- `forecastReturn`：`0.018997` → `0.058122`
### RXRX
- `forecastReturn`：`-0.015911` → `0.057838`
### ABCL
- `forecastReturn`：`0.045248` → `0.052724`
### CERT
- `forecastReturn`：`0.063554` → `0.049592`
### NTRA
- `forecastReturn`：`0.064066` → `0.025604`
### SOPH
- `forecastReturn`：`0.037381` → `0.039784`
### GH
- `forecastReturn`：`0.00655` → `0.023432`
### GEHC
- `forecastReturn`：`0.024397` → `0.034419`
### RDNT
- `forecastReturn`：`0.020161` → `0.055068`
### ISRG
- `forecastReturn`：`0.017399` → `0.021771`
### IQV
- `forecastReturn`：`0.00205` → `0.007515`
### NVDA
- `forecastReturn`：`0.00072` → `0.001121`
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
- `forecastReturn`：`0.009641` → `0.029504`
### CBLL
- `forecastReturn`：`0.014123` → `0.003957`
### CAI
- `forecastReturn`：`-0.021795` → `-0.039342`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | premium; execution-sensitive | low | +7.68% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +5.81% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +4.96% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +2.56% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | +5.78% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +3.98% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | +2.34% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +5.27% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +3.44% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +5.51% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +2.18% |
| IQV | None | reject | 61 | not obviously premium on sales; inspect quality and dilution | low | +0.75% |
| NVDA | None | revalidate | 5 | premium; execution-sensitive | low | +0.11% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +2.95% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | +0.40% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -3.93% |

## 决策引用记忆

- **TEM：** `mem_05183316a315`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_76cc85169f5e`, `mem_69dd9b831ebc`, `mem_bbd2975897f6`
- **SDGR：** `mem_9fce9038c700`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_6206c39b2f6e`, `mem_0f86b135730b`, `mem_a64f87901b69`
- **CERT：** `mem_7a37ab587e96`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_56ef9925610b`, `mem_96f56e49b516`, `mem_7a6885c762fc`
- **NTRA：** `mem_c82d218e61fc`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_44d52e7f6d40`, `mem_e69842aceb6e`, `mem_a5b60397e6b0`
- **RXRX：** `mem_74bab6874d27`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_ec0c7993d805`, `mem_2f0d018f466d`, `mem_381e2259b083`
- **SOPH：** `mem_b2ee0e771e3e`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_e10682a7b248`, `mem_92fd65fbd3b1`, `mem_1b66779f4b0b`
- **GH：** `mem_f4b0f4ec3e55`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_5d6b85d02071`, `mem_ec88466fc0a5`, `mem_ffa88a4365af`
- **ABCL：** `mem_c50245202e71`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_4b5daf16470a`, `mem_26d48000f018`, `mem_97e624f6f30e`
- **GEHC：** `mem_aa5bf06b161f`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_a3c8b68ad9f4`, `mem_c631f53a134a`, `mem_0ebaeab9cd68`
- **RDNT：** `mem_28bd37611a1c`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_f2e304e044c3`, `mem_1f6d58b4ccc2`, `mem_5c59c481c94f`
- **ISRG：** `mem_181430d39e04`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_2e5b0a57154d`, `mem_2dee8066d933`, `mem_a79cf05c1534`
- **IQV：** `mem_dda8beb5b582`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_20d74e6b2b2b`, `mem_65be54f5ea58`, `mem_3f58bcbd429a`
- **NVDA：** `mem_7c5f30454f7c`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_50cb998208b2`, `mem_db936fb663c0`, `mem_d99ec3a90885`
- **HTFL：** `mem_6c630cfa5b2e`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_8c8ceb3a04a2`, `mem_755e4b088c49`, `mem_f6ddd151be04`
- **CBLL：** `mem_0bd4d4765445`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_1ee7e981f8a7`, `mem_118efc0a265a`, `mem_c02524b3c266`
- **CAI：** `mem_cc75a799f9a9`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_53d6c1bf5f6f`, `mem_a0dc18ccd1a0`, `mem_420aafdb6545`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -0.33% | -0.02% | -0.53% | +0.04% | 否 |
| TEM | 5 | -9.84% | -10.50% | -11.89% | -7.69% | 是 |
| TEM | 20 | +11.39% | +10.61% | +11.86% | +14.85% | 是 |
| SDGR | 1 | +4.04% | +4.36% | +3.84% | +4.42% | 是 |
| SDGR | 5 | -6.90% | -7.55% | -8.95% | -4.75% | 是 |
| SDGR | 20 | -2.92% | -3.70% | -2.45% | +0.54% | 否 |
| CERT | 1 | +0.09% | +0.40% | -0.11% | +0.47% | 是 |
| CERT | 5 | -2.60% | -3.26% | -4.65% | -0.45% | 否 |
| CERT | 20 | -2.60% | -3.39% | -2.13% | +0.86% | 否 |
| NTRA | 1 | -1.38% | -1.07% | -1.58% | -1.00% | 否 |
| NTRA | 5 | -6.19% | -6.84% | -8.24% | -4.03% | 是 |
| NTRA | 20 | -2.31% | -3.09% | -1.84% | +1.15% | 是 |
| RXRX | 1 | +6.15% | +6.46% | +5.95% | +6.52% | 是 |
| RXRX | 5 | -7.34% | -7.99% | -9.39% | -5.19% | 是 |
| RXRX | 20 | +4.49% | +3.70% | +4.95% | +7.94% | 否 |
| SOPH | 1 | +1.23% | +1.55% | +1.03% | +1.61% | 是 |
| SOPH | 5 | -5.87% | -6.53% | -7.92% | -3.72% | 是 |
| SOPH | 20 | +0.00% | -0.78% | +0.47% | +3.46% | 是 |
| GH | 1 | -0.40% | -0.09% | -0.60% | -0.03% | 否 |
| GH | 5 | -2.91% | -3.57% | -4.96% | -0.76% | 是 |
| GH | 20 | +7.04% | +6.25% | +7.51% | +10.49% | 否 |
| ABCL | 1 | +0.00% | +0.31% | -0.20% | +0.37% | 是 |
| ABCL | 5 | -5.19% | -5.84% | -7.24% | -3.04% | 是 |
| ABCL | 20 | +2.20% | +1.41% | +2.67% | +5.66% | 否 |
| GEHC | 1 | +0.35% | +0.66% | +0.15% | +0.72% | 是 |
| GEHC | 5 | +2.47% | +1.82% | +0.42% | +4.62% | 是 |
| GEHC | 20 | -4.34% | -5.13% | -3.88% | -0.89% | 是 |
| RDNT | 1 | -2.26% | -1.95% | -2.46% | -1.89% | 否 |
| RDNT | 5 | -2.77% | -3.43% | -4.82% | -0.62% | 否 |
| RDNT | 20 | -16.60% | -17.38% | -16.13% | -13.14% | 是 |
| ISRG | 1 | -1.61% | -1.29% | -1.80% | -1.23% | 否 |
| ISRG | 5 | +1.57% | +0.92% | -0.48% | +3.72% | 否 |
| ISRG | 20 | +0.87% | +0.08% | +1.33% | +4.32% | 否 |
| IQV | 1 | -0.08% | +0.23% | -0.28% | +0.29% | 否 |
| IQV | 5 | +1.38% | +0.72% | -0.67% | +3.53% | 是 |
| IQV | 20 | +8.37% | +7.59% | +8.84% | +11.83% | 是 |
| NVDA | 1 | +1.28% | +1.59% | +1.08% | +1.65% | 是 |
| NVDA | 5 | -1.27% | -1.92% | -3.32% | +0.88% | 否 |
| NVDA | 20 | -7.03% | -7.81% | -6.56% | -3.57% | 否 |
| HTFL | 1 | -0.93% | -0.61% | -1.13% | -0.55% | 否 |
| HTFL | 5 | +3.41% | +2.76% | +1.36% | +5.56% | 否 |
| HTFL | 20 | -6.63% | -7.41% | -6.16% | -3.17% | 否 |
| CBLL | 1 | +1.07% | +1.38% | +0.87% | +1.44% | 是 |
| CBLL | 5 | -1.96% | -2.61% | -4.01% | +0.19% | 是 |
| CBLL | 20 | +6.12% | +5.33% | +6.59% | +9.58% | 否 |
| CAI | 1 | -0.72% | -0.40% | -0.91% | -0.34% | 是 |
| CAI | 5 | -3.48% | -4.14% | -5.53% | -1.33% | 是 |
| CAI | 20 | -7.51% | -8.29% | -7.04% | -4.05% | 否 |
