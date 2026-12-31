# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 54 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.076781` → `0.094416`
### SDGR
- `forecastReturn`：`0.058122` → `0.05099`
### RXRX
- `forecastReturn`：`0.057838` → `0.057388`
### ABCL
- `forecastReturn`：`0.052724` → `0.01226`
### CERT
- `forecastReturn`：`0.049592` → `0.069497`
### NTRA
- `forecastReturn`：`0.025604` → `0.01496`
### SOPH
- `forecastReturn`：`0.039784` → `0.052417`
### GH
- `forecastReturn`：`0.023432` → `0.023179`
### GEHC
- `forecastReturn`：`0.034419` → `0.047224`
### RDNT
- `forecastReturn`：`0.055068` → `0.057655`
### ISRG
- `forecastReturn`：`0.021771` → `0.036534`
### IQV
- `forecastReturn`：`0.007515` → `0.01069`
### NVDA
- `forecastReturn`：`0.001121` → `0.026256`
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
- `forecastReturn`：`0.029504` → `0.032404`
### CBLL
- `completenessScore`：`90` → `95`
- `forecastReturn`：`0.003957` → `0.009761`
### CAI
- `forecastReturn`：`-0.039342` → `-0.026908`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | premium; execution-sensitive | low | +9.44% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +5.10% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +6.95% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +1.50% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | +5.74% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +5.24% |
| GH | 7 | watch | 43 | premium; execution-sensitive | low | +2.32% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | +1.23% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | +4.72% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | +5.77% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | +3.65% |
| IQV | None | reject | 61 | not obviously premium on sales; inspect quality and dilution | low | +1.07% |
| NVDA | None | revalidate | 5 | premium; execution-sensitive | low | +2.63% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | +3.24% |
| CBLL | None | research-ready | 95 | premium; execution-sensitive | high | +0.98% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | -2.69% |

## 决策引用记忆

- **TEM：** `mem_1f912cf5a00e`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_4c3ac2405117`, `mem_d449d54f4cea`, `mem_e214ccf554ba`
- **SDGR：** `mem_08d0beb8ae36`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_14bcb974f442`, `mem_65727fdfa92e`, `mem_2aed53c08779`
- **CERT：** `mem_9716a8476261`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_67efaeb20a61`, `mem_4d37d6c3a192`, `mem_8bd53f153ab3`
- **NTRA：** `mem_abcb75d693e5`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_d58e0be3eb10`, `mem_f9ad7cdb7ef1`, `mem_8c939a16512e`
- **RXRX：** `mem_1e003c2c2a6a`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_bfbb03566358`, `mem_5073b531a6bc`, `mem_41b8321a9561`
- **SOPH：** `mem_bdc5e327f0b8`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_43c1a30a902a`, `mem_5ee895d32c82`, `mem_3397ed31026f`
- **GH：** `mem_b1d69635d3ba`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_ebe8211c470f`, `mem_3c44ee117674`, `mem_1091a48d5f76`
- **ABCL：** `mem_aefbfd9e6b2b`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_27c417e1a4fa`, `mem_0c31eb75f533`, `mem_7cc2f4be0139`
- **GEHC：** `mem_06c3c412b50a`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_d61d1c454acf`, `mem_318864bb2778`, `mem_7d3900c7b772`
- **RDNT：** `mem_20ae214d4661`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_4b1b8a42a1d9`, `mem_d50dc7a3e500`, `mem_46882aba0e5a`
- **ISRG：** `mem_cf7374835519`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_4cb6cfdc02e5`, `mem_352674529894`, `mem_c4458318755f`
- **IQV：** `mem_057eba525d98`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_1c2548d191fc`, `mem_32d432e86d3d`, `mem_c5d707be7858`
- **NVDA：** `mem_6ac47025840c`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_4c36f37f15c4`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_c6de3c0908d7`, `mem_1a0a2fd5509f`, `mem_b0755f27896c`
- **HTFL：** `mem_9c51af276efe`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_e82a436342eb`, `mem_350a3ad686b5`, `mem_7d7a9f1a3524`
- **CBLL：** `mem_37d2eb417c60`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_71e33322e634`, `mem_d1ea2925460d`, `mem_b27410f0345d`
- **CAI：** `mem_a2f4349544f7`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_6d752e66e896`, `mem_6f9fdc56f957`, `mem_f970e8833ed9`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -1.95% | -0.57% | -1.10% | -0.79% | 否 |
| TEM | 5 | -4.45% | -2.41% | -4.11% | -0.45% | 否 |
| TEM | 20 | +1.97% | +4.27% | +4.12% | +10.14% | 是 |
| SDGR | 1 | -2.79% | -1.41% | -1.94% | -1.63% | 否 |
| SDGR | 5 | -1.25% | +0.78% | -0.92% | +2.74% | 否 |
| SDGR | 20 | -13.51% | -11.21% | -11.36% | -5.33% | 是 |
| CERT | 1 | -1.40% | -0.01% | -0.55% | -0.24% | 否 |
| CERT | 5 | +0.14% | +2.18% | +0.48% | +4.14% | 是 |
| CERT | 20 | -8.84% | -6.54% | -6.69% | -0.67% | 是 |
| NTRA | 1 | -1.51% | -0.13% | -0.66% | -0.36% | 否 |
| NTRA | 5 | -1.98% | +0.06% | -1.65% | +2.02% | 是 |
| NTRA | 20 | -5.23% | -2.93% | -3.08% | +2.94% | 是 |
| RXRX | 1 | -2.90% | -1.52% | -2.05% | -1.74% | 否 |
| RXRX | 5 | -1.00% | +1.04% | -0.66% | +3.00% | 是 |
| RXRX | 20 | -14.95% | -12.64% | -12.79% | -6.77% | 是 |
| SOPH | 1 | +0.41% | +1.79% | +1.26% | +1.57% | 是 |
| SOPH | 5 | -6.08% | -4.04% | -5.74% | -2.08% | 否 |
| SOPH | 20 | -8.21% | -5.91% | -6.06% | -0.04% | 是 |
| GH | 1 | -0.51% | +0.87% | +0.34% | +0.65% | 否 |
| GH | 5 | -0.78% | +1.25% | -0.45% | +3.22% | 是 |
| GH | 20 | +4.42% | +6.72% | +6.57% | +12.59% | 否 |
| ABCL | 1 | -3.02% | -1.64% | -2.17% | -1.86% | 否 |
| ABCL | 5 | -3.99% | -1.95% | -3.66% | +0.01% | 否 |
| ABCL | 20 | -9.83% | -7.53% | -7.68% | -1.66% | 否 |
| GEHC | 1 | -0.97% | +0.41% | -0.12% | +0.19% | 否 |
| GEHC | 5 | -0.47% | +1.57% | -0.14% | +3.53% | 否 |
| GEHC | 20 | -6.88% | -4.58% | -4.73% | +1.29% | 是 |
| RDNT | 1 | -1.49% | -0.10% | -0.64% | -0.33% | 否 |
| RDNT | 5 | -7.09% | -5.05% | -6.75% | -3.09% | 否 |
| RDNT | 20 | -13.48% | -11.18% | -11.33% | -5.31% | 否 |
| ISRG | 1 | -0.79% | +0.60% | +0.06% | +0.37% | 否 |
| ISRG | 5 | -2.20% | -0.17% | -1.87% | +1.80% | 否 |
| ISRG | 20 | +2.52% | +4.82% | +4.67% | +10.69% | 是 |
| IQV | 1 | -0.59% | +0.79% | +0.26% | +0.56% | 否 |
| IQV | 5 | +0.88% | +0.75% | -0.33% | +2.73% | 是 |
| IQV | 20 | +6.57% | +7.52% | +6.22% | +11.39% | 否 |
| NVDA | 1 | -1.88% | -0.50% | -1.03% | -0.72% | 否 |
| NVDA | 5 | -3.57% | -1.53% | -3.23% | +0.43% | 是 |
| NVDA | 20 | -11.22% | -8.91% | -9.06% | -3.04% | 否 |
| HTFL | 1 | -1.09% | +0.30% | -0.24% | +0.07% | 否 |
| HTFL | 5 | -2.02% | +0.02% | -1.69% | +1.98% | 是 |
| HTFL | 20 | -5.29% | -2.99% | -3.14% | +2.89% | 否 |
| CBLL | 1 | -2.13% | -0.75% | -1.28% | -0.97% | 否 |
| CBLL | 5 | -2.51% | -0.48% | -2.18% | +1.49% | 否 |
| CBLL | 20 | +2.54% | +4.84% | +4.69% | +10.71% | 否 |
| CAI | 1 | -0.69% | +0.69% | +0.16% | +0.47% | 是 |
| CAI | 5 | -5.65% | -3.61% | -5.31% | -1.65% | 是 |
| CAI | 20 | -9.26% | -6.96% | -7.11% | -1.09% | 否 |
