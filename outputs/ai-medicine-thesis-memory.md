# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 31 个不同状态快照；本次 15 家发生变化，共 15 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.010605` → `-0.016894`
### SDGR
- `forecastReturn`：`0.012965` → `0.046476`
### RXRX
- `forecastReturn`：`-0.021287` → `-0.034614`
### ABCL
- `forecastReturn`：`-0.017129` → `0.009719`
### CERT
- `forecastReturn`：`0.006289` → `0.002556`
### NTRA
- `forecastReturn`：`-0.027007` → `-0.019839`
### SOPH
- `forecastReturn`：`0.036567` → `0.015651`
### GH
- `forecastReturn`：`-0.005544` → `0.010396`
### GEHC
- `forecastReturn`：`0.004403` → `-0.016138`
### RDNT
- `forecastReturn`：`-0.006433` → `-0.009129`
### ISRG
- `forecastReturn`：`0.001754` → `0.011772`
### NVDA
- `forecastReturn`：`0.042626` → `0.079814`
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
- `forecastReturn`：`-0.003027` → `-0.00863`
### CBLL
- `forecastReturn`：`-0.016306` → `-0.019623`
### CAI
- `forecastReturn`：`-0.026541` → `0.002877`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -1.69% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +4.65% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +0.26% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -1.98% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -3.46% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +1.57% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | +1.04% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +0.97% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -1.61% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | -0.91% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +1.18% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | -0.05% |
| NVDA | None | revalidate | 5 | premium; execution-sensitive | low | +7.98% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -0.86% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -1.96% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +0.29% |

## 决策引用记忆

- **TEM：** `mem_aada5fd3d554`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_1403e71fa0c8`, `mem_b19acc614df1`, `mem_6fd189cf4db7`
- **SDGR：** `mem_cd32b9a7ffd7`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_238339b10f9a`, `mem_facf85da6378`, `mem_204c597a14f1`
- **CERT：** `mem_02d4a26e6006`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_1e450b19787e`, `mem_00c26b52b411`
- **NTRA：** `mem_eac1e06b5ec5`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_7b1091b9e2bc`, `mem_94c11bc27310`
- **RXRX：** `mem_7322b78bc8fb`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_f2df8b942a0f`, `mem_518ae2a6217f`, `mem_13c311fe141d`
- **SOPH：** `mem_4b45cca18732`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_e0585aba9204`, `mem_df9463433d82`
- **GH：** `mem_a19b741ca217`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_cfb0d0deca8b`, `mem_30aac7f98dfa`
- **ABCL：** `mem_ecc44cbe6de9`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_8200a574a128`, `mem_cf1572cab1aa`, `mem_72019f9571ec`
- **GEHC：** `mem_28f9bf1d78fa`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_dfaabb5efe3f`, `mem_1cf13693aedb`
- **RDNT：** `mem_5993cf7f375c`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_75674d2708b2`, `mem_2dbfbdf740a7`
- **ISRG：** `mem_b97b7f611450`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_a333aac2077a`, `mem_0690d417b48b`
- **IQV：** `mem_b9c635bbaf1d`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_79a565cd2000`, `mem_a377491066b6`
- **NVDA：** `mem_243b8380b717`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_163205e82cf9`, `mem_f881b1ae706b`, `mem_f702730962e1`
- **HTFL：** `mem_6beab63b332c`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_55ab15c53465`, `mem_fe09755a00bc`
- **CBLL：** `mem_e5d40b0cac12`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_728837b51cae`, `mem_375e4c3d5de3`
- **CAI：** `mem_be224a88b273`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_f5f55710769f`, `mem_e6a4d3e2eb9f`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -2.31% | -1.63% | -2.21% | -0.75% | 是 |
| TEM | 5 | +5.02% | +6.36% | +4.00% | +3.99% | 是 |
| TEM | 20 | -15.56% | -11.80% | -11.58% | -18.83% | 否 |
| SDGR | 1 | -3.23% | -2.55% | -3.13% | -1.67% | 否 |
| SDGR | 5 | -5.19% | -3.86% | -6.22% | -6.23% | 否 |
| SDGR | 20 | -5.37% | -1.61% | -1.39% | -8.63% | 否 |
| CERT | 1 | -0.98% | -0.30% | -0.87% | +0.58% | 否 |
| CERT | 5 | -0.18% | +1.15% | -1.21% | -1.22% | 否 |
| NTRA | 1 | -0.06% | +0.62% | +0.04% | +1.50% | 否 |
| NTRA | 5 | -4.58% | -3.25% | -5.61% | -5.62% | 是 |
| RXRX | 1 | -4.59% | -3.91% | -4.48% | -3.03% | 是 |
| RXRX | 5 | +7.59% | +8.92% | +6.56% | +6.55% | 否 |
| RXRX | 20 | -10.61% | -6.85% | -6.63% | -13.87% | 否 |
| SOPH | 1 | -3.10% | -2.42% | -2.99% | -1.54% | 否 |
| SOPH | 5 | -2.36% | -1.03% | -3.39% | -3.40% | 否 |
| GH | 1 | -1.54% | -0.86% | -1.43% | +0.02% | 否 |
| GH | 5 | +0.08% | +1.41% | -0.95% | -0.96% | 否 |
| ABCL | 1 | -2.34% | -1.67% | -2.24% | -0.78% | 是 |
| ABCL | 5 | +13.09% | +14.42% | +12.06% | +12.05% | 否 |
| ABCL | 20 | +0.26% | +4.02% | +4.24% | -3.00% | 是 |
| GEHC | 1 | -0.40% | +0.28% | -0.29% | +1.16% | 是 |
| GEHC | 5 | +0.46% | +1.79% | -0.57% | -0.58% | 否 |
| RDNT | 1 | -0.18% | +0.50% | -0.08% | +1.38% | 是 |
| RDNT | 5 | -2.37% | -1.04% | -3.40% | -3.41% | 是 |
| ISRG | 1 | -1.63% | -0.95% | -1.52% | -0.07% | 是 |
| ISRG | 5 | -1.94% | -0.61% | -2.97% | -2.98% | 是 |
| IQV | 1 | +0.12% | +0.80% | +0.23% | +1.68% | 否 |
| IQV | 5 | +3.78% | +5.11% | +2.75% | +2.74% | 是 |
| NVDA | 1 | -7.27% | -6.59% | -7.16% | -5.71% | 否 |
| NVDA | 5 | -14.46% | -13.13% | -15.49% | -15.50% | 否 |
| NVDA | 20 | -26.69% | -22.92% | -22.71% | -29.95% | 否 |
| HTFL | 1 | -2.87% | -2.20% | -2.77% | -1.31% | 是 |
| HTFL | 5 | -4.53% | -3.20% | -5.56% | -5.57% | 否 |
| CBLL | 1 | -3.03% | -2.35% | -2.92% | -1.47% | 是 |
| CBLL | 5 | -1.19% | +0.15% | -2.22% | -2.23% | 是 |
| CAI | 1 | -2.02% | -1.34% | -1.91% | -0.46% | 否 |
| CAI | 5 | -2.78% | -1.45% | -3.81% | -3.82% | 否 |
