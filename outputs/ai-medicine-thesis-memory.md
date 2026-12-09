# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 33 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.012096` → `-0.034067`
### SDGR
- `forecastReturn`：`0.004965` → `0.023201`
### RXRX
- `forecastReturn`：`-0.037307` → `-0.034815`
### ABCL
- `forecastReturn`：`0.012346` → `-0.009654`
### CERT
- `forecastReturn`：`-2.2e-05` → `0.026048`
### NTRA
- `forecastReturn`：`-0.037854` → `-0.026145`
### SOPH
- `forecastReturn`：`-0.003557` → `0.005389`
### GH
- `forecastReturn`：`0.005959` → `-0.004025`
### GEHC
- `forecastReturn`：`-0.005251` → `0.017782`
### RDNT
- `forecastReturn`：`0.001673` → `-0.009088`
### ISRG
- `forecastReturn`：`0.016045` → `0.007467`
### IQV
- `forecastReturn`：`0.004579` → `0.005817`
### NVDA
- `completenessScore`：`5` → `0`
- `forecastReturn`：`0.059496` → `0.096292`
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
- `forecastReturn`：`-0.007851` → `-0.017275`
### CBLL
- `forecastReturn`：`0.002143` → `-0.014949`
### CAI
- `forecastReturn`：`0.01431` → `-0.03433`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -3.41% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +2.32% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +2.60% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -2.61% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -3.48% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +0.54% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | -0.40% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -0.97% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +1.78% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | -0.91% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +0.75% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.58% |
| NVDA | None | revalidate | 0 | premium; execution-sensitive | low | +9.63% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -1.73% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -1.49% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -3.43% |

## 决策引用记忆

- **TEM：** `mem_de163cf67560`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_c0ed500c6dda`, `mem_57759c1502f1`, `mem_789be8dca6e3`
- **SDGR：** `mem_fb0d82cf5ae9`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_20fc5b48bc74`, `mem_2935e77a4a36`, `mem_e0ce8e0a71ff`
- **CERT：** `mem_52c78a3331e6`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_832f3c19cdb7`, `mem_12642c97257c`
- **NTRA：** `mem_e418ba1c6db8`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_00b12ac11075`, `mem_2a5199a9b7dd`
- **RXRX：** `mem_4210c0474e91`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_150b5a635f32`, `mem_9338b39325ad`, `mem_ec53d74ae5da`
- **SOPH：** `mem_0c93ef03256e`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_ef031810d1b2`, `mem_e9397da97c7f`
- **GH：** `mem_6602d88df826`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_492b730756bf`, `mem_89237944e0ff`
- **ABCL：** `mem_ba0e8c9a24a6`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_46500d5a6035`, `mem_f1965b888e53`, `mem_650125221d78`
- **GEHC：** `mem_d7f3333a79a4`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_87cb5410eb49`, `mem_bd9285d5a2c9`
- **RDNT：** `mem_1967f2b37f1f`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_2e776095fc84`, `mem_9ce47bc5e41c`
- **ISRG：** `mem_045f7ab206eb`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_6951d28c7fd6`, `mem_4dfa978a1202`
- **IQV：** `mem_e04e724dd736`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_79a565cd2000`, `mem_db2f4c9ca776`
- **NVDA：** `mem_083844db6cd3`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_1a5058c7120a`, `mem_a7925e0f28da`, `mem_8662e616839e`
- **HTFL：** `mem_dc0ce62ea8e0`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_6edfde2d39ac`, `mem_caa07129c2d4`
- **CBLL：** `mem_3ca81479335f`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_5b82ed3dc221`, `mem_62dda6f6d4ab`
- **CAI：** `mem_9f9272b8de81`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_6fdea7602d57`, `mem_0d15299547a1`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +0.76% | +0.62% | +0.75% | +2.75% | 否 |
| TEM | 5 | -4.45% | -2.17% | -6.99% | -3.22% | 是 |
| TEM | 20 | -26.97% | -22.91% | -25.40% | -27.92% | 是 |
| SDGR | 1 | -1.87% | -2.01% | -1.89% | +0.12% | 否 |
| SDGR | 5 | -12.03% | -9.74% | -14.56% | -10.80% | 是 |
| SDGR | 20 | -26.05% | -21.99% | -24.48% | -27.00% | 是 |
| CERT | 1 | +1.58% | +1.44% | +1.56% | +3.57% | 是 |
| CERT | 5 | +1.44% | +3.73% | -1.09% | +2.67% | 是 |
| NTRA | 1 | +3.49% | +3.35% | +3.48% | +5.48% | 否 |
| NTRA | 5 | -3.39% | -1.10% | -5.92% | -2.16% | 是 |
| RXRX | 1 | -0.48% | -0.62% | -0.50% | +1.51% | 是 |
| RXRX | 5 | -8.57% | -6.29% | -11.11% | -7.34% | 是 |
| RXRX | 20 | -18.68% | -14.62% | -17.11% | -19.63% | 否 |
| SOPH | 1 | +1.52% | +1.39% | +1.51% | +3.51% | 是 |
| SOPH | 5 | +0.45% | +2.74% | -2.08% | +1.68% | 是 |
| GH | 1 | +1.08% | +0.94% | +1.06% | +3.07% | 是 |
| GH | 5 | +1.17% | +3.46% | -1.36% | +2.40% | 否 |
| ABCL | 1 | -4.69% | -4.83% | -4.71% | -2.70% | 否 |
| ABCL | 5 | -3.61% | -1.32% | -6.15% | -2.38% | 是 |
| ABCL | 20 | -7.01% | -2.95% | -5.44% | -7.96% | 否 |
| GEHC | 1 | -0.44% | -0.58% | -0.46% | +1.55% | 是 |
| GEHC | 5 | -0.53% | +1.75% | -3.07% | +0.70% | 是 |
| RDNT | 1 | -2.60% | -2.73% | -2.61% | -0.61% | 是 |
| RDNT | 5 | +1.14% | +3.43% | -1.39% | +2.37% | 是 |
| ISRG | 1 | -0.39% | -0.53% | -0.41% | +1.60% | 否 |
| ISRG | 5 | -0.19% | +2.10% | -2.72% | +1.04% | 否 |
| IQV | 1 | +0.12% | +0.80% | +0.23% | +1.68% | 否 |
| IQV | 5 | +3.02% | +5.31% | +0.49% | +4.25% | 否 |
| NVDA | 1 | +3.14% | +3.00% | +3.12% | +5.12% | 是 |
| NVDA | 5 | -16.83% | -14.55% | -19.37% | -15.60% | 否 |
| NVDA | 20 | -26.50% | -22.44% | -24.93% | -27.44% | 否 |
| HTFL | 1 | -0.38% | -0.52% | -0.40% | +1.61% | 是 |
| HTFL | 5 | -6.60% | -4.31% | -9.13% | -5.37% | 否 |
| CBLL | 1 | -1.98% | -2.12% | -2.00% | +0.00% | 是 |
| CBLL | 5 | -3.44% | -1.15% | -5.97% | -2.21% | 是 |
| CAI | 1 | +1.64% | +1.50% | +1.62% | +3.63% | 是 |
| CAI | 5 | -5.98% | -3.70% | -8.52% | -4.75% | 是 |
