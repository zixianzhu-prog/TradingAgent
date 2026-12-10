# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 35 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.011552` → `0.059432`
### SDGR
- `forecastReturn`：`-0.019126` → `-0.049199`
### RXRX
- `forecastReturn`：`-0.033945` → `0.023576`
### ABCL
- `forecastReturn`：`0.019944` → `0.023621`
### CERT
- `forecastReturn`：`0.041518` → `0.076338`
### NTRA
- `forecastReturn`：`-0.00968` → `0.016902`
### SOPH
- `forecastReturn`：`0.009717` → `0.043296`
### GH
- `forecastReturn`：`0.007098` → `0.050157`
### GEHC
- `forecastReturn`：`0.002053` → `0.035116`
### RDNT
- `forecastReturn`：`-0.002247` → `0.014753`
### ISRG
- `forecastReturn`：`0.010127` → `0.005547`
### IQV
- `forecastReturn`：`0.004171` → `0.016224`
### NVDA
- `completenessScore`：`0` → `7`
- `forecastReturn`：`0.051937` → `0.089553`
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
- `forecastReturn`：`-0.003265` → `0.063048`
### CBLL
- `forecastReturn`：`0.001662` → `0.01921`
### CAI
- `forecastReturn`：`-0.021304` → `0.057153`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | +5.94% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -4.92% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +7.63% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +1.69% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | +2.36% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +4.33% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | +5.02% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +2.36% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +3.51% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +1.48% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +0.55% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +1.62% |
| NVDA | None | revalidate | 7 | premium; execution-sensitive | low | +8.96% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +6.30% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | +1.92% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +5.72% |

## 决策引用记忆

- **TEM：** `mem_91da1c1f34db`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_05f6b33f53e3`, `mem_7358602a2243`, `mem_307e14313205`
- **SDGR：** `mem_d0cced1b715a`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_14f0a47f040c`, `mem_c0ae399ae1af`, `mem_a092fff409e7`
- **CERT：** `mem_0a465e7efa11`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_ec4b72d6b0c6`, `mem_1dc7330bc051`, `mem_97511ba63688`
- **NTRA：** `mem_4233cf78a981`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_e7a0ca0b52ab`, `mem_ff00a38d10e7`, `mem_e5a767d47e12`
- **RXRX：** `mem_02baf6d570c8`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_95c02218626c`, `mem_1257c2ca7df8`, `mem_3d4e1f638c46`
- **SOPH：** `mem_efb791ae3b45`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_79864505e501`, `mem_ec3853a9c41f`, `mem_cccc54cd6084`
- **GH：** `mem_bc2e02a881b6`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_d3058dcacb94`, `mem_8ab3a802a816`, `mem_fe05f315cd7d`
- **ABCL：** `mem_70bce9192087`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_6afbdffd79a8`, `mem_ffde92327768`, `mem_9d2ce95b22af`
- **GEHC：** `mem_16adf8f46bb9`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_73bc41914122`, `mem_b7e3d70330d6`
- **RDNT：** `mem_bb373c8178e9`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_a172ba6f775e`, `mem_63ba1224a203`
- **ISRG：** `mem_eed3c47a2d90`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_e09ab68e567e`, `mem_0d96d11654bd`
- **IQV：** `mem_ef2a689b2521`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_382d68cf4a93`, `mem_3b0170fb06c4`
- **NVDA：** `mem_acf1e47aec37`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_4baac50de5cd`, `mem_f5dcf32879c6`, `mem_8827d65be8c4`
- **HTFL：** `mem_c834ea2506f0`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_84f5f93e6ae0`, `mem_ec4e3720ecb5`
- **CBLL：** `mem_82be075d2470`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_c0fb499680ab`, `mem_24c8defc7da5`
- **CAI：** `mem_b9305abf535c`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_66f7c57b9b46`, `mem_2fa7ac898652`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -11.30% | -8.90% | -9.35% | -9.33% | 否 |
| TEM | 5 | -12.00% | -7.70% | -10.75% | -7.59% | 否 |
| TEM | 20 | -31.58% | -24.68% | -26.97% | -32.25% | 否 |
| SDGR | 1 | -3.69% | -1.29% | -1.74% | -1.71% | 是 |
| SDGR | 5 | -8.77% | -4.46% | -7.52% | -4.35% | 否 |
| SDGR | 20 | -28.63% | -21.72% | -24.01% | -29.29% | 否 |
| CERT | 1 | -6.41% | -4.01% | -4.46% | -4.43% | 否 |
| CERT | 5 | -9.41% | -5.11% | -8.16% | -5.00% | 否 |
| CERT | 20 | -14.14% | -7.23% | -9.52% | -14.80% | 是 |
| NTRA | 1 | -6.52% | -4.12% | -4.57% | -4.55% | 是 |
| NTRA | 5 | -8.16% | -3.85% | -6.90% | -3.74% | 是 |
| NTRA | 20 | -10.14% | -3.24% | -5.53% | -10.81% | 是 |
| RXRX | 1 | -7.02% | -4.62% | -5.07% | -5.05% | 是 |
| RXRX | 5 | -14.74% | -10.43% | -13.48% | -10.32% | 是 |
| RXRX | 20 | -17.22% | -10.32% | -12.61% | -17.89% | 是 |
| SOPH | 1 | -4.85% | -2.44% | -2.90% | -2.87% | 否 |
| SOPH | 5 | -7.95% | -3.65% | -6.70% | -3.54% | 是 |
| SOPH | 20 | -14.62% | -7.72% | -10.01% | -15.29% | 否 |
| GH | 1 | -6.27% | -3.86% | -4.32% | -4.29% | 否 |
| GH | 5 | -5.76% | -1.46% | -4.51% | -1.35% | 否 |
| GH | 20 | -1.05% | +5.86% | +3.57% | -1.71% | 否 |
| ABCL | 1 | -2.25% | +0.15% | -0.30% | -0.27% | 否 |
| ABCL | 5 | -7.34% | -3.03% | -6.08% | -2.92% | 是 |
| ABCL | 20 | -10.59% | -3.68% | -5.97% | -11.25% | 否 |
| GEHC | 1 | -5.24% | -2.84% | -3.29% | -3.26% | 否 |
| GEHC | 5 | -5.28% | -0.97% | -4.03% | -0.86% | 是 |
| RDNT | 1 | -5.98% | -3.58% | -4.04% | -4.01% | 是 |
| RDNT | 5 | -2.45% | +1.86% | -1.19% | +1.97% | 是 |
| ISRG | 1 | -6.73% | -4.33% | -4.78% | -4.76% | 否 |
| ISRG | 5 | -5.11% | -0.80% | -3.86% | -0.69% | 是 |
| IQV | 1 | -2.98% | -0.58% | -1.04% | -1.01% | 否 |
| IQV | 5 | -1.27% | +3.04% | -0.01% | +3.15% | 否 |
| NVDA | 1 | -4.39% | -1.99% | -2.44% | -2.41% | 否 |
| NVDA | 5 | -15.07% | -10.77% | -13.82% | -10.66% | 否 |
| NVDA | 20 | -26.90% | -19.99% | -22.28% | -27.56% | 否 |
| HTFL | 1 | -8.74% | -6.34% | -6.79% | -6.76% | 是 |
| HTFL | 5 | -10.57% | -6.27% | -9.32% | -6.16% | 是 |
| CBLL | 1 | -2.00% | +0.40% | -0.06% | -0.03% | 否 |
| CBLL | 5 | -1.92% | +2.39% | -0.67% | +2.50% | 是 |
| CAI | 1 | -11.22% | -8.82% | -9.27% | -9.24% | 是 |
| CAI | 5 | -9.20% | -4.89% | -7.94% | -4.78% | 是 |
