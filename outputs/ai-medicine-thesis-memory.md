# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 44 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.019468` → `-0.057453`
### SDGR
- `forecastReturn`：`-0.107398` → `-0.064811`
### RXRX
- `forecastReturn`：`-0.056302` → `-0.068473`
### ABCL
- `forecastReturn`：`-0.016167` → `-0.013335`
### CERT
- `forecastReturn`：`0.00412` → `0.005863`
### NTRA
- `forecastReturn`：`-0.066671` → `-0.042616`
### SOPH
- `forecastReturn`：`-0.023823` → `-0.005078`
### GH
- `completenessScore`：`38` → `43`
- `forecastReturn`：`-0.018764` → `-0.018723`
### GEHC
- `forecastReturn`：`0.016756` → `0.01513`
### RDNT
- `forecastReturn`：`0.009247` → `0.007433`
### ISRG
- `forecastReturn`：`-0.021922` → `-0.030256`
### IQV
- `forecastReturn`：`0.004264` → `0.001018`
### NVDA
- `forecastReturn`：`-0.007636` → `0.006442`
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
- `forecastReturn`：`-0.017598` → `-0.041865`
### CBLL
- `forecastReturn`：`-0.053259` → `-0.021681`
### CAI
- `forecastReturn`：`-0.075817` → `-0.024105`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -5.75% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -6.48% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +0.59% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -4.26% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -6.85% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | -0.51% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | -1.87% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -1.33% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +1.51% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +0.74% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -3.03% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.10% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | +0.64% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -4.19% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -2.17% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -2.41% |

## 决策引用记忆

- **TEM：** `mem_6711a9e86c16`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_c93e0f777d29`, `mem_05d1f767ba3b`, `mem_b2de2a2a1637`
- **SDGR：** `mem_f5fdd574f224`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_f8640dd52974`, `mem_bcd950381cad`, `mem_94c1d50dd41b`
- **CERT：** `mem_bed92e449b03`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_85f927cdf308`, `mem_4353e757631e`, `mem_2fe6bb915071`
- **NTRA：** `mem_19559930ca8a`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_a215b883d2fe`, `mem_2ca615a6d835`, `mem_ff7f010ab4d1`
- **RXRX：** `mem_6393d6223d37`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_847ffecf28a9`, `mem_4deaca000b91`, `mem_d705ad7a2bf3`
- **SOPH：** `mem_301a15ed3d00`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_7b6475694950`, `mem_b6c95b7b14d4`, `mem_fe0884c11c25`
- **GH：** `mem_aa8332c94141`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_4ff551fec883`, `mem_0558d481efc8`, `mem_99c883b1c211`
- **ABCL：** `mem_8928b6134e45`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_e82aa37f3e31`, `mem_348da736eab2`, `mem_6ba33644dd36`
- **GEHC：** `mem_e187c5ee94bb`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_0ea14934e08d`, `mem_c6ae264c1b94`, `mem_06a6a883d089`
- **RDNT：** `mem_206f45bb2341`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_f882522843fe`, `mem_17bf8129775f`, `mem_7e3e722ddeba`
- **ISRG：** `mem_986ca56f6c6f`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_704200ec23b3`, `mem_34c24c60b5f4`, `mem_de4db884aec0`
- **IQV：** `mem_d6c92acdfc79`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_07af1b7aa129`, `mem_cdae765076f6`, `mem_c84d49505f90`
- **NVDA：** `mem_8692ba561da1`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_b19732bd8737`, `mem_857eed1c7022`, `mem_c2d288594217`
- **HTFL：** `mem_d06372a1614d`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_8cc8152fa160`, `mem_8220489c5a47`, `mem_966c22cacd02`
- **CBLL：** `mem_4f61eba0fd01`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_4baee159bdfc`, `mem_93ac9898f320`, `mem_541ae1276dc2`
- **CAI：** `mem_ac85138da070`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_6f731cff7d18`, `mem_b0a486a7dce2`, `mem_e5fa8ffae7bd`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +3.72% | +3.88% | +4.44% | +4.89% | 否 |
| TEM | 5 | +24.73% | +22.93% | +26.37% | +23.25% | 是 |
| TEM | 20 | +11.92% | +11.63% | +12.45% | +1.85% | 是 |
| SDGR | 1 | +3.69% | +3.85% | +4.41% | +4.86% | 否 |
| SDGR | 5 | +13.69% | +11.89% | +15.33% | +12.21% | 否 |
| SDGR | 20 | -2.89% | -3.18% | -2.36% | -12.96% | 否 |
| CERT | 1 | +0.18% | +0.34% | +0.90% | +1.35% | 是 |
| CERT | 5 | +7.78% | +5.98% | +9.41% | +6.30% | 是 |
| CERT | 20 | +2.53% | +2.23% | +3.06% | -7.55% | 是 |
| NTRA | 1 | -3.10% | -2.94% | -2.38% | -1.93% | 是 |
| NTRA | 5 | +13.53% | +11.73% | +15.16% | +12.05% | 是 |
| NTRA | 20 | +9.81% | +9.51% | +10.34% | -0.27% | 是 |
| RXRX | 1 | +2.56% | +2.72% | +3.28% | +3.73% | 否 |
| RXRX | 5 | +4.15% | +2.35% | +5.79% | +2.67% | 是 |
| RXRX | 20 | +10.66% | +10.37% | +11.19% | +0.59% | 是 |
| SOPH | 1 | +2.94% | +3.10% | +3.66% | +4.11% | 否 |
| SOPH | 5 | +12.16% | +10.36% | +13.80% | +10.68% | 是 |
| SOPH | 20 | +4.94% | +4.64% | +5.47% | -5.13% | 是 |
| GH | 1 | -2.10% | -1.94% | -1.38% | -0.93% | 是 |
| GH | 5 | +12.14% | +10.34% | +13.78% | +10.66% | 是 |
| GH | 20 | +19.27% | +18.97% | +19.80% | +9.19% | 是 |
| ABCL | 1 | +0.74% | +0.90% | +1.46% | +1.91% | 否 |
| ABCL | 5 | +5.99% | +4.19% | +7.63% | +4.51% | 是 |
| ABCL | 20 | +10.74% | +10.45% | +11.27% | +0.67% | 是 |
| GEHC | 1 | +1.07% | +1.23% | +1.79% | +2.24% | 是 |
| GEHC | 5 | -0.80% | -2.60% | +0.84% | -2.28% | 否 |
| GEHC | 20 | -5.24% | -5.53% | -4.71% | -15.31% | 否 |
| RDNT | 1 | -1.57% | -1.41% | -0.85% | -0.39% | 否 |
| RDNT | 5 | -4.95% | -6.75% | -3.32% | -6.43% | 否 |
| RDNT | 20 | -6.85% | -7.14% | -6.32% | -16.92% | 否 |
| ISRG | 1 | +1.35% | +1.51% | +2.07% | +2.52% | 否 |
| ISRG | 5 | +3.12% | +1.32% | +4.75% | +1.64% | 否 |
| ISRG | 20 | +0.94% | +0.65% | +1.47% | -9.13% | 是 |
| IQV | 1 | +0.45% | +0.62% | +1.17% | +1.63% | 是 |
| IQV | 5 | +4.60% | +2.80% | +6.24% | +3.12% | 是 |
| IQV | 20 | +7.07% | +6.78% | +7.60% | -3.00% | 是 |
| NVDA | 1 | +2.24% | +2.40% | +2.96% | +3.41% | 否 |
| NVDA | 5 | +8.85% | +7.05% | +10.49% | +7.37% | 是 |
| NVDA | 20 | -7.00% | -7.30% | -6.47% | -17.08% | 否 |
| HTFL | 1 | +2.87% | +3.03% | +3.59% | +4.04% | 否 |
| HTFL | 5 | +3.50% | +1.70% | +5.13% | +2.02% | 是 |
| HTFL | 20 | -4.13% | -4.43% | -3.60% | -14.21% | 否 |
| CBLL | 1 | -0.17% | -0.01% | +0.55% | +1.00% | 是 |
| CBLL | 5 | +9.95% | +8.15% | +11.59% | +8.48% | 是 |
| CBLL | 20 | +22.68% | +22.38% | +23.21% | +12.60% | 是 |
| CAI | 1 | -0.38% | -0.22% | +0.34% | +0.79% | 是 |
| CAI | 5 | +3.04% | +1.24% | +4.68% | +1.56% | 是 |
| CAI | 20 | -8.58% | -8.87% | -8.05% | -18.65% | 否 |
