# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 42 个不同状态快照；本次 16 家发生变化，共 16 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.011697` → `-0.026798`
### SDGR
- `forecastReturn`：`-0.057827` → `-0.084124`
### RXRX
- `forecastReturn`：`-0.013467` → `-0.024812`
### ABCL
- `forecastReturn`：`0.003275` → `-0.01291`
### CERT
- `forecastReturn`：`0.052913` → `0.014415`
### NTRA
- `forecastReturn`：`-0.048596` → `-0.032976`
### SOPH
- `forecastReturn`：`0.007902` → `-0.007164`
### GH
- `forecastReturn`：`-0.011842` → `-0.018057`
### GEHC
- `forecastReturn`：`0.01423` → `-0.016175`
### RDNT
- `forecastReturn`：`0.035332` → `0.015994`
### ISRG
- `forecastReturn`：`-0.019602` → `-0.025216`
### IQV
- `forecastReturn`：`-0.006234` → `-0.023492`
### NVDA
- `forecastReturn`：`0.054393` → `-0.007142`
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
- `forecastReturn`：`0.013366` → `-0.017114`
### CBLL
- `forecastReturn`：`-0.029804` → `-0.025787`
### CAI
- `forecastReturn`：`0.022336` → `0.001264`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -2.68% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -8.41% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +1.44% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -3.30% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -2.48% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | -0.72% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | -1.81% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -1.29% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -1.62% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +1.60% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -2.52% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | -2.35% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | -0.71% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -1.71% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -2.58% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +0.13% |

## 决策引用记忆

- **TEM：** `mem_9d1a437e06ae`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_7418995db2df`, `mem_96461da7c75d`, `mem_4b60ac8aef17`
- **SDGR：** `mem_ae0700a2b8fb`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_3b794457d0eb`, `mem_22d71797095f`, `mem_b9014768dc2a`
- **CERT：** `mem_ce1a82671256`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_0b4ffa86cc19`, `mem_5574e78482e2`, `mem_5ba8b85310b8`
- **NTRA：** `mem_1d1754e28c32`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_77d3d189ffbd`, `mem_990d67c16f1e`, `mem_b75960af4682`
- **RXRX：** `mem_d651e9687e1f`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_de30eb7b1fb7`, `mem_f03eec0b14cd`, `mem_e7f32b6a4134`
- **SOPH：** `mem_2e8518d12204`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_9cae0998680a`, `mem_038681e49ef6`, `mem_b7afdfde0c2d`
- **GH：** `mem_bc0e0ac11d09`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_9e3409ec2668`, `mem_7083e58fcea1`, `mem_4c8a9d5526cc`
- **ABCL：** `mem_bfdbafc2ae69`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_943d1e81af7d`, `mem_43bc3877081b`, `mem_d19b92c13dfa`
- **GEHC：** `mem_3c70204844a5`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_ae93b2be377d`, `mem_6345953eda0c`, `mem_2fc3878b7837`
- **RDNT：** `mem_6df37fc41d86`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_2ff324215cb1`, `mem_3158c7644efc`, `mem_7b629c4e8011`
- **ISRG：** `mem_276ef1d4a284`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_ed2849c4c9c9`, `mem_bbf534f5a104`, `mem_b9b667445a68`
- **IQV：** `mem_20dd5ead3615`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_b7a6a5e2503c`, `mem_890e8eb7e8dd`, `mem_aaa6a2a11faf`
- **NVDA：** `mem_1fcf94899fd9`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_73a40fcb3ac5`, `mem_0cbbcf82ba51`, `mem_d2f01d3ea6ce`
- **HTFL：** `mem_807b20d76684`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_f177d3c3002f`, `mem_f7dd6f5384c5`, `mem_572378902d78`
- **CBLL：** `mem_f5f40a239ce8`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_257b85e5904c`, `mem_f2bbc469fdf4`, `mem_846106097f63`
- **CAI：** `mem_76a7a92092ad`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_8fe52fec5506`, `mem_33a863351522`, `mem_62fd4884b493`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +0.84% | +0.83% | +1.57% | +0.96% | 是 |
| TEM | 5 | -12.42% | -7.44% | -7.41% | -8.88% | 否 |
| TEM | 20 | -12.71% | -6.73% | -6.96% | -19.28% | 否 |
| SDGR | 1 | +1.41% | +1.40% | +2.15% | +1.53% | 否 |
| SDGR | 5 | -5.82% | -0.84% | -0.80% | -2.27% | 是 |
| SDGR | 20 | -10.41% | -4.43% | -4.66% | -16.98% | 否 |
| CERT | 1 | +4.05% | +4.03% | +4.78% | +4.17% | 是 |
| CERT | 5 | -6.26% | -1.28% | -1.25% | -2.72% | 否 |
| CERT | 20 | -6.77% | -0.79% | -1.03% | -13.34% | 否 |
| NTRA | 1 | +3.90% | +3.88% | +4.63% | +4.02% | 否 |
| NTRA | 5 | +0.57% | +5.55% | +5.58% | +4.11% | 否 |
| NTRA | 20 | +7.50% | +13.48% | +13.25% | +0.93% | 是 |
| RXRX | 1 | -1.12% | -1.13% | -0.38% | -1.00% | 是 |
| RXRX | 5 | -17.00% | -12.02% | -11.99% | -13.46% | 是 |
| RXRX | 20 | -2.21% | +3.77% | +3.54% | -8.78% | 否 |
| SOPH | 1 | -0.39% | -0.40% | +0.34% | -0.27% | 否 |
| SOPH | 5 | -6.68% | -1.70% | -1.67% | -3.13% | 否 |
| SOPH | 20 | -14.70% | -8.72% | -8.95% | -21.27% | 否 |
| GH | 1 | +2.40% | +2.38% | +3.13% | +2.51% | 否 |
| GH | 5 | +1.58% | +6.56% | +6.59% | +5.13% | 是 |
| GH | 20 | +19.49% | +25.47% | +25.24% | +12.92% | 是 |
| ABCL | 1 | +0.95% | +0.94% | +1.68% | +1.07% | 是 |
| ABCL | 5 | -7.15% | -2.17% | -2.14% | -3.60% | 否 |
| ABCL | 20 | -3.45% | +2.53% | +2.30% | -10.02% | 否 |
| GEHC | 1 | +0.15% | +0.14% | +0.89% | +0.27% | 是 |
| GEHC | 5 | -7.45% | -2.47% | -2.44% | -3.91% | 否 |
| GEHC | 20 | -7.09% | -1.11% | -1.35% | -13.66% | 否 |
| RDNT | 1 | +1.27% | +1.26% | +2.01% | +1.39% | 是 |
| RDNT | 5 | -9.39% | -4.41% | -4.37% | -5.84% | 是 |
| RDNT | 20 | -12.89% | -6.92% | -7.15% | -19.46% | 否 |
| ISRG | 1 | -0.56% | -0.57% | +0.18% | -0.44% | 是 |
| ISRG | 5 | -5.87% | -0.89% | -0.86% | -2.32% | 否 |
| ISRG | 20 | -7.20% | -1.22% | -1.45% | -13.77% | 否 |
| IQV | 1 | +1.44% | +1.43% | +2.17% | +1.56% | 否 |
| IQV | 5 | -1.94% | +3.04% | +3.07% | +1.61% | 否 |
| IQV | 20 | +0.85% | +6.83% | +6.60% | -5.72% | 是 |
| NVDA | 1 | +1.97% | +1.96% | +2.71% | +2.09% | 是 |
| NVDA | 5 | -7.92% | -2.94% | -2.91% | -4.37% | 否 |
| NVDA | 20 | -21.80% | -15.82% | -16.05% | -28.37% | 否 |
| HTFL | 1 | +0.07% | +0.06% | +0.81% | +0.19% | 是 |
| HTFL | 5 | -7.31% | -2.33% | -2.30% | -3.76% | 是 |
| HTFL | 20 | -11.22% | -5.24% | -5.47% | -17.79% | 否 |
| CBLL | 1 | +0.79% | +0.78% | +1.53% | +0.91% | 否 |
| CBLL | 5 | +3.72% | +8.70% | +8.73% | +7.27% | 是 |
| CBLL | 20 | +17.60% | +23.58% | +23.34% | +11.03% | 是 |
| CAI | 1 | +0.76% | +0.75% | +1.50% | +0.88% | 是 |
| CAI | 5 | -14.55% | -9.57% | -9.53% | -11.00% | 是 |
| CAI | 20 | -20.16% | -14.18% | -14.41% | -26.73% | 否 |
