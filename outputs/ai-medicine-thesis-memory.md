# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 46 个不同状态快照；本次 16 家发生变化，共 16 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.017346` → `-0.030216`
### SDGR
- `forecastReturn`：`-0.041644` → `-0.058616`
### RXRX
- `forecastReturn`：`-0.091119` → `-0.065893`
### ABCL
- `forecastReturn`：`-0.024452` → `-0.00926`
### CERT
- `forecastReturn`：`0.035278` → `0.02339`
### NTRA
- `forecastReturn`：`-0.027231` → `-0.055773`
### SOPH
- `forecastReturn`：`-0.023352` → `-0.025842`
### GH
- `forecastReturn`：`-0.005347` → `-0.009988`
### GEHC
- `forecastReturn`：`0.008507` → `0.023482`
### RDNT
- `forecastReturn`：`0.030986` → `0.0185`
### ISRG
- `forecastReturn`：`-0.013712` → `-0.008739`
### IQV
- `forecastReturn`：`0.004766` → `0.003493`
### NVDA
- `forecastReturn`：`-0.008817` → `0.008327`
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
- `forecastReturn`：`0.001492` → `-0.008569`
### CBLL
- `forecastReturn`：`-0.0236` → `-0.025293`
### CAI
- `forecastReturn`：`-0.030514` → `-0.048623`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -3.02% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -5.86% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +2.34% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -5.58% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -6.59% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | -2.58% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | -1.00% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -0.93% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +2.35% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +1.85% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -0.87% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.35% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | +0.83% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -0.86% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -2.53% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -4.86% |

## 决策引用记忆

- **TEM：** `mem_8c1706bfb580`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_355ae22aca80`, `mem_fe1b5c6ea285`, `mem_dfabc1a6b3b8`
- **SDGR：** `mem_bc487466cffd`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_d46d9be27970`, `mem_6fe89a89d195`, `mem_2f91dead852a`
- **CERT：** `mem_162b50780460`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_a06835302c56`, `mem_a5ce44c355a4`, `mem_8d6002317769`
- **NTRA：** `mem_b1ae4fdab716`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_16fb304f897f`, `mem_4f0b3d13b4f9`, `mem_98ee99aee31b`
- **RXRX：** `mem_72b3b3b25aa3`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_a4c6cf9532f3`, `mem_d3095fc23daa`, `mem_6f9d7fe653ff`
- **SOPH：** `mem_7189d5fb23c2`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_edd40eb47ac9`, `mem_eff540f9e9d6`, `mem_1758c3dda896`
- **GH：** `mem_39c775f411ca`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_7cb3e1f04199`, `mem_908a1a60c2d8`, `mem_899fc3fafd4c`
- **ABCL：** `mem_42a9650d41c3`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_e765d0a71e6f`, `mem_691378fe729a`, `mem_694d9df15778`
- **GEHC：** `mem_b3865f7a9c1b`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_1b246dd1b2a0`, `mem_98a9539aa5dc`, `mem_fef956b86bd7`
- **RDNT：** `mem_0120ea94cde4`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_e05a72c5bff3`, `mem_b309f9fa8705`, `mem_4320eaf06a9c`
- **ISRG：** `mem_1b644c6edd64`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_0531d003fb8f`, `mem_1646bfbee18a`, `mem_c2022acba2a0`
- **IQV：** `mem_b8d853b50973`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_e1a545e1dab1`, `mem_3921aca87eea`, `mem_734d533953f3`
- **NVDA：** `mem_af612d71d3f7`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_0fe7b1b17aba`, `mem_18c80d26b42d`, `mem_593b624869df`
- **HTFL：** `mem_0b1914c17731`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_24f0253086b8`, `mem_a15122098bc0`, `mem_127005c6cdcb`
- **CBLL：** `mem_05b213e7ee1c`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_23decbd5609e`, `mem_5ad19d2df80c`, `mem_2d40151da0c5`
- **CAI：** `mem_2fa8e95210c0`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_547f75b543ee`, `mem_a7d54f32d36d`, `mem_2b8a9bfd977e`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +7.44% | +6.97% | +7.60% | +7.16% | 否 |
| TEM | 5 | +29.42% | +24.29% | +29.79% | +27.51% | 是 |
| TEM | 20 | +32.93% | +26.63% | +32.64% | +19.59% | 是 |
| SDGR | 1 | +4.51% | +4.04% | +4.67% | +4.23% | 否 |
| SDGR | 5 | +17.24% | +12.11% | +17.60% | +15.32% | 否 |
| SDGR | 20 | +14.94% | +8.65% | +14.65% | +1.60% | 是 |
| CERT | 1 | +0.77% | +0.29% | +0.93% | +0.48% | 是 |
| CERT | 5 | +11.11% | +5.98% | +11.47% | +9.19% | 是 |
| CERT | 20 | +5.39% | -0.91% | +5.10% | -7.95% | 是 |
| NTRA | 1 | +2.79% | +2.32% | +2.95% | +2.51% | 否 |
| NTRA | 5 | +13.88% | +8.75% | +14.24% | +11.96% | 否 |
| NTRA | 20 | +19.84% | +13.54% | +19.55% | +6.50% | 是 |
| RXRX | 1 | +8.47% | +8.00% | +8.63% | +8.19% | 否 |
| RXRX | 5 | +18.08% | +12.95% | +18.44% | +16.17% | 否 |
| RXRX | 20 | +31.92% | +25.63% | +31.63% | +18.58% | 是 |
| SOPH | 1 | -0.99% | -1.47% | -0.83% | -1.28% | 是 |
| SOPH | 5 | +9.58% | +4.44% | +9.94% | +7.66% | 是 |
| SOPH | 20 | +12.22% | +5.93% | +11.93% | -1.12% | 是 |
| GH | 1 | +2.27% | +1.79% | +2.43% | +1.98% | 否 |
| GH | 5 | +9.79% | +4.66% | +10.15% | +7.87% | 否 |
| GH | 20 | +23.44% | +17.15% | +23.15% | +10.10% | 是 |
| ABCL | 1 | -0.69% | -1.16% | -0.53% | -0.97% | 是 |
| ABCL | 5 | +6.44% | +1.31% | +6.80% | +4.52% | 是 |
| ABCL | 20 | +18.86% | +12.57% | +18.57% | +5.52% | 是 |
| GEHC | 1 | +0.86% | +0.39% | +1.02% | +0.58% | 是 |
| GEHC | 5 | +1.15% | -3.98% | +1.52% | -0.76% | 是 |
| GEHC | 20 | -3.48% | -9.78% | -3.77% | -16.82% | 否 |
| RDNT | 1 | -2.08% | -2.56% | -1.92% | -2.37% | 否 |
| RDNT | 5 | -7.09% | -12.22% | -6.72% | -9.00% | 是 |
| RDNT | 20 | -9.18% | -15.47% | -9.47% | -22.52% | 否 |
| ISRG | 1 | +3.75% | +3.27% | +3.91% | +3.46% | 否 |
| ISRG | 5 | +3.18% | -1.96% | +3.54% | +1.26% | 否 |
| ISRG | 20 | +6.12% | -0.17% | +5.83% | -7.22% | 是 |
| IQV | 1 | +1.26% | +0.79% | +1.42% | +0.98% | 是 |
| IQV | 5 | +6.24% | +1.11% | +6.60% | +4.32% | 否 |
| IQV | 20 | +10.16% | +3.87% | +9.87% | -3.18% | 是 |
| NVDA | 1 | +4.44% | +3.96% | +4.60% | +4.15% | 是 |
| NVDA | 5 | +12.74% | +7.61% | +13.10% | +10.82% | 是 |
| NVDA | 20 | +10.60% | +4.31% | +10.31% | -2.74% | 是 |
| HTFL | 1 | -1.10% | -1.57% | -0.94% | -1.38% | 是 |
| HTFL | 5 | +2.13% | -3.01% | +2.49% | +0.21% | 是 |
| HTFL | 20 | -8.88% | -15.17% | -9.17% | -22.22% | 是 |
| CBLL | 1 | +1.75% | +1.28% | +1.91% | +1.47% | 否 |
| CBLL | 5 | +7.08% | +1.94% | +7.44% | +5.16% | 否 |
| CBLL | 20 | +18.70% | +12.41% | +18.41% | +5.36% | 是 |
| CAI | 1 | +2.50% | +2.02% | +2.66% | +2.21% | 否 |
| CAI | 5 | +5.39% | +0.26% | +5.75% | +3.47% | 是 |
| CAI | 20 | -2.02% | -8.32% | -2.31% | -15.36% | 否 |
