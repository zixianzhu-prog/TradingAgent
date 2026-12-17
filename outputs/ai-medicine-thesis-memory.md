# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 43 个不同状态快照；本次 16 家发生变化，共 16 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`-0.026798` → `-0.019468`
### SDGR
- `forecastReturn`：`-0.084124` → `-0.107398`
### RXRX
- `forecastReturn`：`-0.024812` → `-0.056302`
### ABCL
- `forecastReturn`：`-0.01291` → `-0.016167`
### CERT
- `forecastReturn`：`0.014415` → `0.00412`
### NTRA
- `forecastReturn`：`-0.032976` → `-0.066671`
### SOPH
- `forecastReturn`：`-0.007164` → `-0.023823`
### GH
- `forecastReturn`：`-0.018057` → `-0.018764`
### GEHC
- `forecastReturn`：`-0.016175` → `0.016756`
### RDNT
- `forecastReturn`：`0.015994` → `0.009247`
### ISRG
- `forecastReturn`：`-0.025216` → `-0.021922`
### IQV
- `forecastReturn`：`-0.023492` → `0.004264`
### NVDA
- `forecastReturn`：`-0.007142` → `-0.007636`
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
- `forecastReturn`：`-0.017114` → `-0.017598`
### CBLL
- `forecastReturn`：`-0.025787` → `-0.053259`
### CAI
- `forecastReturn`：`0.001264` → `-0.075817`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -1.95% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | -10.74% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +0.41% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | -6.67% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -5.63% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | -2.38% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | -1.88% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -1.62% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +1.68% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +0.92% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -2.19% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | +0.43% |
| NVDA | None | revalidate | 22 | premium; execution-sensitive | low | -0.76% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -1.76% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -5.33% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -7.58% |

## 决策引用记忆

- **TEM：** `mem_d173ad8b0200`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_b315aebc8854`, `mem_35ad7cbf416e`, `mem_7e6e881cd9a0`
- **SDGR：** `mem_8a454de87bb5`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_acae0e035c31`, `mem_3e8c9079c62c`, `mem_b587cab33b17`
- **CERT：** `mem_5c9b7b56744a`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_3a8c47e27098`, `mem_8777bca0461b`, `mem_a2111eb5c8d7`
- **NTRA：** `mem_da0e10d69170`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_ae5a1cd455a7`, `mem_7e3ae9032174`, `mem_ba8cffc33006`
- **RXRX：** `mem_aa9806ab81ee`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_14ae95a29b7e`, `mem_ee1d2f0589fc`, `mem_7831b96dbef3`
- **SOPH：** `mem_170d1a465e72`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_fb764ee1ec99`, `mem_5c20b020afa6`, `mem_3ba64f256621`
- **GH：** `mem_60066960751b`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_350862cbaf5c`, `mem_cc6d913cd2a6`, `mem_60e8cccf1b3c`
- **ABCL：** `mem_4bb0c74742a9`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_c5339e3f0add`, `mem_569450551c4f`, `mem_2acc1cf1ae08`
- **GEHC：** `mem_a40d463bf079`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_1a0c4660b0b7`, `mem_31f0d547fe41`, `mem_56d80bdb883a`
- **RDNT：** `mem_521be07e98c3`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_803bf255c03d`, `mem_1dee05ea89fd`, `mem_1a2a42e18673`
- **ISRG：** `mem_dfb8e826b998`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_e1722faafaf4`, `mem_d40e0b9967ed`, `mem_2514d80d4cd1`
- **IQV：** `mem_74b616367c59`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_a5c39cafcc17`, `mem_10bf15c55371`, `mem_aaa6a2a11faf`
- **NVDA：** `mem_8c61bc59a6e8`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_2e1d4a21da1b`, `mem_76129fbccf21`, `mem_bab45a823fdd`
- **HTFL：** `mem_530b352f8db5`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_60865c834dd1`, `mem_f4aeeade0904`, `mem_39f36efe8c99`
- **CBLL：** `mem_8a2f8b14c2ff`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_766e4458c33b`, `mem_38d3dffd3185`, `mem_e8f6a8decb7c`
- **CAI：** `mem_fc69dfd80bdd`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_d4d75da10972`, `mem_28407fdcaed6`, `mem_4cd301da14ab`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | +14.55% | +12.31% | +14.10% | +11.84% | 否 |
| TEM | 5 | +14.59% | +13.42% | +15.99% | +11.87% | 是 |
| TEM | 20 | +1.23% | +3.76% | +3.45% | -9.60% | 是 |
| SDGR | 1 | +6.93% | +4.70% | +6.48% | +4.22% | 否 |
| SDGR | 5 | +5.16% | +3.99% | +6.55% | +2.43% | 否 |
| SDGR | 20 | -9.26% | -6.73% | -7.04% | -20.09% | 是 |
| CERT | 1 | +4.90% | +2.67% | +4.45% | +2.19% | 是 |
| CERT | 5 | +5.97% | +4.81% | +7.37% | +3.25% | 是 |
| CERT | 20 | -2.42% | +0.12% | -0.19% | -13.24% | 否 |
| NTRA | 1 | +6.21% | +3.97% | +5.76% | +3.50% | 否 |
| NTRA | 5 | +14.14% | +12.97% | +15.53% | +11.41% | 是 |
| NTRA | 20 | +13.31% | +15.84% | +15.54% | +2.49% | 否 |
| RXRX | 1 | +9.70% | +7.46% | +9.25% | +6.99% | 否 |
| RXRX | 5 | -0.84% | -2.00% | +0.56% | -3.56% | 否 |
| RXRX | 20 | +4.96% | +7.49% | +7.18% | -5.87% | 是 |
| SOPH | 1 | +6.36% | +4.12% | +5.91% | +3.65% | 否 |
| SOPH | 5 | +4.55% | +3.38% | +5.95% | +1.83% | 是 |
| SOPH | 20 | -9.30% | -6.77% | -7.08% | -20.13% | 否 |
| GH | 1 | +3.45% | +1.21% | +3.00% | +0.74% | 否 |
| GH | 5 | +11.72% | +10.55% | +13.11% | +9.00% | 是 |
| GH | 20 | +21.88% | +24.41% | +24.11% | +11.05% | 是 |
| ABCL | 1 | +7.15% | +4.91% | +6.70% | +4.44% | 否 |
| ABCL | 5 | +2.85% | +1.68% | +4.25% | +0.13% | 是 |
| ABCL | 20 | +4.72% | +7.25% | +6.95% | -6.11% | 是 |
| GEHC | 1 | +1.83% | -0.41% | +1.38% | -0.88% | 否 |
| GEHC | 5 | -1.21% | -2.37% | +0.19% | -3.93% | 否 |
| GEHC | 20 | -8.00% | -5.47% | -5.77% | -18.82% | 是 |
| RDNT | 1 | +1.29% | -0.95% | +0.84% | -1.42% | 是 |
| RDNT | 5 | -2.20% | -3.37% | -0.80% | -4.92% | 否 |
| RDNT | 20 | -7.99% | -5.45% | -5.76% | -18.81% | 否 |
| ISRG | 1 | +1.48% | -0.76% | +1.03% | -1.23% | 否 |
| ISRG | 5 | +2.57% | +1.40% | +3.97% | -0.15% | 是 |
| ISRG | 20 | -3.31% | -0.78% | -1.08% | -14.13% | 否 |
| IQV | 1 | +2.34% | +0.11% | +1.89% | -0.37% | 否 |
| IQV | 5 | +3.68% | +2.51% | +5.07% | +0.95% | 是 |
| IQV | 20 | +0.85% | +6.83% | +6.60% | -5.72% | 是 |
| NVDA | 1 | +9.02% | +6.78% | +8.57% | +6.31% | 否 |
| NVDA | 5 | +5.48% | +4.32% | +6.88% | +2.76% | 是 |
| NVDA | 20 | -11.69% | -9.16% | -9.46% | -22.52% | 否 |
| HTFL | 1 | -0.99% | -3.22% | -1.44% | -3.70% | 是 |
| HTFL | 5 | +0.98% | -0.19% | +2.38% | -1.74% | 是 |
| HTFL | 20 | -9.34% | -6.81% | -7.11% | -20.16% | 否 |
| CBLL | 1 | +3.88% | +1.64% | +3.43% | +1.17% | 否 |
| CBLL | 5 | +10.19% | +9.03% | +11.59% | +7.47% | 是 |
| CBLL | 20 | +23.78% | +26.31% | +26.01% | +12.96% | 是 |
| CAI | 1 | +6.20% | +3.96% | +5.75% | +3.49% | 是 |
| CAI | 5 | +3.45% | +2.29% | +4.85% | +0.73% | 是 |
| CAI | 20 | -12.46% | -9.93% | -10.23% | -23.29% | 否 |
