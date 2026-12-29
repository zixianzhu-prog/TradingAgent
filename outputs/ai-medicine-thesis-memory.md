# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 52 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.099129` → `0.082561`
### SDGR
- `forecastReturn`：`0.009031` → `0.018997`
### RXRX
- `forecastReturn`：`0.008961` → `-0.015911`
### ABCL
- `forecastReturn`：`0.001256` → `0.045248`
### CERT
- `forecastReturn`：`0.051572` → `0.063554`
### NTRA
- `forecastReturn`：`0.012161` → `0.064066`
### SOPH
- `forecastReturn`：`0.022334` → `0.037381`
### GH
- `forecastReturn`：`0.016997` → `0.00655`
### GEHC
- `forecastReturn`：`0.032926` → `0.024397`
### RDNT
- `forecastReturn`：`0.009581` → `0.020161`
### ISRG
- `forecastReturn`：`0.01461` → `0.017399`
### IQV
- `forecastReturn`：`0.001785` → `0.00205`
### NVDA
- `completenessScore`：`22` → `5`
- `forecastReturn`：`0.045903` → `0.00072`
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
- `forecastReturn`：`0.018036` → `0.009641`
### CBLL
- `forecastReturn`：`0.008374` → `0.014123`
### CAI
- `forecastReturn`：`-0.008056` → `-0.021795`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | premium; execution-sensitive | low | +8.26% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +1.90% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +6.36% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +6.41% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -1.59% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +3.74% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | +0.66% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +4.52% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +2.44% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +2.02% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +1.74% |
| IQV | None | reject | 61 | not obviously premium on sales; inspect quality and dilution | low | +0.21% |
| NVDA | None | revalidate | 5 | premium; execution-sensitive | low | +0.07% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +0.96% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | +1.41% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -2.18% |

## 决策引用记忆

- **TEM：** `mem_3ae25e34bdba`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_6feff564f69e`, `mem_46febfe49698`, `mem_a79b0cfdafcb`
- **SDGR：** `mem_ea311379caaf`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_98f7deb52c48`, `mem_f8f36baefed8`, `mem_891445543c69`
- **CERT：** `mem_cf5e941c4da9`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_476a5eda3193`, `mem_7caf171b8b74`, `mem_b4af3281cf0d`
- **NTRA：** `mem_f4b5b68d0d79`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_32dc080b16a0`, `mem_e18e6418cabc`, `mem_b270fe3c4d82`
- **RXRX：** `mem_378e09c4ab9b`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_cf41859bdcaa`, `mem_6e5eacc18f6a`, `mem_9d2db2cb1866`
- **SOPH：** `mem_2c648935bdab`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_83444fd2b343`, `mem_7a6c0ac2b60b`, `mem_c7686fb06636`
- **GH：** `mem_2a30d2108297`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_d8acde5e5ece`, `mem_29ddf72f2fe6`, `mem_933cacca2262`
- **ABCL：** `mem_045d73b5fcbc`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_b70023750419`, `mem_2bb832a8a258`, `mem_e2fe657836d1`
- **GEHC：** `mem_33a89ce3f97f`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_6c95bca85461`, `mem_a569e81f709a`, `mem_9ec38814e991`
- **RDNT：** `mem_5592d0208927`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_f020e54b29a2`, `mem_d19d7d1651bc`, `mem_0662087acccd`
- **ISRG：** `mem_b4ded07371ad`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_50b6dca8eada`, `mem_5fec8c791571`, `mem_cc86c053ddf8`
- **IQV：** `mem_6dfe0d7e4328`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_226ee0339757`, `mem_c461a864c3bb`, `mem_85f74235dec7`
- **NVDA：** `mem_7e2335ddbb41`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_97a49b2dbf94`, `mem_d420862c5819`, `mem_84f65ea55052`
- **HTFL：** `mem_3c68892ce7c5`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_4667d4bd9f4e`, `mem_15ae36739c64`, `mem_b368262de088`
- **CBLL：** `mem_fd47b2aa7168`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_17cf1df1fbd5`, `mem_531a9f32ba02`, `mem_5e0cda0f9980`
- **CAI：** `mem_14916c4e02c0`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_d2bbcbad113c`, `mem_5c92803f4672`, `mem_f69a353cc4c6`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -2.34% | -1.74% | -2.23% | -1.55% | 否 |
| TEM | 5 | -2.64% | -3.79% | -4.87% | -1.03% | 是 |
| TEM | 20 | +16.28% | +14.92% | +17.47% | +17.92% | 是 |
| SDGR | 1 | -1.77% | -1.17% | -1.66% | -0.98% | 是 |
| SDGR | 5 | -6.67% | -7.82% | -8.90% | -5.07% | 是 |
| SDGR | 20 | -2.73% | -4.09% | -1.55% | -1.09% | 否 |
| CERT | 1 | +0.46% | +1.06% | +0.57% | +1.26% | 是 |
| CERT | 5 | -1.94% | -3.10% | -4.17% | -0.34% | 否 |
| CERT | 20 | -1.00% | -2.36% | +0.19% | +0.64% | 否 |
| NTRA | 1 | -0.54% | +0.06% | -0.43% | +0.26% | 否 |
| NTRA | 5 | -2.33% | -3.48% | -4.56% | -0.73% | 是 |
| NTRA | 20 | +2.69% | +1.33% | +3.87% | +4.33% | 否 |
| RXRX | 1 | -3.57% | -2.97% | -3.46% | -2.78% | 是 |
| RXRX | 5 | -5.81% | -6.97% | -8.04% | -4.21% | 是 |
| RXRX | 20 | +4.61% | +3.26% | +5.80% | +6.26% | 是 |
| SOPH | 1 | -2.11% | -1.51% | -2.00% | -1.32% | 否 |
| SOPH | 5 | -8.09% | -9.24% | -10.31% | -6.48% | 是 |
| SOPH | 20 | -0.46% | -1.81% | +0.73% | +1.19% | 否 |
| GH | 1 | -0.83% | -0.23% | -0.72% | -0.03% | 否 |
| GH | 5 | +0.15% | -1.00% | -2.08% | +1.76% | 否 |
| GH | 20 | +12.18% | +10.83% | +13.37% | +13.83% | 是 |
| ABCL | 1 | -0.77% | -0.17% | -0.66% | +0.03% | 否 |
| ABCL | 5 | -5.75% | -6.91% | -7.98% | -4.15% | 是 |
| ABCL | 20 | +1.43% | +0.08% | +2.62% | +3.08% | 是 |
| GEHC | 1 | +0.08% | +0.68% | +0.19% | +0.87% | 是 |
| GEHC | 5 | +3.01% | +1.86% | +0.78% | +4.62% | 是 |
| GEHC | 20 | -5.83% | -7.18% | -4.64% | -4.18% | 是 |
| RDNT | 1 | +1.30% | +1.90% | +1.41% | +2.10% | 是 |
| RDNT | 5 | -1.62% | -2.77% | -3.85% | -0.02% | 否 |
| RDNT | 20 | -12.62% | -13.97% | -11.43% | -10.97% | 否 |
| ISRG | 1 | +0.32% | +0.92% | +0.43% | +1.11% | 是 |
| ISRG | 5 | +6.96% | +5.81% | +4.73% | +8.56% | 否 |
| ISRG | 20 | +2.21% | +0.85% | +3.40% | +3.85% | 否 |
| IQV | 1 | +0.11% | +0.71% | +0.22% | +0.91% | 是 |
| IQV | 5 | +2.96% | +1.81% | +0.73% | +4.56% | 是 |
| IQV | 20 | +11.06% | +9.71% | +12.25% | +12.71% | 是 |
| NVDA | 1 | -1.92% | -1.32% | -1.81% | -1.13% | 否 |
| NVDA | 5 | +2.17% | +1.01% | -0.06% | +3.77% | 是 |
| NVDA | 20 | -7.57% | -8.92% | -6.38% | -5.92% | 否 |
| HTFL | 1 | -0.07% | +0.53% | +0.04% | +0.73% | 是 |
| HTFL | 5 | +3.34% | +2.19% | +1.11% | +4.95% | 否 |
| HTFL | 20 | -7.26% | -8.61% | -6.07% | -5.61% | 否 |
| CBLL | 1 | -0.39% | +0.22% | -0.28% | +0.41% | 否 |
| CBLL | 5 | -1.27% | -2.43% | -3.50% | +0.33% | 是 |
| CBLL | 20 | +3.27% | +1.91% | +4.46% | +4.91% | 否 |
| CAI | 1 | -1.36% | -0.76% | -1.25% | -0.56% | 是 |
| CAI | 5 | -0.51% | -1.67% | -2.74% | +1.09% | 是 |
| CAI | 20 | -7.22% | -8.58% | -6.03% | -5.58% | 否 |
