# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 28 个不同状态快照；本次 16 家发生变化，共 18 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.004163` → `0.032882`
### SDGR
- `forecastReturn`：`-0.015063` → `0.023467`
### RXRX
- `forecastReturn`：`-0.077268` → `-0.06522`
### ABCL
- `forecastReturn`：`0.009649` → `-0.016092`
### CERT
- `forecastReturn`：`-0.020915` → `0.015371`
- 关联事件：Model-Informed Drug Development Paired Meeting Program；影响门槛：clinical_validation, falsifiers, regulatory_path
### NTRA
- `forecastReturn`：`-0.031957` → `-0.025287`
### SOPH
- `completenessScore`：`95` → `90`
- `forecastReturn`：`-0.008655` → `-0.006841`
### GH
- `forecastReturn`：`-0.013063` → `0.003795`
### GEHC
- `forecastReturn`：`-0.01924` → `-0.006469`
### RDNT
- `forecastReturn`：`0.033318` → `-0.017219`
### ISRG
- `forecastReturn`：`0.018366` → `-0.005797`
### IQV
- `forecastReturn`：`0.000669` → `0.000875`
### NVDA
- `completenessScore`：`5` → `15`
- `forecastReturn`：`0.021178` → `0.016657`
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
- 关联事件：The Jensen Huang and Nvidia controversy: A timeline of the scandal, resignation and congressional probe - Fox Business；影响门槛：counter_thesis, earnings_validation, management_governance, reputation_risk
- 关联事件：NVIDIA and Partners Expand US Manufacturing, Create Jobs and Invest in American Workers；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, integration_execution, valuation
- 关联事件：NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：NVIDIA Open Models Advance Frontier for Enterprises and Industries；影响门槛：cash_generation, cash_runway, customer_dependency, earnings_validation, partner_economics, valuation
- 关联事件：NVIDIA Announces Collaboration With IBM and Fermi National Accelerator Laboratory to Launch Quantum-Classical Codesign Platform, Plus Error-Correction Breakthrough to Advance Practical Quantum Computing；影响门槛：customer_dependency, integration_execution, partner_economics, valuation
- 关联事件：Nvidia CEO Jensen Huang’s image tarnished by board investigation and affair, analysts say - Los Angeles Times；影响门槛：counter_thesis, management_governance, reputation_risk
### HTFL
- `forecastReturn`：`0.00748` → `-0.024512`
### CBLL
- `forecastReturn`：`-0.023891` → `-0.018621`
### CAI
- `forecastReturn`：`0.005996` → `-0.005012`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | +3.29% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +2.35% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +1.54% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -2.53% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -6.52% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | -0.68% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | +0.38% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -1.61% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -0.65% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | -1.72% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -0.58% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.09% |
| NVDA | None | revalidate | 15 | premium; execution-sensitive | low | +1.67% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -2.45% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -1.86% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -0.50% |

## 决策引用记忆

- **TEM：** `mem_54fbbc7c5d2d`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_e3946b126ca3`, `mem_153ff7251882`, `mem_6fd189cf4db7`
- **SDGR：** `mem_9ae8922eef5c`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_c2ed4e363b35`, `mem_98fcccf53e76`, `mem_204c597a14f1`
- **CERT：** `mem_659c8af95bf3`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_41b6e0ad490a`, `mem_119b6f7be53c`, `mem_02d98aaf9989`
- **NTRA：** `mem_24db4dd8207b`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_ccd6e26500da`, `mem_22c1724bef41`
- **RXRX：** `mem_d970fef7f6f8`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_74097beb123a`, `mem_47083167f25d`, `mem_13c311fe141d`
- **SOPH：** `mem_0a01604341e8`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_ed8ae41acee5`, `mem_f2bb97e72409`
- **GH：** `mem_61c7b4283404`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_1d0e7a8f68e2`, `mem_1184e7dedb48`
- **ABCL：** `mem_88a78488a481`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_3af08d08ab91`, `mem_7ab3e2c824b6`, `mem_72019f9571ec`
- **GEHC：** `mem_8c3ee7e411c8`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_c8afbdfb78af`, `mem_9eee250bac58`
- **RDNT：** `mem_2d8e9915afae`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_7b8322a28ccf`, `mem_6ae9ba87116a`
- **ISRG：** `mem_d6d09ee68d96`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_2bca5b479ddb`, `mem_e3d3994b0c80`
- **IQV：** `mem_fd1788d74ad8`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_dc427af1ecf4`, `mem_344bd026f2a5`
- **NVDA：** `mem_3f1afc364253`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_7f9b383aa469`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_811c04bf0ce0`, `mem_90d4523b3386`, `mem_edaa8591f5e8`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_d7a2cfbb7113`, `mem_14c7c13db003`, `mem_f702730962e1`
- **HTFL：** `mem_4b77daf4de83`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_fcfb0236f413`, `mem_327055f87096`
- **CBLL：** `mem_99fb3cf6e86d`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_0e628b7db303`, `mem_2cfbc6aee98a`
- **CAI：** `mem_aaf75d3bd995`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_dbd320fbb2ff`, `mem_dfb4b25e69fa`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +2.55% | +2.68% | +3.49% | +2.55% | 是 |
| TEM | 5 | +20.31% | +17.35% | +21.17% | +15.40% | 是 |
| TEM | 20 | -15.56% | -11.80% | -11.58% | -18.83% | 否 |
| SDGR | 1 | -5.44% | -5.32% | -4.50% | -5.44% | 是 |
| SDGR | 5 | +5.51% | +2.54% | +6.37% | +0.60% | 是 |
| SDGR | 20 | -5.37% | -1.61% | -1.39% | -8.63% | 否 |
| CERT | 1 | -1.90% | -1.78% | -0.96% | -1.90% | 是 |
| CERT | 5 | +5.81% | +2.85% | +6.67% | +0.90% | 是 |
| NTRA | 1 | -3.06% | -2.94% | -2.12% | -3.06% | 是 |
| NTRA | 5 | +6.07% | +3.10% | +6.92% | +1.16% | 是 |
| RXRX | 1 | +4.48% | +4.61% | +5.43% | +4.48% | 否 |
| RXRX | 5 | +38.42% | +35.45% | +39.27% | +33.51% | 是 |
| RXRX | 20 | -10.61% | -6.85% | -6.63% | -13.87% | 否 |
| SOPH | 1 | +3.01% | +3.13% | +3.95% | +3.01% | 否 |
| SOPH | 5 | +12.95% | +9.99% | +13.81% | +8.04% | 是 |
| GH | 1 | +1.26% | +1.38% | +2.20% | +1.26% | 否 |
| GH | 5 | +10.08% | +7.11% | +10.93% | +5.17% | 是 |
| ABCL | 1 | +3.11% | +3.23% | +4.05% | +3.11% | 是 |
| ABCL | 5 | +16.00% | +13.03% | +16.85% | +11.09% | 是 |
| ABCL | 20 | +0.26% | +4.02% | +4.24% | -3.00% | 是 |
| GEHC | 1 | -2.50% | -2.38% | -1.56% | -2.50% | 是 |
| GEHC | 5 | -0.86% | -3.82% | -0.00% | -5.77% | 否 |
| RDNT | 1 | +3.39% | +3.51% | +4.33% | +3.39% | 是 |
| RDNT | 5 | -3.27% | -6.23% | -2.41% | -8.18% | 否 |
| ISRG | 1 | +0.22% | +0.34% | +1.16% | +0.22% | 是 |
| ISRG | 5 | -1.47% | -4.43% | -0.61% | -6.38% | 否 |
| IQV | 1 | +2.49% | +2.55% | +0.54% | +1.02% | 否 |
| IQV | 5 | +4.14% | +1.18% | +5.00% | -0.77% | 是 |
| NVDA | 1 | -1.42% | -1.30% | -0.48% | -1.42% | 否 |
| NVDA | 5 | +3.68% | +0.71% | +4.53% | -1.23% | 是 |
| NVDA | 20 | -26.69% | -22.92% | -22.71% | -29.95% | 否 |
| HTFL | 1 | +1.96% | +2.08% | +2.90% | +1.96% | 是 |
| HTFL | 5 | +0.79% | -2.18% | +1.64% | -4.12% | 否 |
| CBLL | 1 | -0.44% | -0.32% | +0.50% | -0.44% | 是 |
| CBLL | 5 | -0.57% | -3.54% | +0.28% | -5.49% | 是 |
| CAI | 1 | +0.69% | +0.81% | +1.63% | +0.69% | 是 |
| CAI | 5 | +4.76% | +1.80% | +5.62% | -0.15% | 是 |
