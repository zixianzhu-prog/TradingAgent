# AI Medicine 论点长期记忆

> 记录系统在每次运行时知道什么、排名如何变化、哪些事件让 Serenity 门槛失效。它是审计轨迹，不是预测能力证明。

覆盖 16 家公司；保留 29 个不同状态快照；本次 16 家发生变化，共 17 个字段变化。

## 本次变化

### TEM
- `forecastReturn`：`0.032882` → `-0.002162`
### SDGR
- `forecastReturn`：`0.023467` → `0.022591`
### RXRX
- `forecastReturn`：`-0.06522` → `-0.042876`
### ABCL
- `forecastReturn`：`-0.016092` → `-0.02435`
### CERT
- `forecastReturn`：`0.015371` → `0.002808`
### NTRA
- `forecastReturn`：`-0.025287` → `0.003299`
### SOPH
- `forecastReturn`：`-0.006841` → `0.027343`
### GH
- `forecastReturn`：`0.003795` → `0.011002`
### GEHC
- `forecastReturn`：`-0.006469` → `-0.024812`
### RDNT
- `forecastReturn`：`-0.017219` → `-0.030135`
### ISRG
- `forecastReturn`：`-0.005797` → `-0.002957`
### IQV
- `forecastReturn`：`0.000875` → `-0.005901`
### NVDA
- `completenessScore`：`15` → `5`
- `forecastReturn`：`0.016657` → `0.058207`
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
- `forecastReturn`：`-0.024512` → `-0.000713`
### CBLL
- `forecastReturn`：`-0.018621` → `-0.031622`
### CAI
- `forecastReturn`：`-0.005012` → `0.003158`

## 当前记忆

| 股票 | 排名 | Serenity | 完整度 | 估值 | 融资风险 | 5日环境 |
|---|---:|---|---:|---|---|---:|
| TEM | 1 | research-ready | 85 | growth valuation; requires continued validation | low | -0.22% |
| SDGR | 2 | research-ready | 90 | premium; execution-sensitive | medium | +2.26% |
| CERT | 3 | watch | 80 | growth valuation; requires continued validation | low | +0.28% |
| NTRA | 4 | watch | 72 | premium; execution-sensitive | low | +0.33% |
| RXRX | 5 | watch | 90 | pipeline optionality; revenue multiple not decision-useful | medium | -4.29% |
| SOPH | 6 | research-ready | 90 | growth valuation; requires continued validation | high | +2.73% |
| GH | 7 | watch | 38 | premium; execution-sensitive | low | +1.10% |
| ABCL | 8 | watch | 53 | pipeline optionality; revenue multiple not decision-useful | medium | -2.44% |
| GEHC | None | watch | 69 | not obviously premium on sales; inspect quality and dilution | low | -2.48% |
| RDNT | None | research-ready | 85 | not obviously premium on sales; inspect quality and dilution | low | -3.01% |
| ISRG | None | watch | 69 | premium; execution-sensitive | low | -0.30% |
| IQV | None | reject | 56 | not obviously premium on sales; inspect quality and dilution | low | -0.59% |
| NVDA | None | revalidate | 5 | premium; execution-sensitive | low | +5.82% |
| HTFL | None | research-ready | 90 | premium; execution-sensitive | low | -0.07% |
| CBLL | None | research-ready | 90 | premium; execution-sensitive | high | -3.16% |
| CAI | None | research-ready | 95 | growth valuation; requires continued validation | low | +0.32% |

## 决策引用记忆

- **TEM：** `mem_c9d33e904146`, `mem_f3047466ac1f`, `mem_4645d21f8a09`, `mem_71d7abf336ae`, `mem_cfef875cfc73`, `mem_6fd189cf4db7`
- **SDGR：** `mem_209b15b1b733`, `mem_d7409eb7f180`, `mem_1881bdf5663f`, `mem_31a43cdbbca5`, `mem_eaa7400e081c`, `mem_204c597a14f1`
- **CERT：** `mem_797ca324d05a`, `mem_8e7729b470a7`, `mem_9c26e964c49e`, `mem_d31b38a9c2d3`, `mem_86e122b963f2`
- **NTRA：** `mem_90e6502fe5f7`, `mem_c72c64a041bb`, `mem_4aa4df572dae`, `mem_d854dea72b8e`, `mem_b5ede5f26693`
- **RXRX：** `mem_4ae40d7455b6`, `mem_796975290c26`, `mem_4109ca0ee4fa`, `mem_9cff2c0d1b6e`, `mem_96bf983496f2`, `mem_13c311fe141d`
- **SOPH：** `mem_7fb4e68dbde8`, `mem_67adcf1bce2e`, `mem_9fdd929ccde9`, `mem_2a95a11fd940`, `mem_7700df19ac78`
- **GH：** `mem_76cbeb5d3067`, `mem_f776df745f4f`, `mem_7ca3c4c11e45`, `mem_e262b3524a37`, `mem_24712bd74387`
- **ABCL：** `mem_dce8f84c9db5`, `mem_d96018c9348a`, `mem_089b6540b2d3`, `mem_1fe7c67ba4f3`, `mem_4efff2f98df6`, `mem_72019f9571ec`
- **GEHC：** `mem_ded6026d18a2`, `mem_62de0a6fe442`, `mem_ed4c4183c556`, `mem_2d846d3fb118`, `mem_e34f471dea92`
- **RDNT：** `mem_66d8d9f5348b`, `mem_87a3ecb0a0fb`, `mem_962e42552623`, `mem_2f5de273ceaf`, `mem_bcee39af17c8`
- **ISRG：** `mem_578ed75cbf15`, `mem_c2d0b38e7bdf`, `mem_4437c75c3fc7`, `mem_f1ca773ae64d`, `mem_6fd55b54136c`
- **IQV：** `mem_8298bdbddb87`, `mem_4d092213a4ee`, `mem_6b5d9f20c75b`, `mem_64589c9ef026`, `mem_46a3c9f8af96`
- **NVDA：** `mem_4814fd681e4b`, `mem_4b356174c4a4`, `mem_5ec2b63ee470`, `mem_12e3dcb1dc70`, `mem_5e7c151c28dd`, `mem_673b5bbef4c9`, `mem_bd8bed337798`, `mem_d67004df9dcc`, `mem_77a5893e9e6e`, `mem_202f8ddebb54`, `mem_d6431821612b`, `mem_6888a63988ed`, `mem_5159bd284e74`, `mem_90d4523b3386`, `mem_50e52b87d8c6`, `mem_357257f17019`, `mem_f3a3ce4c2913`, `mem_9be1024d2ae0`, `mem_c8255d955688`, `mem_e205baf97f1f`, `mem_03abcc7b7934`, `mem_dd175514ee7c`, `mem_f702730962e1`
- **HTFL：** `mem_e0b31f98fb8c`, `mem_96341927af15`, `mem_b4ccc7ce7f8c`, `mem_3e77f0cc92d6`, `mem_cc594d76e240`
- **CBLL：** `mem_198fdb6c104f`, `mem_19b2ea2b2f50`, `mem_cc0560e6d954`, `mem_0f2016b828a7`, `mem_5f9939fd3db2`
- **CAI：** `mem_4b6fa9e665e7`, `mem_9b3d785255fe`, `mem_06c169b9b11f`, `mem_8c195aa804c7`, `mem_12b1cf5ee23c`

## 已实现表现反思

| 股票 | 周期 | 实际收益 | 超额 SPY | 超额 XLV | 超额 XBI | 方向正确 |
|---|---:|---:|---:|---:|---:|---|
| TEM | 1 | -1.57% | -0.53% | -3.33% | -2.30% | 否 |
| TEM | 5 | +12.20% | +11.76% | +11.37% | +7.58% | 是 |
| TEM | 20 | -15.56% | -11.80% | -11.58% | -18.83% | 否 |
| SDGR | 1 | -1.44% | -0.40% | -3.19% | -2.16% | 否 |
| SDGR | 5 | +3.63% | +3.19% | +2.80% | -0.99% | 是 |
| SDGR | 20 | -5.37% | -1.61% | -1.39% | -8.63% | 否 |
| CERT | 1 | -1.01% | +0.02% | -2.77% | -1.74% | 否 |
| CERT | 5 | +2.65% | +2.21% | +1.82% | -1.97% | 是 |
| NTRA | 1 | -3.54% | -2.50% | -5.30% | -4.27% | 是 |
| NTRA | 5 | -0.77% | -1.21% | -1.60% | -5.39% | 是 |
| RXRX | 1 | -6.19% | -5.15% | -7.94% | -6.92% | 是 |
| RXRX | 5 | +20.99% | +20.54% | +20.16% | +16.37% | 是 |
| RXRX | 20 | -10.61% | -6.85% | -6.63% | -13.87% | 否 |
| SOPH | 1 | -5.68% | -4.65% | -7.44% | -6.41% | 是 |
| SOPH | 5 | +2.00% | +1.56% | +1.17% | -2.62% | 是 |
| GH | 1 | -1.32% | -0.28% | -3.07% | -2.05% | 否 |
| GH | 5 | +6.02% | +5.58% | +5.19% | +1.40% | 是 |
| ABCL | 1 | +2.73% | +3.76% | +0.97% | +2.00% | 否 |
| ABCL | 5 | +14.88% | +14.44% | +14.05% | +10.26% | 是 |
| ABCL | 20 | +0.26% | +4.02% | +4.24% | -3.00% | 是 |
| GEHC | 1 | +2.68% | +3.72% | +0.93% | +1.95% | 否 |
| GEHC | 5 | -0.26% | -0.70% | -1.09% | -4.88% | 是 |
| RDNT | 1 | +4.19% | +5.23% | +2.44% | +3.46% | 否 |
| RDNT | 5 | -0.90% | -1.35% | -1.73% | -5.52% | 否 |
| ISRG | 1 | +2.52% | +3.55% | +0.76% | +1.79% | 否 |
| ISRG | 5 | -0.57% | -1.01% | -1.40% | -5.19% | 是 |
| IQV | 1 | +1.57% | +2.61% | -0.18% | +0.85% | 是 |
| IQV | 5 | +6.03% | +5.59% | +5.20% | +1.41% | 是 |
| NVDA | 1 | -6.32% | -5.29% | -8.08% | -7.05% | 否 |
| NVDA | 5 | -7.47% | -7.91% | -8.30% | -12.09% | 否 |
| NVDA | 20 | -26.69% | -22.92% | -22.71% | -29.95% | 否 |
| HTFL | 1 | +0.59% | +1.62% | -1.17% | -0.14% | 否 |
| HTFL | 5 | -2.88% | -3.32% | -3.70% | -7.49% | 否 |
| CBLL | 1 | +2.07% | +3.11% | +0.32% | +1.34% | 否 |
| CBLL | 5 | +0.10% | -0.34% | -0.73% | -4.52% | 否 |
| CAI | 1 | -1.87% | -0.83% | -3.62% | -2.60% | 是 |
| CAI | 5 | -0.69% | -1.14% | -1.52% | -5.31% | 否 |
