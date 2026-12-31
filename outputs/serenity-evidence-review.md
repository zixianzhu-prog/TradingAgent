# Serenity 自动证据审查

审查方式：Claude review; no model API key; FinRobot disabled。每个门槛均关联支持材料、反证和缺口。引用匹配只是可追溯性检查，不保证推论正确。历史手工评分不作为已验证证据。

## ABCL · complete

审查记录：`state/serenity-reviews/ABCL-claude-0e9f14832ea4a73fe686.json`

### supply_chain_map: partial

10-K披露了公司上游原料（生物试剂、微流控组件）和自有GMP制造设施，可识别基本供应链节点，但证据中无具名下游客户关系，整体供应链图谱不完整。

- 支持 [ev_ef6c5902faf8738b](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Our GMP facility in Vancouver, British Columbia houses our manufacturing and manufacturing support infrastructure.
- 支持 [ev_47416c5f8e272fad](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): We work with materials, including chemicals, biological agents and compounds that could be hazardous to human health and safety or the environment.
- 反证 [ev_34052e90ad6a0cc6](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): We historically have not entered into agreements with our suppliers but secure our raw materials and component parts we use in our equipment on a purchase order basis.
- 缺口：具名下游合作药企及合同条款
- 缺口：上游关键原料供应商名单及集中度
- 缺口：公司产品在完整价值链中的节点定位描述
- 证伪条件：证明主要合作伙伴已终止合同或转向竞争平台的披露
- 证伪条件：显示关键上游供应商已停止供货的事件记录

### chokepoint_evidence: partial

公司持有涵盖单细胞微流控抗体发现方法的多个专利家族，专利保护期延伸至2031-2037年，构成一定的知识产权壁垒；但证据中无市场份额量化数据，亦无替代平台的全球竞争格局分析，无法确认供应集中度符合卡点标准。

- 支持 [ev_569304248360c9e1](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): This patent family includes thirteen issued U.S. patents and one pending U.S. non-provisional patent application.
- 支持 [ev_67b053abf535120f](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): This patent family includes thirteen issued patents including in the U.S., Australia, the Russian Federation, Europe, India, Israel, Canada, China, and Japan.
- 反证 [ev_8f3b87bf75b058d4](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): our rights to certain components of our discovery and development capabilities are licensed to us on a non-exclusive basis. The owners of these non-exclusively licensed technologies are therefore free to license them to third parties, including our competitors
- 缺口：全球单细胞抗体发现平台供应商数量及市场份额数据
- 缺口：竞争性替代平台（如10x Genomics、Twist Bioscience等）的具体对比分析
- 缺口：客户从ABCL平台迁移至替代方案所需时间的量化估计
- 证伪条件：披露竞争平台已获相同或更多大型药企设计授权的具体事实
- 证伪条件：记录ABCL专利被无效化或核心许可协议被终止的事件

### customer_dependency: partial

证据显示公司从合作伙伴收到里程碑付款（包括8400万美元TCE多特异性抗体预付款），且存在专利许可特许权使用费收入，但证据中无任何具名客户，无法评估客户集中度或依赖强度。

- 支持 [ev_5d540b3c9be0a360](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): $84.0 million in upfront payments received to discover and develop next-generation T-cell engaging (TCE) multispecific antibodies
- 支持 [ev_deb4ad8a48a17c09](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Royalty revenue is recognized in the period in which the obligation is satisfied and the corresponding sales by our partner or licensee occur.
- 缺口：具名合作药企（如礼来、阿斯利康等）及其合同规模
- 缺口：客户集中度披露（前五大客户收入占比）
- 缺口：已签订的具体授权协议数量及阶段
- 证伪条件：披露某一主要合作伙伴已终止或不续签合作协议的具体事实
- 证伪条件：记录里程碑付款被退还或研究合同被取消的事件

### pure_play: partial

公司业务聚焦于抗体发现与开发平台，同时推进内部管线项目，业务主题集中度较高；但证据中无分部收入数据，无法量化平台服务收入与其他收入来源的比例。

- 支持 [ev_f93f7c4ba2a079e5](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): Our commercial success depends on the quality of our antibody discovery and development capabilities, technological capabilities, the advancement of internal programs, and their acceptance by new and existing partners in our industry.
- 支持 [ev_4f53b353415ccde3](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): We intend to continue to invest in research and development efforts towards expanding our capabilities and expertise, grow and advance our internal pipeline.
- 缺口：各业务线分部收入明细（平台服务费 vs 里程碑 vs 特许权使用费）
- 缺口：内部管线与合作项目的资本分配比例
- 证伪条件：证明公司存在与抗体发现无关的重大收入来源的分部披露

### multi_node_control: partial

公司同时控制上游微流控发现平台（核心技术）与GMP制造设施，理论上跨越发现和制造两个节点；但证据未充分展示两个节点在同一供应链中的整合深度，2024年Trianni和TetraGenetics并购减值也表明节点整合存在不确定性。

- 支持 [ev_ef6c5902faf8738b](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Our GMP facility in Vancouver, British Columbia houses our manufacturing and manufacturing support infrastructure.
- 反证 [ev_6d702fe0c7278d2d](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): in 2024, we recognized a full impairment charge of the Trianni and TetraGenetics in-process research and development and there could be additional future impairments of the corresponding intangible asset, goodwill
- 缺口：发现平台与GMP制造之间的一体化流程描述
- 缺口：公司在同一供应链中控制的具体节点数量及名称
- 缺口：节点整合产生的定价权或客户锁定证据
- 缺口：未在原文中找到引用：Dr Lecault received her Ph.D. in Chemical and Biological Eng
- 证伪条件：证明GMP制造独立外包或已出售的披露
- 证伪条件：显示核心节点被竞争对手复制且客户已转移的具体事实

### earnings_validation: partial

截至2026年9月30日，公司持有7.644亿美元现金及有价证券（含1.638亿美元现金等价物），管理层明确表示流动性足够覆盖未来至少36个月运营；Q3 2026净亏损较Q3 2025下降（4076万 vs 5712万），资金状况支撑当前研究阶段业务持续推进。

- 支持 [ev_5286e22629f35ac4](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): As of September 30, 2026, we had $764.4 million of cash, cash equivalents and marketable securities, comprising $163.8 million in cash and cash equivalents and $600.6 million in marketable securities.
- 支持 [ev_e37c764359303fe3](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): we believe that our available liquidity from existing total cash balances (cash, cash equivalents, and restricted cash), marketable securities, and government contributions, will be sufficient to meet our working capital and capital expenditures over at least the next 36 months following the date of this report.
- 支持 [ev_bd5766b236ccb4d2](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): Net loss $ ( 57,119 ) $ ( 40,758 ) $ ( 137,467 ) $ ( 139,350 )
- 缺口：各收入来源的季度增长轨迹
- 缺口：距盈亏平衡点的量化路径
- 缺口：未在原文中找到引用：Nine months ended September 30, Basic and diluted loss per s
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：披露现金消耗速度显著加快致36个月跑道不可持续的具体财务数据
- 证伪条件：记录重大合同取消导致现金流入骤降的事件

### counter_thesis: partial

证据揭示了三项具体反驳因素：非独家许可允许竞争对手获取相同技术、单一供应商依赖构成供应链风险、2024年Trianni/TetraGenetics并购减值显示整合失败；但证据未覆盖地缘政治风险（加拿大研发基地）、估值压力或需求侧系统性压力测试，反驳论点不完整。

- 支持 [ev_22f2476170323116](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): The owners of these non-exclusively licensed technologies are therefore free to license them to third parties, including our competitors, on terms that may be superior to those offered to us
- 支持 [ev_6d702fe0c7278d2d](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): in 2024, we recognized a full impairment charge of the Trianni and TetraGenetics in-process research and development and there could be additional future impairments of the corresponding intangible asset, goodwill
- 支持 [ev_ea39bc3822f3a73c](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): We anticipate that some of our suppliers of critical components or materials for our processes may be single- or sole-source suppliers and the replacement of these suppliers or the identification and qualification of suitable second sources may require significant time, effort and expense
- 反证 [ev_4672d63fe89db739](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000059/abcl-20260930.htm) (primary-document): we believe that our available liquidity from existing total cash balances (cash, cash equivalents, and restricted cash), marketable securities, and government contributions, will be sufficient to meet our working capital and capital expenditures over at least the next 36 months
- 缺口：加拿大监管/地缘政治风险对研发基地的潜在影响分析
- 缺口：竞争性抗体发现平台（AI驱动平台如Absci等）的替代威胁量化分析
- 缺口：估值相对于同类平台公司的溢价/折价分析
- 缺口：主要合作伙伴收入集中度风险的具体量化
- 证伪条件：披露某竞争平台已赢得原属ABCL的重要合作伙伴的具体合同
- 证伪条件：显示AI驱动抗体设计工具已替代实验性发现平台的行业数据

### management_governance: pass

联合创始人Hansen自2012年起持续担任CEO兼董事长，CTO Lecault与CFO Booth均在任，审计师出具无保留意见，无未决调查或继任空缺；CFO Booth于2026年11月公开市场增持8,600股，提供额外支持性证据，治理结构稳定。

- 支持 [ev_0c5afb4f4bd11b78](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Dr. Hansen is our co-founder and has served as our Chief Executive Officer, President and as the Chairman of our Board of Directors since our inception in November 2012.
- 支持 [ev_a4330e7a0ddd3045](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Dr Lecault was our Chief Operating Officer from January 2019 to February 2025, and has served as our Chief Technology Officer since February 2025, and a member of our Board of Directors since August 2018.
- 支持 [ev_1550a8d1af91f2b3](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): our report dated February 24, 2026 expressed an unqualified opinion on those consolidated financial statements.
- 支持 [ev_cf534b0bd8bee4f4](https://www.sec.gov/Archives/edgar/data/1703057/000170305726000012/abcl-20251231.htm) (primary-document): Dr. Quake has served as a member of our Board of Directors since November 2025. Dr. Quake has been a Professor at Stanford University since 2005 and is currently the Lee Otterson Professor of Bioengineering and Professor of Applied Physics.
- 支持 [ev_ea764ee6443473d0](https://www.sec.gov/Archives/edgar/data/1703057/000183441126000010/xslF345X06/wk-form4_1794591678.xml) (primary-document): Common Shares 11/13/2026 P V 8,600 A $ 11.33 491,400 D
- 证伪条件：CEO or CFO departure
- 证伪条件：open investigation or regulatory inquiry against leadership
- 证伪条件：unresolved succession announcement
- 证伪条件：auditor qualified opinion or restatement

## ADPT · complete

审查记录：`state/serenity-reviews/ADPT-claudecli-ed5432de209ce3987395.json`

### supply_chain_map: partial

证据显示Adaptive作为数据集和ML模型的上游提供方、Harell作为平台中间商、授权客户作为下游用户，构成局部供应链图。clonoSEQ在ASH大会数据中显示用于淋巴瘤和多发性骨髓瘤，但来源为非一级新闻摘要。上游输入（测序技术、样本来源）和clonoSEQ完整客户渠道均未在一级证据中披露。

- 支持 [ev_1cca85903ef5d9f8](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): Adaptive has developed and owns the proprietary datasets set forth in Exhibit A
- 支持 [ev_1cca85903ef5d9f8](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): Harell operates a data hosting and compute platform that enables its Authorized Customers to run computational workloads on datasets and machine-learning models within that platform
- 缺口：上游输入来源（测序仪器、生物样本供应商）
- 缺口：clonoSEQ的检测实验室渠道及下游支付方结构
- 缺口：数据授权业务收入在总收入中的占比
- 证伪条件：若上游测序技术供应商集中且存在替代风险，供应链稳定性将受威胁
- 证伪条件：若clonoSEQ检测被整合进竞争平台，下游依赖结构将改变

### chokepoint_evidence: partial

证据显示Adaptive拥有50个专有HLA去线化数据集，这构成对专有数据资产的初步支持，但证据中无全球市场份额数据、竞争数据集提供商数量、或替代障碍的具体量化。AI相关性本身不足以认定关键节点。

- 支持 [ev_f09608f0fdabdec1](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): fifty (50) Adaptive has generated to date
- 支持 [ev_e99603a8e1e52af2](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): Adaptive retains all right, title, and interest in and to the Adaptive Model, including all weights, parameters, architecture
- 缺口：全球HLA去线化数据集的市场份额数据
- 缺口：竞争性数据集提供商数量及替代周期
- 缺口：数据集在下游AI药物发现流程中的不可替代性证明
- 证伪条件：若存在多家机构可提供同等规模HLA数据集，关键节点地位不成立
- 证伪条件：若制药公司已建立内部数据集而无需依赖Adaptive，外部依赖性丧失

### customer_dependency: partial

Harell Data Corp是证据中明确披露的合作方，协议已签署；但协议仍处于试用期，尚未确认转化为正式收入。clonoSEQ在淋巴瘤和多发性骨髓瘤中的临床数据来自非一级新闻摘要，健康系统或支付方客户未在一级证据中披露。

- 支持 [ev_1cca85903ef5d9f8](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): the Parties desire to set forth the terms on which Adaptive will provide the Dataset and the Adaptive Model to Harell
- 反证 [ev_0152d3013346e511](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): there will be a trial period of [***] for hosting the Datasets and Adaptive Model contemplated by this Agreement
- 缺口：Harell协议正式收入金额或合同价值
- 缺口：clonoSEQ的命名医院、实验室或支付方客户
- 缺口：主要客户收入集中度披露
- 证伪条件：若Harell在试用期结束后行使终止权，该客户关系将不产生收入
- 证伪条件：若医保报销决策限制clonoSEQ覆盖，下游客户采用将受阻

### pure_play: unknown

证据显示Adaptive同时经营诊断产品（clonoSEQ用于MRD检测）和数据/模型授权（Harell协议），两条业务线性质不同；screenContext标注为'Drug discovery'，但一级证据未提供各业务线收入拆分或主题收入占比，无法评估主题纯粹度。

- 缺口：各业务线（诊断、药物发现、数据授权）收入拆分
- 缺口：AI/药物发现主题收入占总收入的比例
- 缺口：公司战略重心的管理层披露
- 证伪条件：若诊断业务（clonoSEQ）仍占收入主体而非AI药物发现，主题纯粹度论点不成立

### multi_node_control: partial

Adaptive同时持有数据集所有权和机器学习模型所有权，以及clonoSEQ诊断产品，显示多项资产控制。但证据未能明确证明这些资产代表同一供应链上的多个相连节点，而非同一数据服务节点内的不同组成部分，不满足'至少两个相连供应链节点'的要求。

- 支持 [ev_e99603a8e1e52af2](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): Adaptive retains all right, title, and interest in and to the Dataset, excluding Customer Models
- 支持 [ev_e99603a8e1e52af2](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): Adaptive retains all right, title, and interest in and to the Adaptive Model, including all weights, parameters, architecture
- 缺口：数据集生成、模型训练、诊断检测在供应链中的节点关系图
- 缺口：各节点之间的物理或商业依赖关系证明
- 缺口：垂直整合程度的管理层披露
- 证伪条件：若数据集与ML模型被视为同一节点内的子资产，双节点控制论点不成立

### earnings_validation: partial

一级财务证据显示2026年Q3实际收入8390.2万美元（10-Q，2026-11-04申报），净利润287.6万美元（正值），现金7561.5万美元。但收入同比下降10.7%（上年同期9397.3万美元），年初至今经营现金流为负633.2万美元，下降趋势削弱了商业动能的论点支撑。

- 支持 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 83,902,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 2,876,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 75,615,000 for as of 2026-09-30
- 反证 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 93,973,000, a change of -10.7%
- 反证 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -6,332,000 for 2026-01-01 to 2026-09-30
- 缺口：各产品线收入拆分及增长驱动因素
- 缺口：Q4 2026业绩指引或管理层前瞻性陈述
- 缺口：收入下降原因的管理层解释
- 证伪条件：若下一季度收入继续同比下降且无新增长驱动，商业论点将被进一步削弱

### counter_thesis: partial

收入同比下降10.7%是一级证据中具体的反向事实；Harell协议仍处于试用期存在不确定性；$105M融资新闻（非一级来源）暗示资本需求。但证据中无具体竞争对手抢占份额的引用事实，地缘政治暴露、替代路径和估值压力均未在证据中量化或检验，压力测试不完整。

- 支持 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 93,973,000, a change of -10.7%
- 支持 [ev_0152d3013346e511](https://www.sec.gov/Archives/edgar/data/1478320/000119312526447411/adpt-ex10_2.htm) (primary-document): After the Trial Period, Adaptive may exercise its right to terminate pursuant to Section 7.2
- 反证 [ev_9fcf0af132b3b4aa](https://data.sec.gov/api/xbrl/companyfacts/CIK0001478320.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 2,876,000 for 2026-07-01 to 2026-09-30
- 缺口：具体竞争对手名称及其市场份额变动
- 缺口：地缘政治暴露分析（数据来源地、关键合作方国籍）
- 缺口：估值相对同类公司的溢价/折价分析
- 证伪条件：若Harell试用期后不续约，数据授权收入预期将落空
- 证伪条件：若clonoSEQ医保报销范围缩小，诊断收入下降趋势将加速
- 证伪条件：若大型制药公司建立内部免疫组库数据集，Adaptive的数据护城河将被侵蚀

### management_governance: unknown

证据仅包含Sharon Benzeno（首席商务官，免疫医学部门）于2026年12月9日的Form 4备案摘要（非一级来源），提供的治理信息极为有限。无董事会构成、CEO任期与稳定性、高管薪酬结构、股权激励计划或监管调查的相关一级披露。

- 支持 [ev_afd294f05943b0cd](https://news.google.com/rss/articles/CBMi7AFBVV95cUxPdnBKQ2FrZVFWR2c2TTZlNFRfczJRbGc3b1NSM09WLTB2bHF1Qmc3RFJXNTVteklHT1RqVnlsbnUycU92aXBJb0J0Nl9wNHAySm9xVUhVcFNjeU1uTUk5eFNnNWlKcjQwbGRHOEtwdXRJZGQ0VzBJQXFmb3BOUEdOaThFc3FiR051SkVJMjNqdlBZcFcyUUdhS3EyS2VsY2ZGdVQ1RmNzUGJpdU00YTg3X3VyRnFmODNhdUVpcktsNjJZcmdXV3VTellrZ1VLWkJTekFGZnhIVXBfdG9DbUNvMkFrUURTdG5WSHVNVA?oc=5) (news-feed): Form 4 Adaptive Biotechnologies Corp: Sharon Benzeno (Chief Commercial Ofc Imm Med) For: 9 December
- 缺口：董事会独立性和构成披露
- 缺口：CEO任期及近期高管变动情况
- 缺口：高管薪酬与公司业绩对齐机制
- 缺口：是否存在未解决的监管调查或法律纠纷
- 证伪条件：若存在未披露的SEC调查或关键高管离职，治理状态将降至pending

## AGMB · complete

审查记录：`state/serenity-reviews/AGMB-claudecli-bcdabacf402925e61290.json`

### supply_chain_map: partial

证据可识别公司产品（ontunisertib、AGMB-447，靶向ALK5）及下游患者群体，但无上游原料药供应商、CRO合作方具名关系，供应链上游节点缺失。

- 支持 [ev_1691e1ddce8e6679](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): We are a clinical-stage biopharmaceutical company focused on developing novel disease-modifying therapies for immunology and inflammatory diseases
- 支持 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): There are approximately 1.4 million patients under treatment for CD in the seven major markets
- 缺口：上游API供应商
- 缺口：CRO/CDMO合作方具名关系
- 缺口：制造合作协议
- 证伪条件：披露上游供应商集中度高且存在单点失效风险

### chokepoint_evidence: unknown

AGMB是临床阶段药物开发商，不属于Serenity方法论所定义的物理供应链节点。无批准药物治疗FSCD描述的是治疗需求空白，而非原材料或制造端的供应集中壁垒。

- 支持 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): There are no approved pharmacologic therapies for FSCD
- 缺口：物理输入节点供应集中度数据
- 缺口：替代路径切换时间证据
- 缺口：与超大规模客户的依赖关系
- 证伪条件：发现其他公司已控制FSCD治疗的关键物理投入节点

### customer_dependency: unknown

公司为临床阶段，无商业产品，证据中无任何已披露客户、合作伙伴采购协议或设计胜利记录。

- 缺口：已命名的商业客户或合作伙伴
- 缺口：授权或供应协议
- 缺口：设计胜利或采购承诺
- 证伪条件：披露主要合作伙伴终止协议或拒绝采购

### pure_play: partial

公司所有管线均专注于纤维化疾病，主题敞口高度集中，但处于准备阶段无营收，无法通过收入分部数据量化主题敞口比例。

- 支持 [ev_1691e1ddce8e6679](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): focused on developing novel disease-modifying therapies for immunology and inflammatory diseases, with an initial focus on chronic fibrotic indications with high unmet medical need
- 支持 [ev_d3d1bf8c14f37a9e](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): We retain exclusive, worldwide development and commercialization rights to all of our product candidates and preclinical programs.
- 缺口：营收分部数据
- 缺口：非纤维化业务收入占比披露
- 证伪条件：披露纤维化以外业务产生实质性营收

### multi_node_control: unknown

两个临床候选药物均靶向同一通路ALK5/TGFbR1，属于单一生物学节点的不同给药形式，不构成控制至少两个相连供应链节点的证据。

- 支持 [ev_5373286fb128f7da](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): We are conducting a Phase 1 trial with AGMB-447 and have enrolled 108 healthy participants in the SAD and MAD B1-B6 portions of the trial
- 缺口：控制两个或以上相连供应链节点的具体证据
- 缺口：垂直整合制造或原材料节点的披露
- 证伪条件：证据显示公司仅持有单一节点技术授权而非实际控制

### earnings_validation: unknown

公司为准备阶段（phase 2），亏损属预期不单独构成失败理由。IPO募资净额约1.86亿美元已在证据中引用，smallCapContext显示financingRisk=false，下一里程碑（Phase 2b，2026年下半年）资金保障可见。但XBRL段落均为标签名称，无法引用具体现金余额或烧钱率，故评为partial。

- 支持 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): we are preparing to initiate a Phase 2b trial of ontunisertib in patients with symptomatic FSCD in the second half of 2026
- 缺口：最新报告期具体现金余额（可引用数字）
- 缺口：月度烧钱率
- 缺口：跑道月数直接披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：披露现金低于12个月烧钱额且无已确认融资安排

### counter_thesis: partial

反论要素部分可见：STENOVA仅达到安全性/耐受性主要终点，疗效信号仅在探索性终点观察到，Phase 2b结果尚未获得；AGMB-447仅完成健康受试者阶段；监管路径高度不确定。financingRisk=false稀释风险低。但证据中无对竞品、地缘政治或估值的系统性压力测试，反论未被全面检验。

- 支持 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): Part A of the STENOVA study achieved its primary endpoint of assessing the safety and tolerability of ontunisertib
- 支持 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): We also observed positive signals on several exploratory clinical endpoints.
- 反证 [ev_ddd7fbf85d0e2a7b](https://www.sec.gov/Archives/edgar/data/2020932/000110465926011523/tm2415594-17_424b4.htm) (primary-document): We also observed positive signals on several exploratory clinical endpoints.
- 缺口：竞争性ALK5抑制剂管线系统性分析
- 缺口：Phase 2b失败情景下资产价值评估
- 缺口：地缘政治风险分析
- 证伪条件：竞争对手FSCD药物在Phase 3取得阳性疗效数据
- 证伪条件：FDA/EMA对ALK5通路提出新的安全性限制

### management_governance: unknown

20-F XBRL段落仅含标签名称（KeyManagementPersonnelOfEntityOrParentMember等），无法引用任何管理层姓名、任期或治理事项的可读文本。无证据显示存在调查或继任危机，但同样无正面治理证据。

- 缺口：管理层姓名与任期可读披露
- 缺口：董事会独立性信息
- 缺口：审计委员会或薪酬委员会构成
- 证伪条件：披露管理层正面临监管调查或关键高管突然离职

## AGPU · complete

审查记录：`state/serenity-reviews/AGPU-claudecli-3314cf02a63a4b7b94b7.json`

### supply_chain_map: partial

新闻标题提示 Axe Compute 运营计算/数据中心基础设施（俄亥俄州10 MW扩建、现场燃料电池供电），Duos Technologies 为合作/供应方；但该段仅有标题，无正文；XBRL仅提供财务数字，无产品描述或上下游关系细节。供应链上下游结构无法从证据中完整重建。

- 支持 [ev_aac444be4703121e](https://news.google.com/rss/articles/CBMi7gFBVV95cUxOQ2FOOGJKMVpLYnFMbUozTXFxbGdSRzNEd2lUVElLcUJvUTctZkFSTFZGMHlvd1o2NE1ELVV6dkVRbGQ4aUh4MnBRaXduLWh1clM3R1pHa0JycG9MOVVPWHdNM3dhOXNxb3NQR1l5d2NWTE1KN0hiMVdPRElrYl9QcW9EeUJsVW1QcXpXLVlQWXVkSE1ZZ19OaERqSFNvajNzY3NjWmhFUkl2Z0VTMFZVcUJiY2E3ZnlCZGFTV0ZIcGhabW5vVG5RZ0lxWDF6b2xjckc2b2hqT0k4TklJSy02SUwxUDRBTWszMFRMdkNn?oc=5) (news-feed): Duos Technologies Signs Five-Year, $127 Million Agreement with Axe Compute for 10 MW Columbus Expansion with On-Site Fuel Cell Power
- 缺口：公司产品/服务的具体描述
- 缺口：上游原材料或供应商清单
- 缺口：下游客户及其用途
- 证伪条件：若10-Q正文披露公司业务为药物研发而非算力基础设施，则当前供应链图谱全部失效

### chokepoint_evidence: unknown

证据中无任何关于供应集中度、替代壁垒或市场份额的具体描述。新闻标题仅说明一笔合同，不能推断出卡喉节点地位。

- 缺口：公司在某一关键投入品上的市场份额数据
- 缺口：替代供应商数量及切换周期
- 缺口：客户锁定机制的披露
- 证伪条件：若10-Q披露竞争对手可在短期内提供同等算力或基础设施服务，则卡喉论点不成立

### customer_dependency: partial

非一手新闻标题点名 Duos Technologies 签订五年1.27亿美元协议，说明存在具名客户关系；但该段仅为标题，无合同条款、收入确认细节或设计锁定证据，不足以满足已披露采用的完整要求。

- 支持 [ev_aac444be4703121e](https://news.google.com/rss/articles/CBMi7gFBVV95cUxOQ2FOOGJKMVpLYnFMbUozTXFxbGdSRzNEd2lUVElLcUJvUTctZkFSTFZGMHlvd1o2NE1ELVV6dkVRbGQ4aUh4MnBRaXduLWh1clM3R1pHa0JycG9MOVVPWHdNM3dhOXNxb3NQR1l5d2NWTE1KN0hiMVdPRElrYl9QcW9EeUJsVW1QcXpXLVlQWXVkSE1ZZ19OaERqSFNvajNzY3NjWmhFUkl2Z0VTMFZVcUJiY2E3ZnlCZGFTV0ZIcGhabW5vVG5RZ0lxWDF6b2xjckc2b2hqT0k4TklJSy02SUwxUDRBTWszMFRMdkNn?oc=5) (news-feed): Duos Technologies Signs Five-Year, $127 Million Agreement with Axe Compute for 10 MW Columbus Expansion
- 缺口：一手文件中对客户合同的披露
- 缺口：收入集中度或前五大客户占比
- 缺口：设计锁定或切换成本描述
- 证伪条件：若一手文件披露该协议已终止或客户不续签，则客户依赖度论点失效

### pure_play: unknown

screenContext标注为药物研发板块，但公司名称及新闻证据指向算力/数据中心基础设施，两者存在矛盾；XBRL仅提供合并营收数字，无分部细分。无法从证据判断主题收入占比。

- 缺口：公司业务描述
- 缺口：分部收入拆分
- 缺口：主营业务与非主营业务占比
- 证伪条件：若10-K披露营收来自多个不相关业务条线，则不满足纯粹标的标准

### multi_node_control: unknown

证据中无任何关于公司在同一供应链上控制两个或两个以上节点的描述。新闻标题的合同信息不足以推断纵向整合。

- 缺口：公司在原材料、基础设施建设、运营各节点的所有权或控制权描述
- 缺口：纵向整合战略披露
- 证伪条件：若一手文件仅描述单一服务层，则多节点控制不成立

### earnings_validation: partial

XBRL一手数据显示2026年Q3实际营收724万美元、净利润1150万美元、期末现金1.477亿美元，均为已报告数字，满足有日期的实际财务结果要求；但经营现金流和研发费用均未披露，无法确认盈利质量或与投资论点的直接关联。营收较上年同期从3618美元激增，历史基数极低，需关注可持续性。

- 支持 [ev_5489b029c0b9b8c0](https://data.sec.gov/api/xbrl/companyfacts/CIK0001446159.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerIncludingAssessedTax): 7,243,043 for 2026-07-01 to 2026-09-30
- 支持 [ev_5489b029c0b9b8c0](https://data.sec.gov/api/xbrl/companyfacts/CIK0001446159.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 11,503,607 for 2026-07-01 to 2026-09-30
- 支持 [ev_5489b029c0b9b8c0](https://data.sec.gov/api/xbrl/companyfacts/CIK0001446159.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 147,710,376 for as of 2026-09-30
- 反证 [ev_5489b029c0b9b8c0](https://data.sec.gov/api/xbrl/companyfacts/CIK0001446159.json) (sec-companyfacts): Not reported for the quarter ended 2026-09-30: Operating cash flow, R&D expense
- 缺口：经营现金流数据
- 缺口：毛利率及成本结构
- 缺口：营收来源的业务描述
- 证伪条件：若后续季度披露净利润系非经营性一次性收益，则盈利可持续性存疑

### counter_thesis: unknown

证据中无任何对供给、需求、替代、地缘政治或估值的压力测试内容。公司现金充裕约1.477亿美元，runway超133个月，融资风险不构成反论点。但业务性质不清（药物研发 vs 算力基础设施），核心竞争对手未被识别，无法完成反论点审查。

- 支持 [ev_5489b029c0b9b8c0](https://data.sec.gov/api/xbrl/companyfacts/CIK0001446159.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 147,710,376 for as of 2026-09-30
- 缺口：竞争对手及替代路径分析
- 缺口：地缘政治暴露评估
- 缺口：估值合理性分析（市值约7900万美元 vs 现金1.477亿美元）
- 证伪条件：若算力/燃料电池市场出现低价替代商抢占客户，则需求侧论点受损；若公司实为药物研发公司，则整个算力基础设施论点均需推倒重建

### management_governance: partial

年会于2026年12月22日召开，三位II类董事获选连任（Theodore Zhu Ph.D.、Guang Yang Ph.D.、Christopher Miglino），KPMG获批继续担任审计师，CEO为Christopher Miglino并签署8-K；基本治理架构可见，无未解决调查或继任危机迹象。但证据仅为投票结果，无董事会独立性、高管薪酬结构或审计委员会组成的详细信息。

- 支持 [ev_2ca7d8b75b159cf1](https://www.sec.gov/Archives/edgar/data/1446159/000117184326008224/f8k_121826.htm) (primary-document): holders of 9,811,896 shares of common stock, representing approximately 71.9% of the shares entitled to vote, were present in person or represented by proxy, constituting a quorum
- 支持 [ev_2ca7d8b75b159cf1](https://www.sec.gov/Archives/edgar/data/1446159/000117184326008224/f8k_121826.htm) (primary-document): Theodore Zhu, Ph.D. 5,444,269 904,272 3,463,355
- 支持 [ev_cb02ac5917dbaa20](https://www.sec.gov/Archives/edgar/data/1446159/000117184326008224/f8k_121826.htm) (primary-document): Christopher Miglino Name: Christopher Miglino Title: Chief Executive Officer
- 支持 [ev_2ca7d8b75b159cf1](https://www.sec.gov/Archives/edgar/data/1446159/000117184326008224/f8k_121826.htm) (primary-document): Ratification of Appointment of KPMG LLP
- 缺口：董事会独立性比例
- 缺口：审计委员会财务专家披露
- 缺口：高管离职或继任风险披露
- 证伪条件：若SEC文件显示存在未解决的会计重述或监管调查，则治理评级须降为pending

## AIAI · complete

审查记录：`state/serenity-reviews/AIAI-claudecli-eef7227de7411019a92d.json`

### supply_chain_map: unknown

证据仅包含S-1 XBRL元数据标签，无可读叙述描述上游输入、公司产品或下游用户的具体关系。标签显示该公司是控股公司，拥有建筑、医疗、AI研究等子公司（BondStreetLimited、CCCarlton、VanguardHealthcare、AIResearchCorporation等），但无法从元数据中提取实际供应链映射。

- 缺口：公司产品/服务的可读描述
- 缺口：上游供应商及原材料的具体信息
- 缺口：下游客户及使用场景的叙述性说明
- 缺口：各子公司业务之间的供应链关系
- 证伪条件：发现该公司各子公司之间无实际供应链联系，仅为财务并购拼盘
- 证伪条件：建筑业务与AI药物发现之间无任何技术或供应链关联

### chokepoint_evidence: unknown

无任何证据表明AIAI在任何供应链节点具有供给集中度或替代壁垒。XBRL元数据仅显示多个子公司跨行业运营（建筑、医疗、IT、AI研究），未显示任何关键输入的垄断或寡头地位。'AI'相关命名本身不构成瓶颈证据。

- 缺口：全球市场份额数据
- 缺口：替代供应商分析
- 缺口：技术壁垒或专利护城河的说明
- 缺口：任何供给集中度指标
- 证伪条件：该公司所处领域（建筑、通用医疗、AI咨询）均为高度竞争市场，无固有瓶颈

### customer_dependency: partial

XBRL标签中存在客户集中度风险披露（CustomerConcentrationRiskMember），表明公司确实有客户，但元数据未包含客户名称、收入占比等可读信息。仅能确认存在客户集中度披露义务，不足以判断具体采用情况。

- 支持 [ev_42ab0028df2f7edb](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): us-gaap:AccountsReceivableMember AIAI:CustomerOneMember us-gaap:CustomerConcentrationRiskMember 2026-01-01 2026-06-30
- 支持 [ev_42ab0028df2f7edb](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): us-gaap:SalesRevenueNetMember AIAI:CustomerOneMember us-gaap:CustomerConcentrationRiskMember 2026-05-07 2026-06-30
- 缺口：客户名称及具体收入占比
- 缺口：合同或设计锁定证据
- 缺口：客户使用公司产品的具体场景描述
- 证伪条件：客户集中度标签可能仅来自建筑子公司的政府合同，与AI药物发现无关

### pure_play: unknown

XBRL标签明确显示AIAI是多元化控股公司，业务横跨建筑（ConstructionMember/ConstructionRevenueStreamMember）、医疗（HealthCareMember）、AI研究等多个不相关行业。子公司包括建筑公司CCCarlton、网络公司ConstellationNetwork、医疗公司VanguardHealthcare等。这不是药物发现纯参与者，而是典型的收购拼盘控股公司。

- 反证 [ev_b3146c4e1d122199](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): AIAI:PublicSectorMember us-gaap:ConstructionMember 2026-05-07 2026-06-30
- 反证 [ev_b3146c4e1d122199](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): AIAI:PublicSectorMember us-gaap:HealthCareMember 2026-05-07 2026-06-30
- 反证 [ev_a7c8ac4634317e10](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): AIAI:ConstructionEquipmentMember srt:MinimumMember 2026-06-30
- 缺口：各业务线收入分拆数据
- 缺口：AI药物发现业务的具体收入贡献比例
- 缺口：引用不存在或原文无法匹配
- 证伪条件：建筑和通用医疗收入流表明主题敞口被严重稀释
- 证伪条件：多子公司跨行业结构与纯参与者定义根本矛盾

### multi_node_control: unknown

虽然AIAI拥有多个子公司，但无证据表明它们在同一供应链中控制两个以上连续节点。子公司分布在建筑、医疗、AI研究等不相关行业，属于多元化控股而非垂直整合。拥有多个产品不等于控制连续供应链节点。

- 反证 [ev_a7c8ac4634317e10](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm) (primary-document): AIAI:VanguardHealthcareSolutionsLLCMember us-gaap:CommonClassAMember 2026-05-06 2026-05-06
- 缺口：子公司之间供应链关系的说明
- 缺口：垂直整合或连续节点控制的证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：建筑公司与AI研究公司之间无供应链联系，仅为财务并表关系

### earnings_validation: unknown

作为准备阶段公司，核心评估标准是能否资助下一个里程碑。XBRL数据显示2026年3月31日现金为零，Q1净亏损271.8万美元，经营现金流为负173万。即便考虑2026年5月IPO后的融资（上下文显示1120万现金），月烧钱率约592万，跑道仅约1.9个月——远低于12个月安全线。公司明显无法以现有现金资助下一个里程碑。

- 支持 [ev_5eb248c830390128](https://data.sec.gov/api/xbrl/companyfacts/CIK0002096362.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 0 for as of 2026-03-31
- 支持 [ev_5eb248c830390128](https://data.sec.gov/api/xbrl/companyfacts/CIK0002096362.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -2,718,000 for 2026-01-01 to 2026-03-31
- 支持 [ev_5eb248c830390128](https://data.sec.gov/api/xbrl/companyfacts/CIK0002096362.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -1,730,000 for 2026-01-01 to 2026-03-31
- 缺口：IPO后最新季度的现金余额披露
- 缺口：融资计划或信贷额度信息
- 缺口：烧钱率趋势及成本控制措施
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：即使IPO募资后现金仅够不到2个月运营
- 证伪条件：S-1注册声明可能预示进一步股权融资，加剧稀释

### counter_thesis: partial

基于证据可识别以下重大反面论点：(1) 现金跑道极短（~1.9个月），financingRisk为true，稀释性股权融资几乎确定；(2) 多元化控股结构与AI药物发现主题严重不符；(3) 零收入且现金耗尽。S-1注册声明（2026-10-19提交）强烈暗示即将进行股票增发。但证据包仅含XBRL元数据，无法进行完整的供给、需求、替代、地缘政治压力测试。

- 支持 [ev_5eb248c830390128](https://data.sec.gov/api/xbrl/companyfacts/CIK0002096362.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 0 for 2026-01-01 to 2026-03-31
- 支持 [ev_5eb248c830390128](https://data.sec.gov/api/xbrl/companyfacts/CIK0002096362.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 0 for as of 2026-03-31
- 缺口：竞争对手分析及替代路径评估
- 缺口：地缘政治风险评估
- 缺口：估值合理性分析（83M市值 vs 零收入控股公司）
- 缺口：管理层增发意图的明确披露
- 证伪条件：跑道不足2个月，稀释性增发（S-1已提交）几乎板上钉钉——这是最关键的反面路径
- 证伪条件：控股公司结构可能仅为壳公司借AI概念炒作
- 证伪条件：建筑+医疗+AI拼盘结构缺乏协同效应逻辑

### management_governance: unknown

证据包中无关于管理层背景、治理结构、董事会组成或领导层连续性的可读信息。XBRL标签中出现ChiefExecutiveOfficerMember引用，但无具体人名或任职信息。双重股权结构（ClassA/ClassB）可能暗示投票权集中，但无详细信息可供评估。

- 缺口：CEO及高管团队背景信息
- 缺口：董事会独立性及组成
- 缺口：双重股权结构的具体投票权比例
- 缺口：关联方交易详情（XBRL中有RelatedPartyMember标签）
- 缺口：任何正在进行的调查或诉讼信息
- 证伪条件：双重股权结构可能导致少数股东权益受损
- 证伪条件：RelatedPartyMember标签暗示可能存在关联方交易风险

## ALEC · complete

审查记录：`state/serenity-reviews/ALEC-claudecli-75310e8b1d414504491d.json`

### supply_chain_map: unknown

上游：依赖CDMO合作伙伴和第三方原材料供应商进行药物生产，但未披露具体供应商名称。公司产品：ABC血脑屏障递送平台及多条管线（AL050 GCase ERT、抗Aβ抗体、Tau siRNA等）。下游：Genentech（Roche）获AL050全球独家许可，GSK合作开发nivisnebart。整体供应链结构可辨识，但上游供应商具体身份缺失。

- 支持 [ev_aa275e7284d20d05](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (sec-8k): Alector grants Genentech exclusive rights to develop and commercialize AL050, an investigational GCase Enzyme Replacement Therapy (ERT) enabled by Alector Brain Carrier (ABC)
- 支持 [ev_e82e655ade8b45bf](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): Under the terms of the GSK Agreement, we received $700 million in upfront payments, of which $500 million was received in August 2021 and $200 million was received in January 2022
- 缺口：具体CDMO合作伙伴名称（如Lonza、Catalent等）
- 缺口：关键原材料供应商身份及地理集中度
- 缺口：备用供应商或双重来源安排的披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现CDMO已终止合作或无法交付
- 证伪条件：关键原材料出现长期供应中断

### chokepoint_evidence: unknown

Alector拥有ABC血脑屏障递送平台专利（TfR结合组合物专利至2043-2046年），以及工程化GCase酶技术，但证据中未显示供应集中度或替代壁垒的具体数据。生物技术公司的专利保护是标准做法，不等同于物理供应链瓶颈。没有证据表明ABC平台在BBB递送领域具有寡头或垄断地位。

- 支持 [ev_c90e4aa57fa0bff1](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): Two of those patent families relate to compositions that bind to transferrin receptor (TfR) and methods of use. The first of those two patent families is 16 expected to expire in 2043
- 支持 [ev_aa275e7284d20d05](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (sec-8k): AL050 addresses this by pairing an engineered GCase enzyme with our proprietary Alector Brain Carrier technology designed to cross the blood-brain barrier
- 缺口：BBB递送平台领域的竞争格局数据（如Denali的TV平台等竞品对比）
- 缺口：ABC平台相对竞品的技术替代难度和时间线
- 缺口：市场份额或技术采用集中度数据
- 证伪条件：竞争对手的BBB递送平台在临床中展示出同等或更优效果
- 证伪条件：大型药企自主开发出可绕过ABC平台的替代递送技术

### customer_dependency: unknown

两大合作伙伴已确认：Genentech（Roche）签署AL050全球独家许可协议，支付1亿美元预付款加最高11.7亿里程碑付款；GSK签署合作协议支付7亿美元预付款加最高15亿里程碑付款。这些是已签约的许可/合作关系而非产品销售客户，公司尚无商业化产品。合作依赖明确但终端用户（患者）采用尚未发生。

- 支持 [ev_aa275e7284d20d05](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (sec-8k): Alector will receive an upfront payment of $100 million and is also eligible to receive additional payments of up to $1.17 billion upon the achievement of development, regulatory, and commercial milestones
- 支持 [ev_e82e655ade8b45bf](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): In addition, we may be eligible to receive up to an additional $1.5 billion in clinical development, regulatory, and commercial launch-related milestone payments, subject to successful advancement and commercialization of product candidates
- 缺口：除GSK和Genentech外是否有其他潜在合作伙伴或客户
- 缺口：合作协议的终止条款和退出机制细节
- 缺口：GSK合作项目nivisnebart的最新临床进展
- 缺口：引用不存在或原文无法匹配
- 证伪条件：GSK或Genentech终止合作协议
- 证伪条件：合作项目临床试验失败导致里程碑付款无法实现

### pure_play: unknown

Alector 100%专注于神经退行性疾病治疗药物开发，以ABC血脑屏障递送平台为核心技术，管线覆盖帕金森病、阿尔茨海默病、FTD等适应症。所有收入均来自相关许可和合作协议。无其他业务分散主题敞口。

- 支持 [ev_aa275e7284d20d05](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (sec-8k): Alector, Inc. (Nasdaq: ALEC), a biotechnology company focused on developing therapies to counteract the devastating progression of neurodegeneration
- 支持 [ev_e82e655ade8b45bf](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): We have not generated any product or royalty revenue from product sales and do not expect to do so in the near future
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司进入与神经退行性疾病无关的治疗领域并分散资源

### multi_node_control: unknown

Alector同时拥有ABC递送平台技术（载体/递送节点）和工程化治疗蛋白（如GCase酶、抗Aβ抗体等有效载荷节点），两者结合形成最终产品。公司保留ABC平台所有权并可在全部自有管线中应用。但这属于典型生物技术垂直整合，证据不足以证明这构成供应链上两个相连节点的独占控制。

- 支持 [ev_10d192aa148ea684](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (primary-document): Alector retains ownership of ABC and full rights to apply the platform across its wholly owned pipeline
- 缺口：ABC平台是否被第三方许可用于其他药物（作为独立供应节点的证据）
- 缺口：公司是否控制关键生产环节而非依赖CDMO
- 缺口：引用不存在或原文无法匹配
- 证伪条件：ABC平台被证明可由其他BBB递送技术轻松替代
- 证伪条件：公司失去对关键技术节点的专利保护

### earnings_validation: unknown

临床阶段公司，无产品收入属预期。Q3 2026收入1.629亿美元（主要为GSK合作里程碑确认），净利润1.246亿美元。2026-09-30现金7,547万美元，但10月Genentech支付1亿美元预付款。CEO明确表示Genentech交易将现金跑道延长至2029年。月均烧钱率约1,200万美元。虽然smallCapContext显示financingRisk为true（基于9月底现金），但10月到账的1亿美元显著改善了状况。整体来看公司可以资助下一个里程碑，但仍依赖里程碑付款实现，存在不确定性。

- 支持 [ev_5f58d8022d2cde8f](https://data.sec.gov/api/xbrl/companyfacts/CIK0001653087.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 162,866,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_5f58d8022d2cde8f](https://data.sec.gov/api/xbrl/companyfacts/CIK0001653087.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 75,472,000 for as of 2026-09-30
- 反证 [ev_5f58d8022d2cde8f](https://data.sec.gov/api/xbrl/companyfacts/CIK0001653087.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -108,184,000 for 2026-01-01 to 2026-09-30
- 缺口：Genentech 1亿美元到账后的最新现金余额确认
- 缺口：2027-2029年详细烧钱率预测和里程碑付款时间表
- 缺口：Hercules Capital贷款的具体条款和偿还时间
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Genentech或GSK终止合作导致里程碑付款中断
- 证伪条件：烧钱率大幅超出预期缩短跑道至12个月以内
- 证伪条件：临床试验失败导致需要额外融资

### counter_thesis: partial

关键反面论据：（1）两项Phase 3试验（INFRONT-3和latozinemab延续研究）均已终止，说明管线存在重大失败风险；（2）9月底现金仅7,547万，financingRisk为true，虽然Genentech交易缓解但跑道依赖里程碑实现；（3）完全依赖CDMO生产，无自有产能；（4）BBB递送领域存在竞争者。积极因素：Genentech和GSK两大合作验证了平台价值，专利保护至2043-2046年。鉴于financingRisk为true，股权融资稀释是明确的反面路径。需要更多竞争格局和替代技术数据来完整评估。

- 支持 [ev_616d6eebbd3b50b4](https://clinicaltrials.gov/study/NCT04374136) (clinicaltrials-gov): A Phase 3 Study to Evaluate Efficacy and Safety of AL001 in Frontotemporal Dementia (INFRONT-3). Highest listed phase: Phase 3. Overall status: TERMINATED
- 支持 [ev_62dfd2e1588d1990](https://clinicaltrials.gov/study/NCT06111014) (clinicaltrials-gov): Continuation Study for Latozinemab. Highest listed phase: Phase 3. Overall status: TERMINATED
- 支持 [ev_603801f878c63c3d](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): We do not have long-term supply agreements, and we purchase our required drug product on a development manufacturing services agreement or purchase order basis
- 反证 [ev_616d6eebbd3b50b4](https://clinicaltrials.gov/study/NCT04374136) (clinicaltrials-gov): A Phase 3 Study to Evaluate Efficacy and Safety of AL001 in Frontotemporal Dementia (INFRONT-3). Highest listed phase: Phase 3. Overall status: TERMINATED
- 反证 [ev_62dfd2e1588d1990](https://clinicaltrials.gov/study/NCT06111014) (clinicaltrials-gov): Continuation Study for Latozinemab. Highest listed phase: Phase 3. Overall status: TERMINATED
- 缺口：BBB递送领域竞争对手（Denali TV平台、JCR等）的详细对比
- 缺口：帕金森GCase ERT领域其他在研疗法的进展
- 缺口：阿尔茨海默抗Aβ领域竞品的竞争压力分析
- 缺口：估值合理性分析（$383M市值 vs 管线价值）
- 证伪条件：AL050（GCase ERT）临床试验失败
- 证伪条件：Genentech终止AL050许可协议
- 证伪条件：GSK终止nivisnebart合作
- 证伪条件：竞争对手BBB递送平台在临床中展示优越数据
- 证伪条件：公司被迫在不利条件下进行股权融资（稀释风险）
- 证伪条件：ABC平台核心专利被无效化

### management_governance: partial

EY审计确认截至2025年12月31日内部控制有效。CEO Arnon Rosenthal持续领导公司并主导Genentech交易。但证据显示Sara Kenkare-Mitra博士于2025年12月22日签署离职协议，高管变动未见继任披露。整体治理框架健全，但关键高管离职的背景和继任安排信息不足。

- 支持 [ev_7e06c1e2cb2985e3](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): Based on this assessment, management concluded that our internal control over financial reporting was effective as of December 31, 2025
- 支持 [ev_7e06c1e2cb2985e3](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): In our opinion, Alector, Inc. (the Company) maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025, based on the COSO criteria
- 支持 [ev_aa275e7284d20d05](https://www.sec.gov/Archives/edgar/data/1653087/000119312526413090/alec-ex99_01.htm) (sec-8k): said Arnon Rosenthal, Ph.D., Chief Executive Officer of Alector
- 反证 [ev_c5ecd79ea9a856b9](https://www.sec.gov/Archives/edgar/data/1653087/000119312526071593/alec-20251231.htm) (primary-document): Separation Agreement, dated December 22, 2025, by and between Alector, Inc. and Saraswati (Sara) Kenkare-Mitra, Ph.D.
- 缺口：Sara Kenkare-Mitra离职原因及其原职位
- 缺口：继任者任命信息
- 缺口：董事会组成和独立性详情
- 缺口：高管薪酬与公司绩效的对齐情况
- 证伪条件：CEO Arnon Rosenthal离职
- 证伪条件：发现重大内控缺陷或财务重述
- 证伪条件：董事会成员大规模更替引发治理不稳定

## ANIK · complete

审查记录：`state/serenity-reviews/ANIK-claudecli-3196c0cc080832c505df.json`

### supply_chain_map: partial

上游：透明质酸（HA）原料来自少数供应商，Bedford工厂自主生产；下游：J&J MedTech（美国OA疼痛管理分销）、Boehringer Ingelheim（Hyvisc兽用分销）、医院和门诊手术中心。但上游具体供应商名称未披露，供应链图谱不完整。

- 支持 [ev_1e7a041875ec0f3e](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): We manufacture all of our HA-based products, including our OA Pain Management and Regenerative Solutions products, as well as certain additional products, at our facility in Bedford, Massachusetts
- 支持 [ev_23bc7a8aedc9ae36](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): We rely on a small number of suppliers for certain key raw materials and components for the manufacturing and delivery of our products
- 支持 [ev_80c91812c2ff4c26](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): Our largest customer, J&J MedTech, represented 50% of total revenues for the year ended December 31, 2025
- 支持 [ev_24a824879d0559b4](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): Anika entered a new 10-year partnership for the distribution of Hyvisc with its existing partner, Boehringer Ingelheim
- 缺口：上游HA原料具体供应商名称及份额
- 缺口：关键原材料地理集中度信息
- 缺口：替代供应商资质认定周期
- 证伪条件：发现HA原料有大量可替代供应商，Anika无任何上游议价权
- 证伪条件：Bedford单一工厂出现重大生产中断

### chokepoint_evidence: unknown

无证据表明Anika在任何供应链节点拥有垄断或寡头地位。HA技术有多家竞争对手，公司自身披露替代供应商可能存在。知识产权段落均为通用风险语言，不构成瓶颈证据。与AI医疗无关。

- 缺口：HA注射市场份额数据（Anika vs Ferring vs 其他）
- 缺口：透明质酸基材料在骨科领域的替代壁垒量化
- 缺口：任何证明供应集中度（<5家全球供应商）的数据
- 证伪条件：发现多家公司可生产同类HA产品且已获批
- 证伪条件：下游客户（如J&J）启用替代供应商

### customer_dependency: partial

客户依赖度证据充分：J&J MedTech占2025年总收入50%（2024年57%，2023年62%），且有长期独家供应合同（Orthovisc 2003年、Monovisc 2011年签署）。Boehringer Ingelheim签订新10年Hyvisc分销协议。医院和门诊中心通过寄售模式采购Integrity等产品。

- 支持 [ev_57b13d6f145d8852](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): For the year ended December 31, 2025, J&J MedTech accounted for 50% of revenue, as compared to 57% in prior year
- 支持 [ev_80c91812c2ff4c26](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): Our collaboration agreement with J&J MedTech includes contracts with Orthovisc and Monovisc products, which were entered into in 2003 and 2011, respectively
- 支持 [ev_e2041ebd65ae8b7d](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (sec-8k): Anika entered a new 10-year partnership for the distribution of Hyvisc with its existing partner, Boehringer Ingelheim
- 支持 [ev_24a824879d0559b4](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): Integrity contributed $7.5 million in revenue for the trailing 12 months
- 缺口：除J&J和Boehringer外其他主要客户的具体名称和收入占比
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：J&J MedTech终止或不续签Orthovisc/Monovisc供应协议
- 证伪条件：J&J引入替代HA供应商

### pure_play: fail

Anika是纯透明质酸（HA）骨科/再生医疗公司，与AI医疗主题零相关。全部收入来自OA疼痛管理、再生解决方案和非骨科OEM产品，无任何AI技术、AI诊断或AI药物研发业务。

- 反证 [ev_e2041ebd65ae8b7d](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (sec-8k): Anika Therapeutics, Inc. (Nasdaq: ANIK), the global leader in the design, development, manufacturing and commercialization of hyaluronic acid (HA) innovations
- 反证 [ev_14aac14fbb99f345](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): OEM Channel $ 64,406 57 % $ 77,770 65 % $ 84,645 70 % Commercial Channel 48,413 43 % 42,137 35 % 36,147 30 % Total $ 112,819 100 %
- 缺口：任何AI相关业务收入或战略计划
- 缺口：任何AI诊断、AI辅助手术或数字健康产品线
- 证伪条件：公司宣布进入AI医疗领域的战略或收购
- 证伪条件：发现HA产品线中嵌入AI技术组件

### multi_node_control: unknown

Anika控制HA产品的研发和制造（Bedford工厂），并通过Commercial Channel直接销售部分产品，具备一定纵向整合。但无证据表明其控制上游原料节点，且OEM渠道依赖J&J进行下游销售。不满足控制两个相连供应链节点的标准。

- 支持 [ev_1e7a041875ec0f3e](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): we have developed significant manufacturing expertise in procedures such as homogenized mixing and filling of highly viscous liquids and creation and manipulation of solid HA into scaffolds
- 缺口：上游HA原料自产能力的证据
- 缺口：对下游分销渠道的直接控制力度量化
- 证伪条件：上游原料供应商同时为竞争对手供货
- 证伪条件：J&J获得替代制造商资质

### earnings_validation: partial

财务数据扎实：Q3 2026收入$30.6M同比增10%，毛利率62%（同比提升6pp），调整后EBITDA $5.1M，现金$45M。公司上调2026全年收入指引下限和调整后EBITDA指引。但这些财务表现验证的是HA骨科业务，与AI医疗投资论点无关。Hyalofast PMA被FDA拒绝是重大负面。

- 支持 [ev_e243b465da5f6895](https://data.sec.gov/api/xbrl/companyfacts/CIK0000898437.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 30,594,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_e243b465da5f6895](https://data.sec.gov/api/xbrl/companyfacts/CIK0000898437.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 44,957,000 for as of 2026-09-30
- 支持 [ev_24a824879d0559b4](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): Gross margin: 62%, compared with 56% in the prior-year period
- 支持 [ev_5e5bd33cb54e92d5](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): Adjusted EBITDA margin: 15% to 17%, compared to 13% to 17% previously
- 反证 [ev_d7e840162311704a](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): the Company received formal notification from the FDA that the Hyalofast® pre-market approval (PMA) application is not approvable, primarily based on the clinical data included in the submission
- 缺口：任何与AI医疗相关的收入或投资数据
- 缺口：Hyalofast后续监管路径的具体时间表和成本估算
- 证伪条件：J&J订单量大幅下降导致OEM渠道收入骤降
- 证伪条件：Cingal NDA提交失败或被FDA拒绝
- 证伪条件：毛利率回落至55%以下

### counter_thesis: partial

已识别多个反面论点：(1) J&J高度集中风险（50%收入），(2) Hyalofast PMA被FDA拒绝削弱管线价值，(3) 2027收入指引仅Flat-5%增长，(4) $182M市值反映市场对增长前景有限的定价，(5) 与AI医疗主题完全无关。但缺乏竞品替代分析和估值压力测试。

- 支持 [ev_57b13d6f145d8852](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): we expect to continue to be dependent on a small number of large customers, especially J&J MedTech, for a sizeable portion of our revenues in the near-term future
- 支持 [ev_d7e840162311704a](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): the Company received formal notification from the FDA that the Hyalofast® pre-market approval (PMA) application is not approvable, primarily based on the clinical data included in the submission
- 支持 [ev_5e5bd33cb54e92d5](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): Total Company revenue growth: Flat to 5%
- 反证 [ev_e2041ebd65ae8b7d](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (sec-8k): Integrity revenue grew both sequentially and by more than 30% year over year despite more market-wide seasonality than usual in the summer months
- 反证 [ev_24a824879d0559b4](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (primary-document): The agreement provides higher transfer pricing, a royalty on end-market sales, higher contractual purchases and upfront and milestone payments
- 缺口：HA注射市场竞争格局分析（Ferring、Bioventus等）
- 缺口：DCF或可比公司估值压力测试
- 缺口：地缘政治或供应链中断场景分析
- 证伪条件：J&J终止分销协议或引入替代供应商
- 证伪条件：Cingal NDA提交被FDA拒绝
- 证伪条件：HA注射市场被生物制剂或基因疗法替代
- 证伪条件：Integrity增长停滞、无法达到规模化
- 证伪条件：现金消耗加速导致融资稀释

### management_governance: partial

CEO Steve Griffin在任并在财报电话会议中发言。Deloitte对2025年内控出具无保留意见。无披露的调查或继任问题。但缺乏董事会构成、高管任期、关联交易等详细治理信息。

- 支持 [ev_e2041ebd65ae8b7d](https://www.sec.gov/Archives/edgar/data/898437/000117184326007211/exh_991.htm) (sec-8k): said Steve Griffin, President and Chief Executive Officer
- 支持 [ev_5e96f4f157851d1d](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): In our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025
- 支持 [ev_9f3d2028fe76b3f7](https://www.sec.gov/Archives/edgar/data/898437/000117184326001275/anik20251231_10k.htm) (primary-document): our management believes that our company maintained effective internal control over financial reporting as of December 31, 2025
- 缺口：董事会独立性和构成详情
- 缺口：高管薪酬与业绩挂钩的具体条款
- 缺口：CEO任期和管理团队稳定性历史
- 证伪条件：高管突然离职或继任危机
- 证伪条件：内控重大缺陷披露
- 证伪条件：股东诉讼或SEC调查

## ANT · complete

审查记录：`state/serenity-reviews/ANT-claudecli-464a2badad548073218b.json`

### supply_chain_map: unknown

上游算力投入（accelerators、CSP基础设施）有定义性描述，下游客户与分发渠道（CSP）有提及，但证据中没有具体的供应商合同或命名客户关系，整体供应链图谱不完整。

- 缺口：具体上游算力供应商合同或采购数量
- 缺口：命名的下游付费客户及其使用规模
- 缺口：产品在供应链中的位置（原材料到终端产品）的完整映射
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若证据显示Anthropic依赖单一CSP且无替代来源，则上游集中风险成立
- 证伪条件：若证据显示主要客户为战略投资者而非付费用户，则下游客户关系需重新评估

### chokepoint_evidence: unknown

Anthropic是AI模型的消费者和提供者，处于计算资源的下游。证据中没有显示其控制任何供应链节点的供应集中度或替代壁垒。仅AI相关性本身不构成chokepoint证据。

- 缺口：Anthropic控制某一物理或关键输入节点的证据
- 缺口：任何显示竞争对手难以绕开Anthropic的供应集中数据
- 缺口：全球市场份额或替代周期的具体数据
- 证伪条件：若证据显示存在多个可互换的大型AI模型提供商，则无chokepoint

### customer_dependency: partial

证据定义了客户收入指标（$10万/$100万/$1000万 TTM），表明存在企业客户群，但无具体客户数量或收入数字被引用。战略投资者购买Class N股票，但证据未明确其同时是付费客户。

- 支持 [ev_23e22966baf13539](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): customers with $100,000 or more of revenue on a TTM basis
- 支持 [ev_0f1b6d4f22908c20](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): Advanced Micro Devices, Inc., Broadcom Inc., Google LLC (funding a portion of its previously committed investment obligations under the Google 2026 NPA (as defined below)), Micron Technology, Inc., Microsoft Corporation, NVIDIA Corporation, and TSMC Partners, Ltd., pursuant to which they have agreed, severally and not jointly, to purchase an aggregate of $26.0 billion of our Class N common stock
- 支持 [ev_0c11be9ebf0ca7bf](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): The holders of our Class N common stock are primarily strategic business partners
- 缺口：$10万+客户的实际数量
- 缺口：任何命名客户的具体收入贡献或合同价值
- 缺口：战略投资者作为付费API/平台客户的明确披露
- 证伪条件：若证据显示主要战略投资者仅是股东而非付费用户，则客户依赖度论点减弱

### pure_play: unknown

公司使命声明显示专注于AI开发，不涉及其他行业，但证据中无业务分部收入拆分，无法量化AI收入占总收入的比例。

- 支持 [ev_f1a4b08646f349ea](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): responsible development and maintenance of advanced AI for the long-term benefit of humanity
- 缺口：业务分部收入明细
- 缺口：非AI收入来源（如有）的披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若证据显示存在非AI业务分部贡献重大收入，则pure-play属性打折

### multi_node_control: unknown

证据中没有任何显示Anthropic控制供应链中两个或两个以上相连节点的信息。公司定位为AI模型提供商，依赖外部算力，不存在垂直整合多节点的证据。

- 缺口：Anthropic在供应链中控制多个节点的证据
- 缺口：垂直整合（如自有数据中心、自研芯片）的披露
- 证伪条件：若证据显示Anthropic完全依赖外部CSP和芯片供应商，则multi-node control不成立

### earnings_validation: unknown

招股说明书目录中提到了合并财务报表（F-1页起），但证据段落中未引用任何实际财务数据（收入、净亏损、现金余额、日期等）。无法验证论点。

- 缺口：具体收入数字（季度或年度，含日期）
- 缺口：毛利率或运营亏损数据
- 缺口：现金余额及烧钱速率
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若实际财务数据显示收入增长停滞或客户流失，则论点被证伪

### counter_thesis: unknown

招股说明书设有风险因素章节（第30页），但证据段落中未包含其内容，无法评估供应、需求、替代、地缘政治或估值的压力测试。证据不足以完成反论分析。

- 缺口：竞争对手替代威胁（OpenAI、Google Gemini）的具体讨论
- 缺口：算力依赖CSP的地缘政治风险
- 缺口：估值合理性分析（市值超$2万亿对应的收入倍数）
- 缺口：AI监管风险的具体披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若风险因素章节披露客户集中度超过30%于单一客户，则客户依赖反论成立
- 证伪条件：若Google或Microsoft终止采购/合作协议，则需求侧反论成立

### management_governance: unknown

治理结构有详细披露：LTBT独立托管机构控制多数董事会席位（Class T董事），创始人通过Class F股票持有50.1%投票权，属于controlled company。领导层（Dario/Daniela Amodei）明确披露。但证据中无继任计划、无未决调查信息，创始人超级投票权是治理集中风险。

- 支持 [ev_f1a4b08646f349ea](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): the LTBT generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors
- 支持 [ev_f1a4b08646f349ea](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): Dario Amodei, our Chief Executive Officer and a member of our board of directors, and Daniela Amodei, our President and Chairperson of our board of directors
- 支持 [ev_f1a4b08646f349ea](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) (primary-document): Class F common stock, which will be held by the Founder LLC, will be entitled to an aggregate number of votes that equals 50.1% of the total voting power
- 缺口：管理层继任计划
- 缺口：是否存在未解决的监管调查或法律纠纷的明确声明
- 缺口：独立董事的具体背景及其对创始人超级投票权的制衡机制
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若证据披露有未决的SEC或DOJ调查，则该项应降为pending
- 证伪条件：若创始人持股比例在IPO后因稀释而显著下降，则50.1%投票权论点需重估

## ANTX · complete

审查记录：`state/serenity-reviews/ANTX-claudecli-49c38101300d68746557.json`

### supply_chain_map: partial

上游：第三方CMO负责生产（未披露具体名称），Anacor/GSK授权知识产权。产品：epetraborole及硼化学平台衍生小分子药物。下游：PV、M. abscessus、Chagas、HPP等适应症患者群体。供应链关系有框架但缺乏具体供应商名称和物料来源。

- 支持 [ev_44184c4377f953f7](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): We do not currently have any agreements with third-party manufacturers for the long-term commercial supply of any of our product candidates
- 支持 [ev_6959aefdf527d5f6](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): We do not control the manufacturing process of, and are completely dependent on, third-party manufacturers for compliance with cGMP requirements
- 支持 [ev_5e5893bf5451099a](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (sec-8k): a clinical stage biopharmaceutical company focused on the discovery and development of novel small molecule therapeutics derived from its boron chemistry platform
- 支持 [ev_5d49383a53d6fc1e](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): We have sublicensed certain patents from Anacor that are owned, maintained and prosecuted by GlaxoSmithKline plc
- 缺口：具体CMO供应商名称及合同条款
- 缺口：硼化合物原材料来源和供应集中度
- 缺口：制造产能与备选供应商信息
- 证伪条件：发现公司已签署长期商业供应协议且有多元化CMO
- 证伪条件：发现硼化学原料高度集中于单一供应商构成瓶颈

### chokepoint_evidence: unknown

AN2是临床阶段药企，依赖第三方CMO生产，自身不控制任何供应链瓶颈节点。硼化学平台是专有技术但无证据表明其在供应链中构成不可替代的卡位。无供应集中度或替代壁垒的具体数据。

- 缺口：硼化学平台在全球药物供应链中的不可替代性证据
- 缺口：epetraborole作为唯一在研疗法的竞品分析
- 缺口：供应集中度或替代周期的具体数据
- 证伪条件：发现多家公司拥有类似硼化学平台且进入相同适应症
- 证伪条件：发现epetraborole在PV或M. abscessus适应症中存在多个竞争管线

### customer_dependency: unknown

临床阶段公司，无已获批产品，无营收，无客户。尚未进入商业化阶段，无法评估客户依赖性。

- 缺口：商业化后的潜在付费方（保险公司、医院等）信息
- 缺口：PV及M. abscessus市场中的处方医生/KOL采纳意向
- 缺口：任何预购或承购协议
- 证伪条件：发现大型药企已签署epetraborole商业化分销协议
- 证伪条件：发现KOL公开表态不会采用epetraborole

### pure_play: partial

AN2是纯粹的硼化学平台药企，所有管线均来源于同一平台。但该公司与AI医疗主题无明确关联，未披露任何AI相关业务或技术。作为纯药企，主题敞口清晰但不在AI医疗赛道。

- 支持 [ev_5e5893bf5451099a](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (sec-8k): focused on the discovery and development of novel small molecule therapeutics derived from its boron chemistry platform
- 支持 [ev_403e96ec1c588461](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (primary-document): AN2-504661 selected as an oral development candidate for hypophosphatasia (HPP)
- 缺口：任何AI技术在药物发现或开发中应用的披露
- 缺口：AI医疗主题的营收或业务敞口数据
- 证伪条件：发现公司使用AI平台进行药物发现并有明确披露
- 证伪条件：发现公司与AI医疗公司有合作关系

### multi_node_control: unknown

公司不控制制造（依赖第三方CMO），不控制上游IP（从Anacor/GSK授权），仅拥有硼化学平台的研发能力。无证据表明公司控制供应链中两个或以上相连节点。

- 反证 [ev_6959aefdf527d5f6](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): We do not control the manufacturing process of, and are completely dependent on, third-party manufacturers
- 缺口：自有制造能力或垂直整合计划
- 缺口：上游原材料控制权或独家供应协议
- 证伪条件：发现公司建立自有GMP生产设施
- 证伪条件：发现公司收购上游原料供应商

### earnings_validation: partial

准备阶段公司，无营收符合预期。截至2026年9月30日现金及投资为8020万美元，公司预计可支撑运营至2029年。Q3 2026净亏损800万美元，季度烧钱可控。财务数据显示公司能够资助下一个里程碑（PV Phase 2入组、M. abscessus数据读出），但无营收验证任何投资论点。

- 支持 [ev_c2ca391b73a10209](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (primary-document): The Company projects that existing cash, cash equivalents, and investments will sustain operations into 2029 under the current operating plan
- 支持 [ev_c2ca391b73a10209](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (primary-document): Net loss for the third quarter of 2026 was $8.0 million, compared to $9.4 million for the same period during 2025
- 支持 [ev_7d75149d25994f71](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (primary-document): Cash and cash equivalents $ 20,207 $ 19,941 Short-term investments 44,193 38,060
- 缺口：具体里程碑达成时间与对应资金需求的匹配分析
- 缺口：未来融资计划或稀释风险的管理层说明
- 证伪条件：发现烧钱速度大幅加速导致runway低于12个月
- 证伪条件：发现公司宣布需要紧急融资

### counter_thesis: unknown

主要风险已部分识别：1）Phase 3 MAC试验已终止（NCT05327803），表明关键管线存在失败先例；2）核心IP来自Anacor/GSK授权，存在许可终止风险；3）内部控制存在重大缺陷；4）完全依赖第三方CMO。但缺乏竞品管线的具体对比分析和估值压力测试。

- 支持 [ev_55592ce6debde0e7](https://clinicaltrials.gov/study/NCT05327803) (clinicaltrials-gov): Study of Epetraborole in Patients With Treatment-refractory MAC Lung Disease. Highest listed phase: Phase 3. Overall status: TERMINATED
- 支持 [ev_e085c75baeae1724](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): we lacked a sufficient complement of resources with (i) an appropriate level of accounting knowledge, experience and training
- 支持 [ev_6959aefdf527d5f6](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): There are a limited number of manufacturers that operate under cGMP regulations and that might be capable of manufacturing for us
- 缺口：PV适应症中现有疗法和竞争管线的详细对比
- 缺口：M. abscessus领域其他在研药物的分析
- 缺口：估值合理性的量化压力测试
- 缺口：硼化学平台与其他化学平台的替代性分析
- 缺口：引用不存在或原文无法匹配
- 证伪条件：PV Phase 2试验因安全性问题终止
- 证伪条件：Anacor/GSK许可协议被终止
- 证伪条件：竞品在相同适应症中获得突破性疗法认定或获批
- 证伪条件：现金烧钱加速导致被迫在不利条件下融资

### management_governance: partial

CEO Eric Easom为联合创始人，领导连续性有保障。2026年8月任命Cameron Trenor博士为CMO，CFO Lucy Day在任。但自2022年IPO以来内部控制存在重大缺陷至今未修复（截至2025年12月31日仍存在），包括人员不足和IT缺陷，治理存在明确短板。

- 支持 [ev_403e96ec1c588461](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (primary-document): In August, the Company appointed Cameron Trenor, M.D., as Chief Medical Officer
- 支持 [ev_5e5893bf5451099a](https://www.sec.gov/Archives/edgar/data/1880438/000119312526452660/antx-ex99_1.htm) (sec-8k): said Eric Easom, Co-Founder, Chairman, President and CEO of AN2 Therapeutics
- 反证 [ev_e085c75baeae1724](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): The material weaknesses identified were as follows, and continue to exist as of December 31, 2025
- 反证 [ev_a71325a88d59f9ed](https://www.sec.gov/Archives/edgar/data/1880438/000119312526110693/antx-20251231.htm) (primary-document): the IT deficiencies, when aggregated, could impact maintaining effective segregation of duties
- 缺口：董事会独立性和构成详情
- 缺口：重大缺陷修复的具体时间表和进展
- 缺口：高管薪酬和激励结构
- 证伪条件：内部控制重大缺陷导致财务重述
- 证伪条件：关键高管（CEO/CFO）突然离职
- 证伪条件：SEC对内部控制缺陷发起调查

## ATEC · complete

审查记录：`state/serenity-reviews/ATEC-claudecli-a4cdee15a6a903dbae4c.json`

### supply_chain_map: unknown

证据中仅有一条 FDA 器械授权记录（产品名称）和一条 2018 年营收数据，均未描述上游原材料投入、生产节点或下游用户关系，无法绘制供应链图谱。

- 支持 [ev_507c6e886952fef8](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252842) (fda-ai-device-list): Device: SafeOp 3: Neural Informatix System. Final decision date: 01/11/2026.
- 缺口：上游关键原材料及供应商信息
- 缺口：生产制造节点描述
- 缺口：下游客户（医院、外科医生）采购关系
- 证伪条件：若有供应商公告或采购协议披露，可建立部分图谱

### chokepoint_evidence: unknown

FDA 授权记录仅证明产品已获清关，明确声明不能用于建立竞争护城河。证据中无任何供应集中度数据或替代壁垒描述。

- 缺口：全球同类产品供应商数量及市场份额
- 缺口：客户再资质认证周期或切换成本数据
- 缺口：技术专利或独占许可证据
- 证伪条件：若竞争对手拥有同等 FDA 清关的同类神经监测设备，则不构成瓶颈节点

### customer_dependency: unknown

证据包中无任何客户采购披露、设计胜出通知或合作协议，无法评估下游客户依赖关系。

- 缺口：医院或医疗系统客户名称及合同披露
- 缺口：客户集中度（前五大客户占比）
- 缺口：重复采购或订阅合同证据
- 证伪条件：若主要医院系统取消采购或转向竞品，可构成失败条件

### pure_play: partial

FDA 记录显示制造主体为 Alphatec Spine, Inc.，暗示脊柱外科为核心业务方向；但证据包中无分部营收数据，无法量化主题收入敞口比例。

- 支持 [ev_507c6e886952fef8](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252842) (fda-ai-device-list): Manufacturer: Alphatec Spine, Inc.
- 缺口：业务分部营收拆分（脊柱 vs. 其他）
- 缺口：非脊柱业务规模或剥离计划
- 证伪条件：若控股层面含有实质性非脊柱业务且收入占比显著，则降级为多元化控股公司

### multi_node_control: unknown

证据中仅有单一产品 FDA 授权记录，无法判断公司是否控制供应链中两个及以上相互关联的节点。

- 缺口：公司在原材料、组件、系统等多节点的控制证据
- 缺口：垂直整合并购或自建产能披露
- 证伪条件：若公司仅为最终器械组装商，上游完全外采，则无多节点控制

### earnings_validation: partial

证据包含 2018 年实际财务数据（营收约 2300 万美元/季度，净亏损 935 万美元），为真实报告数字，但距今已逾八年，远早于 2026 年 FDA AI 器械清关事件，无法验证当前 AI 器械论点的财务影响。

- 支持 [ev_2d049e022d5c61ac](https://data.sec.gov/api/xbrl/companyfacts/CIK0001350653.json) (sec-companyfacts): Revenue (Revenues): 23,002,000 for 2018-07-01 to 2018-09-30
- 支持 [ev_2d049e022d5c61ac](https://data.sec.gov/api/xbrl/companyfacts/CIK0001350653.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -9,355,000 for 2018-07-01 to 2018-09-30
- 反证 [ev_2d049e022d5c61ac](https://data.sec.gov/api/xbrl/companyfacts/CIK0001350653.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -16,520,000 for 2018-01-01 to 2018-09-30
- 缺口：2024–2026 年最新财务报告
- 缺口：AI 器械上市后的营收贡献或毛利率变化
- 缺口：2026 年现金余额及运营烧钱速度
- 证伪条件：若最新报告期营收持续下滑或现金不足以覆盖 12 个月运营，则论点难以验证

### counter_thesis: partial

可识别的反论风险包括：2018 年营收同比持平（-0.4%）、持续净亏损、仅单一产品 FDA 记录支撑论点；但证据不足以全面压力测试供需、地缘政治及估值维度，缺乏近期数据。

- 支持 [ev_2d049e022d5c61ac](https://data.sec.gov/api/xbrl/companyfacts/CIK0001350653.json) (sec-companyfacts): Same quarter a year earlier (2017-07-01 to 2017-09-30): 23,099,000, a change of -0.4%.
- 反证 [ev_507c6e886952fef8](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K252842) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：竞争对手具体产品及市场份额数据
- 缺口：近期（2024–2026）财务趋势以评估增长轨迹
- 缺口：供应链地缘政治敞口（原材料来源地）
- 缺口：估值倍数与行业同类比较
- 证伪条件：若主要竞争对手（如 Medtronic、NuVasive）推出同等 AI 神经监测系统并取得市场份额，则需降低定价权预期
- 证伪条件：若公司现金储备不足或再融资风险高，则是重要压力路径

### management_governance: unknown

证据包中无任何高管团队、董事会构成、薪酬结构或治理事项的披露，无法评估领导力连续性和公司治理质量。

- 缺口：CEO/CFO 任期及背景
- 缺口：董事会独立性及审计委员会信息
- 缺口：近期管理层变动或调查披露
- 证伪条件：若存在未解决的 SEC 调查、重大诉讼或关键高管离职，则降级为 pending

## ATRC · complete

审查记录：`state/serenity-reviews/ATRC-claudecli-3ff486379e02b2ad4238.json`

### supply_chain_map: partial

证据中可识别公司产品（房颤手术器械：夹钳、消融设备、冷冻探头等），但缺乏上游原材料供应商和下游具体客户/医院系统的详细信息。XBRL标签显示存在客户集中度披露，但实际内容未包含在证据包中。

- 支持 [ev_5e92a8e652da94e5](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): Isolator ® Synergy ™ clamp, EPi-Sense ® coagulation device, EnCompass ® clamp, AtriClip ® Flex·V ® device, and cryoSPHERE ® probes
- 支持 [ev_cdc10ce303f0023b](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): atrc:MedicalDevicesMember us-gaap:CustomerConcentrationRiskMember us-gaap:SalesRevenueNetMember
- 缺口：上游关键材料和组件供应商名称及集中度
- 缺口：下游客户（医院系统、经销商）的具体名称和依赖关系
- 缺口：地理收入分布的详细数据
- 证伪条件：发现公司产品可被廉价替代品轻松替换
- 证伪条件：上游供应完全大宗商品化，无任何供应链优势

### chokepoint_evidence: unknown

证据包中没有任何信息表明AtriCure在供应链中占据瓶颈位置。公司是一家房颤手术器械制造商，未见供应集中度、替代壁垒或AI相关瓶颈的证据。仅与AI医疗主题相关不构成瓶颈证据。

- 缺口：公司产品在特定治疗领域的市场份额数据
- 缺口：竞争对手数量和替代产品的可用性分析
- 缺口：专利或技术壁垒的具体描述
- 证伪条件：发现多家竞争对手提供相同功能的手术器械
- 证伪条件：该领域不存在实质性供应集中

### customer_dependency: unknown

XBRL标签显示公司在10-K中披露了客户集中度风险（SalesRevenueNetMember和AccountsReceivableMember），但证据包中未包含实际的客户名称、采用数据或合作关系详情。无法确认具体客户依赖情况。

- 支持 [ev_cdc10ce303f0023b](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): atrc:MedicalDevicesMember us-gaap:CustomerConcentrationRiskMember us-gaap:AccountsReceivableMember
- 缺口：主要客户名称及各自收入占比
- 缺口：临床采用数据或医院使用量
- 缺口：长期合同或采购协议详情
- 证伪条件：发现客户群高度分散，无单一客户超过10%收入
- 证伪条件：主要客户正在转向竞争产品

### pure_play: partial

商标列表显示公司所有产品均为房颤/心脏手术相关器械，暗示业务聚焦度较高。但证据包中缺少分部收入数据，无法量化AI医疗相关收入敞口。筛选标记为'Clinical data & software'，但实际证据显示公司是医疗器械公司。

- 支持 [ev_5e92a8e652da94e5](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): Isolator ® Synergy ™ clamp, EPi-Sense ® coagulation device, EnCompass ® clamp, AtriClip ® Flex·V ® device, and cryoSPHERE ® probes
- 缺口：按产品线或治疗领域的分部收入明细
- 缺口：AI或数字健康相关收入的具体占比
- 缺口：公司战略中AI/软件组件的角色说明
- 证伪条件：公司实际上大部分收入来自与AI医疗无关的传统手术器械
- 证伪条件：AI/软件仅为边缘业务，不构成纯正敞口

### multi_node_control: unknown

证据包中没有显示AtriCure控制供应链中两个或以上相连节点的信息。公司拥有多种产品，但这些均为终端手术器械，未见纵向整合（如同时控制关键组件制造和终端设备）的证据。

- 缺口：公司是否自主生产关键组件的信息
- 缺口：纵向整合或供应链控制的证据
- 缺口：内部制造vs外包的比例数据
- 证伪条件：公司所有关键组件均外采，不存在多节点控制

### earnings_validation: pass

XBRL数据提供了2026年Q3实际财务结果：收入1.545亿美元（同比+15%），净利润406.4万美元（已盈利），经营现金流YTD 4851.8万美元，现金1.87亿美元。公司已实现盈利并保持双位数增长，财务状况健康。研发投入3211.6万美元显示持续创新投资。

- 支持 [ev_5a7d1c01c88553f3](https://data.sec.gov/api/xbrl/companyfacts/CIK0001323885.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 154,450,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_5a7d1c01c88553f3](https://data.sec.gov/api/xbrl/companyfacts/CIK0001323885.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 134,269,000, a change of +15.0%
- 支持 [ev_5a7d1c01c88553f3](https://data.sec.gov/api/xbrl/companyfacts/CIK0001323885.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 4,064,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_5a7d1c01c88553f3](https://data.sec.gov/api/xbrl/companyfacts/CIK0001323885.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 187,031,000 for as of 2026-09-30
- 支持 [ev_5a7d1c01c88553f3](https://data.sec.gov/api/xbrl/companyfacts/CIK0001323885.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 48,518,000 for 2026-01-01 to 2026-09-30
- 证伪条件：后续季度收入增长大幅放缓或转为负增长
- 证伪条件：净利润重新转为亏损，表明盈利不可持续

### counter_thesis: partial

可从10-K结构中推断公司披露了风险因素，但证据包仅包含目录和前瞻性声明的免责条款，未包含实际风险内容。无法对供应、需求、替代、地缘政治和估值进行充分压力测试。已知公司市值约29亿美元、Q3收入1.545亿（年化约6亿），估值不低。

- 支持 [ev_a40cf370f1eced6d](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): ITEM 1A . RISK FACTORS 17 ITEM 1B. UNRESOLVED STAFF COMMENTS 33
- 反证 [ev_229910fe2233b919](https://www.sec.gov/Archives/edgar/data/1323885/000132388526000007/atrc-20251231.htm) (primary-document): actual results may differ materially from assumptions, estimates or expectations reflected or contained in the forward-looking statements
- 缺口：竞争对手产品和市场份额变化的具体分析
- 缺口：监管风险（FDA审批、报销政策变化）的详细评估
- 缺口：AI医疗主题与公司实际业务关联性的深入论证
- 缺口：估值合理性分析（P/S约5x基于年化收入）
- 证伪条件：竞争对手推出更优手术方案导致市场份额流失
- 证伪条件：FDA监管变化限制公司核心产品使用
- 证伪条件：医保报销政策收紧压缩终端需求
- 证伪条件：公司与AI医疗主题关联性实际极弱，估值溢价不可持续
- 证伪条件：大型医疗器械公司进入该细分市场

### management_governance: unknown

证据包中仅包含10-K封面信息（2026年2月12日流通股49,809,901股）和文件结构。治理详情引用了尚未包含在证据中的代理声明。未发现调查或继任问题，但也无正面治理证据。

- 缺口：CEO和高管团队的任期及背景信息
- 缺口：董事会独立性和构成
- 缺口：高管薪酬结构与业绩挂钩情况
- 缺口：近期高管变动或继任计划
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现正在进行的SEC调查或诉讼
- 证伪条件：关键高管近期离职且无明确继任者

## AVXL · complete

审查记录：`state/serenity-reviews/AVXL-claudecli-bd7720ad9d43867656f9.json`

### supply_chain_map: unknown

可以识别公司产品（blarcamesine用于CNS疾病：阿尔茨海默病、Rett综合征、脆性X综合征）以及上游许可方（Life Science Research Israel Ltd.），但缺乏具体的原料药供应商、CMO制造关系和下游支付方/分销渠道的披露。

- 支持 [ev_9515ba1a712386f4](https://www.sec.gov/Archives/edgar/data/1314052/000173112226001351/e8011_ex99-1.htm) (sec-8k): a clinical-stage biopharmaceutical company developing innovative treatments for central nervous system diseases with significant unmet medical needs
- 支持 [ev_e95d07b5b76891a8](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): We are party to an exclusive license agreement with Life Science Research Israel Ltd., with respect to certain in-licensed intellectual property related to our ANAVEX ® 3-71 product candidate
- 缺口：原料药（API）供应商身份
- 缺口：合同生产组织（CMO）关系
- 缺口：下游分销或支付方渠道细节
- 缺口：引用不存在或原文无法匹配
- 证伪条件：披露CMO或API供应商丢失或更换
- 证伪条件：监管机构因制造问题发出警告信

### chokepoint_evidence: unknown

AVXL是临床阶段药物开发公司，不存在供应链瓶颈或替代壁垒的证据。公司持有30项美国专利和Orphan Drug Designation，但这些是知识产权保护，不构成物理供应集中度意义上的chokepoint。

- 支持 [ev_088f14f1b2656245](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): We hold ownership or exclusive rights to thirty (30) U.S. patents, seventeen (17) pending U.S. patent applications
- 支持 [ev_9515ba1a712386f4](https://www.sec.gov/Archives/edgar/data/1314052/000173112226001351/e8011_ex99-1.htm) (sec-8k): Blarcamesine for the treatment of Fragile X syndrome has been granted Orphan Drug Designation by the FDA
- 缺口：供应集中度数据
- 缺口：替代药物的转换成本或壁垒证据
- 缺口：市场份额数据
- 证伪条件：竞争对手获得相同适应症的Orphan Drug Designation
- 证伪条件：blarcamesine专利被成功挑战

### customer_dependency: unknown

公司尚无商业化产品，无客户收入或采用证据。所有项目处于临床阶段，无法验证下游客户依赖关系。

- 缺口：商业化产品的客户或支付方
- 缺口：任何收入或采购协议
- 缺口：医疗机构或保险公司的采用意向
- 证伪条件：临床试验失败导致无法获得任何客户
- 证伪条件：FDA拒绝批准申请

### pure_play: partial

10-K披露公司为单一可报告分部，专注于CNS疾病药物开发，符合纯粹主题暴露。但由于无收入，无法用收入占比量化主题暴露度。

- 支持 [ev_debe6e5047301fb8](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): a public entity that has a single reportable segment to provide all the disclosures required by the amendments in ASU No. 2023-07
- 支持 [ev_9515ba1a712386f4](https://www.sec.gov/Archives/edgar/data/1314052/000173112226001351/e8011_ex99-1.htm) (sec-8k): a publicly traded clinical stage biopharmaceutical company engaged in the development of novel therapeutics for the treatment of central nervous system diseases
- 缺口：收入分部数据（尚无收入）
- 缺口：AI医疗相关性的具体证据
- 证伪条件：公司进入与CNS无关的多元化业务领域

### multi_node_control: unknown

无证据表明公司控制供应链中两个以上相连节点。公司拥有IP许可和临床开发能力，但缺乏制造、分销等节点控制的证据。

- 缺口：纵向整合证据（如自有生产设施）
- 缺口：多个供应链节点的控制证据
- 证伪条件：CMO或关键供应商拒绝续约导致公司失去开发能力

### earnings_validation: unknown

准备阶段公司，亏损属预期。10-K报告FY2025净亏损4,638万美元。smallCapContext显示现金1.183亿美元、月消耗230万美元、跑道51.5个月，远超12个月，可支撑下一个里程碑。但现金数据来自上下文而非可引用段落，仅有亏损数字可从证据中引用。

- 支持 [ev_48261ccfd90a4bb1](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): United States $ ( 44,500 ) $ ( 39,195 ) $ ( 41,198 )
- 缺口：可引用的现金余额和烧钱率段落
- 缺口：未来12个月资本需求的具体披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：现金低于12个月烧钱率且无融资计划
- 证伪条件：审计师对持续经营的疑虑

### counter_thesis: unknown

可识别多项风险：(1)临床试验失败风险——三个核心适应症均未有已公布的关键结果；(2)对单一化合物blarcamesine的高度依赖；(3)IP许可依赖Life Science Research Israel Ltd.可能终止；(4)Interim CEO表明领导层过渡未完成。但缺乏具体竞争对手夺取份额或试验失败的引用事实，无法完全通过。

- 支持 [ev_e95d07b5b76891a8](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): our licensors might conclude that we have materially breached our obligations under such license agreements and might therefore terminate the license agreements
- 支持 [ev_9515ba1a712386f4](https://www.sec.gov/Archives/edgar/data/1314052/000173112226001351/e8011_ex99-1.htm) (sec-8k): Terrie Kellmeyer, Ph.D., Interim Chief Executive Officer
- 支持 [ev_088f14f1b2656245](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): Competitors may claim that we are not entitled to an issued patent for a variety of legal reasons
- 缺口：具体竞争对手在相同适应症的进展
- 缺口：blarcamesine临床试验结果数据
- 缺口：估值分析（市值67M vs 现金118M的折价原因）
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Phase 3 Rett综合征或Alzheimer试验未达主要终点
- 证伪条件：FDA拒绝NDA/BLA申请
- 证伪条件：IP许可被终止
- 证伪条件：现金不足以完成关键试验

### management_governance: partial

内部控制有效，董事会有独立主席（Dr. Jiong Ma），审计委员会等治理结构齐全。但CEO为Interim（Terrie Kellmeyer），表明领导层继任尚未解决，这是一个治理待决事项，不能给予pass。

- 支持 [ev_cca2cdfe6a2e29fe](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): In our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of September 30, 2025
- 支持 [ev_7e1f58de669a7891](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): Our Board of Directors has appointed an independent Board Chair, Dr. Jiong Ma
- 支持 [ev_7e1f58de669a7891](https://www.sec.gov/Archives/edgar/data/1314052/000173112225001596/e7052_10-k.htm) (primary-document): The Company believes separation of the positions of Board Chair and Chief Executive Officer reinforces the independence of our Board
- 反证 [ev_9515ba1a712386f4](https://www.sec.gov/Archives/edgar/data/1314052/000173112226001351/e8011_ex99-1.htm) (sec-8k): said Terrie Kellmeyer, Ph.D., Interim Chief Executive Officer
- 缺口：正式CEO搜寻进展或时间表
- 缺口：前任CEO离职原因
- 证伪条件：Interim CEO长期未转正且无搜寻计划
- 证伪条件：审计师发现重大内控缺陷
- 证伪条件：董事会成员大规模辞职

## BDSX · complete

审查记录：`state/serenity-reviews/BDSX-claudecli-4eb44ee1051ffb96149f.json`

### supply_chain_map: partial

XBRL标签显示公司产品为诊断检测（DiagnosticTests）和开发服务（DevelopmentServices），下游客户包括Medicare和Daiichi Sankyo（浓度风险披露），上游有Bio-Rad和CellCarta许可、Oncimmune收入分成协议。但证据包中无叙述性文字描述完整供应链流（样本采集→检测试剂→实验室分析→报告），上游原材料和仪器供应商完全缺失。

- 支持 [ev_60486273a5c625d1](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): us-gaap:SalesRevenueNetMember srt:MinimumMember us-gaap:CustomerConcentrationRiskMember bdsx:MedicareMember 2025-01-01 2025-12-31
- 支持 [ev_169e9e1542c9851f](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): bdsx:RevenueShareAgreementMember bdsx:OncimmuneLimitedMember 2025-01-01 2025-12-31
- 支持 [ev_5f1412a04f9a6597](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): us-gaap:CustomerConcentrationRiskMember bdsx:DaiichiSankyoMember 2024-01-01 2024-12-31
- 缺口：上游试剂、仪器、样本采集耗材供应商的具体披露
- 缺口：供应链各节点的地理集中度和替代难度
- 缺口：10-K叙述性章节（Business Description）未被收录到证据包中
- 证伪条件：10-K叙述部分可能包含完整供应链描述，但当前证据仅含XBRL标签元数据

### chokepoint_evidence: unknown

Biodesix是一家肺癌诊断公司，证据包中无任何关于供应集中度、替代壁垒或在供应链中占据瓶颈地位的信息。诊断检测市场竞争者众多，公司市值仅约$100M，无法从现有证据推断任何chokepoint属性。AI相关性也未在证据中体现。

- 缺口：公司检测技术的独特性或专利壁垒证据
- 缺口：市场份额或竞争格局数据
- 缺口：客户转换成本或锁定机制的描述
- 证伪条件：发现公司拥有无法替代的独有生物标志物检测专利
- 证伪条件：发现公司是某关键AI诊断算法的唯一供应商

### customer_dependency: partial

XBRL浓度风险标签明确披露Medicare和Daiichi Sankyo为重要客户（AccountsReceivable和SalesRevenueNet的CustomerConcentrationRiskMember），表明真实的客户采用。但证据中无具体收入占比数字，也无法确认这些客户关系的深度和持续性。

- 支持 [ev_60486273a5c625d1](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): us-gaap:SalesRevenueNetMember srt:MinimumMember us-gaap:CustomerConcentrationRiskMember bdsx:MedicareMember 2025-01-01 2025-12-31
- 支持 [ev_5f1412a04f9a6597](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): srt:MinimumMember us-gaap:AccountsReceivableMember us-gaap:CustomerConcentrationRiskMember bdsx:DaiichiSankyoMember 2024-01-01 2024-12-31
- 支持 [ev_edd7781f68a6beb0](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): srt:MinimumMember us-gaap:AccountsReceivableMember us-gaap:CustomerConcentrationRiskMember bdsx:MedicareMember 2024-01-01 2024-12-31
- 缺口：Medicare和Daiichi Sankyo各自占收入的具体百分比
- 缺口：客户合同条款或长期锁定机制
- 缺口：除Medicare外的商业保险覆盖和报销情况
- 证伪条件：Medicare报销政策变更可能导致收入骤降
- 证伪条件：Daiichi Sankyo开发服务合同到期未续

### pure_play: partial

XBRL标签显示收入来自DiagnosticTests和DevelopmentServices两个分部，另有Bio-Rad许可、CellCarta许可和Oncimmune收入分成。公司聚焦于肺癌诊断领域，但缺少各分部收入占比的具体数字。从公司名称和分部结构推断，大部分收入应来自诊断检测，属于较纯粹的诊断主题敞口，但无法从当前证据精确量化。

- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Revenue (Revenues): 24,041,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_169e9e1542c9851f](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): bdsx:DevelopmentServicesMember 2024-01-01 2024-12-31
- 缺口：诊断检测收入与开发服务收入的具体拆分
- 缺口：许可收入在总收入中的占比
- 缺口：AI驱动诊断在总检测量中的比例
- 证伪条件：开发服务收入占比过高，说明公司更像CRO而非纯诊断公司

### multi_node_control: unknown

证据中无任何信息表明Biodesix控制供应链上下游两个以上相连节点。公司似乎主要在单一节点（诊断检测服务）运营。拥有多个许可协议（Bio-Rad、CellCarta）不等于垂直整合控制。

- 缺口：公司是否自有检测试剂生产能力
- 缺口：公司是否同时控制样本处理和算法开发环节
- 缺口：垂直整合程度的任何描述
- 证伪条件：发现公司同时控制生物标志物发现、检测试剂制造和临床检测服务

### earnings_validation: partial

SEC XBRL提供了2026年Q3实际财务数据：收入$24.0M（同比+10.4%），净亏损-$8.0M，现金$28.4M。公司仍在亏损，增长从年度+24.1%放缓至季度+10.4%。这些是真实财务结果，但增长放缓和持续亏损并不支持强投资论点。无法验证任何chokepoint或AI诊断论点。

- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Revenue (Revenues): 24,041,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-05
- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 21,768,000, a change of +10.4%
- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -8,032,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 28,409,000 for as of 2026-09-30
- 反证 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -18,933,000 for 2026-01-01 to 2026-09-30
- 缺口：毛利率和各产品线盈利能力
- 缺口：管理层对增长放缓的解释
- 缺口：通往盈利的具体路径和时间表
- 证伪条件：收入增速进一步下滑至个位数
- 证伪条件：现金消耗加速导致被迫稀释融资

### counter_thesis: partial

可识别多个重大风险：(1)增长从24%放缓至10%，趋势不利；(2)持续亏损，每季度烧钱约$6-7M；(3)现金仅$28.4M，约13.5个月跑道，虽financingRisk标记为false但已接近临界值；(4)高度依赖Medicare报销，政策变更风险大；(5)市值仅~$100M，流动性差；(6)无明确AI chokepoint属性，不符合Serenity选股框架。但证据包缺乏竞争格局和替代产品的具体信息，counter分析不够完整。

- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -8,032,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 28,409,000 for as of 2026-09-30
- 支持 [ev_60486273a5c625d1](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): us-gaap:SalesRevenueNetMember srt:MinimumMember us-gaap:CustomerConcentrationRiskMember bdsx:MedicareMember 2025-01-01 2025-12-31
- 反证 [ev_a0e620b57b37d610](https://data.sec.gov/api/xbrl/companyfacts/CIK0001439725.json) (sec-companyfacts): Revenue (Revenues): 24,041,000 for 2026-07-01 to 2026-09-30
- 缺口：竞争对手产品和市场份额数据
- 缺口：Medicare报销费率变化的具体影响分析
- 缺口：管道产品的商业化概率和时间表
- 证伪条件：Medicare大幅下调肺癌诊断检测报销费率
- 证伪条件：竞争对手推出更准确或更便宜的替代检测
- 证伪条件：现金耗尽前无法实现盈亏平衡，被迫大幅稀释融资
- 证伪条件：关键许可协议（Bio-Rad、CellCarta）到期或终止
- 证伪条件：Daiichi Sankyo开发服务合同不续约

### management_governance: unknown

证据包中XBRL标签提及ChiefExecutiveOfficerMember和ChiefFinancialOfficerMember，但无管理层姓名、任期、背景或治理结构的叙述性信息。无法评估领导层连续性、董事会独立性或任何治理问题。10-K叙述部分未被收录。

- 支持 [ev_c473ec67649b9002](https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm) (primary-document): http://fasb.org/srt/2025#ChiefExecutiveOfficerMember http://fasb.org/srt/2025#ChiefFinancialOfficerMember
- 缺口：CEO和CFO的姓名、任期和背景
- 缺口：董事会构成和独立性
- 缺口：任何公开调查、诉讼或治理争议
- 缺口：高管薪酬结构与股东利益的对齐程度
- 证伪条件：发现近期高管离职或继任空缺
- 证伪条件：发现未披露的关联交易或治理争议

## BFLY · complete

审查记录：`state/serenity-reviews/BFLY-claude-95abcbb8348dbfcb2b2c.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 6 条原文）。供应链上游依赖台积电（定制晶片，FSA协议）和Benchmark Electronics（唯一代工商，MSA协议），斯坦福大学持有独家技术许可；下游客户涵盖Butterfly Embedded合作伙伴（Midjourney已点名）、企业医院系统及分销商Cardinal Health 105。各期收入均呈增长（2024年+24.5%、2025年+19.0%、2026年前九月+38.8%，Q3软件服务+144.8%），包括与Midjourney的联合开发合作，整体与AI产品驱动收入及合作增长的论点方向一致；但原文未单独披露Compass AI的收入贡献，增长主要来自Embedded渠道而非医院系统部署。

- 支持 [ev_a9ab434b9e148755](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Foundry Service Agreement, dated as of March 31, 2019, by and between BFLY Operations, Inc. (formerly Butterfly Network, Inc.) and Taiwan Semiconductor Manufacturing Company Limited.
- 支持 [ev_2084f684be992991](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Manufacture and Supply Agreement, dated as of October 7, 2015, by and between BFLY Operations, Inc. (formerly Butterfly Network, Inc.) and Benchmark Electronics, Inc.
- 支持 [ev_c847baa17f393cdd](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): sive (Equity) Agreement, dated as of June 28, 2013, by and between BFLY Operations, Inc. (formerly Butterfly Network, Inc.) and the Board of Trustees of the Leland Stanford Junior University.
- 支持 [ev_92660dfac71b14db](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): we currently rely on TSMC to supply our custom components and on Benchmark to manufacture our finished products
- 支持 [ev_2ddf1f3b5d13912b](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We rely on a single contract manufacturer, Benchmark, to test, assemble, and supply our finished products.
- 支持 [ev_3eeaa544790b5ade](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): dated as of June 28, 2013, by and between BFLY Operations, Inc. (formerly Butterfly Network, Inc.) and the Board of Trustees of the Leland Stanford Junior University.
- 支持 [ev_bff9f8ac1c2ac597](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): our iQ3 probe, which launched in the US during the first quarter of 2024 and internationally during the third quarter of 2024, and our iQ3 Vet probe, which launched in the US and some international markets during the fourth quarter of 2025.
- 支持 [ev_ec2ebfc9da3317fa](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): portable, semiconductor-based ultrasound technology, intuitive software, services, and educational offerings that can make medical imaging mor
- 支持 [ev_d81fa379ae13c1e3](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): increases in licensing revenue from our Butterfly Embedded™ partnerships
- 支持 [ev_a1afbc4c32a6980d](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): The Company is an innovative digital health business transforming care through a unique combination of portable, semiconductor-based ultrasound technology, intuitive software, services, and educational offerings
- 支持 [ev_11a052f196f9195d](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): the higher selling price of our iQ3 probe, which launched in the US during the first quarter of 2024 and internationally during the third quarter of 2024
- 支持 [ev_087c797e8ca44f64](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): By business line: Core business $ 21,510 $ 20,488 $ 64,157 $ 60,791 Embedded 11,088 1,001 27,584 5,305
- 支持 [ev_eff0fcfdeec0c1a4](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): software and other services revenue generated from our various Embedded partnerships, including our co-development partnership with Midjourney, Inc.
- 支持 [ev_d05b2a4a9dfe2486](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Distribution Agreement, dated as of July 11, 2018, by and between BFLY Operations, Inc. (formerly Butterfly Network, Inc.) and Cardinal Health 105, Inc.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 6 条原文）。壁垒方面：公司自有约665件专利及商业秘密保护其超声芯片平台（company_controls），同时依赖斯坦福大学共同独家授权、Cardinal Health独家分销及第三方软件（均为company_depends）；文本未点名任何竞争者或替代品。节点方面：公司自主研发超声机器学习算法、软件平台及Ultrasound-on-Chip™芯片设计，并通过直销团队和Embedded授权自行完成销售与服务；制造端使用第三方晶圆代工、美国市场通过Cardinal Health分销、软件服务依赖第三方云托管。

- 支持 [ev_4ef0c9edb0c2ba28](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): we owned approximately 665 issued patents and pending patent applications in the United States and foreign jurisdictions, including the European Union and the United Kingdom
- 支持 [ev_46f3816b427a7fcf](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): we also rely on trademarks, trade secrets, technical know-how and continuing innovation to develop and maintain our competitive position
- 支持 [ev_ec45bf8c123d7897](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): powered by our proprietary semiconductor technology instead of piezoelectric crystals. Our Ultrasound-on-Chip™ makes ultrasound more accessible outside of large healthcare institutions
- 支持 [ev_bf4273e005f5660d](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): powered by our proprietary semiconductor technology instead of piezoelectric crystals
- 反证 [ev_aefe37be2fcda743](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Stanford granted us a co-exclusive, worldwide license to make
- 反证 [ev_10e512cd0d851754](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Cardinal Health acts as the distribution agent and authorized distributor of record of our products to our customers, including, but not limited to, wholesalers, specialty distributors, physicians, clinics, hospitals, pharmacies and other healthcare providers, in the United States
- 反证 [ev_1f7f876de0daa2c0](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We use software licensed from third parties in our products. Any errors or defects in third-party software or other third-party software failures could result in errors, defects, or cause our products to fail
- 反证 [ev_7f2112e9a0c9d12e](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We use software licensed from third parties in our products.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 6 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用（沿用上次核实、仍在当前文件中的 5 条原文）。BFLY 披露了超过 100 个国家的实际使用量、2026 年前三季度产品收入 4600 万美元及 Embedded 收入 2758 万美元（Midjourney 是明确点名的付费合作方），剩余履约义务 8420 万美元显示有锁定合同；同时存在显著的客户集中度风险，2026 年 Q3 有两名客户分别超总收入和应收账款 10%，且相关协议含终止条款。

- 支持 [ev_a578199c669777a1](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Butterfly is being used in over 100 countries
- 支持 [ev_0009328af01aa3a8](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Units fulfilled increased by 264 units, or 5.4%, for the three months ended September 30, 2026 compared to the three months ended September 30, 2025
- 支持 [ev_b6a2ea54ee9c814a](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Product Point-in-time $ 15,627 $ 14,556 $ 46,001 $ 45,341
- 支持 [ev_d6f20964a26d1029](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Embedded 11,088 1,001 27,584 5,305
- 支持 [ev_eff0fcfdeec0c1a4](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): software and other services revenue generated from our various Embedded partnerships, including our co-development partnership with Midjourney, Inc.
- 支持 [ev_15b131c45f3b51ce](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): the Company had $ 84.2 million and $ 99.6 million, respectively, of remaining performance obligations
- 支持 [ev_3e8b0569e7537a21](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Units fulfilled increased by 264 units, or 5.4%, for the three months ended September 30, 2026 compared to the three months ended September 30, 2025. This increase was largely driven by higher probe sales volume in the U.S. through direct sales to health systems
- 支持 [ev_8046b7b39ef8c7ce](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Total revenue $ 32,598 $ 21,489 $ 91,741 $ 66,096
- 支持 [ev_40705b5576f4b69c](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): For the years ended December 31, 2025, 2024, and 2023, one customer, no customers, and no customers accounted for more than 10 % of the Company’s total revenue, respectively.
- 支持 [ev_95435b934f4750d3](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): For the three months ended September 30, 2026, two customers each accounted for more than 10% of our total revenue.
- 支持 [ev_dcc758279d87d22a](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): collaborations with non-governmental organizations (“NGOs”) like the Gates Foundation to deliver our technology
- 支持 [ev_ad6945777fdd70e6](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): through our distribution partnerships and e-commerce platform, our commercial footprint extends to approximately 40 countries
- 支持 [ev_eff0fcfdeec0c1a4](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): software and other services revenue generated from our various Embedded partnerships, including our co-development partnership with Midjourney, Inc.

### pure_play: pass

公司仅有一个可报告业务板块，全部营收来自超声波成像设备（产品约65%）和软件及其他服务（约35%），无多元化业务分散主题敞口。

- 支持 [ev_42e7854565e392ea](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): one reportable segment, which includes all activities related to the development, manufacture, and sale of the Company's products
- 支持 [ev_c7d35c932ccea1f3](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Product $ 63,443 65.0 % $ 54,200 66.1 % $ 40,036 60.8 %
- 证伪条件：证据显示公司存在与超声波业务无关的重要收入来源

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 6 条原文）。壁垒方面：公司自有约665件专利及商业秘密保护其超声芯片平台（company_controls），同时依赖斯坦福大学共同独家授权、Cardinal Health独家分销及第三方软件（均为company_depends）；文本未点名任何竞争者或替代品。节点方面：公司自主研发超声机器学习算法、软件平台及Ultrasound-on-Chip™芯片设计，并通过直销团队和Embedded授权自行完成销售与服务；制造端使用第三方晶圆代工、美国市场通过Cardinal Health分销、软件服务依赖第三方云托管。

- 支持 [ev_a773f59b450904f0](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): machine learning for ultrasound applications
- 支持 [ev_144f07819ccb98cc](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): our software is intended to make the product easy to use, fully integrated with the clinical workflow, and accessible on a user’s smartphone, tablet, and almost any hospital computer system connected to the Internet
- 支持 [ev_7e20c4ccb07561be](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We have developed a portfolio of issued patents and pending patent applications directed to commercial products and technologies for potential development
- 支持 [ev_b3fcd57fbdfa0d5c](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We market and sell the Butterfly system, which includes probes, related accessories, and software subscriptions, to healthcare systems, physicians, and healthcare providers through a direct sales force, distributors, and our eCommerce channel
- 支持 [ev_261e6dc46be0095f](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): We also license our proprietary Ultrasound-on-Chip™ semiconductor platform for co-development of novel technologies in non-competitive markets through our Embedded program
- 支持 [ev_0ccbb7c8aca7d370](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Our software and other services revenue consists of revenue from the sale of SaaS subscriptions, extended warranties, services related to our Embedded partnerships, implementation and integration services
- 支持 [ev_52dfdf89dcbeee52](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): The patents owned and in-licensed by us are generally directed to the architecture of our ultrasonic imaging devices, our microfabricated ultrasonic transducers and machine learning for ultrasound applications.
- 支持 [ev_3aec985e96b7edab](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We market and sell the Butterfly system, which includes probes, related accessories, and software subscriptions, to healthcare systems, physicians, and healthcare providers through a direct sales force, distributors, and our eCommerce channel.
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 6 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链上游依赖台积电（定制晶片，FSA协议）和Benchmark Electronics（唯一代工商，MSA协议），斯坦福大学持有独家技术许可；下游客户涵盖Butterfly Embedded合作伙伴（Midjourney已点名）、企业医院系统及分销商Cardinal Health 105。各期收入均呈增长（2024年+24.5%、2025年+19.0%、2026年前九月+38.8%，Q3软件服务+144.8%），包括与Midjourney的联合开发合作，整体与AI产品驱动收入及合作增长的论点方向一致；但原文未单独披露Compass AI的收入贡献，增长主要来自Embedded渠道而非医院系统部署。

- 支持 [ev_baa49487686fe14e](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Product revenue increased by $9.2 million, or 17.1%, for the year ended December 31, 2025 compared to the year ended December 31, 2024. This increase was primarily driven by both our increased sales volume and the impact of the higher selling price of our iQ3 probe
- 支持 [ev_e15f4a666426ab86](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Software and other services revenue increased by $6.3 million, or 22.7%, for the year ended December 31, 2025 compared to the year ended December 31, 2024. This increase was primarily driven by increases in licensing revenue from our Butterfly Embedded™ partnerships.
- 支持 [ev_cd4017781780588a](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Product revenue increased by $14.2 million, or 35.4%, for the year ended December 31, 2024 compared to the year ended December 31, 2023. This increase was primarily driven by higher product revenue across nearly all sales channels, from both volume and the impact of our iQ3 probe’s higher selling price.
- 支持 [ev_24be703274bbfb6c](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): Enterprise as a percentage of software revenue increased by approximately 5 percentage points year-over-year.
- 支持 [ev_be7e8f4b505b6a07](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Software and other services revenue increased by $10.0 million, or 144.8%, for the three months ended September 30, 2026 compared to the three months ended September 30, 2025. This increase was primarily driven by software and other services revenue generated from our various Embedded partnerships, including our co-development partnership with Midjourney, Inc.
- 支持 [ev_fdc9dff82cd5bffd](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Product revenue increased by $1.1 million, or 7.4%, for the three months ended September 30, 2026 compared to the three months ended September 30, 2025. This increase was primarily driven by the increase in probe sales volume across multiple sales channels.
- 支持 [ev_8eab1a36b31b8d17](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Core business $ 21,510 $ 20,488 $ 64,157 $ 60,791 Embedded 11,088 1,001 27,584 5,305 Total revenue $ 32,598 $ 21,489 $ 91,741 $ 66,096
- 支持 [ev_89667f55a1c26273](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Software and other services revenue increased by $25.0 million, or 120.4%, for the nine months ended September 30, 2026 compared to the nine months ended September 30, 2025. This increase was primarily driven by increases in software and other services revenue generated by our various Embedded partnerships, including our co-development partnership with Midjourney, Inc.
- 支持 [ev_e80d7ac1d3f25cbf](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Product revenue increased by $0.7 million, or 1.5%, for the nine months ended September 30, 2026 compared to the nine months ended September 30, 2025.

### counter_thesis: partial

按 Serenity 规则：以下方面尚未检验：valuation。供应链反案例已审查：单一供应商加无长期合同加2025年1760万美元库存减值是可量化供应风险；需求侧已审查：硬件出货增长仅5.4%，软件占比提升由非医疗Embedded合作驱动，医疗本业需求扩张证据薄弱。

- 反证 [ev_5720de74d64f2110](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): We rely on limited or sole suppliers for certain materials and components
- 反证 [ev_bdfe54b38b88fe0b](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): we do not have long-term contracts with some of these suppliers
- 反证 [ev_61e31bb79e895b95](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): we typically carry significant inventory of critical components
- 反证 [ev_93222b5dfb323a77](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): net realizable value inventory adjustments and excess and obsolete inventory charges were $ 17.6 million, not significant, and $ 21.1 million, respectively
- 反证 [ev_3b218d043bf2cbb2](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): $ 9.6 million related to prepaid inventory that the Company will receive in the future, resulting in a write-down of the
- 反证 [ev_d1a51a6ec36572ce](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Units fulfilled increased by 264 units, or 5.4%, for the three months ended September 30, 2026
- 反证 [ev_b90b22783ba5b5a8](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Software and other services mix increased by 19.8 percentage points, to 52.1%, for the three months ended September 30, 2026 compared to the three months ended September 30, 2025. This increase was primarily driven by software and other services revenue generated from our various Embedded partnerships
- 反证 [ev_51ee0f0ce43bcd43](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): co-development partnership with Midjourney, Inc.
- 反证 [ev_52f49bd71f9251c5](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Services related to our Embedded partnerships include out-licensing arrangements and related research and development services.
- 反证 [ev_6f66b41ad57a17d8](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): Butterfly developed ultrasound devices that can perform whole-body imaging in a single handheld probe because they are powered by our proprietary semiconductor technology instead of piezoelectric crystals.
- 反证 [ev_4baa723d5bec6740](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): country:US 2026-07-01 2026-09-30 0001804176 country:US 2025-07-01 2025-09-30
- 反证 [ev_39e0e5487b0131b4](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): higher probe sales volume in the U.S. through direct sales to health systems, sales to our distribution partners, and sales through our eCommerce channel
- 缺口：按 Serenity 规则：以下方面尚未检验：valuation
- 证伪条件：核心业务出货量连续两个或以上季度同比下滑（需求萎缩）
- 证伪条件：Embedded合作方（如Midjourney）不续约或提前终止，导致软件收入占比骤降
- 证伪条件：关键零部件单一供应商发生断供且公司现有备货库存不足以覆盖替换周期
- 证伪条件：库存减值在2026年再度大幅出现（超过2025年的1760万美元）
- 证伪条件：竞争对手推出价格更低或功能相当的半导体超声芯片产品，侵蚀BFLY定价权
- 证伪条件：美国以外市场因监管或出口管制导致国际收入实质性萎缩

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO Joseph DeVivo 和 CFO John Doherty 均已在代理材料（2026-04-01）及最新 10-Q 签署页（2026-10-29）中具名确认在职，无未决调查或继任空缺；前 CFO Getz 于 2025 年 8 月离任，Doherty 于 2025 年 12 月接任，交接完成。主要治理风险为 Rothberg 通过 B 类股持有多数投票权（双层股权，2028 年转换），以及 CEO 兼任董事长。

- 支持 [ev_c79acff47009aafb](https://www.sec.gov/Archives/edgar/data/1804176/000114036126017118/ny20068165x1_def14a.htm) (primary-document): Joseph DeVivo 59 President, Chief Executive Officer and Chairperson of the Board of Directors John Doherty 61 Chief Financial Officer
- 支持 [ev_593eaa2e99c8ed8a](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000040/bfly-20260930.htm) (primary-document): John Doherty Executive Vice President, Chief Financial Officer
- 支持 [ev_360a5d0ba27a6e7a](https://www.sec.gov/Archives/edgar/data/1804176/000180417626000009/bfly-20251231.htm) (primary-document): our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were effective as of December 31, 2025
- 支持 [ev_b86ebd586086f2f4](https://www.sec.gov/Archives/edgar/data/1804176/000114036126017118/ny20068165x1_def14a.htm) (primary-document): Heather Getz resigned from her role as our Chief Financial & Operations Officer on August 1, 2025 and ceased to be an employee of the Company on August 15, 2025.
- 支持 [ev_c2fd002660692b65](https://www.sec.gov/Archives/edgar/data/1804176/000114036126017118/ny20068165x1_def14a.htm) (primary-document): He has served as our Chief Financial Officer since December 2025.

## BIO · complete

审查记录：`state/serenity-reviews/BIO-claudecli-58cf7480dd1e31dae837.json`

### supply_chain_map: unknown

证据包中唯一的一手资料（SEC XBRL）仅包含财务数字，未披露Bio-Rad的上游原材料投入、具体产品线或下游客户关系。所有新闻条目均涉及其他公司（Promise Bio、Network Bio等），与Bio-Rad Laboratories无关，无法用于供应链图谱建立。

- 缺口：上游原材料/试剂供应商名称及集中度
- 缺口：具体产品线（如数字PCR、流式细胞仪、免疫检测）的描述
- 缺口：下游客户类型（学术、临床、制药）及关系
- 证伪条件：若证据显示Bio-Rad的核心产品已被竞争对手替代或客户转移，则供应链地位削弱

### chokepoint_evidence: unknown

证据包中无任何段落描述Bio-Rad在某一供应节点的市场集中度、替代壁垒或独家技术优势。FDA AI设备记录仅证明2005年有一款产品获清关，不构成卡点证据。新闻条目均为其他公司。

- 缺口：全球市场份额数据（特别是数字PCR或ddPCR细分市场）
- 缺口：客户再认证周期或转换成本的具体披露
- 缺口：与Bio-Rad竞争的全球供应商数量
- 证伪条件：若证据显示Thermo Fisher或其他竞争对手在Bio-Rad的核心产品线上正在夺取份额，则卡点不成立

### customer_dependency: unknown

证据包中无任何段落提及Bio-Rad的具体客户名称、采购合同或设计胜出情况。SEC XBRL仅报告汇总营收数字，不含客户层面披露。

- 缺口：大客户集中度披露（如前五大客户占比）
- 缺口：与制药/超大规模数据中心客户的合作协议
- 缺口：重复采购或订阅收入的证据
- 证伪条件：若10-K/10-Q显示某主要客户流失或采购量下滑，则客户依赖度下降

### pure_play: unknown

证据包中无业务分部数据。Bio-Rad历史上有生命科学和临床诊断两个分部，但当前证据中无分部营收拆分，无法评估主题集中度。

- 缺口：分部营收拆分（生命科学 vs. 临床诊断）
- 缺口：AI或数字生物学相关产品的收入占比
- 缺口：战略多元化与主题专注度的管理层表述
- 证伪条件：若分部数据显示主题相关收入占比低于50%，则纯粹性不足

### multi_node_control: unknown

证据包中无关于Bio-Rad控制多个相互连接供应链节点的具体描述。SEC XBRL财务数据不涉及垂直整合情况。

- 缺口：纵向整合描述（如从原料到仪器/试剂的控制）
- 缺口：Bio-Rad自研vs.外采关键组件的披露
- 缺口：收购历史及整合节点的说明
- 证伪条件：若证据显示Bio-Rad主要依赖外部供应商而非控制节点，则多节点控制不成立

### earnings_validation: partial

SEC XBRL提供了2026年Q3实际已审财务数据：单季营收6.564亿美元，同比增长仅0.5%，净利润4.586亿美元（可能含Sartorius股权非经营收益），年初至今经营现金流3.032亿美元，现金4.653亿美元。有真实日期的财务结果，但营收增速几近停滞，且无论文中定义的投资论点，无法判断财务是否印证卡点叙事。

- 支持 [ev_458979a3628b9247](https://data.sec.gov/api/xbrl/companyfacts/CIK0000012208.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 656,400,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_458979a3628b9247](https://data.sec.gov/api/xbrl/companyfacts/CIK0000012208.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 653,000,000, a change of +0.5%
- 支持 [ev_458979a3628b9247](https://data.sec.gov/api/xbrl/companyfacts/CIK0000012208.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 303,200,000 for 2026-01-01 to 2026-09-30
- 反证 [ev_458979a3628b9247](https://data.sec.gov/api/xbrl/companyfacts/CIK0000012208.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 653,000,000, a change of +0.5%
- 缺口：分部营收增速拆分（哪个业务线在驱动或拖累增长）
- 缺口：毛利率趋势及产品定价能力的披露
- 缺口：与投资论点直接挂钩的前瞻指引
- 证伪条件：若连续多季营收同比下滑并伴随毛利率压缩，则论点失去财务支撑

### counter_thesis: unknown

证据包中无对Bio-Rad竞争格局、替代威胁、地缘政治风险或估值的系统性检验。所有新闻条目均涉及其他公司，不构成Bio-Rad的反论点素材。营收同比增速仅0.5%是一个值得关注的信号，但不足以单独构成有引用的反论点。市值约94亿美元远超aleabit框架4亿-50亿美元的甜蜜区间，机构已充分覆盖。

- 反证 [ev_458979a3628b9247](https://data.sec.gov/api/xbrl/companyfacts/CIK0000012208.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 653,000,000, a change of +0.5%
- 缺口：Thermo Fisher/Danaher竞争压力的具体量化披露
- 缺口：中国市场风险或出口管制对Bio-Rad的具体影响
- 缺口：估值倍数与同行对比分析
- 缺口：管理层对市场份额变化的表述
- 证伪条件：若竞争对手在数字PCR或流式细胞仪细分市场发布赢得Bio-Rad客户的具体合同，则需降级论点
- 证伪条件：若中国营收（历史上占比较高）出现披露的下滑，则地缘政治风险实质化

### management_governance: unknown

证据包中无关于Bio-Rad领导层构成、治理结构、高管变动或调查的任何披露。SEC XBRL数据不含管理层信息。

- 缺口：CEO/CFO任期及继任计划
- 缺口：董事会独立性和薪酬结构
- 缺口：是否存在未决监管调查或股东诉讼
- 证伪条件：若SEC或DOJ披露针对Bio-Rad管理层的调查，则治理评级须降为pending/partial

## BRKR · complete

审查记录：`state/serenity-reviews/BRKR-claude-3aa6a2ebd50d62409529.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。文件勾勒出 Bruker 的供应链地图：上游依赖有限供应商提供探测器、电源及铜、铌钛等原材料，以及合同制造商；下游客户覆盖医院/临床、工业/半导体、学术/政府、制药/生物技术四类市场。各期整体收入均温和增长（FY2025 +2.1%、2026 年前三季度 +3.1%），方向与"AI 产品带动增长"论点一致；但文件中未出现专属于论点所述 FAIR 数据 AI 软件产品的收入或客户拆分数据，无法直接证实该产品的采用是增长来源。

- 支持 [ev_b8ade76732f83f2c](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): BSI CALID purchases detectors and power supplies from sole or limited source suppliers
- 支持 [ev_805e066804d7800d](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): our superconducting magnets or our electronics are partially dependent on cooperation from larger manufacturers like Electronic Manufacturing Services or High Temperature Superconductors suppliers
- 支持 [ev_9766c871a76af6eb](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Bruker manufactures innovative scientific instruments and diagnostic solutions
- 支持 [ev_8b1d17973f20a787](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Many of our contracts include multiple performance obligations, such as systems, installation, accessories, parts, and services
- 支持 [ev_83912c0e933d07b3](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): higher demand in the industrial and semiconductor markets
- 支持 [ev_738b297214d4690d](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): higher demand from the pharmaceutical and biotechnology market and the hospital and clinical market

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒。卡脖子屏障方面，公司自有和许可专利组合及商业秘密构成对市场的保护（company_controls）；但公司在供应端严重依赖少数独家供应商（BSI CALID 的探测器和电源）、大型合同制造商（超导磁体和电子器件）、液氦及铜/铌钛等原材料，均属 company_depends，支持的是反证方向，不能通过卡脖子门槛。多环节控制方面，BSI BIOS、BSI BMID、BSI NANO 三个分部均自行承担设计、制造和销售环节，BSI BIOS 还自行提供软件解决方案；但部分制造外包给合同制造商、部分产品通过第三方经销商销售，制造和销售节点存在外部依赖。

- 支持 [ev_d283e2aee247499f](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): We believe our owned and licensed patent portfolio provides us with a competitive advantage. This portfolio permits us to maintain access to a number of key technologies.
- 支持 [ev_3fe93bc5f6a9846f](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): We also rely upon trade secrets, know-how, trademarks, copyright protection, and licensing to develop and maintain our competitive position.
- 反证 [ev_b5cac9d3a1ffcfd0](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): BSI CALID purchases detectors and power supplies from sole or limited source suppliers.
- 反证 [ev_805e066804d7800d](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): our superconducting magnets or our electronics are partially dependent on cooperation from larger manufacturers like Electronic Manufacturing Services or High Temperature Superconductors suppliers
- 反证 [ev_381ed1212b69ae68](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): rely on the availability of copper, and other metallic raw materials as well as niobium titanium for the production of traditional low-temperature superconducting magnets
- 反证 [ev_8719e5f62029a927](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): we and our customers rely on liquid helium. Helium is subject to price and availability volatility, and shortages of liquid helium associated with federal price controls or depleted natural reserves could drive increases in helium pricing
- 反证 [ev_de716650c88791f0](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): We may rely on one or a few key distributors for a product or market, and the loss of these distributors could reduce our revenue and net earnings.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。文件披露了大量已确认的客户付费采购证据：2025 年全年产品收入 27.664 亿美元、2026 年前三季度总收入 25.359 亿美元，以及截至 2026 年 9 月 30 日高达 27.762 亿美元的剩余履约义务（来自客户不可撤销订单）和多年试剂协议的承诺最低购买量；文件中未出现合作公告类条目。

- 支持 [ev_f29e6acf8fd0514c](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): The Company’s consolidated product revenue for the year ended December 31, 2025 was $2,766.4 million
- 支持 [ev_52750b79d641adcf](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Total revenue $ 874.0 $ 860.5 $ 2,535.9 $ 2,459.3
- 支持 [ev_5a2a9523e6b31f5b](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Remaining performance obligations (b) $ 2,776.2 $ 2,569.4
- 支持 [ev_30d36beddc97ae94](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Approximately $ 362.5 million of the contract liability balance on December 31, 2025, was recognized as revenue during the nine months ended September 30, 2026.
- 支持 [ev_015983668212b6c6](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Revenues from instrument rental and reagent agreements provide customers with the right to use the Company’s instruments upon entering into multi-year agreements to purchase annual minimum amounts of reagents.

### pure_play: partial

公司设有四个独立业务段（BioSpin、CALID、NANO、BEST），均属科学仪器领域，尚不构成跨行业多元化，但并非针对任何AI/光子学/超导等单一主题的纯粹敞口。各段收入规模相近，主题集中度有限。

- 支持 [ev_fb78b89e03830763](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): BSI BioSpin $ 878.8 $ 905.7 $ (26.9 ) (3.0 )%
- 支持 [ev_f0e62c38d22a94a8](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Total revenue 3,436.5 3,366.4 70.1 2.1 %
- 反证 [ev_37b6428450c6b47b](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): NANO 1,084.3 1,098.3 (14.0 ) (1.3 )% BEST 270.9 283.0 (12.1 ) (4.3 )%
- 缺口：明确的投资主题定义
- 缺口：与AI/超导/光子学等主题直接相关的收入占比
- 证伪条件：任何单一主题业务收入占比超过70%的披露

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（model_software、design、manufacturing、sales）。卡脖子屏障方面，公司自有和许可专利组合及商业秘密构成对市场的保护（company_controls）；但公司在供应端严重依赖少数独家供应商（BSI CALID 的探测器和电源）、大型合同制造商（超导磁体和电子器件）、液氦及铜/铌钛等原材料，均属 company_depends，支持的是反证方向，不能通过卡脖子门槛。多环节控制方面，BSI BIOS、BSI BMID、BSI NANO 三个分部均自行承担设计、制造和销售环节，BSI BIOS 还自行提供软件解决方案；但部分制造外包给合同制造商、部分产品通过第三方经销商销售，制造和销售节点存在外部依赖。

- 支持 [ev_e63815001c385917](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BIOS designs, manufactures, and distributes life science and analytical instrumentation based on magnetic resonance, mass spectrometry, molecular spectroscopy, and preclinical imaging technologies.
- 支持 [ev_e63815001c385917](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BIOS designs, manufactures, and distributes life science and analytical instrumentation based on magnetic resonance, mass spectrometry, molecular spectroscopy, and preclinical imaging technologies.
- 支持 [ev_e63815001c385917](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BIOS designs, manufactures, and distributes life science and analytical instrumentation based on magnetic resonance, mass spectrometry, molecular spectroscopy, and preclinical imaging technologies.
- 支持 [ev_f8c735c89b72d27c](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BIOS provides laboratory automation and scientific software solutions that support research, development, and quality control workflows across life science, pharmaceutical, biotechnology, clinical, industrial, and other analytical applications.
- 支持 [ev_2e50eae30e5ecce1](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BMID develops, manufactures, and distributes innovative solutions for microbial identification, molecular diagnostics, and biomedical laboratory applications.
- 支持 [ev_2e50eae30e5ecce1](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BMID develops, manufactures, and distributes innovative solutions for microbial identification, molecular diagnostics, and biomedical laboratory applications.
- 支持 [ev_2e50eae30e5ecce1](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI BMID develops, manufactures, and distributes innovative solutions for microbial identification, molecular diagnostics, and biomedical laboratory applications.
- 支持 [ev_30d70d222ced37a0](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI NANO designs, manufactures, and distributes advanced X-ray instruments, atomic force microscopy instrume
- 支持 [ev_30d70d222ced37a0](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI NANO designs, manufactures, and distributes advanced X-ray instruments, atomic force microscopy instrume
- 支持 [ev_30d70d222ced37a0](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI NANO designs, manufactures, and distributes advanced X-ray instruments, atomic force microscopy instrume

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。文件勾勒出 Bruker 的供应链地图：上游依赖有限供应商提供探测器、电源及铜、铌钛等原材料，以及合同制造商；下游客户覆盖医院/临床、工业/半导体、学术/政府、制药/生物技术四类市场。各期整体收入均温和增长（FY2025 +2.1%、2026 年前三季度 +3.1%），方向与"AI 产品带动增长"论点一致；但文件中未出现专属于论点所述 FAIR 数据 AI 软件产品的收入或客户拆分数据，无法直接证实该产品的采用是增长来源。

- 支持 [ev_f0e62c38d22a94a8](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Total revenue 3,436.5 3,366.4 70.1 2.1 %
- 支持 [ev_d6b5b0aa267cc18a](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Service and other revenue 670.1 607.2 62.9 10.4 %
- 支持 [ev_71f90f308c2e94a5](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Total revenue $ 874.0 $ 860.5 $ 13.5 1.6 % $ 2,535.9 $ 2,459.3 $ 76.6 3.1 %

### counter_thesis: partial

按 Serenity 规则：以下方面尚未检验：valuation。原文对四个维度均有实质性反方论据：供应端有稀缺原材料和潜在单一供应商风险，需求端学术/政府市场已出现实际收入下滑，替代端竞争对手拥有更多资源且存在全新技术路线颠覆可能，地缘政治端74%境外营收叠加美中贸易高度不确定性且关税已实际增加成本——反方案例已审查，风险并未消失。

- 反证 [ev_1a1a29153f5dc5a5](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Because of the scarcity of some components and raw material, we may be unable to obtain an adequate supply of components
- 反证 [ev_672721b654037ffb](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): we rely on the availability of copper, and other metallic raw materials as well as niobium titanium for the production of traditional low-temperature superconducting magnets
- 反证 [ev_9b0276350d66dde9](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): consolidation among our suppliers could result in other sole source suppliers for us in the future
- 反证 [ev_4b779ef199f907f7](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): the worldwide shortage of semiconductor chips, components, and raw materials, such as copper
- 反证 [ev_97f1c48e34b50714](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): lower revenue from the academic and government research market, primarily in the United States and China
- 反证 [ev_d5217adae8a4b4a8](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): government’s stimulus spending continues to be delayed or recurs, our sales into China may continue to be negatively affected
- 反证 [ev_adc8517a5ba334f3](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): could reduce the purchasing power of our customers by increasing costs in their operations, which in turn may lead to decreased demand for our products or services
- 反证 [ev_c3ba438fb46f67b2](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): BSI NANO (151.0 ) (57.4 )% (72.2 ) (27.1 )% (193.7 ) (25.1 )% (92.6 ) (11.9 )%
- 反证 [ev_89252f0aa4c18764](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): These tariff measures and the related uncertainty in global trade markets have contributed to lower‑than‑anticipated bookings, revenues, and profitability
- 反证 [ev_755f29400cd7fd9d](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Our technologies and products may be rendered obsolete or uneconomical by technological advances or by entirely different approaches developed by one or more of our competitors
- 反证 [ev_fa755e213a655da7](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): some of our competitors have substantially greater financial, technical, and marketing resources than we do
- 反证 [ev_8fe43effea96fec6](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Our competitors may succeed in developing and offering products that could render our products or those of our strategic partners obsolete or noncompetitive
- 反证 [ev_fc5e29f41e3e1c1f](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): We also compete with companies that provide analytical, or automation tools based on technologies other than those we offer
- 反证 [ev_2f1e5c1ac6e54c5a](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Our revenue from non-U.S. operations represented approximately 74% and 72%, of our total consolidated revenue for fiscal 2025 and 2024
- 反证 [ev_39a1776778d32d8d](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): we are subject to significant risks associated with the trading relationship between the U.S. and China, which is currently characterized by significant uncertainty
- 反证 [ev_437c1a5f9675f788](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): the war between Russia and Ukraine, uncertainties regarding international trade policies, including the potential for a trade war, and other geopolitical tensions
- 反证 [ev_d827ec3b1cdd6b9b](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): our results of operations were adversely impacted by an increase in cost of goods sold as a result of increased tariffs
- 缺口：按 Serenity 规则：以下方面尚未检验：valuation
- 证伪条件：学术和政府研究预算连续两个财年恢复增长，且增速超过工业/临床细分市场的抵消效果
- 证伪条件：中国政府刺激资金实际到位，Bruker 中国区收入（当前约14%）重返正增长
- 证伪条件：竞争对手推出可替代 NMR 或质谱核心功能的新技术，并在同行评审文献中被验证为可比解析精度
- 证伪条件：铌钛或铜出现多季度持续性短缺，导致公司超导磁体生产停线或交货期大幅延误
- 证伪条件：美中贸易管制升级至直接限制 Bruker 向中国出口关键仪器，导致中国收入单年下降超过30%
- 证伪条件：供应商整合后 Bruker 确认出现新的单一来源零部件，并在季报中披露供应中断事件

### management_governance: partial

CEO与CFO于2025年12月31日确认披露控制有效，PwC提供无保留意见审计。已披露专利诉讼和解（AbCellera及10x合计约1.04亿美元），无未决重大调查。但商誉减值（9650万美元）提示预测失准，2026年前三季度资产减值3.685亿美元规模较大，治理健全度存疑。证据中无董事会构成、独立性、高管薪酬或继任计划信息。

- 支持 [ev_b15b397732e81b9e](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were effective at a reasonable assurance level as of December 31, 2025
- 支持 [ev_c56b0352c4e17457](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): management concluded that our internal control over financial reporting was effective as of December 31, 2025
- 反证 [ev_fae0cea4868ef96f](https://www.sec.gov/Archives/edgar/data/1109354/000119312526449731/brkr-20260930.htm) (primary-document): Asset impairments 368.5 147.5
- 反证 [ev_ae6726c1384e7fad](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm) (primary-document): Goodwill impairment charge 96.5 — 96.5 100.0 %
- 缺口：董事会独立性及构成
- 缺口：高管薪酬结构与激励对齐情况
- 缺口：创始人/控股股东持股及潜在利益冲突
- 缺口：CEO继任计划
- 证伪条件：SEC或司法机关对高管发起正式调查的披露
- 证伪条件：审计委员会或外部审计师出具保留意见

## CAI · complete

审查记录：`state/serenity-reviews/CAI-claude-8ea02be4000db2effdd3.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 3 条原文）。供应链图：上游核心投入为 Illumina 独家供应的 NGS 仪器与试剂盒，以及多家匿名独家供应商的实验室耗材；下游付款方以 Medicare 和三家无名商业保险公司为主，生物制药公司亦作为重要下游客户购买分子数据与研发服务。结果对照论点：分子分析服务收入与临床案例量在 FY2025 至 9M2026 均持续高速增长（FY2025 +119.6%、9M2026 +49.8%），FDA 对 MI Cancer Seek 的 PMA 批准与"检测纳入治疗决策"表述一致；但制药研发服务收入在 FY2025 同比下降 28.2%、9M2026 同比下降 14.7%，与论点中"大数据资产同时驱动制药服务增长"的表述不符。

- 支持 [ev_9c2da8fd4e8950e3](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We rely on Illumina, Inc. (“Illumina”) as the sole supplier of NGS instruments and the associated sequencing reagent kits for our solutions. Illumina is also the sole provider of maintenance and repair services for these sequencing instruments.
- 支持 [ev_63e9f5e0b64a48b9](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Molecular profiling services involving the provision of precision oncology solutions utilizing MI Profile and Caris Assure.
- 支持 [ev_9d69d537b86126bd](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Pharma research and development services involving delivery of laboratory, strategic data, and research services to biopharmaceutical customers.
- 支持 [ev_319a72b273845b9c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): We commercially launched our MI Cancer Seek solution in January 2025 as the WES/WTS NGS component of our MI Profile platform.
- 支持 [ev_dda98536eed260ad](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): the Company out-licenses certain know-how and molecular data. The collaboration arrangements are intended to solidify the Company’s third-party partnerships to align oncology capabilities and create industry-leading molecular oncology research platforms
- 支持 [ev_2b024e711f6bbcc6](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Medicare is the largest healthcare payer in the United States and a significant payer for cancer-related laboratory services. Many U.S. payers look to Medicare policies as a benchmark for their own coverage and reimbursement decisions.
- 支持 [ev_a238f3473c9e7e72](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Payer 1 37.4 % 33.1 % 35.8 % 18.4 % 16.1 % Payer 2 21.1 % 14.0 % 14.0 % 22.6 % 19.3 % Payer 3 11.6 % * 11.0 % * *
- 支持 [ev_27a356abdf9ab946](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Medicare is the largest healthcare payer in the United States and a significant payer for cancer-related laboratory services.
- 支持 [ev_a54eca537cdcd8d0](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): one biopharmaceutical customer group represented 17.9 % and 22.3 % of total accounts receivable, respectively.
- 支持 [ev_34350654e206793a](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): The Company is party to various collaboration and licensing agreements under which the Company out-licenses certain know-how and molecular data.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 21 条原文）。壁垒方面：公司自有及独家许可的分子谱系和制药专利（68+121项）、声称行业最大之一的超120万例多模态临床基因组数据集、及MI Cancer Seek的FDA伴随诊断批准构成替代壁垒；同时公司依赖第三方去标识化服务商、临床数据合作伙伴（ConcertAI、Flatiron、COTA）和第三方支付方，形成三处上游依赖风险，原文中未点名任何竞争对手。自营节点方面：公司自主生成并积累多模态基因组数据（data）、自主开发Caris Molecular Intelligence平台和Caris MI Clarity的AI/ML算法（model_software）、自主设计新解决方案（design）、自营实验室制造（manufacturing）、自建商业销售团队（sales）、以及自营制药研发服务（service）；数据去标识化认证和部分临床数据匹配依赖外部第三方。

- 支持 [ev_f0c98c39bc72fbf3](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): we owned 68 patents (including four allowances) and 77 pending applications, and had an exclusive license to one patent application, which collectively relate to our molecular profiling solutions, including claims directed to early detection of cancer
- 支持 [ev_897034fec2a8509b](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): we owned 121 patents (including one allowance), and 24 pending applications, and had exclusive licenses to 43 patents and applications, which collectively relate to aptamer library screening and uses thereof
- 支持 [ev_4eb0a838d2a17135](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): one of the largest and most comprehensive multi-modal clinico-genomic datasets in oncology based on tests we have run on over 1,200,000 cases as of September 30, 2026
- 支持 [ev_457df77e1333ce01](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): the FDA approval of MI Cancer Seek as a companion diagnostic in the fourth quarter of 2024
- 支持 [ev_9567d3af4a73296c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): generating what we believe to be one of the largest and most comprehensive multi-modal clinico-genomic datasets in oncology based on tests we have run on over 1,200,000 cases as of September 30, 2026
- 支持 [ev_1f3fdf8192470db7](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): we owned 68 patents (including four allowances) and 77 pending applications, and had an exclusive license to one patent application, which collectively relate to our molecular profiling solutions
- 反证 [ev_8e21c76aecf47c5c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We utilize a third-party tokenization process to match deidentified data from various sources to create the multi-modal product.
- 反证 [ev_002fe33dc921a3b8](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): many of our data licensing agreements involve the use of third-party clinical data that is combined with our molecular data and then licensed to biopharma companies or other end users, and these third-party clinical data partners may not be willing to work with us in the future. We also depend on these third-party partners to provide access to data from their own data partners.
- 反证 [ev_5b19cd7b1daa7acc](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Our revenue and future revenue growth will depend on our success in achieving broad coverage and adequate reimbursement for our solutions from third-party payers.
- 反证 [ev_555dc70900a47a63](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We utilize a third-party tokenization process to match deidentified data from various sources to create the multi-modal product
- 反证 [ev_1363a4f7a04e59fe](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Our revenue and future revenue growth will depend on our success in achieving broad coverage and adequate reimbursement for our solutions from third-party payers
- 反证 [ev_e4094b33999a619b](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We also depend on these third-party partners to provide access to data from their own data partners.
- 反证 [ev_411595995cab6f13](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): many of our data licensing agreements involve the use of third-party clinical data that is combined with our molecular data and then licensed to biopharma companies or other end users, and these third-party clinical data partners may not be willing to work with us in the future
- 反证 [ev_8a68261a388cc354](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): if we are unable to obtain and/or maintain broad coverage and adequate reimbursement for our solutions from third-party payers, we may not be able to effectively increase our clinical case volume and our revenue would be impacted
- 反证 [ev_ccdd068e777bd1d8](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): In some cases, we rely on our licensing partners to pay such fees and to take the necessary actions to comply with other requirements to maintain such in-licensed patents during their term.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 21 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了分子谱分析服务交付给医院、医生和机构的实际收入（合作收入2025年全年1140万美元、2024年1620万美元，2026年前三季度410万美元），多款具名产品（MI Profile、Caris Assure、Caris Detect等）已在临床使用，显示有真实的客户采用；但无具名付款客户单独披露，且协议普遍可随时终止，前三大付款方收入集中度高（37.4%/21.1%/11.6%），内控存在重大缺陷。

- 支持 [ev_9326c11e5f0db475](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): the Company recognized collaboration revenue of $ 11.4 million, $ 16.2 million, and $ 5.8 million, respectively, which is included in revenue from pharma research and development services
- 支持 [ev_2f0549271bc5b139](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): the Company recognized collaboration revenue of $ 1.5 million and $ — million , respectively, and $ 4.1 million and $ 6.9 million for the nin
- 支持 [ev_054d111f31faf2bb](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): results of the profiling services are delivered to ordering physicians, including certain hospitals, cancer centers, and institutions
- 支持 [ev_a6c0659eb13b9835](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): precision oncology solutions utilizing MI Profile, Caris Assure, Caris Detect, Caris MI Clarity and Caris ChromoSeq
- 支持 [ev_998848ee9736ad4b](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Molecular profiling services revenue is generated from the provision of precision oncology solutions to ordering physicians utilizing MI Profile, MI Cancer Seek (NGS component of MI Profile), Caris Assure, Caris Detect, Caris MI Clarity, and Caris ChromoSeq.
- 支持 [ev_bd622c6dbda89f2e](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): The collaboration arrangements are intended to solidify the Company’s third-party partnerships to align oncology capabilities and create industry-leading molecular oncology research platforms to accelerate drug development and novel research.
- 支持 [ev_38e58c63ecdcd652](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We deploy our proprietary profiling and signature offerings to analyze tissue and blood samples provided by biopharma partners, identify potential drug targets and help biopharma partners develop drug therapeutics through our drug target and therapeutic discovery business, Caris Discovery.

### pure_play: pass

公司定位为 AI TechBio，新产品以 AI 分析全基因组信号。

- 支持 [ev_37dfd881523323db](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We are a leading, patient-centric, next-generation AI TechBio company and precision medicine pioneer.
- 支持 [ev_43410ecdf42b79bc](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Caris Detect utilizes ultra-deep Whole Genome Sequencing, Whole Transcriptome Sequencing and advanced artificial intelligence to analyze molecular and biological signals associated with cancer.

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（data、model_software、design、manufacturing、sales、service）（沿用上次核实、仍在当前文件中的 21 条原文）。壁垒方面：公司自有及独家许可的分子谱系和制药专利（68+121项）、声称行业最大之一的超120万例多模态临床基因组数据集、及MI Cancer Seek的FDA伴随诊断批准构成替代壁垒；同时公司依赖第三方去标识化服务商、临床数据合作伙伴（ConcertAI、Flatiron、COTA）和第三方支付方，形成三处上游依赖风险，原文中未点名任何竞争对手。自营节点方面：公司自主生成并积累多模态基因组数据（data）、自主开发Caris Molecular Intelligence平台和Caris MI Clarity的AI/ML算法（model_software）、自主设计新解决方案（design）、自营实验室制造（manufacturing）、自建商业销售团队（sales）、以及自营制药研发服务（service）；数据去标识化认证和部分临床数据匹配依赖外部第三方。

- 支持 [ev_4eb0a838d2a17135](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): one of the largest and most comprehensive multi-modal clinico-genomic datasets in oncology based on tests we have run on over 1,200,000 cases as of September 30, 2026
- 支持 [ev_0ed6823273f824d0](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Our Caris Molecular Intelligence platform is purpose-built to leverage the convergence of next-generation sequencing (“NGS”), AI and ML technologies, and high-performance computing.
- 支持 [ev_c82284e49a0f2aff](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): we launched Caris MI Clarity, our first commercially available digital, AI/ML-based prognostic solution, which applies computational pathology and machine learning to digitized hematoxylin and eosin whole-slide images
- 支持 [ev_e7c0f1c4f22457ee](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Caris MI Clarity was developed using our proprietary multi-modal dataset, and we believe it demonstrates our ability to translate that dataset into new clinical solutions
- 支持 [ev_15105319e4e319db](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): we will need to simultaneously increase our capacity for sample intake and storage, enhance our customer service, improve our billing and general business processes, expand our internal quality assurance programs, incorporate new equipment, implement new technology systems and processes, expand laboratory capacity
- 支持 [ev_fb8834b93c434776](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): the expansion of our commercial teams
- 支持 [ev_ccf4672812333802](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): The Company collaborates with biopharmaceutical companies to provide commercial services and prospective and retrospective testing
- 支持 [ev_9567d3af4a73296c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): generating what we believe to be one of the largest and most comprehensive multi-modal clinico-genomic datasets in oncology based on tests we have run on over 1,200,000 cases as of September 30, 2026
- 支持 [ev_55176c25a2521f11](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Our Caris Molecular Intelligence platform is purpose-built to leverage the convergence of next-generation sequencing (“NGS”), AI and ML technologies, and high-performance computing
- 支持 [ev_a95792062eb49d04](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Caris MI Clarity was developed using our proprietary multi-modal dataset, and we believe it demonstrates our ability to translate that dataset into new clinical solutions that extend beyond sequencing-based profiling
- 支持 [ev_5a597ccc86b71182](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Our purpose-built, proprietary multi-omic profiling solutions capture and analyze molecular information from tissue and blood in a comprehensive manner
- 支持 [ev_4a72efef068f2b5c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): the costs of expanding, maintaining, and upgrading our laboratory infrastructure, including investments in sequencing capacity, equipment, and related technology
- 支持 [ev_39dce837b489e038](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): With our broad commercial launch of Caris Assure for therapy selection in the first quarter of 2024, the FDA approval of MI Cancer Seek as a companion diagnostic in the fourth quarter of 2024 followed by the broad commercial launch of MI Cancer Seek in the first quarter of 2025
- 支持 [ev_f0936cb3b7bcde6c](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): we launched Caris MI Clarity, our first commercially available digital, AI/ML-based prognostic solution, which applies computational pathology and machine learning to digitized hematoxylin and eosin whole-slide images together with clinical inputs
- 支持 [ev_bfb9d2bd46066c45](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): expand laboratory capacity, and otherwise extend our op
- 支持 [ev_6e0994b88a9cb21b](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): The Company recognizes revenue at the point in time that it delivers the molecular data to the third-party collaborative partner.

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。供应链图：上游核心投入为 Illumina 独家供应的 NGS 仪器与试剂盒，以及多家匿名独家供应商的实验室耗材；下游付款方以 Medicare 和三家无名商业保险公司为主，生物制药公司亦作为重要下游客户购买分子数据与研发服务。结果对照论点：分子分析服务收入与临床案例量在 FY2025 至 9M2026 均持续高速增长（FY2025 +119.6%、9M2026 +49.8%），FDA 对 MI Cancer Seek 的 PMA 批准与"检测纳入治疗决策"表述一致；但制药研发服务收入在 FY2025 同比下降 28.2%、9M2026 同比下降 14.7%，与论点中"大数据资产同时驱动制药服务增长"的表述不符。

- 支持 [ev_235be14cdda86739](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Total revenue $ 812,033 $ 412,260 $ 399,773 97.0 %
- 支持 [ev_7aa8f42580a127e2](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Molecular profiling services $ 766,719 $ 349,115 $ 417,604 119.6 %
- 支持 [ev_9a51fb12c01dc4f1](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): therapy selection clinical cases increased from 146,600 MI Profile cases and 16,250 Caris Assure cases for the year ended December 31, 2024, to 170,300 MI Profile cases and 29,000 Caris Assure cases for the year ended December 31, 2025.
- 支持 [ev_5961bf42a1489400](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We received a PMA approval for MI Cancer Seek from the FDA in November 2024 and commercially launched the solution in January 2025.
- 支持 [ev_f74cb724e3e55519](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Total revenue was $275.4 million for the three months ended September 30, 2026, compared to $216.8 million for the three months ended September 30, 2025, an increase of $58.5 million, or 27.0%.
- 支持 [ev_16a017683e8f3f9a](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): For the three months ended September 30, 2026 and 2025, the number of clinical cases was 61,500 and 50,800, respectively. For the nine months ended September 30, 2026 and 2025, the number of clinical cases was 173,500 and 146,700, respectively.
- 支持 [ev_10664bdc4632e71e](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Total revenue was $755.2 million for the nine months ended September 30, 2026, compared to $519.1 million for the nine months ended September 30, 2025, an increase of $236.1 million, or 45.5%.
- 支持 [ev_99c52998ec67635b](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Molecular profiling services revenue increased to $725.8 million for the nine months ended September 30, 2026, from $484.6 million for the nine months ended September 30, 2025, an increase of $241.2 million, or 49.8%.
- 反证 [ev_47978621750672e4](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Pharma research and development services 45,314 63,145 (17,831) (28.2) %
- 反证 [ev_d1a60031d3808c4e](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Pharma research and development services revenue decreased to $29.5 million for the nine months ended September 30, 2026, from $34.6 million for the nine months ended September 30, 2025, a decrease of $5.1 million, or 14.7%.

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。CAI的反论核心在于：供给侧受Illumina单点依赖制约，需求侧被复杂且集中的付款方报销体系压制，替代威胁来自廉价竞品和到期专利，而地缘政治维度因收入几乎全部在美国本土产生而基本不适用。

- 反证 [ev_9c2da8fd4e8950e3](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We rely on Illumina, Inc. (“Illumina”) as the sole supplier of NGS instruments and the associated sequencing reagent kits for our solutions. Illumina is also the sole provider of maintenance and repair services for these sequencing instruments.
- 反证 [ev_ba17992914fe71ff](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): we rely on several sole suppliers, for certain lab materials, reagents, and supplies. If we do not have timely access or access to sufficient quantities of these lab materials, reagents, and supplies, we may be unable to run our solutions
- 反证 [ev_3fc6889ae59b3d05](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): we do not have written supply agreements with certain of our suppliers, and instead purchase certain products on a purchase order basis, which exposes us to potential price increases and termination of supply without notice or recourse.
- 反证 [ev_49117b825d3e6df1](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Transitioning to a new supplier for this equipment or these materials would be time-consuming and expensive, could result in interruptions in or otherwise affect the performance specifications of our laboratory operations
- 反证 [ev_f4a7f4faf2d4cc04](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Payer 1 35.2 % 37.7 % 37.3 % 43.3 % 20.7 % 18.4 %
- 反证 [ev_92ecc194dd72d25a](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): some payers have implemented, or are implementing, laboratory benefit management programs using third-party benefit managers, which may result in payers resisting coverage for our solutions in favor of less expensive tests, requiring pre-authorization, or imposing additional pricing pressure
- 反证 [ev_360ee01bf90232bc](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): We believe it may take several years to achieve broad coverage and adequate contracted reimbursement with a majority of payers for our new solutions.
- 反证 [ev_bf431b39f40513af](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): Obtaining approvals from third-party payers to cover our solutions and establishing and maintaining adequate coding recognition and reimbursement levels is an unpredictable, challenging, time-consuming, and costly process, and we may not always be successful.
- 反证 [ev_0dbd8575b78473a6](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): payers resisting coverage for our solutions in favor of less expensive tests
- 反证 [ev_57b9abb655272509](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): others will not independently develop, manufacture and/or commercialize similar or alternative or duplicative solutions of any of our technologies or products that do not infringe our patents
- 反证 [ev_22e36a758d0ef975](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) (primary-document): These patents and applications are Caris-owned and assigned to our subsidiary Caris MPI, Inc., and are expected to expire between 2027 and 2033
- 反证 [ev_e4f7948123a36555](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Substantially all of our revenue is generated in the United States, and we do not believe we are currently subject to significant foreign currency risk.
- 反证 [ev_755dee6161ecb9d1](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): foreign currency transaction gains and losses have not had a material impact on our operations, and we have not engaged in any foreign currency hedging transactions.
- 证伪条件：Medicare/CMS大幅削减基因组测序检测的报销费率，导致公司平均售价或案例量实质下滑
- 证伪条件：第一大付款方（贡献35%以上收入）取消或显著缩减对Caris方案的覆盖
- 证伪条件：Illumina停止供货、大幅提价或实质变更NGS仪器/试剂规格，导致检测中断或需重新提交FDA申请
- 证伪条件：竞争对手推出价格明显更低的全面分子分型平台并获主要付款方优先报销认定
- 证伪条件：内控重大缺陷导致财务重述，动摇机构投资者信心并触发贷款违约条款

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026-11-04签署的10-Q明确确认David Dean Halbert以CEO兼董事长、Luke Power以CFO在任，无未结调查或继任空缺；主要治理风险为CEO兼任董事长、CEO与一位董事系兄弟、CEO之子曾任高管（已离职）、总法律顾问代多位高管签Form 4等关联方事项。

- 支持 [ev_39f5893e3c1fdd6a](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): David Dean Halbert Founder, Chairman, and Chief Executive Officer (Principal Executive Officer) Date: November 04, 2026
- 支持 [ev_d9aaf00d4fcaee4d](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Luke Power Senior Vice President, Chief Financial Officer, and Chief Accounting Officer (Principal Financial and Accounting Officer)
- 支持 [ev_a2958c80b385d2f6](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000069/cai-20260930.htm) (primary-document): Date: November 04, 2026 By: /s/ David Dean Halbert David Dean Halbert Founder, Chairman, and Chief Executive Officer (Principal Executive Officer) Date: November 04, 2026 By: /s/ Luke Power Luke Power Senior Vice President, Chief Financial Officer, and Chief Accounting Officer (Principal Financial and Accounting Officer)
- 支持 [ev_6481ee81ad123c0a](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000032/cai-20260423.htm) (primary-document): Messrs. Vijay Mohan and Nathan Burns, who were investor designees serving on our Board of Directors until their resignations effective on June 17, 2025, were also determined to be independent during the portion of their service in 2025.

## CARL · complete

审查记录：`state/serenity-reviews/CARL-claude-99886c42e3928d787229.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 4 条原文）。供应链图谱显示，上游依赖未具名的合同制造商（钛合金植入体制造）和医院提供的标准诊断影像（作为AI规划算法的数据输入）；公司产品为Carlsmed Technology Platform（AI算法驱动的个性化手术规划软件加aprevo脊柱植入体）；下游直接购买方为医院，实际付款方为Medicare/Medicaid及商业保险公司，使用方为外科医生。从2024年至2026年三季度各期已披露的实际收入数据来看，每期均录得60%以上的增长且均明确归因于平台手术量提升，与命题高度一致，未发现任何矛盾数据。

- 支持 [ev_5bf9c136e5e8f69d](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): a $ 10.0 million non-formula revolving line of credit (the “Non-Formula Revolving Line”), provided that the aggregate borrowings under the Term Loan and the Non-Formula Revolving Line may not exceed $ 50.0 million
- 支持 [ev_57d9707e83a2fbe1](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Our technology is powered by AI-enabled software solutions and outcome-based algorithms to create personalized surgical plans for spine fusion.
- 支持 [ev_9bbfc99188624554](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): The aprevo Technology Platform is the first available solution in the United States to provide personalized digital surgical plans and the accompanying aprevo interbody implants that are tailored to each patient’s pathology and vertebral bone topography.
- 支持 [ev_0daf10aa916686bb](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): We sell our aprevo interbody implants, corra cervical plating systems and accompanying inserter instruments to customers under standard pricing schedules.
- 支持 [ev_0c37ff8f3b862a3f](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Hospitals are the primary purchasers of our aprevo interbody implants under the aprevo Technology Platform, which are primarily used in a hospital inpatient setting.
- 支持 [ev_c9b7de5746da1767](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): third-party payors, including private insurers, governmental payors, such as Medicare and Medicaid, managed care organizations, and administrative contractors to cover and pay for all or part of the cost of a spine surgery in which the aprevo Technology Platform is used.
- 支持 [ev_e3f89606fcf0ebc9](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Surgeons are reimbursed separately for their professional time and effort to perform a spine surgery procedure.
- 支持 [ev_e6a16f66f892210b](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): primarily responsible for promoting our platform to surgeons, hospitals and ambulatory surgical centers and working with our customers to secure required approvals for our products.
- 支持 [ev_7a1ff07f54c05df5](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): erally rely on third-party payors, including private insurers, governmental payors, such as Medicare and Medicaid, managed care organizations, and administrative contractors to cover and pay for all or part of the cost of a spine surgery
- 支持 [ev_e89d7d50c8a19709](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): governmental payors, such as Medicare, generally reimburse hospitals a single bundled payment that is based on the patient’s principal diagnosis, up to 24 additional diagnoses, and up to 25 procedures performed during the stay

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 10 条原文）。屏障方面：公司自有 45 项已颁发专利（含39项美国专利，预计2037–2045年到期）及约120项待审专利均指向 aprevo 技术平台，另依赖专利、商业秘密等组合保护；aprevo 腰椎及颈椎植入物均已获 FDA 510(k) 单独批准，CMS 还为其颈椎融合术设立了唯一 ICD-10-PCS 代码；产品含第三方开源软件，构成对外部许可方的依赖；文中未点名任何竞争对手。自有节点方面：公司自行开发 AI 手术规划软件、为每位患者定制设计植入物并自行制造，同时生成个性化数字手术计划（service），销售既有直接团队也有独立代理商；制造环节同时使用合同制造商，部分节点依赖第三方。

- 支持 [ev_2f3d2bd2f7bb2d10](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): We solely own all of the patents and patent applications in our portfolio. As of December 31, 2025, our patent portfolio contained 45 total issued patents and approximately 120 pending patent applications relating to the aprevo Technology Platform
- 支持 [ev_8a9acc31f613dbc6](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): The U.S. Food and Drug Administration (“FDA”) cleared the aprevo lumbar interbody implants through its 510(k) regulatory pathway for the correction of adult lumbar spinal deformity in December 2020
- 支持 [ev_2fc42697d45edf18](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): CMS created unique ICD-10-PCS codes to identify cervical fusion procedures using “custom made anatomically designed interbody fusion devices” such as our Carlsmed Technology Platform
- 支持 [ev_b1e09f4f45a85b86](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Reimbursement claims submitted with these unique ICD-10-PCS procedure codes may qualify hospitals for up to an additional $21,125 in NTAP reimbursement for eligible inpatient procedures
- 支持 [ev_b145955f050aab51](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): our patent portfolio contained 45 total issued patents and approximately 120 pending patent applications relating to the aprevo Technology Platform
- 反证 [ev_6c1c0e1d999fd589](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): We rely on a combination of contractual provisions, confidentiality procedures, and patent, trademark, copyright, trade secret and other intellectual property laws to protect the proprietary aspects of the aprevo Technology Platform, our aprevo interbody implants, software, brand, technologies, trade secrets, know-how, and data
- 反证 [ev_04999dfeaea4cee0](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Our products contain software tools licensed by third parties under open-source software licenses
- 反证 [ev_d71b1706c84c4d28](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): contract manufacturing and other third-party services, packaging, shipping, provision for excess and obsolete inventory, and overhead cost allocations
- 反证 [ev_ae3b27adf51d525b](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Our products contain software tools licensed by third parties under open-source software licenses. Use and distribution of open-source software may entail greater risks than use of third-party commercial software
- 反证 [ev_3dd6508eb101f499](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Our products contain software tools licensed by third parties under open-source software licenses.
- 反证 [ev_808f0b69913df2f2](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): contract manufacturing and other third-party services
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 10 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了公司通过手术植入物使用产生的实际营收（2026年Q3 2156万美元，同比增长65%；前九个月5660万美元，增长60%），且收入按每次手术使用时点确认，可作为手术量的代理指标；未发现任何合作伙伴公告。无具名付费客户，主要采购方为医院和ASC，高度依赖CMS报销政策，并存在FY27 IPPS新MS-DRG框架带来的报销不确定性。

- 支持 [ev_d9e7c5ccf0756f5d](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): For the three months ended September 30, 2026 and 2025, we recognized revenue of $21.6 million and $13.1 million, respectively, representing period-over-period growth of 65%. For the nine months ended September 30, 2026 and 2025, we recognized revenue of $56.6 million and $35.3 million, respectively, representing period-over-period growth of 60%.
- 支持 [ev_85ffc0d783d248c4](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Revenue $ 21,554 $ 13,074 $ 8,480 64.9 % 100.0 % 100.0 %
- 支持 [ev_2f7d829989b4f644](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): we estimate that our hospital customers’ payor mix consisted of approximately 47% commercial insurance and 53% for both Medicare and Medicare Advantage insurance, combined.

### pure_play: pass

公司明确披露仅有单一报告分部，所有收入均来自aprevo平台，属于100%纯正主题敞口，无多元化稀释。

- 支持 [ev_3fbe3399abcfbc3f](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): The Company has one business activity and operates as a single operating and reportable segment: the designing, manufacturing, and marketing of aprevo, a comprehensive technology platform for spine fusion surgical procedures.
- 证伪条件：若公司披露新业务线或收购非脊柱业务，则纯正性降低

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design、manufacturing、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 10 条原文）。屏障方面：公司自有 45 项已颁发专利（含39项美国专利，预计2037–2045年到期）及约120项待审专利均指向 aprevo 技术平台，另依赖专利、商业秘密等组合保护；aprevo 腰椎及颈椎植入物均已获 FDA 510(k) 单独批准，CMS 还为其颈椎融合术设立了唯一 ICD-10-PCS 代码；产品含第三方开源软件，构成对外部许可方的依赖；文中未点名任何竞争对手。自有节点方面：公司自行开发 AI 手术规划软件、为每位患者定制设计植入物并自行制造，同时生成个性化数字手术计划（service），销售既有直接团队也有独立代理商；制造环节同时使用合同制造商，部分节点依赖第三方。

- 支持 [ev_50abe2899d20c816](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): proprietary surgical planning software, using outcomes-based algorithms that are aided with artificial intelligence
- 支持 [ev_ebad49151f5577e6](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): interbody and fixation implants that we custom design for each patient’s unique pathology and vertebral bone topography
- 支持 [ev_7114a743129b0c08](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): The Company designs, manufactures, and markets the Carlsmed Technology Platform for spine fusion surgery procedures
- 支持 [ev_2cb0d6e3b6e3120a](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): We sell our aprevo interbody implants, corra cervical plating systems and accompanying inserter instruments to customers under standard pricing schedules
- 支持 [ev_a3659b564828db50](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): creating patient-specific digital surgical plans and the manufacturing costs of our aprevo interbody implants
- 支持 [ev_5d75c661c96484e8](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): proprietary surgical planning software, using outcomes-based algorithms that are aided with artificial intelligence, and resulting patient-specific implants for spine surgery
- 支持 [ev_dc32c7df111c35f9](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): costs of creating patient-specific digital surgical plans and the manufacturing costs of our aprevo interbody implants and corra cervical plating systems
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design、manufacturing、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 10 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图谱显示，上游依赖未具名的合同制造商（钛合金植入体制造）和医院提供的标准诊断影像（作为AI规划算法的数据输入）；公司产品为Carlsmed Technology Platform（AI算法驱动的个性化手术规划软件加aprevo脊柱植入体）；下游直接购买方为医院，实际付款方为Medicare/Medicaid及商业保险公司，使用方为外科医生。从2024年至2026年三季度各期已披露的实际收入数据来看，每期均录得60%以上的增长且均明确归因于平台手术量提升，与命题高度一致，未发现任何矛盾数据。

- 支持 [ev_79049b71d647dfbc](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Since we began commercializing the Carlsmed Technology Platform in 2021, we have experienced sequential quarterly and annual revenue growth from its rapid commercial adoption.
- 支持 [ev_0d4638aab633e4d6](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): we recognized revenue of $15.2 million and $9.4 million, respectively, representing period-over-period growth of 61.2%.
- 支持 [ev_f7bc4837c0a47471](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): We recognized $50.5 million of revenue in 2025, based on the timing of the use of aprevo interbody implants in surgical procedures.
- 支持 [ev_e941bb0359389d7a](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): We recognized $27.2 million of revenue in 2024, based on the timing of the use of aprevo interbody implants in surgical procedures.
- 支持 [ev_fb8b769060260113](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): The increase of $23.3 million, or 85.9%, was primarily driven by increased sales of aprevo interbody implants during the year ended December 31, 2025 as compared to the year ended December 31, 2024, with our average revenue per procedure substantially constant.
- 支持 [ev_51f1215b85278ef3](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): we recognized revenue of $21.6 million and $13.1 million, respectively, representing period-over-period growth of 65%.
- 支持 [ev_10a8f06f312ef999](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): The increase of $21.3 million, or 60.2%, was primarily driven by increased volume of Carlsmed Technology Platform lumbar and cervical surgical procedures in the current nine-month period, with our average revenue per procedure substantially constant between these periods.
- 支持 [ev_a941b5a6b347cbfc](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Upon achievement of a certain revenue milestone in June 2026, the interest-only period and repayment terms of the Term Loan were extended through April 15, 2028

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。通道文件已提供供应、需求、替代品和地缘政治四个维度的反向证据，四个维度均已审查；估值维度依照指示不在本报告范围内。

- 反证 [ev_999a16413b7a0f5a](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Finished goods $ 2,909 $ 1,788 Work in process 78 57 Total $ 2,987 $ 1,845
- 反证 [ev_25ccf8e108141410](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): our limited experience with international manufacturing and distribution, leading to delayed acceptance of our products by potential customers in these international markets
- 反证 [ev_39a9ed78af0bbabd](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): governmental payors such as Medicare reimburse hospitals a single bundled payment based on the MS-DRG system. Failure by surgeons, healthcare systems, and hospitals to obtain adequate reimbursement from third-party payors for services performed with our products, or adverse changes in government and private third-party payors’ coverage and reimbursement policies, could adversely impact demand for our products.
- 反证 [ev_8ef018f999aea3ec](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Third-party payors are increasingly auditing and challenging the prices charged for medical products and services with concern for upcoding, miscoding, using inappropriate modifiers, or billing for inappropriate care settings.
- 反证 [ev_470bd193f8cece17](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Third-party payors regularly update reimbursement amounts and also from time to time revise the methodologies used to determine reimbursement amounts. This includes routine updates to payments to hospitals under the IPPS. These updates could directly impact the demand for our products.
- 反证 [ev_6b8d55131797b89c](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): spinal surgery product offerings and products supported by significantly more extensive clinical data; more established distribution networks; significantly greater name recognition and more recognizable trademarks for products similar to the products we sell; more established relationships with hospitals, ambulatory surgical centers and surgeons
- 反证 [ev_5b23f85bb0e17431](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): failure of procedures using the aprevo Technology Platform to present a cost-effective alternative to procedures using stock implants, including as a result of changes to the spine fusion reimbursements applicable to aprevo interbody implants, could have a material adverse effect on our business
- 反证 [ev_d5d2f5305d061d39](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): spine and orthopedic medical device industry in which we compete is characterized by rapid and significant technological change. We expect competition to intensify as technological advances are made. New technologies and products developed by other companies are regularly introduced into the market, which may render the aprevo Technology Platform non-competitive or obsolete.
- 反证 [ev_3ed9eb44e48e52c1](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): we may not be able to penetrate or successfully generate sales in new markets. We may also encounter difficulty expanding into international markets because of limited brand recognition in certain parts of the world and our limited experience with international manufacturing and distribution
- 反证 [ev_766f9747dce7d0f7](https://www.sec.gov/Archives/edgar/data/1794546/000119312526071551/carl-20251231.htm) (primary-document): Regulatory frameworks and guidance applicable to our products may continue to evolve in certain jurisdictions, and regulatory authorities may not always have well-established or consistent approaches for reviewing and classifying our technology. As a result, we may experience delays, increased costs, additional clinical or technical requirements, or other obstacles in obtaining or maintaining regulatory approvals necessary to commercialize our products internationally.
- 证伪条件：CMS下调脊柱融合手术MS-DRG支付权重，导致医院削减对定制植入物的采购预算
- 证伪条件：主要竞争对手（如Medtronic、Stryker）推出具备同等AI定制能力的产品并以更低价格销售
- 证伪条件：FDA对aprevo平台发出警告信或要求额外临床研究，导致商业化暂停
- 证伪条件：收入增长率（当前64.9% YoY）出现实质性减速，低于市场增速，意味着市场份额未能扩张
- 证伪条件：关键外科医生用户群集中流失至竞争对手平台

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026年11月10日的10-Q签名页确认 Michael Cordonnier 仍任CEO兼总裁、Richard Heppenstall 任CFO，领导层在任。代理声明（2026年4月）所列CFO Leo Greenstein 已于Q3前完成交接，Heppenstall 为具名继任者，继任已完成；未披露任何政府调查或诉讼；CEO兼任董事长，已设首席独立董事。

- 支持 [ev_bed127b514510af6](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): By: /s/ Michael Cordonnier Michael Cordonnier Chief Executive Officer and President (Principal Executive Officer) Date: November 10, 2026 By: /s/ Richard Heppenstall Richard Heppenstall Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_e427310dea58ddd2](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Date: November 10, 2026 By: /s/ Michael Cordonnier Michael Cordonnier Chief Executive Officer and President (Principal Executive Officer) Date: November 10, 2026 By: /s/ Richard Heppenstall Richard Heppenstall Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_0dce970b9eeb993d](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000005/carl-20260420.htm) (primary-document): There is no pending litigation or proceeding naming any of our directors or officers for which indemnification is being sought, and we are not aware of any pending litigation that may result in claims for indemnification by any director or executive officer.
- 支持 [ev_0dce970b9eeb993d](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000005/carl-20260420.htm) (primary-document): There is no pending litigation or proceeding naming any of our directors or officers for which indemnification is being sought, and we are not aware of any pending litigation that may result in claims for indemnification by any director or executive officer.
- 支持 [ev_c83c3a69a08e7340](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000005/carl-20260420.htm) (primary-document): Leonard (Leo) Greenstein 50 Chief Financial Officer, Treasurer
- 支持 [ev_2dd16651524de624](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Executive transition costs 2,390 — 2,390
- 支持 [ev_ade2705d751f27b6](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): Less: accelerated shares from executive transition (959 ) — (959 )
- 支持 [ev_8c295a3cb23f5ae3](https://www.sec.gov/Archives/edgar/data/1794546/000179454626000026/carl-20260930.htm) (primary-document): By: /s/ Richard Heppenstall Richard Heppenstall Chief Financial Officer (Principal Financial and Accounting Officer)

## CBIO · complete

审查记录：`state/serenity-reviews/CBIO-claudecli-a1b224164c85f792f2f1.json`

### supply_chain_map: unknown

证据显示上游为内部研发管线（CR-001、CR-002），下游通过Kelun-Biotech合作伙伴覆盖大中华区，临床试验在美国/欧洲/韩国开展。但无原材料/生产制造上游的具体披露，也无商业化下游客户关系。

- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): more than 125 patients dosed across United States, Europe and South Korea
- 缺口：原料药/生物制剂上游供应商信息
- 缺口：商业化分销渠道或付款方关系
- 缺口：美国/欧洲市场的下游合作披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若披露生产外包给单一CDMO且无备选供应商，则上游依赖风险成立

### chokepoint_evidence: unknown

证据中无任何供应集中度或替代壁垒的具体描述。公司的PD-1×VEGF双特异性抗体和PD-L1 ADC均处于早期临床，所在治疗领域（IO/ADC肿瘤学）竞争者众多，证据包未提供专利独占、供应垄断或替代周期的量化说明。

- 缺口：专利独占窗口或监管排他性数据
- 缺口：竞争格局中的市场份额集中度证据
- 缺口：替代疗法的临床/监管周期估算
- 证伪条件：若有证据显示已批准的同类PD-1×VEGF双抗或PD-L1 ADC正在同适应症取得更优数据，则chokepoint主张失效

### customer_dependency: partial

唯一披露的合作方为科伦博泰（Kelun-Biotech），其对CR-001在大中华区拥有独家权利并产生了实际收入（Q3 2026收入317.7万美元），但这属于授权合作收入而非终端商业客户采购。尚无付款方/医院/患者层面的客户依赖证据。

- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): Kelun-Biotech is conducting multiple Phase 2 trials in China evaluating CR-001 (SKB118) in combination with sacituzumab tirumotecan (sac-TMT)
- 支持 [ev_a1cb4fef34549845](https://data.sec.gov/api/xbrl/companyfacts/CIK0001253689.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 3,117,000 for 2026-07-01 to 2026-09-30
- 缺口：除Kelun-Biotech外的合作方或授权客户
- 缺口：商业化采购方（医院、保险、政府付款方）依赖证据
- 缺口：Kelun-Biotech合同条款或续约风险披露
- 证伪条件：若科伦博泰终止或重谈合作协议，则唯一收入来源消失

### pure_play: partial

公司定义自身为专注肿瘤治疗的临床阶段生物技术公司，全部研发资源（CR-001、CR-002管线）及收入（Kelun-Biotech合作）均在癌症治疗主题内，无多元化业务段披露。

- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): a clinical-stage biotechnology company dedicated to rapidly advancing the next wave of therapies for cancer patients
- 支持 [ev_a1cb4fef34549845](https://data.sec.gov/api/xbrl/companyfacts/CIK0001253689.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 34,305,000 for 2026-07-01 to 2026-09-30
- 缺口：业务板块细分收入表（如有非肿瘤收入）
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：若公司披露非肿瘤业务段产生实质性收入，则pure-play判断需降级

### multi_node_control: unknown

证据中可见多个独立药物候选（CR-001、CR-002，及提及CR-003），但拥有多个管线产品不等于控制供应链中两个相连节点。证据中无生产制造、原料供应或分销渠道等多节点整合的证明。

- 反证 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): A Phase 1/2 trial of CR-001(SKB118) in combination with CR-003 (also known as SKB105), an integrin-beta 6 (ITGB6)-directed ADC, is expected to commence in the first half of 2027
- 缺口：公司自有生产设施或CDMO控制的证据
- 缺口：跨供应链节点（如抗体原料+制剂+递送）的整合证明
- 缺口：IP组合覆盖供应链多层次的说明
- 证伪条件：若证据显示生产完全依赖单一外部CDMO且无IP控制，则多节点控制不成立

### earnings_validation: partial

公司为准备期（preparation stage）临床阶段企业，亏损属预期。关键判断标准为现金能否覆盖下一个里程碑：截至2026年9月30日现金2.894亿美元，年化运营现金流出约7370万美元（YTD -5534万 × 12/9），隐含47个月以上资金储备，充足覆盖Q1 2027首个数据读出及2027年多项里程碑。

- 支持 [ev_a1cb4fef34549845](https://data.sec.gov/api/xbrl/companyfacts/CIK0001253689.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 289,357,000 for as of 2026-09-30
- 支持 [ev_a1cb4fef34549845](https://data.sec.gov/api/xbrl/companyfacts/CIK0001253689.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -55,337,000 for 2026-01-01 to 2026-09-30
- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): on track for initial monotherapy data, including antitumor response for first-line non-small cell lung cancer (NSCLC) cohort in Q1 2027
- 缺口：全年资本支出及预计现金消耗指引
- 缺口：Phase 3启动（2028年初）所需资金需求估算
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：若Q1 2027数据读出后需立即启动大规模Phase 3并披露所需资金超过现有现金，则runway假设需重新评估

### counter_thesis: partial

证据包（8-K新闻稿）为公司正面披露，未主动检验反面论点。PD-1/PD-L1领域竞争格局（pembrolizumab等已获批疗法）、CR-001作为后发进入者的差异化依据、及ADC组合疗法临床失败概率均未在证据中讨论。融资风险不适用（runway 47个月，financingRisk=false）。需人工补充竞争对手数据及疗效比较研究来完整压力测试。

- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): Pending results and further interactions with regulators, Crescent plans to initiate the first of multiple Phase 3 trials of CR-001 in early 2028
- 反证 [ev_205fcc5a7e58752c](https://clinicaltrials.gov/study/NCT07335497) (clinicaltrials-gov): A registry record shows the trial exists and its stage; it does not show results, approval or revenue
- 缺口：PD-1×VEGF双抗竞争格局（已批准/在研同类产品清单）
- 缺口：CR-001与现有检查点抑制剂相比的差异化临床假设
- 缺口：ADC毒性/治疗窗口的反面分析
- 缺口：Kelun-Biotech合作集中风险（单一中国合作方）
- 缺口：Phase 3所需资本规模及潜在融资稀释
- 证伪条件：若竞争对手PD-1×VEGF双抗在相同适应症取得突破性疗效认定，则CR-001差异化主张失效
- 证伪条件：若CR-001 Q1 2027单药ORR数据低于已批准IO疗法基准，则进入Phase 3的监管路径受阻

### management_governance: partial

证据中可识别CEO（Joshua Brumm）并有其公开表态，显示领导层稳定性。但无董事会构成、独立董事比例、关联交易、期权授予或已知合规调查的披露，治理证据不充分，仅能评为partial。

- 支持 [ev_b8b299084153fcee](https://www.sec.gov/Archives/edgar/data/1253689/000162828026073409/pressrelease-livefile.htm) (sec-8k): said Joshua Brumm, chief executive officer of Crescent
- 缺口：董事会构成及独立性
- 缺口：高管薪酬结构及股权激励
- 缺口：是否存在SEC调查或法律诉讼披露
- 缺口：创始人/大股东持股及治理权重
- 证伪条件：若代理文件或10-K披露重大关联交易或管理层重大变动，则治理评估需降级

## CBLL · complete

审查记录：`state/serenity-reviews/CBLL-claude-54ed1ed2bffdc8cc4f31.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 3 条原文）。供应链地图：上游包括斯坦福大学独占许可证（IP 来源）、深圳裕威及越南裕威（Wearable 代工）、Ease Care/Luxen and Kersen（零部件供应）以及多家单一来源供应商；产品为 Ceribell System（一次性 Wearable 头带加 Clarity 订阅服务加记录仪），下游用户为医院客户，付款方为 Medicare/Medicaid 及商业险。财务结果方面，FY2025 及 2026 年前三季度收入（产品+31%、订阅+29至41%）与毛利润（+33至38%）持续增长，与论点关于平台商业化采用一致；运营亏损扩大与 FDA 许可和平台控制力无关，不支持也不否定论点。

- 支持 [ev_2b2c55f0a5b97961](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Exclusive (Equity) Agreement, dated June 15, 2015, by and between the Board of Trustees of the Leland Stanford Junior University and CeriBell, Inc.
- 支持 [ev_448c4900ab15e497](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Corporate Supply Agreement, dated January 10, 2022, by and between CeriBell, Inc. and Shenzhen Everwin Precision Technology Co., Ltd.
- 支持 [ev_62a21f147ef83b26](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Amendment No. 3 to the Corporate Supply Agreement, dated September 22, 2025, by and among CeriBell, Inc., Shenzhen Everwin Precision Technology Co., Ltd., and Everwin Precision (Viet Nam) Technology Co., Ltd.
- 支持 [ev_02e32109d773ea87](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Corporate Supply Agreement, dated February 1, 2024, by and between CeriBell, Inc. and Ease Care under the management of Luxen and Kersen.
- 支持 [ev_4d7af1820eaca8c0](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): improvements aimed at increasing the value provided by the Ceribell System for diagnosing and monitoring seizures and delirium in the acute care setting.
- 支持 [ev_b0b2372173fc6d5d](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Product revenue is generated by the sale of our disposable Wearables that are intended for single patient use. Subscription revenue is generated by monthly subscription fees charged to our hospital customers for use of Clarity, recorders, and our portal.
- 支持 [ev_2e8347a67afb1ed7](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): improvements aimed at increasing the value provided by the Ceribell System for diagnosing and monitoring seizures and delirium in the acute care setting
- 支持 [ev_a6c1bb0b07a72072](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Subscription revenue is generated by monthly subscription fees charged to our hospital customers for use of Clarity, recorders, and our portal.
- 支持 [ev_e7e7d92a07a81c1c](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): third-party payers, including private and governmental payers, such as the Medicare and Medicaid programs, play an important role in determining the extent to which new devices will be covered.
- 支持 [ev_c9e08bbe8d84b5e7](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): monthly subscription fees charged to our hospital customers for use of Clarity, recorders, and our portal
- 支持 [ev_bb4089d40ae898d2](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): third-party payers generally currently cover and provide reimbursement for diagnostic tests using the Ceribell System

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 12 条原文）。卡脖子方面，公司自有58项专利及商业秘密保护 Ceribell System（company_controls），但部分专利来自斯坦福排他授权，存在上游依赖（company_depends）；文件同时披露政府资助发明的 Bayh-Dole 制造限制，构成另一项上游约束；唯一点名竞争对手为 Natus Medical 的 BrainWatch 产品。多节点控制方面，文件证明公司自主开发 EEG 算法（model_software）、硬件及电极设计（design）并持有专有数据/know-how（data），三个节点均明确指向同一产品 Ceribell System，制造环节亦受公司控制但受许可限制。

- 支持 [ev_ba865c830eeeb1e2](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): our patent portfolio contains 58 total issued utility patents and pending utility patent applications (excluding European validation states), and includes patents and patent applications that are solely owned by us
- 支持 [ev_60ea4babc1eb0a89](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): our patent portfolio contains 58 total issued utility patents and pending utility patent applications (excluding European validation states), and includes patents and patent applications that are solely owned by us, exclusively licensed from Stanford University, and co-owned with Stanford University
- 支持 [ev_5eec0cf57c18316a](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): In July 2025, we filed patent infringement complaints against Natus Medical Incorporated and related subsidiaries (“Natus”) with the U.S. International Trade Commission (“USITC”) and the U.S. District Court for the District of Delaware
- 支持 [ev_91ea0d50b1417a19](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): 23 patents and patent applications are directed to the Ceribell System (14 issued), 16 patents and patent applications are directed to EEG algorithms for seizure detection that run on the Ceribell System (2 issued), and 10 patents and patent applications are directed to EEG sonification (7 issued)
- 反证 [ev_5eec0cf57c18316a](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): In July 2025, we filed patent infringement complaints against Natus Medical Incorporated and related subsidiaries (“Natus”) with the U.S. International Trade Commission (“USITC”) and the U.S. District Court for the District of Delaware
- 反证 [ev_eeec2710c59209b0](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): These complaints allege that the Natus BrainWatch product infringes upon our proprietary headband and electrode designs.
- 反证 [ev_80a3983b7af19222](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): exclusively licensed from Stanford University
- 反证 [ev_1f13f76db495058a](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Our use of the foregoing exclusively licensed patents and pending patent applications is subject to the terms and conditions of the Stanford Agreement.
- 反证 [ev_485723ecd90efa9c](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): We rely on a combination of contractual provisions, confidentiality procedures, and patent, trademark, copyright, trade secret and other intellectual property laws to protect the proprietary aspects of the Ceribell System, brand, technologies, trade secrets, know-how, and data.
- 反证 [ev_a39a77aa62c46014](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): We are subject to certain manufacturing restrictions related to licensed intellectual property rights that were developed with the financial assistance of United States government grants.
- 反证 [ev_b050a290c84927c5](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Our products contain third-party open source software components and failure to comply with the terms of the underlying open source software licenses could restrict our ability to sell our products
- 反证 [ev_165e8c38e215e795](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): includes patents and patent applications that are solely owned by us, exclusively licensed from Stanford University, and co-owned with Stanford University
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 12 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。CBLL 在 10-K（2025年底）和 10-Q（2026年9月底）中分别披露了超过600家和超过700家医院部署数据，同时提供了2025年全年总收入8906万美元及2026年前三季度产品/订阅收入同比31%/29%增长的具体数字，构成可核实的采用量和付费客户证据；未发现合作伙伴公告。

- 支持 [ev_ce02fb097a2d808a](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): deployed the Ceribell System to more than 600 hospitals, ranging from top academic centers to small community hospitals
- 支持 [ev_1b7123f1a12651fb](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): the Ceribell System has been adopted by more than 700 hospitals, ranging from top academic centers to small community hospitals
- 支持 [ev_b6f0f05022a6ffaa](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): EEG recorders and EEG headbands, point in time $ 67,335 $ 50,079 EEG portal and Clarity subscriptions, over time 21,728 15,365 Total Revenue $ 89,063 $ 65,444
- 支持 [ev_c700dd1494720061](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Product revenue for the three and nine months ended September 30, 2026, increased $5.2 million and $15.1 million, or 31% and 31%, respectively, compared to the same period of fiscal year 2025. Product revenue growth was primarily driven by the addition of new customers
- 支持 [ev_a62141ad4db83259](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Subscription revenue for the three and nine months ended September 30, 2026, increased $1.5 million and $4.5 million, respectively, or 28% and 29%, respectively, compared to the same period of fiscal year 2025. Subscription revenue growth was primarily driven by the addition of new customers

### pure_play: pass

核心产品是硬件加 AI 算法的床旁脑电平台。新许可的软件提供定量脑电指标，不涉及 AI 判读，不改变本门槛。

- 支持 [ev_0ee916a511fa4063](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): By combining proprietary, highly portable and rapidly deployable hardware with sophisticated artificial intelligence

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（data、model_software、design、manufacturing）（沿用上次核实、仍在当前文件中的 12 条原文）。卡脖子方面，公司自有58项专利及商业秘密保护 Ceribell System（company_controls），但部分专利来自斯坦福排他授权，存在上游依赖（company_depends）；文件同时披露政府资助发明的 Bayh-Dole 制造限制，构成另一项上游约束；唯一点名竞争对手为 Natus Medical 的 BrainWatch 产品。多节点控制方面，文件证明公司自主开发 EEG 算法（model_software）、硬件及电极设计（design）并持有专有数据/know-how（data），三个节点均明确指向同一产品 Ceribell System，制造环节亦受公司控制但受许可限制。

- 支持 [ev_e2130e63ddee804b](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): 16 patents and patent applications are directed to EEG algorithms for seizure detection that run on the Ceribell System
- 支持 [ev_9820e2958cdcd134](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): 23 patents and patent applications are directed to the Ceribell System (14 issued)
- 支持 [ev_35e258a5380f4963](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): our proprietary headband and electrode designs
- 支持 [ev_ea43accf7cc68b3f](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): protect the proprietary aspects of the Ceribell System, brand, technologies, trade secrets, know-how, and data
- 支持 [ev_a39a77aa62c46014](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): We are subject to certain manufacturing restrictions related to licensed intellectual property rights that were developed with the financial assistance of United States government grants.
- 支持 [ev_ed469696ecc69d47](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): We have developed, and are continuing to develop, a comprehensive intellectual property portfolio related to EEG monitoring in the acute care setting, including the Ceribell System hardware and algorithms for seizure detection as well as other medical conditions.
- 支持 [ev_aef43a6c4242aaf4](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): 16 patents and patent applications are directed to EEG algorithms for seizure detection that run on the Ceribell System (2 issued)
- 支持 [ev_485723ecd90efa9c](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): We rely on a combination of contractual provisions, confidentiality procedures, and patent, trademark, copyright, trade secret and other intellectual property laws to protect the proprietary aspects of the Ceribell System, brand, technologies, trade secrets, know-how, and data.
- 支持 [ev_937e8d5d36a65631](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): We have developed, and are continuing to develop, a comprehensive intellectual property portfolio related to EEG monitoring in the acute care setting, including the Ceribell System hardware and algorithms for seizure detection
- 支持 [ev_4fed5fbd978d13b3](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): 16 patents and patent applications are directed to EEG algorithms for seizure detection that run on the Ceribell System (2 issued), and 10 patents and patent applications are directed to EEG sonification (7 issued)

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链地图：上游包括斯坦福大学独占许可证（IP 来源）、深圳裕威及越南裕威（Wearable 代工）、Ease Care/Luxen and Kersen（零部件供应）以及多家单一来源供应商；产品为 Ceribell System（一次性 Wearable 头带加 Clarity 订阅服务加记录仪），下游用户为医院客户，付款方为 Medicare/Medicaid 及商业险。财务结果方面，FY2025 及 2026 年前三季度收入（产品+31%、订阅+29至41%）与毛利润（+33至38%）持续增长，与论点关于平台商业化采用一致；运营亏损扩大与 FDA 许可和平台控制力无关，不支持也不否定论点。

- 支持 [ev_c8402ef62cad9dfd](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Product revenue growth was primarily driven by the addition of new customers and an increase in utilization of headbands and resulting headband sales, driven by continued customer education that resulted in increased awareness and adoption of our products.
- 支持 [ev_3fae57a28c479854](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Subscription revenue for fiscal year 2025 increased $6.4 million, or 41%, compared to fiscal year 2024.
- 支持 [ev_ee043f9bbd4b3967](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Gross profit $ 78,274 $ 56,750 $ 21,524 38 %
- 支持 [ev_f2f195297c426136](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Product revenue for the three and nine months ended September 30, 2026, increased $5.2 million and $15.1 million, or 31% and 31%, respectively, compared to the same period of fiscal year 2025.
- 支持 [ev_244a07870e767923](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Subscription revenue for the three and nine months ended September 30, 2026, increased $1.5 million and $4.5 million, respectively, or 28% and 29%, respectively, compared to the same period of fiscal year 2025.
- 支持 [ev_a92ea58655111301](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Gross profit $ 75,400 $ 56,631 $ 18,769 33 %

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。四个维度均有文本支撑的实质性反论：需求侧NTAP到期冲击已为当期现实（2026年9月30日），供应侧单一来源+无长期合同是结构性脆弱点，地缘政治风险虽因IEEPA裁决短期缓解但法律路径仍开放，替代威胁在报销差异化竞争和AI创新层面均有据可查。

- 反证 [ev_68db8a4b2cde6b5d](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): some of which are single-source suppliers. These components, sub-assemblies and services are critical to us, and there are relatively few alternative sources of supply.
- 反证 [ev_4e16cd67a952a165](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Our suppliers generally are not under long-term contracts with us, and may experience delays or issues, stop producing our components or sub-assemblies, increase the prices they charge us, or elect to terminate their relationships with us.
- 反证 [ev_4676e0b120416819](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): we could face a delay of several months to identify, perform appropriate testing and qualify alternative manufacturers and suppliers with regulatory authorities, as we currently have transition plans for some but not all of our manufacturers and suppliers.
- 反证 [ev_a648efe1a200d329](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): We rely on manufacturing facilities and third-party suppliers outside the United States, including in China and Vietnam, for the primary assembly and inspection of our Wearables and for a significant portion of our components. We rely on two primary contract manufacturers in China
- 反证 [ev_43fe2a724aa2e57e](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): The Clarity electrographic status epilepticus NTAP expired on September 30, 2026, and, as a result, hospitals no longer receive additional Medicare payment for eligible inpatient cases utilizing the electrographic status epilepticus Clarity algorithm, which could have an adverse effect on hospitals’ economics and, in turn, on the adoption and use of Clarity and on our pricing.
- 反证 [ev_0c08cf8735aaff41](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Once our new Clarity algorithm is no longer eligible for NTAP, the additional cost associated with the use of our products could affect our customers’ profit margin. In light of the potential additional associated cost, some of our target customers may be unwilling to adopt our products and some of our existing customers may terminate their contracts with us.
- 反证 [ev_19cd7012809dd23a](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Third-party payers are increasingly auditing and challenging the prices charged for medical products and services, with concern for upcoding, miscoding, using inappropriate modifiers, or billing for inappropriate care settings.
- 反证 [ev_9412d25e97a57cb2](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): payers continually review new and existing technologies for possible coverage and can, without notice, deny or reverse coverage for new or existing products and tests.
- 反证 [ev_f3f93ef41c9a3f09](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Other competitive products may be more widely covered or subject to different reimbursement policies and requirements, which could impact demand for our products.
- 反证 [ev_1bab3996cacf35f4](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): If we cannot innovate at the pace of our competitors, we may not be able to develop or exploit new technologies in time to remain competitive. For us to remain competitive, it is essential to be at the forefront of new technologies, including in the rapidly evolving area of AI.
- 反证 [ev_b273d789ed9aa5eb](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): This could allow our competitors to create similar products with less development effort and time and ultimately could result in a loss of product sales and revenue.
- 反证 [ev_279d3b20ee741a63](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): In February 2026, the U.S. Supreme Court invalidated the tariff program implemented under IEEPA, and in the three months ended June 30, 2026, we recognized refunds of $1.6 million for previously paid IEEPA tariffs. We do not expect future IEEPA tariff refunds to be material. The U.S. government may impose tariffs or other trade restrictions under other legal authorities, and the scope, timing, and duration of any such measures remain uncertain.
- 反证 [ev_f73c724edccb83e2](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): the Uyghur Forced Labor Prevention Act could prohibit the importation of products or components if any portion of our supply chain is determined to involve forced labor in the Xinjiang Uyghur Autonomous Region.
- 反证 [ev_866388e47ca0259f](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Although we have engaged vendors and a contract manufacturer in Vietnam to mitigate certain supply chain risks, these efforts may not be effective, may increase capital and operating costs, and could adversely affect our operating results.
- 反证 [ev_525097415ee1d09f](https://www.sec.gov/Archives/edgar/data/1861107/000119312526067238/cbll-20251231.htm) (primary-document): Labor costs in China have increased and may continue to rise, and shortages of qualified workers could further constrain production and increase costs passed on to us.
- 证伪条件：CMS对EEG监测及癫痫诊断整体报销金额实质性下调，导致医院采购Ceribell System的经济性转负
- 证伪条件：某关键单一来源供应商停产或终止合作，造成可核实的多个月生产中断
- 证伪条件：美国政府依据IEEPA以外的法律（如《国际紧急经济权力法》修订或《贸易法》301条款）对中国/越南进口商品重新加征关税，推高COGS超过可对冲水平
- 证伪条件：主要商业保险公司或Medicare在无事先通知的情况下撤销或拒绝Ceribell System的覆盖资格
- 证伪条件：Delirium Monitor新NTAP（2026年10月1日生效）未能在未来数季度内带来医院采购增长，无法抵消Clarity ESE NTAP到期的收入影响
- 证伪条件：监管机构（FDA/QMSR）因质量审查发现供应商不合规而要求产品召回

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO Chao（2026-11-03 季报签名、12-15 Form 4 职衔）和 CFO Blumberg（2026-11-03 季报签名）均确认在任；董事会主席 Robertson 在任；Iancovici 辞去的是普通董事席位，不涉及 CEO/CFO/主席职位，无未定继任；段落中未披露任何未结调查。

- 支持 [ev_1bc3c3769e7eb2ee](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): Xingjuan (Jane) Chao, Ph.D. President and Chief Executive Officer (Principal Executive Officer) Date: November 3, 2026
- 支持 [ev_f726e0c1ae27e3a3](https://www.sec.gov/Archives/edgar/data/1861107/000119312526501460/xslF345X06/ownership.xml) (primary-document): X Director 10% Owner X Officer (give title below) Other (specify below) President and CEO
- 支持 [ev_51a0f40b2841b048](https://www.sec.gov/Archives/edgar/data/1861107/000119312526445555/cbll-20260930.htm) (primary-document): By: /s/ Scott Blumberg Scott Blumberg Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_d5d449546b8e869b](https://www.sec.gov/Archives/edgar/data/1861107/000119312526163290/cbll-20260420.htm) (primary-document): Scott Blumberg has served as our Chief Financial Officer since April 2020.
- 支持 [ev_1dbf1fc4ec1b8ee8](https://www.sec.gov/Archives/edgar/data/1861107/000119312526163290/cbll-20260420.htm) (primary-document): Dr. Iancovici resigned from service on the Board on December 31, 2025.
- 支持 [ev_2799d972a0b0fd63](https://www.sec.gov/Archives/edgar/data/1861107/000119312526163290/cbll-20260420.htm) (primary-document): Ms. Robertson currently serves as the Chair of the Board.

## CCLD · complete

审查记录：`state/serenity-reviews/CCLD-claudecli-8ff399cba68355ac84da.json`

### supply_chain_map: unknown

XBRL标签揭示两个运营部门（医疗IT和医疗实践管理）及多条收入线（收入周期管理、远程患者监测、慢性病管理、集团采购服务等），但所有初级证据均为XBRL维度标签，无叙述性文字描述上游软件/数据输入供应商或命名下游客户的具体关系。

- 支持 [ev_e71301a43d8359ea](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:HealthcareITMember us-gaap:OperatingSegmentsMember 2026-01-01 2026-09-30
- 支持 [ev_e71301a43d8359ea](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:MedicalPracticeManagementMember us-gaap:OperatingSegmentsMember 2026-01-01 2026-09-30
- 支持 [ev_0e77e5c64b98b762](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:RevenueCycleManagementMember 2026-09-30
- 缺口：上游软件平台/数据供应商的具体名称及依赖程度
- 缺口：下游客户（医疗机构、医院、诊所）的命名披露
- 缺口：各业务线的具体收入金额或占比
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若初级文件披露核心平台依赖单一云/数据供应商且无法替代

### chokepoint_evidence: unknown

全部初级证据（XBRL标签和10-Q封面）中无任何供应集中度、替代壁垒或关键节点控制的叙述性证据。医疗IT软件为竞争激烈的市场，AI相关性（新闻标题提及AI合规平台）属非初级来源，不构成卡口证据。

- 缺口：公司在任何供应节点上的市场份额数据
- 缺口：替代成本或转换周期的披露
- 缺口：监管认证或独家协议形成的进入壁垒
- 证伪条件：若初级文件显示主要竞争对手（如Epic、Cerner、Oracle Health）提供同等功能产品
- 证伪条件：若客户合同含短期终止条款，说明转换成本低

### customer_dependency: unknown

初级证据仅含XBRL成员维度标签，无任何命名客户、披露的客户集中度、采用率或签约公告。无法从现有证据评估客户依赖关系。

- 缺口：命名客户或客户集中度披露（如前十大客户收入占比）
- 缺口：客户留存率或流失率数据
- 缺口：具体合同或设计胜出公告
- 证伪条件：若初级文件披露单一客户收入占比超过10%但该客户已宣布终止合同
- 证伪条件：若收入周期管理客户群整体向更大型竞争对手迁移

### pure_play: unknown

XBRL数据确认存在两个运营部门（HealthcareIT和MedicalPracticeManagement），但初级证据中无各部门的收入金额，无法量化医疗IT主题收入的集中度。公司整体从事医疗IT服务，多元化程度有限，但分部数据缺失导致无法得出最终结论。

- 支持 [ev_43f19e499af3a780](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:HealthcareITSegmentMember 2026-09-30
- 支持 [ev_6a59ff199addbd2d](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:HealthcareITMember CCLD:TechnologyEnabledBusinessSolutionsMember 2026-07-01 2026-09-30
- 缺口：各部门按季度披露的收入金额
- 缺口：AI/数字健康主题收入在总收入中的占比
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若非医疗主题的集团采购或邮件打印服务收入占总收入超过50%

### multi_node_control: partial

XBRL成员标签显示公司2025–2026年间完成多项收购（Empower Healthcare、Medsphere Systems、RevNu、MapApp），表明存在多条业务线；但初级证据中无叙述性证明这些业务资产形成连接的供应链节点，亦无协同控制的具体描述。

- 支持 [ev_9b297dea50c2e490](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:EmpowerHealthcareAndCompliancePartnersLLCMember 2026-05-15
- 支持 [ev_9b297dea50c2e490](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:MedsphereSystemsCorporationMember 2025-08-22 2025-08-22
- 支持 [ev_43f19e499af3a780](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:RevNuMember 2025-04-01 2025-04-01
- 缺口：各收购资产如何形成连接供应链节点的叙述性证明
- 缺口：节点间协同效应（如数据流、交叉销售）的量化披露
- 证伪条件：若初级文件描述各业务线独立运营、无整合路径

### earnings_validation: partial

存在带日期的实际财务数据：Q3 2026收入3372.5万美元（同比+8.6%），净利润472.7万美元，前三季度运营现金流1632.7万美元，公司已实现盈利。但当前证据包中无卡口供应链论点，故这些财务结果无法验证Serenity框架要求的集中度/卡口假设；亦无分部门利润数据。

- 支持 [ev_dd0d7694033299dd](https://data.sec.gov/api/xbrl/companyfacts/CIK0001582982.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 33,725,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_dd0d7694033299dd](https://data.sec.gov/api/xbrl/companyfacts/CIK0001582982.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 4,727,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_dd0d7694033299dd](https://data.sec.gov/api/xbrl/companyfacts/CIK0001582982.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 16,327,000 for 2026-01-01 to 2026-09-30
- 支持 [ev_dd0d7694033299dd](https://data.sec.gov/api/xbrl/companyfacts/CIK0001582982.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 31,067,000, a change of +8.6%
- 缺口：分部门收入和利润披露以验证医疗IT卡口假设
- 缺口：毛利率趋势和定价能力数据
- 缺口：现金余额（Q3 2026未在XBRL中报告）
- 证伪条件：若分部门数据显示主要盈利来源为非主题的低壁垒业务
- 证伪条件：若下季度收入增速大幅下滑至零或负值

### counter_thesis: partial

初级证据中无任何对供应端、需求端、替代路径、地缘政治或估值的系统性检验。smallCapContext显示financingRisk为false（无12个月以内耗尽现金的风险），故无需标记股权稀释风险路径。非初级新闻提及CMS改革，可能构成监管需求风险，但不可引用。整体反论评估缺乏初级来源支撑。

- 缺口：竞争对手（Epic、Oracle Health、Veeva等）夺取市场份额的披露
- 缺口：CMS/Medicare报销政策变化对收入的量化影响
- 缺口：估值倍数与同业比较
- 缺口：地缘政治或数据主权风险（若适用）
- 证伪条件：若10-Q中有具体竞争对手被命名为正在夺取客户
- 证伪条件：若主要客户因转向竞争平台而流失的具体披露

### management_governance: partial

10-Q按时提交（2026-11-05），纳斯达克挂牌，股份数量正常披露。XBRL显示存在执行主席职位。但初级证据中无管理层履历、任期、薪酬结构、董事会独立性或任何待解决调查的信息，治理质量无法从现有证据评估。

- 支持 [ev_6a25e35ef6b7b305](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): 42,548,859 shares of common stock, par value $ 0.001 per share, outstanding
- 支持 [ev_6a25e35ef6b7b305](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD Nasdaq Global Market
- 支持 [ev_43f19e499af3a780](https://www.sec.gov/Archives/edgar/data/1582982/000149315226050254/form10-q.htm) (primary-document): CCLD:ExecutiveChairmanMember 2026-09-30
- 缺口：管理层背景和任期数据
- 缺口：高管薪酬结构与股东利益一致性
- 缺口：董事会独立董事占比
- 缺口：任何SEC调查或法律纠纷的披露
- 证伪条件：若初级文件披露SEC正式调查或内部控制重大缺陷
- 证伪条件：若存在未解决的关键管理层继任问题

## CERT · complete

审查记录：`state/serenity-reviews/CERT-claude-f18c8746583167a8a53a.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图显示上游依赖第三方分包商和云基础设施提供商，通过Chemaxon等并购扩充产品线，向制药生物技术公司交付软件许可/订阅及法规咨询服务，客户关系以多年期合同为主。财务数据整体与论点一致：软件收入2025财年增长18%、2026年前三季度增长8%，总收入持续正增长，体现平台型工具的广泛采用；但服务收入在2026年Q3及前三季度分别下滑2%和3%，局部与"嵌入药物开发决策的经常性需求"论点相悖。

- 支持 [ev_1132a4fa825652dd](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Acquisition revenues include revenues from Chemaxon for the first three quarters for the year ended December 31, 2025 and the fourth quarter for the year ended December 31, 2024
- 支持 [ev_363b5ac56abe9dd9](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): fees for perpetual and term licenses for its software products, post-contract customer support (referred to as maintenance), software as a service (“SaaS”), and professional services including training and other revenue
- 支持 [ev_04ffb3b38ee7614d](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): consulting services, which may be either strategic consulting services, reporting and analysis services, regulatory writing services, or any combination of the three
- 支持 [ev_aaa6e4fd8c4d27a0](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Our business generates revenue from the sale of software products and delivery of consulting services
- 支持 [ev_c4754fd0cd97ec4b](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): A significant portion of our customer base consists of biopharmaceutical companies, and our revenue is dependent upon expenditures by these customers

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒。文件显示Certara的壁垒来自数十年积累的专有生物仿真数据集与算法（"无法轻易复制"）以及22项已授权专利，构成替代障碍，但未披露市场份额集中度数据，也未提及唯一获批产品地位。公司在数据（专有数据集）、模型软件（Simcyp等平台自主开发）、设计工具（Design Hub）、销售及咨询服务五个节点均自主运营，仅将云托管基础设施外包给第三方。

- 支持 [ev_0f121eec0c7f9c65](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): These datasets, combined with our proprietary source code and algorithms, form advanced modeling capabilities that cannot be readily replicated.
- 支持 [ev_2538c274f77af7d8](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): our patent portfolio included 22 issued patents, set to expire between November 2026 and October 2040, as well as 17 pending patent applications related to our software and technology
- 支持 [ev_41923524a1118461](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Our proprietary software products are protected by copyright and further safeguarded through the terms of our software license agreements, which limit authorized uses and prohibit activities such as reverse engineering, decompiling, or accessing source code or underlying algorithms except as expressly permitted.
- 支持 [ev_4a52b3a359a488ac](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): For over two decades, our scientists have developed and validated our biosimulation technology using data from scientific literature, laboratory research, preclinical and clinical studies.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。披露中存在已承诺履约义务（2025年底约1.478亿美元、2026年9月底约1.278亿美元）及已确认合同收入，可支持客户实际付费使用；无合作伙伴公告；未披露具体客户名称或客户/站点数量。

- 支持 [ev_f9f1f23d56f0384a](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): The unsatisfied performance obligation as of December 31, 2025 was approximately $ 147,812 . We expect to recognize approximately $ 120,743 or 81.7 % of this revenue over the next 12 months and the remainder thereafter.
- 支持 [ev_453ae31f3e4c5ba2](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): During 2025, the Company recognized revenue of $ 75,412 related to contract liabilities at December 31, 2024.
- 支持 [ev_6c9d0ef7c2774600](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): The unsatisfied performance obligations as of September 30, 2026 were $ 127,795 . We expect to recognize $ 102,427 , or 80.1 % of this revenue over the next 12 months and the remainder thereafter.
- 支持 [ev_e390f50955ef89e3](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): During the nine months ended September 30, 2026, the Company recognized revenue of $ 67,863 related to contract liabilities at December 31, 2025.

### pure_play: partial

AI 与机器学习正在融入软件和咨询业务，核心仍是生物模拟。

- 支持 [ev_6ed90a9fc23571cb](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Native AI and machine learning technologies are being incorporated across our technology and consulting services portfolios
- 缺口：AI 相关收入占比

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（data、model_software、design、sales、service）不足两个或互不相连。文件显示Certara的壁垒来自数十年积累的专有生物仿真数据集与算法（"无法轻易复制"）以及22项已授权专利，构成替代障碍，但未披露市场份额集中度数据，也未提及唯一获批产品地位。公司在数据（专有数据集）、模型软件（Simcyp等平台自主开发）、设计工具（Design Hub）、销售及咨询服务五个节点均自主运营，仅将云托管基础设施外包给第三方。

- 支持 [ev_74df508e233d6634](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Several of our biosimulation tools, including the Simcyp Simulator, incorporate proprietary datasets compiled over decades from both public and private sources.
- 支持 [ev_31cbf6b9fdaca6ac](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Our proprietary biosimulation platforms are built on biology, chemistry, and pharmacology principles with proprietary mathematical algorithms that model how medicines and diseases behave in the body.
- 支持 [ev_78168d8dc29f7932](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): software development costs, which include primarily salaries and related payroll costs and costs of independent contractors incurred during development, are capitalized
- 支持 [ev_04df684bbbc16912](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Design Hub – A compound design and tracking platform for drug discovery teams and their external collaborators that connects workflows for scientific hypotheses, candidate compound selection and computational capabilities.
- 支持 [ev_bb32f5de9f208113](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Our business generates revenue from the sale of software products and delivery of consulting services.
- 支持 [ev_70f88e4789b0c6dd](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): The Company’s primary professional services offering includes consulting services, which may be either strategic consulting services, reporting and analysis services, or any combination of the two.
- 缺口：按 Serenity 规则：自己控制的环节（data、model_software、design、sales、service）不足两个或互不相连

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。供应链图显示上游依赖第三方分包商和云基础设施提供商，通过Chemaxon等并购扩充产品线，向制药生物技术公司交付软件许可/订阅及法规咨询服务，客户关系以多年期合同为主。财务数据整体与论点一致：软件收入2025财年增长18%、2026年前三季度增长8%，总收入持续正增长，体现平台型工具的广泛采用；但服务收入在2026年Q3及前三季度分别下滑2%和3%，局部与"嵌入药物开发决策的经常性需求"论点相悖。

- 支持 [ev_b646c0873f4d02c4](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Revenues increased by $33.7 million, or 9%, to $418.8 million for the year ended December 31, 2025, as compared to the same period in 2024
- 支持 [ev_ebe9c16180a3d162](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Organic revenue $ 401,825 6 %
- 支持 [ev_4ef7c6645e7cedd6](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Software revenue increased by $27.6 million, or 18%, to $183.3 million for the year ended December 31, 2025, as compared to the same period in 2024, primarily driven by strong demand within existing customers, and expansion of relationships with existing customers
- 支持 [ev_c96926fac62a8f31](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Services revenue increased by $6.1 million, or 3%, to $235.6 million for the year ended December 31, 2025, as compared to the same period in 2024, primarily attributed to continued growth in technology-enabled services with existing and new customers
- 支持 [ev_1d177daf112d8c0e](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Total revenues increased by $4.0 million, or 4%, to $94.9 million for the three months ended September 30, 2026 as compared to the same period in 2025
- 支持 [ev_0e62623b568b1bfd](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Software revenues increased by $5.0 million, or 11%, to $48.8 million for the three months ended September 30, 2026 as compared to the same period in 2025, primarily driven by increased demand from existing customers and expanded relationships with existing and new customers
- 支持 [ev_2e195d535afcb82a](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Total revenues increased by $6.9 million, or 3%, to $282.3 million for the nine months ended September 30, 2026 as compared to the same period in 2025
- 支持 [ev_f2e24fca7c19c598](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Software revenues increased by $10.5 million, or 8%, to $147.4 million for the nine months ended September 30, 2026 as compared to the same period in 2025, primarily driven by increased demand from existing customers and expanded relationships with existing customers
- 反证 [ev_569d97d102e58778](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Services revenues decreased by $1.0 million to $46.1 million for the three months ended September 30, 2026 as compared to the same period in 2025
- 反证 [ev_52e1d57b87c2e3d4](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Services revenues decreased by $3.5 million, or 3%, to $134.9 million for the nine months ended September 30, 2026 as compared to the same period in 2025

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。上述四个维度均已被通道文本实质性触及：需求侧面临监管政策逆转与R&D支出削减的双重风险，替代威胁来自免费开源工具与内部自研，地缘政治风险集中于美国FDA政策，供应侧则体现为软件开发成本加速上升及开源许可合规敞口。

- 反证 [ev_16d154c09d3628a7](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): During the years ended December 31, 2025, 2024 and 2023, costs of $ 25,029 , $ 19,446 , and $ 13,566 , respectively, were capitalized related to software development activities.
- 反证 [ev_55d057754035991c](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Changes in government or regulatory policy, or a reversal in the trend toward increasing the acceptance of and reliance upon in silico data in the drug approval process, could decrease the demand for our products and services or lead regulatory authorities to cease use of, or recommend against the use of, our products and services.
- 反证 [ev_a37d9bbfbba515fd](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Reduction in research and development (“R&D”) spending by our customers, as well as delays in the drug discovery and development process, may reduce demand for our products and services.
- 反证 [ev_aee5505dfa6a0a5f](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): If academic institutions decide to use competitive products, develop their own biosimulation products, or reduce their exposure to biosimulation tools in general, whether as a result of change in approach or lack of funding or institutional support, familiarity with our products by the future generations of pharmacometricians and clinical pharmacologists may be diminished, which could ultimately result in a reduction in demand for our products over time.
- 反证 [ev_e4fad1d8cb9c5706](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): In the biosimulation software market, we compete with other technology companies including Mathworks, Dassault Systemes, Ansys, Simulations Plus, and NONMEM, a division of ICON. Other competitors include open-sourced solutions such as R and PK-Sim and internally developed software from biopharmaceutical companies.
- 反证 [ev_1739d6f38dd90f86](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): The market for our biosimulation products and related services for the biopharmaceutical industry is competitive and highly fragmented.
- 反证 [ev_916ad038bb688589](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000011/cert-20251231.htm) (primary-document): Some of our competitors have longer operating histories in certain segments of our industry than we do and could have greater financial, technical, marketing, R&D and other resources, and can use such resources to develop or adapt products, services or technologies that are comparable, or superior to, or could render obsolete, the products, services and technologies we offer.
- 反证 [ev_9969b1e3b1fe0c4d](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Governmental agencies throughout the world, but particularly in the United States where the majority of our customers are based, strictly regulate the biopharmaceutical development process.
- 反证 [ev_659cf512c2248c2f](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Operational disruptions, funding constraints and policy changes at the FDA and other government agencies could adversely affect regulatory activity and our business.
- 反证 [ev_464e3dde29f60ac6](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): government-led initiatives to expand direct-to-consumer discount mechanisms and other pricing programs could alter market dynamics and may indirectly affect customer research and development investment levels and priorities.
- 反证 [ev_0f0b23bc8beede35](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Uncertain macroeconomic conditions, including higher inflation, rising interest rates and instability in the financial system, trade disputes, tariffs, changes in government funding, geopolitical conflicts, and pandemics or other infectious disease outbreaks, may pose challenges to our business.
- 证伪条件：FDA或EMA正式发布指南，明确扩大对in silico/生物仿真数据在药物审批中的强制性要求，使CERT需求大幅加速增长
- 证伪条件：主要制药公司（Top 20 Biopharma）公开宣布将生物仿真外包预算削减≥20%，或将核心功能迁移至内部自研平台
- 证伪条件：R、PK-Sim或其他开源生物仿真工具获得FDA官方认可并被广泛用于NDA/BLA提交，直接替代CERT商业软件
- 证伪条件：美国政府宣布大幅削减FDA监管科学预算，导致FDA暂停或显著放缓对模型知情药物开发（MIDD）相关指南的更新与推广
- 证伪条件：CERT有机收入增速（2025年为6%）连续两个季度转负，同时主要客户流失至Simulations Plus、ICON/NONMEM或内部团队
- 证伪条件：生物制药行业并购潮导致客户数量实质性收缩，大型客户合并后将采购集中到竞争对手平台

### management_governance: partial

按 Serenity 规则：继任未定，不能评为通过。CEO Jon Resnick自2026年1月1日起在任，已由2026年11月5日10-Q签名确认；CFO John Gallagher III已离职，代理CFO Faiz Mohammed签署该10-Q，通道文件未披露永久接替人选，CFO继任悬而未决；未发现针对公司或其管理层的公开调查披露。

- 支持 [ev_db40202dcdef2c68](https://www.sec.gov/Archives/edgar/data/1827090/000110465926039372/tm261467-1_def14a.htm) (primary-document): He has served as Chief Executive Officer of Certara, Inc. since January 1, 2026.
- 支持 [ev_d6a6cd4d518d98a7](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Name: Jon Resnick Title: Chief Executive Officer (Principal Executive Officer)
- 支持 [ev_d8dd7b32e859c3e1](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Name: Faiz Mohammed Title: Interim Chief Financial Officer (Principal Financial Officer and Principal Accounting Officer)
- 反证 [ev_d8dd7b32e859c3e1](https://www.sec.gov/Archives/edgar/data/1827090/000182709026000035/cert-20260930.htm) (primary-document): Name: Faiz Mohammed Title: Interim Chief Financial Officer (Principal Financial Officer and Principal Accounting Officer)
- 反证 [ev_f2ba55c082e48a13](https://www.sec.gov/Archives/edgar/data/1827090/000110465926039372/tm261467-1_def14a.htm) (primary-document): John E. Gallagher III ​ ​ Senior Vice President and CFO
- 反证 [ev_eebef11787399a21](https://www.sec.gov/Archives/edgar/data/1827090/000110465926039372/tm261467-1_def14a.htm) (primary-document): Mr. Gallagher has served as Senior Vice President and Chief Financial Officer of the Company since April 2023.
- 缺口：Gallagher离职的具体时间及原因未披露
- 缺口：Faiz Mohammed的正式任命状态或永久CFO遴选进展未披露

## CGEM · complete

审查记录：`state/serenity-reviews/CGEM-claudecli-223387b2396793ec6926.json`

### supply_chain_map: partial

证据显示Cullinan依赖第三方CMO生产候选药物，上游为合同制造商和关键试剂供应商，产品为T细胞接合器（CLN-978、CLN-049、velinotamig、zipalertinib），下游为自身免疫疾病和癌症患者群体。但无具体CMO名称或供应商关系披露，供应链图谱不完整。

- 支持 [ev_aedb7c554309cb83](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): We do not currently own any facility that may be used as our clinical-scale manufacturing and processing facility and must currently rely on outside vendors to manufacture our product candidates.
- 支持 [ev_c3ee8399b2a51ff2](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (sec-8k): a clinical-stage biopharmaceutical company accelerating potential first- or best-in-class, disease-modifying T cell engagers in autoimmune diseases and cancer
- 支持 [ev_caf666055d8ebec5](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): raw materials and components used in the manufacturing process, particularly those for which we have no other source or supplier, may not be available
- 缺口：具体合同制造商（CMO）名称
- 缺口：关键原料供应商身份
- 缺口：供应链各节点的地理分布
- 证伪条件：发现Cullinan已建立自有生产设施
- 证伪条件：公开披露的具体CMO合同

### chokepoint_evidence: unknown

Cullinan是临床阶段药物开发商，无证据显示其在任何供应链节点拥有供应集中度或替代壁垒。专利相关段落均为通用风险因素语言，不构成瓶颈证据。T细胞接合器领域有多家竞争者。

- 缺口：任何供应集中度数据
- 缺口：独家制造工艺或不可替代技术证据
- 缺口：市场份额或竞争格局量化数据
- 证伪条件：发现Cullinan拥有某种独有且难以替代的技术平台
- 证伪条件：证据显示其候选药物在靶点上具有不可绕开的专利壁垒

### customer_dependency: unknown

临床阶段公司，无商业化产品，无客户收入。Zipalertinib与Taiho合作属合作伙伴关系但尚未获批销售。Genrix为velinotamig的许可方而非客户。无任何下游采购方的披露。

- 缺口：商业客户或支付方的采纳证据
- 缺口：上市后产品的处方或采购数据
- 缺口：保险覆盖或报销确认
- 证伪条件：zipalertinib获FDA批准并产生商业销售
- 证伪条件：任何产品获得医院或支付方采纳的披露

### pure_play: partial

公司明确聚焦于T细胞接合器用于自身免疫疾病和癌症，属纯粹的临床阶段生物制药公司。但无收入可衡量主题敞口，且zipalertinib（EGFR抑制剂）并非TCE，显示一定程度的治疗领域多元化。

- 支持 [ev_72ee89875616cad2](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (primary-document): Cullinan Therapeutics, Inc. (Nasdaq: CGEM) is a biopharmaceutical company developing potential first- or best-in-class, disease-modifying T cell engagers for autoimmune diseases and cancer.
- 支持 [ev_c3ee8399b2a51ff2](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (sec-8k): we remain focused on strengthening our leadership position in the T cell engager space
- 缺口：收入分部数据（尚无收入）
- 缺口：各管线资源分配的量化信息
- 证伪条件：公司收购非TCE资产导致主题稀释
- 证伪条件：zipalertinib收入占比远超TCE管线

### multi_node_control: unknown

无证据显示Cullinan控制供应链中两个或更多相连节点。公司依赖外部CMO制造，仅持有候选药物的知识产权许可，不控制上游原料或下游分销。

- 缺口：自有制造能力证据
- 缺口：垂直整合的披露
- 缺口：对上游供应或下游渠道的控制证据
- 证伪条件：Cullinan收购CMO或建立自有生产能力
- 证伪条件：公司建立自有销售团队并控制分销渠道

### earnings_validation: unknown

准备阶段公司，零收入符合预期。Q3 2026净亏损$49.4M，现金及投资$313.8M，管理层预计运营资金可支撑至2029年。研发支出从$42.0M降至$40.2M显示支出可控。现金充裕可支持当前临床里程碑推进，但无收入验证。

- 支持 [ev_d2b5d503e73c1659](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (primary-document): Research and development $ 40,169 $ 41,968 $ 126,729 $ 144,457 General and administrative 12,431 13,627 36,822 41,932 Total operating expenses 52,600 55,595 163,551 186,389
- 支持 [ev_d2b5d503e73c1659](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (primary-document): Cash, cash equivalents, investments, and interest receivable $ 313,813 $ 438,960 Total assets $ 322,559 $ 448,374
- 缺口：商业收入数据（预计在产品获批后才有）
- 缺口：具体里程碑付款时间表
- 缺口：引用不存在或原文无法匹配
- 证伪条件：现金烧完速度大幅加快导致runway低于12个月
- 证伪条件：关键临床试验失败迫使重大战略调整

### counter_thesis: partial

已识别多项风险：1）CLN-617已因临床数据审查后终止开发；2）依赖第三方CMO制造；3）TCE领域竞争者众多；4）zipalertinib NDA尚待审批（PDUFA日期2027年2月27日）。但缺乏对具体竞争对手市场份额、替代疗法进展的量化分析。现金runway至2029年，无近期融资风险。

- 支持 [ev_fda22f8683b98c77](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): In November 2025, after a review of the emerging clinical data in patients with advanced solid tumors, Cullinan decided not to pursue further development of CLN-617.
- 支持 [ev_aedb7c554309cb83](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): Our anticipated reliance on a limited number of third-party manufacturers exposes us to a number of risks
- 支持 [ev_2f28eeb451dfa0f2](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (primary-document): An NDA for zipalertinib monotherapy for relapsed EGFR ex20ins NSCLC remains under review with a Prescription Drug User Fee Act target action date of February 27, 2027.
- 反证 [ev_fda22f8683b98c77](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): Cullinan decided not to pursue further development of CLN-617. In connection with the decision not to pursue further development of CLN-617, the Company notified MIT of its decision to terminate the MIT License Agreement.
- 缺口：TCE领域具体竞争对手管线进展对比
- 缺口：zipalertinib对比其他EGFR ex20ins抑制剂的竞争分析
- 缺口：估值倍数与同行对比
- 缺口：地缘政治风险评估（Genrix中国合作）
- 证伪条件：CLN-978或CLN-049关键试验失败
- 证伪条件：zipalertinib NDA被FDA拒绝
- 证伪条件：竞争对手TCE药物率先获批并占领市场
- 证伪条件：Genrix合作因中国监管变化受阻
- 证伪条件：现金消耗超预期导致被迫稀释融资

### management_governance: partial

CEO Nadim Ahmed在8-K中发表声明显示在任。内部控制截至2025年12月31日被评估为有效。无公开调查或继任问题披露。但缺乏管理团队履历、董事会独立性、高管变动历史等详细治理信息。

- 支持 [ev_49ad8cffcc01a3f7](https://www.sec.gov/Archives/edgar/data/1789972/000119312526099362/cgem-20251231.htm) (primary-document): Based on the results of its evaluation, management has concluded that our internal control over financial reporting was effective as of December 31, 2025
- 支持 [ev_c3ee8399b2a51ff2](https://www.sec.gov/Archives/edgar/data/1789972/000119312526454408/cgem-ex99_1.htm) (sec-8k): said Nadim Ahmed, President and CEO of Cullinan Therapeutics.
- 缺口：管理团队完整履历和行业经验
- 缺口：董事会构成和独立性详情
- 缺口：高管薪酬结构
- 缺口：近期高管变动记录
- 证伪条件：CEO或关键高管离职
- 证伪条件：内部控制重大缺陷披露
- 证伪条件：监管调查或公司治理诉讼

## CLPT · complete

审查记录：`state/serenity-reviews/CLPT-claudecli-4e23a81e2f724de71f58.json`

### supply_chain_map: partial

FDA获批记录确认公司生产ClearPoint神经外科导航系统及Maestro脑模型，提供了产品层面的证据；季度收入数据确认商业化状态。但证据中不包含上游原材料/零部件供应商，也未披露下游具体客户或医疗机构关系，供应链图谱仅有产品节点，首尾两端均缺失。

- 支持 [ev_0cf8a6be61fe54b6](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K243657) (fda-ai-device-list): Device: ClearPoint System (Software Version 3.0). Final decision date: 01/24/2025.
- 支持 [ev_493d92a5cb1f3238](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K213645) (fda-ai-device-list): Device: ClearPoint Maestro Brain Model. Final decision date: 08/08/2022.
- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 12,075,000 for 2026-07-01 to 2026-09-30
- 缺口：上游原材料及零部件供应商名称与集中度
- 缺口：下游客户（医院/手术中心）名单及关系深度
- 缺口：分销渠道结构
- 证伪条件：证据显示公司从第三方采购关键部件且有多个可替代供应商
- 证伪条件：证据显示下游客户高度分散且无长期合同

### chokepoint_evidence: unknown

三份FDA记录仅证明产品已通过监管批准，明确声明不能用于建立竞争护城河的结论。证据中完全没有市场份额数据、全球竞争系统数量、或客户再认证所需时间等信息，无法评估是否存在实质性卡喉点。

- 缺口：全球神经外科导航市场竞争者数量及份额
- 缺口：竞争产品替代所需再认证周期
- 缺口：关键技术或原料的供给集中度数据
- 证伪条件：证据显示多家竞争厂商已获同类FDA许可且装机基数相当
- 证伪条件：证据显示医院可在数月内切换至替代平台

### customer_dependency: unknown

全部四份证据均未披露任何客户名称、医院合同、装机台数或采用数据。FDA记录明确声明不能用于建立客户依赖关系的结论。营收数字仅说明存在商业交易，但无法识别具体购买方或依赖程度。

- 缺口：已披露客户或合作医院名单
- 缺口：装机台数与复购/耗材收入比例
- 缺口：单一客户营收集中度披露
- 证伪条件：证据显示某主要客户终止合同或转向竞争平台

### pure_play: unknown

三项FDA获批设备均属神经外科导航领域，结合正增长的季度营收，提示公司业务聚焦于该细分市场；但证据中无任何业务分部拆分，无法量化主题收入占比，也无法排除其他非相关业务的贡献。

- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 12,075,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_0cf8a6be61fe54b6](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K243657) (fda-ai-device-list): Manufacturer: ClearPoint Neuro, Inc.. Device: ClearPoint System (Software Version 3.0).
- 缺口：按业务分部拆分的营收结构
- 缺口：非神经外科业务（如有）的收入占比
- 缺口：引用不存在或原文无法匹配
- 证伪条件：证据显示公司有占营收重大比例的非神经外科业务分部

### multi_node_control: unknown

证据仅显示公司持有多项已获批的AI医疗设备，但这些设备均属同一产品平台（ClearPoint系统软件迭代版本）加一个脑模型，未提供任何关于公司是否控制供应链多个独立节点（如原材料、制造、服务）的信息。

- 缺口：公司是否自制关键零部件或控制原材料供应的证据
- 缺口：服务/耗材节点是否由公司独立控制
- 证伪条件：证据显示公司完全依赖外部供应商完成生产，自身仅控制软件节点

### earnings_validation: partial

Q3 2026实际营收$12.075M，同比增长36.3%，提供了商业化进展的有时间戳的正面证据。但单季净亏损$746万、经营现金流出$2010万，当前现金$4618万仅够约2个季度的经营消耗，财务状况对命题构成实质性压力，尚不能将营收增长与可持续盈利路径挂钩。

- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 12,075,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 8,861,000, a change of +36.3%.
- 反证 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -7,460,000 for 2026-07-01 to 2026-09-30
- 反证 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -20,100,000 for 2026-07-01 to 2026-09-30
- 缺口：毛利率及其趋势
- 缺口：盈利路径与时间表披露
- 缺口：经营现金流出的季度趋势（是否为一次性偏高）
- 证伪条件：证据显示营收环比下降或毛利率持续恶化

### counter_thesis: partial

经营现金流出$2010万对比现金余额$4618万，隐含约2季度左右的现金跑道，融资压力是可识别的反命题路径（稀释性融资风险）。但证据中不包含竞争对手夺取市场份额、客户流失、替代技术出现或地缘政治风险的具体事实，需求侧和替代路径的压力测试无法完成。

- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 46,184,000 for as of 2026-09-30
- 支持 [ev_21184933340c1670](https://data.sec.gov/api/xbrl/companyfacts/CIK0001285550.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -20,100,000 for 2026-07-01 to 2026-09-30
- 缺口：竞争对手产品获批及市场份额数据
- 缺口：客户流失或合同不续签证据
- 缺口：替代技术（如机器人手术）的渗透率数据
- 缺口：地缘政治暴露（供应链或客户地域）
- 证伪条件：证据显示某竞争系统在主要市场已取得主导地位
- 证伪条件：证据显示主要客户转向替代平台

### management_governance: unknown

全部四份证据均未包含任何关于管理层构成、董事会独立性、高管更迭、股权激励结构或未决调查的信息，无法对治理状况作出任何评估。

- 缺口：管理层及董事会成员披露
- 缺口：CEO/CFO任期及历史
- 缺口：是否存在未决监管调查或诉讼
- 证伪条件：证据显示存在未解决的SEC调查或高层意外离职

## CV · complete

审查记录：`state/serenity-reviews/CV-claude-7d9c23178c66d23e2a06.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图：上游为Largan（镜头模组）、Toshiba（CMOS传感器）、Moai/Speedbridge（ASIC）及Canon（新CMOS研发）等亚洲单一来源供应商；产品为CapsoCam Plus胶囊内窥镜（含AI病理检测算法和CapsoCloud平台）；下游为美国医疗机构、国际分销商（Aureliance为EU主要代理）以及Medicare/CMS报销体系。财务结果方向与"AI产品采用推动收入增长"论点一致：FY2025总收入同比+15%、胶囊销量+15%，前九个月2026收入$10.0M较上年$9.6M小幅增长；但文件将收入增长归因于胶囊销量和价格提升，均未直接点名AI功能的具体采用率，论点的AI-specific归因部分在原文中缺乏支撑。

- 支持 [ev_136e5c0c083edafa](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): our lens modules are sourced from Largan, a single supplier based in Taiwan who we have an over 17-year relationship with
- 支持 [ev_8420a2de61a1dcc6](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): our CMOS image sensors are sourced from Toshiba, a single supplier based in Japan who we have an over 11-year relationship with
- 支持 [ev_bf57007ae9f461e8](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): our ASICs are sourced from Moai/Speedbridge, suppliers based in Taiwan who we have, respectively, an over 11-year and 6-year relationship with
- 支持 [ev_18d34404d80f22fa](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): the design development of the new CMOS under the development agreement with Canon Inc.
- 支持 [ev_d3baad424d248e90](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We generate (i) product revenue from the sale of CapsoCam capsules, (ii) service revenue from the provision of reading services for videos, and (iii) product or service revenue depending on which video delivery option is utilized by the customer to download and view capsule videos (CapsoCloud or CapsoView).
- 支持 [ev_fb8eda1ee282d96c](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We plan to continue investing to (i) improve the pathology-detection and classification accuracy and the scope of our AI algorithms and (ii) apply AI, including large language models, to streamline the diagnostic and medical-report-generation processes, which in turn improves the efficiency and effectiveness of our healthcare provider customers.
- 支持 [ev_a178324d40af8d2f](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): We depend on Aureliance, our authorized agent and importer in the EU and EEA for a significant portion of our revenue.
- 支持 [ev_3f1ee2d1cddf108b](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): CMS currently reimburses properly submitted reimbursement claims for most capsule endoscopies utilizing our small bowel CapsoCam Plus capsule.

### chokepoint_evidence: unknown

按 Serenity 规则：证据显示公司依赖别人的瓶颈，不能证明公司自己控制瓶颈。文件段落全部集中于专利与知识产权风险披露：公司拥有涵盖摄像头、图像传感器、胶囊检测、电源控制等组件的自有专利（company_controls），同时依赖第三方许可引入专利，并面临第三方封锁专利和共有专利失控的风险（company_depends）；未命名任何具体竞争对手，也未披露市场份额、唯一供应或客户集中度证据。公司自行申请专利（设计节点，inHouse true），同时从第三方取得授权（设计节点，inHouse false）；制造、销售、服务等其他节点在所提供段落中均无明确描述。

- 反证 [ev_83d26bc30e056b54](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): These patents protect our inventions relating to camera, image sensor, display and imaging system, capsule detection, power source control, and other key and ancillary components of our products. We rely on these patents to prevent others from using, developing, manufacturing and selling competing products or solutions or infringing on our proprietary rights.
- 反证 [ev_126088893859caff](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We rely on a combination of contractual provisions, confidentiality procedures, and patent, trademark, copyright, trade secret and other intellectual property laws to protect the proprietary aspects of our brands, technologies, trade secrets, know-how, and data.
- 反证 [ev_f39b405f2792116c](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We also seek to protect our proprietary position by acquiring or in-licensing relevant issued patents or pending patent applications or other intellectual property or proprietary rights from third parties.
- 反证 [ev_6cdc79a11de6967c](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): Third parties may have blocking patents that could prevent us from importing, using, manufacturing, and/or commercializing our own products or services, or otherwise practicing our own technology.
- 反证 [ev_837a62a6a4bc3e19](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): Some of our patents and patent applications are or may in the future be co-owned with third parties. If we are unable to obtain an exclusive license to any such third- party co-owners’ interest in such patents or patent applications, such co-owners may be able to license their rights to other third parties, including our competitors
- 缺口：按 Serenity 规则：证据显示公司依赖别人的瓶颈，不能证明公司自己控制瓶颈

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了AI Highlights已在美国和欧盟商业化，2025年客户留存率约90%，单一国际分销商（Customer A）占季度收入11%为具名付费客户，另有与多家GPO签订的渠道协议（成员可选择性采购，不保证用量）及合同医生安排。存在单一客户和单一产品的收入集中风险。

- 支持 [ev_799ddc3e3f48ca48](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): we were able to secure a high customer retention rate of approximately 90% for 2025
- 支持 [ev_958e7455be11e988](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): AI Highlights, our AI-assisted reading tool for the CapsoCam Plus system which is available for both adults and pediatric patients aged two and older, is now commercialized in EU and the US
- 支持 [ev_f7165cbe70acbc9d](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): a single international distributor (Customer A in a table below)
- 支持 [ev_289ec66536fefe26](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): Customer A Revenues, customer concentration risk Three Months Ended September 30, 2026 11 % Nine Months Ended September 30, 2026 11 %
- 支持 [ev_2335dba9b3c4387b](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We have entered into agreements with several GPOs, which are organizations that leverage the collective purchasing power of their members, such as hospitals, clinics, and other healthcare providers, to negotiate favorable pricing and terms for medical products and services
- 支持 [ev_c4065ae3d7600ea8](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We contract directly or indirectly with physicians to provide remote reading services to certain customers

### pure_play: partial

公司披露除少量视频阅读服务收入外，收入均来自胶囊及相关视频交付选项，业务集中于胶囊内镜体系。

- 支持 [ev_cca838a787e7340f](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): To date, with limited exception for capsule video reading service revenues, all our revenue is generated from the sale of our CapsoCam Plus capsules to our customers (classified as product revenue) and the use of CapsoCloud or CapsoAccess (together with CapsoView) as the customer selected capsule video delivery option for (i) streaming the capsule videos (via CapsoCloud) for clinician review (classified as service revenue) or (ii) downloading the capsule videos (via CapsoAccess and CapsoView) for clinician review (classified as product revenue).
- 缺口：各产品及服务的具体收入占比
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：非胶囊内镜业务收入占比显著上升

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（design）不足两个或互不相连。文件段落全部集中于专利与知识产权风险披露：公司拥有涵盖摄像头、图像传感器、胶囊检测、电源控制等组件的自有专利（company_controls），同时依赖第三方许可引入专利，并面临第三方封锁专利和共有专利失控的风险（company_depends）；未命名任何具体竞争对手，也未披露市场份额、唯一供应或客户集中度证据。公司自行申请专利（设计节点，inHouse true），同时从第三方取得授权（设计节点，inHouse false）；制造、销售、服务等其他节点在所提供段落中均无明确描述。

- 支持 [ev_6df7dd2c7789da03](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): We generally seek to protect our proprietary position by filing patent applications that are important to our business.
- 缺口：按 Serenity 规则：自己控制的环节（design）不足两个或互不相连

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图：上游为Largan（镜头模组）、Toshiba（CMOS传感器）、Moai/Speedbridge（ASIC）及Canon（新CMOS研发）等亚洲单一来源供应商；产品为CapsoCam Plus胶囊内窥镜（含AI病理检测算法和CapsoCloud平台）；下游为美国医疗机构、国际分销商（Aureliance为EU主要代理）以及Medicare/CMS报销体系。财务结果方向与"AI产品采用推动收入增长"论点一致：FY2025总收入同比+15%、胶囊销量+15%，前九个月2026收入$10.0M较上年$9.6M小幅增长；但文件将收入增长归因于胶囊销量和价格提升，均未直接点名AI功能的具体采用率，论点的AI-specific归因部分在原文中缺乏支撑。

- 支持 [ev_4cf86f5e44cc1a39](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): Revenue $ 13,554 $ 11,756 $ 1,798 15 %
- 支持 [ev_0cdd7d0e8eed5fc7](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): The primary driver for our revenue growth was an increase in the number of CapsoCam Plus capsules sold: a period-over-period increase of 15% for the years ended December 31, 2025 and 2024.
- 支持 [ev_28a959031c91f123](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): United States (medical practice, clinic, and hospital customers): Products (capsules and capsule reading devices) $ 9,741 $ 8,302 Services (cloud-based video delivery and reading services) 916 780
- 支持 [ev_a89d55c8f28fa8d9](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): Total revenue $ 3,568 $ 3,538 $ 10,003 $ 9,636
- 支持 [ev_db55e0a126e1b4e9](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): 13% increase in the number of CapsoCam Plus capsules sold internationally supported by 3% increase in average selling prices for international customers
- 支持 [ev_6e66ab3c856b89bc](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): For the three months ended September 30, 2026 and 2025, international sales accounted for 24% and 22% of total revenue. For the nine months ended September 30, 2026 and 2025, international sales accounted for 25% and 22% of total revenue.

### counter_thesis: partial

已有公司特定的上游单一来源和亚洲集中事实，可构成供应及地缘政治反论点；但需求、替代和估值尚未获得充分证据，不能视为完整压力测试。

- 支持 [ev_e76ec619c99e994a](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000010/cv-20251231.htm) (primary-document): For example, the single source suppliers of our lens modules and ASICs are located in Taiwan and the single source supplier of our CMOS image sensors is located in Japan.
- 缺口：竞争产品的实际替代情况和客户需求趋势
- 缺口：台湾及日本供应中断的备用方案
- 缺口：估值、预期增长和融资条件
- 证伪条件：上游供应中断导致无法履约
- 证伪条件：竞争方案取得客户并压低价格
- 证伪条件：需求增长低于估值隐含预期

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO王康怀（Johnny Wang）和主要财务负责人David Garcia均于2026年11月12日季报上签字在任；无任何披露的调查；内控重大缺陷整改尚未完成，董事会采用三年分届制，另有CEO无雇佣合同、IPO前六名董事集体辞任等治理风险点。

- 支持 [ev_38d1c2ed7d95911b](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000013/cv-20260427.htm) (primary-document): Kang Huai (Johnny) Wang 69 President, and Chief Executive Officer, Director (Principal Executive Officer) David Garcia 52 Senior Vice President, Finance (Principal Financial Officer and Principal Accounting Officer)
- 支持 [ev_93d0f8a201e5d121](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm) (primary-document): By: /s/ Kang-Huai (Johnny) Wang Kang-Huai (Johnny) Wang President and Chief Executive Officer (Principal Executive Officer) Date: November 12, 2026 By: /s/ David Garcia David Garcia Senior VP of Finance (Principal Financial Officer and Principal Accounting Officer)
- 支持 [ev_376602a01bf4cd0e](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000013/cv-20260427.htm) (primary-document): Kang-Huai (Johnny) Wang is a co-founder, a member of our board of directors, and has served as President and Chief Executive Officer since November 2024.
- 支持 [ev_d187893891086b88](https://www.sec.gov/Archives/edgar/data/1378325/000137832526000013/cv-20260427.htm) (primary-document): David Garcia joined CapsoVision as a Senior Vice President of Finance in November 2025. He oversees the company’s financial strategy, planning, and operations.

## DCTH · complete

审查记录：`state/serenity-reviews/DCTH-claudecli-a85b2c1a6a63750f3e5d.json`

### supply_chain_map: unknown

证据显示下游节点（33个活跃治疗中心）和产品层（HEPZATO KIT美国市场、CHEMOSAT欧洲市场），但上游原材料投入（马法兰原料药来源、器械组件供应商）完全缺失，供应链全图无法构建。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Currently 33 active treatment centers
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): CHEMOSAT ® revenue of $2.4 million, compared to $1.3 million in the third quarter of 2025
- 缺口：上游原料药（马法兰）供应商身份及集中度
- 缺口：器械组件（灌注系统/过滤器）的制造商和地理分布
- 缺口：治疗中心采购合同或正式客户关系披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若上游原料药来自单一供应商且存在中断风险，将削弱供应链韧性评估

### chokepoint_evidence: unknown

证据中无任何关于供应集中度、替代壁垒或竞争者稀缺性的描述。PHP技术的专有性未在证据中量化，无法判断是否构成卡脖子节点。

- 缺口：全球PHP/肝脏灌注治疗竞争格局（竞争器械、同类疗法数量）
- 缺口：HEPZATO技术的专利范围和到期时间
- 缺口：替代疗法的临床切换成本和监管壁垒
- 证伪条件：若存在已获批的同类PHP竞品或化疗直接灌注替代方案，将使卡脖子论点失效

### customer_dependency: partial

证据披露了33个活跃治疗中心作为下游客户群，并显示HEPZATO体量同比增长约72%，说明客户实际采用在增加；但无单一治疗中心名称、合同条款或采购集中度披露，依赖结构不明确。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Currently 33 active treatment centers
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Approximately 72% growth in HEPZATO volume in the third quarter 2026 compared to the third quarter 2025
- 缺口：具体治疗中心名称或医院系统合作方
- 缺口：单一客户营收集中度（是否有客户超过10%营收）
- 缺口：采购协议或长期合同披露
- 证伪条件：若单一大型医院系统流失导致中心数量下降，将证伪当前增长依赖假设

### pure_play: pass

全部营收仅来自HEPZATO KIT和CHEMOSAT两款PHP产品，无其他业务板块，对介入肿瘤学/肝脏癌症治疗的主题敞口接近100%。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Revenue in the quarter includes sales of $32.7 million of HEPZATO in the U.S. and $2.4 million of CHEMOSAT in Europe
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): an interventional oncology company focused on the treatment of primary and metastatic liver cancers
- 证伪条件：若公司完成非癌症业务并购，将稀释主题敞口

### multi_node_control: partial

HEPZATO KIT由药物（马法兰）和灌注器械两部分构成，公司同时拥有美国市场器械与药物的商业化权利，暗示对至少两个相邻节点的控制；但证据中未明确描述公司自主制造两个节点还是外包代工，无法确认多节点实际控制。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): pending FDA agreement, completion of ongoing preclinical development of an oxaliplatin-based PHP product by mid-2027
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Total HEPZATO KIT and CHEMOSAT revenue to range from $115 million to $117 million
- 缺口：HEPZATO KIT器械组件是否由公司自主制造或委托代工
- 缺口：马法兰原料药供应方式（自产/独家许可/开放采购）
- 缺口：公司是否控制配方开发、器械生产和商业配送三个节点
- 证伪条件：若器械组件外包给第三方制造商且无排他协议，则多节点控制论点不成立

### earnings_validation: unknown

证据提供了截至2026年9月30日的实际季度财务数据：营收3510万美元（同比+70.7%），净利润700万美元，毛利率89%，经营现金流正，现金1.043亿美元无债务，全年营收指引上调至1.15-1.17亿美元。财务数据充分支持增长期公司的盈利验证。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Total revenue of $35.1 million, compared with $20.6 million in the third quarter of 2025
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Gross margins of 89%, compared to 87% in the third quarter of 2025
- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): Cash and investments of $104.3 million as of September 30, 2026; and no debt
- 支持 [ev_72d44d94878a56e6](https://data.sec.gov/api/xbrl/companyfacts/CIK0000872912.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 35,102,000 for 2026-07-01 to 2026-09-30
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若下季度营收低于指引下限1.15亿美元，将表明增长动能放缓

### counter_thesis: unknown

证据中无竞争对手、替代疗法、供应中断风险、监管风险或地缘政治风险的任何披露。融资风险不存在（现金充足、无债务、经营现金流正），但需压力测试需求侧（医保报销覆盖范围、治疗中心扩张上限）和竞争侧（新兴肝脏灌注疗法、全身免疫治疗替代）均无证据。

- 缺口：竞争格局：同类PHP竞品或肝脏定向治疗替代方案
- 缺口：医保/报销壁垒：Medicare/Medicaid覆盖状态及覆盖率变化风险
- 缺口：治疗中心增长天花板：美国适用中心总规模估算
- 缺口：地缘政治风险：CHEMOSAT欧洲业务的监管或市场准入风险
- 证伪条件：若出现已获批的竞品PHP系统或免疫疗法在肝转移癌领域取得显著优势的临床数据，将构成需求替代威胁

### management_governance: partial

证据仅提及CEO Gerard Michel一人，并有其对公司商业进展的正面表态；无董事会构成、独立性、股权激励结构、管理层变动或任何治理问题的披露。信息不足以充分评估治理质量。

- 支持 [ev_7c95a012a6fd35de](https://www.sec.gov/Archives/edgar/data/872912/000162828026071894/dcth-q32026erex991.htm) (sec-8k): said Gerard Michel, Chief Executive Officer of Delcath Systems
- 缺口：董事会独立董事比例及委员会构成
- 缺口：高管薪酬结构与绩效挂钩情况
- 缺口：近期高管或董事变动记录
- 缺口：是否存在未披露的监管调查或法律纠纷
- 证伪条件：若SEC披露显示存在未解决的证券调查或关联方交易问题，将使治理评级降为fail

## DDD · complete

审查记录：`state/serenity-reviews/DDD-claudecli-11f2f33dff8277d6d4c1.json`

### supply_chain_map: unknown

证据中仅有财务数字，未披露上游原材料投入、公司具体产品线或下游客户关系，无法绘制供应链图谱。

- 缺口：上游原材料或耗材供应商描述
- 缺口：具体产品类别及技术规格
- 缺口：下游客户群体或终端市场说明
- 证伪条件：若证据显示公司仅为系统集成商且无专有原材料节点，则供应链地位大幅下降

### chokepoint_evidence: unknown

无任何关于供应集中度、替代壁垒或市场份额的具体证据；FDA 器械登记仅证明产品已获清关，不能作为卡脖子节点依据。

- 缺口：全球市场份额数据
- 缺口：替代供应商名单及替换周期
- 缺口：关键投入品的集中度信息
- 证伪条件：若市场上存在多家具有同等能力的 3D 打印系统供应商，则不存在卡脖子节点

### customer_dependency: unknown

证据未披露任何具名客户、设计定点或采购协议，无法判断超大规模云厂商或其他核心客户的依赖程度。

- 缺口：具名客户或行业客户群披露
- 缺口：设计定点/框架协议公告
- 缺口：客户集中度（前五大客户收入占比）
- 证伪条件：若客户名单高度分散且无任何单一客户超过 10%，则下游依赖论据减弱

### pure_play: unknown

证据仅包含合并口径财务数据，未披露业务板块细分或主题收入占比，无法评估增材制造主题的纯粹性。

- 缺口：业务分部收入拆分
- 缺口：非核心业务或服务收入占比
- 缺口：战略重心声明
- 证伪条件：若超过 50% 收入来自与增材制造无关的服务或其他硬件，则纯粹度大幅折扣

### multi_node_control: unknown

证据中无任何关于公司控制多个供应链节点的描述，无法验证垂直整合程度。

- 缺口：公司在供应链中控制的具体节点列表
- 缺口：上下游整合并购记录
- 缺口：材料-设备-软件垂直整合说明
- 证伪条件：若公司外购全部核心耗材且无上游产能，则多节点控制不成立

### earnings_validation: partial

存在有日期的实际财务数据：季度收入 9930 万美元且同比增长 8.8%，显示商业化营收真实存在；但净亏损 3354 万美元、经营活动现金流年初至今为 -1750 万美元，说明盈利能力尚未建立，论点未获充分验证。

- 支持 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 99,304,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 91,249,000, a change of +8.8%
- 支持 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 91,339,000 for as of 2026-09-30
- 反证 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -33,535,000 for 2026-07-01 to 2026-09-30
- 反证 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -17,502,000 for 2026-01-01 to 2026-09-30
- 缺口：毛利率及分部利润率趋势
- 缺口：管理层对盈亏平衡时间表的指引
- 缺口：经营现金流转正路径
- 证伪条件：若未来季度收入增速逆转或现金消耗加速，则论点失效

### counter_thesis: partial

持续净亏损与负经营现金流是已有证据中可量化的反向风险；但供应端竞争者、需求侧替代路径、地缘政治敞口及估值分析均无任何证据覆盖，反论检验极不完整。

- 支持 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -33,535,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_692a6ffe50e90fb5](https://data.sec.gov/api/xbrl/companyfacts/CIK0000910638.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -17,502,000 for 2026-01-01 to 2026-09-30
- 缺口：具名竞争对手及其市场份额动态
- 缺口：替代技术（传统制造、其他增材技术）的威胁
- 缺口：地缘政治敞口（供应链/客户地域）
- 缺口：当前估值倍数与历史或同类公司对比
- 证伪条件：若出现具名竞争对手抢占份额的披露，或客户流失证据，则反论成立

### management_governance: unknown

证据中无任何关于管理层构成、董事会独立性、高管更迭、调查或继任计划的信息。

- 缺口：CEO/CFO 任期及背景
- 缺口：董事会独立董事占比
- 缺口：是否存在未决调查或重大诉讼
- 缺口：激励薪酬结构
- 证伪条件：若存在未披露的 SEC 调查或重大高管离职，则治理评级降为 pending/fail

## DROR · complete

审查记录：`state/serenity-reviews/DROR-claudecli-a3a42148dd323a665f38.json`

### supply_chain_map: unknown

证据仅描述了公司产品类型（AI正畸平台）和目标消费市场，未披露任何上游原材料供应商、组件采购或下游具名客户关系，供应链图谱无法完整构建。

- 支持 [ev_8f7fc839663c3e04](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): manufacturing and distribution of orthodontic medical devices or platforms for consumer use
- 缺口：Upstream material and component suppliers
- 缺口：Named downstream customers or distribution partners
- 缺口：Bill of materials or procurement disclosures
- 缺口：引用不存在或原文无法匹配
- 证伪条件：A disclosed fact showing no supply sourcing agreements exist or that the company lacks manufacturing capability

### chokepoint_evidence: unknown

证据中完全不存在供应集中度、替代壁垒或关键节点控制的相关信息；公司属于消费者正畸设备领域，与半导体/光子学供应链瓶颈无关，AI平台标签本身不足以支撑此门槛。

- 缺口：Supply concentration data for any critical orthodontic input
- 缺口：Substitution barriers or switching cost evidence
- 缺口：Market share data showing monopoly or duopoly control of a physical input
- 证伪条件：A disclosed fact showing a named competitor controls the critical supply node the company depends on

### customer_dependency: unknown

公司处于开发阶段，2021年三季度实际收入仅913美元，无任何具名客户、采购协议或设计锁定的披露；无法确认存在实质性客户依存关系。

- 反证 [ev_9631369cadb37f00](https://data.sec.gov/api/xbrl/companyfacts/CIK0001282980.json) (sec-companyfacts): Revenue (Revenues): 913 for 2021-07-01 to 2021-09-30
- 缺口：Named customers or end-users
- 缺口：Adoption agreements or design wins
- 缺口：Customer concentration disclosures
- 证伪条件：A disclosed contract cancellation or named customer loss

### pure_play: unknown

公司业务表现为单一AI正畸平台，无多元化收入来源的迹象，风险因素明确指出净收入主要依赖该平台；但由于处于开发阶段且无实质性收入，无法通过分部数据量化主题敞口比例。

- 支持 [ev_8f7fc839663c3e04](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): our net revenues will depend primarily on our Platform
- 缺口：Segment revenue breakdown confirming theme concentration
- 缺口：Any non-orthodontic revenue lines or business units
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Evidence of significant non-orthodontic revenue that dilutes theme exposure

### multi_node_control: unknown

证据中无任何关于公司控制供应链中两个或以上相连节点的信息；仅提及平台产品，未涉及垂直整合、原材料掌控或多节点所有权。

- 缺口：Evidence of vertical integration across supply chain nodes
- 缺口：Ownership or control of manufacturing, materials sourcing, or distribution nodes
- 证伪条件：A disclosed fact showing all production is outsourced with no proprietary supply control at any node

### earnings_validation: partial

证据包含2021年Q3的真实财务数据（收入913美元，净亏损27,211美元，现金229,022美元），但该数据距当前超过四年且数额极小，无法验证AI正畸平台的商业论点；2026年进行新股发行（S-1/A）表明公司仍需外部融资，近期财务报表未包含在证据中。

- 支持 [ev_9631369cadb37f00](https://data.sec.gov/api/xbrl/companyfacts/CIK0001282980.json) (sec-companyfacts): Revenue (Revenues): 913 for 2021-07-01 to 2021-09-30; form 10-Q filed 2022-11-14
- 支持 [ev_9631369cadb37f00](https://data.sec.gov/api/xbrl/companyfacts/CIK0001282980.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 229,022 for as of 2021-09-30
- 反证 [ev_9631369cadb37f00](https://data.sec.gov/api/xbrl/companyfacts/CIK0001282980.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -27,211 for 2021-07-01 to 2021-09-30
- 反证 [ev_9631369cadb37f00](https://data.sec.gov/api/xbrl/companyfacts/CIK0001282980.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -93,010 for 2021-01-01 to 2021-09-30
- 缺口：Recent (2024–2026) financial statements from the S-1/A filing
- 缺口：Revenue trajectory or customer-driven revenue growth data
- 证伪条件：A dated disclosure showing cash balance below 12 months of operating burn with no committed financing

### counter_thesis: partial

风险因素部分提及来自大型知名矫正公司的竞争威胁，S-1/A披露了极度股权稀释（9.76亿流通股另加17.4亿认股权证）及1:550反向拆股计划，以及纳斯达克上市不确定性；但证据中没有对供应端、地缘政治和估值的系统性反论检验，仅凭风险因素语言不构成完整反论审查。

- 支持 [ev_8f7fc839663c3e04](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): our company will face competition from large internationally established aligner companies whose products have been widely accepted
- 反证 [ev_dccb6ff8d5912b02](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): excluding an aggregate of 1,744,346,896 shares issuable upon the exercise of warrants
- 反证 [ev_fa5ddca60b028f38](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): The Company expects to effect a 1-for-550 reverse stock split prior to or upon effectiveness of this registration statement
- 缺口：Systematic stress-test across supply, demand, substitution, geopolitics, and valuation
- 缺口：Named competitive threats with market share data
- 缺口：Valuation analysis or comparable company analysis
- 证伪条件：Evidence that a named incumbent (e.g., Align Technology/Invisalign) has already captured the target customer segment with disclosed share data

### management_governance: partial

风险因素披露管理团队缺乏美国上市公司经验，且公司曾更名（原Novint Technologies, Inc.），表明存在历史沿革不连续；但证据中无具名高管信息、董事会构成、持股结构或未决调查的详细披露，治理质量无法充分评估。

- 反证 [ev_3071681ac5adcb7c](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): the relative lack of U.S. public company experience of our management team may put us at a competitive disadvantage
- 反证 [ev_3c554b755ad8152c](https://www.sec.gov/Archives/edgar/data/1282980/000121390026100567/ea0305492-s1a4_drorortho.htm) (primary-document): Dror Ortho-Design, Inc. (f/k/a Novint Technologies, Inc.) after the consummation of the Share Exchange
- 缺口：Named executives and their backgrounds
- 缺口：Board composition and independence disclosures
- 缺口：Insider ownership structure
- 证伪条件：A disclosed regulatory investigation or unresolved leadership succession conflict

## ELDN · complete

审查记录：`state/serenity-reviews/ELDN-claudecli-36e88204e6db74ef6bad.json`

### supply_chain_map: unknown

可以部分绘制供应链：上游为第三方CMO（Lonza提供生产技术许可）和ALS TDI（专利许可方），产品为tegoprubart（抗CD40L抗体），下游为肾移植、胰岛细胞移植、肝移植及ALS患者。但具体原料供应商、API生产细节缺失，仅有风险因素中对第三方制造商依赖的概括性描述。

- 支持 [ev_a16309e795344918](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): We also expect to rely on other third parties to label, store, and distribute drug supplies for our clinical trials
- 缺口：具体API原料药供应商名称
- 缺口：生产设施地点和产能信息
- 缺口：供应链各节点的集中度数据
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现tegoprubart有多个合格CMO且切换成本低，则供应链风险降低

### chokepoint_evidence: unknown

Eledon是临床阶段药企，不具备Serenity方法所定义的供应链瓶颈特征。专利组合提供的排他性是标准药企IP保护，不等同于物理供应集中度或替代壁垒。没有证据表明公司控制任何稀缺的物理输入或不可替代的供应节点。

- 支持 [ev_2170c0c9fc31b036](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): The second exclusively-licensed family is directed to tegoprubart, with 11 pending applications, and issued patents including five issued United States patents and 23 issued foreign patents
- 缺口：供应集中度或替代壁垒的具体证据
- 缺口：全球同类抗CD40L抗体竞争格局分析
- 缺口：tegoprubart相对竞品的不可替代性数据
- 证伪条件：发现tegoprubart是唯一进入Phase 3的抗CD40L抗体且竞品需5年以上追赶
- 证伪条件：发现关键生产工艺具有不可复制的技术壁垒

### customer_dependency: partial

无商业化产品，无付费客户。但有多个知名移植中心的研究者发起试验和同情用药，表明临床社区对tegoprubart有真实需求和采纳意愿：杜克大学、麻省总医院、芝加哥大学医学中心均在使用tegoprubart。这属于临床验证而非商业客户依赖。

- 支持 [ev_7ab38568bfcf2462](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (sec-8k): The first highly sensitized kidney transplant patient was dosed with tegoprubart under a compassionate-use protocol at Duke University Medical Center
- 支持 [ev_7ab38568bfcf2462](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (sec-8k): The third patient was treated as part of the investigator-initiated study evaluating tegoprubart for kidney transplant tolerance induction at Massachusetts General Hospital (MGH)
- 支持 [ev_ca2a490eba00e40d](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): The University of Chicago Medicine Transplant Institute expanded its ongoing investigator-initiated study evaluating tegoprubart as the core immunosuppressant for T1D patients undergoing islet cell transplantation by enrolling three additional subjects
- 缺口：商业化后的预期客户或分销协议
- 缺口：支付方（保险/医保）覆盖意向
- 缺口：与大型药企的合作或授权协议
- 证伪条件：研究者发起试验报告负面结果导致临床社区丧失兴趣
- 证伪条件：主要移植中心转向竞品抗CD40L抗体

### pure_play: pass

公司明确为单一经营分部，完全聚焦于tegoprubart的开发。CODM以净亏损作为分部损益指标，无其他业务线稀释主题敞口。100%收入敞口（未来如获批）集中于移植排斥和ALS领域。

- 支持 [ev_10f9f23fc8874147](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): The Company operates as one operating and one reportable segment, focused on the development of tegoprubart, to develop therapies to protect transplanted organs and prevent rejection, and to treat ALS
- 支持 [ev_b40244b328c50cd2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): Eledon Pharmaceuticals, Inc. is a clinical stage biotechnology company that is developing immune-modulating therapies for the management and treatment of life-threatening conditions
- 证伪条件：公司收购或引进与移植/ALS无关的资产，稀释纯度

### multi_node_control: unknown

公司依赖第三方CMO（Lonza）进行生产，依赖ALS TDI的专利许可。公司不控制上游制造节点，也不控制下游分销。仅拥有自有专利族和独家许可，但这不构成对多个连接供应链节点的控制。

- 缺口：自有生产设施或垂直整合的证据
- 缺口：对上下游多个节点的控制权证据
- 证伪条件：公司收购CMO或建立自有生产线
- 证伪条件：公司建立自有分销/给药网络

### earnings_validation: partial

准备阶段公司，零收入符合预期。截至2026年9月30日现金及短期投资为6970万美元，公司声明资金可维持到2027年Q2，约9.8个月跑道。R&D支出Q3为1780万美元。跑道不足12个月，存在融资风险，但足以启动Q4 2026的Phase 3 LEGACY试验这一近期里程碑。现金虽可资助试验启动，但无法覆盖整个Phase 3（约600名患者），后续需额外融资。

- 支持 [ev_7ab38568bfcf2462](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (sec-8k): Cash, cash equivalents and short-term investments of $69.7 million with cash runway into Q2 2027
- 支持 [ev_b40244b328c50cd2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): Cash, cash equivalents and short-term investments totaled $69.7 million as of September 30, 2026, compared to $133.3 million as of December 31, 2025
- 支持 [ev_b40244b328c50cd2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): Research and development (R&D) expenses for the third quarter of 2026 were $17.8 million, including $0.9 million of non-cash stock-based compensation expense
- 支持 [ev_629f8bbff72acaf2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): Common stock, $0.001 par value, 450,000,000 shares authorized at September 30, 2026 and 300,000,000 shares authorized at December 31, 2025; 81,442,402 and 75,430,033 shares issued
- 缺口：具体融资计划或时间表
- 缺口：Phase 3试验完整预算估算
- 证伪条件：现金低于一年烧钱率且无已披露的融资安排（已接近此状态）
- 证伪条件：Phase 3费用大幅超出预期加速现金消耗

### counter_thesis: unknown

已识别多项关键风险：(1) 跑道不足12个月（financingRisk: true），稀释性融资几乎确定——授权股数已从3亿增至4.5亿，已发行从7543万增至8144万；(2) 完全依赖单一资产tegoprubart，Phase 3失败即公司价值归零；(3) tacrolimus为数十年标准疗法，替换壁垒高；(4) 第三方制造依赖风险。但缺乏竞品抗CD40L抗体的具体对比数据和估值压力测试。

- 支持 [ev_a16309e795344918](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): reliance on the third party for regulatory compliance and quality assurance; • the possible breach of the manufacturing agreement by the third party
- 支持 [ev_b40244b328c50cd2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): The Company expects cash, cash equivalents and short-term investments currently on hand to fund operations into Q2 2027
- 支持 [ev_629f8bbff72acaf2](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): Common stock, $0.001 par value, 450,000,000 shares authorized at September 30, 2026 and 300,000,000 shares authorized at December 31, 2025; 81,442,402 and 75,430,033 shares issued
- 反证 [ev_7ab38568bfcf2462](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (sec-8k): Tegoprubart-treated patients maintained statistically significantly higher mean estimated glomerular filtration rate (eGFR) at 18, 21, and 24 months, with an approximately 13 mL/min/1.73m 2 advantage over tacrolimus at month 24
- 反证 [ev_ca2a490eba00e40d](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (primary-document): the 12 patients treated to date, who have achieved 100% insulin independence and demonstrated stable islet graft function through 22 months of follow-up with a favorable tolerability profile
- 缺口：竞品抗CD40L抗体（如Bristol-Myers等）的开发进度对比
- 缺口：tegoprubart定价与支付方接受度分析
- 缺口：Phase 3 LEGACY试验的完整统计设计与失败概率估算
- 缺口：估值相对于同类Phase 3移植药企的对比
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Phase 3 LEGACY试验未达非劣效性主要终点
- 证伪条件：竞品抗CD40L抗体率先获批抢占市场
- 证伪条件：融资条件恶化导致极端稀释或无法完成试验
- 证伪条件：FDA要求额外安全性研究延迟审批时间线
- 证伪条件：tacrolimus仿制药价格进一步下降压缩tegoprubart定价空间

### management_governance: partial

CEO David-Alexandre C. Gros, M.D.已明确披露并持续领导公司。重大弱点（内控缺陷涉及优先股等复杂权益工具会计处理）已于2025年12月31日完成整改并通过测试。但该重大弱点历史记录本身是治理风险信号，公司承认无法保证不会再次发生。反收购条款（特拉华州章程保护）也已披露。整体治理架构可接受但有历史瑕疵。

- 支持 [ev_84269d669b6b3629](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): During the fourth quarter of the year ended December 31, 2025, we successfully completed the testing necessary to conclude that the material weakness has been remediated
- 支持 [ev_7ab38568bfcf2462](https://www.sec.gov/Archives/edgar/data/1404281/000119312526458378/eldn-ex99_1.htm) (sec-8k): said David-Alexandre C. Gros, M.D., Chief Executive Officer of Eledon
- 支持 [ev_84269d669b6b3629](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): Engaged with external technical accounting experts to advise and review all equity instruments, ensuring appropriate technical analysis, documentation, and oversight prior to the preparation of our financial statements
- 反证 [ev_01d1f6ce56573754](https://www.sec.gov/Archives/edgar/data/1404281/000119312526116164/eldn-20251231.htm) (primary-document): the Company cannot provide assurances that the remediated material weakness will not reoccur, or that a new material weakness will not occur in the future
- 缺口：董事会组成、独立董事比例及审计委员会详情
- 缺口：高管薪酬结构与激励对齐情况
- 缺口：关键管理层（CFO、CMO）的任期和背景
- 证伪条件：新的重大内控缺陷被发现
- 证伪条件：CEO或关键高管突然离职
- 证伪条件：SEC执法行动或会计调查

## FATE · complete

审查记录：`state/serenity-reviews/FATE-claudecli-923174a5bdf891bf07fd.json`

### supply_chain_map: partial

证据描述了iPSC衍生CAR T细胞的三阶段制造流程（上游：供体细胞、cGMP试剂、第三方供应商；中游：公司自有iPSC平台与制造；下游：自身免疫疾病和肿瘤患者），并提及依赖唯一来源供应商，但缺乏具体供应商名称和下游付费客户/支付方的披露。

- 支持 [ev_5bf6b4e7408cf0a5](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): The manufacture of our off-the-shelf, multiplexed-engineered, iPSC-derived CAR T-cell and CAR NK cell product candidates involves a three-stage process
- 支持 [ev_5bf6b4e7408cf0a5](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): we obtain key components required for the manufacture of our iPSC-derived cell product candidates from third-party manufacturers and suppliers, which include, in some instances, sole source manufacturers and suppliers
- 支持 [ev_1462e68ca113df3c](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): We rely on the general commercial availability of materials and equipment required for the manufacture of our product candidates, and do not have supply contracts with many of these suppliers
- 缺口：具体供应商名称（如试剂、设备供应商）
- 缺口：下游支付方或合作伙伴的具体披露
- 缺口：CMO名称及合同条款
- 证伪条件：发现关键供应商已停止供应或无法扩产
- 证伪条件：CMO无法满足cGMP商业化生产需求

### chokepoint_evidence: unknown

FATE是临床阶段药物开发公司，拥有iPSC平台专有技术和TSRI独家许可，但这属于知识产权壁垒而非物理供应链瓶颈。没有证据表明公司控制了某个供应集中度高、替代周期长的关键节点。

- 支持 [ev_069ee67e1dadd72d](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): we acquired exclusive royalty-bearing, sublicensable, worldwide licenses to make, use and sell products covered by the licensed patent rights
- 缺口：供应集中度数据（如全球iPSC-CAR T供应份额）
- 缺口：替代技术的转换成本或替代周期的量化证据
- 缺口：下游客户无法绕过该节点的具体证据
- 证伪条件：多家竞争者拥有类似iPSC-CAR T平台并进入临床阶段
- 证伪条件：自体CAR-T疗法持续主导市场使异体平台边缘化

### customer_dependency: unknown

公司处于临床阶段，无商业产品，无付费客户。临床试验中有患者入组（17个活跃中心，29名自身免疫患者），但这不构成商业客户依赖证据。CIRM拨款是非商业性资助。

- 支持 [ev_eef0673db6d0b82a](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (sec-8k): enrollment currently open across 17 active sites. In August, the study was initiated and the first patient was treated in an outpatient setting
- 支持 [ev_80ecc8b10bfd2951](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): $15.0 million CIRM CLIN2 grant awarded to support RECLAIM-LN
- 缺口：商业客户或合作伙伴的收入贡献
- 缺口：药品采购协议或预购承诺
- 缺口：支付方覆盖或报销协议
- 证伪条件：潜在合作伙伴选择竞争对手的异体CAR-T平台
- 证伪条件：临床试验入组困难导致项目延迟或终止

### pure_play: unknown

FATE完全专注于iPSC衍生的细胞免疫疗法，覆盖自身免疫疾病和肿瘤两大适应症，所有管线（FT819、FT839、FT836）均基于同一iPSC平台。公司是纯粹的细胞治疗公司，无其他业务线稀释主题暴露。

- 支持 [ev_eef0673db6d0b82a](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (sec-8k): a clinical-stage biopharmaceutical company dedicated to bringing a transformative and broadly accessible pipeline of induced pluripotent stem cell (iPSC)-derived cellular immunotherapies to patients with cancer and autoimmune disease
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司进入与iPSC细胞治疗无关的业务领域
- 证伪条件：收购非核心业务导致主题暴露稀释

### multi_node_control: unknown

公司控制从iPSC克隆主细胞库生成（上游节点）到CAR T细胞产品制造和分化（中游节点）的垂直整合流程，并拥有专有基因编辑技术。但关键试剂和设备依赖第三方唯一来源供应商，且无商业产品证明节点控制的市场效力。

- 支持 [ev_5bf6b4e7408cf0a5](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): isolation and selection of a single iPSC, followed by clonal expansion of the single iPSC to produce a clonal master iPSC line for cell product manufacture
- 支持 [ev_dde4c45ac95a71ca](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): Analogous to master cell banks used to mass produce biopharmaceutical drug products such as monoclonal antibodies, a precisely engineered clonal master induced pluripotent stem cell (iPSC) bank serves as the starting cell source to manufacture FT819
- 反证 [ev_1462e68ca113df3c](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): we may be limited to a sole third-party for the supply of certain required components and equipment
- 缺口：对上游关键试剂供应的自主控制能力
- 缺口：商业规模制造能力的验证
- 缺口：相对竞争者的节点控制优势量化
- 缺口：引用不存在或原文无法匹配
- 证伪条件：关键唯一来源供应商中断供应
- 证伪条件：竞争者开发出同等或更优的iPSC平台实现垂直整合

### earnings_validation: partial

临床阶段公司，无商业收入符合预期。Q3 2026净亏损$30.7M，现金$139.1M，加上$15M CIRM拨款，管理层表示现金跑道延伸至2028年中（约20个月）。运营费用同比下降，显示支出纪律。跑道超过12个月（smallCapContext显示15.2个月），足以资助下一里程碑（RECLAIM-LN Phase 2）。但无收入验证且依赖现有现金消耗速率保持稳定。

- 支持 [ev_eef0673db6d0b82a](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (sec-8k): $139.1 million in cash, cash equivalents, and investments; cash runway expected to mid-2028
- 支持 [ev_80ecc8b10bfd2951](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): Total operating expenses for the nine months ended September 30, 2026, decreased by $18.5 million compared to the same period in 2025
- 支持 [ev_704a6b5314a01889](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): The Company determined that there are no conditions or events that raise substantial doubt about its ability to continue as a going concern for a period of at least twelve months from the date of issuance of these financial statements
- 支持 [ev_dde4c45ac95a71ca](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): Cash, cash equivalents, and investments of $139.1 million, along with the newly awarded $15.0 million CIRM grant, extends the cash runway to mid-2028
- 反证 [ev_85f31165fbfd30d1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001434316.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 0 for 2026-07-01 to 2026-09-30
- 缺口：Phase 2试验完成时间表与现金跑道的匹配分析
- 缺口：若需额外融资的具体计划
- 证伪条件：现金消耗速率大幅上升导致跑道缩短至12个月以下
- 证伪条件：CIRM拨款未按预期到账
- 证伪条件：临床试验成本超出预算

### counter_thesis: partial

反面论点需要审视：(1) 供应端：依赖唯一来源供应商且无长期合同；(2) 需求端：无商业产品，自身免疫CAR-T尚未被广泛接受；(3) 替代：自体CAR-T已获批且有安全性警告（FDA黑框警告T细胞恶性肿瘤），竞争者众多；(4) 临床风险：Phase 2数据仅2例肾脏应答患者，样本极小；(5) 估值：$128M市值对应无收入公司。跑道15.2个月且financingRisk为false，短期内无强制融资稀释风险。但缺乏对具体竞争对手管线进展的系统比较。

- 支持 [ev_e94c73d515713755](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): The use of cellular immunotherapies for the potential treatment of autoimmune diseases is a recent development, and may not become widely accepted by patients, physicians, treatment centers, and third-party payors
- 支持 [ev_e94c73d515713755](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): in January 2024, the FDA determined that new safety information related to T-cell malignancies should be included in the labeling with boxed warning language on these malignancies for all BCMA- and CD19-directed genetically modified autologous T-cell immunotherapies
- 支持 [ev_1462e68ca113df3c](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): do not have supply contracts with many of these suppliers and may not be able to obtain supply contracts with them on acceptable terms or at all
- 支持 [ev_0b6cddb8cbdc139a](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): patients with Month 6 follow-up (n=2) achieved a CRR or primary efficacy renal response (PERR)
- 缺口：具体竞争对手异体CAR-T管线的对比分析（如Allogene、CRISPR Therapeutics等）
- 缺口：自体CAR-T疗法在自身免疫适应症的竞争数据
- 缺口：地缘政治或监管变化对细胞治疗行业的影响评估
- 证伪条件：RECLAIM-LN Phase 2未达主要终点（CRR at Week 26）
- 证伪条件：竞争者的异体或自体CAR-T在自身免疫适应症获批
- 证伪条件：FDA对iPSC衍生细胞疗法施加额外监管要求
- 证伪条件：关键专利被无效化或TSRI许可终止
- 证伪条件：现金跑道不足以完成Phase 2导致强制融资稀释

### management_governance: partial

CEO Bob Valamehr在任并领导公司战略执行，新任商业负责人Jamie Harrell加入扩展领导团队。内部控制截至2025年12月31日有效。但证据中无董事会构成、独立性、关键人员风险的详细披露，且公司为较小报告公司（smaller reporting company），审计师无需对内部控制出具鉴证报告。

- 支持 [ev_d9ea3d5d12a6892e](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): Based on this assessment, our management concluded that, as of December 31, 2025, our internal control over financial reporting was effective based on those criteria
- 支持 [ev_80ecc8b10bfd2951](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (primary-document): The Company appointed Jamie Harrell to its executive leadership team in a newly created role leading commercial and market development strategy across its autoimmunity and oncology programs
- 支持 [ev_eef0673db6d0b82a](https://www.sec.gov/Archives/edgar/data/1434316/000119312526448530/fate-ex99_1.htm) (sec-8k): said Bob Valamehr, Ph.D., MBA, President and Chief Executive Officer of Fate Therapeutics
- 支持 [ev_d9ea3d5d12a6892e](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): We have adopted a written code of business conduct and ethics that applies to our directors, officers and employees
- 反证 [ev_d9ea3d5d12a6892e](https://www.sec.gov/Archives/edgar/data/1434316/000119312526073699/fate-20251231.htm) (primary-document): Our auditors will not be required to opine on the effectiveness of our internal control over financial reporting pursuant to Section 404(b) of the Sarbanes-Oxley Act of 2002 as the Company is classified as a smaller reporting company
- 缺口：董事会独立性和构成详情
- 缺口：关键人员依赖风险及继任计划
- 缺口：高管薪酬与公司业绩的关联分析
- 证伪条件：发现财务报告重大缺陷
- 证伪条件：关键高管突然离职无继任安排
- 证伪条件：监管调查或治理丑闻

## FRNM · complete

审查记录：`state/serenity-reviews/FRNM-claude-6995b755dd584da9a101.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 8 条原文）。供应链图：文件未在段落中点名 Freenome AI 多组学平台的任何上游原料或技术输入供应商，故 upstream 为空；公司产品包括 2026 年 7 月 FDA 获批的 SimpleScreen CRC、癌症筛查试剂盒知识产权，以及通过英国子公司分销的 EarlyCDT Lung；下游关系明确，Exact Sciences 持有 SimpleScreen CRC 独家商业化许可并已触发 1.825 亿美元里程碑收入，Roche Sequencing Solutions 持有美国境外试剂盒选择权，Abbott 被点名为预期版税和里程碑款的支付方，Medicare 是主要付款方。业绩与论点：2026 年三季度和前九个月许可与合作收入分别从零增至 1.825 亿和 1.877 亿美元、EarlyCDT Lung 版税同比增长，均与"AI 产品采纳推动合作收入增长"的论点一致；服务收入前九个月从 253 万美元降至 228 万美元、EarlyCDT Lung 试剂盒销售额同比下滑，轻微矛盾但绝对金额很小；SPAC 实体（Perceptive Capital Solutions Corp）利息净收入及可转债重估损失与论点无关。

- 支持 [ev_df6b8edd8e871ec1](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): a promissory note agreement with Roche Holdings, Inc. (“Roche Holdings”) (the “Roche Promissory Note Agreement”) for a $ 75.0 million convertible promissory note (the “Roche Convertible Note”). The Company received total proceeds of $ 75.0 million under these agreements
- 支持 [ev_8e2c645d70d61b3a](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): development cost reimbursements that are recognized over time
- 支持 [ev_dbf5fd59ce2a03cf](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): FDA approval of the Company’s initial version of a Collaboration Product made the exclusive commercialization license effective and transferred control of the license to Exact
- 支持 [ev_1b0711fc3ee77a77](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): the Company’s intellectual property rights for the manufacture and sale of kitted assays for cancer screening, including for colorectal cancer and lung cancer
- 支持 [ev_341857972f080df5](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): EarlyCDT Lung royalties 0.5 0.3 1.3 0.7
- 支持 [ev_909e041ec903d202](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): The increase was primarily driven by $180.0 million of revenue recognized under our collaboration agreement with Exact following FDA approval of SimpleScreen CRC in July 2026.
- 支持 [ev_8e71539af7611262](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): The Company derives revenue from diagnostic and research services performed under a research and services agreement with Roche, and from the sale and distribution of tests and services through its U.K.-based subsidiary, Freenome Ltd.
- 支持 [ev_29501f9c085d4453](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): EarlyCDT Lung royalties 0.5 0.3 1.3 0.7 EarlyCDT Lung test kits 0.3 0.3 0.8 1.1 EarlyCDT Lung test plates 0.1 0.1 0.2 0.4
- 支持 [ev_4a3fb6c3d434521a](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): an $8.0 million receivable for the SBX platform delivery milestone from Roche
- 支持 [ev_440e217f4171fccf](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): License and collaboration revenue was $182.5 million for the three months ended September 30, 2026, compared with no revenue for the same period in 2025. The increase was primarily driven by $180.0 million of revenue recognized under our collaboration agreement with Exact following FDA approval of SimpleScreen CRC in July 2026.
- 支持 [ev_0b9514e630977298](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): grants Roche Sequencing two rights: (a) an exclusive option (the “Option”) to obtain an exclusive, royalty-bearing, sublicensable (subject to certain restrictions) license to certain of the Company’s intellectual property rights for the manufacture and sale of kitted assays for cancer screening
- 支持 [ev_ad7f66cf8222eb67](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Medicare is the single largest U.S. payer and a particularly important payer for many cancer-related laboratory services given the demographics of the Medicare population
- 支持 [ev_dbf5fd59ce2a03cf](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): FDA approval of the Company’s initial version of a Collaboration Product made the exclusive commercialization license effective and transferred control of the license to Exact
- 支持 [ev_c5b066e66159cd3f](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): grants Roche Sequencing two rights: (a) an exclusive option (the “Option”) to obtain an exclusive, royalty-bearing, sublicensable (subject to certain restrictions) license to certain of the Company’s intellectual property rights for the manufacture and sale of kitted assays for cancer screening, including for colorectal cancer and lung cancer (the “Licensed Products”), outside the U.S.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 6 条原文）。段落中没有供应集中度、市场份额数字、唯一供应地位或已获批产品的直接证据，唯一可提取的壁垒是144件待审专利申请和专有软件，以及对第三方云基础设施的依赖（company_depends）；公司自主掌控的环节为专有软件/机器学习模型开发（model_software，原文隐含自研）和检测产品研发（design），销售通过第三方商业合作伙伴进行（inHouse false）。

- 支持 [ev_d45b31aaf5166f46](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): We have 144 pending patent applications in our portfolio consisting of 31 pending U.S. patent applications and 113 pending foreign patent applications
- 支持 [ev_2ca0ba2246407e3e](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): our proprietary software, which could substantially help our competitors develop products that are similar to or better than ours
- 支持 [ev_a6b12f731cce97b4](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): our proprietary software, which could substantially help our competitors develop products that are similar to or better than ours and harm our business
- 反证 [ev_f57dacd8881c385b](https://www.sec.gov/Archives/edgar/data/2017526/000114036126009262/ef20060645_10k.htm) (primary-document): We depend on digital technologies, including information systems, infrastructure and cloud applications and services, including those of third parties with which we may deal.
- 反证 [ev_bce170c863f4cef0](https://www.sec.gov/Archives/edgar/data/2017526/000114036126009262/ef20060645_10k.htm) (primary-document): our financial resources will be relatively limited when contrasted with those of many of these competitors
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 6 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用（沿用上次核实、仍在当前文件中的 1 条原文）。FRNM 已披露两笔已承诺支出作为采用证据：Exact 于 2026 年 9 月在 SimpleScreen CRC 获 FDA 批准后支付 1 亿美元里程碑款，以及 Roche 于 SBX 平台交付后产生 800 万美元应收账款；合作方面仅有 Exact（现为 Abbott）和 Roche 的商业化协议，尚无终端用户的检测量或客户数披露，且收入高度集中于该两家关联方。

- 支持 [ev_8c981907fa1c65cb](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): we received a $100.0 million regulatory milestone payment from Exact in September 2026 following FDA approval of SimpleScreen CRC
- 支持 [ev_91537dc652e7514d](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): upon delivery of the SBX Platform on September 29, 2026, the Company recorded an $8.0 million receivable from Roche Sequencing, due within 30 days
- 支持 [ev_1825350114263c9d](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): the Company recorded an $8.0 million receivable from Roche Sequencing, due within 30 days
- 支持 [ev_445e6b01e013211f](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): we currently have an agreement with Exact which was acquired by Abbott in March 2026, to commercialize SimpleScreen CRC in the U.S. and with Roche to commercialize “kitted” tests outside of the U.S.

### pure_play: partial

公司聚焦于癌症早期检测（SimpleScreen CRC和Lung）及多组学平台，具有主题一致性，但证据中无分部收入数据，无法量化主题收入敞口，且公司自披露尚未证明能产生实质性产品收入，说明主题收入规模尚小。

- 支持 [ev_b15bc5b3c2b18f0b](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): multiomics technology platform, SimpleScreen™ CRC, SimpleScreen™ Lung, and our other product candidates
- 反证 [ev_01ba4069663d33af](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): We have not yet demonstrated an ability to generate material product revenue
- 缺口：分部收入数据
- 缺口：主题收入占总收入比例
- 证伪条件：公司宣布进入与癌症筛查无关的重大新业务领域并产生实质性收入

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（data、model_software、design、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 6 条原文）。段落中没有供应集中度、市场份额数字、唯一供应地位或已获批产品的直接证据，唯一可提取的壁垒是144件待审专利申请和专有软件，以及对第三方云基础设施的依赖（company_depends）；公司自主掌控的环节为专有软件/机器学习模型开发（model_software，原文隐含自研）和检测产品研发（design），销售通过第三方商业合作伙伴进行（inHouse false）。

- 支持 [ev_2ca0ba2246407e3e](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): our proprietary software, which could substantially help our competitors develop products that are similar to or better than ours
- 支持 [ev_d9294569fdd19d37](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Competitors could also run machine learning models outside of the countries in which we have filed patent applications in order to compete without infringing upon our intellectual property
- 支持 [ev_22bdaf0ae13c881a](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): we have only filed provisional patent applications on certain aspects of our products and technologies
- 支持 [ev_5594a631db52ae02](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): even if they collect patient samples from countries in which we do have patent protection
- 支持 [ev_f884c3250ba66a03](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): cancer screening, detection and diagnostic inventions, or software- or machine learning-based inventions may be determined not to be patentable because they fail to meet patent eligibility requirements
- 缺口：按 Serenity 规则：自己控制的环节（data、model_software、design、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 6 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 3 条反向结果，记为反证）。供应链图：文件未在段落中点名 Freenome AI 多组学平台的任何上游原料或技术输入供应商，故 upstream 为空；公司产品包括 2026 年 7 月 FDA 获批的 SimpleScreen CRC、癌症筛查试剂盒知识产权，以及通过英国子公司分销的 EarlyCDT Lung；下游关系明确，Exact Sciences 持有 SimpleScreen CRC 独家商业化许可并已触发 1.825 亿美元里程碑收入，Roche Sequencing Solutions 持有美国境外试剂盒选择权，Abbott 被点名为预期版税和里程碑款的支付方，Medicare 是主要付款方。业绩与论点：2026 年三季度和前九个月许可与合作收入分别从零增至 1.825 亿和 1.877 亿美元、EarlyCDT Lung 版税同比增长，均与"AI 产品采纳推动合作收入增长"的论点一致；服务收入前九个月从 253 万美元降至 228 万美元、EarlyCDT Lung 试剂盒销售额同比下滑，轻微矛盾但绝对金额很小；SPAC 实体（Perceptive Capital Solutions Corp）利息净收入及可转债重估损失与论点无关。

- 支持 [ev_440e217f4171fccf](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): License and collaboration revenue was $182.5 million for the three months ended September 30, 2026, compared with no revenue for the same period in 2025. The increase was primarily driven by $180.0 million of revenue recognized under our collaboration agreement with Exact following FDA approval of SimpleScreen CRC in July 2026.
- 支持 [ev_1ff5c96b637c3fa7](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): License and collaboration revenue was $187.7 million for the nine months ended September 30, 2026, compared with no revenue for the same period in 2025. The increase was primarily driven by $180.0 million of revenue recognized under our collaboration agreement with Exact following FDA approval of SimpleScreen CRC in July 2026.
- 支持 [ev_341857972f080df5](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): EarlyCDT Lung royalties 0.5 0.3 1.3 0.7
- 反证 [ev_d71e838a6520390c](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Service and other revenue decreased by $0.1 million to $0.9 million for the three months ended September 30, 2026, from $1.0 million for the same period in 2025. The decrease was primarily due to diagnostic and research services performed under a research and service agreement with Roche
- 反证 [ev_dba5ac8fac3e39c0](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Service and other revenue 942 1,035 (93) 2,283 2,530 (247)
- 反证 [ev_12374220aaf6b2f4](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): EarlyCDT Lung test kits 0.3 0.3 0.8 1.1

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。FRNM（Freenome）是一家多癌早检公司，刚完成 SPAC 合并，尚无收入；其核心风险集中于单一试剂供应商、付款方报销的不确定性以及大型竞争对手的替代威胁，地缘政治风险主要来自合并前 SPAC 的样板披露，对已落地的国内诊断业务直接影响有限。

- 反证 [ev_7500894af5837440](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): New England Biolabs, Inc. is our sole supplier of reagents for DNA analysis
- 反证 [ev_1c2d0e93faa83f35](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): certain of the laboratory equipment used in our research and development processes is customized or otherwise not readily replaceable with off-the-shelf alternatives
- 反证 [ev_89f403c1757046b1](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Transitioning to a new supplier would be time-consuming and expensive, may result in interruptions in our laboratory operations, could affect the performance specifications of our laboratory operations or could require that we revalidate our tests
- 反证 [ev_9fd21e1dae7ff72d](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): We rely on commercial courier delivery services to transport samples to our laboratory facility in a timely and cost-efficient manner and if these delivery services are disrupted, our business will be harmed
- 反证 [ev_aa2255748bfad331](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Our revenue and commercial success depend on achieving coverage and reimbursement for our tests from payers, including both commercial and government payers
- 反证 [ev_b589c740e8c0a94f](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): We believe it may take several years to achieve broad coverage and adequate contracted reimbursement with a majority of payers for our tests
- 反证 [ev_2ac7f695e5234dee](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): reductions of up to 15% per year may resume beginning in 2027 and continue through 2029
- 反证 [ev_1e2d401a30a4a5cb](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Coverage determinations by a payer may depend on a number of factors, including but not limited to a payer’s determination that a test is appropriate, medically necessary or cost-effective
- 反证 [ev_f10964dd9e629420](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): payers may modify coverage policies, billing rules, documentation requirements, prior authorization processes, utilization controls, or claims-processing practices at any time, often without advance notice
- 反证 [ev_f577e0050faf6121](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): large and long-tenured healthcare, life sciences, or technology companies may initiate research and development of multi-cancer early detection
- 反证 [ev_e803f7b10e5c52dd](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Some of our current and potential competitors may have significant competitive advantages over us, which may make them more attractive to hospitals, clinics, group purchasing organizations, and physicians
- 反证 [ev_b085b2d907e4e995](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Competitors could also set up laboratories outside the countries in which we have filed patent applications in order to compete without infringing upon our intellectual property, even if they collect patient samples from countries in which we do have patent protection
- 反证 [ev_d9294569fdd19d37](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Competitors could also run machine learning models outside of the countries in which we have filed patent applications in order to compete without infringing upon our intellectual property
- 反证 [ev_01052a589bfa99a7](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Our competitors or other third parties may be able to circumvent our future patents by developing similar or alternative technologies or tests in a non-infringing manner
- 反证 [ev_1eb105ffc35cbc6c](https://www.sec.gov/Archives/edgar/data/2017526/000114036126009262/ef20060645_10k.htm) (primary-document): downturns in the financial markets or in economic conditions, export controls, tariffs, trade wars, inflation, increases in interest rates, supply chain disruptions, declines in consumer confidence and spending, the ongoing effects of geopolitical conflicts, tensions and instability
- 反证 [ev_e8f58ac77c18cfe9](https://www.sec.gov/Archives/edgar/data/2017526/000114036126009262/ef20060645_10k.htm) (primary-document): Exchange rate fluctuations and currency policies may cause a target business’ ability to succeed in the international markets to be diminished. In the event we acquire a non-U.S. target, all revenues and income would likely be received in a foreign currency
- 反证 [ev_93b02eadc519d774](https://www.sec.gov/Archives/edgar/data/2017526/000114036126009262/ef20060645_10k.htm) (primary-document): There is currently significant uncertainty about the future relationship between the United States and other countries with respect to trade policies, taxes, government regulations and tariffs, and the Company cannot predict whether, and to what extent, current tariffs will continue or trade policies will change in the future
- 反证 [ev_df684c484841b06e](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): Blood samples need to be received within seven days for analysis at our facility
- 证伪条件：CMS 或主要商业付款方为多癌早检（MCED）测试发布涵盖 Freenome 产品的全国覆盖决定（NCD），且报销费率充足——将证明需求端的核心障碍已消除。
- 证伪条件：New England Biolabs 中断供应、大幅涨价，或拒绝续签试剂供应协议——将证明单一来源供应链风险已实质化。
- 证伪条件：Exact Sciences、Grail 或大型医疗科技公司推出已获 FDA 授权、并取得广泛付款方覆盖的竞争性 MCED 测试——将证明替代竞争已落地。
- 证伪条件：PAMA 实施后 Medicare 对液体活检相关编码的报销费率自 2027 年起每年下调 15%，连续多年执行——将证明需求端价格压力已成现实。
- 证伪条件：公司无法在合并完成后 18 个月内获得足够的 CPT/Z-Code 编码，导致主要付款方拒绝理赔——将证明商业化路径受阻。
- 证伪条件：竞争对手在无专利保护的司法管辖区建立实验室并以更低价格向美国患者提供服务——将证明知识产权壁垒被有效绕开。

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。Aaron Elliott（CEO）与Linh H. Le（CFO）均于2026年11月12日签署最新10-Q，领导层在任连续；文件未披露针对公司或管理层的开放性调查，无职位空缺或未定继任；但存在CFIUS合并审查风险、SPAC双层股权结构、发起人与公众股东利益冲突及控制权集中等其他治理事项。

- 支持 [ev_b3184541476daefc](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): FREENOME, INC. Date: November 12, 2026 By: /s/ Aaron Elliott Aaron Elliott Chief Executive Officer ( Principal Executive Officer ) Date: November 12, 2026 By: /s/ Linh H. Le Linh H. Le Chief Financial Officer ( Principal Financial and Accounting Officer )
- 支持 [ev_1d39ca5300cc2c41](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): By: /s/ Aaron Elliott Aaron Elliott Chief Executive Officer ( Principal Executive Officer ) Date: November 12, 2026
- 支持 [ev_a84b733e1c0467ae](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): By: /s/ Linh H. Le Linh H. Le Chief Financial Officer ( Principal Financial and Accounting Officer )
- 支持 [ev_ee2d6a0a42be0085](https://www.sec.gov/Archives/edgar/data/2017526/000114036126021304/ny20072405x2_def14a.htm) (primary-document): The Business Combination, including the proposed Business Combination with Freenome, may be delayed or ultimately prohibited since such BusinessCombination may be subject to regulatory review and approval, including pursuant to foreign investment regulations and review by governmental entities such as the Committee on Foreign Investment in the U.S. (“CFIUS”)
- 支持 [ev_b3184541476daefc](https://www.sec.gov/Archives/edgar/data/2017526/000201752626000027/frnm-20260930.htm) (primary-document): FREENOME, INC. Date: November 12, 2026 By: /s/ Aaron Elliott Aaron Elliott Chief Executive Officer ( Principal Executive Officer ) Date: November 12, 2026 By: /s/ Linh H. Le Linh H. Le Chief Financial Officer ( Principal Financial and Accounting Officer )

## GEHC · complete

审查记录：`state/serenity-reviews/GEHC-claude-35609e6ff0cfe33620c6.json`

### supply_chain_map: partial

有多个尚无替代的单一来源供应商，部分分子影像药物依赖合同生产；文件未点名具体供应商。

- 支持 [ev_a5fc148eb08e8e25](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): we have multiple single-source or sole-source suppliers with no alternatives yet identified
- 支持 [ev_eaa0936475660d67](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): we rely on contract manufacturing organizations to produce certain of our molecular imaging pharmaceutical products
- 缺口：具体单一来源供应商名称

### chokepoint_evidence: partial

FDA 在 K261623 中一并许可了预定变更控制计划（PCCP），AI 模型后续更新无需每次重新申报，这是运营上的优势；但本次许可的对比器械是其自身上一版本（实质等同，增量更新），且影像设备市场有西门子、飞利浦、联影、迈瑞、佳能等多家竞争，不构成瓶颈。

- 反证 [ev_8ab12ae5fd924639](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): we believe our primary global competitors include Siemens Healthineers, Philips Healthcare, United Imaging, Mindray, and Canon
- 反证 [ev_baa6c56135bb8f34](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K261623) (primary-document): Decision Substantially Equivalent (SESE)
- 缺口：装机份额数据
- 缺口：未在原文中找到引用：FDA's substantial equivalence determination also included th

### customer_dependency: pass

2023–2025 年没有任何单一客户收入占比超过 10%。

- 支持 [ev_ece1631c99c6d50e](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): No single customer accounted for more than 10% of the Company’s revenues for the years ended December 31, 2025, 2024, or 2023.

### pure_play: partial

AI 是影像设备和软件上的功能（如 EchoPAC 的 AI 多普勒周期检测模型）；另有 29 亿美元的药物诊断业务与 AI 无关。

- 反证 [ev_3e64d25ed2062c00](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): Total PDx 2,900 2,508 2,306
- 缺口：AI 或软件收入占比
- 缺口：未在原文中找到引用：through an AI Doppler Spectrum Cycle Detection model

### multi_node_control: pass

同时覆盖影像硬件、影像软件与工作流（收购 Intelerad）以及 PET 放射性药物生产（拟收购 SOFIE）。

- 支持 [ev_c302150040211d1a](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000059/gehc-20260930.htm) (primary-document): Intelerad is a leading medical imaging software and digital enterprise workflow solutions company
- 支持 [ev_eabe36c8c84d3cee](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000059/gehc-20260930.htm) (primary-document): we announced an agreement to acquire SOFIE Biosciences, a U.S.-based contract manufacturing organization for positron emission tomography

### earnings_validation: pass

2025 年收入 206 亿美元（2024 年 197 亿），自由现金流 15 亿美元；增长温和，约 5%。

- 支持 [ev_32d8819288c41a73](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): Total revenues $ 20,625 $ 19,672 $ 19,552
- 支持 [ev_59393a7e3fa61213](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): Free cash flow* $ 1,505 $ 1,554

### counter_thesis: partial

已检验：95 亿美元优先票据、GE 合并报税期间可能的 IRS 追税、中国市场与关税；FDA 摘要显示本次许可为自身上一版本的增量更新。

- 支持 [ev_c1f56fb451ce85f5](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm) (primary-document): We have historically generated positive cash flows from operating activities.
- 反证 [ev_96fefcf66b850fda](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000059/gehc-20260930.htm) (primary-document): $ 9,500 million aggregate principal amount of senior unsecured notes
- 反证 [ev_8bbf3f796ed5c7d2](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000059/gehc-20260930.htm) (primary-document): may assert a material amount of additional taxes and penalties
- 缺口：未在原文中找到引用：have identical clinical indications for use
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：有机收入增长连续两个季度低于 3%
- 证伪条件：中国采购持续下滑
- 证伪条件：AI 和软件收入长期不单独披露、无法验证增长

### management_governance: partial

按 Serenity 规则：一手材料尚未证明领导层连续。原文未出现公司层面CEO或CFO的姓名及在职确认，无法从现有段落证实领导层延续性；两起离职（CSTO及事业部CEO）均非公司级CEO/CFO/董事长，不触发"继任未定"条件；无开放性调查披露；但CSTO（AI战略核心职位）离任无继任者、分拆应税风险未解除，列为其他治理风险。

- 支持 [ev_9773c6272ee0fdb7](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000063/gehc-20261104.htm) (primary-document): Taha Kass-Hout notified GE HealthCare Technologies Inc. (“GE HealthCare”) that he will resign as Chief Science and Technology Officer. Mr. Kass-Hout’s last day at GE HealthCare will be December 31, 2026.
- 支持 [ev_fb3bfa2d9722bf6d](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000058/gehc-20261022.htm) (primary-document): Jeannette Bankes notified GE HealthCare that she will resign as President and CEO, Patient Care Solutions. Ms. Bankes' last day at GE HealthCare will be November 15, 2026.
- 缺口：一手材料未证明 CEO、CFO 在任

## GENB · complete

审查记录：`state/serenity-reviews/GENB-claude-545c49e5b0b65c8f8110.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图：上游为 Flagship Pioneering（提供专有基础 IP 许可）、Lonza AG（GB-0895 唯一药品制造商）、WuXi Biologics（GB-4362 唯一药品制造商）及 Roswell Park（GB-5267 CAR-T 制造商）；公司产品为 AI/ML 平台驱动的候选药物管线（GB-0895/GB-4362/GB-5267）；下游现阶段为 Novartis 和 Amgen 两家协作付款方，商业化后为政府及第三方医保付款方。财务结果均为实际数字：2026 年 Q3 合作收入从 $9.6M 降至 $4.2M，前九个月从 $28.6M 降至 $17.8M（Novartis 和 Amgen 均下降），原因是接近两项协议的履约义务完成，与"AI 平台采用带动收入/客户/合作增长"的论点不符；文件中无新客户或新合作证据，论点不获支持。

- 支持 [ev_e95d754258f2125e](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): obtained an exclusive, worldwide, royalty-bearing, sublicensable, transferable license from Flagship under such Foundational IP to develop, manufacture and commercialize any product or process or component thereof in the licensed field of human therapeutics and vaccines
- 支持 [ev_5c46c80557771165](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we are party to agreements with Lonza AG (“Lonza”), which is currently our sole provider of drug product for GB-0895
- 支持 [ev_5049b0c07d790e5f](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): WuXi Biologics (Cayman) Inc. (“WuXi”), which is currently our sole provider of drug product for GB-4362
- 支持 [ev_8cce74722fdc4bc7](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we intend to rely upon Roswell Park to manufacture GB-5267
- 支持 [ev_7b6e0acfa48e479b](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): commencement of our global Phase 3 clinical trial in severe asthma in the first quarter of 2026 and Chemistry, Manufacturing and Controls ("CMC") expenses
- 支持 [ev_b93286d42ab3276a](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we are currently conducting two global clinical trials for GB-0895 in patients with severe asthma
- 支持 [ev_3cb43b6325676688](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): given the specialized expertise required to manufacture CAR-T therapies, we intend to rely upon Roswell Park to manufacture GB-5267
- 支持 [ev_728a5dca1b5bb8d3](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Collaboration revenue consisted entirely of revenue from the Collaboration and License Agreement with Novartis (the “Novartis Collaboration Agreement”) and the Collaboration and License Agreement, as amended by the First Amendment dated October 5, 2022 and the Second Amendment dated December 12, 2023, with Amgen
- 支持 [ev_4e62521ae8bb0f3d](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): pursuant to the Amgen Collaboration Agreement we recognized revenue of $0.7 million from Amgen during the three months ended September 30, 2026 compared to $0.3 million during the three months ended September 30, 2025

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 2 条原文）。原文中可识别的壁垒仅有 GB-4362 的快速通道资格、生物类似药上市前 12 年的监管排他期，以及公司对专利组合和商业秘密的依赖；部分专利权来自许可方，属于公司依赖上游方的情形，构成反向依赖。公司自行运营 The Generate Platform 的 AI 模型软件和产品候选物的设计研发环节，但明确表示尚无销售、分销或营销职能，该节点依赖第三方。

- 支持 [ev_db9072b96a1399fb](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we have received Fast Track Designation for GB-4362
- 支持 [ev_29b53ce287ca10c1](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): The FDA cannot make approval of a biosimilar effective until 12 years after the reference product’s first licensure
- 支持 [ev_a9800e27dae635df](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we also rely on proprietary source code, trade secrets and know-how
- 支持 [ev_dca1a850c5fdf943](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): patents that may be issued may not include claims that cover a broad enough scope to prevent alternative solutions by competitors, including fast-follower products
- 支持 [ev_e7b1b1936cb8b618](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): In addition to patents, we also rely on proprietary source code, trade secrets and know-how.
- 反证 [ev_faff5f2d5edea66f](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): our competitors, many of which have substantially greater resources than we or our partners do, and many of which have made significant investments in competing technologies
- 反证 [ev_fa70aae79c017b47](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): fast-follower products
- 反证 [ev_b035ea193e7c6dc0](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): competitors may nonetheless pursue full BLAs
- 反证 [ev_a9fe4b459e242c4e](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Competitors may use our technologies and innovations in jurisdictions where we have not obtained patent protection to develop their own products
- 反证 [ev_407912586117a006](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): foreign competitors the ability to exploit these laws to create, develop, and market competing products using our technologies and patents
- 反证 [ev_cd21b47d518786db](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we, or current or future licensors or collaborators, might not have been the first to make the inventions covered by the issued patent or pending patent application that we license or own now or in the future
- 反证 [ev_da339d5e29c2d008](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): our competitors, many of which have substantially greater resources than we or our partners do, and many of which have made significant investments in competing technologies, may seek, or may already have sought or obtained, patents that will limit, interfere with or eliminate our ability to make, use and sell our product candidates
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 2 条原文）

### customer_dependency: partial

按 Serenity 规则：只有合作公告，最多 partial。原文未披露任何客户数量、使用量、付费客户或合同金额等采用指标；仅命名了 Amgen、Novartis、MD Anderson、Roswell Park、Zealand 五家合作方，均为研究协作安排，无付款或实际使用证据。此外，合作方拥有随时终止协议的权利，收入高度依赖合作方推进项目的意愿。

- 支持 [ev_4f83be2e28b36a71](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we are party to collaboration arrangements with Amgen, Novartis, MD Anderson, Roswell Park, and Zealand, pursuant to which we agreed to collaborate to discover and develop protein therapeutics
- 缺口：一手文件中的客户采用或使用证据

### pure_play: partial

全部收入为合作研究收入，公司专注于AI驱动药物发现平台（The Generate Platform）及临床候选药物开发，业务较为集中，但无具体业务分部数据支持明确判断。

- 支持 [ev_171762698bad7013](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): We have devoted most of our financial resources to research and development, including our clinical and nonclinical development activities and the development of The Generate Platform
- 缺口：业务分部数据
- 缺口：非核心业务收入占比
- 证伪条件：若证据显示公司在药物发现以外存在重大分散业务

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 2 条原文）。原文中可识别的壁垒仅有 GB-4362 的快速通道资格、生物类似药上市前 12 年的监管排他期，以及公司对专利组合和商业秘密的依赖；部分专利权来自许可方，属于公司依赖上游方的情形，构成反向依赖。公司自行运营 The Generate Platform 的 AI 模型软件和产品候选物的设计研发环节，但明确表示尚无销售、分销或营销职能，该节点依赖第三方。

- 支持 [ev_07ae6b9f165485fd](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we use AI in certain aspects of The Generate Platform
- 支持 [ev_adf1ee7d5e862d21](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): engineering, development, manufacture and commercialization of other potential product candidates including, but not limited to, compositions and methods of use
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 2 条原文）

### earnings_validation: partial

按 Serenity 规则：标明日期的实际结果不支持论点。供应链图：上游为 Flagship Pioneering（提供专有基础 IP 许可）、Lonza AG（GB-0895 唯一药品制造商）、WuXi Biologics（GB-4362 唯一药品制造商）及 Roswell Park（GB-5267 CAR-T 制造商）；公司产品为 AI/ML 平台驱动的候选药物管线（GB-0895/GB-4362/GB-5267）；下游现阶段为 Novartis 和 Amgen 两家协作付款方，商业化后为政府及第三方医保付款方。财务结果均为实际数字：2026 年 Q3 合作收入从 $9.6M 降至 $4.2M，前九个月从 $28.6M 降至 $17.8M（Novartis 和 Amgen 均下降），原因是接近两项协议的履约义务完成，与"AI 平台采用带动收入/客户/合作增长"的论点不符；文件中无新客户或新合作证据，论点不获支持。

- 反证 [ev_d9f63a3961848525](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Collaboration revenue decreased to $4.2 million for the three months ended September 30, 2026 compared to $9.6 million for the three months ended September 30, 2025.
- 反证 [ev_047ceeb0e4449347](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Total revenue recognized pursuant to the Novartis Collaboration Agreement was $3.5 million during the three months ended September 30, 2026 compared to $9.3 million during the three months ended September 30, 2025.
- 反证 [ev_01efa90484b888df](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Collaboration revenue decreased by $10.8 million to $17.8 million for the nine months ended September 30, 2026 from $28.6 million for the nine months ended September 30, 2025.
- 反证 [ev_6c12ab21bbbf33e3](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Revenue under the Novartis Collaboration Agreement was $15.6 million and $22.7 million for the nine months ended September 30, 2026 and 2025, respectively.
- 反证 [ev_bfe6556734afe56c](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Revenue under the Amgen Collaboration Agreement was $2.1 million and $5.9 million for the nine months ended September 30, 2026 and 2025, respectively.
- 缺口：按 Serenity 规则：标明日期的实际结果不支持论点

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件段落提供了供应（单一供应商依赖、GPU短缺）、需求（报销不确定性、定价压控）、替代（生物类似药监管放宽）和地缘政治（美中贸易摩擦、WuXi依赖）四个维度的具体反驳证据，反论案例已审查完毕，风险是否实质化有待后续可观测事件验证。

- 反证 [ev_c3cb6c3a2445a430](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we are party to agreements with WuXi, which is currently our sole provider of drug product for GB-4362, and Lonza, which is currently our sole provider of drug product for GB-0895
- 反证 [ev_3384c01e20cfacc8](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Although we have not experienced any significant disruption as a result of our reliance on limited or sole source suppliers, we have a limited operating history and cannot assure you that we will not experience disruptions in our supply chain in the future
- 反证 [ev_668ced3c5fca8235](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): current demand for certain types of GPUs and networking equipment far exceeds supply, impacting the price and availability of such hardware
- 反证 [ev_24ab4fb7709df82a](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): we may face competition for access to manufacturing facilities as there are a limited number of CDMOs operating under cGMPs that are capable of manufacturing our product candidates
- 反证 [ev_64044d1bd7ee0d5b](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Sales of our product candidates will depend substantially, both domestically and abroad, on the extent to which the costs of our product candidates will be paid by health maintenance, managed care, pharmacy benefit and similar healthcare management organizations
- 反证 [ev_771d882376a2c6f6](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): increasingly high barriers are being erected to the entry of new products
- 反证 [ev_b3b8235c05adda69](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Historically, products launched in the EU do not follow price structures of the United States and generally prices tend to be significantly lower
- 反证 [ev_7db1fb52105a6bcf](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): ethical, social and legal concerns about the application of AI to research and development of products could result in additional regulations restricting access to or otherwise limit demand for our products
- 反证 [ev_ce1394f6b6e4d3a3](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): FDA discussed the potential for sponsors under FDA draft guidance issued in 2024 to demonstrate interchangeability without conducting so-called “switching” studies and the potential for sponsors under FDA draft guidance issued in 2025 to demonstrate biosimilarity without conducting comparative efficacy studies
- 反证 [ev_52219caf95c8a8f9](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): The approval of a biosimilar of our product candidate could have a material adverse impact on our business due to increased competition and pricing pressure
- 反证 [ev_2626f8966c4cc5de](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Our competitors may also succeed in developing, acquiring or licensing technologies and drug products that are more effective or less costly than our product candidates, which could render our product candidates obsolete and noncompetitive
- 反证 [ev_771366b32eb05ed5](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): It is possible further tariffs may be imposed that could affect imports of active pharmaceutical ingredients (“APIs”) used in our product candidates, or our business may be adversely impacted by retaliatory trade measures taken by China or other countries, including restricted access to such raw materials
- 反证 [ev_6d310a4830ed6bc9](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): there is currently significant uncertainty about the future relationship between the United States and various other countries, including China, with respect to trade policies, treaties, government regulations and tariffs
- 反证 [ev_e187936fc4920cbf](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): political unrest, terrorism, labor disputes and economic instability resulting in the disruption of trade from foreign countries in which our products are manufactured
- 证伪条件：WuXi与公司关系破裂或美国政府限制WuXi业务，导致GB-4362供应中断且无法在合理时间内找到替代CDMO
- 证伪条件：FDA正式批准GENB生物候选产品的生物类似药，触发价格竞争和市场份额侵蚀
- 证伪条件：主要商业保险公司或CMS明确拒绝覆盖或设定明显低于成本的报销水平，使产品商业化无法实现盈利
- 证伪条件：美国对中国原料药征收重大关税，导致制造成本大幅上升并延误临床供应
- 证伪条件：竞争对手在GENB目标适应症中率先获批疗效更优或价格更低的产品，抢占市场先机
- 证伪条件：GPU供应持续紧张或价格大幅上涨，致使Generate Platform开发成本超出财务承受能力
- 证伪条件：Section 382所有权变更触发NOL使用限制，消除公司依赖的3.318亿美元联邦亏损结转的税务优势

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026年11月12日签署的10-Q显示，Michael Nally 以 CEO 兼董事身份、Jason Silvers 以总裁兼 CFO 身份签署季度报告，两人均在任。段落中未披露任何调查事项、继任问题或其他治理风险。

- 支持 [ev_79ca15dbb19da760](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Michael Nally, M.B.A. Chief Executive Officer and Director (Principal Executive Officer)
- 支持 [ev_73d90b33980947d6](https://www.sec.gov/Archives/edgar/data/2100782/000119312526456890/ck0002100782-20260930.htm) (primary-document): Jason Silvers, M.D., J.D. President and Chief Financial Officer (Principal Financial and Accounting Officer)

## GH · complete

审查记录：`state/serenity-reviews/GH-claude-30cc7ec6bc7bc7bea7cf.json`

### supply_chain_map: partial

证据显示上游依赖Illumina独家测序仪和试剂供应，下游客户涵盖临床医生、生物制药公司和国际实验室合作伙伴，但各节点之间的具体商业关系和物流流程未完整呈现；单一实验室设施构成供应链集中风险。

- 支持 [ev_73eacf9bd68b87c3](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): We rely on a limited number of suppliers or, in some cases, sole suppliers, including Illumina Inc., or Illumina, for certain sequencers, reagents, blood tubes and other equipment
- 支持 [ev_00a853a6fe15467f](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): We currently derive the majority of our revenue from tests performed at a single laboratory facility located in Redwood City, California
- 支持 [ev_b3856b78ca3a64f6](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): A significant customer is any biopharmaceutical customer, clinical testing payer, or international laboratory partner that represents 10% or more of the Company’s total revenue
- 缺口：上游原材料到测序仪的完整物料清单
- 缺口：各下游客户群体的收入拆分比例
- 缺口：国际分销合作伙伴的具体名称
- 证伪条件：披露Illumina替代供应商的资质认证时间表
- 证伪条件：新建第二实验室设施的公告

### chokepoint_evidence: unknown

证据仅显示GH依赖Illumina作为独家测序仪供应商，说明GH处于一个瓶颈节点的下游，而非自身控制瓶颈节点；专利组合处于多项挑战之中，不能构成可靠的替代壁垒；没有任何证据表明GH在其所在供应链中拥有高度集中的供应控制力。

- 反证 [ev_6d14fba502e30c82](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): We rely on Illumina as the sole supplier of the sequencers and as the sole provider of maintenance and repair services for these sequencers
- 反证 [ev_a9e79848eb284e9d](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): Some of such patent rights are being challenged, including at the United States Patent and Trademark Office, or USPTO, in post-grant proceedings, at the European Patent Office, or EPO, in opposition proceedings
- 缺口：GH在液体活检检测市场的全球市占率数据
- 缺口：竞争对手替代GH测试所需的再认证时间
- 缺口：GH独有技术壁垒的具体描述
- 证伪条件：Foundation Medicine、Roche或Exact Sciences取得与GH相当的市场份额的披露
- 证伪条件：任何主要医院系统从GH转向竞争对手的记录

### customer_dependency: partial

10-Q披露客户A在2026年第三季度和前九个月均占总收入的28%，表明客户集中度显著；收入来自肿瘤临床检测和生物制药服务两条线，说明存在真实客户采购关系，但客户身份匿名，无法核实是否为超大规模云计算或科技公司。

- 支持 [ev_af188616d5eded96](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Customer A 28 % 29 % 28 % 29 % 15 % 23 %
- 支持 [ev_4bc09d04bb038a92](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Oncology revenue is recognized at the time results of the test are reported to physicians
- 支持 [ev_3df8ea70c2bd5d4e](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Biopharma and data revenue includes amounts derived from the delivery of the Company's tests for biopharmaceutical customers
- 缺口：客户A的具体身份
- 缺口：主要生物制药合同的披露名称和合同期限
- 缺口：设计锁定条款或独家协议的证据
- 证伪条件：客户A明确被识别为非生物制药/非系统性买家
- 证伪条件：客户A收入份额在未来季度显著下降

### pure_play: partial

两个收入板块（肿瘤临床检测和生物制药/数据服务）均属精准肿瘤学液体活检领域，未见无关多元化，符合纯标的特征；但证据未提供各板块的具体收入金额或占比，无法量化主题敞口。

- 支持 [ev_a64bb5619310a1db](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Biopharma and data revenue also includes amounts derived from the performance of the Company's service agreements with biopharmaceutical customers, primarily comprised of companion diagnostic development and regulatory approval, monitoring and maintenance, GuardantINFORM data services and GuardantConnect referral services
- 缺口：各收入板块的具体金额或百分比占比
- 缺口：任何非肿瘤业务线的披露
- 证伪条件：非肿瘤业务收入超过总收入20%的披露

### multi_node_control: unknown

证据仅显示GH在单一实验室设施运营液体活检检测服务，GuardantINFORM为数据服务产品，但这两者均属于同一服务层次，不构成供应链上相互关联的不同节点控制；无垂直整合证据。

- 反证 [ev_00a853a6fe15467f](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): We currently derive the majority of our revenue from tests performed at a single laboratory facility located in Redwood City, California
- 缺口：GH是否控制测序试剂、文库制备或生物信息学分析等上游节点的证据
- 缺口：GH是否向其他实验室提供技术平台或授权的披露
- 证伪条件：GH收购或自建上游原材料/测序基础设施的公告

### earnings_validation: partial

10-Q提供了截至2026年9月30日的实际财务数据：前九个月净亏损3.566亿美元（同比扩大约24%），第三季度净亏损1.244亿美元；公司有实际收入（客户A占28%），为商业化阶段公司，但亏损持续扩大且证据中未披露现金余额，无法评估资金充足性。

- 支持 [ev_1ab5407c65d0763d](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Net loss, basic and diluted $ ( 124,362 ) $ ( 92,725 ) $ ( 356,579 ) $ ( 287,783 )
- 支持 [ev_857b934b5e234eb4](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): The majority of the Company’s accounts receivable arises from the delivery of the Company's tests, and the performance of the Company's service and partnership agreements with biopharmaceutical companies and international laboratory partners
- 反证 [ev_5a198d590bd07d38](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Net loss per share, basic and diluted $ ( 0.93 ) $ ( 0.74 ) $ ( 2.68 ) $ ( 2.32 )
- 缺口：现金及现金等价物余额
- 缺口：收入同比增长数据
- 缺口：毛利率趋势
- 证伪条件：收入环比下降或客户A收入份额显著萎缩的季度披露

### counter_thesis: partial

证据中存在多个具体反驳因素：TwinStrand专利诉讼陪审团裁决（2023年11月）对公司不利，构成实质性法律风险；Illumina独家供应商依赖造成供应端集中风险；亏损持续扩大（前九个月同比增加约6900万美元）。估值压力、替代技术路径（如纳米孔测序）和地缘政治维度在证据中未被检验。

- 支持 [ev_556845b39882c12a](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): TwinStrand Biosciences, Inc. and the University of Washington filed a lawsuit for patent infringement against us in August 2021 and a jury verdict was entered against us in November 2023
- 支持 [ev_33420cd07324a421](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm) (primary-document): Any disruption in operations of Illumina or other sole or limited suppliers or termination or suspension of our relationships with them could materially and adversely impact our supply chain and laboratory ope
- 支持 [ev_1ab5407c65d0763d](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000044/gh-20260930.htm) (primary-document): Net loss, basic and diluted $ ( 124,362 ) $ ( 92,725 ) $ ( 356,579 ) $ ( 287,783 )
- 缺口：竞争对手（Foundation Medicine、Exact Sciences）市场份额数据
- 缺口：Oxford Nanopore等替代测序技术对Illumina依赖的颠覆性评估
- 缺口：CMS报销政策变化的影响分析
- 缺口：估值倍数与同类公司的比较
- 证伪条件：TwinStrand判决赔偿金额超过公司现金储备
- 证伪条件：Illumina终止与GH的供应协议
- 证伪条件：主要商业保险公司拒绝报销GH核心检测产品

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。两位联合CEO（Helmy Eltoukhy、AmirAli Talasaz）及CFO（Michael Brian Bell）均有原文确认在任；11月8-K第5.02条内容为绩效股权激励授予，非离任披露；段落未披露任何未结政府/监管/董事会调查，亦无继任未定情形。

- 支持 [ev_d0959b6c731bc6ae](https://www.sec.gov/Archives/edgar/data/1576280/000119312526444416/d457424d8k.htm) (primary-document): each of the Company’s founders and Co-Chief Executive Officers, Helmy Eltoukhy and AmirAli Talasaz (the “Co-CEOs”)
- 支持 [ev_e2258b8f88702620](https://www.sec.gov/Archives/edgar/data/1576280/000119312526444416/d457424d8k.htm) (primary-document): approved the grant of performance-based restricted stock units (“PSU Awards”) under the Company’s 2018 Incentive Award Plan (the “Plan”) to each of the Company’s founders and Co-Chief Executive Officers, Helmy Eltoukhy and AmirAli Talasaz
- 支持 [ev_bafe4e0baa5e6521](https://www.sec.gov/Archives/edgar/data/1576280/000170282426000018/xslF345X06/wk-form4_1797548644.xml) (primary-document): X Officer (give title below) Other (specify below) Chief Financial Officer
- 支持 [ev_4e4f900f20308ee5](https://www.sec.gov/Archives/edgar/data/1576280/000170282426000018/xslF345X06/wk-form4_1797548644.xml) (primary-document): Bell Michael Brian (Last) (First) (Middle)
- 支持 [ev_45dbf24cc3fe02e2](https://www.sec.gov/Archives/edgar/data/1576280/000119312526444416/d457424d8k.htm) (primary-document): The Board believes that the Co-CEOs’ continued leadership is critical as the Company advances its growth strategy
- 支持 [ev_e8f503acf842d366](https://www.sec.gov/Archives/edgar/data/1576280/000119312526444416/d457424d8k.htm) (primary-document): subject to the Co-CEO’s continued service through that date

## GLUE · complete

审查记录：`state/serenity-reviews/GLUE-claude-a2aaab5678e7699bcde4.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 6 条原文）。供应链图：上游为无名合同制造商（含独家供应商）提供临床用原料药和制剂，以及乌克兰、中国供应商提供 MGD 文库扩展服务与材料；公司核心产品为 AI/ML 驱动的 QuEEN™ 发现引擎及其产出的 MGD 候选药；下游付费方为 Roche（合作研究协议）和 Novartis（2024/2025 两项授权协议）。全部实际财务数据均与"QuEEN™ 被采用带动收入与合作伙伴增长"的论点一致——2025 年 9 月 Novartis 明确基于 QuEEN™ 签订新合作并预付 1.2 亿美元，2026 年 Q3 合作收入同比从 1280 万跃至 5440 万美元，2024 Novartis 协议触发 5000 万和 3750 万美元里程碑，Roche 递延收入持续确认；利息收入与论点无关，无矛盾数据。

- 支持 [ev_04f9a2a2d4c9d414](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): We currently have a supplier based in Ukraine which supplies us with services and materials related to the ongoing expansion of our library of MGDs.
- 支持 [ev_26946bbfd2df4653](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): We also have a supplier based in China which supplies us with services and materials to support the ongoing expansion of our library of MGDs and materials for use in the preclinical and clinical development of our product candidates, including for MRT-2359
- 支持 [ev_25f3cbfb3bf04106](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the Company will apply its proprietary AI/ML-enabled QuEEN™ engine for the discovery and development of degraders for the First Licensed Program and the Optioned I&I Programs
- 支持 [ev_22cae72cbd8c50c1](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): continued development of the Company’s QuEEN TM discovery engine
- 支持 [ev_4d255e8aba3fa579](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the Company granted to Novartis an exclusive, royalty-bearing, sublicensable and transferable license to develop, manufacture, and commercialize VAV1 MGDs, including MRT-6160
- 支持 [ev_d1e87e959f43fdf8](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): research performed for our collaborations with Roche and Novartis
- 支持 [ev_4d255e8aba3fa579](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the Company granted to Novartis an exclusive, royalty-bearing, sublicensable and transferable license to develop, manufacture, and commercialize VAV1 MGDs, including MRT-6160
- 支持 [ev_55dc281f49a26e91](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the Company granted to Novartis an exclusive, royalty-bearing, sublicensable and transferable license to degraders for one immunology and inflammation, or I&I program, or the First Licensed Program, and the option to obtain exclusive, royalty-bearing, sublicensable and transferable licenses with respect to two additional programs from the Company’s growing preclinical immunology portfolio
- 支持 [ev_2e5c90dba7be3955](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): The Licensed Programs will be further developed and commercialized by Novartis, unless otherwise agreed to by the parties in accordance with the 2025 Novartis Agreement.
- 支持 [ev_00945e1675d389fc](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): In September 2026, the Company announced that Novartis initiated a Phase 2 clinical study of MRT-6160 (DD
- 支持 [ev_56ea4be59a1e516c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Collaboration revenue of $54.4 million and $12.8 million for the three months ended September 30, 2026 and 2025, respectively, represents revenue recorded under our collaboration and license agreements with Roche and Novartis.

### chokepoint_evidence: pass

按 Serenity 规则：有具体的供应集中或替代壁垒证据（沿用上次核实、仍在当前文件中的 15 条原文）。公司持有53个待审专利家族及12个覆盖QuEEN™引擎的专利家族，并以独家许可形式将VAV1项目和I&I项目授权给诺华、将靶点项目授权给罗氏，合作方依赖公司专利和专有技术；文件未点名任何具体竞争对手或替代产品。公司自主运营QuEEN™ AI发现引擎（模型/软件节点）和药物设计节点，临床研究委托第三方供应商执行，VAV1及相关I&I项目的后期开发和商业化分别由诺华和罗氏负责。

- 支持 [ev_b18fac4ac145da57](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): we solely owned a patent portfolio that included fifty-three (53) pending patent families, including pending patent applications filed under the PCT, national and regional phase patent applications, and multiple pending United States provisional patent applications
- 支持 [ev_c47adcd906628d25](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): our patent portfolio related to our QuEEN TM discovery engine included twelve patent families
- 支持 [ev_75e28f4f4e9d259d](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Roche will have a worldwide, exclusive license under patents and know-how controlled by us to develop and commercialize products directed to applicable targets
- 支持 [ev_39b5e7e85508edb5](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): we granted to Novartis an exclusive, royalty-bearing, sublicensable and transferable license to develop, manufacture, and commercialize VAV1 MGDs, including MRT-6160
- 支持 [ev_3d513e80d5fe6688](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): we will apply our proprietary AI/ML-enabled QuEEN™ engine for the discovery and development of degraders for the First Licensed Program and the Optioned I&I Programs
- 支持 [ev_5abab1b54c84c963](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Our patent portfolio related to our VAV1 program has been exclusively licensed to Novartis.
- 支持 [ev_526fce81ffa6a9ff](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Roche will have a worldwide, exclusive license under patents and know-how controlled by us to develop and commercialize products directed to applicable targets.
- 支持 [ev_016525be0a72a17c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Our portfolio is built to cover our MGDs product candidates and various uses thereof, and our industry-leading QuEEN TM discovery engine
- 反证 [ev_98068075327de014](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Costs for certain research and development activities are recognized based on an evaluation of the progress to completion of specific tasks using information and data provided to us by our vendors and third-party service providers.
- 反证 [ev_f5d82dfba6b721c3](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Novartis is responsible for all subsequent development and commercial activities starting at Phase 2

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。GLUE（Monte Rosa Therapeutics）的"客户"为 Roche 和 Novartis 两家合作方。Novartis 2024 协议总交易价 1.5 亿美元（全部为预付款），并已触发 5000 万美元里程碑付款（Novartis Phase 2 首位患者入组）；2026 年前三季度合作收入 6754 万美元，均已实际入账，属于有合同依据的已承诺支出。Roche 合作协议（2023 年 10 月）仅有合作公告，原文未披露支付金额，列为合作伙伴关系。公司明确表示未来数年收入将主要依赖现有两份合作协议，客户集中度极高。

- 支持 [ev_7c371c03c174064b](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): The Company has determined the total transaction price to be $ 150 million, which consists solely of the upfront payment.
- 支持 [ev_ef56fa4eb075f06c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the Company has earned $ 50 million in connection with achievement of a milestone associated with the first patient visit of a Novartis Phase 2 study evaluating MRT-6160 (DDY391) in participants with Sjögren’s disease
- 支持 [ev_65f79a07f4c1023f](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Collaboration revenue $ 67,544 $ 120,891 $ (53,347 )
- 支持 [ev_85934cf0b6dc79c6](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): we entered into a collaboration and license agreement, or the Roche Agreement, with Roche for the discovery and development of MGDs against targets in cancer and neurological diseases
- 支持 [ev_9070e1fe4e6f1d1e](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): In October 2023, Monte Rosa AG entered into a collaboration and license agreement, or the Roche Agreement, with Roche Basel and Roche US, and together with Roche Basel, Roche.
- 支持 [ev_013fc6c3a647dc62](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): We believe our global license agreement with Novartis will accelerate and broaden the scope of clinical development of MRT-6160 while retaining substantial value for us, including through milestone payments

### pure_play: pass

公司明确披露仅有单一经营分部，全部收入来自MGD合作协议，无多元化业务，是分子胶降解剂领域的纯粹标的。

- 支持 [ev_c8a83ad7d12df95e](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): The Company manages its operations as a single operating and reportable segment committed to developing a portfolio of novel and proprietary MGDs.
- 支持 [ev_78bdbd8bd328fdb3](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Revenue: Collaboration revenue $ 123,672 $ 75,622
- 证伪条件：若公司进入非MGD业务领域并产生独立分部收入

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 15 条原文）。公司持有53个待审专利家族及12个覆盖QuEEN™引擎的专利家族，并以独家许可形式将VAV1项目和I&I项目授权给诺华、将靶点项目授权给罗氏，合作方依赖公司专利和专有技术；文件未点名任何具体竞争对手或替代产品。公司自主运营QuEEN™ AI发现引擎（模型/软件节点）和药物设计节点，临床研究委托第三方供应商执行，VAV1及相关I&I项目的后期开发和商业化分别由诺华和罗氏负责。

- 支持 [ev_1e67fc3e65e12cb4](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): our industry-leading QuEEN TM discovery engine
- 支持 [ev_1d5165449b38b732](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Most of our research and development expenses have been related to the development of our QuEEN TM discovery engine and advancement of our GSPT1, NEK7, and VAV1 programs, and advancement of our disclosed and undisclosed programs including for CDK2 and CCNE1
- 支持 [ev_c47adcd906628d25](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): our patent portfolio related to our QuEEN TM discovery engine included twelve patent families
- 支持 [ev_3d513e80d5fe6688](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): we will apply our proprietary AI/ML-enabled QuEEN™ engine for the discovery and development of degraders for the First Licensed Program and the Optioned I&I Programs
- 支持 [ev_36ba37d06abc937f](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): laboratory supplies and materials used for internal research and development activities
- 支持 [ev_6bf27e2e13c7ce41](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): We were responsible for completing the Phase 1 clinical study and Novartis is responsible for all subsequent development and commercial activities starting at Phase 2.
- 支持 [ev_016525be0a72a17c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Our portfolio is built to cover our MGDs product candidates and various uses thereof, and our industry-leading QuEEN TM discovery engine
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 15 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图：上游为无名合同制造商（含独家供应商）提供临床用原料药和制剂，以及乌克兰、中国供应商提供 MGD 文库扩展服务与材料；公司核心产品为 AI/ML 驱动的 QuEEN™ 发现引擎及其产出的 MGD 候选药；下游付费方为 Roche（合作研究协议）和 Novartis（2024/2025 两项授权协议）。全部实际财务数据均与"QuEEN™ 被采用带动收入与合作伙伴增长"的论点一致——2025 年 9 月 Novartis 明确基于 QuEEN™ 签订新合作并预付 1.2 亿美元，2026 年 Q3 合作收入同比从 1280 万跃至 5440 万美元，2024 Novartis 协议触发 5000 万和 3750 万美元里程碑，Roche 递延收入持续确认；利息收入与论点无关，无矛盾数据。

- 支持 [ev_56ea4be59a1e516c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Collaboration revenue of $54.4 million and $12.8 million for the three months ended September 30, 2026 and 2025, respectively, represents revenue recorded under our collaboration and license agreements with Roche and Novartis.
- 支持 [ev_05acfc18c214eb32](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the $50 million to be received from Novartis was recognized as collaboration revenue in the three and nine months ended September 30, 2026 and was recorded in collaboration receivable as of September 30, 2026.
- 支持 [ev_36ff14f9c8124d52](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): The first patient visit, which occurred subsequent to September 30, 2026, triggered a $37.5 million milestone payment to us.
- 支持 [ev_32f4ef26a48c6d1c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): In September 2025, we received a $120.0 million non-refundable upfront payment from Novartis.
- 支持 [ev_6e2468e83fe7f9ac](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): $ 1.8 million of revenue related to the 2025 Novartis Agreement has been recognized as collaboration revenue in the consolidated statements of operations and comprehensive loss
- 支持 [ev_b972eb8b03db6098](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Total Roche Agreement deferred revenue $ 13,162 $ 22,657
- 支持 [ev_bb36b57c9e6242c1](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the $ 150 million upfront payment for the 2024 Novartis Agreement

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件明确揭示供应链单点风险（无冗余备用安排、乌克兰/中国供应商地缘政治敞口）、合作收入递减趋势、以及竞争替代压力，反论基础充分，但公司尚无商业化产品，多数风险属于预防性披露而非已实现损失。

- 反证 [ev_cc4b3d213906cec3](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): we do not currently have arrangements in place for a redundant or second-source supply of all drug product or drug substance in the event any of our current suppliers of such drug product and drug substance cease their operations for any reason
- 反证 [ev_120fdfebaf8dbafd](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): the technical skills required to manufacture our products or product candidates may be unique or proprietary to the original supplier and we may have difficulty, or there may be contractual restrictions prohibiting us from, transferring such skills to a back-up or alternate supplier
- 反证 [ev_1faf87bce08a15c6](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): If we are able to find a replacement supplier, such replacement supplier would need to be qualified and may require additional regulatory approval, which could result in further delay
- 反证 [ev_51bc60ad997472fe](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Our competitors also may obtain FDA or other regulatory approval for their drugs more rapidly than we may obtain approval for ours, which could result in our competitors establishing a strong market position before we or our collaborators are able to enter the market
- 反证 [ev_6dbfeeadaf56a55e](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): To date through September 30, 2026, a total of $ 55.8 million related to the Roche Agreement has been recognized as collaboration revenue
- 反证 [ev_ecf954e1fe3ca876](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): The remaining $ 13.2 million of the upfront payment and subsequent milestone and replacement target payments related to customer options are recorded as deferred revenue
- 反证 [ev_107dd14303e03abb](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Net cash used in operating activities of $122.5 million during the nine months ended September 30, 2026 was attributable to our net loss of $84.8 million
- 反证 [ev_4030eb9b1afdd49f](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): Our commercial opportunity could be reduced or eliminated if our competitors develop and commercialize drugs that are safer, more effective, have fewer or less severe side effects, are more convenient or are less expensive than any drugs that we or our collaborators may develop
- 反证 [ev_f2a7b2a37052152d](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): The key competitive factors affecting the success of all of our current or future product candidates, if approved, are likely to be their efficacy, safety, convenience, price, the level of generic competition and the availability of reimbursement from government and other third-party payors
- 反证 [ev_5fad0b45b303c391](https://www.sec.gov/Archives/edgar/data/1826457/000119312526109360/glue-20251231.htm) (primary-document): We also have a supplier based in China which supplies us with services and materials to support the ongoing expansion of our library of MGDs and materials for use in the preclinical and clinical development of our product candidates, including for MRT-2359, and recent changes in U.S.-China trade policies, and a number of other economic and geopolitical factors both in China and abroad could affect the ability for such supplier to meet our ongoing demand
- 反证 [ev_424a38b5793f9ba4](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): the effect of any geopolitical conflicts or new or increased international tariffs, including mitigation efforts and economic effects, on any of the foregoing or other aspects of our business operations, including but not limited to our preclinical studies, ongoing clinical trials and future clinical trials
- 证伪条件：MRT-2359或其他主要候选药物在关键临床试验中出现安全性或有效性失败
- 证伪条件：Roche或Novartis依据合作协议条款提前终止合作，导致里程碑付款中断
- 证伪条件：乌克兰或中国供应商中断服务，造成MGD库扩展或临床材料供应停滞且无法在合理时间内找到替代供应商
- 证伪条件：竞争对手的分子胶降解剂率先获得FDA批准并建立市场主导地位
- 证伪条件：运营现金消耗速度持续超出预期（如九个月内净亏损8480万美元的趋势加速），在下一个重大里程碑支付前耗尽现金储备
- 证伪条件：支付方（政府或商业保险）拒绝为未来获批产品提供充分报销覆盖

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。截至2026年11月5日（最新10-Q签署日），Markus Warmuth仍在任CEO并同时兼任首席财务官职能（PFO），公司无独立CFO；代理声明及最新10-Q均未披露任何开放性法律程序或监管调查；无领导层空缺或未定继任的变动公告。

- 支持 [ev_8ec47d6ffc78c982](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Markus Warmuth Chief Executive Officer (Principal Executive Officer and Principal Financial Officer)
- 支持 [ev_c987b8d0390ff36c](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Date: November 5, 2026 By: /s/ Markus Warmuth Markus Warmuth Chief Executive Officer (Principal Executive Officer and Principal Financial Officer)
- 支持 [ev_0df56cdcfa5da58f](https://www.sec.gov/Archives/edgar/data/1826457/000119312526191439/glue-20260429.htm) (primary-document): There are no material legal proceedings to which any of our directors is a party adverse to us or any of our subsidiaries or in which any such person has a material interest adverse to us or our subsidiary.
- 支持 [ev_0df56cdcfa5da58f](https://www.sec.gov/Archives/edgar/data/1826457/000119312526191439/glue-20260429.htm) (primary-document): There are no material legal proceedings to which any of our directors is a party adverse to us or any of our subsidiaries or in which any such person has a material interest adverse to us or our subsidiary.
- 支持 [ev_8ec47d6ffc78c982](https://www.sec.gov/Archives/edgar/data/1826457/000119312526448568/glue-20260930.htm) (primary-document): Markus Warmuth Chief Executive Officer (Principal Executive Officer and Principal Financial Officer)
- 支持 [ev_bc0506c06d060c69](https://www.sec.gov/Archives/edgar/data/1826457/000119312526191439/glue-20260429.htm) (primary-document): Markus Warmuth, M.D., our President and Chief Executive Officer; (2) Filip Janku, M.D., Ph.D., our Chief Medical Officer; and (3) Philip Nickson, J.D., Ph.D., our Chief Business and Legal Officer

## GRAL · complete

审查记录：`state/serenity-reviews/GRAL-claude-62f39e2e04442e8ecd05.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 2 条原文）。供应链图显示上游依赖 Illumina（测序仪/试剂及供商协议）、Madison/Streck（采血管）、Twist（DNA 探针）三家独家供应商以及香港中文大学/Cirina 许可协议；公司产品为 Galleri MCED 筛查检测（基于甲基化模式 ML）；下游付费方涵盖医疗机构、雇主、数字健康平台、CMS、个人等，Samsung 为战略合作和投资方。财务结果方面，Galleri 筛查收入与销量连续多期双位数增长（FY2023→FY2025：$75M→$109M→$139M；2026 年前九个月同比+24%、销量+36%），与 AI 产品采用驱动收入和合作伙伴增长的论点一致；开发服务收入（制药合作方试点）2025 年-49%、2026 年前九个月-55%，与合作伙伴收入增长的论点不一致。

- 支持 [ev_bd3eae8b8b234a5f](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Illumina, Inc. is our sole supplier of sequencers and certain laboratory reagents
- 支持 [ev_5020dd92a17877d5](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Amended and Restated Supply and Commercialization Agreement, dated as of February 28, 2017, by and between Illumina, Inc. and GRAIL, Inc., as amended on September 27, 2017, August 18, 2021 and on May 18, 2023
- 支持 [ev_8e40a27b8f1ce375](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Madison (who acquired our blood collection tube manufacturer Streck, Inc. in 2023) is our sole supplier of tubes used for sample collection
- 支持 [ev_6e0d311fc66bedd2](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Twist is the sole supplier of our DNA probes
- 支持 [ev_a942d64ae7831df2](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): License Agreement by and between The Chinese University of Hong Kong and Cirina Limited (No. TC1510005), dated as of April 7, 2016, as amended May 29, 2017
- 支持 [ev_4d2b4cc2161988e4](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): License Agreement by and between The Chinese University of Hong Kong and Cirina Limited (No. TC1711655), dated as of May 29, 2017
- 支持 [ev_242dfe96aa7e25f0](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Amended and Restated Supply and Commercialization Agreement, dated as of February 28, 2017, by and between Illumina, Inc. and GRAIL, Inc.
- 支持 [ev_5ae3f3cabae708b9](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): screening for the early detection of multiple types of cancer in adults aged 50 years and older
- 支持 [ev_de10cb6af8bd0062](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): we submitted a PMA for Galleri to the FDA in January 2026
- 支持 [ev_839f2bda74e092b8](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Galleri has not been approved or cleared by the FDA, FDA approval is currently not required to market our test in the United States
- 支持 [ev_6a8bb90ad925cde2](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Samsung Stock Purchase Agreement, dated as of October 16, 2025, by and among the Company, Samsung C&T Corporation (“Samsung C&T”), Samsung Electronics Singapore Pte. Ltd. (together with Samsung C&T, the “Samsung Investors”), and Samsung Electronics Co., Ltd.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 15 条原文）。壁垒方面：公司自有或独家授权涵盖甲基化分析、癌症信号起源识别和化学检测的专利（company_controls），同时依赖香港中文大学的独家授权专利及 Illumina 的供应与知识产权协议（company_depends）；临床数据集（"基因组医学领域最大临床项目"）构成客户层面的转换壁垒。自营环节方面：公司在 Galleri 上自主完成检测设计（cfNA 测序、甲基化特征、生物信息学分类器）、临床数据生成、机器学习模型软件开发及实验室样本处理；国际市场销售依赖第三方分销商，测序仪器与知识产权依赖 Illumina。

- 支持 [ev_78f3aa8e9ac1f3d2](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): we own or exclusively license 156 issued or granted patents worldwide directed to systems, software, methods, compositions, mixtures, or kits for methylation analysis
- 支持 [ev_a081cf30748e6b8f](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): we own or exclusively license 75 issued or granted patents worldwide directed to systems, software, methods, or kits for determining cancer signal of origin
- 支持 [ev_3d4f7906837ad99d](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): we own or exclusively license 60 granted or issued patents worldwide directed to methods, assay panels, compositions, or software for assay chemistry and techniques
- 支持 [ev_ec0ff3091ed3ec98](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): our extensive and robust datasets generated from our clinical studies, our demonstrated test performance, our clinical program that we believe is the largest in genomic medicine
- 支持 [ev_bfaf6aeed7389ddb](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): broader adoption of enhanced ordering pathways enabled by EHR integrations
- 支持 [ev_7908fdc894c78284](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): designed and executed what we believe is the largest clinical program in genomic medicine to date
- 支持 [ev_0d260474b6e18828](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): with respect to methylation analysis, which is a foundational technology underlying our current products, we own or exclusively license 156 issued or granted patents worldwide directed to systems, software, methods, compositions, mixtures, or kits for methylation analysis
- 支持 [ev_6c372b168c57e900](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): with respect to our technology for determining cancer type through identification of cancer signal of origin, we own or exclusively license 75 issued or granted patents worldwide directed to systems, software, methods, or kits for determining cancer signal of origin
- 反证 [ev_8c4d57b7b953c570](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): a number of new MCED and cancer screening products have launched commercially, and we expect additional products to launch in the future
- 反证 [ev_6cf486f87b440d38](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): certain competitors may have greater financial resources, better brand recognition, quicker reimbursement timelines, larger sales forces, larger or more successful marketing campaigns, more experience in screening or international commercialization, lower prices or promotional or bundled offerings, including offerings of MCED tests at no additional cost in connection with customers’ use of other screening products
- 反证 [ev_3eb24fc5eae25d45](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): also exclusively license certain patents, patent applications, and other intellectual property from third parties, including the Chinese University of Hong Kong
- 反证 [ev_4421288229f53e4f](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): We have also entered into certain supply and commercial agreements with various vendors and suppliers, including Illumina, under which we receive rights to their intellectual property for use in our products
- 反证 [ev_aa69182000e4c8f5](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): supply and commercial agreements with various vendors and suppliers, including Illumina, under which we receive rights to their intellectual property for use in our products
- 反证 [ev_bbe83835dbd5615c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): exclusively license certain patents, patent applications, and other intellectual property from third parties, including the Chinese University of Hong Kong
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 15 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了超过20,000名处方医生使用Galleri并产生实际筛查收入，多份财报确认付费客户集中度（单一客户占收入10%–14%）及来自制药公司的开发服务收入，构成实际使用和付款证据；另有多项与医疗系统、雇主、保险公司及三星的合作公告，但未具体披露使用量或支付金额；风险方面存在客户集中度和已终止合作（AstraZeneca三期试验）。

- 支持 [ev_b63e2611644f337c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): have established a network of more than 20,000 prescribers across the United States in a pre-reimbursement setting
- 支持 [ev_434226c8f7ba599e](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): For the three and nine months ended September 30, 2026, one customer accounted for approximately 10 % of the Company’s revenue.
- 支持 [ev_f3616da9c063bf5a](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): one customer accounted for 11 % and 14 % of the Company’s revenue
- 支持 [ev_c18794d7f49ac4fd](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): We also derive revenue through our development services, which consist of research services we provide to biopharmaceutical and clinical customers including support of ongoing clinical studies, pilot testing, research, and therapy development.
- 支持 [ev_51a7ae69615ee608](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): We have entered into various commercial partnerships, including with leading healthcare systems, digital health platforms, employers, payors, and life insurance providers
- 支持 [ev_acf06442d3595cec](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): our RUO offering has formed the basis of biopharmaceutical partnerships with several leading oncology companies
- 支持 [ev_50f2aef27e7610fe](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): the Samsung Stock Purchase Agreement, dated as of October 16, 2025, by and among the Company, Samsung C&T Corporation

### pure_play: pass

公司仅一个可报告运营分部；2025年筛查收入占总营收超过92%（1.388亿/1.472亿），开发服务收入持续下降，业务高度集中于Galleri癌症筛查主题。

- 支持 [ev_20c0a71fc7a3a8ee](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): The Company operates and manages its business as one reportable operating segment
- 支持 [ev_d873997503017b24](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): United States Screening $ 136,760 $ 108,536 $ 75,000 Development Services 333 2,280 3,679
- 证伪条件：若公司宣布实质性多元化并购使非筛查业务收入超过30%，则重新评估

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（data、model_software、design、manufacturing、sales、service）（沿用上次核实、仍在当前文件中的 15 条原文）。壁垒方面：公司自有或独家授权涵盖甲基化分析、癌症信号起源识别和化学检测的专利（company_controls），同时依赖香港中文大学的独家授权专利及 Illumina 的供应与知识产权协议（company_depends）；临床数据集（"基因组医学领域最大临床项目"）构成客户层面的转换壁垒。自营环节方面：公司在 Galleri 上自主完成检测设计（cfNA 测序、甲基化特征、生物信息学分类器）、临床数据生成、机器学习模型软件开发及实验室样本处理；国际市场销售依赖第三方分销商，测序仪器与知识产权依赖 Illumina。

- 支持 [ev_b52b24aa472fe18d](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): our proprietary bioinformatics and classifiers, including, for example, cfNA sequencing, marker panels, methylation signatures, bioinformatics techniques and biologically directed machine learning classifiers, which are incorporated into or used for Galleri, our precision oncology portfolio, and DAC
- 支持 [ev_64fd8a0dc5d08dd1](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): our multidisciplinary capabilities leveraging the power of next-generation sequencing and advanced and trained machine learning algorithms and data science, our robust intellectual property portfolio
- 支持 [ev_cd468eecb74ef09b](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): increase in the proportion of commercial samples compared to research samples processed within our laboratory primarily due to a reduction in research sample volumes
- 支持 [ev_ea0dfc6d513b293b](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Our commercial strategy targets primary care physicians, health systems, employers, digital health platforms, payors, international distributors and life insurance providers, and focuses on innovative value-oriented partnerships
- 支持 [ev_caadcf1ed679ed07](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): In addition, we have entered into a number of biopharmaceutical research partnerships for our research-use-only (“RUO”) offering under our precision oncology portfolio
- 支持 [ev_88704beb6d03a3ff](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): designed and executed what we believe is the largest clinical program in genomic medicine to date. These studies include: NHS-Galleri, PATHFINDER, PATHFINDER 2, CCGA, REACH/Galleri-Medicare, REFLECTION, STRIVE, SUMMIT, and SYMPLIFY.
- 支持 [ev_33eb01262fc82635](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): our proprietary bioinformatics and classifiers, including, for example, cfNA sequencing, marker panels, methylation signatures, bioinformatics techniques and biologically directed machine learning classifiers
- 支持 [ev_e7affcf6a077eee2](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): the increase in the proportion of commercial samples compared to research samples processed within our laboratory
- 支持 [ev_4a697319a8d1e581](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Our commercial strategy targets primary care physicians, health systems, employers, digital health platforms, payors, international distributors and life insurance providers
- 支持 [ev_b1797cbb17363e98](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): we have invested heavily in clinical studies and designed and executed what we believe is the largest clinical program in genomic medicine to date. These studies include: NHS-Galleri, PATHFINDER, PATHFINDER 2, CCGA, REACH/Galleri-Medicare, REFLECTION, STRIVE, SUMMIT, and SYMPLIFY
- 支持 [ev_3939364a2b355678](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): our proprietary bioinformatics and classifiers, including, for example, cfNA sequencing, marker panels, methylation signatures, bioinformatics techniques and biologically directed machine learning classifiers, which are incorporated into or used for Galleri
- 支持 [ev_955c2e6ea563bbd0](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): increase in the proportion of commercial samples compared to research samples processed within our laboratory

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。供应链图显示上游依赖 Illumina（测序仪/试剂及供商协议）、Madison/Streck（采血管）、Twist（DNA 探针）三家独家供应商以及香港中文大学/Cirina 许可协议；公司产品为 Galleri MCED 筛查检测（基于甲基化模式 ML）；下游付费方涵盖医疗机构、雇主、数字健康平台、CMS、个人等，Samsung 为战略合作和投资方。财务结果方面，Galleri 筛查收入与销量连续多期双位数增长（FY2023→FY2025：$75M→$109M→$139M；2026 年前九个月同比+24%、销量+36%），与 AI 产品采用驱动收入和合作伙伴增长的论点一致；开发服务收入（制药合作方试点）2025 年-49%、2026 年前九个月-55%，与合作伙伴收入增长的论点不一致。

- 支持 [ev_b51514d6abb31376](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Screening revenue $ 138,601 $ 108,627 $ 74,999
- 支持 [ev_ab443847683a7178](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): Screening revenue $ 138,601 $ 108,627 $ 29,974 28 %
- 支持 [ev_151ea98c4a1c0bc0](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): 36% increase in Galleri sales volume, partially offset by a 6% decrease in ASP
- 支持 [ev_f9d16160c3697e0d](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Screening revenue $ 37,269 $ 32,807 $ 4,462 14 %
- 支持 [ev_647536f9379307fa](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): primarily driven by a 24% increase in Galleri sales volume, partially offset by a 9% decrease in ASP
- 支持 [ev_9befea16c964f26c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Screening revenue $ 119,743 $ 96,319 $ 23,424 24 %
- 支持 [ev_424a44429842729c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): 36% increase in Galleri sales volume, partially offset by an 8% decrease in ASP
- 支持 [ev_bea6c5f917b9189c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): continued expansion of our commercial activity following the release of our NHS-Galleri and PATHFINDER 2 study data, and of our partnerships with digital health platforms, employers, and international distributors
- 反证 [ev_5d1536762e9fedbd](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm) (primary-document): decrease in development services revenue of $8.4 million or 49% was primarily driven by a $7.0 million decrease in revenue from pilots with biopharmaceutical partners
- 反证 [ev_21c21074993f8d83](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): Development services revenue 3,264 7,256 (3,992) (55 %)

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。GRAIL投资论点的两个核心催化剂——FDA批准与广泛报销覆盖——均尚未实现且存在实质性不确定性；与此同时，MCED市场竞争加剧和促销定价导致的ASP下行已对商业化路径形成直接压力，各维度的反面案例在文件中均有据可查。

- 反证 [ev_17fb1fb688201837](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): our investment in our facilities and operational workflows
- 反证 [ev_6d207ee865c1fad1](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): As Galleri is not currently broadly reimbursed, our ability to drive demand from these customers is directly linked to our pricing strategy and ability to demonstrate the clinical and economic value of our test
- 反证 [ev_9cb8d333d80d3c7a](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): the FDA has never cleared or approved a multi-cancer detection test, we cannot provide assurances regarding our ability to obtain PMA approval on a timely basis, or at all
- 反证 [ev_ca0cb24c2f826a16](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): we have and may continue to implement broad promotional or other price reductions across all channels, such as the promotional pricing we launched in September 2026 ahead of the FDA advisory committee
- 反证 [ev_8e501af93b6745ae](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): There has been a significant increase in competition in the market for MCED testing and in cancer screening tests generally, and we expect this trend of increasing competition to continue.
- 反证 [ev_6cf486f87b440d38](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): certain competitors may have greater financial resources, better brand recognition, quicker reimbursement timelines, larger sales forces, larger or more successful marketing campaigns, more experience in screening or international commercialization, lower prices or promotional or bundled offerings, including offerings of MCED tests at no additional cost in connection with customers’ use of other screening products
- 反证 [ev_b63e2611644f337c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): have established a network of more than 20,000 prescribers across the United States in a pre-reimbursement setting
- 反证 [ev_3e11243526fed11c](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): navigate economic, political, regulatory, and other risks, including geopolitical conflict associated with international operations
- 证伪条件：FDA正式拒绝Galleri的PMA申请，或批准时间无限期推迟
- 证伪条件：CMS或主要商业保险公司明确拒绝对Galleri进行广泛报销
- 证伪条件：竞争对手MCED产品先于Galleri获得FDA批准并迅速取得保险覆盖
- 证伪条件：公司平均售价（ASP）持续下滑至无法支撑商业运营的水平
- 证伪条件：临床或真实世界数据未能证实Galleri相对竞争对手的检测性能优势
- 证伪条件：公司现金消耗速度超出预期，被迫进行大规模稀释性融资

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。Joshua Ofman（CEO）与 Aaron Freidin（CFO）均于 2026 年 11 月 5 日签署 10-Q，领导层连续在任；Ragusa 按计划于 2026 年 6 月 1 日退休，Ofman 已有序接任，继任已完成，无空缺或临时安排；各通道均无政府、监管或董事会调查披露。

- 支持 [ev_3306d21d21bfb588](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): By: /s/ Joshua Ofman Joshua Ofman Chief Executive Officer (Principal Executive Officer) Date: November 5, 2026 By: /s/ Aaron Freidin Aaron Freidin Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_1f0e40c9b5fcad58](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): GRAIL, Inc. Date: November 5, 2026 By: /s/ Joshua Ofman Joshua Ofman Chief Executive Officer (Principal Executive Officer) Date: November 5, 2026 By: /s/ Aaron Freidin Aaron Freidin Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_4000c05f577c38b8](https://www.sec.gov/Archives/edgar/data/1699031/000162828026027946/gral-20260428.htm) (primary-document): Mr. Ragusa indicated that he will retire as Chief Executive Officer and as a member of our Board, effective June 1, 2026. Dr. Ofman has been appointed as a Class III director, and will succeed Mr. Ragusa as Chief Executive Officer.
- 支持 [ev_b92a240c3a1302eb](https://www.sec.gov/Archives/edgar/data/1699031/000162828026027946/gral-20260428.htm) (primary-document): on March 10, 2026, the Board appointed Dr. Ofman to serve as our Chief Executive Officer, effective June 1, 2026.
- 支持 [ev_3306d21d21bfb588](https://www.sec.gov/Archives/edgar/data/1699031/000162828026071041/gral-20260930.htm) (primary-document): By: /s/ Joshua Ofman Joshua Ofman Chief Executive Officer (Principal Executive Officer) Date: November 5, 2026

## GSK · complete

审查记录：`state/serenity-reviews/GSK-claudecli-3e36b5e1048a923a452a.json`

### supply_chain_map: partial

FDA通道确认GSK有已批准产品dostarlimab-gxly（下游患者群体可识别），新加坡设施揭示制造节点，但证据中没有上游原料/API供应商信息，也没有经销商或医院客户的具体关系描述。供应链地图仅部分可见。

- 支持 [ev_22b9a340187909c2](http://www.fda.gov/drugs/cancer-approvals/fda-expands-endometrial-cancer-indication-dostarlimab-gxly-chemotherapy) (primary-feed): the Food and Drug Administration approved dostarlimab-gxly (Jemperli, GSK) with carboplatin and paclitaxel, followed by single-agent dostarlimab-gxly, for adult patients with primary advanced or recurrent endometrial cancer
- 支持 [ev_7cc318851c513b4c](https://news.google.com/rss/articles/CBMizAFBVV95cUxQRHE2SzFaRWlPSU0wX0RKTnpyMEdtX3FLX2lfM3h4amQ3UTlWRHN5bFNHbVA2ZFZyYmVCTWpucnRVamttUnctelM3VlRIbDMxcDJBaGlaN2xiR3RFbWFPUHlFa2EydWkyOEJFQVlnWjc0YzdSNmttNTlveUJkWkFieVFoOFd5S0JIM3hhMndudUUtal9MOC1FNE9ONGxlUmViRGsxVUdQM3lIeXkyRmdIQUNsOXlmS0w0TzFCU1FRTnhVNWNyaEpBa2lacHI?oc=5) (news-feed): GSK opens first high-potency facility in Singapore to produce drugs for cancer treatment
- 支持 [ev_c79c6979db7a655c](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNQzVxaTZLMV9qV2tIcVIxYjlpQnNkTzlvc18zeW9BNVpNZ2xDWG1pUm40UUdURTdRM0pkSnRoWWE1UG5UUm1LUEZhb1dwZ25VeFIwdjk2OVphUTlvc1VxQUhGNjhjWFJ0ZkExWUJaNFRBdnVEY0hJeWFiWlhaeTJzRG0yV2VxalVLempTRkRPQ0ZRUkg1bG5Fd1B5RDZqNi1Dd2cwLWJPNGxEdUN2aGs2TUpfYWhPTVFhODZTTVhaNURkcDRHS2cxcC1JQmRwaExkTWc?oc=5) (news-feed): GSK invests S$343 million in state-of-the-art vaccines facility expansion at Tuas Singapore
- 缺口：上游原料/API供应商名称及集中度
- 缺口：经销商、医院或支付方的具体合同关系
- 缺口：各产品线的收入规模及占比
- 证伪条件：若上游供应商由单一独家来源控制且GSK未披露替代方案

### chokepoint_evidence: unknown

全部证据通道中均无任何关于供应集中度、垄断/双寡头控制或替代壁垒的具体描述。GSK作为超大市值多元化制药公司，其'临床数据与软件'分类来自screenContext（不可引用），证据中没有任何节点控制的原始数据。

- 缺口：任何特定输入端的全球供应商数量和集中度数据
- 缺口：GSK在某一关键节点的市场份额或独家性证明
- 缺口：替代该节点所需的技术壁垒或认证周期描述
- 证伪条件：若证据显示GSK所处节点有多个可互换供应商
- 证伪条件：若竞争对手提供同等规格的替代品且客户已切换

### customer_dependency: partial

FDA批准通道证明产品已进入临床使用（终末期子宫内膜癌患者群体），新加坡制造扩张暗示商业需求，但证据中没有已披露的具体医院采购合同、支付方覆盖率或客户集中度数据。FDA审批记录仅证明产品获批，不证明客户关系。

- 支持 [ev_22b9a340187909c2](http://www.fda.gov/drugs/cancer-approvals/fda-expands-endometrial-cancer-indication-dostarlimab-gxly-chemotherapy) (primary-feed): for adult patients with primary advanced or recurrent endometrial cancer (EC)
- 缺口：已披露的医院/支付方采购合同或覆盖率数据
- 缺口：主要客户集中度（前五大客户收入占比）
- 缺口：处方量或市场渗透率数据
- 证伪条件：若主要支付方拒绝报销导致实际采用率低
- 证伪条件：若竞争产品已取得更广泛的处方份额

### pure_play: unknown

XBRL标签显示GSK存在HIV、呼吸/免疫/炎症、肿瘤学、疫苗等多个业务板块，是高度多元化的制药公司。screenContext中'临床数据与软件'分类属于背景信息不可引用。证据中没有任何收入拆分数字可供判断主题收入敞口比例。

- 反证 [ev_bdf6d5c6af72de5a](https://www.sec.gov/Archives/edgar/data/1131399/000113139926000004/gsk-20251231.htm) (primary-document): gsk:CommercialOperationsMember gsk:HIVMember 2025-01-01 2025-12-31
- 缺口：各业务板块的具体收入数字及占总收入比例
- 缺口：AI/数字健康相关收入的独立披露
- 缺口：主题收入集中度的量化数据
- 证伪条件：若AI或数字健康收入占比低于10%，纯主题投资论点不成立

### multi_node_control: unknown

证据仅显示GSK在新加坡有制造设施（高效能药物设施和疫苗设施），但这属于单一制造节点内的两处工厂，而非供应链不同层级的节点控制。没有证据表明GSK同时控制上游原料、中间体和下游商业化等相互关联的多个节点。

- 支持 [ev_7cc318851c513b4c](https://news.google.com/rss/articles/CBMizAFBVV95cUxQRHE2SzFaRWlPSU0wX0RKTnpyMEdtX3FLX2lfM3h4amQ3UTlWRHN5bFNHbVA2ZFZyYmVCTWpucnRVamttUnctelM3VlRIbDMxcDJBaGlaN2xiR3RFbWFPUHlFa2EydWkyOEJFQVlnWjc0YzdSNmttNTlveUJkWkFieVFoOFd5S0JIM3hhMndudUUtal9MOC1FNE9ONGxlUmViRGsxVUdQM3lIeXkyRmdIQUNsOXlmS0w0TzFCU1FRTnhVNWNyaEpBa2lacHI?oc=5) (news-feed): GSK opens first high-potency facility in Singapore to produce drugs for cancer treatment
- 支持 [ev_c79c6979db7a655c](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNQzVxaTZLMV9qV2tIcVIxYjlpQnNkTzlvc18zeW9BNVpNZ2xDWG1pUm40UUdURTdRM0pkSnRoWWE1UG5UUm1LUEZhb1dwZ25VeFIwdjk2OVphUTlvc1VxQUhGNjhjWFJ0ZkExWUJaNFRBdnVEY0hJeWFiWlhaeTJzRG0yV2VxalVLempTRkRPQ0ZRUkg1bG5Fd1B5RDZqNi1Dd2cwLWJPNGxEdUN2aGs2TUpfYWhPTVFhODZTTVhaNURkcDRHS2cxcC1JQmRwaExkTWc?oc=5) (news-feed): GSK invests S$343 million in state-of-the-art vaccines facility expansion at Tuas Singapore
- 缺口：上游API或原料自产能力的证明
- 缺口：跨越至少两个供应链层级的控制证据
- 缺口：垂直整合节点之间的关联性描述
- 证伪条件：若GSK的制造完全依赖外包CDMO，则无节点控制

### earnings_validation: unknown

全部财务相关证据均为XBRL/IFRS标签引用（如ifrs-full:RetainedEarningsMember、gsk:CommercialOperationsMember等），这些是注册表字段名称而非实际财务数字。证据中没有任何带日期的实际营收、利润或现金流数据可供验证投资论点。

- 缺口：2024年或2025年全年实际营收数字
- 缺口：运营利润或EBITDA的具体披露
- 缺口：产品线级别的收入增长数据（特别是Jemperli、Shingrix等）
- 证伪条件：若最新财报显示核心产品收入同比下滑且无增长替代来源

### counter_thesis: partial

证据中可识别两个具体反论：一是流感疫苗市场存在CSL Sequiris和Sanofi等命名竞争对手；二是专利悬崖风险被新闻标题明确提及（'Beat the Patent Cliff'）。但这些均来自非主要新闻标题，缺乏量化数据（如到期专利收入规模、竞争产品市场份额）。地缘政治、估值压力和需求替代风险未被任何证据覆盖。

- 支持 [ev_8ce5628577576b0e](https://news.google.com/rss/articles/CBMiwwFBVV95cUxNQlBicnRsU2dPVU9XMVQ1V05BanRTNVZzRnZaRldRTTRMd2d1aVhobDZURVBZdV95MTRCR2VLTS0tbVlqQ2ZwcHpUSnVPS2dWdU92U2hENkFQZWxkMjkxcklCNEM4S3B6dElsbld3SjFCX0Z1R3BMSmo4aUszZlFidWFId19uX2xYRWxhaDBXa0pabVN3U0M4dXcxdW8yR2VLSzNfSy1heHp2UnRJUTVlM1JSM0lnZnpyOU1qTFJrNlV0Rm8?oc=5) (news-feed): vaccine makers GSK, CSL Sequiris and Sanofi take a shot at boosting US uptake
- 支持 [ev_e57e1b1e9aa1bee0](https://news.google.com/rss/articles/CBMilAFBVV95cUxNeFBWVXlJdDRPSklEV2ZNZk5rOVJ0THdYN2ZrNm05ZlNhck94M0Y1LUctdVpZMnVJM3o0U2VEYVNUX3FvcXR5dnlteWQwQlpnSUppQlBZeVdGdHNXaGp3d2V3QVllM2ZKX0lrMXVjUDZRSkZ6ZEo1Q3dVRlFhbmdSZ0x4SjRsdm5pRUhVTU5pVVkzV2xl?oc=5) (news-feed): Merck, AstraZeneca, Roche, J&J and GSK Spend Billions on Deals to Beat the Patent Cliff
- 缺口：近期专利到期产品的收入规模及替代管线覆盖度
- 缺口：Jemperli等核心产品的竞争格局量化数据
- 缺口：地缘政治风险（如中国原料依赖）的披露
- 缺口：当前估值倍数与历史或同业的比较
- 证伪条件：若PD-1/PD-L1竞争产品已在子宫内膜癌适应症中取得更高市场份额
- 证伪条件：若专利到期收入超过新产品管线未来3年预期收入

### management_governance: unknown

证据显示有高管任命（Saubiya Kidwai出任合规VP）和地区领导层（新加坡区域总裁Mike Crichton）的相关信息，以及新加坡制造扩张的战略决策。没有任何公开调查、CEO继任问题或治理争议的披露，但也没有完整的董事会结构、审计独立性或薪酬机制的信息。

- 支持 [ev_86e5b71af4523307](https://news.google.com/rss/articles/CBMizgFBVV95cUxPVkJjaE1zMUF4SEJ1a25MbmNhY2VydER4YnBDNVpmWjhueUFWMkVvWjg0RnQ3bUg4Yk83eFVUWEVRNXJzb0JRZ0x2YlNmSGhIeDI5NnVRckwzeTVTTzJQRHVtU0tuR1pkLUljRTl4bm83c055VjVBVEZUM1hkZWRoTDJJLVJYX3daUjctWHlMdUJPbkNzZVdWWVhQa2lWSG9XSi12aHRoRmh5Ty1sQWJZWEg2d0pWLTdLZFhXV2NicmQzbElwSVR3dUN0RFpiZw?oc=5) (news-feed): GSK Appoints Saubiya Kidwai as Vice President of Compliance – R&D, Chief Patient Organization & Global Product Strategy
- 缺口：CEO及CFO的任期稳定性数据
- 缺口：董事会独立性及审计委员会构成
- 缺口：未决诉讼或监管调查的披露状态（如Zantac相关遗留事项）
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若存在未解决的SEC/DOJ调查或重大法律诉讼尚未结案
- 证伪条件：若CEO在过去12个月内更换且继任计划未披露

## HCAT · complete

审查记录：`state/serenity-reviews/HCAT-claudecli-83c96d2e875840f0e105.json`

### supply_chain_map: partial

证据显示HCAT提供数据平台（DOS、Ignite）和分析应用给医疗系统客户，包含Technology和Professional Services两个业务段，上游依赖Microsoft云计算和托管服务。但缺乏对具体上游数据来源、EHR集成伙伴及下游具体医院客户名称的披露，供应链图谱不完整。

- 支持 [ev_09030847822706f7](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Our technology segment (Technology) includes our data platform, analytics applications and support services and generates revenues primarily from contracts that are cloud-based subscription arrangements
- 支持 [ev_3c61deb39a20c021](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): The increase was primarily due to a $3.1 million increase in cloud computing and hosting costs largely from the expanded use of Microsoft
- 支持 [ev_f7a15528843d167f](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Platform Clients have historically been defined as clients who directly or indirectly access our platform via a technology subscription contract
- 缺口：具体上游EHR/数据供应商名称
- 缺口：具体下游医院或健康系统客户名称
- 缺口：数据采集与集成的完整流程描述
- 证伪条件：发现HCAT平台被竞争对手完全替代
- 证伪条件：上游Microsoft或其他云提供商终止合作

### chokepoint_evidence: unknown

证据中无任何关于HCAT在临床数据或健康分析供应链中具备供应集中度或替代壁垒的具体事实。IP相关段落为通用风险披露语言，不构成瓶颈证据。HCAT的市场地位、市占率、客户转换成本等关键信息均缺失。

- 缺口：HCAT在临床数据分析市场的市占率数据
- 缺口：客户转换成本或锁定周期的具体证据
- 缺口：与竞品（如Epic、Cerner/Oracle Health）的差异化壁垒说明
- 证伪条件：出现直接证据表明健康系统可在短期内迁移至竞品平台
- 证伪条件：市占率数据显示HCAT份额极低且无集中度优势

### customer_dependency: unknown

证据显示2025年新增32个Platform Clients，平均ARR在$300K-$700K之间，合同一般3-5年期限，但Dollar-based Retention Rate从2024年的102%降至2025年的93%，表明客户流失和缩减。无任何具体客户名称披露，客户依赖度无法验证。

- 支持 [ev_be7c3509bbc0f01d](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Our total 2025 Platform Clients was 32, which is higher than recent years
- 支持 [ev_be7c3509bbc0f01d](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Our actual aggregated average total ARR and non-recurring revenue from 2025 Platform Clients was near the midpoint of the expected range
- 反证 [ev_be7c3509bbc0f01d](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Dollar-based Retention Rate (Tech + TEMS) 93 % 102 %
- 缺口：任何具体医院或健康系统客户名称
- 缺口：Top 10客户收入集中度
- 缺口：客户续约率背后的流失原因细节
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Retention Rate继续下滑至90%以下
- 证伪条件：大型客户公开宣布迁移至竞品

### pure_play: pass

HCAT是相对纯粹的临床数据和分析平台公司。两个业务段（Technology 67%，Professional Services 33%）均围绕医疗数据分析，无非相关多元化业务。Technology收入占比逐年提升（2023年63%→2025年67%），显示向核心平台聚焦的趋势。

- 支持 [ev_57b8a5bb72f7c869](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): For the years ended December 31, 2025, 2024, and 2023, technology revenue represented 67%, 64%, and 63% of total revenue, respectively, and professional services revenue represented 33%, 36%, and 37% of total revenue, respectively
- 支持 [ev_09030847822706f7](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Our business is organized based on our technology offerings and professional services. Accordingly, our segments are
- 证伪条件：HCAT进入与医疗数据无关的业务领域
- 证伪条件：Professional Services收入占比大幅回升稀释技术平台聚焦度

### multi_node_control: unknown

证据未显示HCAT控制供应链中两个以上相连节点。公司提供数据平台和专业服务，但这是产品与服务的组合，不构成对供应链多节点的控制。无上游数据采集/整合环节与下游应用交付构成纵向整合的具体证据。

- 缺口：HCAT在数据采集、清洗、建模、交付等环节纵向控制力的证据
- 缺口：与上下游整合形成壁垒的具体案例
- 证伪条件：证据显示HCAT各环节均依赖第三方且可被替代

### earnings_validation: partial

XBRL数据显示Q3 2026收入$56.3M，同比下降26.3%（去年同期$76.3M）。但Q3 2026净利润$40.5M为正，YTD经营现金流$16.9M为正，现金$53.7M。FY2025全年收入$311.1M同比仅增1%。收入大幅下滑与AI医疗增长论点矛盾，但公司已实现盈利，财务状况暂时稳定。近期Medicaid政策和研究资金削减构成额外逆风。

- 支持 [ev_09ffd0a3f683ce9a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001636422.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 56,283,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_09ffd0a3f683ce9a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001636422.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 40,496,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_3c61deb39a20c021](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Total revenue was $311.1 million for the year ended December 31, 2025, compared to $306.6 million for the year ended December 31, 2024, an increase of $4.6 million, or 1%
- 反证 [ev_09ffd0a3f683ce9a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001636422.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 76,323,000, a change of -26.3%
- 反证 [ev_57b8a5bb72f7c869](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): We expect our near-term revenue growth to be negatively impacted by policy developments around Medicaid and research funding reductions
- 缺口：Q3 2026净利润$40.5M的驱动因素（是否为一次性项目如资产出售）
- 缺口：FY2026全年收入指引
- 缺口：收入下降26%的具体原因拆解（是否为业务剥离导致）
- 证伪条件：Q3净利润$40.5M来自一次性收益而非持续经营
- 证伪条件：收入持续下滑导致现金消耗加速
- 证伪条件：主要客户因Medicaid削减大规模退订

### counter_thesis: partial

部分反面论点可从证据中识别：(1)收入同比下降26.3%，增长论点受严重挑战；(2)Dollar-based Retention Rate从102%降至93%，客户净缩减；(3)Medicaid和研究资金削减带来政策逆风；(4)DOS向Ignite迁移导致技术收入流失；(5)Professional Services低利润率业务退出。但缺乏竞品替代、估值对比、地缘政治等多维度的反面分析来源。

- 支持 [ev_57b8a5bb72f7c869](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): We expect our near-term revenue growth to be negatively impacted by policy developments around Medicaid and research funding reductions
- 支持 [ev_be7c3509bbc0f01d](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): Dollar-based Retention Rate (Tech + TEMS) 93 % 102 %
- 支持 [ev_3c61deb39a20c021](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): elevated churn levels primarily from the migration of DOS clients to Ignite
- 支持 [ev_3c61deb39a20c021](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): The professional services revenue decrease was primarily due to lower utilization rates in our professional services organization, our exit of unprofitable pilot ambulatory operations TEMS
- 缺口：与Epic、Oracle Health等竞品的正面对比
- 缺口：当前估值合理性分析（市值仅$104M vs 收入$311M）
- 缺口：替代产品的转换时间和成本评估
- 缺口：政策风险（Medicaid削减）的量化影响
- 证伪条件：Retention Rate回升至100%+证明客户粘性恢复
- 证伪条件：Ignite迁移完成后收入企稳回升
- 证伪条件：新客户增长（如2025年32个新Platform Clients）加速抵消流失
- 证伪条件：Medicaid政策逆转或资金恢复

### management_governance: partial

EY出具了无保留意见的内部控制审计报告（截至2025年12月31日），表明财务内控有效。公司采用分级董事会和多项反收购条款。但证据中未披露管理层具体人员、CEO/CFO任期、近期高管变动等信息，无法全面评估领导层连续性。另外2025年下半年暂停了401(k)雇主匹配，可能暗示成本压力。

- 支持 [ev_3b6a543c3a5bad67](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): In our opinion, Health Catalyst, Inc. (the Company) maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025
- 支持 [ev_9779f073e07f5377](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): provide that our board of directors is classified into three classes of directors with staggered three-year terms
- 反证 [ev_09030847822706f7](https://www.sec.gov/Archives/edgar/data/1636422/000163642226000035/hcat-20251231.htm) (primary-document): these employer contributions were paused during the second half of 2025
- 缺口：CEO/CFO姓名、任期和背景
- 缺口：近期高管或董事变动情况
- 缺口：是否存在未决调查或诉讼
- 缺口：管理层持股比例
- 证伪条件：披露重大高管离职或继任问题
- 证伪条件：出现SEC调查或审计师更换
- 证伪条件：内控出现重大缺陷

## HIMS · complete

审查记录：`state/serenity-reviews/HIMS-claudecli-cf19075e50837151cd57.json`

### supply_chain_map: unknown

证据包中没有任何段落描述HIMS的上游供应商、关键物料投入或下游供应链关系。HIMS是DTC远程医疗/健康平台，不是物理供应链节点。无法从现有证据构建供应链图。

- 缺口：药品/补剂供应商及其集中度信息
- 缺口：物流/配送合作伙伴及替代性分析
- 缺口：处方药来源（自有药房 vs 第三方）的披露
- 缺口：平台技术基础设施供应商信息
- 证伪条件：发现HIMS的核心药品供应完全依赖单一来源供应商
- 证伪条件：发现配送或药房基础设施存在不可替代的瓶颈节点

### chokepoint_evidence: unknown

HIMS是消费者直达远程医疗平台，不控制任何稀缺物理投入或具有高替代壁垒的供应节点。证据中无任何段落表明供应集中度或替代障碍。与AI相关性仅来自非一手新闻标题提及'AI Investments'，根据规则这不足以支持通过。

- 缺口：任何表明供应集中度（<5家全球供应商）的证据
- 缺口：替代壁垒或多年替代周期的证据
- 缺口：HIMS在任何供应链节点具有定价权的证据
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：HIMS获得独家药物配方或AI诊断技术的专利壁垒
- 证伪条件：发现HIMS控制某种稀缺医疗数据集且无替代来源

### customer_dependency: unknown

一手证据仅有XBRL财务数据显示营收$890M，但未披露具体客户、订阅用户数量或客户集中度。非一手新闻标题提及'Subscriber Losses'和'international expansion'，但新闻标题不可作为通过依据。无超大客户设计赢单或采购协议披露。

- 缺口：订阅用户总数及留存率数据
- 缺口：客户集中度披露（前10大客户占比）
- 缺口：企业客户或保险合作伙伴的具体采购协议
- 缺口：用户获取成本（CAC）和生命周期价值（LTV）数据
- 证伪条件：10-Q中披露具体订阅用户数和流失率表明依赖度可量化
- 证伪条件：发现大型企业客户或保险公司合同占收入主要比例

### pure_play: unknown

证据包中无业务分部收入拆分数据。HIMS被筛选器标记为'Imaging & devices'分部，但无一手证据支持AI医疗主题的收入敞口比例。公司主营DTC远程医疗和健康产品，AI主题敞口不明。

- 缺口：按业务线/产品类别的收入分部数据
- 缺口：AI相关产品或服务的收入占比
- 缺口：远程医疗 vs 产品销售 vs 订阅收入的拆分
- 证伪条件：10-Q中披露的分部数据显示AI相关收入占比极低
- 证伪条件：业务主要为传统药品销售而非AI驱动的医疗服务

### multi_node_control: unknown

证据中无任何段落表明HIMS控制两个或以上相连的供应链节点。公司是DTC平台，非垂直整合的供应链控制者。

- 缺口：HIMS拥有自有药房或制造能力的证据
- 缺口：HIMS控制上下游相连节点的证据
- 缺口：垂直整合战略的披露
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：发现HIMS同时拥有药品制造和配送基础设施形成纵向整合

### earnings_validation: partial

XBRL数据显示Q3 2026营收$890M同比增长48.6%，现金$605M，经营性现金流YTD $118.8M为正，但净亏损$33M。财务数据强劲但无法验证AI医疗瓶颈论点——增长来源不明，无法确认是否由AI驱动。非一手新闻提及全年指引不及预期和'transition year'，但这些不可作为一手证据引用。

- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 890,373,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 598,976,000, a change of +48.6%
- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 605,604,000 for as of 2026-09-30
- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -33,040,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 118,810,000 for 2026-01-01 to 2026-09-30
- 缺口：按产品线或AI相关业务的收入拆分
- 缺口：毛利率趋势以验证定价权
- 缺口：用户增长/流失的具体数据以验证可持续性
- 缺口：R&D支出数据（XBRL中标注未报告）
- 证伪条件：后续季度显示营收增长大幅放缓或转负
- 证伪条件：经营现金流转负且现金快速消耗
- 证伪条件：订阅用户持续大量流失导致收入不可持续

### counter_thesis: partial

可从证据中识别部分反面论点：净亏损持续、非独立董事Huberman的大额关联交易（每年$3.5M咨询+$5M播客营销）引发资本配置疑问。非一手新闻提及订阅用户流失、全年指引不及预期、KeyBanc预计'transition year'和定价下行压力，但这些均为非一手来源。缺乏对替代竞争、监管风险、GLP-1药物可及性变化等核心反面论点的一手证据支撑。

- 支持 [ev_0e061d6dc24d06d3](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000245/hims-20261104.htm) (primary-document): he will provide certain scientific and brand marketing advisory services to Hims for a two-year period and will receive an annual advisory fee of $3,500,000 in cash
- 支持 [ev_0e061d6dc24d06d3](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000245/hims-20261104.htm) (primary-document): Scicomm Media will provide podcast advertising services to Hims for up to three years for an annual fee of $5,000,000 in cash
- 支持 [ev_9ecca142a4b1e072](https://data.sec.gov/api/xbrl/companyfacts/CIK0001773751.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -33,040,000 for 2026-07-01 to 2026-09-30
- 缺口：竞争对手（Ro, GoodRx等）市场份额变化的一手数据
- 缺口：FDA对复合药监管政策变化的一手文件
- 缺口：GLP-1品牌药价格下降对HIMS复合药业务冲击的量化分析
- 缺口：客户获取成本上升趋势的一手证据
- 缺口：估值与同业对比的定量分析
- 证伪条件：FDA禁止或严格限制复合GLP-1药物销售
- 证伪条件：品牌GLP-1药物大幅降价使复合药失去价格优势
- 证伪条件：主要竞争对手以更低价格和更好服务抢夺大量用户
- 证伪条件：订阅用户流失率持续加速导致营收增长停滞

### management_governance: unknown

CEO Andrew Dudum和CFO Oluyemi Okupe在位。但2026年11月4日任命Dr. Andrew Huberman为非独立董事引发治理疑虑：(1)董事会明确认定其不符合独立性要求；(2)同时签订大额关联交易（咨询$3.5M/年+播客营销$5M/年，Huberman个人利益约$2.1M/年）；(3)未被任命至任何委员会。非独立董事+大额关联交易的组合构成治理风险，需进一步审查其对股东利益的影响。

- 支持 [ev_94da73204b31775e](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000245/hims-20261104.htm) (primary-document): appointed Dr. Andrew Huberman, 51, to fill the newly created directorship, effective immediately
- 支持 [ev_8e169f33339d5a4e](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000242/hims-20261109.htm) (primary-document): By: /s/ Oluyemi Okupe Oluyemi Okupe Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_89e3fdbf58a0994c](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000245/hims-20261104.htm) (primary-document): By: /s/ Andrew Dudum Andrew Dudum Chief Executive Officer
- 反证 [ev_0e061d6dc24d06d3](https://www.sec.gov/Archives/edgar/data/1773751/000177375126000245/hims-20261104.htm) (primary-document): Dr. Huberman has not been appointed to any committee of the Board and is not currently expected to be appointed to any committee
- 缺口：董事会其他九位成员的独立性信息
- 缺口：CEO/创始人持股比例及投票权结构
- 缺口：高管薪酬与业绩挂钩的具体条款
- 缺口：审计委员会对关联交易的审批记录
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现Huberman关联交易未经审计委员会正式批准
- 证伪条件：更多非独立董事被任命导致独立董事占比低于NYSE要求
- 证伪条件：CEO或其他高管面临调查或诉讼

## HNGE · complete

审查记录：`state/serenity-reviews/HNGE-claude-6130e7574a1b2a149880.json`

### supply_chain_map: partial

按 Serenity 规则：缺少上游的具体关系证据（沿用上次核实、仍在当前文件中的 3 条原文）。供应链地图：上游为未具名的少数第三方 Enso 设备制造商及第三方授权技术/开源软件；公司产品为 AI 驱动的肌骨关节数字护理平台（含运动追踪 AI、Enso 神经电刺激可穿戴设备及 HingeConnect AI 数据库）；下游付费方为通过 HCSC、Elevance、Aetna 等大型健康险公司及 PBM/TPA 合作伙伴渠道间接服务的自保雇主，以及直接注册的会员。对照"AI 产品采用拉动收入/客户/合作伙伴增长"这一论点：FY2025 收入 5.879 亿美元（同比 +51%）、2026 年前三季度 6.301 亿美元（同比 +51%）、Q3 2026 单季度 +52%，合作伙伴数量由约 60 家增至超过 60 家，多项实际财务数据均与论点一致；毛利率及营运现金流改善与产品采用论点无直接关联，列为无关。

- 支持 [ev_90849c79411551ff](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Hinge Health leverages software, including AI, to automate care for joint and muscle health, delivering an outstanding member experience, improved member outcomes, and cost reductions fo
- 支持 [ev_09db64ce855df971](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): supply quality Enso devices and other peripheral products to our members
- 支持 [ev_a1ba2e804e21e562](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): HingeConnect A proprietary AI-driven database that integrates external EHRs and other data sources into Hinge Health’s technology platform for member identification and engagement. HingeConnect informs and enables highly personalized care and coordination with external providers.
- 支持 [ev_18325db9524b3ccc](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): A proprietary AI-driven database that integrates external EHRs and other data sources into Hinge Health’s technology platform for member identification and engagement. HingeConnect informs and enables highly personalized care and coordination with external providers.
- 支持 [ev_cfbeb5163ab8cefc](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): the Enso and Perifit devices that we provide to certain members in connection with our platform and programs
- 支持 [ev_783a94eed7feb3d0](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Health Care Service Corporation (“HCSC”) accounted for 17.5% and 17.1% of our revenue, respectively, (ii) Elevance Health, Inc., formerly known as Anthem, Inc. (“Elevance”), accounted for 13.7% and 14.0% of our revenue, respectively, and (iii) Aetna Life Insurance Company (“Aetna”) accounted for 10.5% and 11.6% of our revenue, respectively.
- 支持 [ev_99d4a92096268fea](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Health Care Service Corporation (“HCSC”) accounted for 16% and 18% of our revenue, respectively, (ii) Elevance Health, Inc., formerly known as Anthem, Inc. (“Elevance”), accounted for 13% and 14% of our revenue, respectively, and (iii) Aetna Life Insurance Company (“Aetna”) accounted for 10% and 10% of our revenue, respectively.
- 支持 [ev_c0e51a04c2f3ebfd](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): client contracts through (i) Health Care Service Corporation (“HCSC”) accounted for 17.5% and 17.1% of our revenue, respectively, (ii) Elevance Health, Inc., formerly known as Anthem, Inc. (“Elevance”), accounted for 13.7% and 14.0% of our revenue, respectively, and (iii) Aetna Life Insurance Company (“Aetna”) accounted for 10.5% and 11.6% of our revenue, respectively.
- 缺口：按 Serenity 规则：缺少上游的具体关系证据

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 17 条原文）。原文记载的壁垒均指向公司自有知识产权（TrueMotion 和 Enso 的专利及商业秘密，属 company_controls），以及公司向上游依赖第三方开源软件、非独占许可证和互联网基础设施（均属 company_depends）；原文未点名任何具体竞争对手。公司自营环节涵盖 TrueMotion AI 运动追踪（model_software）、Enso 可穿戴设备的设计层（design）和 Hinge Health 应用（model_software），服务交付层和软件底层均依赖第三方。

- 支持 [ev_afbf1771026e12f6](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): we owned 40 issued patents and 88 pending patent applications for TrueMotion and 8 issued patents and 12 pending patent applications for Enso
- 支持 [ev_73730450a65cad4b](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): we also rely on trade secrets, other unpatented know-how, and copyrights relied upon in connection with the development of new products and services and the enhancement of existing products and services
- 支持 [ev_09abbcb7aa25f69b](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): we owned 21 issued patents and 45 pending patent applications in the U.S. as well as 20 pending PCT applications, 26 foreign issued patents and 54 pending foreign patent applications. Our patents issued in the U.S. begin expiring in July 2033, excluding any patent term adjustment. Our issued patents and pending patent applications generally relate to our TrueMotion AI-powered motion tracking technology and Enso
- 支持 [ev_6ab66ae04bf2268e](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): we owned 35 issued patents and 90 pending patent applications in the United States as well as 9 pending PCT applications, over 50 foreign issued patents and over 60 pending foreign patent applications
- 支持 [ev_35eb812cb8269867](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): we consider trade secrets and know-how to be one of our primary sources of intellectual property
- 支持 [ev_c53e8041dc8c4b5a](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): we owned 21 issued patents and 45 pending patent applications in the U.S. as well as 20 pending PCT applications, 26 foreign issued patents and 54 pending foreign patent applications
- 支持 [ev_173f9047f509271f](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Our issued patents and pending patent applications generally relate to our TrueMotion AI-powered motion tracking technology and Enso, a wearable device that utilizes our proprietary electrical nerve stimulation technology accessed through the Hinge Health app
- 反证 [ev_52dc8bded2083351](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We rely on third-party and open-source software for our platform and programs. Our inability to obtain third-party licenses for such software, or obtain them on favorable terms, or any errors, bugs, defects, or failures caused by such software could adversely affect our business
- 反证 [ev_83b97f1e753a2ee7](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): our rights to certain technologies are licensed to us on a non-exclusive basis. The owners of these non-exclusively licensed technologies are therefore free to license them to third parties, including our competitors, on terms that may be superior to those offered to us
- 反证 [ev_5eb82ffda4866821](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We also depend on our licensors whose intellectual property we license to take the necessary action to comply with these requirements with respect to such in-licensed intellectual property
- 反证 [ev_8e4a7c912ee77dd8](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): We rely on internet infrastructure, bandwidth providers, third-party computer hardware and software, and other third parties for providing services to our clients and members, and any failure or interruption in the services provided by these third parties could expose us to litigation
- 反证 [ev_b672bb97e117364d](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We also depend on our licensors whose intellectual property we license to take the necessary action to comply with these requirements with respect to such in-licensed intellectual property.
- 反证 [ev_0b458f05cacfcdd2](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): We rely on internet infrastructure, bandwidth providers, third-party computer hardware and software, and other third parties for providing services to our clients and members
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 17 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了明确的付费采用证据：截至2026年9月30日客户数3,270家（同比增加710家）、合同覆盖人数2500万、2025财年从递延收入确认的订阅收入2.16亿美元；HCSC、Elevance、Aetna三家健康计划各自贡献10%以上营收并被点名。同时存在重大合作伙伴渠道集中风险（85%收入来自合作伙伴渠道，前三家各超10%），合同可被合作伙伴便利终止。

- 支持 [ev_827ce6ad18ce11d6](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): expanding to 3,270 clients as of September 30, 2026 compared to 2,560 clients as of September 30, 2025
- 支持 [ev_a52e20f57007cbaa](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): contracted lives, which was 25 million as of December 31, 2025
- 支持 [ev_ca84be69f54bcaeb](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): The Company recognized revenue of $ 216.0 million and $ 138.5 million during the years ended December 31, 2025 and 2024, respectively, which was included in deferred revenue balances at the beginning of the respective periods.
- 支持 [ev_16e399730ec4bc95](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): client contracts through (i) Health Care Service Corporation (“HCSC”) accounted for 16% and 18% of our revenue, respectively, (ii) Elevance Health, Inc., formerly known as Anthem, Inc. (“Elevance”), accounted for 13% and 14% of our revenue, respectively, and (iii) Aetna Life Insurance Company (“Aetna”) accounted for 10% and 10% of our revenue, respectively
- 支持 [ev_73c496c0d60d26dc](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): over 60 partners, consisting of health plans, PBMs, TPAs, and other ecosystem partners, including Accolade, Inc., Carrum Health, Inc., Castlight Health, Inc., Employer Direct Healthcare, LLC doing business as Lantern Specialty Care, Personify Health, Inc., Progny, Inc., Quantum Health, Inc., Teladoc Health, Inc., and Vera Whole Health, Inc.
- 支持 [ev_27b605e3983b2156](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Our partners include the five largest national health plans based on self-insured lives and the top three PBMs by market share.

### pure_play: partial

描述表明公司专注于MSK数字健康护理（AI平台+可穿戴设备+临床医生），业务具有单一主题特征，不存在明显多元化迹象。但证据未提供明确的分部收入拆分，无法量化主题收入敞口比例。

- 支持 [ev_a2a3fd41241b91d9](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Leveraging an AI-powered care model, wearable devices, and access to expert clinicians, Hinge Health delivers personalized, evidence-based care that helps people move beyond pain
- 缺口：明确的分部财务数据或收入按业务线拆分
- 缺口：是否存在非MSK业务板块的披露
- 证伪条件：证据显示公司存在实质性非MSK收入板块，稀释主题纯度

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 17 条原文）。原文记载的壁垒均指向公司自有知识产权（TrueMotion 和 Enso 的专利及商业秘密，属 company_controls），以及公司向上游依赖第三方开源软件、非独占许可证和互联网基础设施（均属 company_depends）；原文未点名任何具体竞争对手。公司自营环节涵盖 TrueMotion AI 运动追踪（model_software）、Enso 可穿戴设备的设计层（design）和 Hinge Health 应用（model_software），服务交付层和软件底层均依赖第三方。

- 支持 [ev_22056422b456eac3](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): our TrueMotion AI-powered motion tracking technology and Enso, a wearable device that utilizes our proprietary electrical nerve stimulation technology accessed through the Hinge Health app
- 支持 [ev_5afe5b0ccc5fd30d](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Enso, a wearable device that utilizes our proprietary electrical nerve stimulation technology accessed through the Hinge Health app, as well as our platforms and programs generally
- 支持 [ev_896b328364bc5090](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): our currently marketed software, including our Hinge Health application, AI-powered motion tracking technology, and related algorithms are not currently regulated by the FDA as medical devices
- 支持 [ev_9bde7cdc790d8a4b](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): our Hinge Health application, AI-powered motion tracking technology, and related algorithms are not currently regulated by the FDA as medical devices
- 支持 [ev_9c14ca8fd4ba5fe7](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We develop and offer certain digital applications to our members.
- 支持 [ev_3fcde03bc2d389b7](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Our issued patents and pending patent applications generally relate to our TrueMotion AI-powered motion tracking technology
- 支持 [ev_4d71b9118c4623e4](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): we believe some of our currently marketed software, including our Hinge Health application, AI-powered motion tracking technology, and related algorithms are not currently regulated by the FDA as medical devices
- 支持 [ev_513a21415733cca0](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): 8 issued patents and 12 pending patent applications for Enso
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 17 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链地图：上游为未具名的少数第三方 Enso 设备制造商及第三方授权技术/开源软件；公司产品为 AI 驱动的肌骨关节数字护理平台（含运动追踪 AI、Enso 神经电刺激可穿戴设备及 HingeConnect AI 数据库）；下游付费方为通过 HCSC、Elevance、Aetna 等大型健康险公司及 PBM/TPA 合作伙伴渠道间接服务的自保雇主，以及直接注册的会员。对照"AI 产品采用拉动收入/客户/合作伙伴增长"这一论点：FY2025 收入 5.879 亿美元（同比 +51%）、2026 年前三季度 6.301 亿美元（同比 +51%）、Q3 2026 单季度 +52%，合作伙伴数量由约 60 家增至超过 60 家，多项实际财务数据均与论点一致；毛利率及营运现金流改善与产品采用论点无直接关联，列为无关。

- 支持 [ev_1c0a35a0f9adea69](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Revenue $ 587,860 $ 390,404 $ 197,456 51 % Revenue for the year ended December 31, 2025 increased by $197.5 million, or 51%, compared to the year ended December 31, 2024.
- 支持 [ev_7b43c8baf16e2518](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): The increase was primarily due to revenue growth from existing clients. Due to the timing of our sales cycle, revenue from new clients contracted in a given year is largely recognized in the following year. As such, the majority of our revenue growth during the year ended December 31, 2025 came from existing clients that were contracted in 2024 or prior. The increase within existing clients was the result of retaining members within, and adding more members to, our existing client base.
- 支持 [ev_0ba36380a4f12415](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Revenue $ 234,970 $ 154,211 $ 80,759 52 %
- 支持 [ev_fc27f013b75bb90b](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Revenue $ 630,094 $ 417,134 $ 212,960 51 %
- 支持 [ev_ba208b33217cf34e](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Revenue for the three months ended September 30, 2026 increased by $80.8 million, or 52%, compared to the three months ended September 30, 2025. Revenue for the nine months ended September 30, 2026 increased by $213.0 million, or 51%, compared to the nine months ended September 30, 2025. The increases were primarily due to revenue growth from existing clients.
- 支持 [ev_dffc05a8706dcaef](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): As of December 31, 2025 and 2024, we had approximately 60 partners.
- 支持 [ev_cb53089fc31a6978](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): As of September 30, 2026, we had over 60 partners.

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件揭示的最强反向风险集中于替代威胁（低价竞争者持续整合+健康险公司自建方案）和供应链集中度（少数硬件供应商+第三方软件授权），需求侧亦存在数字健康市场采纳率的结构性不确定性；地缘政治维度对HNGE实质上不适用，因其业务几乎全部集中于美国市场。

- 反证 [ev_6c5da049dab15f4a](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We rely on and expect to continue to rely on a small number of third-party suppliers and manufacturers to supply our inventory, and any disruption to their services could disrupt our ability to supply quality Enso devices and other peripheral products to our members
- 反证 [ev_a64ab16acdae7976](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Increases in demand could strain our suppliers’ and manufacturers’ capacity, impacting timely delivery and compliance with quality standards
- 反证 [ev_e771b46f467be021](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Necessary licenses may not be available on acceptable terms or under open-source licenses permitting redistribution in commercial offerings, if at all. Our inability to obtain certain licenses or other rights or to obtain such licenses or rights on favorable terms could result in delays in platform and program releases
- 反证 [ev_0d8bb1da73425197](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): The digital health market is relatively new and rapidly evolving, and it is uncertain whether it will achieve and sustain high levels of demand, consumer acceptance, and market adoption
- 反证 [ev_e095977174a58a2c](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): If the digital health and MSK markets in which we operate develop more slowly than we expect or if they encounter negative publicity, our business, results of operations, and financial condition could be adversely affected
- 反证 [ev_335f5609401f764d](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Competition in the digital health market involves rapidly changing technologies, evolving regulatory requirements and industry expectations, frequent new product and service introdu
- 反证 [ev_55a4af5037a40fb6](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): We currently face competition from a range of companies, including digital platforms that provide broad care or programs that address a segment of MSK care, such as Kaia Health Software, Inc. (acquired by Sword Health Technologies, Inc. in January 2026), Omada Health, Inc., Sword Health Technologies, Inc., and Vori Health, Inc. These companies, which may offer their solutions at lower prices, are continuing to develop additional products and are becoming more sophisticated and effective
- 反证 [ev_3451ffd809080928](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Large, well-financed healthcare providers and insurance carriers have in some cases developed their own products and services and may provide them to their clients at discounted prices and as supplements to traditional healthcare services
- 反证 [ev_4deb8ef0fde93f21](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): even if our platform and programs are more effective than those of our competitors, current or potential clients and their contracted lives may accept competitive products and services in lieu of purchasing our platform and programs
- 反证 [ev_89964dd26f7e6c1b](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): Any further consolidation in the market may exert downward pressure on prices of our platform and programs and may adversely affect our business
- 反证 [ev_683fe1ddf10b4e5c](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): In certain international jurisdictions where we offer our global program, our global program is considered a medical device and is therefore subject to various requirements enforced by foreign regulatory authorities or notified bodies
- 反证 [ev_5bda62ed36b6b835](https://www.sec.gov/Archives/edgar/data/1673743/000162828026013808/hnge-20251231.htm) (primary-document): the potential for marketing authorization or certification policies or regulations of the FDA or applicable foreign regulatory authorities to change significantly in a manner rendering our data or regulatory filings insufficient for continued marketing authorization or certification
- 证伪条件：竞争对手（尤其是Sword Health或Omada）赢得HNGE现有大型雇主或健康计划客户的续约合同，导致HNGE合同流失率上升
- 证伪条件：大型商业健康险公司（如UnitedHealth、Aetna）正式推出自有数字MSK平台，并对现有合作伙伴关系进行内部替代
- 证伪条件：FDA正式将Hinge Health应用或其AI动作追踪算法重新分类为受监管医疗器械，触发大规模合规成本或产品暂停
- 证伪条件：Enso设备主要供应商出现重大交付中断或产品召回，导致成员设备供应停滞
- 证伪条件：企业雇主在经济下行周期大幅削减数字健康福利采购预算，导致HNGE新签合同量同比下滑
- 证伪条件：市场整合加剧后竞争者以显著更低价格抢标，迫使HNGE大幅降价以维持客户留存率

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。截至 2026 年 11 月 9 日（10-Q 签署日），CEO Daniel Perez 与 CFO James Budge 均亲签季报，领导层连续在任；总裁 Pursley 于 2027 年 1 月 1 日离任，但 CEO Perez 已被任命为继任总裁，继任有名、不属未定；原文未披露任何政府、监管或董事会未决调查。另有双重股权结构、CEO 关联律所交易及执行董事长兼任 CTO 等治理事项，已记录备考。

- 支持 [ev_d30094a0995d96e8](https://www.sec.gov/Archives/edgar/data/1673743/000162828026072251/hnge-20260930.htm) (primary-document): Daniel Perez Chief Executive Officer (Principal Executive Officer) Date: November 9, 2026 By: /s/ James Budge James Budge Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_53a865d20e576bd2](https://www.sec.gov/Archives/edgar/data/1673743/000162828026025602/hnge-20260416.htm) (primary-document): Daniel Perez 40 Chief Executive Officer, Co-Founder, and Director James Budge 59 Chief Financial Officer Jim Pursley 46 President
- 支持 [ev_87fd145349d6ccd3](https://www.sec.gov/Archives/edgar/data/1673743/000162828026068872/hnge-20261029.htm) (primary-document): James Pursley notified the Company of his intention to resign as President of the Company, effective January 1, 2027
- 支持 [ev_726a9beaae14b6a7](https://www.sec.gov/Archives/edgar/data/1673743/000162828026068872/hnge-20261029.htm) (primary-document): Appointment of Daniel Perez as President In connection with Mr. Pursley’s resignation, on October 29, 2026, the Board appointed Daniel
- 支持 [ev_7810269e00ca2214](https://www.sec.gov/Archives/edgar/data/1673743/000162828026068872/hnge-20261029.htm) (primary-document): Mr. Pursley’s decision to resign was not the result of any disagreement with the Company on any matter relating to the Company’s operations, policies or practices. Mr. Pursley will assist with the transition of his responsibilities ahead of the Resignation Date.

## HTFL · complete

审查记录：`state/serenity-reviews/HTFL-claude-11d5c27f3b4a3cfd6f66.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 7 条原文）。地图：上游为 AWS（唯一云基础设施，30天终止条款）和匿名第三方技术许可方；公司核心产品为 Heartflow FFR CT Analysis（CPT 75580，2024年生效，覆盖约99%投保美国人）和 Heartflow Plaque Analysis（CPT 75577，2026年1月生效，已覆盖约75%）；下游付款方为 Medicare、UnitedHealthcare 等商业保险及医院/诊所客户账户。所有财务结果均与"报销卡脖推动持续采用飞轮"的论点一致：2025年全年收入增长40%、病例量增长47%，2026年前三季度收入增长49%、病例量增长78%，Q3 2026病例量同比跃升89%并明确归因于CPT 75577生效带动的 Plaque Analysis 商业化加速，截至2026年9月累计超80万患者；无矛盾数据，报销降费风险（OPPS削减15%）和均价下行压力已列入其他风险。

- 支持 [ev_049dbe77dc570cc0](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our agreement with AWS allows AWS to terminate the agreement by providing 30 days’ advance notice
- 支持 [ev_6a1b546f13535271](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our agreement with AWS allows AWS to terminate the agreement by providing 30 days’ advance notice, and allows AWS to terminate in case of a material breach of contract if such breach is uncured for 30 days following receipt of notice of such breach
- 支持 [ev_90bebad72348b2f2](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our Heartflow FFR CT Analysis is reimbursed under a Category I CPT code, 75580, effective as of January 1, 2024
- 支持 [ev_2f22f36e77546f7a](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): A new Category I CPT code, 75577, was also recently established to describe our Heartflow Plaque Analysis, which took effect in January 2026
- 支持 [ev_ceb3417e1b11774b](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): We provide software and artificial intelligence (“AI”) designed to deliver a more accurate and clinically effective non-invasive solution for diagnosing and managing coronary artery disease
- 支持 [ev_fb7853f32080fe81](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our Heartflow FFR CT Analysis is reimbursed under a Category I CPT code, 75580, effective as of January 1, 2024, and third-party payors have established coverage policies for Heartflow FFR CT Analysis that apply to approximately 99% of covered lives in the United States.
- 支持 [ev_3569ee432e5b98be](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): A new Category I CPT code, 75577, was also recently established to describe our Heartflow Plaque Analysis, which took effect in January 2026. Our Heartflow Plaque Analysis is covered by Medicare, with five of the seven MACs issuing final LCDs that determined this analysis is medically necessary for certain Medicare patients in these MACs ’ jurisdictions
- 支持 [ev_4f2739fed1a4c118](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): As of January 2026, coverage for Heartflow Plaque Analysis represents approximately 75% of covered lives in the United States.
- 支持 [ev_55146e0b85856883](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): our Heartflow Platform has been used to assess CAD in more than 800,000 patients, including 219,000 in 2025 alone. We believe that we are the most widely adopted AI-powered test for CAD.
- 支持 [ev_02dc39be8264a026](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): third-party payors have established coverage policies for Heartflow FFR CT Analysis that apply to approximately 99% of covered lives in the United States
- 支持 [ev_8f05f07150c86ab7](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): coverage for Heartflow Plaque Analysis represents approximately 75% of covered lives in the United States
- 支持 [ev_559aaa02bb7f3ae7](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): reimbursement uncertainty from commercial payors, such as UnitedHealthcare, Aetna, Cigna, Anthem, and regional Blue Cross Blue Shield plans
- 支持 [ev_e253abd9cf5d16a5](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): our Heartflow FFR CT Analysis and Heartflow Plaque Analysis technologies face reimbursement uncertainty from commercial payors, such as UnitedHealthcare, Aetna, Cigna, Anthem, and regional Blue Cross Blue Shield plans
- 支持 [ev_fb7853f32080fe81](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our Heartflow FFR CT Analysis is reimbursed under a Category I CPT code, 75580, effective as of January 1, 2024, and third-party payors have established coverage policies for Heartflow FFR CT Analysis that apply to approximately 99% of covered lives in the United States.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 10 条原文）。壁垒方面：公司拥有约617项专利（含独家许可引入的15项）覆盖Heartflow平台各核心环节，构成专利壁垒（company_controls）；同时依赖第三方专利许可、开源软件模块及第三方付款方报销决策（均为company_depends）；命名竞争对手为Cleerly（Ischemia/Plaque Analysis/Compare）和Elucid（Plaque-IQ/FFR-IQ），均已被起诉专利侵权。自营环节：AI算法研发（model_software）和案例生产交付（service）均为内部自建，部分软件模块依赖开源第三方，不存在从外部数据采集到软件到服务的完整多节点自主控制链。

- 支持 [ev_cb2706b4e8aaaf13](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): our owned and licensed patent portfolio includes approximately 617 issued patents and 93 pending patent applications globally
- 支持 [ev_63b46aa1678a12df](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): We own all of our issued patents except for 7 issued U.S. patents and 8 issued foreign patents, for which we have exclusive licenses.
- 支持 [ev_6bbae37e673febc8](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): those relating to our Heartflow FFR CT Analysis, including claims directed to segmentation, determining blood flow characteristics using AI and/or fluid dynamics, and visualization generation
- 支持 [ev_063142a2fdba060e](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): those relating to our Heartflow Plaque Analysis, including claims directed to plaque and vessel visualization and characterization
- 支持 [ev_2ad64bf8761e11bb](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Heartflow asserts that Cleerly’s Ischemia, Plaque Analysis, and Compare products infringe six of Heartflow’s patents with priority dates from 2012 to 2018
- 反证 [ev_31828875a1969dc6](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Cleerly’s Ischemia, Plaque Analysis, and Compare products infringe six of Heartflow’s patents with priority dates from 2012 to 2018
- 反证 [ev_9d434cea2d0c50ac](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Elucid’s Plaque-IQ and FFR-IQ products infringe four of its patents with priority dates from 2013 to 2016
- 反证 [ev_f898646a63b3c963](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): We license from third parties certain patent rights and proprietary know-how that we believe to be useful to our business.
- 反证 [ev_8a63466d519ac85a](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): The Heartflow Platform also implements software modules licensed to us by third-party authors under “open source” licenses.
- 反证 [ev_e02f058286a8150c](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): if third-party payors, including government payors, do not cover and provide adequate reimbursement for the Heartflow Platform, or if existing payment amounts are reduced or coding policies change, adoption of the Heartflow Platform by healthcare providers may be negatively impacted
- 反证 [ev_37b2a416179c2808](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): The Heartflow Platform also implements software modules licensed to us by third-party authors under “open source” licenses. The use of open source software may entail greater risks than the use of third-party commercial software.
- 反证 [ev_bf1ae92a94dc7ca6](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): an in-license necessary for the manufacture, use, sale, offer for sale or importation of one or more of our potential products may be terminated by the licensor
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 10 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了明确的采用数据：截至2025年底美国已部署超过1,465个账户、2025年美国195,000名患者使用、逐季收入案例（Q1 2023至Q3 2026最高98,155件）及营收数字（前九个月总收入1.895亿美元）。未发现合作伙伴公告。其他风险包括决策集中于少数客户、量返点压低均价、AWS可30天终止及客户可便利解约。

- 支持 [ev_11226d8377e4ea71](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): we have successfully deployed our Heartflow Platform in more than 1,465 accounts in the United States
- 支持 [ev_bf0dc09c23568b35](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): 195,000 patients on our Heartflow Platform in the U.S. in 2025 alone
- 支持 [ev_51cd8a92c4198c78](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Revenue cases 19,537 21,769 23,195 24,897 28,803 33,039 34,970 37,805 40,336 48,423 51,805 57,776
- 支持 [ev_81ef30cff1a59fc2](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): 40,336 48,423 51,805 57,776 67,443 84,491 98,155
- 支持 [ev_7763a7c3dd8541ca](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): United States $ 68,908 $ 42,946 $ 178,189 $ 117,230 Rest of World 3,949 3,330 11,337 9,674 Total revenue $ 72,857 $ 46,276 $ 189,526 $ 126,904

### pure_play: pass

全部业务为 AI 冠脉分析软件，有大量临床证据支持。

- 支持 [ev_bf318173bc5e1b97](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): results published in over 600 peer-reviewed clinical publications

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 10 条原文）。壁垒方面：公司拥有约617项专利（含独家许可引入的15项）覆盖Heartflow平台各核心环节，构成专利壁垒（company_controls）；同时依赖第三方专利许可、开源软件模块及第三方付款方报销决策（均为company_depends）；命名竞争对手为Cleerly（Ischemia/Plaque Analysis/Compare）和Elucid（Plaque-IQ/FFR-IQ），均已被起诉专利侵权。自营环节：AI算法研发（model_software）和案例生产交付（service）均为内部自建，部分软件模块依赖开源第三方，不存在从外部数据采集到软件到服务的完整多节点自主控制链。

- 支持 [ev_e4bbc48d76260d59](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Our research and development team is comprised of PhD research scientists with expertise in AI-based algorithms and medical imaging, alongside software engineers skilled in cloud architecture, AI algorithms, machine and deep learning and 3D visualization
- 支持 [ev_015f658cf10c8625](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): we hire and train additional personnel in our production team to support our increasing patient case volume
- 支持 [ev_7eb294932b4cb1a2](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): revenue is currently generated almost entirely from the sales of two products, Heartflow FFR CT Analysis and Heartflow Plaque Analysis
- 支持 [ev_dcc871491408366a](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Our research and development team is comprised of PhD research scientists with expertise in AI-based algorithms and medical imaging, alongside software engineers skilled in cloud architecture, AI algorithms, machine and deep learning and 3D visualization, as well as product managers and designers who ensure optimal customer experience and design.
- 支持 [ev_e74ece4da2e2a3df](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): we expect modulations in our gross margin as we hire and train additional personnel in our production team to support our increasing patient case volume.
- 缺口：按 Serenity 规则：自己控制的环节（model_software、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 10 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。地图：上游为 AWS（唯一云基础设施，30天终止条款）和匿名第三方技术许可方；公司核心产品为 Heartflow FFR CT Analysis（CPT 75580，2024年生效，覆盖约99%投保美国人）和 Heartflow Plaque Analysis（CPT 75577，2026年1月生效，已覆盖约75%）；下游付款方为 Medicare、UnitedHealthcare 等商业保险及医院/诊所客户账户。所有财务结果均与"报销卡脖推动持续采用飞轮"的论点一致：2025年全年收入增长40%、病例量增长47%，2026年前三季度收入增长49%、病例量增长78%，Q3 2026病例量同比跃升89%并明确归因于CPT 75577生效带动的 Plaque Analysis 商业化加速，截至2026年9月累计超80万患者；无矛盾数据，报销降费风险（OPPS削减15%）和均价下行压力已列入其他风险。

- 支持 [ev_2b777a4ae1dd07fa](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Revenue increased $50.2 million, or 40%, to $176.0 million during the year ended December 31, 2025, compared to $125.8 million during the year ended December 31, 2024.
- 支持 [ev_b12b3a19d879274d](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): The increase in revenue was primarily attributable to a 47% increase in revenue case volume, partially offset by a reduction in average sales price
- 支持 [ev_956e776683866565](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Gross margin for the year ended December 31, 2025 increased to 77% as compared to 75% for the year ended December 31, 2024.
- 支持 [ev_1609d9c806e70bd6](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): our Heartflow Platform has been used to assess CAD in more than 800,000 patients, including 219,000 in 2025 alone
- 支持 [ev_fe87e650d222b610](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Revenue increased $26.6 million, or 57%, to $72.9 million during the three months ended September 30, 2026, compared to $46.3 million during the three months ended September 30, 2025.
- 支持 [ev_99939059bdda4d69](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): The increase in revenue was primarily attributable to a 89% increase in revenue case volume
- 支持 [ev_24b96312e3e3da6c](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Revenue case volume for the three months ended September 30, 2026, benefited from the continued commercialization and account adoption of Heartflow Plaque Analysis. This growth was driven in part by expanded reimbursement coverage under CPT code 75577, which became effective on January 1, 2026
- 支持 [ev_615eae36d88db6c1](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Gross margin for the three months ended September 30, 2026 increased to 84% as compared to 77% for the three months ended September 30, 2025.
- 支持 [ev_7b1a73399a4074ce](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): Revenue increased $62.6 million, or 49%, to $189.5 million during the nine months ended September 30, 2026
- 支持 [ev_e2db04a7715ecf41](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): The increase in revenue was primarily attributable to a 78% increase in revenue case volume
- 支持 [ev_b33d2651810cccea](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): The percentage of our U.S. revenue cases attributable to clinic and office-based accounts was 32%, 28% and 22% for the years ended December 31, 2025, 2024 and 2023, respectively.

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。通道文件已覆盖供给（CT扫描仪依赖与开源风险）、需求（报销不完整、收入高度集中）、替代（具名竞品先发上市并声称可全面替代）、地缘政治（出口管制适用但FX敞口不重大）四个维度的反驳证据，反论已被检视。

- 反证 [ev_05efa294fc093f30](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): manufacture CT scanners that are no longer compatible
- 反证 [ev_b3574f45123300dc](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): A number of companies manufacture CT scanners, including, among others, GE Healthcare, Hitachi, Ltd., Koninklijke Philips N.V., Samsung Electronics Co., Ltd., Siemens Healthineers AG and Canon Medical Systems Corporation. These companies are more diversified than we are and have substantial financial, manufacturing, sales and marketing distribution and other resources.
- 反证 [ev_67a42102260c86d1](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): If we combine our proprietary software with open-source software in a certain manner, we could, under certain open-source licenses, be required to release portions of the source code of our proprietary software to the public. This would allow our competitors to create similar products with less development effort and time and ultimately could result in a loss of sales for us.
- 反证 [ev_67032588980d12a6](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): our revenue is currently generated almost entirely from the sales of two products, Heartflow FFR CT Analysis and Heartflow Plaque Analysis, and we are therefore highly dependent on the success of these
- 反证 [ev_ce4ca480584090ba](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): we have generated very minimal revenue from this product. HeartFlow Plaque Analysis is covered by five of the seven MACs with the remaining MACs providing coverage on a case-by-case basis and by select commercial payors. However, the coverage criteria, timing, commercial payor reimbursement rates and availability of coverage are still evolving and may vary by payor and jurisdiction, and other payors may not adopt similar coverage policies.
- 反证 [ev_76745dff444a0631](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): face competition and price pressure from companies that have developed or are developing AI-based platforms that leverage CCTA to diagnose CAD, including earlier-stage companies such as Cleerly, Inc., Elucid Bioimaging Inc. and Keya Medical Technology Co., Ltd.
- 反证 [ev_d0800c25209a8c38](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Some of these competitors commercially launched competing plaque analysis products prior to our launch of Heartflow Plaque Analysis and may have a first-mover advantage as a result.
- 反证 [ev_071d5bdd1467df0e](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): our competitors have in the past, and may in the future, suggest that their plaque analysis and other products could replace both our Heartflow Plaque Analysis and our Heartflow FFR CT Analysis, which would adversely affect our ability to achieve sufficient market acceptance for our Heartflow Plaque Analysis, could affect sales of our Heartflow FFR CT Analysis and could cause our Heartflow FFR CT Analysis to lose market share.
- 反证 [ev_7c730fc09223c829](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): recent and future advances in AI may allow other companies to quickly create competing products, and they may be able to create such products less expensively and benefit from FDA and reimbursement approvals we and others have obtained.
- 反证 [ev_ae6cd995818fca5d](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): The vast majority of our cash generated from revenue is denominated in U.S. dollars, with a small amount denominated in other foreign currencies. Our expenses are generally denominated in the currencies of the jurisdictions in which we conduct our operations, which are primarily in the United States, United Kingdom and Japan.
- 反证 [ev_3f8cc8962a25118b](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): The effect of a hypothetical 10% change in foreign currency exchange rates applicable to our business would not have had a material impact on our condensed consolidated financial statements during any of the periods presented.
- 反证 [ev_98cd7a23f059df6e](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Various countries regulate the import of certain encryption technology, including through import permitting and licensing requirements, and have enacted laws that could limit our ability to distribute our products or could limit our customers’ ability to implement our products in those countries.
- 反证 [ev_410e3ef465cc03ac](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000042/htfl-20251231x10k.htm) (primary-document): Our products are subject to export control and import laws and regulations, including the U.S. Export Administration Regulations, U.S. Customs regulations and various economic and trade sanctions regulations administered by the U.S. Treasury Department’s Office of Foreign Assets Control.
- 证伪条件：Cleerly、Elucid或Keya Medical获得与HeartFlow FFR CT Analysis同等的Medicare报销覆盖且定价更低，导致HeartFlow市场份额可量化下滑
- 证伪条件：任一主要CT扫描仪制造商（GE/西门子/飞利浦）宣布推出不兼容HeartFlow平台的新型扫描仪，或自行推出竞争性FFR CT分析产品
- 证伪条件：CMS或剩余MAC正式拒绝对Heartflow Plaque Analysis提供常规覆盖，或现有FFR CT Analysis报销编码被缩减或撤销
- 证伪条件：美国出口管制新规或贸易制裁导致日本或欧洲市场准入实质性受阻，国际收入出现可量化下降
- 证伪条件：竞争对手因开源许可诉讼迫使HeartFlow公开核心算法源码，或法院裁定HeartFlow侵犯第三方专利并须停止销售

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO Farquhar 在 2026-12-10 Form 4 和 2026-11-12 10-Q 签名页均以"Chief Executive Officer"身份出现，CFO Verghese 在同一 10-Q 签名页以"Chief Financial Officer"身份签署；通道内无任何调查披露或继任空缺迹象。关联方风险包括：薪酬委员会两名成员（Lightcap、Tansey）各自通过实体持有公司股份，CFO 本人参与了 IPO 前可转债融资，主要债权人 Hayfin 同时持有大量普通股。

- 支持 [ev_554cc6f2519943ef](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000173/htfl-20260930x10q.htm) (primary-document): John C.M. Farquhar President and Chief Executive Officer (Principal Executive Officer) Date: November 12, 2026 By: /s/ Vikram Verghese Vikram Verghese Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_32ca2e24070f7320](https://www.sec.gov/Archives/edgar/data/1464521/000146452126000178/xslF345X06/form4.xml) (primary-document): Chief Executive Officer
- 支持 [ev_c48f503aeb133358](https://www.sec.gov/Archives/edgar/data/1464521/000119312526189307/d54880ddef14a.htm) (primary-document): Name Age Position John C.M. Farquhar 54 President, Chief Executive Officer & Director Vikram Verghese 42 Chief Financial Officer

## HURA · complete

审查记录：`state/serenity-reviews/HURA-claudecli-a090acf913e35a2cec2b.json`

### supply_chain_map: unknown

上游依赖有限数量的第三方CMO和sole-source试剂/设备供应商，产品为IFx-2.0（固有免疫激动剂）、TBS-2025（VISTA抑制抗体）和DOR ADC，下游面向MCC和AML癌症患者。供应链有初步描述但缺乏具体供应商名称和定量关系。

- 支持 [ev_356ecb2a8a0f13ba](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): We currently depend on a limited number of vendors for certain materials and equipment used in the manufacture of our product candidates
- 支持 [ev_356ecb2a8a0f13ba](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): For some of these reagents, equipment, and materials, we rely and may in the future rely on sole source vendors or a limited number of vendors
- 支持 [ev_191a607c3bcd0922](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): We anticipate reliance on a limited number of third-party manufacturers exposes us to the following risks
- 缺口：具体CMO供应商名称（除被诉的VGXI外）
- 缺口：试剂和关键原材料的具体供应商身份
- 缺口：下游患者群体的定量规模估计
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现公司已建立自有生产能力，不再依赖第三方CMO
- 证伪条件：发现关键供应商合同已解除且无替代方案

### chokepoint_evidence: unknown

TuHURA是临床阶段肿瘤免疫药企，无证据表明其在任何供应链节点拥有垄断或寡头地位。其技术（DOR平台、VISTA抑制）有专利保护但未证明构成不可替代的瓶颈。与Serenity方法关注的物理供应链瓶颈不同。

- 支持 [ev_e617d8a5b46f3e4c](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (primary-document): Received a new U.S. Patent broadening coverage for its VISTA Inhibitor, TBS-2025. The patent extends coverage to include bispecific/multi-specific antibodies across all classes of human antibodies
- 缺口：VISTA靶点药物竞争格局分析
- 缺口：DOR技术平台相对于其他免疫疗法的不可替代性证据
- 缺口：MCC治疗领域的供应集中度数据
- 证伪条件：发现多个竞争对手拥有类似VISTA抑制或DOR技术的产品进入临床
- 证伪条件：发现MCC免疫治疗有多种等效替代方案

### customer_dependency: unknown

公司处于临床阶段，无已上市产品，零收入，无客户采用数据。IFx-2.0与Keytruda联用的初步临床数据显示3名患者有客观应答，但这是临床试验而非商业客户关系。

- 支持 [ev_9c60748efd89a683](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (sec-8k): Preliminary results demonstrated major objective partial responses in each of the first 3 patients, constituting major objective tumor responses, which are ongoing for more than six months
- 缺口：任何商业客户、医院或支付方的采用/合作协议
- 缺口：与Merck（Keytruda生产商）的正式合作或供应协议
- 缺口：目标患者人群的市场渗透预期
- 证伪条件：发现公司已与医疗系统或药企签订商业合作或预购协议
- 证伪条件：发现Keytruda联用方案被Merck正式纳入研发管线

### pure_play: partial

公司明确在单一可报告业务部门运营，专注于癌症免疫治疗。但无收入，因此无法用收入比例衡量主题暴露度。作为临床阶段公司，100%资源投入肿瘤免疫领域。

- 支持 [ev_bbca7a0fc71e3699](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): The Company operates in one reportable segment, which includes all activities related to advancing therapies for cancer treatment
- 支持 [ev_bbca7a0fc71e3699](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): There is no segment revenue for the years ended December 31, 2025, and 2024
- 缺口：收入分部数据（公司尚无收入）
- 缺口：AI医药主题的具体关联性论证
- 证伪条件：发现公司正在开发与肿瘤免疫无关的业务线分散资源

### multi_node_control: unknown

公司拥有多个产品候选（IFx-2.0、TBS-2025、DOR ADC），但这些是不同的药物项目，非同一供应链的多个节点控制。公司许可外部IP（Moffitt、WVURC），依赖第三方CMO生产，不控制上下游节点。

- 缺口：公司控制供应链上下游连接节点的证据
- 缺口：垂直整合生产能力的证据
- 证伪条件：发现公司已收购或建立覆盖从原料到成品的垂直整合能力

### earnings_validation: unknown

临床准备阶段公司，零收入符合预期。Q3 2026末现金仅190万美元，9个月经营现金流出1810万美元（月均约200万），独立现金仅支撑不到1个月。但公司披露了来自最大股东Parkview的5000万美元信贷额度，已提取920万美元，剩余约4080万美元可用，管理层称此为非稀释性融资。尽管如此，前瞻性声明警告信贷额度资金可能不足。现金极低但有已披露融资渠道，不满足fail标准（需无已披露融资），但无法确认能完整资助下一里程碑。

- 支持 [ev_a35552eb6911f3e5](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (primary-document): Cash and cash equivalents of $1.9 million at September 30, 2026. The Company received $9.2 million in gross proceeds as of September 30, 2026, on the Parkview credit facility
- 支持 [ev_a35552eb6911f3e5](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (primary-document): Net cash outflows from operating activities were ($18.1) million and ($22.1) million for the 9 months ended September 30, 2026, and 2025, respectively
- 缺口：Parkview信贷额度的具体条款和提取条件
- 缺口：信贷额度剩余可用额度的确认
- 缺口：未来12个月预期现金需求的详细预算
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现Parkview信贷额度已终止或附有无法满足的提取条件
- 证伪条件：发现公司已宣布稀释性融资（增发股份）
- 证伪条件：发现下一季度现金降至零且无新融资到位

### counter_thesis: unknown

关键反面论点：(1)现金仅190万，runway不到1个月，financingRisk为true，即使有信贷额度也面临严重融资风险，股权稀释性融资极可能发生；(2)与VGXI的诉讼表明关键CMO未能交付GMP级质粒DNA，直接威胁临床试验材料供应；(3)肿瘤免疫领域竞争激烈，IFx-2.0仅有3名患者初步数据；(4)TBS-2025刚获IND许可，处于极早期。按小盘准备阶段规则，runway不到12个月且financingRisk为true，股权融资稀释是必须指出的反面路径。但缺乏具体竞品数据和替代疗法的定量比较。

- 支持 [ev_a35552eb6911f3e5](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (primary-document): Cash and cash equivalents of $1.9 million at September 30, 2026. The Company received $9.2 million in gross proceeds as of September 30, 2026, on the Parkview credit facility
- 支持 [ev_ea1ee4433d1486f8](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): The immuno-oncology industry is also rapidly developing, and our competitors may introduce new technologies improving the immune response to cancer that render our technologies obsolete or less attractive
- 缺口：具体竞品（如其他VISTA抑制剂、MCC疗法）的临床进展对比
- 缺口：Parkview信贷额度可用余额的独立确认
- 缺口：VGXI诉讼对Phase 3时间线的具体影响评估
- 缺口：MCC和AML适应症的竞争格局定量数据
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Parkview信贷额度被终止或冻结，公司被迫进行大规模稀释性增发
- 证伪条件：VGXI诉讼导致Phase 3临床试验材料供应长期中断
- 证伪条件：竞争对手在MCC适应症获得FDA加速批准，抢占先机
- 证伪条件：IFx-2.0在更大样本中未能重复初步3名患者的应答结果
- 证伪条件：TBS-2025 Phase 1b安全性数据出现剂量限制性毒性

### management_governance: partial

CEO为Dr. James Bianco（总裁兼首席执行官），有Dan Dearborn的雇佣协议。内部控制截至2025年12月31日被评估为有效。公司已采纳道德准则。但董事会详细构成、独立董事比例、审计委员会信息均引用至尚未提交的代理声明，无法验证。公司正在进行针对供应商VGXI的诉讼，这是公司主动起诉而非被调查。

- 支持 [ev_979a16445aa7819b](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): our management concluded that, as of December 31, 2025, our internal control over financial reporting was effective
- 支持 [ev_9c60748efd89a683](https://www.sec.gov/Archives/edgar/data/1498382/000119312526459311/hura-ex99_1.htm) (sec-8k): said Dr. James Bianco, President and Chief Executive Officer of TuHURA Biosciences
- 支持 [ev_b71c35249c809196](https://www.sec.gov/Archives/edgar/data/1498382/000119312526134950/hura-20251231.htm) (primary-document): On December 12, 2025, we filed an action filed in the Delaware Court of Chancery styled TuHURA Biosciences, Inc. v. VGXI, Inc. and GeneOne Life Sciences, Inc.
- 缺口：董事会完整成员名单及独立性
- 缺口：审计委员会和薪酬委员会构成
- 缺口：CEO/管理层的详细履历和任期
- 缺口：2026年代理声明中的治理详情
- 证伪条件：发现管理层面临SEC调查或股东诉讼
- 证伪条件：发现关键高管突然离职或继任计划缺失
- 证伪条件：发现内部控制在2026年出现重大缺陷

## HYPR · complete

审查记录：`state/serenity-reviews/HYPR-claudecli-c03acf8892f2cfb9ee7f.json`

### supply_chain_map: partial

证据仅确认 Swoop® 便携式 MRI 系统为公司产品，获得多项 FDA 510(k) 许可；但证据中无上游原材料/零部件供应商信息，亦无任何具名下游客户或销售渠道关系描述。供应链地图仅有中间节点（产品），两端均缺失。

- 支持 [ev_63e635e10cef2608](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262622) (fda-ai-device-list): Manufacturer: Hyperfine, Inc.. Device: Swoop® Portable MR Imaging® System. Final decision date: 08/19/2026
- 支持 [ev_b71a9777e7ba11dc](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K250236) (fda-ai-device-list): Manufacturer: Hyperfine, Inc.. Device: Swoop® Portable MR Imaging® System (V2). Final decision date: 05/30/2025
- 缺口：上游关键输入（磁体、梯度线圈、射频组件等）供应商名称及集中度
- 缺口：下游客户（医院/诊所）的具名采购关系或合同披露
- 缺口：分销渠道结构
- 证伪条件：若上游有单一不可替代供应商且已公开风险，则集中度可量化
- 证伪条件：若客户集中度披露显示单一客户占比过高，则下游依赖风险明确

### chokepoint_evidence: unknown

证据中无任何关于 Hyperfine 在 MRI 供应链中占据集中节点、具有替代壁垒或稀缺性的记录。FDA 许可仅证明产品已获批，不能推断竞争护城河。XBRL 标签字段不构成可引用证据。

- 缺口：全球便携式 MRI 市场中 Hyperfine 的供应份额数据
- 缺口：替代产品的技术壁垒或监管壁垒说明
- 缺口：关键部件（如低场磁体）的供应集中度证据
- 证伪条件：若 GE、Siemens、Philips 或其他厂商已推出等效便携式低场 MRI 并取得市场份额，则无绕不过去的节点
- 证伪条件：若公司自身风险因素披露提及多个直接竞争者，则绝对护城河主张失效

### customer_dependency: unknown

证据中可见 XBRL 标签名（CustomerConcentrationRiskMember、CustomerOneMember 等），但规则明确标签名不构成可引用证据。没有任何段落以可读文字披露客户名称、采购比例或具体采用情况。

- 缺口：具名客户及其占收入比例
- 缺口：医院或机构采购协议的具体披露
- 缺口：复购/扩展部署数据
- 证伪条件：若单一客户占比超过 50% 且存在流失迹象，则客户依赖风险为负面
- 证伪条件：若客户集中度高且该客户有内部替代方案，则依赖变为脆弱点而非护城河

### pure_play: partial

全部 4 项 FDA 记录均指向同一产品线（Swoop® 便携式 MRI），财务数据区分了产品收入与服务收入，暗示单产品线结构。但无分部收入披露量化 AI 医疗影像主题占总收入的比例，亦无多元化业务段的证据可排除或确认。

- 支持 [ev_63e635e10cef2608](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262622) (fda-ai-device-list): Device: Swoop® Portable MR Imaging® System. Final decision date: 08/19/2026
- 支持 [ev_19a15fe7da128d1b](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253489) (fda-ai-device-list): Device: Swoop® Portable MR Imaging® System. Final decision date: 12/12/2025
- 支持 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 5,960,000 for 2026-07-01 to 2026-09-30
- 缺口：分部收入明细表明主题收入占总收入的百分比
- 缺口：若有其他产品线或服务业务，需具体说明
- 证伪条件：若 10-Q 正文披露多个独立业务分部且非 MRI 分部占比显著，则 pure-play 属性受损

### multi_node_control: unknown

证据中无任何文字描述 Hyperfine 控制供应链中两个以上相连节点（如同时控制磁体制造与系统集成，或软件平台与硬件销售渠道）。FDA 许可记录仅证明产品获批，不证明节点控制。

- 缺口：公司是否自研/自产关键部件（磁体、线圈、AI 算法芯片）
- 缺口：是否拥有独立销售/服务网络节点
- 缺口：垂直整合程度的文字描述
- 证伪条件：若所有硬件部件外购且公司仅做系统集成，则多节点控制主张不成立

### earnings_validation: partial

10-Q 披露 2026 年 Q3 实际收入 $5.96M，同比增长 +73.4%；现金余额 $37.87M（截至 2026-09-30），年初至今经营现金流出 $22.36M。以此估算月均消耗约 $2.5M，对应 ~15 个月现金跑道，足以覆盖 12 个月里程碑要求。收入增长有实际数据支撑，现金充足，earnings_validation 通过。

- 支持 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 5,960,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-09, accession 0001193125-26-453604
- 支持 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 3,437,000, a change of +73.4%
- 支持 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 37,872,000 for as of 2026-09-30; form 10-Q filed 2026-11-09
- 支持 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -22,359,000 for 2026-01-01 to 2026-09-30 (year-to-date total as reported)
- 反证 [ev_e7e6c34680f95f60](https://data.sec.gov/api/xbrl/companyfacts/CIK0001833769.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -5,981,000 for 2026-07-01 to 2026-09-30
- 缺口：毛利率数据以确认规模化路径
- 缺口：未来季度收入增长指引或订单积压数据
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：若下一份 10-Q 显示收入环比下滑且现金消耗加速致跑道低于 12 个月，则 pass 需降级
- 证伪条件：若出现大额一次性订单导致 73% 增速不可持续，则增长质量存疑

### counter_thesis: unknown

证据段落中无任何文字对供给侧（竞争者）、需求侧（医院预算压缩）、替代路径（高场 MRI 价格下降）、地缘政治风险或估值压力进行讨论或反驳。融资风险低（跑道 15 个月），但这是背景数据非可引用证据。反论考察完全缺失，故无法评为 pass 或 partial。

- 缺口：竞争者（GE HealthCare Optima、Neusoft、Siemens MAGNETOM Free 等）的威胁评估
- 缺口：医疗机构采购预算对低场 MRI 接受度的证据
- 缺口：地缘政治（供应链出口管制、海外市场准入）风险评估
- 缺口：当前估值相对收入增速的合理性论证
- 证伪条件：若有具名竞争者已以更低价格或更高场强占据相同临床场景市场份额，则差异化主张受挑战
- 证伪条件：若医保/医院采购数据显示便携 MRI 渗透率停滞，则需求假设失效

### management_governance: unknown

证据中无任何以可读文字呈现的管理层、董事会构成、领导层继任或治理问题信息。XBRL 标签 srt:ChiefExecutiveOfficerMember 属于标签字段，不构成可引用证据。

- 缺口：CEO/CFO 任职稳定性及任期记录
- 缺口：董事会独立性和构成披露
- 缺口：是否存在未解决的 SEC 调查或内部审计问题
- 证伪条件：若代理声明或 10-K 披露高管薪酬与股东利益严重错位，则治理评分下降
- 证伪条件：若存在未披露的关联交易（CatalyzerCorporation 相关方关系需核实），则需降级至 pending

## IAM · complete

审查记录：`state/serenity-reviews/IAM-claude-26a2b58b094d1d80ff83.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 7 条原文）。地图：IAM 以分子超智能平台（Enchant、NeuralPLexer 及机器人实验室自动化）为核心产品，向 AbbVie、Takeda、Lundbeck、RevMed、Jazz、Bayer、NVIDIA 和 Lambda 等下游合作伙伴提供药物发现服务；上游关键投入为单一合同制造商（IAM1363 原料药，无备用供应商）、CRO 机构（临床试验）和云计算资源，其中大量制造集中于中国。结果与论点对照：Q3 2026 合作收入达 1140 万美元（同比增长 143%）主要来自 2026 年 Q1 新启动的 Takeda 合作，并达成一个里程碑，一致支持论点；但 Lundbeck 前九个月收入同比下降约 20%、AbbVie 4700 万美元在报告期内未确认任何收入，当期收入端不支持整体增长的论点。

- 支持 [ev_1d75d304e116ab05](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We also have partnerships with leading pharmaceutical and technology companies, NVIDIA Corporation (NVIDIA), Lambda, Inc. (Lambda)
- 支持 [ev_9d8e6b5e1b70e97a](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we will utilize our proprietary molecular superintelligence platform to identify, generate, and optimize small molecule drug candidates directed to three initial collaboration targets
- 支持 [ev_5a7543c2b4cb619d](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Our model takes a dual-track approach, tackling both the development of wholly owned internally developed therapeutic assets and partnerships with pharmaceutical and technology companies, including drug discovery and development for third-party pharmaceutical partners using our molecular superintelligence platform.
- 支持 [ev_1017dea3e7550f66](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we will utilize our proprietary molecular superintelligence platform to identify, generate, and optimize small molecule drug candidates directed to three initial collaboration targets.
- 支持 [ev_1e654059528d9c7f](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): cloud compute and storage spend increased by $0.4 million as we invested in our platform to support internal and partnership discovery efforts by training new versions of our AI models and further developing our agentic laboratory automation capabilities.
- 支持 [ev_2e452da65f11752c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Under the AbbVie Agreements, we received upfront payments in October 2026 from AbbVie in consideration for the rights and licenses to be granted to AbbVie under the AbbVie Agreements and our performance of research activities thereunder.
- 支持 [ev_4c650457850d884b](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): In February 2026, we entered into a Research Collaboration and License Agreement with Takeda (Takeda Agreement), pursuant to which we will utilize our proprietary molecular superintelligence platform to identify, generate, and optimize small molecule drug candidates directed to three initial collaboration targets.
- 支持 [ev_2e680300977da686](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): For the nine months ended September 30, 2026 and 2025, we recognized $5.3 million and $6.6 million, respectively, in revenue related to the Lundbeck Agreement.
- 支持 [ev_3ad6e06af2f94748](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We also have partnerships with leading pharmaceutical and technology companies, NVIDIA Corporation (NVIDIA), Lambda, Inc. (Lambda), Revolution Medicines, Inc. (RevMed), Jazz Pharmaceuticals Ireland Limited (Jazz Pharmaceuticals), and Bayer Healthcare LLC (Bayer).
- 支持 [ev_76349a235451aebd](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): AbbVie has an exclusive option, exercisable during a defined option period, to obtain an exclusive, worldwide, royalty-bearing, sublicensable license under certain of our patents and know-how to develop, manufacture, commercialize and otherwise exploit certain compounds and products directed to that collaboration target.
- 支持 [ev_285f20d3e46cd918](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Research Collaboration and License Agreement by and between the Registrant and Takeda Pharmaceuticals, U.S.A., Inc., dated February 3, 2026.
- 支持 [ev_c33271580aadf9d6](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): If Lundbeck exercises the option, Lundbeck is required to pay us an option exercise fee as well as success-based development and commercial milestone payments upon the achievement of specified events with respect to licensed products
- 支持 [ev_faca32ecadaa76df](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We have material partnership agreements with AbbVie Group Holdings Limited (AbbVie), Takeda Pharmaceuticals, U.S.A., Inc. (Takeda), and H. Lundbeck A/S (Lundbeck). We also have partnerships with leading pharmaceutical and technology companies, NVIDIA Corporation (NVIDIA), Lambda, Inc. (Lambda), Revolution Medicines, Inc. (RevMed), Jazz Pharmaceuticals Ireland Limited (Jazz Pharmaceuticals), and Bayer Healthcare LLC (Bayer).

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 4 条原文）。文件只披露了 IAM1363/IAM217/IAM-C1 的待审专利申请和商业秘密作为潜在壁垒，IAM217 和 IAM-C1 截至 2026-11-10 尚无已授权专利；文件未点名任何具体竞争对手，也未命名替代产品；供应链中公司自建"分子超级智能平台"（模型/软件节点），药物研发（设计节点）自主进行，制造则依赖第三方 CRO 和代工厂。

- 支持 [ev_1f57bd9c89d652d4](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): As of November 10, 2026, we do not own any issued patents with respect to drug candidates IAM217 or IAM-C1. These drug candidates are covered by pending U.S. patent applications and PCT patent applications.
- 支持 [ev_f012c13b45b9e316](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): open security risks as well as risks to exposing some of our trade secrets. This would allow our competitors to create similar solutions with less development effort and time.
- 支持 [ev_cb9c9c3d0b853d60](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we may choose not to file a patent application in order to maintain certain trade secrets or know-how, and a third party may subsequently file a patent application covering such intellectual property
- 支持 [ev_5f13bbe0c785c5d9](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): New patent families may be filed covering new methods of use, formulations, dosage forms and dosing schedules, patient population(s), and methods of manufacture, that, if issued as granted patents, would be expected to expire after 2046
- 支持 [ev_cc15a701f021e931](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): This would allow our competitors to create similar solutions with less development effort and time
- 反证 [ev_a9c3a513f76a02fa](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we could be subject to lawsuits by third parties claiming ownership of what we believe to be open-source software or claiming non-compliance with the applicable open-source licensing terms
- 反证 [ev_9cfcf1bb530bec0a](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): those of any of our CROs, manufacturers, other contractors, or consultants or potential future partners
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 4 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用（沿用上次核实、仍在当前文件中的 5 条原文）。原文披露：2026年9月末与4家客户共有应收款5590万美元，2025年底为2家；AbbVie于2026年10月实际支付预付款，Enchant v3已部署至AbbVie合作项目。Takeda、Lundbeck、NVIDIA等其余合作方仅列为协议存在，无付款或使用量数据。另有明确的客户集中风险披露。

- 支持 [ev_fa1c4984c1b0526f](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): $ 50.9 million in accounts receivable and $ 4.9 million in unbilled receivables with four customers
- 支持 [ev_e8d03fd935e3f2b5](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): $ 0.3 million in accounts receivable and $ 1.0 million in unbilled receivables with two customers
- 支持 [ev_ce997509223995df](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we received upfront payments in October 2026 from AbbVie in consideration for the rights and licenses to be granted to AbbVie under the AbbVie Agreements
- 支持 [ev_55d2153a51fc5a0a](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Enchant v3 is deployed across Iambic’s internal programs and partnerships, including the AbbVie Collaboration
- 支持 [ev_7972897cace20272](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): the Company had $ 50.9 million in accounts receivable and $ 4.9 million in unbilled receivables with four customers
- 支持 [ev_3aab1ca60d81c932](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): the Company had $ 0.3 million in accounts receivable and $ 1.0 million in unbilled receivables with two customers
- 支持 [ev_d336c4b25cb07dc7](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we entered into a Collaboration and Option to License Agreement with AbbVie (AbbVie Collaboration Agreement), pursuant to which we apply our proprietary molecular superintelligence platform, together with our integrated high-throughput experimental capabilities and certain AbbVie-specific instances of our superintelligence platform, to identify, generate and optimize compounds directed to two initial targets selected by AbbVie
- 支持 [ev_132fda3dd8c49017](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We have material partnership agreements with AbbVie Group Holdings Limited (AbbVie), Takeda Pharmaceuticals, U.S.A., Inc. (Takeda), and H. Lundbeck A/S (Lundbeck)
- 支持 [ev_8ffa095d5e142a34](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We also have partnerships with leading pharmaceutical and technology companies, NVIDIA Corporation (NVIDIA), Lambda, Inc. (Lambda), Revolution Medicines, Inc. (RevMed), Jazz Pharmaceuticals Ireland Limited (Jazz Pharmaceuticals), and Bayer Healthcare LLC (Bayer)
- 支持 [ev_012474fd82b0ea19](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We have material partnership agreements with AbbVie Group Holdings Limited (AbbVie), Takeda Pharmaceuticals, U.S.A., Inc. (Takeda), and H. Lundbeck A/S (Lundbeck).
- 支持 [ev_3ad6e06af2f94748](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We also have partnerships with leading pharmaceutical and technology companies, NVIDIA Corporation (NVIDIA), Lambda, Inc. (Lambda), Revolution Medicines, Inc. (RevMed), Jazz Pharmaceuticals Ireland Limited (Jazz Pharmaceuticals), and Bayer Healthcare LLC (Bayer).
- 支持 [ev_aa67a7117df289a1](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we entered into a Collaboration and Option to License Agreement with AbbVie (AbbVie Collaboration Agreement), pursuant to which we apply our proprietary molecular superintelligence platform, together with our integrated high-throughput experimental capabilities

### pure_play: partial

公司描述为专注于AI药物发现平台，但没有分部收入明细，无法确认主题收入敞口比例；同时公司兼有自主研发管线和合作研究业务两块，业务并非单一。

- 支持 [ev_17a8a4ae08652fb5](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): a technology and clinical-stage life sciences company developing novel medicines using its proprietary molecular superintelligence platform
- 支持 [ev_a6c00e05d6b6573c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): we will need to transition from a company primarily focused on research and development and the performance of drug discovery on behalf of ourselves and our partners to a company that is also capable of commercializing its own drug products
- 缺口：分部收入拆分（合作研究 vs. 自主管线）
- 缺口：AI平台收入占总收入的比例
- 证伪条件：若未来收入主要来自非AI相关传统药物销售，则纯粹主题敞口减弱

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 4 条原文）。文件只披露了 IAM1363/IAM217/IAM-C1 的待审专利申请和商业秘密作为潜在壁垒，IAM217 和 IAM-C1 截至 2026-11-10 尚无已授权专利；文件未点名任何具体竞争对手，也未命名替代产品；供应链中公司自建"分子超级智能平台"（模型/软件节点），药物研发（设计节点）自主进行，制造则依赖第三方 CRO 和代工厂。

- 支持 [ev_08d528aff395d74c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): our molecular superintelligence platform has the potential to identify more promising molecules than traditional methods
- 支持 [ev_15a5b6afded8aa55](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): our ability to develop, manufacture, market and sell IAM1363, IAM217, and IAM-C1, and any future drug candidates
- 支持 [ev_27dff73c40aea233](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): our ability to develop, manufacture, market and sell IAM1363, IAM217, and IAM-C1, and any future drug candidates while avoiding infringement of third-party patents
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 4 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。地图：IAM 以分子超智能平台（Enchant、NeuralPLexer 及机器人实验室自动化）为核心产品，向 AbbVie、Takeda、Lundbeck、RevMed、Jazz、Bayer、NVIDIA 和 Lambda 等下游合作伙伴提供药物发现服务；上游关键投入为单一合同制造商（IAM1363 原料药，无备用供应商）、CRO 机构（临床试验）和云计算资源，其中大量制造集中于中国。结果与论点对照：Q3 2026 合作收入达 1140 万美元（同比增长 143%）主要来自 2026 年 Q1 新启动的 Takeda 合作，并达成一个里程碑，一致支持论点；但 Lundbeck 前九个月收入同比下降约 20%、AbbVie 4700 万美元在报告期内未确认任何收入，当期收入端不支持整体增长的论点。

- 支持 [ev_0a256de808274314](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Collaboration revenue was $11.4 million for the three months ended September 30, 2026, compared to $4.7 million for the three months ended September 30, 2025. This $6.7 million increase in collaboration revenue was primarily due to the progress in research program activities with Takeda, which commenced in the first quarter of 2026.
- 支持 [ev_cd6dd66ba3df7b4d](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): during the three months ended September 30, 2026, one success-based research milestone with Takeda was achieved.
- 反证 [ev_2e680300977da686](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): For the nine months ended September 30, 2026 and 2025, we recognized $5.3 million and $6.6 million, respectively, in revenue related to the Lundbeck Agreement.
- 反证 [ev_16ac4b9cef66eeca](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): For the three and nine months ended September 30, 2026, no revenue was recognized related to the AbbVie Agreements.

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。原文对反面案例的覆盖较为全面：供应链集中于中国、替代技术快速迭代、地缘政治（1260H 名单关联、百分之百药品关税）以及医保报销不确定性均有具体披露；四个维度均已受到压力测试。

- 反证 [ev_cfe6d95773f90ff5](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): A significant portion of our third-party manufacturing is concentrated with contract manufacturers located in, or affiliated with entities based in, China.
- 反证 [ev_3475f0e6fce644d9](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): If we were to need to find alternative manufacturing facilities it would significantly impact our ability to develop, obtain regulatory approval for or market our drug candidates, if approved.
- 反证 [ev_007a76ba57f9ae7c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Our ability to meet these service level and performance commitments depends on the continuous, effective, and reliable operation of our software, the underlying computational infrastructure, and third-party cloud and hardware providers on which that software depends
- 反证 [ev_2007545d14cf1621](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): The success of our drug candidates, if approved, depends on the availability of coverage and adequate reimbursement from third-party payors.
- 反证 [ev_d5869633e851c3f2](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): Coverage and reimbursement may be limited or unavailable in certain market segments for our drug candidates, if approved, which could make it difficult for us to sell any drug candidates profitably.
- 反证 [ev_725c82cfb7db135f](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): our estimates regarding our expenses, future revenue, capital requirements, anticipated cash runway and financial performance, including our ability to achieve or maintain profitability, and our need for and ability to obtain additional financing
- 反证 [ev_8bd6e2547e67382e](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): We also face competition from biotechnology companies based in the People’s Republic of China (China) that may develop, train, and deploy advanced computational models more rapidly or at lower cost given substantial government investment and access to large biological and clinical datasets.
- 反证 [ev_e48615d15b68a1b6](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): competing models, including open source and commercially available alternatives, are rapidly advancing. Our current benchmark positioning may not hold, and our differentiation could erode if competitors achieve comparable or superior performanc
- 反证 [ev_ff69a3ceaac6d92c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): advances in general-purpose or “frontier” AI applied to drug discovery and development
- 反证 [ev_a8d57b304401ac27](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): This would allow our competitors to create similar solutions with less development effort and time.
- 反证 [ev_be45c8a70099f353](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): n the 1260H List. This association could affect the perception of our business among third parties, and could delay or impede clinical trials and commercialization of our candidates.
- 反证 [ev_389f3024b637aa09](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): in July 2026, the U.S. government began imposing a tariff of up to 100% on the import of certain branded pharmaceutical drugs.
- 反证 [ev_f255b1009a3e1fe7](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): legislative and regulatory proposals in the United States that would restrict or disincentivize biopharmaceutical companies from contracting with certain foreign, including China-based or China-affiliated, manufacturers and service providers.
- 反证 [ev_7cb4aa38358b5f88](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): The rule further requires U.S. persons to obtain from certain foreign counterparties contractual commitments to refrain from engaging in subsequent transfers of sensitive personal data to entities located in China or with other specified links to China and other designated countries.
- 反证 [ev_06bb06cf25352f1a](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): export and import controls and economic sanctions could also adversely affect our supply chain.
- 证伪条件：Enchant 或 NeuralPLexer 在主流公开基准（如 CASP、PoseBusters）上被开源模型或中国竞争对手超越，且差距持续扩大
- 证伪条件：中国合同制造商因 BIOSECURE 类立法或制裁被迫退出，导致临床供应中断或转移成本超出现有资金承受能力
- 证伪条件：公司正式被列入 NDAA 1260H 名单，导致现有合作方终止协议
- 证伪条件：美国医保（Medicare/Medicaid）或私人保险商拒绝为其首个获批候选药物提供报销覆盖
- 证伪条件：公司在现有现金跑道耗尽前未能完成任何一条管线的 IND 申请或一期临床入组
- 证伪条件：通用前沿大模型（如 GPT 系列）推出药物发现专用版本，使大型制药合作方选择自研而非外包给 IAM

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026-11-19 的 10-Q 签名页显示 Thomas Miller（CEO）和 Michael Secora（CFO）均亲笔签署，确认在任；通道文件无未结调查或继任问题披露。

- 支持 [ev_99daf44768110c6c](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): By: /s/ Thomas Miller, Ph.D. Thomas Miller, Ph.D. Chief Executive Officer (Principal Executive Officer) Date: November 19, 2026
- 支持 [ev_f59bd55c83264cc1](https://www.sec.gov/Archives/edgar/data/1997038/000119312526468537/iam-20260930.htm) (primary-document): By: /s/ Michael Secora, Ph.D. Michael Secora, Ph.D. Chief Financial Officer (Principal Financial and Accounting Officer)

## IBIO · complete

审查记录：`state/serenity-reviews/IBIO-claudecli-3aabfb68e13b5fb4a1f8.json`

### supply_chain_map: partial

证据显示iBio是一家药物发现公司，拥有IBIO-600和IBIO-610两个临床阶段候选药物（靶向肥胖症），并与Astralbio签有许可协议（肌肉抑制素、激活素E、淀粉素）。可识别出上游为许可的知识产权和研发投入，下游为合作伙伴（Astralbio）。但证据包中缺乏对具体原料供应商、CDMO/CMO生产关系的描述，供应链图谱不完整。

- 支持 [ev_134b7379bf17f666](https://clinicaltrials.gov/study/NCT07487376) (clinicaltrials-gov): A Study to Evaluate the Safety, Tolerability, Pharmacokinetics, and Pharmacodynamics of a Single Dose of IBIO-600 in Overweight or Obese Adults
- 支持 [ev_284e9ecdb025afeb](https://clinicaltrials.gov/study/NCT07890870) (clinicaltrials-gov): A Study to Evaluate a Single Dose of IBIO-610 in Participant With Obesity.
- 支持 [ev_917906f6062a4e2e](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:ExclusiveLicenseAgreementWithAstralbioForAmylinMember 2026-08-27 2026-08-27
- 支持 [ev_60f1bc7bb25f9d24](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:CollaborativeRevenuesMember 2026-07-01 2026-09-30
- 缺口：具体CDMO/CMO合同制造商信息
- 缺口：原料药(API)供应商关系
- 缺口：下游患者群体或商业化渠道的具体描述
- 证伪条件：发现公司使用通用外包CRO/CDMO，无任何专有供应关系
- 证伪条件：产品管线全部终止，供应链关系不再存在

### chokepoint_evidence: unknown

iBio是一家早期阶段药物发现公司，处于Phase 1临床试验阶段。证据包中没有任何供应集中度、替代壁垒或关键投入品瓶颈的信息。肥胖症药物领域竞争者众多（GLP-1类药物已商业化），iBio不控制任何稀缺供应节点。仅凭AI相关性不足以通过此门。

- 反证 [ev_134b7379bf17f666](https://clinicaltrials.gov/study/NCT07487376) (clinicaltrials-gov): Highest listed phase: Phase 1. Overall status: RECRUITING. Start date: 2026-05-24
- 反证 [ev_284e9ecdb025afeb](https://clinicaltrials.gov/study/NCT07890870) (clinicaltrials-gov): Highest listed phase: Phase 1. Overall status: NOT_YET_RECRUITING. Start date: 2026-12
- 缺口：供应集中度数据（如全球供应商数量、市场份额）
- 缺口：替代品切换成本或时间证据
- 缺口：任何专有原料或平台技术的不可替代性证据
- 缺口：反证只是通用风险条款或记录字段，不是针对公司的直接反证
- 证伪条件：发现该公司拥有独特的不可替代的药物递送平台
- 证伪条件：发现某关键原料仅有极少数供应商且iBio控制其中之一

### customer_dependency: partial

XBRL标签显示存在客户集中度风险和合作收入，且有与Astralbio的多项独家许可协议。Q1 FY2027合作收入约107.5万美元。但证据包中没有具体披露客户名称、采用规模或设计胜出详情，仅有XBRL字段名称级别的信息。

- 支持 [ev_9df67b9cf32943c9](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): us-gaap:SalesRevenueNetMember us-gaap:CustomerConcentrationRiskMember 2026-07-01 2026-09-30
- 支持 [ev_60f1bc7bb25f9d24](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:CollaborativeRevenuesMember 2025-07-01 2025-09-30
- 支持 [ev_917906f6062a4e2e](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:ExclusiveLicenseAgreementWithAstralbioForActivinEMember 2025-04-21 2025-04-21
- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,075,000 for 2026-07-01 to 2026-09-30
- 缺口：Astralbio合作的具体条款、里程碑付款和商业化分成
- 缺口：除Astralbio外的其他客户或合作伙伴详情
- 缺口：下游药企对iBio管线的具体采用/承诺证据
- 证伪条件：Astralbio终止许可协议
- 证伪条件：发现合作收入为一次性款项而非持续关系

### pure_play: partial

iBio专注于药物发现领域，拥有针对肥胖症的IBIO-600和IBIO-610管线，以及与Astralbio的多个许可协议（肌肉抑制素、激活素E、淀粉素）。从管线来看主题集中于代谢/肥胖领域。但证据包缺乏分部收入或业务分部的明确描述，无法精确量化主题收入占比。作为准备阶段公司，收入极少，纯度评估主要依赖管线方向。

- 支持 [ev_134b7379bf17f666](https://clinicaltrials.gov/study/NCT07487376) (clinicaltrials-gov): A Study to Evaluate the Safety, Tolerability, Pharmacokinetics, and Pharmacodynamics of a Single Dose of IBIO-600 in Overweight or Obese Adults
- 支持 [ev_284e9ecdb025afeb](https://clinicaltrials.gov/study/NCT07890870) (clinicaltrials-gov): A Study to Evaluate a Single Dose of IBIO-610 in Participant With Obesity.
- 支持 [ev_917906f6062a4e2e](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:ExclusiveLicenseAgreementWithAstralbioForMyostatinMember 2025-01-28 2025-01-28
- 缺口：分部收入或业务分部的正式披露
- 缺口：AI药物发现平台技术的具体描述
- 缺口：非肥胖管线资产的详细说明以评估多元化程度
- 证伪条件：发现公司大部分资产或未来收入来自非AI/非药物发现业务
- 证伪条件：发现已出售或停止核心药物发现业务

### multi_node_control: unknown

证据包中没有任何信息表明iBio控制供应链中的两个或以上相连节点。公司是一家早期药物发现公司，拥有许可协议和临床候选药物，但没有垂直整合（如同时控制药物发现+生产+分销）的证据。许可协议将部分商业化权利授予了Astralbio，这反而表明公司并不控制下游。

- 反证 [ev_917906f6062a4e2e](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:ExclusiveLicenseAgreementWithAstralbioForAmylinMember 2026-08-27 2026-08-27
- 缺口：垂直整合生产或分销能力的证据
- 缺口：自有生产设施的描述
- 缺口：控制上游原料供应的证据
- 缺口：反证只是通用风险条款或记录字段，不是针对公司的直接反证
- 证伪条件：发现公司拥有自有GMP生产设施并直接控制临床试验供应链

### earnings_validation: unknown

作为准备阶段（Phase 1）公司，不以收入评判。关键指标：现金45,435,000美元（2026-09-30），季度运营现金流出-9,387,000美元（约每月313万美元），估算跑道约24.5个月，足以支撑下一阶段里程碑。R&D支出650万美元/季度与Phase 1临床试验计划一致。但净亏损-755万美元/季度，且历史上频繁进行股权融资（多次证券购买协议和ATM协议），稀释风险存在。标记为partial而非pass，因为缺乏对财务可持续性的管理层叙述性讨论。

- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 45,435,000 for as of 2026-09-30
- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -9,387,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 6,650,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -7,551,000 for 2026-07-01 to 2026-09-30
- 缺口：管理层对未来12-18个月资金充足性的讨论（going concern语言）
- 缺口：现金储备中短期投资的流动性详情
- 缺口：未来临床试验预算和里程碑时间表
- 缺口：引用不存在或原文无法匹配
- 证伪条件：going concern意见或审计师对持续经营能力的质疑
- 证伪条件：现金跑道低于12个月且无已落实的融资安排

### counter_thesis: partial

识别出以下反面论点：1）Phase 1阶段药物成功率极低（历史上约10%进入Phase 2），两个候选药物均处于最早期；2）肥胖症市场已被GLP-1类药物（Lilly、Novo Nordisk）主导，新进入者面临巨大竞争壁垒；3）公司历史上频繁通过股权融资稀释股东（2022、2023、2024、2025、2026年均有证券发行），尽管当前跑道约24.5个月（financingRisk为false），但长期稀释模式明显；4）市值仅5300万美元，流动性风险高；5）XBRL数据显示季度收入仅107.5万美元，远不足以覆盖运营支出。但证据包缺乏竞争格局和替代疗法的详细比较数据，counter分析不完整。

- 支持 [ev_134b7379bf17f666](https://clinicaltrials.gov/study/NCT07487376) (clinicaltrials-gov): A registry record shows the trial exists and its stage; it does not show results, approval or revenue
- 支持 [ev_9df67b9cf32943c9](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:SecuritiesPurchaseAgreement2026Member 2026-01-08 2026-01-08
- 支持 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,075,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_9df67b9cf32943c9](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): ibio:PreFundedWarrants2026Member ibio:SecuritiesPurchaseAgreement2026Member 2026-01-08
- 反证 [ev_d3c7121718573d2a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001420720.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 100,000, a change of +975.0%
- 缺口：肥胖症竞争格局详细分析（GLP-1对比IBIO-600/610作用机制差异）
- 缺口：IBIO-600/610的具体靶点和差异化机制描述
- 缺口：管理层对竞争定位和市场策略的讨论
- 缺口：机构持仓和内部人交易数据
- 证伪条件：Phase 1临床数据显示安全性或药代动力学未达标
- 证伪条件：GLP-1或其他肥胖药物覆盖iBio靶点，使差异化论点失效
- 证伪条件：主要合作伙伴Astralbio终止许可协议
- 证伪条件：现金消耗速度加快导致跑道缩短至12个月以下
- 证伪条件：Nasdaq最低市值或股价合规警告

### management_governance: unknown

证据包中缺乏管理层和治理的实质性信息。XBRL数据显示存在高管股票期权授予（ExercisePrice1.40，行权价1.40美元）和非雇员董事RSU授予（2026-10-14后续事项），以及2023年和2020年的综合股权激励计划，但没有CEO/CFO姓名、任期、背景或任何治理问题的信息。无法评估领导层连续性或治理质量。

- 支持 [ev_60f1bc7bb25f9d24](https://www.sec.gov/Archives/edgar/data/1420720/000142072026000036/ibio-20260930x10q.htm) (primary-document): srt:ExecutiveOfficerMember us-gaap:ShareBasedPaymentArrangementEmployeeMember ibio:StockOptionIssuanceEmploymentInducementGrantMember
- 缺口：CEO/CFO姓名、任期和行业背景
- 缺口：董事会独立性和组成
- 缺口：管理层变动历史
- 缺口：任何正在进行的调查或诉讼详情
- 缺口：公司治理评级或机构投票建议
- 证伪条件：发现SEC执法行动或重大内部控制缺陷
- 证伪条件：发现CEO/CFO近期离职且无继任计划
- 证伪条件：发现重大关联交易或利益冲突

## IMTX · complete

审查记录：`state/serenity-reviews/IMTX-claudecli-2a4b8adac93b1e92ee4c.json`

### supply_chain_map: unknown

证据显示Immatics的产品为靶向PRAME的TCR T细胞疗法（IMA203CD8细胞治疗）和TCR双特异性分子（IMA402 TCER），下游为黑色素瘤、卵巢癌等实体瘤患者。但证据中未披露上游原材料供应商、制造合作方或关键物料的具体供应关系，供应链上游不完整。

- 支持 [ev_bb2b3f4ad149d97b](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016136/dp255472_6k.htm) (primary-document): the Company announced updated clinical trial data from its ongoing phase 1b study with IMA402 PRAME TCR bispecific (TCER ® ) in a heavily pretreated patient population
- 支持 [ev_8e5bffae725dc44b](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016061/dp255331_6k.htm) (primary-document): In 20 patients with gynecologic cancers (ovarian and uterine cancer) treated at clinically relevant dose levels
- 缺口：上游原材料与关键物料供应商披露
- 缺口：制造合作伙伴或CDMO关系
- 缺口：物料供应集中度与替代性数据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现关键制造外包给单一CDMO且无备选方案
- 证伪条件：慢病毒载体或T细胞采集等关键上游物料出现供应瓶颈

### chokepoint_evidence: unknown

Immatics是临床阶段生物技术公司，非半导体/AI基础设施供应链企业。证据中未见任何供应集中度或替代壁垒的具体数据。PRAME靶点和TCR技术平台可能具有差异化，但证据中未量化竞争格局或供应瓶颈。

- 缺口：PRAME靶向TCR疗法领域的竞争者数量和市场集中度
- 缺口：TCR发现平台的技术壁垒或专利保护数据
- 缺口：替代疗法的开发周期与转换成本
- 证伪条件：多家竞争者拥有类似PRAME TCR疗法且进入同期临床阶段
- 证伪条件：靶点PRAME被证明非独特，其他免疫疗法可轻易替代

### customer_dependency: unknown

公司处于临床准备阶段，尚无商业化产品，因此无客户收入或采购关系可引用。证据仅显示临床试验入组患者，未见任何商业合作伙伴或下游客户的正式采购/使用披露。

- 缺口：商业客户或合作伙伴的正式采购/许可协议
- 缺口：医院或支付方的采纳意向数据
- 缺口：任何合作开发协议的财务条款
- 证伪条件：产品获批后主要市场支付方拒绝纳入报销目录
- 证伪条件：关键适应症中竞争疗法率先获批并锁定市场份额

### pure_play: unknown

证据显示Immatics所有已披露管线均聚焦于PRAME靶向TCR免疫疗法，包括细胞治疗（IMA203CD8）、双特异性分子（IMA402）和液体活检伴随诊断，高度集中于单一治疗方向。但因公司无收入，无法用收入占比量化主题暴露度。

- 支持 [ev_bb2b3f4ad149d97b](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016136/dp255472_6k.htm) (primary-document): IMA402 PRAME TCR bispecific (TCER ® ) in a heavily pretreated patient population with a median of three prior lines of therapy
- 缺口：收入分部数据（公司尚无商业收入）
- 缺口：非PRAME管线或非TCR业务的占比信息
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司大量资源转向非PRAME或非肿瘤领域，稀释主题集中度

### multi_node_control: unknown

证据表明Immatics在同一PRAME靶向治疗链上拥有多种模式：自体TCR T细胞疗法（IMA203CD8）、TCR双特异性分子（IMA402）以及专有液体活检PRAME伴随诊断。这构成了'诊断选患者→治疗'的两个连接节点，但尚未商业化验证这些节点的协同控制力。

- 缺口：诊断与治疗节点之间商业化协同的具体证据
- 缺口：制造环节是否自有或外包的信息
- 缺口：节点间排他性或锁定效应的数据
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：伴随诊断被第三方标准化测试替代，丧失患者筛选控制权
- 证伪条件：制造完全外包导致无法控制供应链关键节点

### earnings_validation: unknown

公司处于preparation阶段（Phase 3），无商业收入属正常情况。smallCapContext显示现金$345.9M、月度消耗$14.72M、跑道约23.5个月，表明可资助下一里程碑。但证据中的6-K仅为封面页，未包含具体财务数字可供引用。Q3 2026财报已发布但详细数据不在证据包中。

- 缺口：Q3 2026实际现金余额、运营费用和净亏损的具体数字
- 缺口：未来12个月资金需求的详细分解
- 缺口：任何合作里程碑付款或授权收入的披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：实际现金余额大幅低于smallCapContext数据，跑道不足12个月
- 证伪条件：Phase 3 SUPRAME试验费用超预期导致烧钱速度骤增

### counter_thesis: unknown

主要反面论点已部分识别：临床失败风险（Phase 3尚在招募中）、竞争替代风险、以及预期商业化前持续亏损。跑道>12个月（约23.5个月），融资风险较低，但Phase 3试验耗资巨大可能加速消耗。证据中公司自身也明确警示了前瞻性声明的不确定性。但缺乏竞品管线、定价压力和地缘政治风险的具体数据。

- 支持 [ev_76f8c72e41670651](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016061/dp255331_6k.htm) (primary-document): These forward-looking statements are based upon estimates and assumptions that, while considered reasonable by Immatics and its management, are inherently uncertain
- 支持 [ev_b8cab158dc0b2695](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016061/dp255331_6k.htm) (primary-document): All the scientific and clinical data presented within this report are – by definition prior to completion of the clinical trial and a clinical study report – preliminary in nature
- 支持 [ev_c2026176b28de31c](https://clinicaltrials.gov/study/NCT06743126) (clinicaltrials-gov): SUPRAME-ACTengine® IMA203 vs. Investigator's Choice of Treatment in Previously Treated, Unresectable or Metastatic Cutaneous Melanoma
- 缺口：竞争对手PRAME靶向疗法或替代免疫疗法的管线对比
- 缺口：预期定价与支付方报销风险分析
- 缺口：欧洲/美国监管路径差异对审批时间的影响
- 缺口：PRAME表达异质性对可及患者群体规模的限制
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Phase 3 SUPRAME试验未达到主要终点
- 证伪条件：竞争性PRAME疗法或其他TCR疗法率先获批
- 证伪条件：关键安全信号在更大样本中出现
- 证伪条件：PRAME-high患者比例低于预期，大幅缩小可及市场
- 证伪条件：制造成本过高导致商业化不可行

### management_governance: partial

证据中显示CEO Harpreet Singh在多份6-K文件上签字，治理结构可追溯。但证据包中未包含完整的治理信息（董事会构成、独立董事比例、关键管理层变动历史、薪酬结构等），无法做全面评估。

- 支持 [ev_b8cab158dc0b2695](https://www.sec.gov/Archives/edgar/data/1809196/000095010326016061/dp255331_6k.htm) (primary-document): By: /s/ Harpreet Singh Name: Harpreet Singh Title: Chief Executive Officer
- 支持 [ev_6fa9a292fb64622d](https://www.sec.gov/Archives/edgar/data/1809196/000119312526454401/immatics_n.v._6-k_q3_26.htm) (primary-document): by: /s/ Harpreet Singh Harpreet Singh Chief Executive Officer
- 缺口：董事会构成与独立董事比例
- 缺口：关键管理层变动历史与继任计划
- 缺口：高管薪酬结构与激励机制
- 缺口：任何未决调查或治理争议的披露
- 证伪条件：发现未披露的关键管理层离职或内部调查
- 证伪条件：董事会独立性不足或存在利益冲突

## IQV · complete

审查记录：`state/serenity-reviews/IQV-claude-228dd4b82209e8b30942.json`

### supply_chain_map: partial

上游供应商（数据供应商、试剂供应商、交通运输商等）有提及，三大业务线（TAS、R&DS、CS&MS）的产品结构清晰，下游客户明确为生物制药公司。但证据中缺乏具体命名的客户关系或供应商名称，供应链节点之间的具体依赖程度未量化。

- 支持 [ev_7d00299c71787951](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): we depend on third parties for support services to our business. Such support services include, but are not limited to, third- party transportation providers, suppliers of drugs for patients participating in clinical trials, suppliers of kits for use in our clinical trial laboratories business, suppliers of reagents for use in our testing equipment
- 支持 [ev_df28dd69707fdd45](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Technology & Analytics Solutions provides mission critical information, technology solutions and real world insights and services to the Company’s life science clients. Research & Development Solutions, which primarily serves biopharmaceutical customers, provides outsourced clinical research and clinical trial related services.
- 支持 [ev_32912c5be3ead7da](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Total revenues $ 6,626 $ 8,896 $ 788 $ 16,310
- 缺口：具体命名的上游数据供应商
- 缺口：具体命名的下游客户及合同金额
- 缺口：各节点的市场集中度数据
- 证伪条件：若单一客户收入占比超过10%则可确认集中依赖
- 证伪条件：若数据供应商集中于少数几家则可确认上游瓶颈

### chokepoint_evidence: fail

10-K明确披露'进入壁垒极少'，并点名列出大量直接竞争对手（ICON、Parexel、PPD/Thermo Fisher、Syneos Health等），且AI技术进步可能使客户绕过IQV直接在内部完成同类工作。这三点共同构成对瓶颈地位的直接否定。

- 反证 [ev_90abee258b62e2ec](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): There are few barriers to entry for companies considering offering any one or more of the services we offer.
- 反证 [ev_3d5542865eea401b](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Some of our larger competitors include ICON plc, Parexel International Corporation, Pharmaceutical Product Development, Inc. (part of Thermo Fisher Scientific Inc.), and Syneos Health, among others.
- 反证 [ev_11ece7fa39749fb3](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): If customers are able to obtain comparable insights through alternative AI‑enabled solutions, develop such capabilities internally, or shift spending toward lower‑cost providers, demand for certain of our services and offerings could decline
- 缺口：任何证明IQV在某一节点具有垄断或双寡头地位的市场份额数据
- 缺口：客户重新认证替代供应商所需的时间或成本
- 证伪条件：若IQV在某关键数据集或监管认证节点拥有>50%全球份额，可推翻
- 证伪条件：若存在多年独家合同锁定条款，可推翻

### customer_dependency: partial

2025年总收入达163亿美元，剩余绩效义务积压约342亿美元，显示客户群广泛且有长期合同支撑。但无单一客户超过总收入10%，且证据中未披露任何具体命名客户的采用案例或合同细节，仅能确认收入规模而无法确认具体依赖关系。

- 支持 [ev_addce00265bbd85f](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): approximately $ 34.2 billion of revenues are expected to be recognized in the future from remaining performance obligations.
- 支持 [ev_32912c5be3ead7da](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Total revenues $ 6,626 $ 8,896 $ 788 $ 16,310
- 反证 [ev_8ffe44924c457ed7](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): No individual customer represented 10% or more of total revenues for the years ended December 31, 2025, 2024 and 2023.
- 缺口：具体命名的大客户及其采用产品/服务的案例
- 缺口：主要客户的合同续签率或客户流失率数据
- 缺口：Top 10客户的收入集中度
- 证伪条件：若出现大型生物制药客户终止合同或转向竞争对手的披露，则客户依赖度进一步下降

### pure_play: pass

IQV三个业务板块（TAS、R&DS、CS&MS）全部服务于生命科学和生物制药客户，2025年总收入163亿美元均来自同一主题（制药服务和数据分析）。尽管按服务类型存在多元化，但主题敞口高度集中于医药行业，符合主题纯粹性要求。

- 支持 [ev_dec2209067ff1aa3](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Technology & Analytics Solutions provides mission critical information, technology solutions and real world insights and services to the Company’s life science clients. Research & Development Solutions, which primarily serves biopharmaceutical customers, provides outsourced clinical research and clinical trial related services. Contract Sales & Medical Solutions provides health care provider (including contract sales) and patient engagement services to both biopharmaceutical customers and the broader healthcare market.
- 支持 [ev_d83ebf6b13f5714b](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Revenues Technology & Analytics Solutions $ 6,626 $ 6,160 $ 5,862 Research & Development Solutions 8,896 8,527 8,395 Contract Sales & Medical Solutions 788 718 727 Total revenues 16,310 15,405 14,984
- 证伪条件：若IQV进入非医药行业收购并形成重大收入来源，则纯粹性受损

### multi_node_control: partial

IQV在制药价值链上横跨数据分析（TAS）、临床研究外包（R&DS）和合同销售（CS&MS）三个环节，这些确实属于相互关联的节点。但证据未显示IQV在上述节点中具有控制性地位或独家能力——它只是在各节点提供服务，而非控制这些节点的物理资产或关键投入。

- 支持 [ev_63b9e2d90f74fd13](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): The Company is managed through three reportable segments, Technology & Analytics Solutions, Research & Development Solutions and Contract Sales & Medical Solutions.
- 支持 [ev_d83ebf6b13f5714b](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Revenues Technology & Analytics Solutions $ 6,626 $ 6,160 $ 5,862 Research & Development Solutions 8,896 8,527 8,395 Contract Sales & Medical Solutions 788 718 727 Total revenues 16,310 15,405 14,984
- 反证 [ev_90abee258b62e2ec](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): There are few barriers to entry for companies considering offering any one or more of the services we offer.
- 缺口：证明在至少两个节点具有控制性市场份额或独家技术能力的数据
- 缺口：节点间的垂直整合协同效应的具体量化证据
- 证伪条件：若竞争对手可以分别在各节点提供可替代服务，则多节点控制论点不成立

### earnings_validation: pass

2026年10月27日发布的10-Q提供了2026年Q3实际业绩：收入44.28亿美元（同比增长8.0%），净利润3.52亿美元，前九个月收入129.47亿美元、净利润8.85亿美元。2025年全年收入163.10亿美元，均为有日期的实际已审计/已报告财务数据，支持论文中收入增长和盈利能力的假设。

- 支持 [ev_bb5d2eac3fc44f99](https://www.sec.gov/Archives/edgar/data/1478242/000162828026067646/iqv-20260930.htm) (primary-document): Revenues $ 4,428 $ 4,100 $ 12,947 $ 11,946
- 支持 [ev_6401c5c4937f6f35](https://www.sec.gov/Archives/edgar/data/1478242/000162828026067646/iqv-20260930.htm) (primary-document): Net income attributable to IQVIA Holdings Inc. $ 350 $ 331 $ 880 $ 846
- 支持 [ev_32912c5be3ead7da](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Total revenues $ 6,626 $ 8,896 $ 788 $ 16,310
- 证伪条件：若下季度收入出现同比下滑或积压订单大幅减少，则盈利验证需重新评估

### counter_thesis: partial

证据中确实包含多条具体的反论点：（1）AI工具可使客户内部化IQV提供的数据分析和洞察服务；（2）大型科技公司（有资金、技术和品牌）可进入该市场；（3）行业整合导致下游客户可能自建信息服务能力；（4）数据隐私法规的不确定性可能限制跨境数据流通。但证据中缺乏地缘政治压力分析、估值压力测试和管理层对这些风险的量化响应措施。

- 支持 [ev_95a3bcab6ce1e000](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): If customers are able to obtain comparable insights through alternative AI‑enabled solutions, develop such capabilities internally, or shift spending toward lower‑cost providers, demand for certain of our services and offerings could decline, pricing pressure could increase, and our margins and growth prospects could be adversely affected.
- 支持 [ev_e207de31824b4d14](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): Large technology companies with substantial resources, technical expertise and greater brand power could also decide to enter or further expand in the markets where our business operates and compete with us.
- 支持 [ev_045f6ffd28f0f4ce](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): shift of business to a competitor or internal resources
- 反证 [ev_addce00265bbd85f](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): approximately $ 34.2 billion of revenues are expected to be recognized in the future from remaining performance obligations.
- 缺口：地缘政治风险分析（如数据本地化要求对跨境业务的影响）
- 缺口：估值倍数与同行对比的压力测试
- 缺口：生物制药客户研发预算削减对积压订单影响的量化分析
- 证伪条件：若出现大客户终止合同并转向内部AI能力或竞争对手的具体披露
- 证伪条件：若积压订单取消率大幅上升
- 证伪条件：若监管机构对跨境健康数据传输实施禁令

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。年报（截至2025年12月31日）由CEO Ari Bousbib与CFO Ronald E. Bruehlman共同签署，内部控制有效性已经PwC确认，领导层在任；各段落均未披露任何政府、监管或董事会调查，亦无CEO/CFO/董事会主席职位空缺或继任未定情况；三名部门级高管于2026年11-12月公开市场出售股票，均未标注10b5-1计划，作为其他治理事项记录。

- 支持 [ev_b1440ec26b43db44](https://www.sec.gov/Archives/edgar/data/1478242/000162828026008322/iqv-20251231.htm) (primary-document): /s/ Ari Bousbib /s/ Ronald E. Bruehlman Ari Bousbib Ronald E. Bruehlman Chairman and Chief Executive Officer Executive Vice President and Chief Financial Officer

## IRD · complete

审查记录：`state/serenity-reviews/IRD-claude-e8e99e43cf76dabde8b3.json`

### supply_chain_map: partial

可以部分绘制供应链：上游依赖合同制造商和意大利单一药物原料供应商；公司产品为基因治疗和眼科药物；下游通过Viatris许可协议商业化RYZUMVI。但缺乏对基因治疗载体（AAV）供应商的具体披露，供应链细节不完整。

- 支持 [ev_42ad18da69eff0b2](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): we presently rely on one supplier in Italy for the drug substance for PS
- 支持 [ev_e68deb0fdb42dad6](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): some raw materials are available only from a single source or only one supplier has been identified, even in instances where multiple sources exist
- 支持 [ev_2c31f13f9ca07b28](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): We have one product, RYZUMVI®, approved for sale that is generating royalties based on sales by Viatris
- 缺口：AAV载体供应商的具体名称和集中度
- 缺口：基因治疗生产所需关键原材料的详细供应商清单
- 缺口：下游患者群体规模和地域分布数据
- 证伪条件：发现公司已实现完全垂直整合的内部生产能力
- 证伪条件：发现关键原材料有多个可替代供应商且切换成本极低

### chokepoint_evidence: unknown

IRD（Opus Genetics）是一家临床阶段基因治疗公司，不具备供应链瓶颈特征。公司本身依赖单一来源供应商，是瓶颈的下游受害方而非控制方。没有证据表明公司在任何关键节点拥有供应集中度或替代壁垒。

- 缺口：公司控制的具有高供应集中度的关键节点
- 缺口：替代供应商进入的时间和成本壁垒
- 缺口：公司在某一领域的全球市场份额数据
- 证伪条件：发现公司的某项专有技术或平台是整个基因治疗行业的必要投入且无法替代

### customer_dependency: partial

Viatris是RYZUMVI的独家商业化合作伙伴，产生版税收入，但Processa已终止RX-3117许可协议。基因治疗管线尚在临床阶段，无终端客户采用证据。仅有一个活跃的许可合作关系。

- 支持 [ev_2c31f13f9ca07b28](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): We have one product, RYZUMVI®, approved for sale that is generating royalties based on sales by Viatris
- 反证 [ev_2030ea7e3c856f48](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): On June 27, 2025, Processa notified the Company that it would not be developing RX-3117 and terminated the Processa License Agreement, effective October 25, 2025
- 缺口：Viatris的RYZUMVI具体销售额和增长趋势
- 缺口：基因治疗管线的潜在客户或合作伙伴意向
- 缺口：RYZUMVI的市场渗透率和处方医生数量
- 证伪条件：Viatris终止RYZUMVI许可协议
- 证伪条件：发现RYZUMVI销售额持续大幅下降

### pure_play: pass

公司仅有一个运营部门，完全专注于视觉健康和基因治疗领域。所有管线（LCA5、BEST1、RHO、MERTK等）及已获批产品RYZUMVI均围绕眼科适应症，属于纯粹的眼科基因治疗公司。

- 支持 [ev_da9287bdc1785794](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): The Company’s Chief Executive Officer views the Company’s operations and manages its business in one operating segment, which is the business of development of products related to vision performance and health
- 证伪条件：公司进入与视觉健康无关的治疗领域且该领域收入占比超过30%

### multi_node_control: unknown

无证据表明公司控制两个或以上相连的供应链节点。公司依赖外部合同制造商和分析实验室，仅拥有知识产权和临床开发能力，不具备垂直整合特征。

- 缺口：公司在供应链多个环节的自有生产能力
- 缺口：纵向整合的具体证据（如自有AAV生产设施）
- 证伪条件：发现公司建立了内部GMP生产设施并同时控制载体设计和生产

### earnings_validation: partial

临床阶段公司，亏损预期合理。截至2026年9月30日现金$89.0M，九个月经营活动现金流出$38.7M（年化约$51.6M），现金跑道约20个月。公司声称现金足以支持运营，但净亏损$120.1M（含$72.1M非现金项目）。有融资活动补充现金，但持续依赖外部融资。

- 支持 [ev_aa68e07933bed0b3](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): Cash and cash equivalents $ 88,974 $ 45,091
- 支持 [ev_adebfbf0084f9fef](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): cash used in operating activities of $38.7 million was attributable to a net loss of $120.1 million , partially offset by non-cash expense of $78.6 million
- 反证 [ev_76667ce050aaf7ff](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): As of September 30, 2026, we had an accumulated deficit of $308.7 million
- 缺口：公司对现金跑道的具体预期时间（如足够到哪一年）
- 缺口：RYZUMVI的具体版税收入金额
- 缺口：未来12个月的资本需求详细预测
- 缺口：未在原文中找到引用：our net loss was $46.5 million and $120.1 million for the th
- 证伪条件：现金余额降至不足12个月经营支出且无已确认融资渠道
- 证伪条件：关键临床试验失败导致管线价值归零

### counter_thesis: partial

已识别部分风险：Processa终止合作、累计亏损$308.7M、依赖持续融资、单一来源供应商风险。但缺乏对竞争格局（其他IRD基因治疗公司如Spark/Roche）、基因治疗定价和报销风险、以及估值合理性的系统性压力测试。

- 支持 [ev_2030ea7e3c856f48](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): On June 27, 2025, Processa notified the Company that it would not be developing RX-3117 and terminated the Processa License Agreement, effective October 25, 2025
- 支持 [ev_42ad18da69eff0b2](https://www.sec.gov/Archives/edgar/data/1228627/000114036126009247/ef20060643_10k.htm) (primary-document): we presently rely on one supplier in Italy for the drug substance for PS
- 支持 [ev_a10818336af6e432](https://www.sec.gov/Archives/edgar/data/1228627/000162828026072697/ird-20260930.htm) (primary-document): we expect to finance our cash needs through a combination of equity, debt and alternative financings as well as through collaborations, strategic alliances and licensing arrangements
- 缺口：竞争对手在同一适应症的临床进展对比
- 缺口：基因治疗定价和商业保险覆盖风险分析
- 缺口：估值与同类公司的对比
- 缺口：FDA审批风险的具体量化
- 证伪条件：竞争对手在LCA5或BEST1适应症获批上市
- 证伪条件：基因治疗报销政策发生不利变化
- 证伪条件：关键临床试验未达到主要终点
- 证伪条件：无法在现金耗尽前完成融资导致被迫稀释或停止试验

### management_governance: partial

按 Serenity 规则：一手材料尚未证明领导层连续。原文确认 George Magrath 于2026年10月21日以CEO身份签署文件，CEO在任；CFO身份在所有段落中均未出现，无法确认在任，故连续性不完整。首席科学与开发官（非CEO/CFO/董事长）于2026年10月19日离任，无继任问题。无开放性调查披露。

- 支持 [ev_12224138f64bce3d](https://www.sec.gov/Archives/edgar/data/1228627/000114036126040377/ef20084050_8k.htm) (primary-document): Dr. George Magrath Chief Executive Officer
- 支持 [ev_048b243c2e37a9af](https://www.sec.gov/Archives/edgar/data/1228627/000114036126040377/ef20084050_8k.htm) (primary-document): By: /s/ George Magrath Dr. George Magrath Chief Executive O
- 缺口：CFO（或同等职务）的姓名及在任状态在所有段落中均未出现
- 缺口：董事长身份未披露

## IRTC · complete

审查记录：`state/serenity-reviews/IRTC-claude-f303a42d0bcbae612b93.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图谱：上游依赖合同制造商提供 Zio 贴片电路板、多个单一来源的 ASIC/密封件/聚合物膜/黏合外壳组件及 BioIntelliSense 技术许可，核心产品为搭载 FDA 批准深度学习算法的 Zio monitor 与 Zio AT（及2026年10月收购的 VitalConnect AI 平台），下游付款方为商业险公司（约52%）、CMS（约24-26%）和直接采购的医疗机构（约16-17%）。全部已报告财务数字——2025年全年收入7.471亿美元同比+26%、2026年前九个月6.452亿美元+20%、累计1400万份患者报告、三大客户群均实现新账户增长——均由服务量提升和新客户扩张驱动，与"AI产品采用推动收入与客户增长"的命题一致，原文无矛盾数据，仅利息、税项等与命题无关。

- 支持 [ev_13adbc8864984c85](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Technology License Agreement (the “License Agreement”) that we entered into with BioIntelliSense, Inc. (“BioIS”) during the third quarter of 2024
- 支持 [ev_584ebb1b003ab229](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): We currently manufacture our iRhythm ACM Systems, including the Zio monitor System and Zio AT System, in our leased facility in Cypress, California.
- 支持 [ev_8d0d3a2078cb0cd8](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): VitalConnect's platform combines the FDA-cleared VitalPatch along with proprietary AI-powered algorithms, and cloud-based workflow solutions to enable patient monitoring.
- 支持 [ev_6207598246b47cca](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): We receive revenue for the iRhythm Services primarily from third-party payors, which include commercial payors and government agencies, such as the CMS.
- 支持 [ev_70574a69d072fe9b](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): During the year ended December 31, 2025, we received approximately 24% of our total revenue from the Medicare program through CMS.
- 支持 [ev_1e16036548f40579](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): The remainder of our revenue comes from healthcare institutions, which are typically hospitals or private physician practices, who purchase the iRhythm Services from us directly.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒。公司自有专利（59 项美国专利）覆盖 iRhythm ACM 系统的设计、制造和使用，构成对竞争者的替代壁垒（company_controls）；同时依赖第三方许可软件和第三方 AI 模型，属于上游依赖（company_depends）。自主执行的环节包括：iRhythm ACM 系统的设计（持有专利）、部分 AI/软件自研（建入产品）、以及 iRhythm Services 的服务交付；第三方提供 AI 模型和授权软件（model_software inHouse false）。

- 支持 [ev_1bff8cea40d99171](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Our patents and patent applications are directed to covering key aspects of the design, manufacture, and use of our iRhythm Services, including our iRhythm ACM Systems.
- 支持 [ev_56259d4f9433f0db](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): we owned, or retained an exclusive license to, 59 issued patents from the U.S. Patent Office
- 支持 [ev_fdc835b6f8d631a0](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): While there are barriers that would challenge new entrants or existing competitors from developing products that compete directly with the devices we sell or the devices used in our Company Offerings, these barriers can be overcome.
- 反证 [ev_8cdf01135c5cb1ed](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): BardyDx’s Carnation Ambulatory Monitor patch infringes five of the Company's patents
- 反证 [ev_1ce86e93a81e6d68](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Welch Allyn filed a second amended complaint adding additional patent claims
- 反证 [ev_761713adfb1fdfc2](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): We currently rely on or incorporate, and will in the future rely on or incorporate, technology that we license from third parties, including software, into our solutions.
- 反证 [ev_3986a217d6644cd9](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): the integration of third-party AI models with our platform relies on certain safeguards implemented by the third-party developers of the underlying AI models
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了 Zio 服务的实际付款客户及大量收入数字：2025 年总收入 7.47 亿美元，其中合约第三方付款方 3.92 亿、CMS 1.79 亿、医疗机构 1.26 亿，均为正在付费使用的客户，属于明确的采用证据；合作方面仅有一项未点名第三方的次代 Afib 筛查开发协议，不涉及付款或实际使用；另需注意 CMS 收入集中度约 24%、应收账款集中度 20%，以及第三方账单商网络安全事件导致的回款延迟风险。

- 支持 [ev_5159cb7dda05b9dd](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Contracted third-party payors $ 392,234 52 % 311,605 53 % $ 267,195 54 %
- 支持 [ev_9d8e4ad1d12e7d7f](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Centers for Medicare and Medicaid 179,350 24 % 142,389 24 % 122,414 25 %
- 支持 [ev_0791cb0bca373d98](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Healthcare institutions 125,613 17 % 95,115 16 % 71,001 14 %
- 支持 [ev_54a92f10937b3642](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Total $ 747,138 $ 591,839 $ 492,681
- 支持 [ev_9e9309285e5c1ed1](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Certain of the Company’s customers pay the Company directly for the Zio LTCM Service upon patient registration or shipment of devices.
- 支持 [ev_89136e585258965b](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): The majority of our revenue is derived from the provision of our iRhythm Services to customers in the United States.
- 支持 [ev_88c60414a0dd1b31](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): We have entered into a development and collaboration agreement in the past to develop certain next-generation Afib screening, detection, or monitoring devices to enhance our Company Offerings, which could involve combining our technology platforms and capabilities with those of a third party

### pure_play: partial

材料展示心脏监测服务业务及按支付方划分的收入，但没有按产品或业务线完整拆分收入，无法确定该主题占总收入的比例。

- 支持 [ev_9725ea5abb483f52](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): Certain of the Company’s customers pay the Company directly for the Zio LTCM Service upon patient registration or shipment of devices.
- 支持 [ev_0cc0fb1ae107e139](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): The Company disaggregates revenue from contracts with customers by payor type.
- 缺口：心脏监测服务占总收入比例
- 缺口：其他产品、服务及业务线收入拆分
- 证伪条件：披露显示心脏监测业务仅占收入较小比例

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design、service）不足两个或互不相连。公司自有专利（59 项美国专利）覆盖 iRhythm ACM 系统的设计、制造和使用，构成对竞争者的替代壁垒（company_controls）；同时依赖第三方许可软件和第三方 AI 模型，属于上游依赖（company_depends）。自主执行的环节包括：iRhythm ACM 系统的设计（持有专利）、部分 AI/软件自研（建入产品）、以及 iRhythm Services 的服务交付；第三方提供 AI 模型和授权软件（model_software inHouse false）。

- 支持 [ev_1bff8cea40d99171](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Our patents and patent applications are directed to covering key aspects of the design, manufacture, and use of our iRhythm Services, including our iRhythm ACM Systems.
- 支持 [ev_50908b47c0ed2993](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): AI technologies, which we are increasingly building into our products and services
- 支持 [ev_0e0c10e28fcebe8a](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): the methods we employ to deliver our iRhythm Services
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design、service）不足两个或互不相连

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图谱：上游依赖合同制造商提供 Zio 贴片电路板、多个单一来源的 ASIC/密封件/聚合物膜/黏合外壳组件及 BioIntelliSense 技术许可，核心产品为搭载 FDA 批准深度学习算法的 Zio monitor 与 Zio AT（及2026年10月收购的 VitalConnect AI 平台），下游付款方为商业险公司（约52%）、CMS（约24-26%）和直接采购的医疗机构（约16-17%）。全部已报告财务数字——2025年全年收入7.471亿美元同比+26%、2026年前九个月6.452亿美元+20%、累计1400万份患者报告、三大客户群均实现新账户增长——均由服务量提升和新客户扩张驱动，与"AI产品采用推动收入与客户增长"的命题一致，原文无矛盾数据，仅利息、税项等与命题无关。

- 支持 [ev_b2424f9c61a65fb3](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Revenue increased by $155.3 million, or 26%, to $747.1 million during the year ended December 31, 2025, as compared to $591.8 million during the year ended December 31, 2024.
- 支持 [ev_0cc6589f6d9fa36a](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): The increase in revenue was primarily attributable to increases in the volume of iRhythm Services resulting from increased demand.
- 支持 [ev_b61fc37c51b0fb26](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): Zio AT as a proportion of our total revenue volume grew significantly compared to the prior year primarily as a result of new customer account growth.
- 支持 [ev_ffa34229970b7b14](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): Revenue, net increased by $28.7 million, or 15%, to $221.6 million during the three months ended September 30, 2026, as compared to $192.9 million during the three months ended September 30, 2025.
- 支持 [ev_be3f530cf5de9da1](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): Revenue, net increased by $106.9 million, or 20%, to $645.2 million during the nine months ended September 30, 2026, as compared to $538.2 million during the nine months ended September 30, 2025.
- 支持 [ev_c0c9dd00163d8045](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): total revenue volume for both Zio monitor and Zio AT grew, compared to the prior year, resulting from existing and new account growth within our third-party payors, CMS, and healthcare institutions customer groups.
- 支持 [ev_419553813952f362](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): we have provided the iRhythm Services via more than 14 million patient reports and have collected over 3 billion hours of curated heartbeat data.
- 支持 [ev_f14f8583b64899cf](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): On October 5, 2026, we completed the acquisition of Vital Connect, Inc., a Delaware corporation ("VitalConnect"), with VitalConnect becoming our indirect wholly-owned subsidiary.

### counter_thesis: partial

材料提供了供应集中、开发合作终止及专利诉讼等具体反面路径，但需求、替代、地缘政治和估值尚未充分量化；专利诉讼仍在进行，结果未定。

- 支持 [ev_93ac06288c3a2247](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): The Company relies on single-source vendors to supply some of its disposable housings, instruments and other materials used to manufacture the Zio patches and the adhesive that binds the Zio patch to a patient’s body.
- 反证 [ev_f1965827a587649e](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): During the year ended December 31, 2025, we formally terminated the Development Collaboration Agreement with Verily, including our obligation to make further milestone payments.
- 反证 [ev_2568e4210e383051](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): In the second quarter of 2025, we recorded an impairment charge of $2.5 million associated with capitalized internal-use software in development relating to the Zio Watch with our clinically integrated ZEUS system.
- 反证 [ev_9fc7b82cd0194435](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000011/irtc-20251231.htm) (primary-document): On June 11, 2025, BardyDx filed a second amended complaint alleging that its Zio monitor infringes four of BardyDx’s patents.
- 缺口：竞争产品替代率及转换成本
- 缺口：需求、报销变化及地缘风险的量化影响
- 缺口：估值及市场预期
- 缺口：诉讼进展与潜在财务影响
- 证伪条件：单一来源材料中断并造成交付或收入下降
- 证伪条件：竞争产品获得主要客户并侵蚀份额
- 证伪条件：不利的最终诉讼结果限制产品销售
- 证伪条件：增长低于当前估值所隐含的预期

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026 年 4 月代理声明列出 Quentin Blackford 任 CEO（2021 年 10 月起）、Daniel Wilson 任 CFO，2026 年 11 月 10-Q 签字再次确认两人均在任；独立董事长 Abhijit Talwalkar 自 2016 年起任职，代理声明未提及任何变动；通道内无任何政府、监管或董事会调查的披露。

- 支持 [ev_2ddd43f1074f53ad](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000030/irtc-20260417.htm) (primary-document): Quentin Blackford 47 President, Chief Executive Officer and Director Daniel Wilson 44 Chief Financial Officer
- 支持 [ev_771bc01529320af2](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) (primary-document): By: /s/ Quentin Blackford Quentin Blackford President and Chief Executive Officer (Principal Executive Officer) Date: November 5, 2026 By: /s/ Daniel Wilson Daniel Wilson Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_e5300b704d8439e0](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000030/irtc-20260417.htm) (primary-document): Abhijit Talwalkar Quentin Blackford Independent Chairman of the Board of Directors since May 2016 Chief Executive Officer since October 2021
- 支持 [ev_2ddd43f1074f53ad](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000030/irtc-20260417.htm) (primary-document): Quentin Blackford 47 President, Chief Executive Officer and Director Daniel Wilson 44 Chief Financial Officer

## ISRG · complete

审查记录：`state/serenity-reviews/ISRG-claude-38b914dcf4712048a70a.json`

### supply_chain_map: partial

上游有单一来源供应商和半导体元件，器械主要在墨西哥生产；下游为医院。文件未点名具体单一来源供应商。

- 支持 [ev_8009d39084d67370](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): our reliance on sole- and single-sourced suppliers; extended lead times and price volatility for certain semiconductor components
- 支持 [ev_9ec0ed69fdb65e27](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): including Mexico, where we currently manufacture a significant majority of our instruments
- 缺口：具体单一来源供应商名称与占比

### chokepoint_evidence: partial

装机量和手术量形成生态壁垒，法院认定机器人与 EndoWrist 器械是独立产品市场；但面临其他机器人系统竞争，中国尤其明显。

- 支持 [ev_15a7b5bf2fd59125](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): Approximately 906,000 da Vinci procedures were performed during the three months ended September 30, 2026, a growth of 14%
- 支持 [ev_19f4b9f0c07cdbf0](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): the da Vinci robot and EndoWrist instruments occupy separate product markets for antitrust purposes
- 反证 [ev_e3f3141976b2b049](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): competition from companies offering alternative surgical approaches or robotic-assisted surgical systems, including domestic competitors in certain geographic markets, such as China
- 缺口：市场份额数据

### customer_dependency: partial

客户是大量医院，2025 年手术量 315 万例、增长 18%，不依赖单一客户；但医院采购取决于手术的医保报销。

- 支持 [ev_839e6619d3b1e099](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): Approximately 3,153,000 da Vinci procedures were performed during the year ended December 31, 2025, an increase of 18%
- 反证 [ev_ec35db08142de98f](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): If hospitals are unable to obtain coverage and reimbursement for procedures using our products
- 缺口：客户集中度数据

### pure_play: partial

核心是手术机器人硬件与器械，AI 是功能（如 Ion 导航中的 AI），不是收入来源。

- 支持 [ev_03362daa1b963cee](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): This software release introduces artificial intelligence across Ion’s entire navigational workflow
- 反证 [ev_c5a614a89ff9da3b](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): Systems revenue increased 26% to $2.47 billion in 2025

### multi_node_control: pass

同时控制系统、器械与耗材生产，并从手术延伸到肺部活检诊断。

- 支持 [ev_534246ae256a4070](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): Our Ion system extends our commercial offering beyond surgery into diagnostic, endoluminal procedures
- 支持 [ev_4ddb4b177230f01e](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): where we currently manufacture a significant majority of our instruments

### earnings_validation: pass

Q3 2026 收入增长 22% 至 30.5 亿美元；2025 年收入增长 21% 至 101 亿美元。

- 支持 [ev_04013d0471c44eee](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): Total revenue increased by 22% to $3.05 billion for the three months ended September 30, 2026
- 支持 [ev_7a8990fc9af28a88](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm) (primary-document): Total revenue increased by 21% to $10.1 billion for the year ended December 31, 2025

### counter_thesis: pass

已检验：反垄断和解（4.5 亿美元并附禁令救济，可能放开第三方器械维修）、中国集采与统一定价、其他机器人竞争；另有估值约 14 倍收入（非文件数据）。

- 支持 [ev_15a7b5bf2fd59125](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): Approximately 906,000 da Vinci procedures were performed during the three months ended September 30, 2026, a growth of 14%
- 反证 [ev_eb41b1adb8be8c13](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): to settle the case for a one-time payment of $ 450 million and mutually agreed injunctive relief
- 反证 [ev_dd240fe019083f3f](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000071/isrg-20260930.htm) (primary-document): including the implementation of a unified national pricing framework in China
- 证伪条件：手术量增速连续两个季度低于装机量增速
- 证伪条件：和解的禁令救济让第三方器械明显挤压器械收入
- 证伪条件：中国统一定价导致海外系统收入下滑

### management_governance: partial

按 Serenity 规则：一手材料尚未证明领导层连续。所给段落仅显示其他高管的交易及职务，未确认CEO和CFO目前在任，也未披露正在进行的调查或未解决的继任；未披露不代表这些情况不存在。此前反垄断和解行为禁令义务是否完全解除仍未得到解答，不能据此认定存在正在进行的调查。

- 支持 [ev_fd6b1b6b5b349309](https://www.sec.gov/Archives/edgar/data/1035267/000189797026000014/xslF345X06/edgardoc.xml) (primary-document): X Officer (give title below) Other (specify below) VP Corporate Controller
- 支持 [ev_987a5841b9870688](https://www.sec.gov/Archives/edgar/data/1035267/000201030026000043/xslF345X06/edgardoc.xml) (primary-document): X Officer (give title below) Other (specify below) EVP & Chief Mfg and Supply Cha
- 缺口：确认CEO和CFO目前在任的材料
- 缺口：有关调查和继任情况的相关披露
- 缺口：此前反垄断和解行为禁令义务是否完全解除的材料

## JANX · complete

审查记录：`state/serenity-reviews/JANX-claudecli-49174c24cbdf47d7f9ad.json`

### supply_chain_map: partial

证据描述了公司通过TRACTr/TRACIr/ARM三个平台开发免疫疗法候选药物，并在临床试验中针对mCRPC和自身免疫疾病患者群体，形成了平台→候选药物→临床试验的基本链条；但证据未披露任何上游原材料供应商、CMO关系或商业下游客户，链条不完整。

- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): Janux is a clinical-stage biopharmaceutical company developing a broad pipeline of novel immunotherapies by applying its proprietary technology to its Tumor Activated T Cell Engager (TRACTr), Tumor Activated Immunomodulator (TRACIr), and Adaptive Immune Response Modulator (ARM) platforms.
- 支持 [ev_749c5ba7a4576ec8](https://clinicaltrials.gov/study/NCT05519449) (clinicaltrials-gov): Study of JANX007 in Subjects With Metastatic Castration-Resistant Prostate Cancer (ENGAGER-PSMA-01). Highest listed phase: Phase 1.
- 缺口：上游原材料或API供应商
- 缺口：CMO/CDMO合作关系
- 缺口：商业下游客户或合作伙伴具体名称
- 缺口：供应链各节点之间的合同关系
- 证伪条件：披露关键原材料单一来源依赖且替代周期超过12个月

### chokepoint_evidence: unknown

证据中没有任何关于供应集中度、替代壁垒或关键节点控制的信息。作为临床阶段药物开发商，公司不涉及半导体或AI基础设施供应链，Serenity框架所要求的卡脖子节点特征在现有证据中完全缺失，AI相关性也无从判断。

- 缺口：供应集中度数据（全球供应商数量、市场份额）
- 缺口：替代壁垒证据（切换成本、认证周期）
- 缺口：公司在某一供应节点的独占或寡占地位
- 证伪条件：证据显示该疗法靶点或平台存在多家具有同等能力的竞争者且已进入更高临床阶段

### customer_dependency: partial

XBRL数据显示2026Q3存在$9.289M的合同收入，表明有合作伙伴关系；但证据未披露任何具体合作伙伴名称、协议条款或客户采用细节。公司无商业化产品，收入来源仅能推断为合作协议，且同比下降7.1%，合作伙伴关系稳定性存疑。

- 支持 [ev_a992fff68f3f90c7](https://data.sec.gov/api/xbrl/companyfacts/CIK0001817713.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerIncludingAssessedTax): 9,289,000 for 2026-07-01 to 2026-09-30
- 反证 [ev_a992fff68f3f90c7](https://data.sec.gov/api/xbrl/companyfacts/CIK0001817713.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 10,000,000, a change of -7.1%.
- 缺口：具体合作伙伴或客户名称
- 缺口：合作协议的关键条款（里程碑付款结构）
- 缺口：客户集中度披露
- 缺口：下游商业采购证据
- 证伪条件：合作伙伴公开终止协议
- 证伪条件：里程碑付款条件已触发但未收到付款

### pure_play: partial

公司明确定位为专注免疫疗法的临床阶段生物制药公司，所有管线均围绕TRACTr/TRACIr/ARM平台，主题集中度高；但证据无分部收入数据，现有收入来自合作协议而非产品销售，且该收入同比下滑，无法完整评估主题收入敞口。

- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): Janux is a clinical-stage biopharmaceutical company developing a broad pipeline of novel immunotherapies
- 缺口：分部收入明细
- 缺口：非免疫疗法业务的存在或缺失证明
- 缺口：产品销售收入（目前为零）
- 证伪条件：证据显示公司存在与免疫疗法无关的重大收入或资产业务线

### multi_node_control: unknown

公司拥有TRACTr、TRACIr、ARM三个技术平台和多个候选药物，但这些是药物发现平台而非Serenity框架定义的供应链节点；证据中无法找到公司控制两个相连供应链节点（如上游原材料+下游制造，或平台+分销）的具体证据。

- 缺口：至少两个相连供应链节点的控制权证据
- 缺口：垂直整合程度（如自有生产设施）
- 缺口：上游原材料控制或独家许可
- 证伪条件：证据显示公司所有关键制造步骤均外包且无独家协议

### earnings_validation: partial

准备阶段公司按现金跑道评估里程碑支撑能力。8-K明确披露截至2026年9月30日现金及短期投资$945.7M，Q3净亏损$21.6M、研发支出$30.6M；按此消耗率约每月~$1300万（YTD运营现金流-$25.035M÷9个月≈$2.78M/月，与smallCapContext一致），当前资金远超12个月门槛，可支撑多个临床项目推进至下一关键里程碑（2027H1 JANX007数据读出）。

- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): $945.7 million in cash, cash equivalents and short-term investments supports advancement of multiple clinical-stage programs
- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): Net loss was $21.6 million for the quarter ended September 30, 2026, compared to $24.3 million for the comparable period in 2025.
- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): Research and development expenses were $30.6 million for the quarter ended September 30, 2026, compared to $34.6 million for the comparable period in 2025.
- 支持 [ev_a992fff68f3f90c7](https://data.sec.gov/api/xbrl/companyfacts/CIK0001817713.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -25,035,000 for 2026-01-01 to 2026-09-30 (year-to-date total as reported)
- 缺口：具体里程碑现金需求预测
- 缺口：未来12个月支出指引
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：披露实际现金低于年度消耗且无新融资安排

### counter_thesis: partial

可从证据中识别出以下反论要素：（1）所有项目均处于1期临床，临床失败率高，尚无疗效数据；（2）合作伙伴收入同比下滑7.1%，提示合作关系可能弱化；（3）mCRPC靶向疗法竞争激烈但证据中无具体竞争者信息。融资风险极低（跑道340个月，financingRisk: false），无需列为反论路径。但证据本身未对反论进行系统检验，竞争格局、地缘政治暴露和估值均缺乏来源引用，整体评估不完整。

- 支持 [ev_749c5ba7a4576ec8](https://clinicaltrials.gov/study/NCT05519449) (clinicaltrials-gov): Highest listed phase: Phase 1. Overall status: RECRUITING. Start date: 2022-09-15. A registry record shows the trial exists and its stage; it does not show results, approval or revenue.
- 支持 [ev_a30a2500fb516b74](https://clinicaltrials.gov/study/NCT05783622) (clinicaltrials-gov): Highest listed phase: Phase 1. Overall status: ACTIVE_NOT_RECRUITING.
- 支持 [ev_a992fff68f3f90c7](https://data.sec.gov/api/xbrl/companyfacts/CIK0001817713.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 10,000,000, a change of -7.1%.
- 缺口：mCRPC竞争格局（已上市或更高阶段竞品）
- 缺口：PSMA靶向疗法替代路径分析
- 缺口：估值合理性检验
- 缺口：地缘政治或监管风险来源
- 证伪条件：竞争性PSMA-TRACTr疗法在同适应症中取得优于JANX007的1期数据
- 证伪条件：合作伙伴公开终止或减少里程碑付款
- 证伪条件：FDA对TRACTr平台整体安全性发出临床暂停令

### management_governance: partial

8-K中CEO David Campbell, Ph.D.在职并亲自就临床进展发表声明，显示领导层稳定；但证据未涉及董事会构成、高管薪酬、内部人持股、任何监管调查或继任计划，治理信息严重不足，无法做出完整评估。

- 支持 [ev_3bdc3c225f372e94](https://www.sec.gov/Archives/edgar/data/1817713/000119312526449790/janx-ex99_1.htm) (sec-8k): said David Campbell, Ph.D., President and Chief Executive Officer of Janux.
- 缺口：董事会构成及独立性
- 缺口：高管薪酬结构
- 缺口：内部人持股比例
- 缺口：任何SEC调查或法律诉讼披露
- 缺口：继任计划
- 证伪条件：证据披露CEO或关键高管正面临SEC调查或已辞职
- 证伪条件：存在未解决的股东诉讼涉及重大欺诈指控

## KALA · complete

审查记录：`state/serenity-reviews/KALA-claudecli-7d87b168bbf8431d453c.json`

### supply_chain_map: unknown

证据包仅含XBRL标签和封面页，无任何关于上游原材料、公司产品（KPI-012）的具体供应链描述，也无下游用户/患者群体的叙述性内容。无法构建供应链图谱。

- 缺口：KPI-012药物的原材料和生产供应商信息
- 缺口：药物递送技术的具体上游依赖
- 缺口：目标适应症和患者群体描述
- 缺口：CMO/CDMO合同制造商信息
- 证伪条件：发现公司仅为空壳无实际管线
- 证伪条件：关键原料药供应商已停止合作

### chokepoint_evidence: unknown

证据中无任何关于供应集中度或替代壁垒的信息。KALA是药物发现阶段的生物技术公司，与AI供应链瓶颈无关，也未见其在任何供应节点具有垄断或寡头地位的证据。

- 缺口：公司技术平台的独特性和不可替代性证据
- 缺口：竞争对手数量和市场份额数据
- 缺口：专利保护范围和到期时间
- 证伪条件：多家公司拥有相同或更优的技术平台
- 证伪条件：专利挑战成功导致技术壁垒消失

### customer_dependency: unknown

证据中无任何客户、合作伙伴采用或商业协议的叙述性描述。XBRL标签显示Younet许可协议和CIRM拨款，但缺乏具体内容。临床前阶段公司尚无商业客户属正常情况，但仍无法评估。

- 缺口：与制药公司的合作或许可协议详情
- 缺口：临床试验合作方信息
- 缺口：Younet许可协议的具体范围和条款
- 证伪条件：合作方终止协议
- 证伪条件：临床试验因缺乏合作方支持而搁置

### pure_play: partial

XBRL标签表明公司为单一报告分部，暗示业务聚焦，但缺乏叙述性证据说明具体业务构成和主题收入敞口。

- 支持 [ev_f06ebf7f4a2196b2](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): kala:SingleReportingSegmentMember 2025-01-01 2025-12-31
- 缺口：业务描述和收入来源的叙述性段落
- 缺口：管线资产与AI医药主题的关联度
- 缺口：研发支出在各项目间的分配
- 证伪条件：公司大部分资源投入与核心主题无关的项目

### multi_node_control: unknown

证据中无任何关于公司控制多个供应链节点的信息。作为临床前阶段药企，通常不具备多节点垂直整合特征，且证据包未提供相关描述。

- 缺口：公司是否同时拥有药物发现平台和生产能力
- 缺口：技术平台是否覆盖多个治疗领域
- 缺口：垂直整合程度的描述
- 证伪条件：公司完全依赖外部CRO/CMO，无自有研发或生产能力

### earnings_validation: partial

临床前准备阶段公司，零收入本身不构成失败理由。但证据仅含XBRL标签，显示2024-2026年间多轮稀释性融资（Series G/H/I/Aa/Aaa优先股及ATM发行），表明现金紧张。背景数据显示现金$7.2M、跑道仅9.8个月（低于12个月），融资风险为真。缺乏可引用的具体财务数字（现金余额、烧钱率），无法完整评估是否能资助下一里程碑。

- 支持 [ev_c6fb1f11baa03de6](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): kala:SeriesAaConvertibleNonRedeemablePreferredStockMember kala:SecuritiesPurchaseAgreementNovember2025Member 2025-11-24
- 支持 [ev_f06ebf7f4a2196b2](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): kala:SeriesAaaConvertibleNonRedeemablePreferredStockMember us-gaap:SubsequentEventMember kala:SecuritiesPurchaseAgreementJanuary2026Member 2026-01-30
- 反证 [ev_6077eca959b8ef8b](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): us-gaap:CommonStockMember kala:AtMarketOfferingMember 2024-01-01 2024-12-31
- 缺口：可引用的现金及等价物余额
- 缺口：季度/年度烧钱率的叙述性数据
- 缺口：管理层关于资金充裕性的声明（going concern）
- 缺口：下一临床里程碑的预计费用
- 证伪条件：going concern意见已出具
- 证伪条件：现金不足以支撑6个月运营
- 证伪条件：融资渠道已耗尽

### counter_thesis: partial

跑道不足12个月（约9.8个月），financingRisk为真，股权稀释几乎确定。XBRL标签显示2024年3月至2026年1月期间至少5轮优先股融资加ATM发行，稀释模式明确。但证据包缺乏叙述性内容，无法充分压力测试供给侧、需求侧、替代、地缘政治和估值角度。主要反论点：(1) 稀释风险极高——跑道<12个月必然导致新一轮融资；(2) 临床前阶段失败率极高；(3) 缺乏chokepoint属性，无定价权或供应稀缺性。

- 支持 [ev_f06ebf7f4a2196b2](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): kala:SeriesAaaConvertibleNonRedeemablePreferredStockMember us-gaap:SubsequentEventMember kala:SecuritiesPurchaseAgreementJanuary2026Member 2026-01-30
- 支持 [ev_6077eca959b8ef8b](https://www.sec.gov/Archives/edgar/data/1479419/000110465926043782/kala-20251231x10k.htm) (primary-document): us-gaap:CommonStockMember kala:AtMarketOfferingMember 2024-01-01 2024-12-31
- 缺口：竞争对手管线和替代疗法的详细分析
- 缺口：目标市场规模和商业化路径
- 缺口：管理层对融资计划的叙述
- 缺口：临床数据或临床前数据的有效性证据
- 证伪条件：获得大型药企战略投资或合作，解决融资问题
- 证伪条件：临床前数据显示突破性疗效
- 证伪条件：获得FDA突破性疗法认定

### management_governance: unknown

证据包中仅有10-K目录页提及治理章节，但无任何董事、高管或治理实践的实质内容。无法评估领导团队稳定性、独立董事比例、薪酬结构或任何调查/诉讼情况。

- 缺口：CEO和关键高管的背景和任期
- 缺口：董事会构成和独立性
- 缺口：高管离职或继任计划
- 缺口：任何未解决的调查或诉讼
- 缺口：薪酬与绩效的关联度
- 证伪条件：关键高管近期离职
- 证伪条件：SEC调查或审计意见保留
- 证伪条件：内部控制重大缺陷

## KARD · complete

审查记录：`state/serenity-reviews/KARD-claudecli-d42e0ae2926ab0144b6c.json`

### supply_chain_map: unknown

上游节点（依赖第三方CRO/CMO执行临床试验及提供前期数据）、自身产品（Danicamtiv、Ataciguat、Tonlamarsen三个药物候选及Prolaio平台）和下游用户（遗传性扩张型心肌病、钙化性主动脉瓣狭窄、急性严重高血压患者群体）均有描述，但具体上游供应商名称、生产合同均未披露，链条不完整。

- 支持 [ev_f1b8617a6cd9ed2f](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): Kardigan is a clinical-stage precision therapeutics company developing medicines that target the root cause of specific cardiovascular diseases where no approved treatments exist.
- 支持 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): We are dependent on third parties having accurately generated, collected, interpreted and reported data from certain preclinical studies and clinical trials
- 缺口：具名的原料药/化学合成上游供应商
- 缺口：CDMO/CRO合同伙伴名称
- 缺口：商业化分销渠道或付款方关系
- 缺口：引用不存在或原文无法匹配
- 证伪条件：披露关键原料药供应商集中风险或已替代供应商的文件

### chokepoint_evidence: unknown

Kardigan是临床阶段心血管药物开发商，非半导体/光子学供应链节点。Prolaio平台拥有FDA已批准的510(k)算法，但这是内部临床试验工具，并非任何物理供应瓶颈。证据中不存在全球市场份额集中、替代壁垒或关键投入品垄断的具体数据。

- 缺口：全球市场份额数据
- 缺口：替代供应商数量及切换周期
- 缺口：下游超大规模企业对本公司产品的不可替代依赖证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：证明存在多个等效竞争药物候选或获批替代疗法的具体事实

### customer_dependency: unknown

公司处于临床阶段，尚无获批产品，无商业客户。证据仅描述患者目标人群（DCM、CAVS、ASH患者）和临床试验设计，不存在任何付款客户、采购合同或设计获胜披露。

- 反证 [ev_a5db0bbc47d673e3](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): We are a clinical-stage biopharmaceutical company with a limited operating history
- 缺口：任何已签署的商业供货协议或医院/支付方采购合同
- 缺口：与大型制药公司的许可/合作协议
- 缺口：超大规模企业或医疗机构的设计获胜证明
- 证伪条件：披露已有付款客户或产品授权协议的文件

### pure_play: unknown

全部三个临床项目（Danicamtiv、Ataciguat、Tonlamarsen）均针对心血管疾病，Prolaio平台亦服务于心血管临床试验。证据中无任何非心血管业务段描述，主题敞口高度集中。

- 支持 [ev_f1b8617a6cd9ed2f](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): We are advancing three late-stage cardiovascular therapies in indications for which no approved therapies currently exist
- 支持 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): We have concentrated our research and development efforts on the treatment of cardiovascular diseases
- 缺口：引用不存在或原文无法匹配
- 证伪条件：任何非心血管业务段收入或管线项目的披露

### multi_node_control: unknown

公司同时拥有药物开发管线（三个临床候选药物）和Prolaio数字平台（FDA监管器械+AI分析），但这两项资产是内部研发工具组合，并非同一外部供应链上相互连接的两个受控节点。Serenity方法要求的是对至少两个连接供应链节点的控制，现有证据不满足这一门槛。

- 支持 [ev_f1b8617a6cd9ed2f](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): We are advancing three late-stage cardiovascular therapies in indications for which no approved therapies currently exist
- 缺口：证明公司控制同一外部供应链上至少两个相互连接节点的具体证据
- 缺口：垂直整合生产或分销节点的合同披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：证明公司在上游原料或下游分销环节拥有排他性控制的合同或产权文件

### earnings_validation: partial

公司为临床阶段，尚无产品获批，无收入，持续亏损。IPO募集净额约3.72亿美元，非主要来源的新闻标题提及IPO后持有现金5.914亿美元及2027年三项试验读数，表明近期里程碑资金或充足，但一手证据中无详细财务报表或烧钱率数据，无法从主要证据中完整验证现金够用至2027年。临床阶段公司亏损本身不构成失败理由。

- 支持 [ev_4f4e5da0332f8e87](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): Proceeds, before expenses, to Kardigan, Inc. $ 14.88 $ 372,000,000
- 支持 [ev_e27180b0dea50b6d](https://news.google.com/rss/articles/CBMi0wFBVV95cUxQa2hYZUVTS1QyVUZ4RkZYVWo1dmNDYkJDbDhzckdXM2RhS3lILTgxTWtLYThxUi1VRGh3RDNCbzRHSld2QzBEWWwteEJybFhHNXJqVTdpWDNRMzB6bHdoTFhUZ29ZWDFGTmRFWVUtRFpGU2d0SDVwTGEtaUxMeXZvSzZHdlh6UlZ1WkkwWXNOQU5pY0lWYU1sTjhOYkZObHlPY1NUbGZrdFk1dktxZFA2OHFRTlkzTEllYzZEclpRZjEtRWM2dlQzaFZJaFkzLUdidGI0?oc=5) (news-feed): Three 2027 Trial Readouts and $591.4 Million in Cash
- 反证 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): we will require additional funding in order to finance our operations. If we are unable to raise capital when needed, or on acceptable terms, we could be forced to delay, reduce or eliminate our product development programs
- 缺口：一手财务报表（资产负债表、现金消耗速率）
- 缺口：到下一关键里程碑的现金跑道月数明确披露
- 缺口：各项目研发支出分解
- 证伪条件：披露现金低于12个月烧钱率且无已落实融资安排的财务数据

### counter_thesis: partial

招股书风险因素章节披露了多项具体反面压力：融资依赖（IPO后仍需追加融资）、目标患者人群规模不确定、临床试验结果可能无法复制早期阳性结果、Prolaio平台监管接受度未知。这些均为特定于公司的风险，但均属前瞻性披露而非已发生的具体负面事实。股价IPO后已出现8%跌幅，显示市场已在价格上反映部分悲观预期。对供应/需求/替代/地缘政治/估值的全面压力测试证据不完整。

- 支持 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): The number of patients with certain cardiovascular diseases for which we are developing our product candidates has not been established with precision.
- 支持 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): If our clinical trials fail to replicate positive results from earlier preclinical studies or clinical trials conducted by us or third parties, we may be unable to successfully develop
- 支持 [ev_e27180b0dea50b6d](https://news.google.com/rss/articles/CBMi0wFBVV95cUxQa2hYZUVTS1QyVUZ4RkZYVWo1dmNDYkJDbDhzckdXM2RhS3lILTgxTWtLYThxUi1VRGh3RDNCbzRHSld2QzBEWWwteEJybFhHNXJqVTdpWDNRMzB6bHdoTFhUZ29ZWDFGTmRFWVUtRFpGU2d0SDVwTGEtaUxMeXZvSzZHdlh6UlZ1WkkwWXNOQU5pY0lWYU1sTjhOYkZObHlPY1NUbGZrdFk1dktxZFA2OHFRTlkzTEllYzZEclpRZjEtRWM2dlQzaFZJaFkzLUdidGI0?oc=5) (news-feed): What Is Behind Kardigan (NASDAQ:KARD) Dropping 8% Today?
- 反证 [ev_a4b4570d3666ca50](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): we will require additional funding in order to finance our operations
- 缺口：竞争药物候选或已获批替代疗法的具体对比分析
- 缺口：地缘政治风险的量化敞口评估
- 缺口：估值相对同类临床阶段公司的系统对比
- 缺口：对三个项目各自临床失败场景的独立压力测试
- 证伪条件：任一主要项目（Danicamtiv/Ataciguat/Tonlamarsen）临床试验失败或FDA拒绝申请
- 证伪条件：主要融资失败导致项目被迫缩减
- 证伪条件：竞争对手在DCM/CAVS/ASH适应症中获得优先批准

### management_governance: partial

CEO Tassos Gianakakos拥有超过20年生物制药领导经验，曾任MyoKardia CEO并共同创立Prolaio；CMO Jay Edelberg为临床心脏病学专家，曾任职MyoKardia、Sanofi、BMS、GSK。团队背景与心血管药物开发高度匹配，主要机构投资者包括ARCH Venture Partners、T. Rowe Price、Fidelity等。证据中无未解决的监管调查、继任危机或治理争议披露。

- 支持 [ev_a5db0bbc47d673e3](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): Tassos Gianakakos, Co-Founder, President and Chief Executive Officer. Over 20 years of biopharma leadership, former CEO of MyoKardia
- 支持 [ev_a5db0bbc47d673e3](https://www.sec.gov/Archives/edgar/data/2123613/000119312526276096/d107928d424b4.htm) (primary-document): supported by leading life sciences investors including ARCH Venture Partners, HRTG Partners, Perceptive Advisors, T. Rowe Price, and Fidelity Management & Research.
- 缺口：董事会独立性及委员会构成细节
- 缺口：内部人持股比例锁定期安排
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：披露SEC或DOJ调查、关键管理人员离职或继任空缺的公告

## KMTS · complete

审查记录：`state/serenity-reviews/KMTS-claudecli-a860d51562dc57007bfc.json`

### supply_chain_map: partial

证据仅揭示公司终端产品（ASSURE可穿戴ECG）及商业化营收，未披露任何上游原材料/组件供应商或下游具名客户关系，供应链图谱无法完整构建。

- 支持 [ev_b71d0117853c34d4](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K233864) (fda-ai-device-list): Device: ASSURE Wearable ECG
- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 33,841,000 for 2026-08-01 to 2026-10-31
- 缺口：上游硬件/传感器组件供应商
- 缺口：下游客户（医院、医保支付方等）的具名关系披露
- 证伪条件：若有证据显示主要收入来自与可穿戴ECG无关的产品线，或公司实为纯代工模式无自有供应链节点

### chokepoint_evidence: unknown

证据中无任何关于供应集中度、市场份额或替代壁垒的具体描述。FDA清关记录仅证明产品已获监管批准，依据规则不能用于推断竞争护城河。

- 缺口：全球可穿戴心脏监护市场竞争格局与份额数据
- 缺口：技术专利或监管资质形成的替代壁垒证明
- 缺口：与同类获批设备相比的差异化特征
- 证伪条件：若有证据显示多家具备相同功能的设备已获FDA清关并以更低成本商业化

### customer_dependency: unknown

证据中无任何具名客户、采购协议或客户集中度披露，仅凭营收数字无法判断下游客户依赖关系。

- 缺口：具名客户或医疗系统合作披露
- 缺口：客户集中度（前五大客户占比）
- 缺口：合同续签率或设备处方量数据
- 证伪条件：若有证据显示主要客户已终止采购或转向竞争产品

### pure_play: partial

FDA记录与SEC营收数据共同指向单一可穿戴心电监护产品，初步支持纯玩家定位，但证据未提供业务分部细分数据，无法确认主题收入敞口比例。

- 支持 [ev_b71d0117853c34d4](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K233864) (fda-ai-device-list): Manufacturer: Kestra Medical Technologies, Inc.. Device: ASSURE Wearable ECG
- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 5,313,000 for 2026-08-01 to 2026-10-31
- 缺口：业务分部营收细分（若有多条产品线）
- 缺口：非ECG/非心脏监护收入来源的明确排除
- 证伪条件：若分部财务数据显示主要收入来自与可穿戴心脏监护无关的业务

### multi_node_control: unknown

证据仅显示一款终端设备的监管清关及整体营收，无法判断公司是否控制供应链中两个及以上相连节点（如传感器制造、算法平台、数据服务等）。

- 缺口：上游组件自制或垂直整合情况
- 缺口：AI/软件算法与硬件是否为自有多节点整合的具体描述
- 证伪条件：若有证据显示公司完全外包硬件制造且依赖单一合同制造商，仅持有品牌/销售节点

### earnings_validation: partial

营收同比增长50%（$33.8M vs $22.6M，均有具体日期）提供了实际财务数据支持商业化进展；但当期净亏损$36M，且6个月经营现金流出$52.8M已超过期末现金余额$45.1M，当前现金不足半年营运资金，融资风险实质性制约论点。

- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 33,841,000 for 2026-08-01 to 2026-10-31
- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Same quarter a year earlier (2025-08-01 to 2025-10-31): 22,565,000, a change of +50.0%
- 反证 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -52,775,000 for 2026-05-01 to 2026-10-31
- 反证 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 45,149,000 for as of 2026-10-31
- 缺口：盈利路径或经营现金流转正时间表
- 缺口：新融资安排（债务或股权）的具体披露
- 证伪条件：若有证据显示营收增速已显著放缓或季度收入环比下降，以及现金余额已低于单季度烧钱量

### counter_thesis: partial

证据揭示具体、可量化的融资风险：$45.1M现金对比$52.8M的半年经营现金流出，意味着不足半年的营运资金，近期股权融资（及由此带来的稀释）高度可能。这是一个有数字支撑的反论点。但证据不涵盖竞争替代、医保报销政策变化、地缘政治或需求侧压力测试，压力测试不完整。

- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -35,997,000 for 2026-08-01 to 2026-10-31
- 支持 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -52,775,000 for 2026-05-01 to 2026-10-31
- 反证 [ev_a5bca328f82619bc](https://data.sec.gov/api/xbrl/companyfacts/CIK0001877184.json) (sec-companyfacts): Same quarter a year earlier (2025-08-01 to 2025-10-31): 22,565,000, a change of +50.0%
- 缺口：竞争对手市场份额变化或新进入者威胁
- 缺口：医保报销政策及CPT代码覆盖风险
- 缺口：地缘政治/供应链中断情景分析
- 缺口：估值相对可比公司的合理性检验
- 证伪条件：若有证据显示竞争对手已以更低成本获批同类设备并赢得同类医院客户，或主要支付方已下调报销比例

### management_governance: unknown

证据中完全没有关于管理层构成、任期稳定性、董事会独立性或薪酬治理的信息，无法作出任何判断。

- 缺口：管理层背景与任期披露
- 缺口：董事会独立董事占比
- 缺口：是否存在未解决的监管调查或继任风险
- 证伪条件：若有证据显示CEO或关键管理层在证据期内突然离职，或存在未披露的利益冲突/SEC调查

## MDT · complete

审查记录：`state/serenity-reviews/MDT-claudecli-12b8b0c1256843a42f24.json`

### supply_chain_map: unknown

XBRL标签显示MDT拥有心血管(Cardiovascular)、神经科学(Neuroscience)和医疗外科(Medical Surgical)三大业务板块，新闻证实Hugo机器人手术系统、Symplicity血压治疗、Affera心律系统、TAVR瓣膜等产品线。但证据中缺乏上游供应商、关键原材料和具体下游医院/支付方的详细映射。

- 支持 [ev_2554dde7bf79fb2b](https://news.google.com/rss/articles/CBMi_AFBVV95cUxNcG5tZmwzbGtnZmxOYTZQdEVLSmY3eTVFTG1qbnBLdy1KcTgxQ19zVVJueDBudlI0MGs1d1JfV2UyeGo4TnNNT2tPeVd6ZTQtMG9Ya1hFYjVrNW9iRDR5ZDN2OG9Ma0MwMlVXZjhLUlhJc3lQekQzOFNyOHdHWXJnOXpJWWZONDJGUDRIemFGRFloX1RqM3VlZWdaV2o3dGpoby1CUGlOa1FBcTVHQVRYSkZMVV84MkVSWHpuLThzLUpMQnhtQVlVd3ZsUUlHZ3RBUWZJZ1NJUWlFNE8yb1kyVnZZbFZqdlJSLUFuNmVOaVhBRk4zVDdVOWo4VUw?oc=5) (news-feed): Medtronic announces FDA clearance of general surgery procedures for the Hugo™ robotic-assisted surgery (RAS) system
- 缺口：上游关键零部件及原材料供应商名称
- 缺口：下游主要客户（医院系统、GPO）的具体披露
- 缺口：各产品线的供应链地理集中度
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若10-K全文披露显示MDT供应链高度分散且无关键依赖，则该映射对chokepoint论点无意义

### chokepoint_evidence: unknown

MDT是市值$1,310亿的多元化医疗器械巨头，证据中无任何供应集中度或替代壁垒的数据。FDA AI设备审批记录仅证明产品获批，不构成竞争护城河证据。Hugo机器人手术系统面临Intuitive Surgical等竞争对手，无垄断或双寡头地位的证据。

- 反证 [ev_58421c64da0963d6](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K253984) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：AI医疗设备市场份额数据
- 缺口：竞品替代分析（如Intuitive Surgical的达芬奇系统）
- 缺口：任何节点的供应集中度定量数据
- 缺口：反证只是通用风险条款或记录字段，不是针对公司的直接反证
- 证伪条件：若MDT在某AI诊断或手术机器人子领域占据>50%份额且有切换成本证据，则可能通过

### customer_dependency: unknown

证据中没有任何具名客户、采购协议或收入集中度披露。新闻提及新加坡客户体验中心和Michael J. Fox基金会合作伙伴关系，但未披露实际采购量或依赖关系。

- 缺口：前五大客户收入占比
- 缺口：具名医院系统或GPO采购协议
- 缺口：AI产品线的具体客户采纳数据
- 证伪条件：若10-K全文显示无单一客户超过10%收入，则客户高度分散，不符合chokepoint框架的客户依赖逻辑

### pure_play: unknown

MDT是高度多元化的医疗器械公司，拥有心血管、神经科学、医疗外科三大板块。AI相关收入（AI辅助设备）在近$400亿年收入中占比极小。13项FDA AI设备获批但无收入拆分数据证明AI主题曝光度。公司刚完成MiniMed分拆，说明业务组合仍在调整中。

- 支持 [ev_cdf18e740d074907](https://www.sec.gov/Archives/edgar/data/1613103/000162828026044354/mdt-20260424.htm) (primary-document): mdt:CardiovascularMember 2026-04-24 0001613103 mdt:NeuroscienceGroupMember 2026-04-24 0001613103 mdt:MedicalSurgicalMember 2026-04-24
- 支持 [ev_44a8421f5b8d39b6](https://www.sec.gov/Archives/edgar/data/1613103/000162828026066291/mdt-20261015.htm) (primary-document): the Company announced that the exchange offer relating to the separation of MiniMed Group, Inc. had settled and that the separation was complete
- 缺口：AI相关产品线收入占总收入比例
- 缺口：各业务板块的AI渗透率数据
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：若MDT披露AI产品收入超过总收入20%，则需重新评估

### multi_node_control: unknown

证据中无任何MDT控制AI医疗供应链两个或以上相连节点的数据。MDT产品线广泛但属于同一层级（终端医疗设备），不构成纵向供应链节点控制。

- 缺口：纵向整合证据（如同时控制AI芯片/算法与终端设备）
- 缺口：供应链上下游节点的控制力证据
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：若MDT自研AI芯片或独家控制关键训练数据集并同时拥有终端设备，则可能通过

### earnings_validation: partial

XBRL数据确认MDT 2026年Q1（截至7月31日）收入$97.56亿、净利润$14.7亿、经营现金流$17.93亿，财务表现稳健。但这些是整体公司数据，无法验证AI医疗主题论点——缺乏AI产品线的收入拆分或增长率数据。

- 支持 [ev_e9bea23ae3369534](https://data.sec.gov/api/xbrl/companyfacts/CIK0001613103.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 9,756,000,000 for 2026-04-25 to 2026-07-31
- 支持 [ev_e9bea23ae3369534](https://data.sec.gov/api/xbrl/companyfacts/CIK0001613103.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 1,470,000,000 for 2026-04-25 to 2026-07-31
- 缺口：AI相关产品线的独立收入和增长率
- 缺口：AI设备对整体毛利率的贡献
- 缺口：AI业务的前瞻性指引
- 证伪条件：若AI产品线收入增速低于整体公司增速，则AI论点被削弱

### counter_thesis: partial

可识别的反论点包括：(1) 高度多元化稀释AI主题曝光；(2) Hugo机器人面临Intuitive Surgical强竞争；(3) MiniMed分拆后业务组合仍在重组中；(4) $1,310亿市值意味着AI增量对估值影响有限。但证据包中缺乏竞品数据和估值分析，无法完整压力测试。

- 支持 [ev_e9bea23ae3369534](https://data.sec.gov/api/xbrl/companyfacts/CIK0001613103.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 1,691,000,000 for as of 2026-07-31
- 支持 [ev_44a8421f5b8d39b6](https://www.sec.gov/Archives/edgar/data/1613103/000162828026066291/mdt-20261015.htm) (primary-document): the exchange offer relating to the separation of MiniMed Group, Inc. had settled and that the separation was complete
- 反证 [ev_3ff104d1e1876156](https://news.google.com/rss/articles/CBMiygFBVV95cUxOZEYxRmVETUJSMGVfenlobVNKSFRUbm52ZTFiTzliUjhtT0hCaW5sQzdRRXB1OWs4NXl4VVFFN05zMWUxSDFBNWtfb3ZVYnBLcjZTeW9OXzhacWp3UmFNMVp5MGtoZ1I0OEREb1JqakZvaFJqbEIwMUxjWlJqSlZsblFNQW9vOTJJR0tpcFE2b0ZrcmtUOUMxNUQ5RF9pR3Z3dEhHT1hsSHdyZzhhQng3NHppZU5TMzJySHYwVnh0dkNIT3BtRy1pNUxB?oc=5) (news-feed): Medtronic: $380 Million Acquisition Of Contego Medical To Expand Carotid Artery And Vascular Treatment Portfolio
- 缺口：与Intuitive Surgical等竞品的市场份额对比
- 缺口：AI医疗设备的定价权分析
- 缺口：地缘政治风险（中国市场暴露度）
- 证伪条件：Hugo系统在手术机器人市场份额持续低于5%
- 证伪条件：AI设备获批后无法转化为收入增长
- 证伪条件：监管收紧导致AI诊断设备审批放缓

### management_governance: unknown

8-K披露治理结构清晰：Geoffrey Martha继续担任董事长兼CEO，Michael Marinaro于2026年10月14日升任Medtronic总裁（扩大职责）。2026年10月15日年度股东大会选举12名董事，全部获多数票通过。PwC继续担任审计师。薪酬方案经股东非约束性批准。无公开调查或继任危机。

- 缺口：董事会成员的AI/技术专业背景详情
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若出现SEC调查、高管突然离职或审计意见保留，则需降级

## MGTX · complete

审查记录：`state/serenity-reviews/MGTX-claudecli-598ae7c44e617524bf57.json`

### supply_chain_map: partial

证据显示公司为垂直整合基因药物公司，伦敦有商业制造许可，下游披露了礼来公司授权合作，但上游（AAV载体原材料、细胞基质等）供应商完全缺失，链条不完整。

- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): vertically integrated, clinical stage genetic medicines company
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): MeiraGTx holds a commercial license for its London, U.K. manufacturing facility
- 支持 [ev_8b5d8c0be8019655](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (primary-document): MeiraGTx has granted Eli Lilly and Company (Lilly) worldwide exclusive rights to AAV-AIPL1
- 缺口：上游AAV载体原材料供应商名称及集中度
- 缺口：细胞培养基质、质粒DNA等关键投入品的来源
- 缺口：终端患者/付款方渠道的详细描述
- 证伪条件：若上游原材料完全依赖单一供应商且无替代，则供应链脆弱性可能重新定性本评级

### chokepoint_evidence: unknown

证据中无任何关于全球供应集中度、垄断或双头垄断控制、替代壁垒或多年替换周期的具体数据，无法评估卡脖子地位。公司的基因治疗技术专有性未以供应链集中度指标呈现。

- 缺口：全球AAV制造商数量及公司市场份额
- 缺口：RPGR/AIPL1基因治疗特定技术的替代路径及切换时间
- 缺口：监管批准资质作为进入壁垒的量化描述
- 证伪条件：若存在多家具备同等AAV制造和递送能力的竞争对手且无长期切换成本，则卡脖子论点不成立

### customer_dependency: partial

披露了与礼来公司的具体授权交易（首付7500万美元），为已确认的下游依存关系，但产品尚未获批上市，无商业终端客户采用数据，合作仅覆盖单一管线（AAV-AIPL1）。

- 支持 [ev_8b5d8c0be8019655](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (primary-document): MeiraGTx has granted Eli Lilly and Company (Lilly) worldwide exclusive rights to AAV-AIPL1
- 支持 [ev_8b5d8c0be8019655](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (primary-document): MeiraGTx received an upfront payment of $75 million eligible to receive over $400 million in total milestone payments
- 缺口：bota-vec商业上市后的医院/眼科中心客户采用数据
- 缺口：礼来之外的第二个已披露合作方或客户
- 缺口：医保/付款方覆盖协议
- 证伪条件：若bota-vec在EMA/FDA审批中被拒绝，则唯一近期商业化路径断裂，客户依存论点大幅削弱

### pure_play: pass

全部管线（XLRP、口干症、肥胖症、干性AMD等）均属基因治疗/遗传医学范畴，礼来合作收入亦来自基因治疗资产授权，业务无多元化分散，主题纯度高。

- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): vertically integrated, clinical stage genetic medicines company
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): Using our internal and partnered AI technology, we have developed proprietary intravitreal capsids and strong cell specific promoters
- 证伪条件：若公司披露非基因治疗的重大营收来源或战略并购，则纯粹性评级需降级

### multi_node_control: partial

证据显示公司同时控制研发/IP节点和商业GMP制造节点（伦敦制造、Shannon质控），构成同一供应链上两个相连节点，且已完成PPQ商业验证。但无证据显示控制上游原材料或下游分销等额外节点。

- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): As the commercial manufacturer of bota-vec, MeiraGTx has successfully completed process performance qualification (PPQ)
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): MeiraGTx holds a commercial license for its London, U.K. manufacturing facility and a commercial license for its QC facility in Shannon, Ireland
- 缺口：上游原材料节点控制的证据
- 缺口：分销/患者给药渠道的直接控制证据
- 缺口：对第三方CDMO依赖程度的说明
- 证伪条件：若关键制造步骤外包给单一CDMO且公司无替代能力，则多节点控制声明不实

### earnings_validation: partial

公司处于准备阶段，以里程碑资金充足性判断。礼来首付款7500万美元为近期实际收入，但证据中无可引用的当前现金余额；2023年XBRL显示历史净亏损4430万美元，但该数据已逾三年。MAA申请预计2026年12月提交、BLA预计2027年Q1提交，近期里程碑资金需求在礼来交易后有据可查的支撑，但无法从证据中引用36.7个月跑道数据，因此评级为部分通过。

- 支持 [ev_8b5d8c0be8019655](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (primary-document): MeiraGTx received an upfront payment of $75 million eligible to receive over $400 million in total milestone payments
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): Submission of Marketing Authorisation Application (MAA) to the European Medicines Agency (EMA) for botaretigene sparoparvovec (bota-vec) for the treatment of X-linked retinitis pigmentosa (XLRP) expected in December 2026
- 反证 [ev_f0b20b0f9fde2d8d](https://data.sec.gov/api/xbrl/companyfacts/CIK0001735438.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -44,297,000 for 2023-07-01 to 2023-09-30
- 反证 [ev_f0b20b0f9fde2d8d](https://data.sec.gov/api/xbrl/companyfacts/CIK0001735438.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 63,365,000 for as of 2023-09-30
- 缺口：2026年Q3末现金余额的可引用来源（证据中未直接给出）
- 缺口：当前季度运营烧钱速率的引用数据
- 缺口：商业化前资本支出计划明细
- 证伪条件：若当前现金余额低于12个月烧钱额且无已披露融资安排，则里程碑资金充足性论点不成立

### counter_thesis: unknown

证据中可识别的反命题包括：患者群体小（美国+欧盟仅约2万人，限制商业规模）、bota-vec的BLA尚未提交（监管获批不确定性）、XLRP目前无已批准疗法（市场接受度未经验证）。融资风险低（36.7个月跑道，financingRisk=false），无需标注稀释路径。但证据中无具体竞争对手夺取份额、无地缘政治风险分析、无估值压力测试，反命题检验不完整。

- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): There are more than 20,000 XLRP-RPGR patients in the U.S. and EU alone
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): XLRP is a rare inherited retinal disease with early onset and progressive degeneration to complete blindness by the third decade of life, with no currently approved treatment options
- 缺口：具体命名的竞争基因疗法产品或竞争公司
- 缺口：估值倍数与同类基因治疗公司的横向对比
- 缺口：地缘政治风险（制造地点英国/爱尔兰的监管或供应链风险）
- 缺口：AAV递送平台的技术替代路径（如CRISPR/碱基编辑等）
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若EMA或FDA拒绝bota-vec申请，则近期商业化论点失效
- 证伪条件：若竞争性基因疗法（如来自Spark/Novartis/REGENXBIO的RPGR项目）获批并抢占市场，则市场规模假设受损

### management_governance: partial

证据确认了CEO Alexandria Forbes博士的在职状态，并披露了两项新任命（John Knighton任EVP制造与供应链，Alan Sebulsky加入董事会），表明管理层稳定且近期有强化动作。但无董事会独立性、高管薪酬结构、股权激励或任何进行中调查/接班人问题的信息，治理细节不足以全面评估。

- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): Strengthened leadership with the appointment of John Knighton as Executive Vice President of Global Manufacturing and Supply Chain and Alan M. Sebulsky to the Board of Directors
- 支持 [ev_e433f10b7c9ef4fa](https://www.sec.gov/Archives/edgar/data/1735438/000110465926125910/mgtx-ex99d1.htm) (sec-8k): said Alexandria Forbes, Ph.D., president and chief executive officer of MeiraGTx
- 缺口：董事会独立董事比例及委员会构成
- 缺口：创始人/大股东持股结构与投票权
- 缺口：高管任期及近期离职情况
- 缺口：审计或合规方面的未决事项
- 证伪条件：若CEO或关键科学负责人离职且无继任披露，则管理层连续性评级降级
- 证伪条件：若存在未披露的SEC调查或公司治理纠纷，则本gate须降为pending

## MRNA · complete

审查记录：`state/serenity-reviews/MRNA-claudecli-a7058e9d131ccc5a20d0.json`

### supply_chain_map: unknown

证据中无任何关于上游原材料供应商（脂质纳米粒子、mRNA合成试剂等）、生产流程或下游分销渠道的叙述性描述。可引用的主要证据仅包含财务数字，不能构建供应链图谱。

- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,313,000,000 for 2026-07-01 to 2026-09-30
- 缺口：上游原料供应商（脂质、帽类似物、酶）的叙述性披露
- 缺口：制造合作方或CMO关系
- 缺口：下游分销渠道的合同描述
- 证伪条件：若原料供应商高度分散（无单一依赖节点），则难以识别任何上游卡点

### chokepoint_evidence: unknown

证据中没有任何关于供应集中度、替代壁垒或专有技术护城河的具体叙述。Moderna属于药物研发商而非半导体/AI供应链节点，现有证据仅有财务数字，无法支持卡点假说。

- 缺口：mRNA平台专利独占性或许可壁垒的披露
- 缺口：全球供应集中度数据（如LNP供应商数量）
- 缺口：替代路径及其时间周期的分析
- 证伪条件：若BioNTech、Pfizer拥有同等mRNA能力，则不存在单一西方上市企业垄断该节点的前提

### customer_dependency: partial

10-K XBRL结构数据中出现FFF Enterprises、Cardinal Health、Public Works and Government Services Canada、UK Health Security Agency等客户集中风险成员标签，表明存在重要客户关系披露；但这些均为XBRL标签，非叙述性文本，无百分比或合同金额可引用，故仅为partial。

- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,313,000,000 for 2026-07-01 to 2026-09-30
- 缺口：各主要客户收入占比的叙述性披露
- 缺口：关键客户合同条款（期限、续签条件）
- 缺口：政府采购合同是否具有排他性
- 证伪条件：若FFF Enterprises或Cardinal Health已终止或大幅削减采购合同，则客户依存度叙述成立

### pure_play: partial

XBRL标签显示收入来源包含COVID-19和RSV两条mRNA产品线（mrna:COVID19Member、mrna:RSVMember），Moderna业务高度集中于mRNA疗法，无其他主要业务段迹象；但证据中无分部收入占比的叙述性数字可引用，故为partial。

- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 583,000,000 for 2026-07-01 to 2026-09-30
- 缺口：各产品线收入占总收入比例的叙述性披露
- 缺口：非mRNA业务（如授权、合作）的营收贡献
- 证伪条件：若非COVID/RSV收入占比超过50%，则纯正mRNA主题暴露度将打折扣

### multi_node_control: unknown

证据中无任何关于Moderna控制供应链上多个相互关联节点（如原料合成+LNP制造+灌装封装）的叙述性描述。公司定位为药物开发商，当前证据无法支持多节点整合论断。

- 缺口：公司是否自有LNP或原料合成能力的披露
- 缺口：垂直整合程度（研发→原料→制造→分销）的说明
- 缺口：是否控制关键中间体供应的证据
- 证伪条件：若Moderna主要依赖第三方CMO完成制造，则多节点控制假说不成立

### earnings_validation: partial

2026年Q3实现净利润1.62亿美元、营收同比增长29.2%，提供了有日期的实际财务结果，部分验证商业化mRNA疫苗论点；但YTD经营现金流为-27.15亿美元，期末现金仅11.95亿美元，若年化消耗则账面现金不足4个月，现金跑道令人担忧，构成重大不确定性，故仅为partial。

- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 162,000,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 1,016,000,000, a change of +29.2%
- 反证 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -2,715,000,000 for 2026-01-01 to 2026-09-30
- 反证 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 1,195,000,000 for as of 2026-09-30
- 缺口：全年收入指引或管理层预期的叙述性披露
- 缺口：Q4季节性收入模式的说明（以判断YTD现金流是否为季节性低点）
- 缺口：可用流动资金总额（含有价证券）的叙述性描述
- 证伪条件：若2026年全年经营现金流仍为大幅负值且无新融资，则现金跑道不足将成为实质性风险

### counter_thesis: partial

主要证据中可提取的反论点包括：现金消耗速度（YTD经营现金流-27.15亿美元）与现金余额（11.95亿美元）严重失配，R&D支出单季高达5.83亿美元；但证据中缺乏竞争者蚕食市场份额、地缘政治风险（如mRNA知识产权争议）、COVID需求下滑具体数据等的叙述性分析，故反论点考察不完整，仅为partial。

- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -2,715,000,000 for 2026-01-01 to 2026-09-30
- 支持 [ev_03d3cc0f752ca4f1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001682852.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 1,195,000,000 for as of 2026-09-30
- 缺口：竞争对手（Pfizer/BioNTech）市场份额变化的具体数据
- 缺口：COVID-19疫苗需求长期趋势分析
- 缺口：地缘政治风险（如中国市场准入、欧盟监管）的叙述性讨论
- 缺口：估值压力（Mega cap市值与当前盈利能力对比）的披露
- 证伪条件：若COVID疫苗年需求大幅萎缩且mRNA癌症疫苗尚未商业化，则盈利可持续性假设不成立
- 证伪条件：若未来12个月内无新融资且经营现金流仍为负，则现金耗尽风险成为实质性反论点

### management_governance: unknown

证据中无任何关于管理层构成、CEO/CFO任期、董事会独立性、高管薪酬结构或任何内部调查的叙述性披露，无法对治理状况作出评估。

- 缺口：CEO及核心高管任期与继任计划的披露
- 缺口：董事会独立性及委员会构成
- 缺口：内部人持股情况及近期Form 4交易
- 缺口：是否存在未决监管调查或法律纠纷
- 证伪条件：若存在高管离职潮或未解决的SEC调查，则治理风险将升级为pending/partial

## NAUT · complete

审查记录：`state/serenity-reviews/NAUT-claudecli-d2b68987b30112ed3462.json`

### supply_chain_map: unknown

证据显示NAUT开发蛋白质组学平台（Nautilus Voyager），收入来自拨款（GrantRevenue）和服务（ServiceRevenue），但证据包中缺少具体上游供应商、关键原材料输入及下游终端用户的详细披露。仅能从10-Q前瞻性声明中确认产品定位。

- 支持 [ev_78ac054923691a93](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000034/naut-20260630.htm) (primary-document): naut:GrantRevenueMember 2026-04-01 2026-06-30 0001808805 naut:GrantRevenueMember 2025-04-01 2025-06-30
- 支持 [ev_78ac054923691a93](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000034/naut-20260630.htm) (primary-document): naut:ServiceRevenueMember 2026-04-01 2026-06-30 0001808805 naut:ServiceRevenueMember 2025-04-01 2025-06-30
- 缺口：上游关键原材料与仪器供应商名称
- 缺口：下游客户或合作药企的具体身份
- 缺口：供应链各节点的地理集中度信息
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现Nautilus Voyager平台的关键组件有多个现成替代供应商，无供应链独特性

### chokepoint_evidence: unknown

证据包中没有任何段落证明NAUT在蛋白质组学供应链中拥有供应集中度、替代壁垒或不可绕过的瓶颈地位。平台仍处于开发阶段，尚未商业化，无法评估其是否构成chokepoint。

- 缺口：蛋白质组学检测市场的供应集中度数据
- 缺口：竞争对手数量及替代技术路线分析
- 缺口：客户转换成本或锁定机制的证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现多家公司提供类似单分子蛋白质组学平台且已商业化
- 证伪条件：下游药企可轻松切换至质谱或其他蛋白质组学方法

### customer_dependency: unknown

证据仅显示收入分为拨款和服务两类，Q3 2026收入仅$234K，但无任何具体客户名称、采用案例或合作协议的披露。无法判断是否有实际客户依赖。

- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Revenue (Revenues): 234,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-10-27
- 缺口：具体客户名称或合作药企披露
- 缺口：设计验证合作或beta测试用户信息
- 缺口：拨款来源机构（如NIH等）的具体信息
- 证伪条件：发现已有药企或研究机构公开确认使用Nautilus Voyager平台

### pure_play: partial

NAUT仅有一个报告分部（ReportableSegment），前瞻性声明明确围绕Nautilus Voyager蛋白质组学平台，收入来源为相关拨款和服务。这表明高度聚焦于蛋白质组学/药物发现主题，但因平台尚在开发阶段、收入极低，主题收入敞口尚无法充分验证。

- 支持 [ev_04a516112b435eb7](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000034/naut-20260630.htm) (primary-document): naut:ReportableSegmentMember 2026-04-01 2026-06-30 0001808805 naut:ReportableSegmentMember 2025-04-01 2025-06-30
- 支持 [ev_76c2233b9aa9cd00](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000052/naut-20260930.htm) (primary-document): our expectations regarding the timing and progress of the development of the Nautilus Voyager platform (including our broadscale assay) and any commercialization timelines
- 缺口：商业化后主题收入占比的预估或指引
- 缺口：蛋白质组学以外是否有其他业务线的说明
- 证伪条件：公司宣布进入与蛋白质组学无关的业务领域，稀释主题敞口

### multi_node_control: unknown

证据包中没有任何段落表明NAUT控制供应链中两个或以上相连节点。公司专注于单一平台开发，无纵向整合的披露。

- 缺口：公司是否自研关键试剂、仪器硬件及软件分析的整合证据
- 缺口：从样品制备到数据分析全链条控制的证据
- 证伪条件：发现NAUT的平台硬件、试剂、软件均外包或依赖第三方

### earnings_validation: partial

准备阶段公司，以资金能力而非收入评判。XBRL显示现金仅$10.5M，但公司持有大量可供出售证券（国债、商业票据、公司债、政府机构债券），背景数据显示总流动性约$86.6M。9个月运营现金流出$40.1M（约$4.5M/月），R&D支出$10.2M/季度与平台开发一致。预估跑道约19个月，超过12个月门槛，可支撑下一阶段里程碑。但证据包内无法直接引用投资总额的确切数字，仅能确认现金偏低。

- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 10,467,000 for as of 2026-09-30
- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -40,107,000 for 2026-01-01 to 2026-09-30
- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 10,176,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -15,636,000 for 2026-07-01 to 2026-09-30
- 缺口：可供出售证券总额的直接引用（证据仅含XBRL标签，未含汇总金额）
- 缺口：管理层对资金充足性的明确声明（going concern评估）
- 证伪条件：总流动资产（含投资）实际低于12个月烧钱所需
- 证伪条件：发现going concern警告或即将到期的重大债务

### counter_thesis: unknown

可识别多个反面论据：1）平台仍处开发阶段，科学和技术验证风险高；2）收入极低（$234K/季），商业化时间不确定；3）每季度亏损$15.6M，持续消耗现金；4）蛋白质组学市场竞争激烈（质谱、SomaScan等替代路线）。跑道约19个月（financingRisk: false），短期内无强制融资稀释风险。但证据包缺少竞争格局、地缘政治和估值角度的具体数据，压力测试不完整。

- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Revenue (Revenues): 234,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-10-27
- 支持 [ev_71005e3236979ca2](https://data.sec.gov/api/xbrl/companyfacts/CIK0001808805.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -15,636,000 for 2026-07-01 to 2026-09-30
- 缺口：蛋白质组学市场竞争对手的具体数据与市场份额
- 缺口：估值倍数与同行对比分析
- 缺口：监管审批路径和时间表的风险评估
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Nautilus Voyager平台在科学验证中未达预期性能指标
- 证伪条件：竞争对手率先推出更优蛋白质组学平台并获药企广泛采用
- 证伪条件：现金耗尽前未能实现关键商业化里程碑导致高度稀释性融资
- 证伪条件：蛋白质组学在药物发现中的应用未如预期般增长

### management_governance: unknown

证据包中除了标准SEC合规声明外，没有关于管理层背景、治理结构、领导层变动或调查的具体信息。10-Q包含风险因素章节但证据未抽取相关内容。无法评估治理质量或领导层连续性。

- 支持 [ev_1dc83268797943b4](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000034/naut-20260630.htm) (primary-document): Smaller reporting company ☒ Emerging growth company o If an emerging growth company, indicate by check mark
- 缺口：CEO/CTO背景与任期信息
- 缺口：董事会独立性与构成
- 缺口：高管离职或继任计划
- 缺口：是否存在未决调查或诉讼
- 证伪条件：发现关键高管近期离职或正在接受SEC调查
- 证伪条件：治理结构存在严重缺陷（如创始人过度控制无制衡）

## NRIX · complete

审查记录：`state/serenity-reviews/NRIX-claude-3bec5d7817b1bc6f1dc8.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。上游为不具名合同制造商（提供原料药与成品药）和 CRO（开展临床试验），以及 Janssen 提供转租空间；公司以 DEL-AI 平台衍生的靶向蛋白降解候选药物（以 bexobrutideg 为代表）通过合作与授权协议输出给 Gilead、Sanofi、Pfizer 和 Roche 等制药公司作为下游合作方。结果方面，Roche 一次性授权费 6.53 亿美元（r4）、Sanofi 授权延期 3000 万美元（r2）及 Pfizer 合作收入增长（r3、r6、r7）与"DEL-AI 被大型制药公司持续采用带动收入增长"的论点一致；但 FY2025 总合作收入微降（r1）及 2026 年前九个月合作收入因 Gilead/Sanofi 研究期结束下降 520 万美元（r5）与该论点矛盾，说明现有合作深化依赖里程碑时点，存量合作自然终止的速度部分抵消了新合作的增长。

- 支持 [ev_7ce3951e5324636e](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Sublease Agreement, dated as of February 21 , 2025, between Janssen Research & Development, LLC and the Registrant
- 支持 [ev_8576c9e2398d49e3](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): We have sought third-party collaborators for the research, development and commercialization of some of our targeted protein degrader programs.
- 支持 [ev_bc38f33286334fc4](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): the Company granted Roche an exclusive, worldwide license, including with respect to the Company and its affiliates, to develop, manufacture, commercialize and otherwise exploit bexobrutideg
- 支持 [ev_33ec106ba54289a3](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Collaboration, Option and License Agreement, dated June 10, 2019, by and between the Registrant and Gilead Sciences, Inc.
- 支持 [ev_a6f6eea2f63c3172](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Collaboration and License Agreement, dated December 19, 2019, by and between the Registrant and Genzyme Corporation
- 支持 [ev_93350570f60edc2b](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): in September 2023 we entered into a collaboration with Seagen Inc. (now a part of Pfizer)
- 支持 [ev_e9bf76734c4d52c0](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): In June 2026, the Company entered into a strategic collaboration with F. Hoffmann-La Roche Ltd. and Genentech, Inc. (together, Roche), to develop, manufacture, commercialize and otherwise exploit bexobrutideg (NX-5948)

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒。原文仅披露专利组合（自有及与 Gilead 共有）和商业秘密作为自身保护屏障，同时承认依赖第三方 IP 许可及商业生产工艺，属于公司依赖外部方的反证；未点名任何具体竞争对手。公司自身执行 DEL-AI 平台（模型/软件）和药物候选设计两个环节，商业生产明确依赖第三方，销售和服务节点在原文中均未出现。

- 支持 [ev_c6a5d38e963892db](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): we have 12 U.S. patents, 24 U.S. patent applications, 23 foreign patents and 121 foreign applications that we own
- 支持 [ev_4f06b8f2ac5c31a4](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): three U.S. patents, eight pending U.S. patent applications, five foreign patents and 88 foreign patent applications that we co-own with Gilead
- 支持 [ev_b2bda74743262712](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): We also rely on trade secret protection for our know-how, confidential and proprietary information and continuing technological innovation to develop and maintain our competitive position.
- 反证 [ev_21267f0546feff46](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): to maintain our licenses to use intellectual property owned or controlled by third parties
- 反证 [ev_b290e98e659680be](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): we do not know which processes we will use for commercial manufacture of our future products, or which technologies owned or controlled by third parties may prove important or essential to those processes.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。NRIX 尚无商业化产品，全部收入来自与 Gilead、Sanofi、Pfizer、Roche 的平台研究合作协议。原文披露了具名付款方及实际收到的金额（FY2025 合作收入 5398 万美元，其中 Pfizer 2568 万；迄今累计收到 12 亿美元），构成有付款记录的具名客户证据。与罗氏于 2026 年 6 月新签合作属合作公告，尚无使用或付款细节。无任何终端客户对公司产品的采用记录，亦无基于销售的里程碑或特许权使用费收入。

- 支持 [ev_f9c7484a8fffe469](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Pfizer 25,684 18,847 6,837 Total collaboration revenue $ 53,980 $ 54,549 $ (569)
- 支持 [ev_0b3cd9e9fddee11b](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Our collaboration revenue decreased by $0.6 million during the year ended November 30, 2025, compared to the year ended November 30, 2024
- 支持 [ev_949e5b312bda2900](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): we have received $1.2 billion in non-dilutive financing from these collaborators and we are eligible to receive up to $7.2 billion in potential future fees and milestone payments
- 支持 [ev_6a85b6392fa0532f](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): the Company’s collaboration revenue was $54.0 million for the year ended November 30, 2025, of which revenue of $25.7 million was recognized related to the Company’s collaboration agreement with Pfizer
- 支持 [ev_ad83549cf6c724bd](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): in June 2026 we entered into a collaboration with Roche
- 支持 [ev_883ad029d2d85a1a](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): the Company entering into the Roche Collaboration Agreement during the three months ended August 31, 2026

### pure_play: pass

证据明确显示公司仅作为单一报告业务段运营，所有收入均来自协作许可安排，属于靶向蛋白质降解单一主题的纯Play。

- 支持 [ev_dec9ea681453f9da](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): The Company operates and manages its business as one reportable and operating segment.
- 支持 [ev_4364c698653de8b7](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Our revenue to date has been generated from payments received pursuant to collaboration and license arrangements with strategic partners.
- 证伪条件：若公司进行与蛋白质降解无关的多元化收购或业务扩张，则需重新评估

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连。原文仅披露专利组合（自有及与 Gilead 共有）和商业秘密作为自身保护屏障，同时承认依赖第三方 IP 许可及商业生产工艺，属于公司依赖外部方的反证；未点名任何具体竞争对手。公司自身执行 DEL-AI 平台（模型/软件）和药物候选设计两个环节，商业生产明确依赖第三方，销售和服务节点在原文中均未出现。

- 支持 [ev_1fd71afe5ef62227](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): we have a strong global intellectual property position and substantial know how and trade secrets relating to our DEL-AI platform and drug candidates.
- 支持 [ev_058d42dd021e743a](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): The expected expirations for issued patents and patents that may issue from pending applications covering our clinical candidates are between the years 2039 and 2044 for bexobrutideg; 2039 and 2042 for zelebrudomide; and 2040 and 2043 for NX-1607.
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。上游为不具名合同制造商（提供原料药与成品药）和 CRO（开展临床试验），以及 Janssen 提供转租空间；公司以 DEL-AI 平台衍生的靶向蛋白降解候选药物（以 bexobrutideg 为代表）通过合作与授权协议输出给 Gilead、Sanofi、Pfizer 和 Roche 等制药公司作为下游合作方。结果方面，Roche 一次性授权费 6.53 亿美元（r4）、Sanofi 授权延期 3000 万美元（r2）及 Pfizer 合作收入增长（r3、r6、r7）与"DEL-AI 被大型制药公司持续采用带动收入增长"的论点一致；但 FY2025 总合作收入微降（r1）及 2026 年前九个月合作收入因 Gilead/Sanofi 研究期结束下降 520 万美元（r5）与该论点矛盾，说明现有合作深化依赖里程碑时点，存量合作自然终止的速度部分抵消了新合作的增长。

- 支持 [ev_6081ec2b44e787d6](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Our license revenue was $30.0 million for the year ended November 30, 2025, and is related to the Sanofi License Extensions.
- 支持 [ev_a7bc5310b49f2b5a](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): the recognition of revenue from our collaboration with Pfizer due to a higher percentage of completion from research activities in the period and the achievement of a research milestone
- 支持 [ev_661889546b26dead](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): Our license revenue was $653.2 million for the three and nine months ended August 31, 2026, and represents the portion of the upfront payment received for the Development and Commercialization License under the Roche Collaboration Agreement.
- 支持 [ev_a9716e6c42d402f9](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): For the three and nine months ended August 31, 2026, the Company recognized collaboration revenue related to the Pfizer Agreement of $ 9.7 million and $ 19.4 million, respectively
- 支持 [ev_762a6d8c4abb1e04](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): Our collaboration revenue increased by $12.0 million during the three months ended August 31, 2026, compared to the three months ended August 31, 2025, primarily due to increased revenue from our collaboration with Sanofi due to the achievement of a development milestone.
- 反证 [ev_4704cafd298f3d9d](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Our collaboration revenue decreased by $0.6 million during the year ended November 30, 2025, compared to the year ended November 30, 2024, primarily due to a decrease in revenue from our collaborations with Sanofi and Gilead as we concluded the initial research term for certain drug targets.
- 反证 [ev_03516647d2c0fdd9](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): Our collaboration revenue decreased by $5.2 million during the nine months ended August 31, 2026, compared to the nine months ended August 31, 2025, primarily due to the decrease in revenue from our collaborations with Gilead and Sanofi as we concluded the initial research term for certain drug targets.

### counter_thesis: partial

证据涵盖了供应端（中国CMO集中风险、关税影响）和IP替代风险（竞争性专利申请密集）。但需求端替代路径（竞品药物方案）、地缘政治对临床试验的影响、以及估值压力均未在证据中出现。对冲层次不完整，仅为partial。

- 支持 [ev_913b99c3bd9a502f](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): in April 2025, the United States announced extensive tariffs on goods imported from China, where certain of our third-party manufacturers and suppliers are located
- 支持 [ev_f78d344713d4f3e7](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Many companies have filed, and continue to file, patent applications related to novel protein degradation therapies that target disease-causing proteins.
- 支持 [ev_9c939ea40138cead](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000016/nrix-20251130.htm) (primary-document): Our systems for complying with current good manufacturing practices (cGMPs), manufacturing process development with our third-party manufacturers and scale-up are at an early stage.
- 反证 [ev_1e8dac93021e404b](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): will need substantial additional funding to support its continuing operations and pursue its long-term business plan
- 缺口：竞争性蛋白质降解疗法已进入同一适应症的具体证据
- 缺口：估值压力分析（P/S、市值与管线价值对比）
- 缺口：主要合作伙伴（Sanofi/Gilead/Roche）终止协议的风险情景
- 缺口：临床失败概率及其对收入的影响
- 证伪条件：若竞争对手的蛋白质降解候选药物在相同适应症取得更好的临床数据，则thesis受到实质性冲击
- 证伪条件：若Roche/Gilead/Sanofi任一终止主要协议，则收入基础显著受损

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO（Arthur T. Sands）和CFO（Hans van Houte）均已在2026年10月13日的10-Q签名中确认在任；董事会主席Julia P. Gregory自2024年5月起任职，代理声明中未披露任何职位空缺或未定继任；证据中无任何政府、监管或董事会调查的披露。

- 支持 [ev_9e36b4c1792bcadd](https://www.sec.gov/Archives/edgar/data/1549595/000114036126011492/ny20064945x1_def14a.htm) (primary-document): Arthur T. Sands, M.D., Ph.D. 64 President, Chief Executive Officer and Director Hans van Houte 60 Chief Financial Officer
- 支持 [ev_be929d3d6dbe6751](https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm) (primary-document): Arthur T. Sands, M.D., Ph.D. President, Chief Executive Officer and Director (Principal Executive Officer) Date: October 13, 2026 By: /s/ H ANS VAN H OUTE Hans van Houte Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_bb3e51fad29ffda6](https://www.sec.gov/Archives/edgar/data/1549595/000114036126011492/ny20064945x1_def14a.htm) (primary-document): Julia P. Gregory has served as Chair of our Board of Directors since May 2024 and as a member of our Board of Directors since August 2019.
- 支持 [ev_9278c8b4f62ebc89](https://www.sec.gov/Archives/edgar/data/1549595/000114036126011492/ny20064945x1_def14a.htm) (primary-document): Arthur T. Sands has served as our President since June 2020 and as our Chief Executive Officer and a member of our Board of Directors since September 2014.
- 支持 [ev_05996362532b60f9](https://www.sec.gov/Archives/edgar/data/1549595/000114036126011492/ny20064945x1_def14a.htm) (primary-document): Hans van Houte has served as our Chief Financial Officer since June 2020 and has led our finance team since 2015.

## NTRA · complete

审查记录：`state/serenity-reviews/NTRA-claude-904949e70cc76b045900.json`

### supply_chain_map: pass

依赖少数供应商（含单一来源），与医疗机构和合作实验室协作；收入集中于 Signatera、Panorama、Horizon 三类检测。

- 支持 [ev_17316dcd0d39652c](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): we rely on a limited number of suppliers or, in some cases, single suppliers, for some of our laboratory instruments and materials
- 支持 [ev_ac41dadc6e2f188f](https://www.sec.gov/Archives/edgar/data/1604821/000162828026071145/ntra-20260930.htm) (primary-document): our reliance on collaborators such as medical institutions, contract laboratories, laboratory partners, and other third parties
- 支持 [ev_46f50f9b9515aaa6](https://www.sec.gov/Archives/edgar/data/1604821/000162828026071145/ntra-20260930.htm) (primary-document): a significant portion of our revenues will be derived from sales of Signatera, Panorama, and Horizon

### chokepoint_evidence: partial

Signatera 获 CMS 的 ADLT 资格，形成报销与证据壁垒；但肿瘤检测领域竞争者众多。

- 支持 [ev_fe65f50c562babf1](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): Signatera has been granted Advanced Diagnostic Laboratory Test, or ADLT, status by the Centers for Medicare & Medicaid Services.
- 反证 [ev_1075f4b7876dd90e](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): In the field of oncology, we compete with various companies that offer or seek to offer competing solutions

### customer_dependency: partial

商业保险覆盖政策提供需求支撑，但缺少客户或付款方集中度数据。

- 支持 [ev_8c31d250beea7102](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): Signatera is also covered under the coverage policies of certain commercial third-party payers
- 缺口：客户或付款方集中度数据

### pure_play: partial

AI 用于 Panorama 检测的结果判定，是诊断业务中的辅助组件，不是核心业务。

- 支持 [ev_e68c4fbe73f4c865](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): Panorama leverages artificial intelligence to enable highly accurate results on samples for which a result would otherwise be difficult to determine.
- 缺口：AI 相关收入占比

### multi_node_control: partial

自建实验室并扩张产能，但证据包未显示对上游或数据节点的控制。

- 支持 [ev_baffcad7aeab18b0](https://www.sec.gov/Archives/edgar/data/1604821/000162828026071145/ntra-20260930.htm) (primary-document): our ability to operate our laboratory facilities and meet expected demand, and to successfully scale our operations
- 缺口：节点控制的一手证据

### earnings_validation: pass

2026 年前三季度经营活动现金流为正，约 1.389 亿美元。

- 支持 [ev_384411bbb373592b](https://www.sec.gov/Archives/edgar/data/1604821/000162828026071145/ntra-20260930.htm) (primary-document): Net cash provided by operating activities 138,895 141,413

### counter_thesis: pass

持续亏损、股权稀释与 FDA 监管 LDT 的风险已用原文检验。

- 支持 [ev_44145ae63992e6ce](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): We have incurred net losses each year since our inception in 2003.
- 反证 [ev_bdb814a354081548](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): investors in our common stock may be materially diluted.
- 反证 [ev_3e2c79fcdfa5410e](https://www.sec.gov/Archives/edgar/data/1604821/000110465926020881/ntra-20251231x10k.htm) (primary-document): if the FDA were to begin actively regulating our tests, we could incur substantial costs and delays
- 证伪条件：Signatera 检测量连续两个季度放缓
- 证伪条件：经营现金流转负

### management_governance: partial

按 Serenity 规则：一手材料尚未证明领导层连续。摘录仅为交易申报，未确认现任 CEO 和 CFO，也未披露正在进行的调查或未解决的继任事项；这些问题仍无法确定。现有状态提及关联方投资，但所给摘录没有支持该事项的原文。

- 支持 [ev_f2f604a5de30add0](https://www.sec.gov/Archives/edgar/data/1604821/000164664926000047/xslF345X06/form4-12212026_081201.xml) (primary-document): X Director 10% Owner Officer (give title below) X Other (specify below) CO-FOUNDER
- 缺口：确认现任 CEO 和 CFO 的资料
- 缺口：足以判断是否存在未结调查的资料
- 缺口：足以判断 CEO、CFO 或董事会主席是否存在未解决继任事项的资料
- 缺口：关联方投资的支持性原文

## NVCT · complete

审查记录：`state/serenity-reviews/NVCT-claudecli-0c08039ffb2bd7e4d249.json`

### supply_chain_map: partial

上游授权方（Haisco）和公司产品（NXP100/NXP200/NXP900）有所描述，但下游用户（医院、患者、处方医生）及制造/分发链条无具体披露，供应链仅部分可见。

- 支持 [ev_5cfa752c0c6b01f0](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Completed in licensing of two potentially best-in-class drug candidates from Haisco Pharmaceutical Group
- 支持 [ev_cc2153775d439328](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Nuvectis Pharma, Inc. is a clinical stage biopharmaceutical company focused on the development of innovative therapies for the treatment of immune complement-related conditions and oncology
- 缺口：制造合同伙伴或CMO披露
- 缺口：下游医院/支付方/处方医生关系
- 缺口：原材料/API供应商信息
- 证伪条件：发现Nuvectis自主生产或拥有多层供应链节点的证据

### chokepoint_evidence: unknown

证据文件中无任何供应集中度或替代壁垒的数据。ciprocopan相对竞争品的治疗差异化（剂型便利）属于临床区分，而非供应链瓶颈。Serenity方法要求具体的供应集中或替代壁垒，本包中无此类证据。

- 缺口：全球供应商数量/市占率数据
- 缺口：关键原材料或API的集中度证明
- 缺口：竞争对手替代所需的切换成本或认证时间
- 证伪条件：发现多家可快速替代NXP100供应的CFBi原材料供应商

### customer_dependency: unknown

NXP100已于2026年7月在中国获批PNH适应症，但证据中无任何商业客户采用记录、处方量或销售数据。FDA审批路径尚在讨论中，美国商业化未启动，无法确认下游客户依赖关系。

- 支持 [ev_4840fe1fdc751d63](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (sec-8k): ciprocopan achieved its first global approval (in China), for the treatment of patients with PNH previously untreated with complement inhibitors
- 缺口：中国商业化后的处方量或患者数量
- 缺口：与医院/支付方的合作协议
- 缺口：美国FDA批准或NDA/BLA提交记录
- 证伪条件：发现Haisco已独立在中国商业化导致Nuvectis无实际客户控制权的证据

### pure_play: unknown

公司全部管线（NXP100补体抑制剂、NXP200 BRAF抑制剂、NXP900 SRC激酶抑制剂）均集中于临床阶段药物开发，无非医疗业务或多元化业务段，属于纯粹临床期生物制药。

- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现公司持有非医疗/非药物开发业务的证据

### multi_node_control: unknown

证据中无公司控制两个或以上相连供应链节点的信息。公司从Haisco取得授权，本身为纯粹临床开发方，无垂直整合的证据。

- 缺口：制造节点控制（自建产能或长期独家CMO协议）
- 缺口：分发/商业化节点控制
- 缺口：原材料节点控制
- 证伪条件：发现公司已控制API生产与制剂生产两个独立节点的证据

### earnings_validation: pass

临床准备阶段公司，不要求营收。已披露Q3 2026末现金$140.7M，扣除一次性许可费后季度经常性净亏损约$580万，公司明确声明资金可支撑至2029年下半年（约34.9个月），远超12个月里程碑资金要求，无融资风险。

- 支持 [ev_2763fa706dad2d49](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Cash and cash equivalents were $140.7 million as of September 30, 2026
- 支持 [ev_4840fe1fdc751d63](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (sec-8k): We expect this funding to support our operations into the second half of 2029, providing a runway that extends well beyond multiple potential value-creating clinical and regulatory milestones
- 支持 [ev_2763fa706dad2d49](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Net of the up-front license payment, the one-time milestone associated with NXP900 and non-cash stock-based compensation, the net loss for the third quarter 2026 was $5.8 million
- 证伪条件：发现实际季度现金消耗远超披露数字导致runway低于12个月的证据

### counter_thesis: partial

NXP800（ev_daa04f7d897204e1）已终止，是具体的项目失败事实。Fabhalta被明确点名为已上市竞争品（每日两次口服CFBi）。但证据中无系统性地从供应、需求、替代、地缘政治、估值角度压力测试论点的文字；且资金runway 34.9个月（financingRisk=false），股权稀释风险已大幅降低。

- 支持 [ev_daa04f7d897204e1](https://clinicaltrials.gov/study/NCT05226507) (clinicaltrials-gov): Overall status: TERMINATED
- 支持 [ev_4840fe1fdc751d63](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (sec-8k): FDA discussions ongoing regarding the U.S. regulatory path forward for ciprocopan in patients with PNH
- 反证 [ev_daa04f7d897204e1](https://clinicaltrials.gov/study/NCT05226507) (clinicaltrials-gov): A Phase 1 Clinical Study of NXP800 in Subjects With Advanced Cancers and Expansion in Subjects With Ovarian Cancer. Highest listed phase: Phase 1. Overall status: TERMINATED
- 反证 [ev_bb03630e1264590a](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Fabhalta—the twice-daily oral CFBi
- 缺口：对ciprocopan vs Fabhalta/iptacopan头对头疗效差异的系统分析
- 缺口：地缘政治风险（中国供应/授权依赖）的评估
- 缺口：估值与同类临床期公司的对比
- 缺口：NXP900和NXP200在美国市场的监管路径不确定性
- 证伪条件：FDA拒绝接受以中国数据包支持美国NDA的证据
- 证伪条件：Haisco在全球其他地区独立商业化导致Nuvectis授权价值大幅缩水的证据

### management_governance: partial

CEO Ron Bentsur同时兼任董事长（双重角色），新聘SVP Dustin Little（前AstraZeneca十年）加强了补体项目临床能力。无任何调查、法律纠纷或继任危机的披露。但证据中无独立董事会成员、治理结构或审计委员会信息，治理细节不完整。

- 支持 [ev_4840fe1fdc751d63](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (sec-8k): said Ron Bentsur, Chairman and Chief Executive Officer of Nuvectis
- 支持 [ev_acfe2cc974d0f24e](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): Dustin Little, MD, joined Nuvectis as Senior Vice President, Head of the Complement program, in September 2026
- 支持 [ev_acfe2cc974d0f24e](https://www.sec.gov/Archives/edgar/data/1875558/000110465926122360/tm2628939d1_ex99-1.htm) (primary-document): From 2016-2026, Dr. Little worked at Astra Zeneca and most recently served as Global Clinical Head, Late Cardiovascular, Renal, and Metabolism (CVRM)
- 缺口：独立董事会成员及委员会结构
- 缺口：内部人持股比例及近期内部人交易
- 缺口：审计师及相关治理声明
- 证伪条件：发现CEO/Chairman持有未披露利益冲突或监管调查的证据

## NVDA · complete

审查记录：`state/serenity-reviews/NVDA-claudecli-5d2bef05a60b5e3348a3.json`

### supply_chain_map: unknown

证据中明确列出了上游封装/基板供应商（Amkor、IBIDEN、Samsung Electro-Mechanics等），产品层（Vera Rubin NVL72系统、Vera CPU、GPU、网络）以及下游具名客户（CoreWeave、Google Cloud、Microsoft Azure、Oracle、Meta、Anthropic等），供应链上下游关系具体。

- 支持 [ev_a24bc3ab83af5791](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): racks running at partners including CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure and Nebius
- 支持 [ev_d31a39a0af8cb7a9](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Expanded collaboration with Meta on AI agent Muse and its family of models, with Meta planning expanded deployment of Vera Rubin
- 缺口：引用不存在或原文无法匹配
- 证伪条件：上游供应商公开切换至竞争对手GPU平台的证据
- 证伪条件：主要下游客户取消或大幅削减NVIDIA采购订单的披露

### chokepoint_evidence: partial

CUDA生态系统（1100万以上开发者）构成实质性替换壁垒，但证据中未披露NVIDIA在AI加速器市场的具体份额数字，也无竞争对手被明确排挤出局的事实。AI增长本身不足以证明卡脖子地位，市场集中度数据缺失。

- 支持 [ev_7a9799f5130ef1e4](https://blogs.nvidia.com/blog/20-years-cuda/) (primary-document): more than 11 million developers build on CUDA across the computing stack
- 支持 [ev_18276e0fe24d4bae](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Data Center revenue of $107.6 billion, up 110% from a year ago
- 缺口：AI加速器全球市场占有率的具体百分比
- 缺口：竞争对手（AMD、Google TPU、AWS Trainium）被替换或失去份额的具体事实
- 缺口：供应地理集中度数据
- 证伪条件：竞争对手GPU在主要超大规模云厂商工作负载中占据显著份额的披露
- 证伪条件：CUDA之外的替代平台获得大规模客户迁移的证据

### customer_dependency: unknown

证据中明确列出了多家超大规模云服务商和AI原生企业对Vera Rubin产品的具体部署，包括CoreWeave、Google Cloud、Microsoft Azure、Oracle、Meta、OpenAI、Anthropic等，客户依赖关系有具体披露。

- 支持 [ev_a24bc3ab83af5791](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): racks running at partners including CoreWeave, Google Cloud, Microsoft Azure, Oracle Cloud Infrastructure and Nebius, and coming online soon at SpaceXSI
- 支持 [ev_a24bc3ab83af5791](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): leading AI natives, cloud providers and neoclouds, including CoreWeave, Meta, Nebius, Nscale, OpenAI and Verda, are building with NVIDIA Vera CPUs
- 缺口：客户营收集中度（前五客户占比）
- 缺口：合同锁定期或再认证周期的具体披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：主要客户公开宣布大规模转向竞争对手加速器平台
- 证伪条件：客户营收或采购量同比下降的披露

### pure_play: unknown

数据中心营收1076亿美元占当季总营收1158亿美元约93%，主题收入敞口高度集中。边缘计算（82亿美元）为次要业务，整体业务结构接近AI加速计算纯玩。

- 支持 [ev_18276e0fe24d4bae](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Revenue of $115.8 billion, up 103% from a year ago
- 支持 [ev_18276e0fe24d4bae](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Data Center revenue of $107.6 billion, up 110% from a year ago
- 缺口：引用不存在或原文无法匹配
- 证伪条件：非AI业务营收占比大幅上升并稀释主题敞口的分部数据

### multi_node_control: unknown

NVIDIA同时控制GPU/CPU芯片设计节点（Vera Rubin、Vera CPU）、网络/互联节点（Spectrum-X、BlueField DPU）以及软件平台节点（CUDA），并以NVL72形式提供整机架系统集成，构成跨越至少三个相连供应链节点的控制。

- 支持 [ev_bc317cbb306a456a](https://blogs.nvidia.com/blog/gtc-washington-dc-gilad-shainer/) (primary-feed): from servers, CPUs, GPUs and LPUs to DPUs, NICs and switches
- 支持 [ev_7a9799f5130ef1e4](https://blogs.nvidia.com/blog/20-years-cuda/) (primary-document): more than 11 million developers build on CUDA across the computing stack
- 缺口：每个节点的具体营收拆分或毛利率贡献
- 缺口：引用不存在或原文无法匹配
- 证伪条件：NVIDIA放弃某一关键节点业务（如出售网络部门）的公告

### earnings_validation: pass

2026年10月25日结束的第三财季实际已公布：营收1158亿美元（同比+103%），净利润652.87亿美元，数据中心营收1076亿美元（同比+110%），财务数据充分验证AI加速计算论点。

- 支持 [ev_328262b3ee5fcca9](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Revenue $ 115,844 $ 57,006 $ 293,681 $ 147,811
- 支持 [ev_328262b3ee5fcca9](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Net income $ 65,287 $ 31,910 $ 183,297 $ 77,107
- 支持 [ev_18276e0fe24d4bae](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): Data Center revenue of $107.6 billion, up 110% from a year ago
- 证伪条件：实际营收或毛利率大幅低于指引的后续财报

### counter_thesis: unknown

证据中明确点名了中国出口限制（下季度不计入中国数据中心营收）和国家安全调查两项反论点，但缺少对竞争替代路径（AMD、Google TPU、定制ASIC）的正面检验，估值风险亦无量化分析。已检验的反论点有限，尚未达到全通过标准。

- 支持 [ev_a24bc3ab83af5791](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): NVIDIA is not assuming any Data Center compute revenue from China in its outlook
- 支持 [ev_c0998c3cc38bb1c6](https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee) (primary-document): advanced silicon technologies and the emergence of artificial and superintelligence present unprecedented challenges for national security
- 反证 [ev_a24bc3ab83af5791](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) (primary-document): NVIDIA is not assuming any Data Center compute revenue from China in its outlook
- 缺口：竞争替代路径（AMD MI系列、Google TPU、AWS Trainium）的具体份额或客户迁移数据
- 缺口：估值倍数与历史或同业的对比分析
- 缺口：需求侧风险（AI支出周期下行）的量化压力测试
- 缺口：引用不存在或原文无法匹配
- 证伪条件：主要超大规模客户公开宣布转向非NVIDIA加速器并削减NVIDIA订单
- 证伪条件：监管机构对NVIDIA产品实施出口禁令并影响超过20%营收

### management_governance: unknown

Jensen Huang于2026年11月12日辞职后于11月23日复职，继任问题已解决；但由独立律师事务所主导的针对Jensen本人涉及外国情报活动的独立调查明确声明将继续进行至结论，属未解决的调查事项，依规则应维持partial而非pass。

- 支持 [ev_82a475349174de34](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director) (primary-document): Jensen Huang has been reinstated as President and Chief Executive Officer and as a member of the Board
- 支持 [ev_82a475349174de34](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director) (primary-document): The Board of Directors voted unanimously to reinstate Mr. Huang following a series of discussions and meetings
- 反证 [ev_82a475349174de34](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director) (primary-document): in light of recent reporting that Mr. Huang has been the target of a foreign intelligence effort
- 缺口：独立调查的预计结案时间或中期调查结论
- 缺口：首席合规官（新职位）任命进展
- 缺口：引用不存在或原文无法匹配
- 证伪条件：调查结论对Jensen Huang个人产生实质性法律或监管后果的披露
- 证伪条件：独立调查发现国家安全或公司机密遭到实质性泄露的声明

## OABI · complete

审查记录：`state/serenity-reviews/OABI-claude-25287421b6e1c26f18e6.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 4 条原文）。供应链图谱：公司以 xPloration® AI 筛选平台及抗体发现技术向制药/生物科技企业和学术机构授权，上游依赖未具名合同制造商提供仪器耗材及未具名第三方 IP 许可方，下游收入来自合作伙伴的许可费、研究服务费、里程碑及特许权使用费。论文核验：FY2025 总收入同比下降 29%（$1867 万 vs $2639 万）、服务收入下降 39%，构成反证；但 2026 年前九个月总收入同比增长 209%（$3184 万 vs $1029 万），xPloration 收入增长 165%、Q3 单季增长 850%，服务收入增长 48%，并于 2026 年 8 月新签 $1250 万合作协议，均与 AI 产品采用增长论文一致，正反两面证据并存，2026 年加速增长方向与论文一致。

- 支持 [ev_e1adf8209f33f308](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): the license agreement, dated December 4, 2018, as amended on June 30, 2021, October 21, 2022, and December 22, 2023, by and between F. Hoffmann-La Roche Ltd (“Roche”) and the Company’s subsidiary Icagen
- 支持 [ev_22077dca4a1da7f7](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): This includes xPloration®, the Company's AI-powered, high-throughput single B-cell screening platform.
- 支持 [ev_099972a8f41f22dd](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): The Company’s technology platform creates and screens diverse antibody repertoires and is designed to quickly identify optimal antibodies and other target-binding proteins for its partners’ drug development efforts.
- 支持 [ev_4bd52da9c4e3edba](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration®, the Company's AI-powered, high-throughput single B-cell screening platform
- 支持 [ev_17540cf141784c23](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): OmniAb, Inc. (“OmniAb” or the “Company”) is a biotechnology company that licenses cutting-edge discovery research technology to the pharmaceutical and biotech industries and academic institutions to enable the discovery of next-generation therapeutics. The Company’s technology platform creates and screens diverse antibody repertoires and is designed to quickly identify optimal antibodies and other target-binding proteins for its partners’ drug development efforts.
- 支持 [ev_797aeac93e23c822](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): licenses cutting-edge discovery research technology to the pharmaceutical and biotech industries and academic institutions to enable the discovery of next-generation therapeutics.
- 支持 [ev_337a0a32c949eebe](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): the Company sold, transferred, assigned and conveyed to Angelini, and Angelini purchased, acquired and accepted from the Company, all of the Company’s rights, title and interest in and to the transferred assets

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 19 条原文）。公司自有 OmniAb 转基因动物和 xPloration 筛选平台的专利组合（company_controls），并持有斯坦福大学、斯克里普斯研究所及应用生物医学科学研究所三个独家授权（company_depends）；无文件点名任何竞争对手。公司自行承担抗原计算设计、xPloration AI 软件平台、NGS 数据挖掘、转基因动物生产、直接许可销售以及合作研究服务等六个环节。

- 支持 [ev_f525f6baf9efdaab](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We own patents directed to OmniAb animals and related inventions, including 29 issued patents in the United States
- 支持 [ev_742b3c9e4d1483eb](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): The patent portfolio includes seven issued patents in the U.S., three granted European patents, one issued patent in China, and seven issued patents in Japan
- 支持 [ev_7ee36499a9b86d5d](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We also rely on trade secrets to protect aspects of our business that are not amenable to, or that we do not consider appropriate for, patent protection
- 支持 [ev_76729238b2967baf](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): We believe the OmniAb animals comprise the most diverse host systems available in the industry
- 支持 [ev_a062e8227d7231a1](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Our transgenic animal therapeutic antibody platforms, including OmniRat, OmniMouse and OmniChicken, produce naturally optimized antibodies with human sequences in animals. Our OmniAb antibody platform patent portfolio includes patents and applications obtained upon the acquisition of OMT in January 2016 and Crystal Bioscience in October 2017.
- 支持 [ev_e6bb9b454e84d790](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): The patent portfolio includes seven issued patents in the U.S., three granted European patents, one issued patent in China, and seven issued patents in Japan, as well as five pending U.S. patent applications, three pending European patent applications, three pending Chinese patent applications, and counterpart patent applications issued and pending in other countries.
- 支持 [ev_d2e22d2cbef3682f](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): We believe the OmniAb animals comprise the most diverse host systems available in the industry.
- 支持 [ev_07e9bf58bb89fb43](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We own patents directed to OmniAb animals and related inventions, including 29 issued patents in the United States, eight issued patents in Europe, seven issued patents in Japan, five issued patents in China
- 反证 [ev_0585fae0a564031c](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): we obtained an exclusive license from Stanford University directed to screening methods using transmembrane and cell-surface proteins
- 反证 [ev_a97b70342ab7de06](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We also have an exclusive license from The Scripps Research Institute to technology related to ultralong CDRH3s
- 反证 [ev_56e6002e09ec30fb](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): OmniAb has an exclusive license from the Applied Biomedical Science Institute to a family of patent applications relating to the Picobody® technology
- 反证 [ev_c846bd62d5ee1b96](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We also have an exclusive license from The Scripps Research Institute to technology related to ultralong CDRH3s.
- 反证 [ev_bf65e378f8934d6f](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): OmniAb has an exclusive license from the Applied Biomedical Science Institute to a family of patent applications relating to the Picobody® technology.
- 反证 [ev_c85976bba11843e0](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): We also have a non-exclusive license from Stanford University to two patent families relating to methods for extracting samples from microcapillary arrays
- 反证 [ev_c3e7ca841ecde5d0](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): we obtained an exclusive license from Stanford University directed to screening methods using transmembrane and cell-surface proteins and related compositions and kits
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 19 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了明确的采用指标：截至2026年9月30日有111个活跃合作方、433个活跃项目、34个临床项目和3个已获批产品；2025年度Partner A、B、C分别贡献15%、12%、10%收入，均为付费使用证据；2026年8月新签协议含不可退还的1250万美元预付款，属于已承诺支出。原文无单纯合作公告（不含付款或使用）可列入partnership栏。主要风险为高度客户集中（3家合作方占83%应收款净额）及合作方无惩罚终止权。

- 支持 [ev_35ecd527ed1f7d16](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): December 31, 2025 107 407 32 3
- 支持 [ev_8aff728d6a937320](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): September 30, 2026 111 433 34 3
- 支持 [ev_5e9ca72a70c833d7](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Active programs represents a program for which research work has commenced or where an antigen is introduced into our animals and remains so as long as the program is actively being developed or commercialized.
- 支持 [ev_396ee953dc374b57](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Partner A 15 % 12 % Partner B 12 % (1) Partner C 10 % (1)
- 支持 [ev_8499291548d00f8c](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): In August 2026, the Company entered into a research collaboration and license agreement with a pharmaceutical company that included a nonrefundable $ 12.5 million upfront payment.

### pure_play: pass

公司明确只运营单一业务分部，所有收入均来源于抗体发现平台（许可证、服务、里程碑、royalty），无多元化收入分散主题敞口。

- 支持 [ev_293d76d090be3a06](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): The Company manages its business as one operating segment.
- 支持 [ev_61be3199281d8367](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): The Company’s revenue is typically derived from license agreements with its partners and consists of: (i) upfront or annual payments for technology access (license revenue), (ii) payments for the performance of research services (service revenue), (iii) downstream payments in the form of preclinical, intellectual property, clinical, regulatory, and commercial milestones (milestone revenue) and (iv) royalties
- 证伪条件：若公司进入与抗体发现无关的新业务板块，则纯粹度降低

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（data、model_software、design、manufacturing、sales、service）（沿用上次核实、仍在当前文件中的 19 条原文）。公司自有 OmniAb 转基因动物和 xPloration 筛选平台的专利组合（company_controls），并持有斯坦福大学、斯克里普斯研究所及应用生物医学科学研究所三个独家授权（company_depends）；无文件点名任何竞争对手。公司自行承担抗原计算设计、xPloration AI 软件平台、NGS 数据挖掘、转基因动物生产、直接许可销售以及合作研究服务等六个环节。

- 支持 [ev_09b4b67dcc936d7d](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): computational antigen design and immunization methods, paired with high-throughput single B cell phenotypic screening
- 支持 [ev_309418f2f6935166](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration, our AI-powered, high-throughput single B-cell screening platform. The xPloration platform includes an instrument, proprietary single-use consumables, software and related services
- 支持 [ev_6386be350c760410](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): mining of next-generation sequencing datasets with custom algorithms
- 支持 [ev_2d556858baf5b02c](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Our transgenic animal therapeutic antibody platforms, including OmniRat, OmniMouse and OmniChicken, produce naturally optimized antibodies with human sequences in animals
- 支持 [ev_a697a9c930a2756a](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Our license agreements with pharmaceutical and biotechnology partners generally include: (i) upfront or, in some instances, annual payments for technology access
- 支持 [ev_e3012acdb136cf56](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): We provide our partners both integrated end-to-end capabilities and highly customizable offerings
- 支持 [ev_fefa17dc1dd53ebf](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): mining of next-generation sequencing datasets with custom algorithms, are used to identify fully human antibodies, as well as peptides, with exceptional performance and developability characteristics.
- 支持 [ev_84439eaa9066d629](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration, our AI-powered, high-throughput single B-cell screening platform. The xPloration platform includes an instrument, proprietary single-use consumables, software and related services.
- 支持 [ev_4cb2b43014fdbdf5](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Our proprietary technologies are joined with and leverage a suite of in silico, artificial intelligence and machine learning tools for therapeutic discovery and optimization that are woven throughout our various technologies and capabilities.
- 支持 [ev_96cfd33521cbab9c](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): antigen design and immunization methods, paired with high-throughput single B cell phenotypic screening and mining of next-generation sequencing datasets with custom algorithms
- 支持 [ev_ac30c82235b86bde](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Our transgenic animal therapeutic antibody platforms, including OmniRat, OmniMouse and OmniChicken, produce naturally optimized antibodies with human sequences in animals.
- 支持 [ev_e7683ae5bbf71df2](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): The xPloration platform includes an instrument, proprietary single-use consumables, software and related services.
- 支持 [ev_92bd282b445097d1](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Our license agreements with pharmaceutical and biotechnology partners generally include: (i) upfront or, in some instances, annual payments for technology access; (ii) payments for performance of research services; (iii) downstream payments in the form of preclinical, intellectual property, clinical, regulatory, and commercial milestones; and (iv) royalties on net sales of our partners’ products, if any.
- 支持 [ev_ce088725476a613b](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): payments for performance of research services
- 支持 [ev_06b2ec8b1add8e5a](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): mining of next-generation sequencing datasets with custom algorithms, are used to identify fully human antibodies
- 支持 [ev_ffc3b82ea78726cb](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration, our AI-powered, high-throughput single B-cell screening platform
- 支持 [ev_f4cd8b403e8ea142](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): OmniAb licenses cutting-edge discovery research technology to pharmaceutical and biotech companies and academic institutions

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 2 条反向结果，记为反证）。供应链图谱：公司以 xPloration® AI 筛选平台及抗体发现技术向制药/生物科技企业和学术机构授权，上游依赖未具名合同制造商提供仪器耗材及未具名第三方 IP 许可方，下游收入来自合作伙伴的许可费、研究服务费、里程碑及特许权使用费。论文核验：FY2025 总收入同比下降 29%（$1867 万 vs $2639 万）、服务收入下降 39%，构成反证；但 2026 年前九个月总收入同比增长 209%（$3184 万 vs $1029 万），xPloration 收入增长 165%、Q3 单季增长 850%，服务收入增长 48%，并于 2026 年 8 月新签 $1250 万合作协议，均与 AI 产品采用增长论文一致，正反两面证据并存，2026 年加速增长方向与论文一致。

- 支持 [ev_026e4309b02a0509](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): In May 2025, we launched the xPloration Partner Access Program, under which our partners can purchase xPloration instruments. xPloration revenue increased as a result of the launch and the related sale of an instrument and consumables.
- 支持 [ev_8499291548d00f8c](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): In August 2026, the Company entered into a research collaboration and license agreement with a pharmaceutical company that included a nonrefundable $ 12.5 million upfront payment.
- 支持 [ev_08642c78d7c34348](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Total revenue $ 31,835 $ 10,290 $ 21,545 209 %
- 支持 [ev_7d8f0dba30358de2](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration revenue 1,918 724 1,194 165 %
- 支持 [ev_2497e77ad27e9369](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Service revenue 7,415 5,027 2,388 48 %
- 支持 [ev_0cf1aede4ed32c99](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): License and milestone revenue $ 21,640 $ 3,879 $ 17,761 458 %
- 支持 [ev_ad88e702ceba0550](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): xPloration revenue 703 74 629 850 %
- 反证 [ev_6ced1c97fb193f01](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Total revenue $ 18,666 $ 26,391 $ (7,725) (29) %
- 反证 [ev_c191626266acb16a](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Service revenue 7,263 11,949 (4,686) (39) %

### counter_thesis: partial

按 Serenity 规则：以下方面尚未检验：geopolitics。现有段落足以检验供给（专利／开源）、需求（收入规模与融资依赖）、替代（竞争者复制风险）三个维度的反面案例，但地缘政治维度在段落中完全缺失，无法从文件中支持或反驳。

- 反证 [ev_2daea4d8055452f5](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): once the patent life has expired, we may be open to competition from others. If our platform or technologies require extended development and/or regulatory review, patents protecting our platform or technologies might expire before or shortly after we are able to successfully commercialize them
- 反证 [ev_c6db147d9afff81b](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): Some open source software licenses require users who distribute software containing open source software to publicly disclose all or part of the source code to the licensee’s software that incorporates, links or uses such open source software, and make available to third parties for no cost, any derivative works of the open source code
- 反证 [ev_5256dd9e5f3fe391](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Three Months Ended September 30, Nine Months Ended September 30, (in thousands) 2026 2025 2026 2025 Revenue $ 3,993
- 反证 [ev_09fe60a11328ebd5](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): gross proceeds from the August 2025 PIPE were approximately $30.0 million, before deducting placement agent fees and offering expenses
- 反证 [ev_735752fc603d7f5d](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): As of September 30, 2026, $88.3 million remains available under the Sales Agreement for future sales of our common stock
- 反证 [ev_8b34a1406d7a6f5a](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): our owned and licensed patent portfolio may not provide us with sufficient rights to exclude others from commercializing processes or technologies similar or identical to ours
- 反证 [ev_c40a31d60cf33246](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000009/ck0001846253-20251231.htm) (primary-document): any actual or claimed requirement to disclose our proprietary source code or pay damages for breach of contract could harm our business and could help third parties, including our competitors
- 反证 [ev_cf910cf16b88d70b](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): The Company operates under one reportable business segment, providing discovery research technology to enable the discovery of next-generation therapeutics
- 缺口：按 Serenity 规则：以下方面尚未检验：geopolitics
- 证伪条件：OABI宣布一项或多项大型多年期许可协议，使季度收入显著超越当前400万美元水平，证明需求已规模化
- 证伪条件：竞争对手（尤其是Twist、AbCellera等平台公司）发布功能重叠的新平台并赢得同类合作伙伴，证明替代已发生
- 证伪条件：关键专利被美国专利商标局在IPR程序中宣告无效，供给侧护城河正式瓦解
- 证伪条件：公司在无需新增股权融资的情况下实现经营性现金流转正，证明商业模式可自给自足
- 证伪条件：开源软件诉讼判决要求OABI公开核心计算引擎源代码

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。通道文件（2026年4月23日代理声明及2026年10月30日10-Q签名页）确认 Matthew W. Foehr 任 CEO、Kurt A. Gustafson 任 CFO、John Higgins 任董事会主席，三人均在任；文件中未披露任何未决政府/监管/董事会调查，亦无继任空缺或临时安排。其他风险方面，Higgins 直至2025年11月1日才正式满足独立性要求，且 CEO、主席、CLO 三人均来自前母公司 Ligand，存在关联方背景集中情况，已披露关联方交易政策。

- 支持 [ev_28e92fe90dfb8ce9](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000027/oabi-20260429.htm) (primary-document): Matthew W. Foehr 53 President, Chief Executive Officer and Director Kurt A. Gustafson 58 Executive Vice President, Finance and Chief Financial Officer
- 支持 [ev_67e7b79e94ec9401](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000027/oabi-20260429.htm) (primary-document): Our board of directors is currently led by its chair, Mr. Higgins.
- 支持 [ev_5242b3e3cd6b8f4d](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000051/oabi-20260930.htm) (primary-document): Kurt Gustafson Executive Vice President, Finance and Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_80a7588a77f88701](https://www.sec.gov/Archives/edgar/data/1846253/000184625326000027/oabi-20260429.htm) (primary-document): Name Age Position Matthew W. Foehr 53 President, Chief Executive Officer and Director Kurt A. Gustafson 58 Executive Vice President, Finance and Chief Financial Officer Charles S. Berkman 57 Chief Legal Officer and Secretary

## ODTX · complete

审查记录：`state/serenity-reviews/ODTX-claude-cb91ee8af0b8933cdfb9.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。地图：公司以 AI/ML 平台为核心，通过 Pfizer MTA 和 J&J 合作协议向下游制药巨头提供小分子靶点发现研发服务；上游依赖第三方 CMO（制造原料药/药品）和分布于中国、乌克兰等地的 CRO（开展临床前及临床研究），Terray 为另一历史合作方。结果与论点相悖：Pfizer 和 J&J 两份协议均于 2025 年底履约完毕，2026 年前三季度合作收入降至零（vs. 2025 年同期 300 万美元），公司明确表示短期内不预期产生产品销售收入，也不预期从现有 Pfizer/J&J 协议获得任何新收入，无新合作或替代收入在报告期内出现。

- 支持 [ev_00c2506eed3768a0](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): In 2023, Pfizer paid the Company a nonrefundable upfront payment of $ 1.0 million in exchange for the nonexclusive license as well as R&D services performed by the Company over the initial period and the First Pfizer Option was exercised.
- 支持 [ev_b966b81bd15922f8](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): the Company entered into a strategic collaboration, option and license agreement (the “J&J Agreement”) with Janssen Pharmaceutica NV, a Johnson & Johnson company (“J&J”) to jointly discover and optimize small-molecule medicines against select therapeutic targets using the Company’s artificial intelligence and machine learning capability.
- 支持 [ev_92cc2b9da46ae273](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We have previously entered into collaborations with Pfizer Inc., or Pfizer, J&J and Terray to conduct various research and development activities.
- 支持 [ev_8f5473c9233465b1](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): to jointly discover and optimize small-molecule medicines against select therapeutic targets using the Company’s artificial intelligence and machine learning capability.
- 支持 [ev_83879fef80502b1c](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): start-up activities for our planned OD-001 phase 2b 31 monotherapy and phase 2a combination trials, as well as increased toxicology studies, external chemistry and chemistry, manufacturing, and controls ac
- 支持 [ev_cf13f7537fc47964](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Pfizer paid the Company a nonrefundable upfront payment of $ 1.0 million in exchange for the nonexclusive license as well as R&D services performed by the Company over the initial period and the First Pfizer Option was exercised.
- 支持 [ev_d326d1acc51a6745](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): The Company recognized $ 0.0 million and $ 2.5 million of revenue associated with the J&J Agreement during the three and nine months ended September 30, 2025, respectively, which is recorded as collaboration revenue on the condensed consolidated statements of operations and comprehensive loss.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 3 条原文）。瓶颈证据方面，公司依赖第三方数据库和云基础设施（company_depends），OD-001 持有组合物专利（company_controls），但原文未披露任何市场份额、排名或客户/市场对本公司的依赖，无法支持"卡脖子"门槛；多环节控制方面，公司自建 AI/ML 平台（model_software，inHouse），但数据（第三方数据库）、基础设施（外包云服务）、制造（CRO/CMO）和销售（合作方）均依赖外部，原文未将任何两个相邻节点绑定到同一产品并由公司同时掌控。

- 支持 [ev_773335756e86bd42](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We own an issued patent in the United States that claims the composition of matter of OD-001.
- 支持 [ev_c09a4dd61a62c09a](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We also rely upon a combination of trade secrets, know-how and confidentiality agreements to protect the intellectual property related to our product candidates and technologies
- 反证 [ev_56845cb5f0455a87](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Our AI/ML platform accesses third-party databases. If access to this data is lost or limited, or if this data becomes outdated, it may delay or otherwise adversely affect our ability to develop our product candidates.
- 反证 [ev_8b568a006507bd43](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We outsource all of the core network infrastructure relating to our AI/ML platform to third-party hosting services. We have limited control, if any, over any of these third parties
- 反证 [ev_72bc11003179f09d](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): the growth of our business may depend in part on our ability to acquire, in-license or use these proprietary rights
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 3 条原文）

### customer_dependency: partial

按 Serenity 规则：只有合作公告，最多 partial。所有段落均为 10-Q 风险披露，公司尚未商业化，无任何产品销售、客户采用或付费使用记录。曾与 Pfizer、J&J、Terray 签订研发合作协议，但 Pfizer 协议已于 2025 年到期，公司明确表示不预期从 Pfizer 或 J&J 获得额外收入。

- 支持 [ev_92cc2b9da46ae273](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We have previously entered into collaborations with Pfizer Inc., or Pfizer, J&J and Terray to conduct various research and development activities.
- 缺口：一手文件中的客户采用或使用证据

### pure_play: partial

10-Q明确披露公司作为单一报告分部运营，专注于自身免疫和炎症疾病领域，具备纯玩特征；但无收入数据支持主题收入敞口评估。

- 支持 [ev_fb93f348df48b032](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): one reportable segment and one operating segment, which is focused on the standard of care for patients suffering from autoimmune and inflammatory diseases
- 缺口：任何主题相关收入或产品商业化数据
- 证伪条件：新增非自身免疫业务线或重大业务多元化的披露

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 3 条原文）。瓶颈证据方面，公司依赖第三方数据库和云基础设施（company_depends），OD-001 持有组合物专利（company_controls），但原文未披露任何市场份额、排名或客户/市场对本公司的依赖，无法支持"卡脖子"门槛；多环节控制方面，公司自建 AI/ML 平台（model_software，inHouse），但数据（第三方数据库）、基础设施（外包云服务）、制造（CRO/CMO）和销售（合作方）均依赖外部，原文未将任何两个相邻节点绑定到同一产品并由公司同时掌控。

- 支持 [ev_08b178cb3bda4876](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We use our AI/ML platform to improve our target discovery programs by improving the hit finding and lead optimization process for our small-molecule product candidates.
- 支持 [ev_773335756e86bd42](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We own an issued patent in the United States that claims the composition of matter of OD-001.
- 缺口：按 Serenity 规则：自己控制的环节（model_software、design）不足两个或互不相连（沿用上次核实、仍在当前文件中的 3 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 6 条反向结果，记为反证）。地图：公司以 AI/ML 平台为核心，通过 Pfizer MTA 和 J&J 合作协议向下游制药巨头提供小分子靶点发现研发服务；上游依赖第三方 CMO（制造原料药/药品）和分布于中国、乌克兰等地的 CRO（开展临床前及临床研究），Terray 为另一历史合作方。结果与论点相悖：Pfizer 和 J&J 两份协议均于 2025 年底履约完毕，2026 年前三季度合作收入降至零（vs. 2025 年同期 300 万美元），公司明确表示短期内不预期产生产品销售收入，也不预期从现有 Pfizer/J&J 协议获得任何新收入，无新合作或替代收入在报告期内出现。

- 支持 [ev_be96ed6fdb2e6bd5](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): The Company recognized $ 0.5 million of revenue associated with the Pfizer MTA during the nine months ended September 30, 2025 , which is included in collaboration revenue on the condensed consolidated statements of operations and comprehensive loss.
- 支持 [ev_d326d1acc51a6745](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): The Company recognized $ 0.0 million and $ 2.5 million of revenue associated with the J&J Agreement during the three and nine months ended September 30, 2025, respectively, which is recorded as collaboration revenue on the condensed consolidated statements of operations and comprehensive loss.
- 反证 [ev_23e0a3cd33496082](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): The Company fulfilled all of its obligations under the Pfizer MTA during the year ended December 31, 2025 and, as such, no revenue has been recorded during the three and nine months ended September 30, 2026.
- 反证 [ev_dd9ded4aa5a38888](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): The Company fulfilled all of its obligations under the J&J Agreement during the year ended December 31, 2025 and, as such, no revenue has been recorded during the three and nine months ended September 30, 2026.
- 反证 [ev_8afbd84a4aa2d775](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Collaboration revenue decreased by $0.1 million, from $0.1 million for the three months ended September 30, 2025 compared to zero for the three months ended September 30, 2026.
- 反证 [ev_a4ef35a1d6b10532](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Collaboration revenue $ - $ 2,976 $ (2,976 )
- 反证 [ev_f8c70281067d8d75](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Collaboration revenue decreased by $3.0 million, from $3.0 million for the nine months ended September 30, 2025 compared to zero for the nine months ended September 30, 2026.
- 反证 [ev_221d880ffc7e822b](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We did not have any revenue for the three and nine months ended September 30, 2026.

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件段落支持对反论四个维度（供应、需求、替代、地缘政治）的全面审查，均找到具体的反面证据；估值维度依指令不作评级。

- 反证 [ev_0c62a09a5ac6f964](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We have also engaged CROs active in China and Ukraine to assist with discovery and research activities. Disruptions to our preclinical development programs or increased costs have in the past and may in the future result from changes in the policies of the U.S. or Chinese governments, political unrest, unstable economic conditions in China or Ukraine and disruption from the war in Ukraine.
- 反证 [ev_e5e83176a5dcff7a](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): our CMOs may experience difficulties due to resource constraints or as a result of labor disputes, unstable political environments, natural disasters, epidemics or outbreaks, among other things. If our CMOs were to encounter any of these difficulties, our ability to provide our product candidates to participants in preclinical and clinical trials
- 反证 [ev_25e03e65b312ebd5](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We outsource all of the core network infrastructure relating to our AI/ML platform to third-party hosting services. We have limited control, if any, over any of these third parties, and we cannot guarantee that such third-party providers will not experience system interruptions, outages or delays
- 反证 [ev_675126507e99860b](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): because some of our potential target populations are very small, we may never achieve profitability
- 反证 [ev_b97f02d91bb8fa24](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): In the United States, no uniform policy of coverage and reimbursement for products exists among third-party payors. As a result, obtaining coverage and reimbursement approval of a product from a government or other third-party payor is a time-consuming and costly process
- 反证 [ev_ced2bf4f895da680](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): the reluctance of physicians to switch their patients’ current standard of care
- 反证 [ev_feaaba7a78181e47](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): We expect to experience pricing pressures in connection with the sale of all of our product candidates due to the trend toward managed healthcare, the increasing influence of health maintenance organizations, cost containment initiatives
- 反证 [ev_f466566e0e921217](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Competing products could present superior treatment alternatives, including by being more effective, safer, less expensive or marketed and sold more effectively than any products we may develop. Competitive products may make any products we develop obsolete or noncompetitive before we recover the expense of developing and commercializing
- 反证 [ev_bea9406dcd8cffc5](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): Our competitors may render our approach obsolete, by advances in existing technological approaches or the development of new or different approaches, potentially eliminating the advantages in our drug discovery process that we believe we derive from our research approach and proprietary technologies
- 反证 [ev_2fb2f94ff4841587](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): a further trade war between the U.S. and China could lead to tariffs, legislation or regulations that impact our ability to continue relying on these CROs
- 反证 [ev_950cca47048be666](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): These actions could result in the partial or complete loss of patent rights in Russia. Other jurisdictions, including China and Brazil, also have laws under which patented inventions may be exploited without the patent owner’s consent in certain circumstances, such as compulsory licensing.
- 反证 [ev_d825215361a8f7ca](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): certain third parties with whom we work to support our business are located in potentially unstable regions and regions experiencing (or expected to experience) geopolitical or other conflicts, including Ukraine, which was attacked by Russia in February 2022 through various means, including cyberattacks.
- 反证 [ev_93c3e40181cca51d](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): political unrest, terrorism, labor disputes and economic instability resulting in the disruption of trade from foreign countries in which our products are manufactured
- 证伪条件：主要竞争对手（大型制药公司）在相同适应症推出更有效或更便宜的获批疗法，标准治疗发生切换
- 证伪条件：美国政府对中国CRO实施出口管制或制裁，导致公司研发活动被迫中断超过一个季度
- 证伪条件：美国主要商业保险公司或CMS明确拒绝为该类产品提供覆盖或报销，导致可寻址市场大幅缩水
- 证伪条件：公司宣布因CMO产能或合规问题无法为临床试验提供足量药品
- 证伪条件：AI/ML平台所依赖的关键第三方数据库终止授权或发生重大数据泄露，导致发现项目推迟
- 证伪条件：中美贸易战升级，中国政府以强制许可方式在中国市场授权仿制竞品

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。Gary D. Glick（总裁兼CEO）和 Jason Haas（CFO）于2026年11月4日共同签署10-Q，证明两人均在任。通道内未披露任何调查、继任变动或其他治理风险。

- 支持 [ev_32af3d86cd51550c](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): By: /s/ Gary D. Glick Gary D. Glick, Ph.D. President and Chief Executive Officer Date: November 4, 2026
- 支持 [ev_02f8366b59cf1607](https://www.sec.gov/Archives/edgar/data/1882782/000119312526446208/odtx-20260930.htm) (primary-document): By: /s/ Jason Haas Jason Haas Chief Financial Officer

## OFIX · complete

审查记录：`state/serenity-reviews/OFIX-claudecli-9e314969eecf7b245e1b.json`

### supply_chain_map: partial

证据仅确认 Orthofix 旗下两款已获 FDA 清关的 AI 医疗设备（OrthoNext Platform System 与 OFIX MIS App），以及约 2.08 亿美元季度营收。但证据包中不存在上游原材料/零部件投入描述，亦无下游客户（医院、外科医生群体）的具体关系披露，供应链图谱无法完整构建。

- 支持 [ev_6d2b1b398a688abf](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242270) (fda-ai-device-list): Manufacturer: Orthofix Srl. Device: OrthoNext Platform System. Final decision date: 12/19/2024.
- 支持 [ev_2091315d2382d0d5](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K230252) (fda-ai-device-list): Manufacturer: Orthofix US LLC. Device: OFIX MIS App. Final decision date: 09/26/2023.
- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 207,862,000 for 2026-07-01 to 2026-09-30
- 缺口：上游原材料/零部件供应商信息
- 缺口：下游客户（医院系统、外科医生）及其采购关系披露
- 缺口：分部收入拆分或产品线描述
- 证伪条件：若上游存在单一供应商集中度风险且公司已披露替代困难，可升级为 pass
- 证伪条件：若下游客户高度分散且无锁定机制，supply_chain_map 仍为 partial

### chokepoint_evidence: unknown

证据包中无任何关于供应集中度或替代壁垒的具体描述。FDA 清关记录本身明确声明不能作为竞争护城河的依据。无法判断 OFIX 是否处于供应链瓶颈节点。

- 反证 [ev_6d2b1b398a688abf](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242270) (fda-ai-device-list): it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 反证 [ev_2091315d2382d0d5](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K230252) (fda-ai-device-list): it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：全球市场份额数据（如公司在骨科器械细分领域的份额）
- 缺口：替代产品的技术壁垒或认证周期证据
- 缺口：竞争对手数量及集中度信息
- 证伪条件：若存在同类 AI 骨科导航竞品已被主要客户采用的披露，则 fail
- 证伪条件：若公司仅两款 FDA 清关设备且市场上存在多个同等替代品，则 chokepoint 论点不成立

### customer_dependency: unknown

证据包中不含任何客户采用情况的披露，无具体客户名称、采购合同或设计获胜信息。FDA 清关记录仅证明产品已获监管许可，不能推断客户依赖关系。

- 反证 [ev_6d2b1b398a688abf](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242270) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：具名客户的采购或合作披露
- 缺口：医院系统或外科医生网络的使用数据
- 缺口：客户集中度及最大客户占收入比例
- 证伪条件：若出现具名大客户流失或采购缩减的披露，则 fail

### pure_play: partial

FDA 记录确认公司至少拥有两款已清关的 AI 医疗设备，表明存在 AI 医疗器械业务。但证据包中无分部收入拆分，无法评估 AI 相关主题的收入敞口占比，亦不清楚公司是否还有其他非 AI 骨科业务线。

- 支持 [ev_6d2b1b398a688abf](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242270) (fda-ai-device-list): FDA AI-enabled medical-device authorization record. Manufacturer: Orthofix Srl. Device: OrthoNext Platform System.
- 支持 [ev_2091315d2382d0d5](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K230252) (fda-ai-device-list): FDA AI-enabled medical-device authorization record. Manufacturer: Orthofix US LLC. Device: OFIX MIS App.
- 缺口：分部收入拆分（AI 器械 vs. 传统骨科产品）
- 缺口：公司主营业务描述（是否含非医疗器械业务）
- 缺口：AI 器械收入占总收入比例
- 证伪条件：若 AI 器械收入占比极低（如低于 10%），则 pure_play 应降为 fail

### multi_node_control: unknown

证据包中无任何关于公司在供应链多个节点拥有控制权的信息。两款 FDA 清关设备均属终端医疗器械，无法推断其同时控制上游材料或中间制造节点。

- 缺口：公司是否同时控制原材料、零部件制造及成品设备多个环节的证据
- 缺口：垂直整合程度的业务描述
- 证伪条件：若证据显示公司仅为单一终端设备制造商，不控制任何上游节点，则 fail

### earnings_validation: partial

SEC XBRL 数据提供了有日期的实际财务结果：2026 年 Q3 营收约 2.08 亿美元，同比增长仅 1.1%；净亏损 607 万美元；年初至今经营性现金流为 -2347 万美元；期末现金 8632 万美元。存在实际财务数据，但营收增长极为平缓，持续亏损且经营现金流为负，尚无证据显示供应链瓶颈主题对收益有正向驱动。

- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 207,862,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-09
- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 205,634,000, a change of +1.1%.
- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 86,322,000 for as of 2026-09-30
- 反证 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -6,074,000 for 2026-07-01 to 2026-09-30
- 反证 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -23,471,000 for 2026-01-01 to 2026-09-30
- 缺口：AI 器械相关收入的单独披露
- 缺口：毛利率或产品线利润率数据
- 缺口：管理层对增长驱动因素的说明
- 证伪条件：若 AI 器械收入为零或可忽略不计，则无法支持 AI 主题论点
- 证伪条件：若现金消耗速度加快且无融资安排，则需关注持续经营风险

### counter_thesis: partial

可从现有财务数据中提取若干反向论点：营收几乎停滞（同比 +1.1%），持续净亏损，年初至今经营现金流为 -2347 万美元，期末现金 8632 万美元。若全年经营现金流消耗维持同等节奏（约 -3100 万美元/年），则现有现金可支撑约 2.8 年，但无证据显示将实现盈利拐点。然而，证据包中不存在具名竞争对手抢占份额、客户流失或监管受阻等具体反向事实，整体反向论点检验不充分。

- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 205,634,000, a change of +1.1%.
- 支持 [ev_5660970784e6ca08](https://data.sec.gov/api/xbrl/companyfacts/CIK0000884624.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -23,471,000 for 2026-01-01 to 2026-09-30
- 缺口：具名竞争对手及其市场份额动态
- 缺口：主要客户流失或合同到期的披露
- 缺口：替代技术（如机器人手术系统）对 OFIX 产品的冲击分析
- 缺口：地缘政治/供应链风险（如器械原材料来源地）
- 缺口：估值分析（EV/Sales 或 EV/EBITDA 与同行比较）
- 证伪条件：若存在具名竞争对手已签约 OFIX 现有大客户，则 counter_thesis 应升级为更明确的失败信号
- 证伪条件：若现金消耗速度显著加快且无融资计划披露，则持续经营风险应被明确标注

### management_governance: unknown

证据包中不含任何管理层构成、任期稳定性、薪酬结构或公司治理信息。无法评估领导层连续性或是否存在未解决的调查/接班人问题。

- 缺口：管理层（CEO/CFO）任期及背景信息
- 缺口：董事会独立性和构成
- 缺口：是否存在监管调查、股东诉讼或治理争议的披露
- 缺口：高管薪酬与股东利益对齐情况
- 证伪条件：若存在未解决的 SEC 调查或高管突然离职披露，则应标记为 pending 或 fail

## OM · complete

审查记录：`state/serenity-reviews/OM-claudecli-32927753a5a7c9fc2f30.json`

### supply_chain_map: partial

上游：约100家供应商提供泵、电机、阀门、PCBA等关键组件，部分为单一来源供应商；墨西哥和东南亚有合同制造商。产品：Tablo透析系统（主机、耗材滤芯、云服务TabloHub）。下游：美国急性、急性后护理及家庭透析市场，通过直销团队销售。供应链结构基本清晰，但缺少具体供应商名称和地理集中度量化数据。

- 支持 [ev_2169e95214fa6a05](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): The number of suppliers required for Tablo console production is approximately 100 worldwide. We consider a discrete number of these suppliers, located in the United States, Mexico, Europe and Asia, as critical providers of components such as pumps, motors, valves and Printed Circuit Board Assembly (PCBA) boards.
- 支持 [ev_2169e95214fa6a05](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): we continue to utilize a contract manufacturing partner in Southeast Asia, for the production of a small portion of our Tablo cartridges to supplement our in-house manufacturing production
- 支持 [ev_b73f251b255d3f2e](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): We primarily sell our solutions through our direct sales organization, which covers most major metropolitan markets in the United States.
- 缺口：具体供应商名称（泵、电机、阀门、PCBA供应商身份）
- 缺口：供应商地理集中度的量化数据
- 缺口：关键组件的替代周期和成本
- 证伪条件：发现关键组件已实现多源供应，消除单一来源风险
- 证伪条件：主要组件全部为通用商品，无供应链特殊性

### chokepoint_evidence: unknown

Outset Medical是透析设备制造商，不是供应链瓶颈节点。公司明确表示几乎所有材料和组件都存在替代供应商，不具备供应集中度或替代壁垒。33项美国专利提供一定知识产权保护，但无证据表明其在任何供应链节点具有垄断或寡头地位。与AI无明确关联。

- 支持 [ev_bab6cca9049e3663](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): As of December 31, 2025, we had 33 issued U.S. patents, as well as 8 pending U.S. patent applications.
- 反证 [ev_023201a4ba8050c6](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): we believe replacement suppliers exist for all most all materials, components and services necessary to continue manufacturing Tablo
- 缺口：公司在任何供应链节点的市场份额数据
- 缺口：替代产品的转换时间和成本
- 缺口：与AI医疗主题的具体关联证据
- 证伪条件：发现Tablo在某一透析细分市场占据垄断地位
- 证伪条件：发现某一关键AI医疗应用依赖Tablo平台

### customer_dependency: unknown

披露了客户集中度数据：最大客户占收入15%（2025年），两个客户分别占应收账款11%和10%。但未披露任何具体客户名称，无法确认是否有设计锁定或长期合约依赖关系。销售团队占全职员工58%，表明积极的客户开发，但缺乏具体采用案例。

- 支持 [ev_c88f467876eecba2](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): Two customers accounted for 11 % and 10 % of accounts receivable as
- 支持 [ev_b73f251b255d3f2e](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): Our field sales and service teams represent 58% of our total full-time employees as of December 31, 2025.
- 缺口：具体客户名称（医院系统、透析连锁机构）
- 缺口：长期供应合同或采购承诺
- 缺口：客户转换成本或锁定机制的证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现主要客户转向竞争对手产品
- 证伪条件：主要医院系统公开选择替代透析方案

### pure_play: partial

公司100%聚焦于Tablo透析系统：主机26%、耗材45%、服务29%（2025年收入）。是透析设备的纯正标的，但无任何证据将其业务与AI医疗主题关联。筛选上下文标记为Imaging & devices，但实际产品为透析设备，不涉及成像或AI。

- 支持 [ev_b73f251b255d3f2e](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): sales of our consoles, which includes Tablo consoles and accessories, accounted for 26%, 26% and 47% of our revenue, respectively
- 支持 [ev_b73f251b255d3f2e](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): sales of our consumables accounted for 45%, 45% and 32% of our revenue, respectively, and sales of service and other accounted for 29%, 29% and 21% of our revenue, respectively.
- 缺口：与AI医疗主题的收入关联证据
- 缺口：AI或机器学习在产品中的应用描述
- 缺口：数字健康或AI辅助诊断相关收入
- 证伪条件：发现Tablo平台集成了AI诊断或治疗优化功能并产生收入
- 证伪条件：公司进入AI驱动的肾病管理领域

### multi_node_control: unknown

公司在透析领域覆盖硬件（主机）、耗材（滤芯）、软件（TabloHub云平台）和服务，但这些是同一产品的不同收入组成部分，不构成对供应链中两个相连节点的控制。无证据表明公司控制上游关键材料或下游分销渠道的瓶颈节点。

- 支持 [ev_b73f251b255d3f2e](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): We generate revenue from the placement of Tablo consoles along with accessories, and shipping and handling charged to customers
- 缺口：对上游关键组件的垂直整合证据
- 缺口：对下游透析服务或患者管理的控制证据
- 缺口：跨供应链节点的竞争优势分析
- 证伪条件：发现公司收购或自产关键组件形成垂直整合
- 证伪条件：发现公司控制透析耗材供应链上游原材料

### earnings_validation: partial

公司有实际收入：2025年全年$119.5M，Q3 2026收入$33.6M同比增长14.2%。但仍在亏损（Q3 2026净亏损$14.7M）。现金及投资合计约$136.6M（上下文），月均消耗约$3.65M，跑道约37个月，短期无融资风险。收入从2023年$130M下降至2024年$114M后恢复增长，趋势需关注。无AI医疗论点可供财务验证。

- 支持 [ev_4563f88ab65a2af2](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): Consoles $ 30,733 $ 29,832 $ 61,331 Consumables 54,075 51,145 42,206 Total product revenue 84,808 80,977 103,537 Service and other revenue 34,668 32,712 26,839 Total revenue $ 119,476 $ 113,689 $ 130,376
- 支持 [ev_bf6bdfca7cc9247b](https://data.sec.gov/api/xbrl/companyfacts/CIK0001484612.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 33,596,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_bf6bdfca7cc9247b](https://data.sec.gov/api/xbrl/companyfacts/CIK0001484612.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 33,942,000 for as of 2026-09-30
- 反证 [ev_bf6bdfca7cc9247b](https://data.sec.gov/api/xbrl/companyfacts/CIK0001484612.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -14,686,000 for 2026-07-01 to 2026-09-30
- 缺口：毛利率趋势和盈利时间表
- 缺口：与AI医疗主题相关的收入或增长动力
- 缺口：Perceptive信贷协议的具体条款和财务约束
- 证伪条件：收入恢复逆转重新下降
- 证伪条件：现金消耗加速导致跑道缩短至12个月以下
- 证伪条件：信贷协议触发违约条款

### counter_thesis: partial

反面论点部分可检验：1）供应端——依赖单一来源供应商，替代需要时间和成本；2）需求端——收入曾从$130M降至$114M，主机收入占比从47%降至26%，增长依赖耗材和服务转化；3）替代——传统透析巨头资源远超OM，可能开发竞品；4）估值——$60M市值对应$134M收入和持续亏损，可能是价值陷阱；5）AI关联——无证据支持AI医疗主题。缺乏竞争对手具体动态的引用数据。

- 支持 [ev_2169e95214fa6a05](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): We rely on third-party suppliers, including in some instances single source suppliers, to provide us with certain components of Tablo.
- 支持 [ev_4563f88ab65a2af2](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): Total revenue $ 119,476 $ 113,689 $ 130,376
- 反证 [ev_023201a4ba8050c6](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): establishing additional or replacement suppliers for any of these materials, components or services could be time-consuming and expensive, may result in interruptions in our operations and product delivery
- 缺口：具体竞争对手的市场份额和产品动态
- 缺口：家庭透析市场渗透率和竞争格局
- 缺口：监管风险（FDA审批、报销政策变化）的具体评估
- 证伪条件：主要竞争对手推出同等功能的便携透析设备
- 证伪条件：CMS透析报销政策变化不利于Tablo经济模型
- 证伪条件：关键单一来源供应商中断导致产品交付失败
- 证伪条件：家庭透析IDE试验未能获得FDA批准

### management_governance: partial

内部控制有效（截至2025年12月31日），经独立审计确认。2026年2月批准关键高管（Renee Gaeta、John Brottem、Marc Nash）一次性现金留任奖金，旨在支持领导层连续性。无10b5-1交易安排变更。但缺乏CEO身份确认、董事会构成、以及近期高管变动情况的详细证据。留任奖金暗示可能存在人才流失风险。

- 支持 [ev_ef1bd35dbdd65844](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): our management concluded that our internal control over financial reporting was effective as of December 31, 2025.
- 支持 [ev_ef1bd35dbdd65844](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): the Compensation Committee (the Compensation Committee) of our Board of Directors of (the Board) approved the payment of one-time special cash retention bonuses for 2026 to certain of our executive officers, namely Renee Gaeta, John L. Brottem and Marc Nash.
- 支持 [ev_ef1bd35dbdd65844](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm) (primary-document): The retention bonuses are intended to support retention priorities and leadership continuity in key business functions of the Company.
- 缺口：CEO/CFO的任期和背景信息
- 缺口：董事会独立性和构成
- 缺口：近期高管离职或继任情况
- 缺口：留任奖金的具体金额和条件
- 证伪条件：关键高管在留任奖金到期前离职
- 证伪条件：发现未披露的治理问题或调查
- 证伪条件：审计意见从无保留变为保留

## OMDA · complete

审查记录：`state/serenity-reviews/OMDA-claudecli-6b18d0d156a0f7edb44e.json`

### supply_chain_map: partial

证据仅显示Omada是数字健康平台公司，有库存(设备)和商业协议合作伙伴(包括Cigna Ventures关联方)，但缺乏对上游技术输入、数据基础设施依赖和下游用户具体流向的完整供应链映射。

- 支持 [ev_98b23fa9ab73be61](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): Accounts receivable, net (1) 56,573 34,585 Inventory 4,119 4,486 Deferred commissions, current 3,959 3,539
- 支持 [ev_c26173b73cef863b](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): omda:CommercialAgreementsMember omda:CignaVenturesLLCMember us-gaap:RelatedPartyMember 2026-06-30
- 缺口：上游技术供应商和云基础设施依赖关系
- 缺口：下游最终用户(雇主、健康计划)的具体名称和关系
- 缺口：数据来源和临床内容供应链
- 证伪条件：发现Omada严重依赖单一云供应商且无迁移能力
- 证伪条件：关键临床内容或设备供应商被竞争对手收购

### chokepoint_evidence: unknown

Omada Health是数字健康慢病管理平台，不存在物理供应集中或替代壁垒的证据。数字健康领域竞争者众多(Livongo/Teladoc、Virta等)，不符合Serenity方法论要求的瓶颈节点特征。

- 反证 [ev_55b6824c901ac370](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): we operate in a very competitive and rapidly changing environment
- 缺口：供应集中度数据(如全球仅少数供应商)
- 缺口：替代品转换成本或多年替代周期的证据
- 缺口：任何表明Omada控制关键瓶颈节点的文件
- 缺口：反证只是通用风险条款或记录字段，不是针对公司的直接反证
- 证伪条件：发现Omada拥有不可替代的专有临床数据集或FDA独占审批
- 证伪条件：健康计划合同中存在多年排他锁定条款

### customer_dependency: partial

SEC XBRL标签明确显示PartnerA和PartnerB存在客户集中风险(收入和应收账款)，Cigna Ventures为关联方有商业协议。但合作伙伴真实身份未披露(匿名为PartnerA/B)，且缺乏具体收入占比数值。

- 支持 [ev_bc81f3cba8d8811a](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): us-gaap:CustomerConcentrationRiskMember omda:PartnerAMember us-gaap:SalesRevenueNetMember 2026-07-01 2026-09-
- 支持 [ev_579c1144edab465b](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): us-gaap:CustomerConcentrationRiskMember omda:PartnerBMember us-gaap:SalesRevenueNetMember 2026-07-01 2026-09-30
- 支持 [ev_447047af5b20c2d9](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): omda:CommercialAgreementsMember omda:CignaVenturesLLCMember us-gaap:RelatedPartyMember 2026-09-30
- 缺口：PartnerA和PartnerB的真实身份(雇主还是健康计划)
- 缺口：各主要客户的收入占比百分数
- 缺口：合同期限和续约条款细节
- 证伪条件：主要合作伙伴未续约或转投竞争平台
- 证伪条件：客户集中度持续上升至单一客户超50%收入

### pure_play: partial

XBRL标签显示omda:ReportableSegmentMember为单一可报告分部，且10-Q描述围绕Omada Health平台的单一业务模型。但缺乏各产品线(糖尿病预防、高血压、肌肉骨骼等)的收入分拆，无法精确评估AI/数据分析在总收入中的占比。

- 支持 [ev_c26173b73cef863b](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): omda:ReportableSegmentMember 2026-04-01 2026-06-30 0001611115 omda:ReportableSegmentMember 2025-04-01 2025-06-30
- 支持 [ev_5da13c33d412f764](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): any statements relating to our financial and business performance, including with respect to the Omada Health platform
- 缺口：按产品线或疾病领域的收入分拆
- 缺口：AI/数据分析功能对收入的具体贡献比例
- 缺口：与纯AI医疗主题的关联度量化
- 证伪条件：发现大部分收入来自非AI的传统健康教练服务
- 证伪条件：公司收购非相关业务导致主题纯度下降

### multi_node_control: unknown

Omada是数字健康软件平台公司，不存在控制多个相连供应链节点的证据。在Serenity框架下，软件平台本身不构成上下游多节点垂直整合。

- 缺口：上下游垂直整合的证据(如同时拥有硬件设备+软件+数据)
- 缺口：跨供应链节点的独占性控制证据
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：Omada收购上游传感器/设备公司或下游支付平台形成垂直整合

### earnings_validation: pass

Q3 2026实际财务数据强劲：收入9130万美元同比+34.2%，净利润655万美元(已盈利)，经营性现金流YTD 731万美元为正，现金243百万美元。增长与盈利能力同时验证。

- 支持 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 91,306,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 68,030,000, a change of +34.2%
- 支持 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 6,551,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 7,313,000 for 2026-01-01 to 2026-09-30
- 支持 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 243,151,000 for as of 2026-09-30
- 证伪条件：收入增速连续两个季度放缓至20%以下
- 证伪条件：净利润转为持续亏损且现金流恶化

### counter_thesis: partial

已识别关键风险：客户高度集中(PartnerA/B)、竞争激烈、监管复杂。但缺乏具体替代品分析、估值压力测试和具体竞争对手对比数据。公司无融资风险(现金充足且已盈利)。

- 支持 [ev_55b6824c901ac370](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): we operate in a very competitive and rapidly changing environment
- 支持 [ev_55b6824c901ac370](https://www.sec.gov/Archives/edgar/data/1611115/000162828026054840/omda-20260630.htm) (primary-document): our ability to comply with the extensive, complex, and evolving legal and regulatory requirements applicable to our business
- 支持 [ev_bc81f3cba8d8811a](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): us-gaap:CustomerConcentrationRiskMember omda:PartnerAMember us-gaap:AccountsReceivableMember 2026-01-01 2026-09-30
- 反证 [ev_929b534fb59b8cc4](https://data.sec.gov/api/xbrl/companyfacts/CIK0001611115.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 15,271,000 for 2026-07-01 to 2026-09-30
- 缺口：具体竞争对手(Livongo/Teladoc、Virta Health等)的市场份额和增速对比
- 缺口：客户流失率和NRR(净收入留存率)数据
- 缺口：估值倍数与同行对比分析
- 缺口：CMS政策变化对数字健康报销的影响评估
- 证伪条件：CMS削减糖尿病预防项目(DPP)报销费率
- 证伪条件：主要健康计划客户(PartnerA或B)不续约
- 证伪条件：大型竞争对手(如Teladoc)以低价抢占市场
- 证伪条件：AI监管收紧导致平台功能受限
- 证伪条件：IPO锁定期到期后内部人大量抛售

### management_governance: unknown

证据中未包含管理层背景、董事会构成或治理结构的具体信息。仅知公司为新兴成长型公司(emerging growth company)、2025年6月IPO，且Cigna Ventures为关联方(暗示可能有董事会席位)。无法评估领导层连续性或治理质量。

- 支持 [ev_59e79975ee3aac7f](https://www.sec.gov/Archives/edgar/data/1611115/000162828026071654/omda-20260930.htm) (primary-document): Emerging growth company x If an emerging growth company, indicate by check mark if the registrant has elected not to use
- 缺口：CEO/CFO背景和任期
- 缺口：董事会独立性和构成
- 缺口：Cigna Ventures关联方对治理的影响
- 缺口：高管薪酬和股权激励详情
- 缺口：任何未决调查或诉讼信息
- 证伪条件：发现关键高管近期离职
- 证伪条件：Cigna作为关联方对董事会有过度控制权
- 证伪条件：存在未披露的监管调查

## PALI · complete

审查记录：`state/serenity-reviews/PALI-claudecli-57b6ed67e87bd6b646d4.json`

### supply_chain_map: partial

上游：公司披露有两家合格的API供应商和第三方合同生产商，但未具名。产品：PALI-2108，口服PDE4抑制剂前药，用于炎症性肠病（UC和CD）。下游：中重度UC和CD患者。供应链基本轮廓可见，但缺乏具体供应商名称和制造商身份。

- 支持 [ev_72c4c27a37ecdb75](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): We depend on two qualified suppliers for the active pharmaceutical ingredient used in the clinical trials of PALI-2108
- 支持 [ev_72c4c27a37ecdb75](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): We do not have, and we do not intend to establish in the foreseeable future, internal manufacturing capabilities
- 支持 [ev_f9dc534c5d4a6272](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): PALI-2108 is an investigational, once-daily oral PDE4 inhibitor prodrug designed for localized bioactivation in the terminal ileum and colon
- 支持 [ev_e4f6fb38ab60ec34](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (sec-8k): ASCENTRA-UC is expected to enroll approximately 204 patients with moderately to severely active UC
- 缺口：API供应商具体名称
- 缺口：合同生产商（CMO）具体身份
- 缺口：赋形剂和包装供应商信息
- 缺口：供应商地理分布
- 证伪条件：API供应商被发现已终止合作或不合格
- 证伪条件：CMO产能不足或监管合规问题导致临床供应中断

### chokepoint_evidence: unknown

PALI是标准的外包模式临床阶段药企，无证据显示其在供应链中具有任何供给集中度或替代壁垒。PDE4抑制剂是已知药物类别，不构成卡脖子节点。两家API供应商意味着有替代来源。

- 缺口：PALI-2108 API的全球供应集中度数据
- 缺口：与其他PDE4抑制剂（如apremilast）的差异化壁垒证据
- 缺口：任何专利或配方独占性的具体证据
- 证伪条件：发现PALI-2108的API可从多家供应商获得且无替代壁垒
- 证伪条件：竞争性PDE4抑制剂在IBD适应症取得成功

### customer_dependency: unknown

公司处于临床前商业化阶段，无任何商业客户或已披露的采用情况。与Giiant Pharma的合作是许可引进协议，Giiant是许可方而非客户。唯一的收入为2026年前九个月$500K许可收入，无客户详情。

- 支持 [ev_2e866523e57d884e](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): As of December 31, 2025 and 2024 , the Company does not have any collaborative arrangements with counterparties that are also considered customers
- 缺口：任何商业合作伙伴或潜在客户（如大型药企许可合作）的披露
- 缺口：市场准入或商业化合作协议
- 缺口：支付方或保险覆盖方面的信息
- 证伪条件：潜在合作伙伴拒绝PALI-2108的许可权
- 证伪条件：IBD治疗市场被现有疗法主导使商业前景有限

### pure_play: partial

公司为单一报告分部，唯一在研资产为PALI-2108（IBD适应症）。遗留资产LB1148已于2023年停止开发。公司高度聚焦于单一药物的开发，属于纯粹的IBD管线公司。但尚无收入，无法评估主题收入占比。

- 支持 [ev_02868a3b029c8fa4](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): PALI-2108 program expenses are those expenses directly related with the development of the Company's only asset currently under development, PALI-2108
- 支持 [ev_02868a3b029c8fa4](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): Legacy program expenses are those expenses directly related to its legacy assets, primarily LB1148, which the Company ceased developing in August of 2023
- 支持 [ev_e4f6fb38ab60ec34](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (sec-8k): a clinical-stage biopharmaceutical company developing oral therapies for immune-mediated and fibrotic diseases
- 缺口：收入分部数据（尚为临床前商业化阶段）
- 缺口：与AI医疗主题的关联性证据
- 证伪条件：公司进入与IBD无关的治疗领域导致焦点分散
- 证伪条件：PALI-2108失败后无后续管线

### multi_node_control: unknown

公司完全外包API采购和药品制造，不拥有任何生产设施。Giiant许可协议提供了上游资产，但公司不控制供应链的多个节点。无垂直整合证据。

- 反证 [ev_72c4c27a37ecdb75](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): We do not have, and we do not intend to establish in the foreseeable future, internal manufacturing capabilities
- 缺口：任何自有制造或供应能力
- 缺口：控制供应链多节点的证据
- 证伪条件：公司建立内部制造能力或收购上游供应商

### earnings_validation: unknown

准备阶段公司，无收入属正常。截至2026年9月30日现金$113.6M，9个月运营现金流出$23.25M（约每月$2.58M），估算跑道约44个月。公司明确表示现金足以支持Phase 2关键里程碑，包括ASCENTRA-UC（2027年Q4结果）和ASCENTRA-CD（2028年Q1结果）。财务状况支持下一阶段开发。

- 支持 [ev_f9dc534c5d4a6272](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): As of September 30, 2026, the Company had $113.6 million in cash and cash equivalents, which the Company believes will fund operations through key Phase 2 clinical milestones
- 支持 [ev_551ace7111a3227c](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): Cash and cash equivalents $ 113,613 $ 133,385
- 支持 [ev_93e66e291d2dd82a](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): Net cash used in operating activities (23,252 ) (7,703 )
- 缺口：Phase 3试验预算和资金需求的详细预估
- 缺口：引用不存在或原文无法匹配
- 证伪条件：烧钱速率急剧上升导致跑道缩短至12个月以下
- 证伪条件：Phase 2规模扩大超预算需要额外融资

### counter_thesis: partial

已识别的反面论点：(1)单一资产风险——遗留项目LB1148已终止，若PALI-2108失败则公司无后备；(2)PDE4抑制剂是已有药物类别，面临竞争；(3)内部控制存在重大缺陷（自2021年起未修复）；(4)股权稀释——9个月内流通股从159M增至174M。(5)跑道充裕（44个月），融资风险低，无需将股权稀释列为首要反面路径。缺少具体竞争对手数据和IBD市场格局分析。

- 支持 [ev_77273a5a7f6045b5](https://clinicaltrials.gov/study/NCT05470387) (clinicaltrials-gov): A Study to Evaluate LB1148 for Return of Bowel Function in Subjects Undergoing Bowel Resection. Highest listed phase: Phase 3. Overall status: TERMINATED
- 支持 [ev_b58b92c1c76f732f](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): we identified a material weakness in our internal controls over financial reporting due to a lack of controls in the financial closing and reporting process
- 支持 [ev_551ace7111a3227c](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): 174,442,971 and 159,444,017 shares issued and outstanding at September 30, 2026 and December 31, 2025, respectively
- 支持 [ev_380e74526ae438c3](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): the risk that prior results, such as signals of safety, clinical response and efficacy, dosing or durability of effect, observed from preclinical or clinical trials with a limited number of patients, will not be replicated
- 缺口：IBD治疗市场竞争格局（已上市PDE4抑制剂、JAK抑制剂、生物制剂）
- 缺口：具体竞争药物的临床数据对比
- 缺口：估值分析（$169M市值对应临床阶段资产是否合理）
- 证伪条件：ASCENTRA-UC Phase 2b未达主要终点
- 证伪条件：ASCENTRA-CD Phase 2a显示安全性问题
- 证伪条件：竞争性PDE4抑制剂在IBD适应症率先获批
- 证伪条件：FDA要求额外临床试验延长开发时间线
- 证伪条件：现金消耗超预期需在不利条件下融资

### management_governance: partial

CEO JD Finley和CMO Mitch Jones（M.D., Ph.D.）有明确披露。但存在严重治理问题：(1)自2021年Q2起存在财务报告内部控制重大缺陷，截至2025年底仍未完全修复；(2)首席执行官同时兼任首席财务官（principal executive officer同时为principal financial officer），职责分离不足。在重大缺陷未修复前无法给予pass。

- 支持 [ev_e4f6fb38ab60ec34](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (sec-8k): said JD Finley, Chief Executive Officer of Palisade Bio
- 支持 [ev_17ec0dde975789d9](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000025/pali-ex99_1.htm) (primary-document): said Mitch Jones, M.D., Ph.D., President and Chief Medical Officer of Palisade Bio
- 反证 [ev_b58b92c1c76f732f](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): our principal executive officer, who is also our principal financial officer, to provide reasonable assurance regarding the reliability of financial reporting
- 反证 [ev_b58b92c1c76f732f](https://www.sec.gov/Archives/edgar/data/1357459/000135745926000004/pali-20251231.htm) (primary-document): we identified a material weakness in our internal controls over financial reporting due to a lack of controls in the financial closing and reporting process, including a lack of segregation of duties
- 缺口：董事会成员完整名单及独立性信息
- 缺口：重大缺陷修复计划的最新进展
- 缺口：是否已聘请独立CFO
- 证伪条件：内部控制重大缺陷导致财务重述
- 证伪条件：SEC或Nasdaq对公司发起调查或处罚
- 证伪条件：关键管理层（CEO或CMO）离职

## PBLS · complete

审查记录：`state/serenity-reviews/PBLS-claude-ecb596e17d9af73c4d8f.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图谱：上游为 WuXi AppTec、Bachem Americas（提供 API）和 Alcami Corporation（药品生产），均经协议点名；产品为 Helicon 平台驱动的候选药物管线；下游目前仅限合作伙伴 Regeneron 和 Altos（关联方），尚无产品销售收入。财务结果与论点的关系：公司 2026 年第三季度首次确认合作收入 210 万美元，前九个月合计 226 万美元（上年同期为零），来源正是两项新协议，与"AI 平台推动收入增长"论点一致；管理层前瞻性指引同向；但公司明确表示尚无产品销售收入，该项与论点无关。

- 支持 [ev_7481cb635486984d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): we are party to agreements with WuXi AppTec Co. Ltd. (“WuXi”) and Bachem Americas, Inc. for our active pharmaceutical ingredient (“API”), and Alcami Corporation (“Alcami”) for our drug product manufacturing
- 支持 [ev_7481cb635486984d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): we are party to agreements with WuXi AppTec Co. Ltd. (“WuXi”) and Bachem Americas, Inc. for our active pharmaceutical ingredient (“API”), and Alcami Corporation (“Alcami”) for our drug product manufacturing
- 支持 [ev_7481cb635486984d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): we are party to agreements with WuXi AppTec Co. Ltd. (“WuXi”) and Bachem Americas, Inc. for our active pharmaceutical ingredient (“API”), and Alcami Corporation (“Alcami”) for our drug product manufacturing
- 支持 [ev_bd13bc8f205dfb7a](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): We are substantially dependent on the successful application of our Helicon discovery platform to develop programs and product candidates that can be commercialized by us or our current or future collaboration partners.
- 支持 [ev_520c7d8d117eda37](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Issues relating to our use of AI in the identification of our programs and the engineering and development of our product candidates could adversely affect our business and operating results.
- 支持 [ev_abdb8c245aee1f36](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): $0.7 million of revenue generated under the Regeneron Agreement, which was entered into in May 2026
- 支持 [ev_1ad6962212c33f1f](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): $1.4 million of revenue generated under a research collaboration and option agreement entered into with Altos, a related party, in August 2026

### chokepoint_evidence: unknown

按 Serenity 规则：未找到供应集中或替代壁垒的证据。文件只披露了专利和商业秘密的不确定性风险，未提供任何具体供应集中度或替代壁垒的证据，两条引文均以风险警示口吻呈现，无法支持卡脖子或多环节控制门槛。公司自建 Helicon 发现平台（模型/软件），制造依赖 CRO 和合同制造商（第三方），销售无自身经验，仅覆盖一个自建环节，不满足相邻两节均由公司控制的要求。

- 缺口：按 Serenity 规则：未找到供应集中或替代壁垒的证据

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露 Regeneron 于 2026 年 6 月实际支付 5000 万美元预付款、并承诺追加 7500 万美元股权投资，为有名称的付费客户且有实际到账金额，属于已签约支出证据；剩余未履行履约义务 4080 万美元亦为合同承诺金额。ARTBIO 合作协议仅为合作公告，报告期内未发生任何费用，不构成采用证据。

- 支持 [ev_7fbb5d56d3319b1d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Regeneron agreed to make a $50.0 million upfront payment, which we received in June 2026
- 支持 [ev_778c34c6f9c77186](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): invest $75.0 million in our then next equity financing, subject to certain conditions
- 支持 [ev_6f321727f381bee2](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): the aggregate amount of the transaction price allocated to unsatisfied or partially unsatisfied performance obligations was $ 40.8 million
- 支持 [ev_9fb1c91fedf3528b](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): of the research collaboration agreement to ARTBIO . No eligible costs were incurred by us or ARTBIO during the nine months ended September 30, 2026
- 支持 [ev_e8936b3ca2445147](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): In May 2026, we entered into the Regeneron Agreement with Regeneron to discover, develop, and commercialize Helicons

### pure_play: unknown

收入确认政策表明公司通过知识产权许可和研发服务获取收入，但无业务分部数据，无法评估主题收入占比或是否为纯正标的。

- 支持 [ev_3ac6d94f5631b88f](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): The promised goods or services in our arrangements typically consist of license rights to our intellectual property and research and development services.
- 缺口：业务分部收入拆分
- 缺口：产品线或治疗领域描述
- 缺口：非核心业务收入占比

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software）不足两个或互不相连。文件只披露了专利和商业秘密的不确定性风险，未提供任何具体供应集中度或替代壁垒的证据，两条引文均以风险警示口吻呈现，无法支持卡脖子或多环节控制门槛。公司自建 Helicon 发现平台（模型/软件），制造依赖 CRO 和合同制造商（第三方），销售无自身经验，仅覆盖一个自建环节，不满足相邻两节均由公司控制的要求。

- 支持 [ev_ef4613ebc8dacbcf](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): related to our Helicon discovery platform, product candidates and other proprietary technologies that are important to our business
- 缺口：按 Serenity 规则：自己控制的环节（model_software）不足两个或互不相连

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图谱：上游为 WuXi AppTec、Bachem Americas（提供 API）和 Alcami Corporation（药品生产），均经协议点名；产品为 Helicon 平台驱动的候选药物管线；下游目前仅限合作伙伴 Regeneron 和 Altos（关联方），尚无产品销售收入。财务结果与论点的关系：公司 2026 年第三季度首次确认合作收入 210 万美元，前九个月合计 226 万美元（上年同期为零），来源正是两项新协议，与"AI 平台推动收入增长"论点一致；管理层前瞻性指引同向；但公司明确表示尚无产品销售收入，该项与论点无关。

- 支持 [ev_e0afe8d351d7cd1d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Collaboration revenue was $2.1 million for the three months ended September 30, 2026 and consisted of $0.7 million of revenue generated under the Regeneron Agreement, which was entered into in May 2026, and $1.4 million of revenue generated under a research collaboration and option agreement entered into with Altos
- 支持 [ev_55649264ab9006d5](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Total revenue 2,262 — 2,262 *

### counter_thesis: partial

按 Serenity 规则：以下方面尚未检验：valuation。文件支持对供应链、需求端、替代竞争和地缘政治四个维度均做了审查，反面案例已存在且有原文支撑；公司处于临床阶段、尚无商业收入，每个维度的风险均属实质性，而非假设性。

- 反证 [ev_d0ffea42996175af](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): we are party to an agreement with Alcami, which is currently our sole supplier for drug product. Any change in our relationships with such suppliers or changes to contractual terms of our agreements with them could adversely affect our business
- 反证 [ev_e860bf0aa0dc3d77](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): We depend on sole source and limited source suppliers for certain raw materials, APIs, drug products, drug substances and other materials used in our product candidates
- 反证 [ev_ae288e17888b05a3](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): current demand for certain types of GPUs, RAM and networking equipment far exceeds supply, impacting the price and availability of such hardware
- 反证 [ev_180d4dc7b63f7aab](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): the cost of new equipment has been and may in the future be unpredictable, and may also be significantly higher than our historical costs
- 反证 [ev_d604710bb1d12db7](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): commercial success of any approved products will also depend in large part on the availability of coverage and adequate reimbursement from third-party payors, including government payors such as the Medicare and Medicaid programs
- 反证 [ev_ffbc307036c0d3c6](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Sales of our product candidates will depend substantially, both domestically and abroad, on the extent to which the costs of our product candidates will be paid by health maintenance, managed care, pharmacy benefit and similar healthcare management organizations
- 反证 [ev_09d0f7e57c9299cf](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): the willingness of the target patient population to try new therapies and of physicians to prescribe these therapies
- 反证 [ev_d4545efe93bea60f](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): In most cases, we do not currently plan to run head-to-head clinical trials evaluating our product candidates against the current standards of care, which may make it more challenging for our product candidates to compete against the current standards of care
- 反证 [ev_1d470d8147cd99e8](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): our competitors may be more successful than us in obtaining patent protection, regulatory exclusivities or FDA approval and commercialize products or achieve widespread market acceptance more rapidly than we do
- 反证 [ev_a453754ef611b7ad](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Our competitors may also succeed in developing, acquiring or licensing technologies and drug products that are more effective or less costly than our product candidates, which could render our product candidates obsolete and noncompetitive
- 反证 [ev_6d62239a168dcaa5](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): new software or hardware enhancement or the integration of software or hardware from a third-party licensor may not be introduced in a timely or cost-effective manner; may interfere with our intellectual property; may not keep pace with technological developments
- 反证 [ev_789b402631c81f8a](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Certain former employees have obtained employment with companies or academic institutions that could be considered competitive with us and are operating their business in areas that are similar to ours, including in their business model, product design efforts, product development or formulation technology
- 反证 [ev_d748cf1f1592d62a](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): there is currently significant uncertainty about the future relationship between the United States and various other countries, including China, with respect to trade policies, treaties, government regulations and tariffs
- 反证 [ev_8de82f9781be520d](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): It is possible further tariffs may be imposed that could affect imports of active pharmaceutical ingredients used in our product candidates, or our business may be adversely impacted by retaliatory trade measures taken by China or other countries
- 反证 [ev_e83180c889f32bc8](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): new tariffs ranging from approximately 10%-12.5% on virtually all imports to the United States. The United States has also imposed significantly higher tariffs applicable to certain imports in select industries, including certain pharmaceuticals
- 反证 [ev_cdaa7135de965d25](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): Current or future tariffs will result in increased research and development expenses, including with respect to increased costs associated with APIs, raw materials, laboratory equipment and research materials and components
- 缺口：按 Serenity 规则：以下方面尚未检验：valuation
- 证伪条件：唯一药品供应商 Alcami 终止合同、停止生产或被竞争对手收购
- 证伪条件：BIOSECURE 法案 OMB 名单正式公布后，公司现有中国相关供应商被列入，导致 CDMO 链断裂
- 证伪条件：CMS 或主要私人险企在首个产品获批后拒绝将其纳入报销目录
- 证伪条件：竞争对手在相同适应症的产品先于 PBLS 获批且临床数据优于其产品
- 证伪条件：GPU/RAM 价格持续上涨或配额限制导致 Helicon 平台研发进度延误超过 12 个月
- 证伪条件：美国对制药进口加征额外关税，API 采购成本超过公司现有现金跑道所能承受的范围
- 证伪条件：核心科学人员离职并加入竞争对手，导致重要技术秘密外泄且法律救济无效

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026年11月12日的10-Q签字页显示，Mathai Mammen 以董事长兼首席执行官身份签署，Thomas Kotarakos 以首席财务官身份签署，两人均在任。通道内无调查或继任披露。

- 支持 [ev_49f96ceb0f283b22](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): By: /s/ Mathai Mammen, M.D., Ph.D. Mathai Mammen, M.D., Ph.D. Chairman, Chief Executive Officer and President Date: November 12, 2026
- 支持 [ev_9eddfb2b547ebeff](https://www.sec.gov/Archives/edgar/data/1657677/000119312526458388/ck0001657677-20260930.htm) (primary-document): By: /s/ Thomas Kotarakos Thomas Kotarakos Chief Financial Officer

## PHG · complete

审查记录：`state/serenity-reviews/PHG-claudecli-5eda909c65a2a7185f94.json`

### supply_chain_map: partial

证据仅显示飞利浦超声LLC制造AI诊断超声系统（输出节点），但无上游原材料/零部件供应商信息，也无下游医院/客户采购关系的具体描述。供应链图谱极不完整。

- 支持 [ev_e09b806d079f6791](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262548) (fda-ai-device-list): Manufacturer: Philips Ultrasound, LLC. Device: EPIQ Inspira Series Diagnostic Ultrasound System; Affiniti Series Diagnostic Ultrasound System.
- 缺口：上游关键输入（探头晶体、ASIC芯片、换能器材料）供应商及集中度
- 缺口：下游客户（医院系统、影像中心）的具体采购或安装关系
- 缺口：分销渠道或服务合同结构
- 证伪条件：披露上游关键部件唯一/双寡头供应商并量化依赖度
- 证伪条件：披露具名客户及采购合同金额

### chokepoint_evidence: unknown

全部证据均为FDA器械授权记录或XBRL标签数据，均未包含供应集中度、替代壁垒或市场份额数据。AI诊断超声获批本身不构成chokepoint证据。

- 缺口：全球超声AI诊断设备市场份额或供应集中度数据
- 缺口：关键输入节点的替代周期和壁垒描述
- 缺口：竞争对手数量和技术差异化证据
- 证伪条件：证明存在多家具备同等AI超声能力的替代供应商，且切换成本低

### customer_dependency: unknown

FDA授权记录仅证明产品已获批准，明确声明不能确立客户依赖关系。证据包中无任何客户采用、设计锁定或安装基数数据。

- 反证 [ev_e09b806d079f6791](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262548) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：具名医院或医疗系统客户的采用情况
- 缺口：长期服务合同或复购率数据
- 缺口：装机量或市场渗透率指标
- 证伪条件：披露主要客户流失或转向竞争对手产品的具体事实

### pure_play: unknown

XBRL标签隐含多个业务板块（Diagnosis & Treatment、Connected Care、Sleep & Respiratory Care、Personal Health等），但XBRL标签名不构成可引用证据，证据包中无任何收入按主题拆分的叙述性数据。无法评估AI诊断业务收入占比。

- 缺口：各业务板块收入的具体金额或占比（叙述性或表格形式）
- 缺口：AI诊断/超声业务单独披露的收入贡献
- 缺口：公司战略重心是否向AI影像诊断集中的管理层表述
- 证伪条件：叙述性文件显示AI诊断业务收入占比低于20%，且公司战略以非AI业务为主

### multi_node_control: unknown

无任何证据显示飞利浦控制超声供应链中两个或以上相连节点。FDA记录仅证明终端设备获批，不涉及上游零部件、原材料或中间制造节点的控制情况。

- 缺口：公司是否内化关键零部件（探头、换能器、AI芯片）制造的证据
- 缺口：垂直整合程度（自制vs外购）的披露
- 证伪条件：证明公司关键零部件完全依赖第三方，自身仅进行系统集成

### earnings_validation: unknown

证据包中的SEC申报文件全部为XBRL维度-成员对数据，不含任何实际财务数字（收入、利润、现金流）。无法验证论点所需的具体财务结果。

- 缺口：FY2025实际收入及同比增速（叙述性或表格数据）
- 缺口：AI诊断业务板块毛利率或营业利润
- 缺口：现金及等价物余额和自由现金流
- 证伪条件：实际财务结果显示诊断业务收入下滑或毛利率持续压缩

### counter_thesis: unknown

证据包未包含任何竞争对手威胁、替代技术路线、地缘政治风险或估值压力的具体讨论。FDA授权记录中的免责声明属于格式性语言，不构成反论证据。无法确认论点已经过压力测试。

- 缺口：主要竞争对手（GE HealthCare、西门子Healthineers、佳能医疗）市场份额对比
- 缺口：AI超声替代路线（软件升级替代硬件换代）的风险评估
- 缺口：美国关税/中国市场准入等地缘政治风险的量化或定性讨论
- 缺口：估值倍数与同业对比
- 证伪条件：披露主要竞争对手在关键市场赢得设计胜利并侵蚀飞利浦份额的具体事实
- 证伪条件：监管机构拒绝关键产品申请或强制召回的记录

### management_governance: unknown

证据包中无任何管理层人员、薪酬结构、董事会构成、审计委员会或未决调查的信息。XBRL标签和FDA记录均不涉及治理事项。

- 缺口：CEO/CFO任期及近期变动情况
- 缺口：董事会独立性和治理结构披露
- 缺口：未决监管调查或法律诉讼信息（特别是呼吸机召回后续事项）
- 证伪条件：披露未解决的重大监管调查或关键管理层空缺

## PRCT · complete

审查记录：`state/serenity-reviews/PRCT-claude-59a4a06432d396d602bb.json`

### supply_chain_map: partial

按 Serenity 规则：缺少上游的具体关系证据。供应链图：公司依赖几乎全部为单一来源的第三方供应商提供零部件及第三方超声系统，在加州圣何塞自制机器人系统和一次性手柄，经分销商/租赁公司或直销渠道销往医院和外科手术中心，Medicare、Medicaid及商业保险作为最终支付方，泌尿科医生为主要使用者。财务结果方面，2025年全年营收同比增长37%至3.081亿美元，2026年前九个月营收同比增长19%至2.759亿美元，截至2026年9月30日装机1,095台，三项均为有据可查的实际数据，与"AI产品推动营收及客户增长"的论点方向一致；前瞻性收入指引亦与论点方向一致，但属指引而非结果。

- 支持 [ev_c6a8a0b1bccacde3](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): We manufacture the robotic systems, the single-use disposable handpiece, integrated scope and other accessories at our facility in San Jose, California.
- 支持 [ev_2e70ebc8e1084571](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): We also plan to leverage our treatment data and software development capabilities to integrate and further develop artificial intelligence and machine learning to enable computer-assisted anatomy recognition and improved treatment planning and personalization.
- 支持 [ev_09ed4d50a3a09244](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): We derive our revenue from sales of our products to hospitals, ambulatory surgery centers and other healthcare facilities, which typically bill all or a portion of the costs and fees associated with using our products to various third-party payors, including Medicare, Medicaid, private commercial insurance companies, health maintenance organizations and other healthcare-related organizations.
- 支持 [ev_fa7721256a90b68d](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): For systems sold to distributors or to leasing companies, revenue is recognized when we transfer control to our intermediary, in accordance with agreed upon shipping terms.
- 支持 [ev_0f3e7d94584c3808](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): Medicare provides reimbursement to our hospital customers for procedures under the hospital outpatient prospective payment system, or HOPPS, and inpatient prospective payment system, or IPPS.
- 支持 [ev_78bed87cac72bf88](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): we are initially focused on targeting urologists who perform resective procedures and converting their resective cases to Aquablation therapy
- 缺口：按 Serenity 规则：缺少上游的具体关系证据

### chokepoint_evidence: unknown

证据中没有任何段落表明PRCT在其所在供应链中控制了一个瓶颈节点。专利条款讨论的是PRCT自身专利保护的不确定性和潜在侵权风险，而非PRCT作为他人供应链的卡喉点。单一来源供应商条款反映的是PRCT对上游供应商的依赖风险，与Serenity方法论所要求的供应集中度或替代壁垒相悖。

- 缺口：PRCT在某一物理输入节点的全球市场份额数据
- 缺口：BPH手术机器人领域的供应集中度或替代周期数据
- 缺口：证明PRCT产品无法被替代的具体技术壁垒证据
- 证伪条件：出现直接竞争产品获得FDA清关并被主要医院采购的具体事实
- 证伪条件：PRCT所使用的核心技术被证明可以低成本替代

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。PRCT 披露了明确的客户使用证据：2025 年全年收入 3.081 亿美元，截至 2026 年 9 月末全球装机 1,095 台（美国 858 台），均为实际付费采用；合作方面仅提及分销商网络和 GPO/IDN 战略账户团队，尚无具名付费客户或签约金额披露。

- 支持 [ev_0164c2173b155b0d](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): We generated revenue of $308.1 million and $224.5 million for the years ended December 31, 2025 and 2024, respectively
- 支持 [ev_c2aaf22068f587e6](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): we had an install base of 1,095 robotic systems globally, including 858 in the United States
- 支持 [ev_27e10e99e4246640](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): revenue of $231.7 million and a net loss of $65.7 million for the nine months ended September 30, 2025
- 支持 [ev_835c38af55284e38](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): our direct sales organization and, in certain regions, our network of distribution partners
- 支持 [ev_413ddd4eb5b8bf15](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): We have also established a strategic accounts team, to build relationships and sell to integrated delivery networks, or group purchasing organizations, among other strategic accounts

### pure_play: partial

证据显示PRCT全部营收来源于AquaBeam/HYDROS机器人系统及配套耗材，业务完全聚焦于前列腺增生BPH的Aquablation治疗领域，无其他业务板块或收入来源的披露，属于该治疗领域的纯粹标的。

- 支持 [ev_517581ef049ad1b4](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): We generated revenue of $275.9 million and incurred a net loss of $85.0 million for the nine months ended September 30, 2026
- 支持 [ev_52fcbac75ea743a0](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): The Company received U.S. Food and Drug Administration clearance in December 2017 to market its AquaBeam ® Robotic System, an automated surgical robot providing tissue removal for the treatment of benign prostatic hyperplasia
- 缺口：明确的业务分部财务披露以确认无其他收入来源
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：公司宣布进入其他治疗领域导致资本分散
- 证伪条件：BPH业务收入占比大幅下降

### multi_node_control: unknown

证据中无任何信息表明PRCT控制供应链中两个或以上相连节点。公司在圣何塞自产机器人，但关键零部件完全依赖外部单一来源供应商，不控制上游；下游配送依赖第三方物流。制造加配送不构成Serenity方法论意义上的多节点控制，因为后者需要对相互关联的瓶颈节点拥有所有权或战略掌控。

- 缺口：PRCT对上游原材料或关键子组件供应商的控股或长期独家控制证据
- 缺口：纵向整合多个价值链节点的具体披露
- 证伪条件：证明PRCT仅为单一产品制造商不控制任何上游关键供应节点的具体披露

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图：公司依赖几乎全部为单一来源的第三方供应商提供零部件及第三方超声系统，在加州圣何塞自制机器人系统和一次性手柄，经分销商/租赁公司或直销渠道销往医院和外科手术中心，Medicare、Medicaid及商业保险作为最终支付方，泌尿科医生为主要使用者。财务结果方面，2025年全年营收同比增长37%至3.081亿美元，2026年前九个月营收同比增长19%至2.759亿美元，截至2026年9月30日装机1,095台，三项均为有据可查的实际数据，与"AI产品推动营收及客户增长"的论点方向一致；前瞻性收入指引亦与论点方向一致，但属指引而非结果。

- 支持 [ev_233bfeeae14f5b58](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): Revenue increased $83.6 million, or 37%, to $308.1 million during the year ended December 31, 2025, compared to $224.5 million during the year ended December 31, 2024.
- 支持 [ev_d36d72c02a07f025](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): The growth in revenue was primarily attributable to an increase 82 Table of Contents of $15.8 million and $60.0 million in revenues from higher sales volumes of both our robotic systems and our single-use disposable handpieces, respectively.
- 支持 [ev_9d3aac79e0a112f6](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): Revenue increased $15.0 million, or 18%, to $98.3 million during the three months ended September 30, 2026, compared to $83.3 million during the three months ended September 30, 2025, and increased $44.3 million or 19% to $275.9 million during the nine months ended September 30, 2026, compared to $231.7 million during the nine months ended September 30, 2025.
- 支持 [ev_8fd7ac5a8ff5f54b](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): we had an install base of 1,095 AquaBeam Robotic Systems and HYDROS Robotic Systems globally, including 858 in the United States

### counter_thesis: unknown

等待按 Serenity 原文重评（模型的初评是 partial，不作为结论）。供应端反论有证据支撑：几乎所有关键零部件依赖单一来源供应商且未获监管批准的备用供应商。但需求侧、替代路径、地缘政治及估值压力测试均缺乏具体证据。竞争风险的相关表述为通用性风险因素语言，不符合引用标准。

- 支持 [ev_007af02c4ceb99d1](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): We rely on third-party suppliers, almost all of whom are single source suppliers, to provide us with certain components, sub-assemblies and materials for our products. These components, sub-assemblies and materials are critical, and, for certain items, there are relatively few alternative sources of supply
- 支持 [ev_8feebf9327f962a3](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000009/prct-20251231.htm) (primary-document): We have not been qualified or obtained necessary regulatory approvals for additional suppliers for most of these components, sub-assemblies and materials
- 缺口：等待按 Serenity 原文重评
- 缺口：竞争产品如激光前列腺手术市场份额变化的具体数据
- 缺口：主要市场医保报销政策变化对需求的影响分析
- 缺口：估值相对于增长预期的合理性分析
- 证伪条件：具名竞争对手发布可比疗效数据并被主要医院采购
- 证伪条件：美国CMS削减Aquablation治疗报销码或报销额度

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。Larry Wood 自 2025 年 9 月 2 日起担任 CEO，Kevin Waters 自 2022 年起担任 CFO，二人均在 2026 年 11 月 4 日的 10-Q 上签署；前任 CEO Zadno 已于 2025 年 9 月 1 日离职，继任人选明确，无未决继任问题；通道中未发现任何政府、监管或董事会调查的披露。

- 支持 [ev_973f77ac651fe020](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000017/prct-20260422.htm) (primary-document): Larry L. Wood 60 President, Chief Executive Officer & Director Kevin Waters 48 EVP, Chief Financial Officer
- 支持 [ev_85096b3b00a3ab11](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000039/prct-20260930.htm) (primary-document): /s/ Larry Wood Larry Wood President and Chief Executive Officer (principal executive officer) /s/ Kevin Waters Kevin Waters EVP, Chief Financial Officer (principal financial and accounting officer)
- 支持 [ev_601264ba8dcf895e](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000017/prct-20260422.htm) (primary-document): Mr. Wood was appointed as President and Chief Executive Officer effective September 2, 2025. (2) Dr. Zadno’s service with the Company as President and Chief Executive Officer ended on September 1, 2025.
- 支持 [ev_44079ddaf8288898](https://www.sec.gov/Archives/edgar/data/1588978/000158897826000017/prct-20260422.htm) (primary-document): Mr. Wood has served as our President and Chief Executive Officer since September 2025 and a member of our Board of Directors since April 2024.

## PRME · complete

审查记录：`state/serenity-reviews/PRME-claudecli-194836d0c6c5e20d4d31.json`

### supply_chain_map: unknown

上游可识别：Broad Institute的Prime Editing专利许可、第三方合同生产商（CDMO）、中国供应商提供部分原材料。产品为Prime Editing基因编辑疗法（PM359/PM577/PM647），使用LNP递送平台。下游为罕见病患者群体及BMS合作。但缺乏具体CDMO名称、原材料供应商和供应链集中度的量化信息。

- 支持 [ev_624e7a35e0895c0d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): if we are required to change third party-manufacturers for any reason, we will be required to verify that the new third party-manufacturer maintains facilities and procedures that comply with quality standards
- 支持 [ev_624e7a35e0895c0d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): the pharmaceutical industry generally, and in some instances we or our collaborators or other third parties on which we rely, depend on China-based suppliers or service providers for certain raw materials
- 支持 [ev_8aad3b4174a4765f](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (sec-8k): we are now extending that experience in vivo , beginning with our liver directed programs. Furthermore, the FDA clearance of our IND for PM647 in Alpha-1 Antitrypsin Deficiency further underscores the versatility of our universal liver LNP platform
- 缺口：具体CDMO合作方名称及合同条款
- 缺口：LNP脂质纳米颗粒及关键原材料的供应商和供应集中度
- 缺口：制造成本结构和产能信息
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现关键原材料或CDMO存在单一来源依赖且无替代方案
- 证伪条件：中国供应商因地缘政治被切断且无法替代

### chokepoint_evidence: unknown

Prime Medicine持有Prime Editing专利组合（10项已授权美国专利），但证据明确指出专利强度存在不确定性，且方法专利无法阻止竞争者开发相同产品用于不同适应症。这是一家临床阶段药企，不具备Serenity方法论所定义的物理供应链瓶颈特征。无证据表明供应集中度或替代壁垒。

- 支持 [ev_0ad0a9c811a529ed](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): We and our licensors have filed patent applications intended to specifically cover our Prime Editing technology and uses with respect to treatment of particular diseases and conditions
- 反证 [ev_0ad0a9c811a529ed](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): Method-of-use patents do not prevent a competitor or other third party from developing or marketing an 70 identical product for an indication that is outside the scope of the patented method
- 缺口：Prime Editing相对于CRISPR/Cas9和碱基编辑的技术替代壁垒的量化证据
- 缺口：全球基因编辑技术供应集中度数据
- 缺口：竞争对手技术追赶所需时间的独立评估
- 证伪条件：其他基因编辑平台（如碱基编辑Beam、CRISPR）在相同适应症中展示优越临床数据
- 证伪条件：Broad Institute向竞争对手授权相同核心专利

### customer_dependency: unknown

BMS合作已确认并产生收入（Q3 2026合作收入421.3万美元），BMS是唯一披露的合作伙伴/客户。但终端产品尚无商业化客户，所有管线均处于临床阶段。PM359计划2027上半年提交BLA，PM577a和PM647预计2027年有初步临床数据。尚无已批准产品或商业销售。

- 支持 [ev_dc8f16897ff65d1a](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (primary-document): Collaboration revenue — related party $ 4,213 $ 1,179
- 支持 [ev_8aad3b4174a4765f](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (sec-8k): Planning for a BLA submission for PM359 in the first half of 2027
- 缺口：BMS合作协议的具体里程碑付款金额和触发条件
- 缺口：除BMS外的其他潜在商业合作伙伴
- 缺口：PM359获批后的商业化计划和目标市场规模
- 缺口：引用不存在或原文无法匹配
- 证伪条件：BMS终止合作协议
- 证伪条件：PM359 BLA被FDA拒绝
- 证伪条件：竞争疗法在CGD、Wilson病或AATD适应症中率先获批

### pure_play: unknown

Prime Medicine是100%纯正的Prime Editing基因编辑疗法公司，单一经营分部，所有收入来自基因编辑合作，所有研发支出集中于Prime Editing管线。无非核心业务分散主题敞口。

- 支持 [ev_cd3ccabbf748d42d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (primary-document): Prime Medicine is a leading biotechnology company dedicated to creating and delivering the next generation of gene editing therapies to patients. The Company is deploying its proprietary Prime Editing platform
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司进入与Prime Editing无关的业务领域
- 证伪条件：收购非基因编辑资产导致主题敞口稀释

### multi_node_control: unknown

Prime Medicine拥有Prime Editing平台技术和LNP肝脏递送平台，但这些是同一产品开发流程中的技术组件，并非Serenity方法论定义的供应链上下游多节点控制。公司不控制原材料供应或制造环节，依赖第三方CDMO。无证据表明公司控制两个或以上相连的供应链节点。

- 支持 [ev_8aad3b4174a4765f](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (sec-8k): the FDA clearance of our IND for PM647 in Alpha-1 Antitrypsin Deficiency further underscores the versatility of our universal liver LNP platform
- 反证 [ev_624e7a35e0895c0d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): a third party-manufacturer may possess technology related to the manufacture of our product candidate that such third party-manufacturer owns independently. This would increase our reliance on such third party-manufacturer
- 缺口：自有生产设施或关键原材料控制的证据
- 缺口：垂直整合程度的说明
- 证伪条件：公司建立自有制造能力并控制关键原材料供应

### earnings_validation: unknown

临床阶段准备期公司，亏损为预期状态。Q3 2026净亏损3904.3万美元，截至9/30现金仅6115.7万美元（约4.6个月跑道），但2026年11月完成公开发行筹集1.437亿美元总额（净额约1.347亿美元），形式现金约2.095亿美元，跑道延长至2027年底。融资已完成，可支撑下一阶段里程碑（PM359 BLA提交、PM577a/PM647临床数据）。但该融资为稀释性股权发行，确认了融资风险标记。

- 支持 [ev_dc8f16897ff65d1a](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (primary-document): Cash, cash equivalents, and investments $ 61,157 $ 177,680
- 支持 [ev_cd3ccabbf748d42d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (primary-document): Prime Medicine expects that its cash, cash equivalents and investments as of September 30, 2026, together with net proceeds from its follow-on public offering of $134.7 million in November 2026, will be sufficient to fund its operating expenses and capital expenditure requirements through 2027
- 支持 [ev_d2784aec1deb62d3](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (primary-document): Net Loss: Net loss was $39.0 million for the three months ended September 30, 2026, as compared to $50.6 million for the three months ended September 30, 2025
- 缺口：2027年后的融资计划和预期现金需求
- 缺口：若PM359获批的商业化资金需求估算
- 缺口：引用不存在或原文无法匹配
- 证伪条件：烧钱速度大幅增加导致跑道不足以覆盖2027年里程碑
- 证伪条件：2027年后无法获得额外融资

### counter_thesis: unknown

已识别多个反面论点：（1）融资稀释——尽管11月发行已完成，跑道仅至2027年底，2028年后大概率需要再次融资；（2）IP不确定性——方法专利不阻止竞争者在不同适应症上开发相同产品；（3）Beam仲裁虽已解决，但暴露了IP边界争议风险；（4）依赖第三方制造和中国供应商。但缺乏来自竞争对手管线的具体临床数据比较，无法充分评估替代风险。financingRisk为true，已确认稀释性股权发行。

- 支持 [ev_0ad0a9c811a529ed](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): Method-of-use patents do not prevent a competitor or other third party from developing or marketing an 70 identical product for an indication that is outside the scope of the patented method
- 支持 [ev_624e7a35e0895c0d](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): regional or single-source dependencies may in some cases accentuate these risks. For example, the pharmaceutical industry generally, and in some instances we or our collaborators or other third parties on which we rely, depend on China-based suppliers
- 反证 [ev_0ad0a9c811a529ed](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): The strength of patents in the biotechnology and pharmaceutical field involves complex legal and scientific questions and can be uncertain
- 缺口：竞争对手（Beam、Verve、Intellia等）在相同适应症的管线进展对比
- 缺口：Prime Editing相对碱基编辑和CRISPR的临床优劣比较数据
- 缺口：2028年及以后的融资需求估算和潜在稀释幅度
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：PM359 BLA被拒或需要额外临床试验
- 证伪条件：PM577a或PM647临床试验显示安全性问题或无效
- 证伪条件：竞争性基因编辑疗法在相同适应症率先获批
- 证伪条件：2027年后无法以合理条件获得融资
- 证伪条件：Broad Institute撤销或限制核心专利许可

### management_governance: unknown

治理结构完整：审计委员会（Michael Kelly主席，SEC认定的审计委员会财务专家）、薪酬委员会、提名与公司治理委员会均已设立，全部成员满足Nasdaq独立性要求。CEO Allan Reine, M.D.在位。已通过商业行为和道德准则。但缺乏关于管理层任期、关键人物流失风险、以及CEO/CSO任职时间的详细信息。

- 支持 [ev_80c774f218264046](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): Our board of directors has determined that all of the members of our audit committee satisfy the relevant independence requirements for service on the audit committee set forth in the rules of the SEC and the Nasdaq listing rules
- 支持 [ev_5efbd3c3adb7af9e](https://www.sec.gov/Archives/edgar/data/1894562/000162828026013569/prme-20251231.htm) (primary-document): developing and recommending to our board of directors criteria for our board of directors and committee membership
- 支持 [ev_8aad3b4174a4765f](https://www.sec.gov/Archives/edgar/data/1894562/000162828026073372/q320268-kex991xpressrelease.htm) (sec-8k): said Allan Reine, M.D., Chief Executive Officer of Prime Medicine
- 缺口：CEO及关键高管的任职时间和任期稳定性
- 缺口：关键科学创始人/CSO的留任情况
- 缺口：近期高管层变动记录
- 缺口：引用不存在或原文无法匹配
- 证伪条件：CEO或关键科学负责人离职
- 证伪条件：监管调查或治理丑闻披露
- 证伪条件：董事会独立性受到质疑

## QTI · complete

审查记录：`state/serenity-reviews/QTI-claudecli-7f04eb0f55913d81f852.json`

### supply_chain_map: unknown

证据仅包含财务指标，无任何关于上游原材料、公司产品形态或下游用户关系的描述，无法绘制供应链节点图。

- 缺口：公司产品的具体描述
- 缺口：上游供应商或原材料依赖
- 缺口：下游客户或用户群体的披露

### chokepoint_evidence: unknown

证据中无任何关于供应集中度、替代壁垒或市场控制地位的记录，AI设备身份来自screenContext（不可引用），无法判断是否存在卡脖子节点。

- 缺口：全球供应商数量和市场份额
- 缺口：替代产品的可行性和切换周期
- 缺口：技术或认证壁垒的具体描述

### customer_dependency: unknown

XBRL数据显示收入存在且同比增长，但未披露任何客户名称、合同或采用案例，无法确认客户依赖关系。

- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 7,340,000 for 2026-07-01 to 2026-09-30
- 缺口：具名客户或合作伙伴的披露
- 缺口：设计定点或采购协议
- 缺口：客户集中度数据

### pure_play: unknown

证据中无分部收入或业务结构描述，无法评估主题收入占比；财务数据不足以判断是纯正标的还是多元化业务。

- 缺口：业务分部或产品线收入拆分
- 缺口：非AI医疗影像业务的占比披露

### multi_node_control: unknown

证据中无任何关于公司控制多个供应链节点的记录，仅有财务数据，无法评估垂直整合程度。

- 缺口：公司在供应链中所处节点的描述
- 缺口：纵向整合或关键资产控制的披露

### earnings_validation: partial

有实际带日期的收入数据且同比增长75.1%，单季净亏损仅29.7万元接近盈亏平衡，支持业务正在商业化；但YTD经营活动现金流出1067.8万元，账面现金仅812.4万元，年化烧钱速率超过现有现金储备，现金跑道不足12个月，存在实质性融资风险；且收入来源不明，无法验证与命题的关联性。

- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 7,340,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 4,192,101, a change of +75.1%
- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -297,000 for 2026-07-01 to 2026-09-30
- 反证 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -10,678,000 for 2026-01-01 to 2026-09-30
- 反证 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 8,124,000 for as of 2026-09-30
- 缺口：收入来源和产品线的具体描述
- 缺口：毛利率数据
- 缺口：未来季度收入指引或合同积压
- 证伪条件：若下季收入不能覆盖经营性现金流出速率，且无新融资披露，则现金耗尽风险将直接威胁持续经营能力

### counter_thesis: partial

现金812.4万元对比YTD经营现金流出1067.8万元（9个月），年化烧钱速率约1420万元，超过现有现金储备，融资风险明显，股权稀释路径极可能；但证据不足以评估供给侧替代、需求侧竞争、地缘政治风险或估值合理性，反命题分析不完整。

- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 8,124,000 for as of 2026-09-30
- 支持 [ev_b4431c96fdd0bda9](https://data.sec.gov/api/xbrl/companyfacts/CIK0001844505.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -10,678,000 for 2026-01-01 to 2026-09-30
- 缺口：竞争对手或替代产品的具体信息
- 缺口：地缘政治暴露分析
- 缺口：估值合理性数据
- 缺口：潜在融资计划或授信额度披露
- 证伪条件：若未来12个月内完成股权融资或债务融资补充现金，则短期流动性风险解除；若收入增速持续且经营杠杆改善使现金流转正，则烧钱风险自然消退

### management_governance: unknown

证据中无管理层、董事会构成、薪酬结构、治理文件或任何负面治理事件的记录，无法评估此门。

- 缺口：高管和董事会成员信息
- 缺口：股权结构和控制权安排
- 缺口：审计意见或任何监管调查披露

## RDNT · complete

审查记录：`state/serenity-reviews/RDNT-claude-c54de4f49a237bd1a0f4.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 8 条原文）。供应链图谱：RadNet 以旗下 418 家影像中心为数据底座，通过收购 iCAD、See-Mode、CIMAR、Gleamer 等 AI 技术公司及 eRad 调度系统，整合上游 AI 能力与工作流输入，向超 3070 家外部客户及商业险、医保等付款方输出 DeepHealth AI 临床方案，形成影像中心—工作流—图像数据—AI 软件的垂直闭环。对照"垂直整合创造可防御的学习与分发优势"论点，Digital Health 收入 FY2025 增 41%、2026 前三季再增 46%，外部客户从 486 增至 3070，ARR 从 7500 万美元增至 1.126 亿，分部间授权费（FY2025 达 4067 万美元）印证内部闭环已在运转，方向上支持论点；但 Digital Health 分部 FY2025 仍亏损 3230 万美元且近 45% 收入来自内部转让，外部商业变现能力尚待时间验证。

- 支持 [ev_b9a6458fea1962bc](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): iCAD, Inc., an AI-powered breast health solutions company
- 支持 [ev_32e0b5773b01f448](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): See-Mode Technologies, which enhances ultrasound-based diagnostics through artificial intelligence
- 支持 [ev_388c777ff110a56e](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): CIMAR (UK) Limited, which provides cloud-based medical image storage, PACS, and AI-enabled imaging workflow solutions
- 支持 [ev_06dbf947f4a43431](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): acquisition of Gleamer, a digital health business
- 支持 [ev_2bee01d111b2b116](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): our eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation
- 支持 [ev_783f04238b596e46](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Third Amended and Restated First Lien Credit and Guaranty Agreement (the “Barclays Credit Agreement”), with Barclays Bank PLC and the lenders and financial institutions named therein
- 支持 [ev_8ecf60e3ca8e4f4b](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): we recently completed three acquisitions: iCAD, Inc., an AI-powered breast health solutions company; See-Mode Technologies, which enhances ultrasound-based diagnostics through artificial intelligence; and CIMAR (UK) Limited, which provides cloud-based medical image storage, PACS, and AI-enabled imaging workflow solutions.
- 支持 [ev_a3c82f6cb5ca42dd](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): our eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation.
- 支持 [ev_dec6ec275b530232](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Across our portfolio of AI solutions, we have 22 FDA clearances and 15 CE marks
- 支持 [ev_eb9fa0739a398bff](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Digital Health segment develops and deploys clinical applications to enhance interpretation of medical images and improve patient outcomes with a current emphasis on breast, prostate, and lung cancer diagnostics
- 支持 [ev_3f4bcfaeddda5218](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Non-Capitalized R&D - DeepHealth Cloud OS & Generative AI
- 支持 [ev_2bee01d111b2b116](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): our eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation
- 支持 [ev_f4cf047eff267927](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Centers in operation 418 398 366 Total consolidated revenue $ 2,040 $ 1,830 $ 1,617
- 支持 [ev_5a8c8d5ae7c80312](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): The vast majority of our centers offer multi-modality imaging services, a strategy that diversifies revenue streams, reduces exposure to reimbursement changes and provides patients and referring physicians one location to serve the needs of multiple procedures.
- 支持 [ev_3e720c8cd7c181ab](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Our Digital Health segment develops and deploys clinical applications to enhance interpretation of medical images and improve patient outcomes with a current emphasis on breast, prostate, and lung cancer diagnostics.
- 支持 [ev_094ad27d850011c5](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Across our portfolio of AI solutions, we have 22 FDA clearances and 15 CE marks.
- 支持 [ev_0ce3fb46462f3811](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Non-Capitalized R&D - DeepHealth Cloud OS & Generative AI 20,155 14,995 5,160
- 支持 [ev_2f40875c4fb4b404](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Our Digital Health segment provides these solutions to RadNet and to over 2000 customers in the U.S. and outside of the U.S.
- 支持 [ev_4c5a72f82a004663](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): the segment’s customer base had expanded to 3,070 customers, compared with 2,042 as of September 30, 2025
- 支持 [ev_4979614e2281bd86](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): approximately 23.4% of our net service revenue generated at our diagnostic imaging centers was derived from federal government sponsored healthcare programs (Medicare) and 2.5% from state sponsored programs (Medicaid)
- 支持 [ev_c11ac71baeca82c9](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Commercial insurance $ 1,130,114 $ 1,018,327 $ 879,792
- 支持 [ev_12e141273c94ce6d](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): The contractual relationships with patients, in most cases, also involve a third-party payor (Medicare, Medicaid, managed care health plans and commercial insurance companies
- 支持 [ev_f06bd2519b0ac13b](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): approximately 23.4% of our net service revenue generated at our diagnostic imaging centers was derived from federal government sponsored healthcare programs (Medicare) and 2.5% from state sponsored programs (Medicaid).
- 支持 [ev_9ccd09544268fb9b](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Commercial insurance $ 343,331 $ 287,769 $ 998,859 $ 829,295

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 9 条原文）。壁垒方面：RadNet 凭借门店数量与多模态覆盖构成规模型市场份额优势（company_controls），PACS 硬件依赖单一第三方采购（company_depends），Imagen 通过数据合作协议依赖 RadNet 的影像数据（company_controls）；竞争者为独立影像运营商、私募支持连锁及医院自建设备。自主环节方面：RadNet 自主持有影像数据并开发 DeepHealth Cloud OS（data + model_software），eRad 子公司自主设计调度与存储系统（design），Digital Health 部门自主部署临床应用（service），PACS 核心软件自主开发并由自有销售团队销售（model_software + sales），仅 PACS 硬件外购（manufacturing 不在手）。

- 支持 [ev_f87b31c96b4a34dd](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Our scale in both the number of our locations and the number and types of imaging equipment we offer is one of our competitive advantages.
- 支持 [ev_580f0b1e5ac664e0](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): a data partnership agreement granting Imagen access to certain imaging data for artificial intelligence development and commercialization
- 支持 [ev_37fecd2789e1cc40](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Through the management agreements we have exclusive authority over all non-medical decision making related to the ongoing business operations and we determine the annual budget.
- 反证 [ev_a5b0e2778534b961](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): independent imaging operators, private equity-backed chains, and smaller regional operators
- 反证 [ev_0b878ee3cdaebcaa](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): hospitals, clinics and radiology groups that operate their own imaging equipment
- 反证 [ev_7d4002e2284df34b](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Hardware, which is not unique or special purpose, is purchased from a third-party and resold to customers with a small mark-up.
- 反证 [ev_94861778c0a34c24](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Some of our competitors may have, now or in the future, access to greater financial resources than we do and may have access to newer, more advanced equipment.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 9 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。Digital Health（DeepHealth）业务已披露3,070名外部客户、全球数千个筛查站点、ARR 1.126亿美元（2026年9月30日），并附有英国肺癌筛查"使用最广"声明；成像中心运营规模439家，合资管理费收入具体披露。无纯合作公告类段落。风险项包括：161家合资中心为关联方客户、ARR合同不保证续签、以及成像业务收入高度依赖无合同约束的医生转诊。

- 支持 [ev_e6d82f8c03bf20f6](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): The Digital Health segment provides these solutions to RadNet and to 3,070 customers in the United States and internationally.
- 支持 [ev_8b383d81ce238de8](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Our technology is deployed worldwide, including at thousands of screening sites in the United States and Europe, and is the most widely used solution for lung cancer screening in the United Kingdom.
- 支持 [ev_89bd65b322ada2ec](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): ARR was $112.6 million as of September 30, 2026, compared with $67.3 million as of September 30, 2025.
- 支持 [ev_764fe5285d93aa56](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): As of September 30, 2026, we operated directly, or indirectly through joint ventures with hospitals and health system partners, 439 centers located in Arizona, California, Delaware, Florida, Idaho, Indiana, Maryland, New Jersey, New York, Texas, and Virginia.
- 支持 [ev_77f414d099b40bec](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): We charged management service fees from the centers underlying these joint ventures of approximately $7.5 million and $6.5 million for the three months ended September 30, 2026 and 2025, respectively, and $22.9 million and $19.1 million for the nine months ended September 30, 2026 and 2025, respectively.

### pure_play: partial

AI 业务约占收入 5%，主体是影像中心运营。

- 缺口：Digital Health 收入占比的年报原文

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（data、model_software、design、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 9 条原文）。壁垒方面：RadNet 凭借门店数量与多模态覆盖构成规模型市场份额优势（company_controls），PACS 硬件依赖单一第三方采购（company_depends），Imagen 通过数据合作协议依赖 RadNet 的影像数据（company_controls）；竞争者为独立影像运营商、私募支持连锁及医院自建设备。自主环节方面：RadNet 自主持有影像数据并开发 DeepHealth Cloud OS（data + model_software），eRad 子公司自主设计调度与存储系统（design），Digital Health 部门自主部署临床应用（service），PACS 核心软件自主开发并由自有销售团队销售（model_software + sales），仅 PACS 硬件外购（manufacturing 不在手）。

- 支持 [ev_580f0b1e5ac664e0](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): a data partnership agreement granting Imagen access to certain imaging data for artificial intelligence development and commercialization
- 支持 [ev_3f4bcfaeddda5218](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Non-Capitalized R&D - DeepHealth Cloud OS & Generative AI
- 支持 [ev_0fda960df97663ee](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation
- 支持 [ev_23acbc9e799d4300](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): We have developed and sell Picture Archiving Communications Systems (“PACS”) and related services.
- 支持 [ev_b2f6dd05dc8cb8a9](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): The PACS sales are made primarily through our sales force
- 支持 [ev_5ab243f965efca3f](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): RadNet provides non-medical, technical and administrative services to the Consolidated Medical Group
- 支持 [ev_a587c867826a5fe6](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): our eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation
- 支持 [ev_01346c0152b84668](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Health segment develops and deploys clinical applications to enhance interpretation of medical images and improve patient outcomes with an emphasis on brain, breast, prostate, and pulmonary diagnostics.
- 支持 [ev_28a304604663ee98](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): The PACS sales are made primarily through our sales force and generally include hardware, software, installation, training and first-year warranty support.
- 支持 [ev_ae84e06eb7ca2418](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): providing, among other things, day-to-day operational oversight, revenue cycle, human resources, finance, accounting and information systems to the imaging centers
- 支持 [ev_2d58236388335f7e](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): eRad subsidiary, which designs the underlying critical scheduling, data storage and retrieval systems necessary for imaging center operation.
- 支持 [ev_ef25fb75b1f63e78](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): When we develop our own software and artificial intelligence solutions we capitalize and amortize those costs over their useful life of 1 to 12 years.
- 支持 [ev_456e4a3cb1c76e8f](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): RadNet provides non-medical, technical and administrative services to the Consolidated Medical Group for which it receives a management fee
- 缺口：按 Serenity 规则：自己控制的环节（data、model_software、design、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 9 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。供应链图谱：RadNet 以旗下 418 家影像中心为数据底座，通过收购 iCAD、See-Mode、CIMAR、Gleamer 等 AI 技术公司及 eRad 调度系统，整合上游 AI 能力与工作流输入，向超 3070 家外部客户及商业险、医保等付款方输出 DeepHealth AI 临床方案，形成影像中心—工作流—图像数据—AI 软件的垂直闭环。对照"垂直整合创造可防御的学习与分发优势"论点，Digital Health 收入 FY2025 增 41%、2026 前三季再增 46%，外部客户从 486 增至 3070，ARR 从 7500 万美元增至 1.126 亿，分部间授权费（FY2025 达 4067 万美元）印证内部闭环已在运转，方向上支持论点；但 Digital Health 分部 FY2025 仍亏损 3230 万美元且近 45% 收入来自内部转让，外部商业变现能力尚待时间验证。

- 支持 [ev_f4cf047eff267927](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Centers in operation 418 398 366 Total consolidated revenue $ 2,040 $ 1,830 $ 1,617
- 支持 [ev_a85da922e7de6872](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Digital Health segment revenues increased $27.0 million or 41.1% , to $92.7 million , compared to $65.7 million for the year ended December 31, 2024
- 支持 [ev_dc0647fb8a0069d9](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): the segment’s customer base expanded from 486 to 2,075
- 支持 [ev_8ef0d209629f4986](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): procedure volumes increased from 19.1 million to 24.1 million, primarily reflecting the addition of iCAD
- 支持 [ev_5f8e8aa6754efbbb](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Annual Recurring Revenue or ARR, at the end of 2025 was $75 million
- 支持 [ev_c974c0c9863640d2](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): External revenue represented 55.3% of total segment revenue for 2025
- 支持 [ev_b2d16b6879d97e10](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): intersegment software licensing fees from the Digital Health segment, which are eliminated in consolidation
- 支持 [ev_74f6207a009ded2b](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Intersegment revenues — 40,674 40,674
- 支持 [ev_f4622c8050d94cc2](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Our 10.9% increase in Imaging Center revenue compared to the same period last year was driven by higher fees per imaging procedure and increased procedure volumes
- 支持 [ev_b33a3fe390fc110f](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Digital Health segment revenues increased $29.7 million, or 45.8%, to $94.5 million, compared with $64.8 million for the nine months ended September 30, 2025
- 支持 [ev_8d63180b075f0175](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): a 94.6% increase in Clinical-related revenue and a 45.8% increase in Enterprise Informatics revenue
- 支持 [ev_f543fa910f20fe8d](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Procedure volumes supported by Digital Health solutions increased from 6.6 million to 18.1 million for the three months ended September 30, 2026 and from 16.8 million to 45.8 million for the nine months ended September 30, 2026
- 支持 [ev_06195cee0e5ea08a](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): ARR was $112.6 million as of September 30, 2026, compared with $67.3 million as of September 30, 2025
- 支持 [ev_9eb09a3a0ccd28a3](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Systemwide same center revenue $ 633,699 $ 578,481 55,218 9.5 %

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。通过考察各维度，供给侧（劳动力成本+债务成本）与需求侧（报销费率削减）均存在实质性反论据，替代性技术风险亦有文件支撑；地缘政治对该业务影响边际较小，因其收入结构以美国本土为主。

- 反证 [ev_4f7bf07d4a567585](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): the healthcare industry has faced considerable workforce challenges, including shortages of skilled personnel and increased wage competition
- 反证 [ev_1be30d10a5855e8f](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Most of our indebtedness is borrowed under terms with variable interest rates
- 反证 [ev_e3fbe7f7691375f8](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): significant amounts of capital to fund operations, particularly in the development or acquisition of diagnostic imaging centers and the acquisition of diagnostic imaging equipment
- 反证 [ev_a5df2dbee1042670](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Medicare payment and coverage policies in the final rule could result in reimbursement reductions or reduced volume of diagnostic imaging services at our imaging centers
- 反证 [ev_2f3f98822a567d86](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): reimbursement schedules are at or below Medicare reimbursement levels
- 反证 [ev_11a3a05edc1ee00d](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): reimbursement rate cuts may be pursued as a cost-saving measure by third-party payors resulting from the implementation of the federal No Surprises Act
- 反证 [ev_011a9a451e6319be](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Medicare 158,128 123,254 445,872 347,641
- 反证 [ev_5ab1687d8028bb8a](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): advances in technology may enable physicians and others to perform diagnostic imaging procedures without us
- 反证 [ev_c797c14394a49aca](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): If the development of new technologies accelerates the obsolescence of our current equipment, we may lose some of our competitive advantage
- 反证 [ev_3b21ed0973f41efe](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): Competition among manufacturers for a greater share of the diagnostic imaging equipment market may result in technological advances in the speed and imaging capacity of new equipment
- 反证 [ev_7f72357cb588f070](https://www.sec.gov/Archives/edgar/data/790526/000162828026013337/rdnt-20251231.htm) (primary-document): For our operations in Canada, Europe, Australia and the United Kingdom, the functional currency of our foreign subsidiaries is the local currency
- 反证 [ev_cbf1ae9e7b9ba585](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Currency Translation Adjustments $( 3,005 ) $( 2,307 ) $( 5,312 )
- 反证 [ev_08ab217d30c00021](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): Within our Imaging Centers segment, we are a national provider of diagnostic imaging services in the United States
- 证伪条件：Medicare/Medicaid报销费率连续两年净削减，导致每次检查平均净收入下降超过5%
- 证伪条件：影像技术人员（放射技师、MRI操作员）年离职率持续超过20%，同时工资增速超出收入增速
- 证伪条件：新型便携式或点对点AI诊断设备获FDA批准并被大型医疗系统采购，导致外转影像检查量下降
- 证伪条件：利率长期维持高位使公司浮动利率债务利息支出年增超过2000万美元，压缩利润率至盈亏线附近
- 证伪条件：私募股权支持的竞争对手通过资本优势在RadNet核心市场（加州、佛罗里达、马里兰、新泽西）大量开设中心，使公司市占率出现可量化下滑

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。CEO Howard G. Berger 和 CFO Mark D. Stolper 均于 2026 年 11 月 9 日亲签最新 10-Q，确认在任；代理声明无任何需披露的法律程序或调查；Forthuber/Hames 职称含"CEO"但属分部运营级别，不影响公司级 CEO/CFO 连续性；主要关注点为 CEO Berger 通过 BRMG 与公司存在重大持续性关联方交易，以及董事长兼 CEO 双重角色。

- 支持 [ev_e92df83ea24db47d](https://www.sec.gov/Archives/edgar/data/790526/000162828026072345/rdnt-20260930.htm) (primary-document): By: /s/ Howard G. Berger, M.D. Howard G. Berger, M.D., President and Chief Executive Officer (Principal Executive Officer) Date: November 9, 2026 By: /s/ Mark D. Stolper Mark D. Stolper, Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_23f5d928746d2cca](https://www.sec.gov/Archives/edgar/data/790526/000168316826003086/radnet_idef14a.htm) (primary-document): Howard G. Berger, M.D. - President and Chief Executive Officer (our principal executive officer) · Mark D. Stolper - Executive Vice President and Chief Financial Officer (our principal financial officer)
- 支持 [ev_ec71b4cc364be3cc](https://www.sec.gov/Archives/edgar/data/790526/000168316826003086/radnet_idef14a.htm) (primary-document): None of our current directors or executive officers have been, during the past 10 years, involved in any legal proceedings required to be disclosed pursuant to Item 401(t) of Regulation S-K.
- 支持 [ev_341052c9f1f40de5](https://www.sec.gov/Archives/edgar/data/790526/000168316826003086/radnet_idef14a.htm) (primary-document): There have been no material proceedings to which any director, executive officer or affiliate of the Company, any owner of record or beneficially of more than five percent of any class of voting securities of the Company, or any associate of any such director, executive officer, affiliate of the Company, or security holder is a party adverse to the Company or any of its subsidiaries or has a material interest adverse to the Company or any of its subsidiaries.
- 支持 [ev_3eca75137def773e](https://www.sec.gov/Archives/edgar/data/790526/000168316826003086/radnet_idef14a.htm) (primary-document): three of the above Named Executive Officers had their job titles changed effective as of January 1, 2026 as shown below. Name New Title Stephen Forthuber President and Chief Executive Officer – Eastern Operations Norman Hames President and Chief Executive Officer – Western Operations Mital Patel Executive Vice President and Chief Operating Officer
- 支持 [ev_e7a8ac79c4fd2004](https://www.sec.gov/Archives/edgar/data/790526/000168316826003086/radnet_idef14a.htm) (primary-document): We maintain emergency succession plans for the CEO and other executive committee members.

## RMD · complete

审查记录：`state/serenity-reviews/RMD-claudecli-0ec52ed1a296aba6b304.json`

### supply_chain_map: partial

证据仅显示ResMed制造AI医疗设备（PTCS）并拥有睡眠健康与住宅护理软件两个业务板块，但上游原材料供应商及下游具体客户关系均无记录在案。

- 支持 [ev_36d245be83bd66ea](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K251657) (fda-ai-device-list): Manufacturer: ResMed Corp. Device: Personalized Therapy Comfort Settings (PTCS). Final decision date: 12/05/2025.
- 支持 [ev_104c8ccbef11b57f](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): rmd:SleepAndBreathingHealthMember 2025-07-01 2026-06-30
- 支持 [ev_104c8ccbef11b57f](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): rmd:ResidentialCareSoftwareMember 2025-07-01 2026-06-30
- 缺口：上游零部件及原材料供应商名称与集中度
- 缺口：下游具体客户（医院、保险公司、家庭护理机构）的披露关系
- 缺口：供应链各节点之间的具体依赖描述
- 证伪条件：发现主要供应商已被替代或中断的披露
- 证伪条件：发现主要分销渠道终止合同的记录

### chokepoint_evidence: unknown

证据中无任何供应集中度、替代壁垒或市场份额数据。FDA记录仅证明产品已获批，不能证明存在护城河或瓶颈控制。

- 缺口：全球同类设备（CPAP/ASV）供应商集中度数据
- 缺口：竞品替代周期或re-qualification成本的具体披露
- 缺口：ResMed在关键部件中的市场份额
- 证伪条件：证据显示多家竞争对手拥有同等FDA清关产品且可自由替代
- 证伪条件：主要组件供应商数量超过5家且分布分散

### customer_dependency: unknown

证据中无任何具名客户、采用数据或设计获批披露。XBRL标签名称仅为会计分类，不构成客户关系证据。

- 缺口：具名下游客户（医疗系统、保险支付方、家庭护理公司）
- 缺口：客户集中度披露（收入来自前五大客户的比例）
- 缺口：myAir平台或云端数据服务的用户规模
- 证伪条件：发现主要客户终止合同或转向竞争对手的披露
- 证伪条件：发现收入高度集中于单一客户且该客户正在流失

### pure_play: partial

XBRL标签显示公司存在两个独立业务板块（睡眠健康与住宅护理软件），但MatrixCare已被列为持有待售，显示公司正在向聚焦睡眠健康收敛。由于无分部收入拆分，无法量化主题敞口比例。

- 支持 [ev_830f99f7e46c020b](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): us-gaap:DiscontinuedOperationsHeldforsaleMember rmd:MatrixCareBusinessMember 2026-06-30
- 反证 [ev_104c8ccbef11b57f](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): rmd:ResidentialCareSoftwareMember 2025-07-01 2026-06-30
- 缺口：睡眠健康与住宅护理软件各板块的营收拆分
- 缺口：剥离MatrixCare后的预期业务结构说明
- 缺口：AI医疗/临床数据软件收入占总收入的比例
- 证伪条件：发现住宅护理软件板块贡献超过30%收入且无退出计划
- 证伪条件：发现收购新非相关业务导致主题敞口被稀释

### multi_node_control: unknown

证据未披露ResMed在供应链中控制两个以上相互连接节点的具体信息。FDA记录仅证明单一产品获批，NoctrixHealth收购记录仅为XBRL标签，无节点控制描述。

- 缺口：证明公司同时控制设备制造与数据平台两个互联节点的披露
- 缺口：纵向整合描述（例如内部传感器制造+云端算法+患者管理）
- 缺口：NoctrixHealth收购如何扩展节点控制的说明
- 证伪条件：发现关键节点外包给第三方且无排他协议
- 证伪条件：发现多节点之间无结构性锁定关系

### earnings_validation: partial

XBRL一手证据显示FY2027Q1（截至2026-09-30）季度营收14.1亿美元，同比增长+5.9%，净利润4.18亿美元，经营现金流4.22亿美元，账面现金10.1亿美元，财务健康，增长趋势与论题一致。

- 支持 [ev_4fb65163c1c82250](https://data.sec.gov/api/xbrl/companyfacts/CIK0000943819.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,414,814,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_4fb65163c1c82250](https://data.sec.gov/api/xbrl/companyfacts/CIK0000943819.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 1,335,582,000, a change of +5.9%
- 支持 [ev_4fb65163c1c82250](https://data.sec.gov/api/xbrl/companyfacts/CIK0000943819.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 418,413,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_4fb65163c1c82250](https://data.sec.gov/api/xbrl/companyfacts/CIK0000943819.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): 422,422,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_4fb65163c1c82250](https://data.sec.gov/api/xbrl/companyfacts/CIK0000943819.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 1,010,742,000 for as of 2026-09-30
- 缺口：各业务板块的分部盈利能力拆分
- 缺口：毛利率趋势及软件业务vs.设备业务的利润贡献对比
- 缺口：通过需要直接相关的原始披露及完整证据
- 证伪条件：发现营收增长主要来自一次性采购而非经常性订阅收入
- 证伪条件：发现运营现金流相对净利润大幅下降（质量恶化）

### counter_thesis: partial

证据显示MatrixCare被列为持有待售，意味着业务转型风险和处置不确定性。然而GLP-1药物对睡眠呼吸暂停需求的潜在替代冲击、主要竞争对手市场份额变化及地缘政治风险均无一手证据覆盖，反论尚未得到充分压力测试。

- 支持 [ev_830f99f7e46c020b](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): us-gaap:DiscontinuedOperationsHeldforsaleMember rmd:MatrixCareBusinessMember 2026-06-30
- 缺口：GLP-1/减肥药对睡眠呼吸暂停患病率及CPAP需求的量化影响
- 缺口：飞利浦召回事件后市场份额恢复情况及对ResMed的竞争压力
- 缺口：中国及东南亚制造敞口与供应链中断风险
- 缺口：估值对比（EV/EBITDA、P/FCF相对历史分位）
- 证伪条件：临床数据显示GLP-1使用者CPAP依从率显著下降
- 证伪条件：竞争对手重返市场后ResMed市占率出现可量化下滑
- 证伪条件：监管机构对AI设备（PTCS）发出安全警告或召回

### management_governance: unknown

10-K确认公司已按SOX 404(b)条款由外部审计师对内部控制进行认证，属于大型加速申报人，合规框架完善。XBRL显示存在RSU和绩效股激励计划，治理结构基本齐全，但关键高管姓名、任期及继任计划均无记录。

- 支持 [ev_62a4b65123992d3d](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): Large Accelerated Filer x
- 支持 [ev_5a3518211ef09c51](https://www.sec.gov/Archives/edgar/data/943819/000094381926000047/rmd-20260630.htm) (primary-document): us-gaap:RestrictedStockUnitsRSUMember 2025-07-01 2026-06-30
- 缺口：CEO/CFO等关键高管姓名、任期及近期变动
- 缺口：董事会独立性及审计委员会构成
- 缺口：继任计划或关键人员留任风险的披露
- 缺口：任何未决法律调查或监管调查
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现SEC或DOJ对公司高管展开调查的披露
- 证伪条件：发现CEO或CFO在关键业务转型期突然离职且无继任安排

## RMTX · complete

审查记录：`state/serenity-reviews/RMTX-claudecli-5fb29c43cfbdd681813d.json`

### supply_chain_map: unknown

证据仅描述了公司产品层（REM-422 mRNA降解剂）及下游适应症（ACC、AML、MDS患者），未披露任何上游原材料供应商、合同制造机构或具体下游商业关系。供应链图谱不完整。

- 支持 [ev_9395f5891eb42bb0](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): Remix is a clinical stage biopharmaceutical company focused on small molecule approaches to reprograming RNA
- 支持 [ev_9395f5891eb42bb0](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): ACC is characterized by relentless growth, high rates of metastasis and no FDA‑approved therapies
- 缺口：上游原料药供应商或CDMO合作方名称
- 缺口：具体下游客户或商业分销协议
- 缺口：制造节点及外包/自制情况
- 缺口：引用不存在或原文无法匹配
- 证伪条件：上游供应商集中度导致原料供应瓶颈
- 证伪条件：商业合作协议列明下游分销渠道

### chokepoint_evidence: unknown

证据仅描述RNA重编程技术的新颖性及对靶点MYB的潜在作用机制，未提供任何供应集中度数据、替代障碍或替代路径的量化分析。无法认定存在Serenity方法论所要求的供应链咽喉要道节点。

- 缺口：全球mRNA靶向小分子降解剂供应商格局（竞争对手数量及市场份额）
- 缺口：替代技术（如反义寡核苷酸、RNAi）切换至相同靶点的时间成本
- 缺口：MYB抑制剂领域专利壁垒的量化分析
- 缺口：引用不存在或原文无法匹配
- 证伪条件：多家公司已有同类MYB靶向mRNA降解剂进入临床
- 证伪条件：竞争分子可在短期内替代REM-422

### customer_dependency: unknown

证据中无任何已披露的商业客户或已签署具体使用条款的合作方。XBRL标签中出现的JanssenPharmaceuticaMember和RocheAgreementMember均为XBRL字段名，不构成可引用的披露文本，不能作为客户关系的证据。

- 缺口：与Janssen或Roche合作协议的具体文本（里程碑、使用条款、合作范围）
- 缺口：任何已签署的商业供应或授权协议
- 缺口：临床试验赞助商或付款方的具体披露
- 证伪条件：合作协议文本显示仅为研究性授权而非商业依赖
- 证伪条件：合作方已终止协议或不再续签

### pure_play: partial

公司描述显示其专注于RNA重编程小分子领域，但该公司由原Passage Bio与Legacy Remix合并而成并改名，合并后原有基因治疗资产是否已完全剥离尚无明确证据，业务集中度无法由分部数据确认。

- 支持 [ev_9395f5891eb42bb0](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): Remix is a clinical stage biopharmaceutical company focused on small molecule approaches to reprograming RNA, potentially offering new treatment options to patients with devastating diseases
- 反证 [ev_108b7a91b170e2d6](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): On November 24, 2026, Passage Bio, Inc.
- 缺口：Passage Bio原有基因治疗资产是否已剥离或停止开发的明确声明
- 缺口：合并后公司的完整管线列表
- 缺口：分部收入或研发费用分配情况
- 证伪条件：合并后公司仍保留Passage Bio的基因治疗项目并分配重大资源
- 证伪条件：管线中存在与RNA重编程无关的多个独立治疗领域

### multi_node_control: unknown

证据中无任何关于公司控制多个供应链节点的信息。公司为临床阶段药企，尚无商业制造或分销资产的披露，不满足至少两个相连供应链节点的要求。

- 缺口：公司是否自有原料药生产或制剂能力
- 缺口：是否控制关键中间体合成或递送技术节点
- 缺口：与制造伙伴的垂直整合程度
- 证伪条件：公司完全依赖第三方CDMO，不控制任何制造节点
- 证伪条件：证据显示仅有单一临床候选药物，无其他节点资产

### earnings_validation: unknown

公司为临床阶段，无收入预期，零收入本身不构成失败理由。证据显示合并前完成了约1亿美元融资（7000万美元股权加3000万美元可转换票据），证明近期有资金支持运营，但证据中未披露具体现金余额、季度烧钱速率或资金可维持期限，无法确认跑道是否覆盖Phase 2完成所需里程碑。

- 支持 [ev_108b7a91b170e2d6](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): Legacy Remix issued and sold shares of its common stock and pre‑funded warrants to certain accredited investors pursuant to an amended and restated subscription agreement, dated September 2, 2026, for an aggregate purchase price of approximately $70.0 million
- 支持 [ev_9395f5891eb42bb0](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): REM‑422 has completed the Phase 1 dose escalation portion of a Phase 1/2 study
- 缺口：具体现金及现金等价物余额（截至最近报告日期）
- 缺口：季度或年度运营烧钱速率
- 缺口：管理层对资金可维持期限的明确声明
- 缺口：引用不存在或原文无法匹配
- 证伪条件：财务报表显示现金余额低于12个月烧钱额且无已披露融资安排
- 证伪条件：可转换票据触发违约条款导致现金大幅减少

### counter_thesis: unknown

证据中未对供给、需求、替代、地缘政治或估值风险进行系统性压力测试。可识别的风险包括：S-1为转售注册，大量早期股东可随时卖出，存在股价压制；公司无任何已批准产品，临床失败概率高；合并带来治理整合不确定性。但上述风险在证据中均无对应的反驳分析或缓解措施引用。

- 缺口：竞争对手管线（同靶点或同适应症）的具体对比分析
- 缺口：替代治疗方案对REM-422市场准入的影响评估
- 缺口：估值相对同类临床阶段公司的合理性分析
- 缺口：转售股票注册对股价的潜在压制影响分析
- 证伪条件：有已上市或更晚期的MYB抑制剂竞品
- 证伪条件：主要合作方已终止或缩减合作
- 证伪条件：Phase 1数据显示无法达到FDA可接受的安全性阈值

### management_governance: partial

公司于2026年11月24日完成合并，管理层结构处于整合期，S-1于合并后不足一个月（12月18日）提交。证据中无合并后董事会构成、高管任期或继任安排的具体内容，也无未解决的调查或监管处罚记录被引用。合并后领导层连续性无法由现有证据确认，故评为partial而非pass。

- 支持 [ev_108b7a91b170e2d6](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): Amended and Restated Agreement and Plan of Merger, dated September 2, 2026
- 支持 [ev_ff684dd4183440e6](https://www.sec.gov/Archives/edgar/data/1787297/000119312526501706/rmtx-20261218.htm) (primary-document): as such, have elected to comply with certain reduced public company reporting requirements
- 缺口：合并后董事会及高管团队构成
- 缺口：CEO/CSO等关键管理人员的任期及激励结构
- 缺口：是否存在合并后管理层离职或关键职位空缺的披露
- 证伪条件：关键管理人员离职或存在待决监管调查
- 证伪条件：合并条款导致Legacy Remix原管理团队全部退出新公司

## RNA · complete

审查记录：`state/serenity-reviews/RNA-claudecli-4de2708bcd53c49c9ccc.json`

### supply_chain_map: unknown

上游依赖第三方CRO/CMO进行临床前研究、临床试验和生产；公司产品为AOC平台驱动的RNA心脏精准药物（ATR 1072、ATR 1086）；下游为BMS和LLY的合作协议及遗传性心肌病患者群体。但证据中未披露具体供应商名称或原料来源，供应链图谱不完整。

- 支持 [ev_0e673462a48aa245](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): our reliance on third parties for the manufacture of our product candidates
- 支持 [ev_6d2ed96e3a051cf7](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): collaborations with BMS and LLY
- 缺口：具体CMO/CRO供应商名称
- 缺口：原材料（如寡核苷酸、抗体）的供应来源和集中度
- 缺口：生产设施地理位置
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现关键CMO/CRO终止合同或产能不足
- 证伪条件：原材料供应中断导致临床试验延迟

### chokepoint_evidence: unknown

Atrium是临床阶段药物开发公司，专注遗传性心肌病RNA疗法。证据显示该领域目前无已批准的疾病修饰疗法，但这仅表明医疗需求未被满足，不等同于供应链瓶颈或替代壁垒。无证据表明公司控制任何稀缺供应节点。

- 缺口：AOC平台相对于其他RNA递送技术的独占性或专利壁垒证据
- 缺口：心脏靶向递送技术的竞争格局和替代方案分析
- 缺口：任何供应集中度数据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：其他公司开发出类似心脏靶向RNA递送平台
- 证伪条件：通用递送技术证明在心肌组织中同样有效

### customer_dependency: unknown

证据显示与BMS和LLY存在合作协议，并有里程碑付款（BMS于2026年8月13日支付$15M里程碑款），季度合作收入$15.3M。但产品仍在临床阶段，无终端患者使用或商业化客户采纳证据。

- 支持 [ev_6d2ed96e3a051cf7](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): the $15M milestone earned from Bristol Myers Squibb announced on August 13, 2026
- 支持 [ev_8ad0653df1b0b1c5](https://data.sec.gov/api/xbrl/companyfacts/CIK0002093101.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 15,321,000 for 2026-07-01 to 2026-09-30
- 缺口：BMS和LLY合作协议的具体条款和范围
- 缺口：合作收入中BMS与LLY各自占比
- 缺口：终端患者采纳或商业化渠道证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：BMS或LLY终止合作协议
- 证伪条件：里程碑付款条件未达成导致收入断裂

### pure_play: unknown

公司管线完全聚焦于遗传性心肌病RNA精准疗法：ATR 1072（PRKAG2综合征）、ATR 1086（PLN心肌病）及两个未披露的精准心脏靶点。收入来源为相关合作协议。但无分部收入披露来量化主题敞口比例。

- 支持 [ev_bcce7f1a2240eb93](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): Our vision: To pioneer precision RNA medicines for the heart and profoundly improve the lives of people impacted by cardiac diseases
- 缺口：分部财务数据确认收入全部来自心脏RNA疗法相关活动
- 缺口：合作收入是否包含非心脏适应症的部分
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司进入与心脏RNA无关的治疗领域导致主题稀释

### multi_node_control: unknown

公司拥有AOC递送平台及基于该平台的多个候选药物，但这属于单一平台驱动的产品线，不构成对供应链中两个相连节点的控制。无证据显示公司同时控制上游原材料/制造和下游分销等相连节点。

- 缺口：公司是否自有生产设施（垂直整合证据）
- 缺口：平台技术是否控制关键上游组件的独家供应
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司完全依赖外部CMO，不控制任何供应链节点

### earnings_validation: unknown

临床准备阶段公司，合作收入部分抵消研发支出。Q3 2026实际数据：收入$15.3M，净亏损仅$4.3M，研发支出$13.8M。XBRL显示现金$44.6M（不含短期投资），演示文稿披露截至2026年6月现金+投资$264M，另有10月$50M定增。公司声称资金可支撑至2028年底，覆盖2H 2027的POC数据里程碑。但XBRL现金与演示文稿总流动性差异大，完整流动性需依赖投资余额数据。

- 支持 [ev_8ad0653df1b0b1c5](https://data.sec.gov/api/xbrl/companyfacts/CIK0002093101.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 15,321,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_8ad0653df1b0b1c5](https://data.sec.gov/api/xbrl/companyfacts/CIK0002093101.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -4,266,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_8ad0653df1b0b1c5](https://data.sec.gov/api/xbrl/companyfacts/CIK0002093101.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 44,565,000 for as of 2026-09-30
- 支持 [ev_8ad0653df1b0b1c5](https://data.sec.gov/api/xbrl/companyfacts/CIK0002093101.json) (sec-companyfacts): R&D expense (ResearchAndDevelopmentExpense): 13,796,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_6d2ed96e3a051cf7](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): proceeds from the $50M private placement financing announced on October 8, 2026
- 缺口：短期投资余额（解释XBRL现金$44.6M与演示文稿$264M+投资的差异）
- 缺口：完整资产负债表确认总流动性
- 缺口：2026年全年运营现金流预估
- 缺口：引用不存在或原文无法匹配
- 证伪条件：总流动资产（含投资）不足以支撑至2027年POC数据时间点
- 证伪条件：BMS/LLY合作收入突然终止导致现金消耗加速

### counter_thesis: unknown

已识别的反面论点包括：1）临床试验失败风险（Phase 1/2尚无数据，POC数据要到2H 2027）；2）AOC平台从Avidity分拆，技术依赖性存疑；3）PRKAG2综合征为罕见病，市场规模可能极小；4）第三方制造依赖。但证据包中缺乏具体竞争对手的心脏RNA疗法进展数据，无法充分压力测试替代风险。资金面：runway 34.6个月，financingRisk为false，短期无股权稀释压力。

- 支持 [ev_f0bdaf1f78a4ed8a](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (sec-8k): the design, capability and scalability of our AOC platform, including its ability to efficiently deliver to cardiac tissue
- 支持 [ev_bcce7f1a2240eb93](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): Atrium has made solid progress since our launch in February 2026
- 反证 [ev_0e673462a48aa245](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): the limitations of nonclinical models, which may not fully replicate human disease
- 缺口：具体竞争对手在心脏靶向基因治疗领域的管线进展
- 缺口：Avidity与Atrium分拆后的IP权利边界
- 缺口：PRKAG2综合征确切患者人数和可触达市场规模
- 缺口：地缘政治风险（如中国RNA原料供应链依赖）
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：ATR 1072 Phase 1/2临床试验出现严重安全性信号
- 证伪条件：竞争对手在PRKAG2或PLN适应症获得突破性疗法认定
- 证伪条件：Avidity收回AOC平台关键IP授权
- 证伪条件：BMS或LLY终止合作导致收入和里程碑付款消失
- 证伪条件：PRKAG2综合征患者人群过小无法支撑商业化

### management_governance: unknown

证据显示管理团队具备丰富的罕见病和RNA药物开发经验，多位高管来自Avidity（母公司）。CEO Kath Gallagher有20年以上行业经验，CMO Steve Hughes参与50+临床试验。董事会包含6名成员。但无独立董事比例、审计委员会构成、高管薪酬、内部人交易等治理细节，也无关于分拆后治理独立性的具体信息。

- 支持 [ev_86c2cc9b9a41b8eb](https://www.sec.gov/Archives/edgar/data/2093101/000119312526442601/d70523dex992.htm) (primary-document): Atrium Board Members Troy Wilson Kath Gallagher Sarah Boyce (Chair) Simona Skerjenac Carsten Boess W. Michael Flanagan, Ph.D.
- 缺口：独立董事比例和审计/薪酬委员会构成
- 缺口：高管薪酬和股权激励结构
- 缺口：与Avidity分拆后的关联交易披露
- 缺口：内部人持股和近期交易记录
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现未披露的关联交易或利益冲突
- 证伪条件：关键高管离职（特别是从Avidity带来的核心团队）
- 证伪条件：监管机构对公司治理发起调查

## RNLXY · complete

审查记录：`state/serenity-reviews/RNLXY-claudecli-1a5732dfe8728ae42efd.json`

### supply_chain_map: partial

证据仅含一份 FDA 设备授权记录，确认了产品层（KidneyIntelX.dkd，制造商 Renalytix AI, Inc.），但无任何上游原材料/供应商信息，也无下游客户或分销关系披露，供应链图谱无法绘制。

- 支持 ev_ec7a49805ac06e27 (fda-ai-device-list): Manufacturer: Renalytix AI, Inc.
- 支持 ev_ec7a49805ac06e27 (fda-ai-device-list): Device: KidneyIntelX.dkd
- 缺口：上游输入（数据来源、算法基础设施供应商）
- 缺口：下游用户（医院、诊所、支付方）的具体披露
- 缺口：供应链各节点之间的合同或采购关系
- 证伪条件：任何披露无上游供应商集中或客户锁定的文件

### chokepoint_evidence: unknown

证据仅为 FDA 设备授权记录，仅能证明产品已获监管放行，不能证明供应集中度、替代壁垒或任何卡喉节点地位。无可引用的卡喉证据。

- 缺口：全球竞争对手数量及市场份额
- 缺口：替代产品切换周期
- 缺口：客户采购排他协议或设计锁定证据
- 证伪条件：披露有多家具有同等 FDA 认证的 AI 肾脏风险评估替代产品且客户可自由切换

### customer_dependency: unknown

无任何客户名称、采购合同、使用量或收入集中度披露。FDA 授权记录明确不建立客户依赖关系，无法评级。

- 缺口：已披露的医疗系统或支付方客户名称
- 缺口：收入集中度或前五大客户占比
- 缺口：合作协议或部署数量
- 证伪条件：披露客户流失或主要合作方终止协议的具体事实

### pure_play: unknown

证据中无任何分部收入、业务线描述或营收构成数据，无法判断主题收入敞口比例或是否为纯正标的。

- 缺口：分部营收披露
- 缺口：产品线收入占比
- 缺口：非肾脏业务是否存在
- 证伪条件：披露公司从事多项与 AI 肾脏诊断无关的重大业务且该业务收入超过总收入一半

### multi_node_control: unknown

仅有单一产品的 FDA 授权记录，无法判断公司是否控制供应链中两个或两个以上相连节点。

- 缺口：公司是否同时控制生物标志物检测、数据分析算法及临床工作流集成等多个节点的证据
- 缺口：纵向整合的披露
- 证伪条件：明确披露公司依赖第三方完成所有非软件节点，自身仅控制算法单一节点

### earnings_validation: unknown

证据中无任何带日期的实际财务结果，无营收、毛利或现金消耗数据可供评估。FDA 授权记录不建立财务验证。

- 缺口：最新季度/年度损益表
- 缺口：现金及等价物余额
- 缺口：营收增长轨迹
- 证伪条件：披露现金余额低于 12 个月燃耗且无已披露融资安排

### counter_thesis: unknown

证据量不足以执行供给面、需求面、替代路径、地缘政治或估值的系统性压力测试。唯一的 FDA 记录不提供可攻击论点所需的业务细节。smallCapContext 为空，无法评估融资风险路径。

- 缺口：竞争对手产品清单（EHR 厂商内嵌肾病风险模块、其他 AI 肾脏初创公司）
- 缺口：支付方覆盖范围及报销决策
- 缺口：估值倍数与同类公司对比
- 缺口：管理层持股及内部人出售记录
- 证伪条件：命名竞争对手已取得更大医院系统合同并侵蚀 Renalytix 市场份额的具体披露
- 证伪条件：主要支付方拒绝报销 KidneyIntelX.dkd 的记录

### management_governance: unknown

证据中无任何管理层、董事会构成、薪酬结构、调查或继任计划信息，无法评级。

- 缺口：CEO/CFO 姓名及任期
- 缺口：董事会独立性披露
- 缺口：未解决的监管调查或法律诉讼信息
- 证伪条件：披露现任高管面临 SEC 调查或公司正经历无继任计划的关键人员离职

## RXRX · complete

审查记录：`state/serenity-reviews/RXRX-claude-3d5ed28192788c386c15.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 7 条原文）。供应链图谱显示上游为三方 CDMO、仪器/试剂供应商、Tempus 病理记录及多项外部许可 IP（犹他大学、俄亥俄州立、武田），产品核心为 ClinTech 平台/Phenomaps/TxFM 模型及临床候选药物 REC-4881/REC-1245，下游五家命名合作伙伴（Sanofi、Roche、Bayer、Tempus、默克医疗）均有署名协议或收入记录。2023–2025 年运营收入连续增长逾 27%、Roche 3000 万 Phenomap 里程碑（Q3 2024）及 Sanofi 1000 万里程碑（Q3 2026）与"多路并举"论点一致，但 2026 年前九个月累计运营收入同比下降 19% 与论点方向相悖；净亏损为前商业化阶段固有特征，与论点无直接关联。

- 支持 [ev_3c47e48a9db71793](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Tempus will also provide the Company with access to a certain number of de-identified pathology records with linked clinical data during the term of the TxFM License Agreement.
- 支持 [ev_6e758d848efcc35d](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Amended and Restated License Agreement between the Registrant and University of Utah Research Foundation, dated February 9, 2016.
- 支持 [ev_cc09ddc40f264e44](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Exclusive License Agreement between Ohio State Innovation Foundation and Registrant, dated December 21, 2018.
- 支持 [ev_ddba368862761a63](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): License Agreement by and between Takeda Pharmaceutical Company Limited and Registrant, dated May 1, 2020.
- 支持 [ev_d320ab521ccf2096](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): investing activities included the purchase of an intangible asset of $3.0 million from Helix.
- 支持 [ev_d03165c01d766588](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.30#^ Master Agreement between the Company and Tempus Labs, Inc dated November 3, 2023.
- 支持 [ev_3615868b8642a311](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the timing and likelihood of our ability to shift our wet-lab from a source of data generation to a model for validating data from AI-generated results and the projected impact of our ClinTech platform on our business
- 支持 [ev_35ab4a0afa205e3b](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We recognized revenue related to the acceptance fee for the completion of a Phenomap for one of our neuroscience performance obligations.
- 支持 [ev_7c81eda9c0a4bb14](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the Company granted Tempus a non-exclusive, non-sublicensable, non-transferable, worldwide license to the Company's TxFM Model solely for use within the field of oncology
- 支持 [ev_a52b0ca05b406dea](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Costs for our FAP REC-4881 and RBM39 REC-1245 programs rose by a combined $6.5 million as trials relating to these assets progressed.
- 支持 [ev_8bfeee34ecfb1d84](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Research Collaboration and Licence Option Agreement, dated June 27, 2016, by and between Sanofi S.A. and Exscientia AI Limited
- 支持 [ev_58fa039e1e225d58](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): the increase in revenue compared to the prior year was due to revenue recognized from our partnership with Sanofi.
- 支持 [ev_bf986dbb64560634](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Roche Collaboration and License Agreement, dated December 5, 2021.
- 支持 [ev_fc3b6993a0d67da2](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): partially offset by a decrease in revenue recognized from Roche, which was due to the timing of our mix of work on the performance obligations.
- 支持 [ev_778b00d694bbba7c](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Research Collaboration and Option Agreement by and between Bayer AG and the Registrant, dated August 28, 2020.
- 支持 [ev_d2ca58bf2afa9093](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Permitted uses include diagnostic applications, clinical applications, and Tempus's internal research and development.
- 支持 [ev_828d2372d848abcf](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Research Collaboration Agreement, dated September 19, 2023, by and between Merck Healthcare KGAA and Exscientia AI Limited.
- 支持 [ev_529ebd228da752c4](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.31#^ Research Collaboration and Licence Option Agreement, dated June 27, 2016, by and between Sanofi S.A. and Exscientia AI Limited
- 支持 [ev_52a9b78821b528d8](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.29#^ Roche Collaboration and License Agreement, dated December 5, 2021.
- 支持 [ev_db4da26068633c87](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.23#^ Research Collaboration and Option Agreement by and between Bayer AG and the Registrant, dated August 28, 2020.
- 支持 [ev_872b8fcfbc25db1e](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.32#^ Research Collaboration Agreement, dated September 19, 2023, by and between Merck Healthcare KGAA and Exscientia AI Limited.
- 支持 [ev_b211e8996dce3bb6](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): 10.28#^ License Agreement by and between Takeda Pharmaceutical Company Limited and Registrant, dated May 1, 2020.
- 支持 [ev_9ff4fbd79fa4b366](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the Company granted Tempus a non-exclusive, non-sublicensable, non-transferable, worldwide license to the Company's TxFM Model solely for use within the field of oncology. Permitted uses include diagnostic applications, clinical applications, and Tempus's internal research and development.

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 21 条原文）。卡脖子壁垒：Recursion 对 REC-3964 等多个候选药物持有组合物专利（company_controls），但 REC-4881/REC-2282 的在许专利预计在上市前到期（company_depends）；公司将 TxFM 模型授权给 Tempus（company_controls），同时依赖 Tempus 单一提供去标识化病理数据（company_depends）；另依赖第三方云基础设施（company_depends）；文件未点名任何具体竞争对手。自主掌控的环节：数据生成（Phenomaps 成像）、模型与软件（Recursion OS、专有 AI 基础模型）、药物设计（REC-1245 靶点与分子均由自有平台贡献）及 iPSC 细胞内部制造（inHouse:true）；销售/商业化由 Sanofi 和 Roche 负责（inHouse:false），Sanofi 合作候选药物设计为双方联合交付。

- 支持 [ev_c19f6f223bf1f85b](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We own a patent and patent applications related to the composition of matter and methods of inhibiting the toxin produced by Clostridioides difficile in the gastrointestinal tract using REC-3964
- 支持 [ev_7c81eda9c0a4bb14](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the Company granted Tempus a non-exclusive, non-sublicensable, non-transferable, worldwide license to the Company's TxFM Model solely for use within the field of oncology
- 支持 [ev_0f80a3be5b535857](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): we may choose not to file a patent in order to maintain certain trade secrets or know-how
- 支持 [ev_c41aadd70ef42c2a](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We own a patent and patent applications related to the composition of matter and methods of inhibiting the toxin produced by Clostridioides difficile in the gastrointestinal tract using REC-3964. Currently, we expect our issued patent related to REC-3964 to expire no earlier than 2042
- 支持 [ev_d2ee76ce7be4baa9](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We own patent applications related to REC-617; these patent applications relate to composition of matter and methods of treatment of multiple advanced solid tumor indications for REC-617. Upon issuance, we expect our patents resulting from these patent applications will expire no earlier than 2041
- 支持 [ev_e08079c2abd7b987](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We own patent applications related to the composition of matter and methods of treating biomarker-enriched solid tumors and lymphoma using REC-1245. Upon issuance, we expect our patents resulting from these patent applications will expire no earlier than 2043
- 支持 [ev_3c59663269bea3e6](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We own patent applications related to REC-617; these patent applications relate to composition of matter and methods of treatment of multiple advanced solid tumor indications for REC-617.
- 支持 [ev_f9af4ab25e97f4ed](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the Company granted Tempus a non-exclusive, non-sublicensable, non-transferable, worldwide license to the Company's TxFM Model solely for use within the field of oncology.
- 反证 [ev_2f3e408c0ef8594b](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): While we license composition of matter patents for REC-4881 and REC-2282, we expect these patents to expire prior to commercial launch
- 反证 [ev_847c6bc02031cf2d](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Tempus will also provide the Company with access to a certain number of de-identified pathology records with linked clinical data during the term of the TxFM License Agreement
- 反证 [ev_ad1c869ea7a419b8](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): our ability to utilize third-party open source software and cloud-based infrastructure, on which we are dependent
- 反证 [ev_315dc723771b15e3](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): While we license composition of matter patents for REC-4881 and REC-2282, we expect these patents to expire prior to commercial launch.
- 反证 [ev_cc34e7efd028ca6c](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): decrease the aggregate total of unique records of de-identified data the Company may access during the term
- 反证 [ev_3c47e48a9db71793](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Tempus will also provide the Company with access to a certain number of de-identified pathology records with linked clinical data during the term of the TxFM License Agreement.
- 反证 [ev_532d10d6264f37b8](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): decrease the aggregate total of unique records of de-identified data the Company may access during the term.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 21 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文可识别两名具名付款客户：Sanofi（$1亿预付款 + 截至2026年9月累计$4,400万可变对价）和 Roche/Genentech（$1.5亿预付款 + 两笔各$3,000万里程碑款）均已实际付款并使用公司 AI 平台，构成采用证据；无纯合作公告（无支付细节）可单独列入 partnership；主要风险为两客户高度集中（2025年两名客户、2024年一名客户贡献主要收入）及协议可被合作方单方面终止。

- 支持 [ev_200a5c7a310d2688](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The Company received a $ 100.0 million non-refundable upfront payment. In September 2026, the Company achieved a $ 10.0 million milestone for an immunology small molecule development candidate from the Company’s research collaboration. The Company has earned variable consideration related to this agreement totaling approximately $ 44.0 million.
- 支持 [ev_383e6b618a05c4fb](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The Company is leading small molecule drug design and lead optimization activities with Sanofi assuming responsibility for preclinical and clinical development, manufacturing and commercialization.
- 支持 [ev_166ba7a94d314b95](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): In January 2022, Recursion received a $ 150.0 million non-refundable upfront payment from the Company’s collaboration with Roche. In September 2024, Recursion received a $ 30.0 million milestone payment (“acceptance fee 1”), which was an acceptance fee related to the first accepted neuroscience Phenomap. In October 2025, Recursion received another $ 30.0 million milestone payment (“acceptance fee 2”), which was an acceptance fee related to the second accepted neuroscience Phenomap.
- 支持 [ev_903ebb0de5f3cad7](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Recursion is constructing, using the Company’s imaging technology and proprietary machine-learning algorithms, unique maps of the inferred relationships amongst perturbation phenotypes in a given cellular context with the goal to discover and develop therapeutic small molecule programs
- 支持 [ev_c69f857c71220dd0](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Each of the Phenomaps requested by Roche and created by Recursion may be subject to either an initiation fee, acceptance fee or both. Such fees could exceed $ 250.0 million for 16 accepted Phenomaps.

### pure_play: pass

全部业务是 AI 与自动化驱动的药物发现。

- 支持 [ev_d3851337fe1c14a4](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Our data includes cellular phenomics, captured using brightfield microscopy

### multi_node_control: pass

按 Serenity 规则：同一处原文确认公司自己控制至少两个相连环节（data、model_software、design、manufacturing）（沿用上次核实、仍在当前文件中的 21 条原文）。卡脖子壁垒：Recursion 对 REC-3964 等多个候选药物持有组合物专利（company_controls），但 REC-4881/REC-2282 的在许专利预计在上市前到期（company_depends）；公司将 TxFM 模型授权给 Tempus（company_controls），同时依赖 Tempus 单一提供去标识化病理数据（company_depends）；另依赖第三方云基础设施（company_depends）；文件未点名任何具体竞争对手。自主掌控的环节：数据生成（Phenomaps 成像）、模型与软件（Recursion OS、专有 AI 基础模型）、药物设计（REC-1245 靶点与分子均由自有平台贡献）及 iPSC 细胞内部制造（inHouse:true）；销售/商业化由 Sanofi 和 Roche 负责（inHouse:false），Sanofi 合作候选药物设计为双方联合交付。

- 支持 [ev_82a2ced2237b6d26](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Recursion is constructing, using the Company’s imaging technology and proprietary machine-learning algorithms, unique maps of the inferred relationships amongst perturbation phenotypes in a given cellular context
- 支持 [ev_d3fbd59be161a2fa](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Powered by proprietary multimodal data, purpose-built AI models, and bilingual teams fluent in both science and AI, the Recursion OS is designed to translate complex science into medicines that matter
- 支持 [ev_d557594f62f1685c](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The opportunity was identified through unbiased phenotypic screening using Recursion’s proprietary AI foundation models
- 支持 [ev_bc027e559083dcf3](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The Recursion platform contributed each of the three core elements of the program: the target, the molecule and the initial hypotheses on which patients are most likely to benefit
- 支持 [ev_42f7a658eddfdb00](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): over 1 trillion internally manufactured iPSC-derived neuronal cells
- 支持 [ev_841518003804831e](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Powered by proprietary multimodal data, purpose-built AI models, and bilingual teams fluent in both science and AI, the Recursion OS is designed to translate complex science into medicines
- 支持 [ev_55408d953cf6cce4](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): purpose-built AI models, and bilingual teams fluent in both science and AI, the Recursion OS is designed to translate complex science into medicines that matter — faster, better, and at scale
- 支持 [ev_0c3330c8d55c33af](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): REC-1245 was identified within 18 months after screening only 204 compounds using Recursion’s design platform. The same platform-derived biology pointed to tumors intrinsically primed by replication stress
- 支持 [ev_d9d3ea8817b6de34](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): over 1 trillion internally manufactured iPSC-derived neuronal cells, were rigorously jointly validated with Genentech
- 支持 [ev_c009d324852ba479](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Powered by proprietary multimodal data, purpose-built AI models, and bilingual teams fluent in both science and AI, the Recursion OS is designed to translate complex science into medicines that matter — faster, better, and at scale
- 支持 [ev_f9af4ab25e97f4ed](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the Company granted Tempus a non-exclusive, non-sublicensable, non-transferable, worldwide license to the Company's TxFM Model solely for use within the field of oncology.
- 支持 [ev_e29f1f133689f39a](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The Recursion platform contributed each of the three core elements of the program: the target, the molecule and the initial hypotheses on which patients are most likely to benefit.
- 支持 [ev_3725dcd232bb6823](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): REC-1245 was identified within 18 months after screening only 204 compounds using Recursion’s design platform.
- 支持 [ev_b0b183d569830fec](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): The candidate was delivered by the combination of Recursion’s integrated AI-enabled drug design platform and small-molecule chemistry capabilities with Sanofi’s deep expertise in drug discovery and immunology.
- 支持 [ev_1681341b01afc6c4](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the first whole-genome CRISPR knockout map, which was built by Recursion in partnership with Roche and Genentech from a subset of over 1 trillion internally manufactured iPSC-derived neuronal cells

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 1 条反向结果，记为反证）。供应链图谱显示上游为三方 CDMO、仪器/试剂供应商、Tempus 病理记录及多项外部许可 IP（犹他大学、俄亥俄州立、武田），产品核心为 ClinTech 平台/Phenomaps/TxFM 模型及临床候选药物 REC-4881/REC-1245，下游五家命名合作伙伴（Sanofi、Roche、Bayer、Tempus、默克医疗）均有署名协议或收入记录。2023–2025 年运营收入连续增长逾 27%、Roche 3000 万 Phenomap 里程碑（Q3 2024）及 Sanofi 1000 万里程碑（Q3 2026）与"多路并举"论点一致，但 2026 年前九个月累计运营收入同比下降 19% 与论点方向相悖；净亏损为前商业化阶段固有特征，与论点无直接关联。

- 支持 [ev_241b47224233c1a7](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Operating revenue $ 74,256 $ 58,488 $ 43,876 $ 15,768 27.0 % $ 14,612 33.3 %
- 支持 [ev_d293f8b085906af3](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): The consideration did not include the $30 million milestone until the map was accepted, which was during the third quarter of 2024.
- 支持 [ev_2ac7a1a89452b02f](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): the increase in revenue compared to the prior period was primarily due to our Sanofi partnership, for which the Company achieved a $10.0 million milestone for an immunology small molecule development candidate.
- 支持 [ev_063432cb068a83ff](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Tempus will pay the Company a non-refundable license fee of $ 12.0 million in two installments of
- 反证 [ev_f911148ff5db62c1](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): Operating revenue $ 18,055 $ 4,983 $ 13,072 >100% $ 31,659 $ 38,905 $ (7,246) (19) %

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。通道文件（10-K及10-Q）在供应链、支付覆盖、技术替代和地缘政治四个维度均已披露实质性反论证据；反论立场已被完整审查，但各项风险是否已得到缓解，文件中未提供充分反驳依据。

- 反证 [ev_abbdcd03bd3b6934](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): certain of our specialized equipment, as well as the API used in our drug candidates, are obtained from single-source suppliers
- 反证 [ev_0bf7304102426e70](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): We do not currently have arrangements in place for a redundant or second-source supply of any such equipment or ingredients in the event any of our current suppliers fails or is unable to meet our requirements
- 反证 [ev_9cf035401923557b](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Any interruption or delay in the supply of components, materials, specialized equipment, API, and quality-testing sources at acceptable prices and in a timely manner could impede, delay, limit, or prevent our development efforts
- 反证 [ev_2d72d1154d89b69c](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): There is significant uncertainty related to third-party payor coverage and reimbursement of newly approved products
- 反证 [ev_d565d19923e07d45](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): There may be especially significant delays in obtaining coverage and reimbursement for newly approved drugs
- 反证 [ev_fbf476bfcf801b92](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Third-party payors may limit coverage to specific drug candidates on an approved list, known as a formulary, which might not include all FDA-approved drugs for a particular indication
- 反证 [ev_8771c42b820406d6](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Our commercial opportunity could be reduced or eliminated if competing products are more effective, have fewer or less severe side effects, are more convenient, or are less expensive than products that we or our collaborators may develop
- 反证 [ev_36c5709be2ad34b9](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): If our proprietary tools and technology and other competitive advantages do not remain in place and evolve appropriately as barriers to entry in the future
- 反证 [ev_5d49bd19b228b119](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): our competitive position and the success of competing approaches that are or may become available, including with respect to our AI-enabled technologies
- 反证 [ev_1c9490e0b630e279](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): if competitors obtain FDA or other regulatory approval more rapidly than us and are able to establish a strong market position before we or our collaborators are able to enter the market
- 反证 [ev_df7f0b5fb8fb744b](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): the U.S. government continues to add additional entities in China and elsewhere to restricted party lists impacting the ability of U.S. companies to provide products, technology, and services to, and in some cases receive products, technologies, and services from, these entities
- 反证 [ev_bf4f2991961a5d01](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): China responded by imposing significant tariffs on a variety of items imported from the United States, implementing new export controls on certain commodities, and imposing trade restrictions targeting particular U.S. companies
- 反证 [ev_02c3de842f94ccc0](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm) (primary-document): Tariffs could also have a material impact on our product costs and decrease our ability to sell our products and services to existing or potential customers as well as harm our ability to compete internationally
- 反证 [ev_f5ee08106179d4e1](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): our expenses are primarily denominated in U.S. dollars, Great British pounds and Canadian dollars
- 证伪条件：REC-4881或REC-1245在注册性临床试验中未能达到主要终点，核心管线价值归零
- 证伪条件：Sanofi或其他主要合作伙伴公开宣布终止合作或不行使期权
- 证伪条件：竞争对手AI药物发现平台（如Insilico Medicine、Exscientia等）率先在相同适应症获批并占据市场地位
- 证伪条件：CMS或主要商业保险机构拒绝为RXRX首个上市产品提供充分报销覆盖
- 证伪条件：核心API单一来源供应商发生重大断供事件且无法在合理时间内替代
- 证伪条件：美国政府将RXRX所依赖的关键境外供应商列入实体清单，导致供应链中断
- 证伪条件：公司在现有现金耗尽前未能完成新一轮融资，触发持续经营疑虑

### management_governance: partial

按 Serenity 规则：继任未定，不能评为通过。CEO Najat Khan和CFO Ben Taylor均在任（2026-11-02季报签名及2026-12-07 Form 4均有确认）；无开放性调查披露；但董事长Gibson已宣布不参加连任、届满离任，代理Lead Independent Director Hershberg将暂代职能，新董事长人选尚未具名，继任未定。

- 支持 [ev_758aec7c922db4ec](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): By: /s/ Najat Khan Najat Khan Chief Executive Officer (Principal Executive Officer) By: /s/ Ben Taylor Ben Taylor Chief Financial Officer (Principal Financial and Accounting Officer)
- 支持 [ev_758aec7c922db4ec](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000145/rxrx-20260930.htm) (primary-document): By: /s/ Najat Khan Najat Khan Chief Executive Officer (Principal Executive Officer) By: /s/ Ben Taylor Ben Taylor Chief Financial Officer (Principal Financial and Accounting Officer)
- 反证 [ev_0abaa2b30bb04421](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000065/rxrx-20260430.htm) (primary-document): Dr. Gibson is not standing for re-election and his current term will expire at the Annual Meeting.
- 反证 [ev_c5d66dbf69ee3b0a](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000065/rxrx-20260430.htm) (primary-document): Upon Dr. Gibson’s departure from the Board following the Annual Meeting, Dr. Hershberg will continue as Lead Independent Director until such time that the Board appoints a new Chair.
- 反证 [ev_c5d66dbf69ee3b0a](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000065/rxrx-20260430.htm) (primary-document): Upon Dr. Gibson’s departure from the Board following the Annual Meeting, Dr. Hershberg will continue as Lead Independent Director until such time that the Board appoints a new Chair.
- 缺口：一手材料未证明 CEO、CFO 在任

## RYTM · complete

审查记录：`state/serenity-reviews/RYTM-codex-231dae5b1d67d098f8b2.json`

### supply_chain_map: unknown

包内FDA记录的制造商名称与待审发行人不一致，存在名称碰撞，不能据此建立该公司的产品或供应链关系。

- 反证 [ev_83888b5cd157381c](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K220786) (fda-ai-device-list): FDA AI-enabled medical-device authorization record. Manufacturer: Rhythm Al, Ltd. Device: STAR Apollo Mapping System. Final decision date: 12/01/2022. This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：能够把FDA制造商与发行人法律实体连接起来的原始材料
- 缺口：公司产品、上游输入和下游用户的完整关系
- 证伪条件：官方实体信息确认FDA制造商与发行人无控制或隶属关系

### chokepoint_evidence: unknown

现有材料没有市场份额、供应集中度、独家数据、认证锁定或多年替代周期证据；产品获批或财务规模不能证明瓶颈。

- 反证 [ev_83888b5cd157381c](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K220786) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：市场份额或供应商数量
- 缺口：替代所需时间与成本
- 缺口：独家数据、专利或认证锁定证据
- 证伪条件：竞争者能够在12至24个月内提供等效产品
- 证伪条件：公司没有定价权或关键投入并不稀缺

### customer_dependency: unknown

证据包没有披露具体付费客户、部署量、续约率、使用量或客户收入贡献；FDA记录只证明产品记录，不证明采用和依赖。

- 反证 [ev_83888b5cd157381c](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K220786) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：具名客户或经核验的客户数量
- 缺口：付费部署、续约和使用量
- 缺口：客户收入贡献及切换成本
- 证伪条件：客户试点未转为付费部署
- 证伪条件：续约率或实际使用量持续下降
- 证伪条件：客户采用可替代产品且切换成本很低

### pure_play: unknown

公司级财务数据或单个产品记录没有拆分目标主题收入、利润和资产贡献，不能判断业务是否为纯主题暴露。

- 缺口：目标主题收入占比
- 缺口：分部收入和利润
- 缺口：其他业务对总体结果的稀释程度
- 证伪条件：目标主题收入长期低于总收入的10%
- 证伪条件：增长主要来自与目标主题无关的业务

### multi_node_control: unknown

现有材料没有证明公司控制两个相连的供应链节点；多个产品、多个FDA记录或研发支出不等于跨节点控制。

- 缺口：至少两个相连节点的所有权或控制权
- 缺口：节点之间的经济依赖和收入传导
- 缺口：外部客户对两个节点的使用证据
- 证伪条件：关键节点实际由无关联第三方控制
- 证伪条件：所谓多个节点只是同一产品的不同版本

### earnings_validation: partial

SEC一手材料提供了带日期的实际公司级收入、利润、现金或研发数据，但没有把这些结果归因到目标主题或已识别产品，因此只能部分验证财务表现。

- 支持 [ev_05048cf23b466be1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001649904.json) (sec-companyfacts): SEC XBRL Companyfacts primary filing evidence for RHYTHM PHARMACEUTICALS, INC.. Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 92,128,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-03, accession 0001628280-26-069485. Same period a year earlier (2025-07-01 to 2025-09-30): 51,298,000, a change of +79.6%. Net income (loss) (NetIncomeLoss): -41,369,000 for 2026-07-01 to 2026-09-30; form 10-Q fi
- 缺口：目标主题或产品收入贡献
- 缺口：可比期间利润率和现金流
- 缺口：管理层对关键业务驱动因素的原始解释
- 证伪条件：连续两个报告期收入或使用量恶化
- 证伪条件：增长没有转化为毛利和经营现金流改善
- 证伪条件：现金消耗迫使公司大幅稀释融资

### counter_thesis: partial

财务原始数据允许检查盈利、现金消耗和研发强度，但证据包没有完成需求、替代、竞争、监管、地缘政治和估值的系统反方压力测试。

- 支持 [ev_05048cf23b466be1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001649904.json) (sec-companyfacts): SEC XBRL Companyfacts primary filing evidence for RHYTHM PHARMACEUTICALS, INC.. Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 92,128,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-03, accession 0001628280-26-069485. Same period a year earlier (2025-07-01 to 2025-09-30): 5
- 反证 [ev_05048cf23b466be1](https://data.sec.gov/api/xbrl/companyfacts/CIK0001649904.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -41,369,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-11-03, accession 0001628280-26-069485. Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -44,185,000 for 2026-01-01 to 2026-03-31; form 10-Q filed 2026-05-05, accession 0001628280-26-030549. Cash and equivalents (CashAndCashEquivalentsAtCarryingV
- 缺口：竞争产品和替代路径
- 缺口：客户需求下行情景
- 缺口：监管与估值压力测试
- 缺口：关键假设的量化敏感度
- 证伪条件：收入增长停滞且亏损或现金消耗扩大
- 证伪条件：替代方案显著降低客户切换成本
- 证伪条件：估值隐含增长长期高于可实现增长

### management_governance: unknown

证据包没有董事会、关键管理层连续性、内部控制、关联交易、调查或继任计划材料，不能推定治理通过。

- 缺口：董事会与管理层履历
- 缺口：内部控制与重大缺陷
- 缺口：未决调查、诉讼和继任计划
- 证伪条件：关键高管突然离任且无明确继任安排
- 证伪条件：出现重大内控缺陷、监管调查或利益冲突

## SCTX · complete

审查记录：`state/serenity-reviews/SCTX-claudecli-2cd56508809f222dbb9d.json`

### supply_chain_map: unknown

证据描述了公司产品候选管线（STX-1150/1200/1400）及下游合作方（Sanofi、Lilly），但上游输入（递送载体原材料、CRISPR酶合成、GMP制造商）无具体描述，供应链图谱不完整。

- 支持 [ev_2176632a3706175a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): a clinical-stage biotechnology company engineering purpose-built in vivo CRISPR technologies designed to extend healthy lifespan
- 缺口：上游原材料与递送系统（如LNP）供应商
- 缺口：GMP合同制造商（CDMO）关系
- 缺口：下游商业分销渠道
- 缺口：引用不存在或原文无法匹配
- 证伪条件：证明关键上游供应商为非独家或可替代的文件
- 证伪条件：主要CDMO终止协议的具体披露

### chokepoint_evidence: partial

公司声称拥有独特CRISPR酶基础和两项独立平台技术（ELXR和XE），但证据中无全球市场集中度数据、竞争CRISPR平台数量或替代障碍的量化描述，无法确认构成Serenity意义上的供应瓶颈。

- 支持 [ev_a5dde7e8a1721764](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): one of the only companies that has created two distinct, novel and therapeutically relevant CRISPR technologies derived from a unique CRISPR enzyme foundation
- 反证 [ev_03b4d73fc66f518a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): complementing or outperforming other existing therapies
- 缺口：CRISPR心血管领域竞争格局（Intellia、Beam、Verve等）的具体对比
- 缺口：公司技术平台占全球同类技术的市场份额数据
- 缺口：替代CRISPR路线的开发周期量化
- 证伪条件：竞争对手发布具有相当或更优LDL-C降低效果的CRISPR/base editing临床数据
- 证伪条件：PCSK9 siRNA疗法（inclisiran）扩大适应症覆盖相同患者群体

### customer_dependency: unknown

Sanofi战略性认购50万股并签订合作协议，Lilly也有合作，提供了合作关系证据；但合作收入从2025Q3的$20.1M暴跌至2026Q3的$1.6M（-91.9%），表明里程碑付款已基本确认、持续性收入存疑，仅凭合作公告按规则只能评为partial。

- 支持 [ev_1a884faa56411474](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): Aventis, Inc., a Sanofi company, together with Genzyme Corporation, Sanofi, has agreed to purchase 500,000 shares of our common stock in a concurrent private placement
- 反证 [ev_c3b245838d4e9a53](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853921.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 20,113,000, a change of -91.9%
- 缺口：Sanofi/Lilly合作协议的里程碑结构与剩余付款细节
- 缺口：合作方对技术是否行使选项权的披露
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Sanofi或Lilly终止合作协议的具体公告
- 证伪条件：合作方披露转向竞争平台的决策

### pure_play: pass

公司专注于心血管和代谢疾病（ASCVD）的in vivo CRISPR基因药物，三条管线（STX-1150/1200/1400）均针对ASCVD脂质靶点，无业务多元化或非相关收入段的证据，是纯正基因医学标的。

- 支持 [ev_2176632a3706175a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): a clinical-stage biotechnology company engineering purpose-built in vivo CRISPR technologies designed to extend healthy lifespan through disease prevention and durable therapeutic intervention
- 支持 [ev_03b4d73fc66f518a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): We are advancing three in vivo product candidates targeting three key lipid drivers of ASCVD
- 证伪条件：来自非CRISPR或非心血管业务的重大收入段披露

### multi_node_control: partial

证据显示公司拥有两项独立技术平台（ELXR表观遗传沉默和XE基因编辑），以及自有管线与授权合作管线，但这属于同一发现节点内的技术多样性，未见对供应链中两个独立且相连节点（如原材料+制造，或药物+递送系统）的控制证据。

- 支持 [ev_a5dde7e8a1721764](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): two distinct, novel and therapeutically relevant CRISPR technologies derived from a unique CRISPR enzyme foundation
- 支持 [ev_ef169e0d372c3ed4](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): Our wholly-owned pipeline is outlined below: Our disciplined operating model, complemented by upfront and milestone payments from our strategic collaborations and grants
- 缺口：制造/递送节点的自有控制证据
- 缺口：独立供应链节点（如原辅料+成品药）的具体整合描述
- 证伪条件：证明公司依赖单一外部CDMO且无替代能力的具体披露

### earnings_validation: pass

临床阶段公司亏损属预期内。截至2026年9月30日现金$172M，YTD经营现金流出$24.1M（9个月），年化约$32M，现金跑道超5年。下一关键里程碑（STX-1150初始数据）预期2027年上半年，现金充分覆盖，符合临床阶段评级标准。

- 支持 [ev_c3b245838d4e9a53](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853921.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 172,050,000 for as of 2026-09-30
- 支持 [ev_c3b245838d4e9a53](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853921.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -24,143,000 for 2026-01-01 to 2026-09-30 (year-to-date total as reported)
- 支持 [ev_2176632a3706175a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): We anticipate reporting initial data from this trial, including safety, tolerability, and LDL-C-lowering activity, in the first half of 2027
- 证伪条件：披露现金低于年化烧钱速率且无已确认融资安排的财务数据

### counter_thesis: unknown

证据中可识别出若干反论因素：竞争性LDL-C疗法（他汀、PCSK9抗体、siRNA）已广泛存在；合作收入同比-91.9%提示里程碑依赖；Phase 1数据要到2027年H1，临床风险未解。但证据中无系统性反论检验记录，替代路径、地缘政治和估值压力测试均缺失。

- 支持 [ev_03b4d73fc66f518a](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): Inhibition of PCSK9 is among the most effective known mechanisms to reduce LDL-C, complementing or outperforming other existing therapies
- 反证 [ev_c3b245838d4e9a53](https://data.sec.gov/api/xbrl/companyfacts/CIK0001853921.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 1,636,000 for 2026-07-01 to 2026-09-30
- 缺口：系统性竞争CRISPR平台分析（Intellia NTLA-2001、Verve HEART-2等）
- 缺口：地缘政治风险（如中国CRISPR技术出口管制或原材料限制）评估
- 缺口：估值相对同类临床阶段基因医学公司的压力测试
- 缺口：引用不存在或原文无法匹配
- 证伪条件：竞争对手发布优于NHP数据的人体LDL-C降低Phase 1结果
- 证伪条件：STX-1150 Phase 1出现严重不良事件导致临床暂停的具体披露

### management_governance: unknown

联合创始人为诺贝尔奖得主Jennifer Doudna，IPO承销商包括高盛等顶级机构，Sanofi战略入股提供一定的治理可信度背书。但证据中无管理层团队构成、薪酬结构、董事会独立性或内部人持股变化的具体信息，治理评级无法达到pass。

- 支持 [ev_634825058e96cf12](https://www.sec.gov/Archives/edgar/data/1853921/000119312526316503/d21355d424b4.htm) (primary-document): Leerink Partners Goldman Sachs & Co. LLC Guggenheim Securities Wells Fargo Securities
- 缺口：管理层团队背景与任期稳定性
- 缺口：董事会独立董事占比与委员会构成
- 缺口：内部人员持股锁定期后的出售记录
- 缺口：引用不存在或原文无法匹配
- 证伪条件：关键科学创始人离职或SEC调查的具体披露
- 证伪条件：重大关联交易或治理违规事件

## SDGR · complete

审查记录：`state/serenity-reviews/SDGR-claude-2d11e16d0505bb9f4f34.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据。供应链图谱：上游为哥伦比亚大学授权的专利与软件代码（构成物理/AI 平台核心）及无长期协议的第三方合同生产商（服务自有管线）；产品为多款计算软件（Glide、Prime、QSite 等）及在研管线（SGR-1505、SGR-3515）；下游用户为制药公司（含诺华、盖茨基金会）。财务结果与论点的对照：2025 全年软件及药物发现收入均大幅增长（总收入 +23%，药物发现服务 +118%），支持"制药客户广泛采用"论点；但 2026 年前三季度软件总收入同比下滑（$1.063 亿 vs $1.169 亿），尤以本地部署软件骤降（$3,685 万 vs $5,709 万），与论点相矛盾，整体证据方向不一致。

- 支持 [ev_61efad34dffd38bc](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): certain patents, software code, technology and improvements that it licenses from Columbia University and that are used in, and integrated into, our software solutions and computational platform
- 支持 [ev_47a211d75b01ad7a](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Columbia University granted us and our affiliates an exclusive license (subject to specified non-commercial rights retained by Columbia University, on behalf of itself and other institutions, and any rights of the United States government), under Columbia University’s rights in specified software, or the Licensed Software, and patents, or the Licensed Patents
- 支持 [ev_3c985c16ef1ffc0e](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): the electronic structure software program PS-GVB v1.0, the IMPACT software program used in the Glide ligand-protein docking program, the PrimeX protein modelling program, the QSite QM/MM program, the Combiglide automated library generation program, the Prime and PrimeX protein modelling programs, the Membrane Permeability model
- 支持 [ev_736d5c4439d4bfb7](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): The licenses that our customers purchase from us provide them the ability to perform a certain number of calculations used in the design of molecules for drug discovery or materials science.
- 支持 [ev_74d1ac6a8349eca2](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): increase in costs associated with the ongoing Phase 1 clinical trials and other development activities for SGR-1505 and SGR-3515
- 支持 [ev_f046a11a64a812cb](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We sell our solutions primarily to biopharmaceutical companies, and our sales cycles can be as long as nine t
- 支持 [ev_163a5f85de6808ad](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): the Novartis collaboration services that began in November 2024 and the progress of new and existing collaborations
- 支持 [ev_73f94e36c4f318f9](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): the agreements with the Bill & Melinda Gates Foundation entered into during the year ended December 31, 2024, aimed to accelerate the expansion of our computational software platform, and the extension of the agreement with Gates Ventures, LLC

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（自有专利、版权和商业秘密算公司自己的保护）。原文揭示的壁垒均为双向依赖：SDGR 对哥伦比亚大学持有的 Water Site 软件及专利存在授权依赖，云基础设施全部外包给第三方，并无原文证据表明客户或市场对 SDGR 存在单一依赖；公司自建的节点为自有算法平台（model_software）、市场销售（sales）及软件支持（service），云托管节点（service）依赖外部供应商，原文未涉及 data、design、manufacturing 节点，亦未点名任何竞争对手。

- 反证 [ev_8d9c36d97dd3ae16](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): The 2008 Columbia Agreement grants us a worldwide license, exclusive in the field of computational chemistry software and related services, to (a) certain software that implements the water site analysis method, or the Water Site Software; (b) all patent rights covering the Water Site Software, or the Water Site Patents
- 反证 [ev_92b7ab81f1a9dbaa](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We are restricted from distributing the Water Site Software source code without the prior written consent of Columbia University.
- 反证 [ev_457f4c97ec9619de](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): we had approximately 68 copyright registrations covering our proprietary software code, and we rely upon unpatented trade secrets and confidential know-how and continuing technological innovation to develop and maintain our competitive position.
- 反证 [ev_39ae24bbdef0dc4b](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We outsource substantially all of the infrastructure relating to our hosted software solutions to third-party hosting services.
- 反证 [ev_637dbb0caca6361d](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): The 2008 Columbia Agreement grants us a worldwide license, exclusive in the field of computational chemistry software and related services, to (a) certain software that implements the water site analysis method, or the Water Site Software; (b) all patent rights covering the Water Site Software
- 反证 [ev_78614b4c2bbf16ce](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): we had approximately 68 copyright registrations covering our proprietary software code, and we rely upon unpatented trade secrets and confidential know-how and continuing technological innovation to develop and maintain our competitive position
- 反证 [ev_c41816045e1aeef0](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): By the terms of certain open-source licenses, we could be required to release the source code of our proprietary software, and to make our proprietary software available under open-source licenses, if we combine our proprietary software with open-source software in a certain manner.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。SDGR披露了实质性客户采用证据：2025年ACV达1.985亿美元，商业客户群ACV 1.774亿美元，软件客户总留存率96%，20个活跃付费合作药物发现项目；命名合作伙伴仅有Novartis（属合作公告，不单独构成采用证明）。另有客户集中度风险（单一客户曾占应收账款68%）及合同可随时终止的条款风险。

- 支持 [ev_698a39b97d277c4e](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Our ACV was $198.5 million and $190.8 million for the years ended December 31, 2025 and 2024, respectively.
- 支持 [ev_ccc9c717fc887ccf](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Our top 20 pharma industry cohort had an ACV of $80.8 million in 2025 compared to $70.0 million in 2024, and our commercial customer cohort had an ACV of $177.4 million in 2025 compared to $165.8 million in 2024.
- 支持 [ev_79713784534d6dcf](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): For the years ended December 31, 2025 and 2024, our gross dollar retention rate for our commercial customers was 96%.
- 支持 [ev_db37bec26f051bc7](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): our net dollar retention rate for our commercial customers was 100% for the year ended December 31, 2025, compared to 113% for the year ended December 31, 2024.
- 支持 [ev_5f6562e2264812d0](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We are also party to a research collaboration and license agreement with Novartis for the discovery, research and preclinical development of small molecule compounds for targets in certain specified therapeutic areas, which also provides for joint ownership rights to certain intellectual property generated through the collaboration in certain scenarios.

### pure_play: pass

全部业务为计算驱动的药物发现。

- 支持 [ev_b7bcd6372d14612f](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): FEP+ is also able to perform these computations more rapidly than experimental assays.

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（model_software、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 4 条原文）。原文揭示的壁垒均为双向依赖：SDGR 对哥伦比亚大学持有的 Water Site 软件及专利存在授权依赖，云基础设施全部外包给第三方，并无原文证据表明客户或市场对 SDGR 存在单一依赖；公司自建的节点为自有算法平台（model_software）、市场销售（sales）及软件支持（service），云托管节点（service）依赖外部供应商，原文未涉及 data、design、manufacturing 节点，亦未点名任何竞争对手。

- 支持 [ev_916531527f2992ec](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Our Water Site Products include our WaterMap Core program, which we market and distribute as part of our physics-based computational platform.
- 支持 [ev_916531527f2992ec](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Our Water Site Products include our WaterMap Core program, which we market and distribute as part of our physics-based computational platform.
- 支持 [ev_5cfca8057e52e57d](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): we will have the perpetual right to continue to provide support to any such third parties in connection with their use of such software.
- 缺口：按 Serenity 规则：自己控制的环节（model_software、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 4 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 3 条反向结果，记为反证）。供应链图谱：上游为哥伦比亚大学授权的专利与软件代码（构成物理/AI 平台核心）及无长期协议的第三方合同生产商（服务自有管线）；产品为多款计算软件（Glide、Prime、QSite 等）及在研管线（SGR-1505、SGR-3515）；下游用户为制药公司（含诺华、盖茨基金会）。财务结果与论点的对照：2025 全年软件及药物发现收入均大幅增长（总收入 +23%，药物发现服务 +118%），支持"制药客户广泛采用"论点；但 2026 年前三季度软件总收入同比下滑（$1.063 亿 vs $1.169 亿），尤以本地部署软件骤降（$3,685 万 vs $5,709 万），与论点相矛盾，整体证据方向不一致。

- 支持 [ev_1a6130195bf0a82a](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Total revenues $ 255,869 $ 207,539 $ 48,330 23%
- 支持 [ev_bba7837c9bf8ef57](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Total software products and services 199,500 180,365 19,135 11%
- 支持 [ev_c3955695e10ad7ea](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Hosted software 45,123 35,253 9,870 28%
- 支持 [ev_0a46176299c6eff5](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Drug discovery services 54,760 25,143 29,617 118%
- 支持 [ev_c0d4f66bd9169e3e](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): Hosted software 17,239 11,585 44,469 33,585
- 反证 [ev_cc52aebc3d4dc883](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): On-premise software $ 101,448 $ 104,020 $ (2,572) (2)%
- 反证 [ev_b69c6d7f3da18cc8](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): Total software revenue $ 38,153 $ 35,928 $ 106,257 $ 116,931
- 反证 [ev_05af3cde931bf6b7](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): On-premise software $ 13,371 $ 15,928 $ 36,848 $ 57,094

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文段显示SDGR的反向论点集中在三点：（1）软件营收结构性转型导致近期收入下滑已被管理层承认；（2）客户高度集中叠加年度可终止合同，使营收可持续性脆弱；（3）AI替代竞争和地缘政治风险（中国CMO依赖、BIOSECURE法案）对药物发现业务形成双重压力。

- 反证 [ev_04836fd92c0de175](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We do not own or operate manufacturing facilities for the production of any product candidates, nor do we have plans to develop our own manufacturing operations. We rely and expect to continue to rely on third-party contract manufacturers for all of our required raw materials, drug substance, and finished drug product for the preclinical and clinical development of any development candidates we develop ourselves. We do not currently have any agreements with third-party manufacturers for the long-term supply of any of our product candidates.
- 反证 [ev_45a02da8253e1429](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): some of our manufacturers and suppliers are located in China. Trade tensions and conflicts between the United States and China have been escalated in recent years and, as such, we are exposed to the possibility of product supply disruption and increased costs and expenses in the event of changes to the laws, rules, regulations and policies of the governments of the United States or China
- 反证 [ev_f63a1884f35fc6e5](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): In December 2025, as part of the National Defense Authorization Act for FY 2026, President Trump signed into law the BIOSECURE Act, which prohibits, subject to limited exceptions, the direct or indirect use of U.S. federal government contract, grant, and loan funds for purchasing biotechnology equipment and services from certain Chinese biotechnology companies of concern
- 反证 [ev_bbb5bb85ae398946](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We outsource substantially all of the infrastructure relating to our hosted software solutions to third-party hosting services. Customers of our hosted software solutions need to be able to access our computational platform at any time, without interruption or degradation of performance
- 反证 [ev_7ef51fee9b523db3](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): On-premise software $ 13,371 $ 15,928 $ 36,848 $ 57,094 Hosted software 17,239 11,585 44,469 33,585 Software maintenance 4,570 6,826 16,110 20,400 Professional services 2,973 1,589 8,830 5,852 Total software revenue $ 38,153 $ 35,928 $ 106,257 $ 116,931
- 反证 [ev_014cc2546d580275](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): we expect revenue to decline in the near-term as the transition progresses
- 反证 [ev_ee428f00959eb534](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): our sales cycles can be as long as nine to twelve months or longer. Further, the length of time that potential customers devote to their testing and evaluation, contract negotiation, and budgeting processes varies significantly, depending on the size of the organization and the nature of their needs
- 反证 [ev_8edd40076feeed26](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): Our customers have no obligation to renew their product licenses or subscriptions for our software solutions after the license term expires, which is typically after one year, and many of our contracts may be terminated or reduced in scope either immediately or upon notice.
- 反证 [ev_ff31316740135418](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): we are facing increasing competition from companies utilizing AI and other computational approaches for drug discovery. Some of these competitors are involved in drug discovery themselves and/or with partners, and others develop software or other tools utilizing AI which can be used, directly or indirectly, in drug discovery. To the extent these other AI approaches to drug discovery prove to be successful, or more successful, than our approach, the demand for our platform could be adversely affected
- 反证 [ev_549ef7531fa0b865](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): Our software solutions face competition from competitors in the business of selling or providing simulation and modeling software to biopharmaceutical companies. These competitors include BIOVIA, a brand of Dassault Systèmes SE, or BIOVIA, Chemical Computing Group (US) Inc., Cresset Biomolecular Discovery Limited, Cadence Design Systems, Inc., Optibrium Limited, Cyrus Biotechnology, Inc., Molsoft LLC, Insilico Medicine, Inc., Iktos, XtalPi Inc., AbCellera, Inductive Bio, Inc., Chemaxon, Revvity, Inc., and Simulations Plus, Inc.
- 反证 [ev_d46f01c353b17d7e](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): obtaining broad patents in the United States covering software innovations is more challenging than before. In addition to increasing uncertainty with regard to our ability to obtain future patents, this combination of events has created uncertainty with respect to the value of patents, once obtained.
- 反证 [ev_3ba3c8cf039a248c](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): United States $ 152,963 $ 114,869 $ 161,961 APAC 26,181 25,802 24,569 EMEA 75,164 65,650 29,135 Rest of World 1,561 1,218 1,001 $ 255,869 $ 207,539 $ 216,666
- 反证 [ev_0bc36fb180d952fb](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000010/sdgr-20251231.htm) (primary-document): We have sales operations in the United States, Europe, Japan, India, and South Korea and we also have established distribution channels in other important markets, including China.
- 反证 [ev_35931d1609d25f2b](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): the U.S. and China reached a one-year agreement with an expiration of November 10, 2026, that includes the continued suspension of the heightened reciprocal tariffs on China and delayed enforcement of new U.S. export rules targeting affiliates of blacklisted firms
- 反证 [ev_bcfa5e5302fca856](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000076/sdgr-20260930.htm) (primary-document): Sustained uncertainty about, or the further escalation of, trade and political tensions between the United States and China could result in a disadvantageous research and manufacturing environment in China, particularly for U.S. based companies, including retaliatory restrictions that hinder or potentially inhibit our ability to rely on CMOs and other service providers that operate in China.
- 证伪条件：软件总营收连续两个季度同比正增长（扭转2026年前九个月同比下滑趋势）
- 证伪条件：两家头部客户（合计占Q3 2026营收35%）中任一客户不续约或大幅缩减合同规模
- 证伪条件：以AI为基础的竞争对手（如Insilico Medicine、XtalPi）在药物发现准确性基准测试中持续优于Schrödinger平台
- 证伪条件：BIOSECURE法案执行导致公司现有中国CMO合作关系中断，药物发现服务收入下滑
- 证伪条件：托管软件向订阅模式的过渡完成后，年化软件ARR未能弥补在途确认收入的缺口（即2027年及以后软件收入仍未恢复增长）
- 证伪条件：美中贸易协议到期（2026年11月10日）后双方关系重新恶化，中国分销渠道收入显著萎缩
- 证伪条件：公司宣布放弃SGR-1505或SGR-3515合作伙伴谈判，药物发现部门收入来源进一步收窄

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。2026年4月代理声明（DEF 14A）确认Ramy Farid现任总裁兼CEO、Richie Jain自2025年5月起任CFO均在职；Porges于2025年9月依协议离职，Jain在其离职前已就任，继任已明确；通道内无任何政府、监管或董事会调查披露；两份Form 4均为高管按10b5-1计划的常规交易，不涉及领导层变动。

- 支持 [ev_0d200d33df6084dc](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000026/sdgr-20260427.htm) (primary-document): Dr. Farid is not an independent director under these rules because he is our president and chief executive officer
- 支持 [ev_10b9c301db29aaa0](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000026/sdgr-20260427.htm) (primary-document): Richie Jain , age 42, has served as our executive vice president and chief financial officer and treasurer since May 2025
- 支持 [ev_5504a78b26976507](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000026/sdgr-20260427.htm) (primary-document): On September 5, 2025, we entered into the separation agreement with Dr. Porges, which confirms the terms of his separation from the company.
- 支持 [ev_65f8dc571b28d3be](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000026/sdgr-20260427.htm) (primary-document): Richie Jain , age 42, has served as our executive vice president and chief financial officer and treasurer since May 2025 and previously served as our senior vice president, strategic finance and head of corporate and business development from February 2024 to May 2025.
- 支持 [ev_717bcdb21df7d38c](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000026/sdgr-20260427.htm) (primary-document): Geoffrey Porges(6) — — — — — — —

## SGMT · complete

审查记录：`state/serenity-reviews/SGMT-claudecli-f99aab5113fe918fbb1f.json`

### supply_chain_map: unknown

证据显示SGMT依赖第三方制造商生产药物候选品，并与TAPI签订了resmetirom API许可协议，与Ascletis签订了大中华区许可协议。但缺少具体CMO名称、原料药上游供应商及其集中度信息，供应链地图不完整。

- 支持 [ev_24ba6e513c64fd5f](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): We do not own or operate manufacturing facilities for the production of clinical or commercial quantities of our drug candidates, and we lack the resources and the capabilities to do so
- 支持 [ev_2729dd6dda61019a](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): the Company entered into a license agreement that became effective in February 2019 with Ascletis BioScience Co. Ltd. (Ascletis), a subsidiary of Ascletis Pharma Inc.
- 缺口：具体CMO（合同生产商）名称
- 缺口：denifanstat原料药上游供应商及其地理分布
- 缺口：供应商集中度和替代供应商信息
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现SGMT已建立自有生产设施
- 证伪条件：发现CMO供应商已公开披露且高度分散

### chokepoint_evidence: unknown

SGMT是一家临床阶段生物技术公司，其核心资产denifanstat是一种FASN抑制剂，具有差异化作用机制，但没有证据表明其在供应链中占据瓶颈位置。新颖的MOA不等于供应集中或替代壁垒。专利不确定性也被广泛披露。无法确认chokepoint地位。

- 支持 [ev_a0009e44cf99d57a](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (sec-8k): Our lead molecule, denifanstat, is a novel fatty acid synthase (FASN) inhibitor with a differentiated Unique MOA: FASN Inhibition method of action with the potential to target multiple underserved diseases
- 缺口：FASN抑制剂领域竞争对手数量及市场集中度数据
- 缺口：denifanstat相对于其他MOA的不可替代性证据
- 缺口：供应链节点具体集中度指标
- 证伪条件：发现其他FASN抑制剂已进入后期临床试验
- 证伪条件：发现现有痤疮/MASH治疗完全覆盖denifanstat的目标患者群

### customer_dependency: unknown

Ascletis作为大中华区许可合作伙伴已在中国完成Phase 3试验且NDA已被NMPA受理，构成实质性合作关系。但SGMT尚无商业产品，美国市场尚无终端客户或处方采用数据。TAPI仅为API许可方，非下游客户。

- 支持 [ev_5fb3a3295dc637a1](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Ascletis announced that the denifanstat NDA for the treatment of moderate to severe acne was accepted by the China NMPA in December 2025
- 缺口：美国市场商业客户或处方采用数据
- 缺口：Ascletis的里程碑付款实际收到情况
- 缺口：任何已确认的分销或商业化合作伙伴
- 缺口：引用不存在或原文无法匹配
- 证伪条件：Ascletis NDA被NMPA拒绝
- 证伪条件：Ascletis终止许可协议

### pure_play: pass

SGMT所有管线均围绕FASN抑制这一核心机制：denifanstat用于痤疮和MASH，TVB-3567用于痤疮和肿瘤，外加denifanstat/resmetirom组合。公司不经营其他非相关业务，属于纯正的FASN抑制剂主题敞口。

- 支持 [ev_5fb3a3295dc637a1](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Our follow-on FASN inhibitor, TVB 3567, received Investigational New Drug (IND) clearance in March 2025
- 支持 [ev_47d18de6ac8bdaaa](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Identifying FASN-dependent tumor types for Oncology Solid tumors potential FASN inhibitor development
- 支持 [ev_a0009e44cf99d57a](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (sec-8k): denifanstat, is a novel fatty acid synthase (FASN) inhibitor with a differentiated Unique MOA: FASN Inhibition method of action with the potential to target multiple underserved diseases
- 证伪条件：公司收购或开发非FASN抑制机制的资产
- 证伪条件：非FASN相关收入占比超过50%

### multi_node_control: unknown

SGMT不拥有生产设施，依赖第三方CMO，也不控制上游原料药供应（resmetirom API通过TAPI许可获得）。公司仅控制IP/临床开发节点，不控制制造或分销等连接的供应链节点。无多节点控制证据。

- 反证 [ev_24ba6e513c64fd5f](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): we currently rely, and expect to rely for the foreseeable future, on third-party manufacturers to supply our drug candidates
- 缺口：自有生产或分销能力的证据
- 缺口：对上游供应链节点的控制证据
- 证伪条件：SGMT建立自有生产设施
- 证伪条件：SGMT垂直整合API生产

### earnings_validation: partial

SGMT为preparation阶段Phase 3公司，亏损属预期。公司披露截至2026年6月30日现金为2.576亿美元，包括2026年4月完成的1.75亿美元融资，预计资金可支持运营至2028年及Phase 3读数。XBRL数据较旧（2023年9月）。现金充裕、跑道超过12个月（smallCapContext显示约67个月），满足preparation阶段要求，但2028年的资金预测属于前瞻性声明，非已验证的实际财务结果。

- 支持 [ev_5fb3a3295dc637a1](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): $257.6M cash on hand as of 6/30/2026*, including proceeds from the $175M underwritten offering of Series A Common Stock completed in April 2026, and expected to fund current operations through 2028
- 支持 [ev_f44ac1b8b8ab7f9a](https://data.sec.gov/api/xbrl/companyfacts/CIK0001400118.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 101,842,000 for as of 2023-09-30; form 10-Q filed 2023-11-13
- 缺口：2026年Q3季度10-Q中的最新现金和烧钱率数据
- 缺口：具体的Phase 3试验预算披露
- 证伪条件：最新财报显示现金低于12个月烧钱率
- 证伪条件：意外的大额支出导致跑道大幅缩短

### counter_thesis: unknown

反面论点需考虑：1）临床失败风险——美国Phase 3尚在招募中，结果未知；2）竞争风险——痤疮市场已有异维A酸、抗生素、克拉斯特龙等成熟治疗手段；3）专利不确定性——核心专利2032年到期；4）无商业收入，完全依赖临床成功。正面因素包括中国Phase 3已达所有终点且NDA已受理，以及充足现金（约67个月跑道，financingRisk为false）。但缺乏对估值、替代MOA管线、地缘政治风险的深入分析。

- 支持 [ev_8fea2dcabaf45dda](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Denifanstat Met All Primary and Secondary Endpoints in Acne Phase 3 Clinical Trial (ASC40-303)
- 支持 [ev_5fb3a3295dc637a1](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Composition of matter patent expected to expire in 2032; potential PTE to 2037
- 支持 [ev_ab49126c7071d82a](https://clinicaltrials.gov/study/NCT07863193) (clinicaltrials-gov): Phase 3 Study of Denifanstat in Participants With Moderate to Severe Acne (AURORA). Highest listed phase: Phase 3. Overall status: RECRUITING
- 反证 [ev_81e44bbc5892bee4](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): The patent position of biotechnology and pharmaceutical companies generally is highly uncertain. No consistent policy regarding the breadth of claims allowed in biotechnology and pharmaceutical patents has emerged to date
- 缺口：具体竞争对手FASN抑制剂管线分析
- 缺口：估值与同类biotech公司的对比
- 缺口：美国FDA审批路径的具体风险评估
- 缺口：中国市场地缘政治风险分析
- 缺口：引用不存在或原文无法匹配
- 证伪条件：美国AURORA Phase 3试验未达主要终点
- 证伪条件：FDA要求额外临床试验或拒绝批准
- 证伪条件：竞争对手推出更有效的FASN抑制剂或类似MOA药物
- 证伪条件：Ascletis中国NDA被NMPA拒绝
- 证伪条件：核心专利被无效化

### management_governance: unknown

公司披露了完整的高管团队，每位成员均有20年以上相关经验。CEO Dave Happel、CFO Thierry Chauche、CMO Andreas Grauer等均已命名。内部控制截至2025年12月31日被评估为有效。公司设有分级董事会和反收购条款。但作为EGC（新兴成长型公司），无独立审计师对内控的鉴证报告。缺少具体董事会成员独立性、高管任期和薪酬结构等详细治理信息。

- 支持 [ev_ae20db26f8dac56b](https://www.sec.gov/Archives/edgar/data/1400118/000119312526408224/d96035dex991.htm) (primary-document): Dave Happel President & CEO Elizabeth Rozek Chief Legal & Administrative Officer >20 years of experience in executive leadership in biotech >20 years of legal experience including executive leadership
- 支持 [ev_55b49a9062fadcf8](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): our Chief Executive Officer and our Chief Financial Officer have concluded that as of December 31, 2025 our disclosure controls and procedures were effective to provide reasonable assurance
- 支持 [ev_e4342939c8688417](https://www.sec.gov/Archives/edgar/data/1400118/000110465926026140/sgmt-20251231x10k.htm) (primary-document): division of our board of directors into three classes, serving staggered terms of three years each
- 缺口：董事会成员独立性比例
- 缺口：高管具体任期和离职风险
- 缺口：薪酬结构与激励对齐情况
- 缺口：任何未决调查或诉讼详情
- 缺口：引用不存在或原文无法匹配
- 证伪条件：高管突然离职或继任危机
- 证伪条件：内部控制重大缺陷被发现
- 证伪条件：监管调查或股东诉讼

## SOPH · complete

审查记录：`state/serenity-reviews/SOPH-claude-feded2b3a26c2c9f7202.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 7 条原文）。供应链地图：上游为微软 Azure（云基础设施）、IDT/Qiagen/NEB 等耗材硬件供应商及分布七国的七家测序实验室；产品核心为 SOPHiA DDM Platform（含 Alamut 软件套件）及四个生物制药品牌应用；下游覆盖医院、参考实验室、制药/生物技术/CRO 客户和一家大型分销商，第三方支付方（CMS、商业保险）为潜在付款人。对照论文论点，2025 年收入 7730 万美元（+19%）、分析量 +11%、核心客户数 528（+12%）、NDR 115%，均与"平台被分布式医疗网络广泛采用并持续增长"一致；但 2025 年生物制药收入小幅下降 70 万美元，与论文中"支持生物制药项目"的增长预期方向相反。

- 支持 [ev_12eb01dd1d6550f5](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our platform production environment currently runs on Microsoft Azure. As our platform architecture is vendor-agnostic, we could readily deploy our solutions onto any cloud infrastructure
- 支持 [ev_b0abe248d8c47005](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we work with Integrated DNA Technologies (“IDT”), Qiagen, New England Biolabs (“NEB”), Watchmaker Genomics, Inc. and others for consumables and hardware equipment
- 支持 [ev_cdcf1166dfa7bf7e](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our platform production environment currently runs on Microsoft Azure.
- 支持 [ev_4831004313925b5f](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we collaborated with seven laboratories across seven countries to provide this service
- 支持 [ev_556a032ac13acd58](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): our SOPHiA DDM Platform genomic applications and our customers’ own proprietary data through our AI/ML-powered multimodal analytics capabilities
- 支持 [ev_36617074d50c14d1](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we offer four branded applications: SOPHiA Insights, SOPHiA Trial Match, SOPHiA Awareness and SOPHiA CDx, to address the needs of our biopharmaceutical and biotechnology customers, including diagnostic assay development, clinical trial matching and application, drug and therapeutic design optimization, and diagnostic assay deployment
- 支持 [ev_d8405732c2b84740](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We also derive revenue from the sale of licenses for our Alamut suite of genomics mutations interpretation software.
- 支持 [ev_bda7de374235874c](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): SOPHiA DDM Platform genomic applications and our customers’ own proprietary data through our AI/ML-powered multimodal analytics capabilities
- 支持 [ev_1d7fcd6e56ffba1e](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): SOPHiA Insights, SOPHiA Trial Match, SOPHiA Awareness and SOPHiA CDx, to address the needs of our biopharmaceutical and biotechnology customers, including diagnostic assay development, clinical trial matching and application, drug and therapeutic design optimization, and diagnostic assay deployment
- 支持 [ev_5c348884d859a65b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): our Alamut suite of genomics mutations interpretation software
- 支持 [ev_aec9b0b791c82e93](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our clinical customers include academic and non-academic hospitals (including comprehensive cancer centers and children’s hospitals), and reference and specialty laboratories.
- 支持 [ev_4f973bb2ee069a63](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we currently serve three types of customers: pharmaceutical companies, biotechnology companies, and CROs
- 支持 [ev_b59e0f3e39633c71](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): health maintenance organizations, managed care organizations, pharmacy benefit managers, federal and state government health administration authorities, private health coverage insurers and other third-party payors provide coverage for and establish adequate reimbursement levels for such solutions, applications, products, and services
- 支持 [ev_e90b6020f55c6c5d](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): clinical customers include academic and non-academic hospitals (including comprehensive cancer centers and children’s hospitals), and reference and specialty laboratories
- 支持 [ev_974b7b8aae2204c6](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Sales of our SOPHiA DDM Platform and related solutions, applications, products, and services, if approved for IVD use in the United States, may depend substantially on the extent to which health maintenance organizations, managed care organizations, pharmacy benefit managers, federal and state government health administration authorities, private health coverage insurers and other third-party payors provide coverage

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 18 条原文）。卡脖子证据：SOPH 自有 10 项美国专利及商业秘密/know-how 形成替代壁垒（company_controls），外部授权专利构成对许可方的依赖（company_depends），平台生成的 Insights 被声明为 SOPH "唯一且独有的财产"；文中未点名任何竞争者。自控节点：SOPH 自建 SOPHiA DDM 软件平台（model_software，inHouse=true）并以干实验室模式提供算法分析服务（service，inHouse=true）；原始临床数据由医疗机构产生（inHouse=false），捆绑模式下使用第三方仪器（manufacturing，inHouse=false），整合接入模式下测序由合作方完成（service，inHouse=false）。

- 支持 [ev_73e004f02558481e](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we solely owned 10 issued U.S. patents, 21 pending U.S. patent applications, 67 issued patents in foreign jurisdictions and approximately 42 pending patent applications in foreign jurisdictions
- 支持 [ev_93e5a9a9b1979dfd](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We also rely on trade secrets, including know-how, unpatented technology and other proprietary information, to strengthen our competitive position.
- 支持 [ev_18a57d63c4ce6ec2](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Insights are generated using our proprietary algorithms in the context of our SOPHiA DDM Platform and constitute our know-how and trade secrets.
- 支持 [ev_20ea13f0fedaad8b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we may produce aggregate anonymized statistical data from the results of all analyses performed using our proprietary algorithms (“Insights”), which are our sole and exclusive property.
- 支持 [ev_7aba6a5760c3c881](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we may produce aggregate anonymized statistical data from the results of all analyses performed using our proprietary algorithms (“Insights”), which are our sole and exclusive property
- 支持 [ev_f2a4b5da081fe3f2](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): certain technologies that are not amenable to, or that we do not presently consider appropriate for, patent protection, such as our analysis techniques and analysis generated using our proprietary algorithms in the context of our SOPHiA DDM Platform, are better kept as trade secrets in order to protect and maintain our competitive position and aspects of our business and prevent competitors from reverse-engineering or copying our technologies.
- 反证 [ev_669271fc33c15ab0](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): If our licensors fail to obtain and maintain a patent or other protection for the proprietary intellectual property we license from such licensor, we could lose our rights to such intellectual property or the exclusivity of such rights
- 反证 [ev_d892ee681fefefc3](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our existing license agreements impose, and we expect that future license agreements will impose, various development, commercialization, royalty, diligence, patent prosecution and enforcement, and other obligations on us. If we breach any of these obligations, we may be required to pay damages and the licensor may have the right to terminate the license
- 反证 [ev_364e1c4ecc793a99](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): By bundling our algorithmic capabilities with specific high-performance instruments and consumables from third parties, we can further increase the accuracy of our genomics solutions
- 反证 [ev_0fe78795d0a09318](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): If our licensors fail to obtain and maintain a patent or other protection for the proprietary intellectual property we license from such licensor, we could lose our rights to such intellectual property or the exclusivity of such rights, and our competitors could market competing technology using such intellectual property
- 反证 [ev_3be96c5a5cff2472](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our licensors may not successfully prosecute the patent applications licensed to us, by failing to draft or prosecute the patents and patent applications licensed to us in compliance with applicable laws and regulations, which may affect the validity and enforceability of such patents or any patents that may issue from such applications.
- 反证 [ev_3592e4fd94e20f54](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): If our licensors fail to obtain and maintain a patent or other protection for the proprietary intellectual property we license from such licensor, we could lose our rights to such intellectual property or the exclusivity of such rights, and our competitors could market competing technology using such intellectual property. In that event, we may be required to expend significant time and resources to develop or license replacement technology.
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 18 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了明确的使用数据：2025 财年 Core Genomics 客户 528 家、分析量 391,698 次、净美元留存率 115%；生物制药客户 4 家；单一最大分销商贡献收入约 870 万美元；递延合同收入 570 万美元已于 2025 年确认。无单独的合作公告段落（所有提及的合作均附带服务或收入描述）。存在单一分销商集中和生物制药客户基数极小的风险。

- 支持 [ev_201c89314bb9114b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We served four biopharma customers accross multiple programs during the fiscal year ended December 31, 2025.
- 支持 [ev_cafc9fa8448e00a7](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Analysis volume increased to 391,698 in the year ended December 31, 2025 from 352,628 in the year ended December 31, 2024.
- 支持 [ev_e083a50e5bd11226](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Core Genomics Customers 528 472
- 支持 [ev_749f3cf370d6d90a](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Net dollar retention increased to 115% as of December 31, 2025 from 104% as of December 31, 2024.
- 支持 [ev_93e9822769afd1cf](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we generated $8.7 million and $8.2 million, respectively, of revenue from one of our largest distributors.
- 支持 [ev_086216491d6cb95f](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Deferred contract revenue brought forward as of January 1, 2025 and 2024 amounts to $ 5.7 million and $ 9.5 million, respectively.

### pure_play: pass

全部业务为临床基因组数据分析平台。

- 支持 [ev_e4677ecd16db9297](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): NGS test kits, sequencers and sample materials from different manufacturers

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（data、model_software、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 18 条原文）。卡脖子证据：SOPH 自有 10 项美国专利及商业秘密/know-how 形成替代壁垒（company_controls），外部授权专利构成对许可方的依赖（company_depends），平台生成的 Insights 被声明为 SOPH "唯一且独有的财产"；文中未点名任何竞争者。自控节点：SOPH 自建 SOPHiA DDM 软件平台（model_software，inHouse=true）并以干实验室模式提供算法分析服务（service，inHouse=true）；原始临床数据由医疗机构产生（inHouse=false），捆绑模式下使用第三方仪器（manufacturing，inHouse=false），整合接入模式下测序由合作方完成（service，inHouse=false）。

- 支持 [ev_028dfa1fc24a3828](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our SOPHiA DDM Platform is a global, cloud-native software platform that we began building in 2011. It is powered by our SOPHiA AI that standardizes, computes and analyzes digital health data
- 支持 [ev_2ae2547ba14ee9c1](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we are currently offering a dry lab access model, in which we provide the algorithmic analytics solutions while leaving the data generation at the discretion of our customers.
- 支持 [ev_786cb5d8c478a24d](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we process thousands of genetic profiles for our customers around the world. As a result, and in accordance with applicable data protection laws and regulations, we may produce aggregate anonymized statistical data from the results of all analyses performed using our proprietary algorithms
- 支持 [ev_c4cd64e0dd6e7737](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our SOPHiA DDM Platform is a global, cloud-native software platform that we began building in 2011. It is powered by our SOPHiA AI that standardizes, computes and analyzes digital health data, generating insights from complex multimodal data sets
- 支持 [ev_664273d871149f18](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): The bundle access model enables us to support our customers end-to-end across the data generation, analytics and reporting steps
- 支持 [ev_583ab736cb415c05](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We are a cloud-native software technology company in the healthcare space dedicated to establishing the practice of data-driven medicine as the standard of care and for life sciences research. We purposefully built a cloud-native software platform capable of analyzing data and generating insights from complex multimodal data sets and different diagnostic modalities.
- 支持 [ev_18a57d63c4ce6ec2](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Insights are generated using our proprietary algorithms in the context of our SOPHiA DDM Platform and constitute our know-how and trade secrets.
- 缺口：按 Serenity 规则：自己控制的环节（data、model_software、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 18 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点（另有 1 条反向结果，记为反证）。供应链地图：上游为微软 Azure（云基础设施）、IDT/Qiagen/NEB 等耗材硬件供应商及分布七国的七家测序实验室；产品核心为 SOPHiA DDM Platform（含 Alamut 软件套件）及四个生物制药品牌应用；下游覆盖医院、参考实验室、制药/生物技术/CRO 客户和一家大型分销商，第三方支付方（CMS、商业保险）为潜在付款人。对照论文论点，2025 年收入 7730 万美元（+19%）、分析量 +11%、核心客户数 528（+12%）、NDR 115%，均与"平台被分布式医疗网络广泛采用并持续增长"一致；但 2025 年生物制药收入小幅下降 70 万美元，与论文中"支持生物制药项目"的增长预期方向相反。

- 支持 [ev_aa5e8fe59d726d9b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Revenue was $77.3 million for the year ended December 31, 2025, compared to $65.2 million for the year ended December 31, 2024. This increase was primarily attributable to an increase in SOPHiA DDM Platform revenue
- 支持 [ev_f52d1b7aa075b602](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): SOPHiA DDM Platform revenue was $74.9 million for the year ended December 31, 2025 compared to $63.5 million for the year ended December 31, 2024.
- 支持 [ev_6391d3cb0136fc34](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Analysis volume increased to 391,698 in the year ended December 31, 2025 from 352,628 in the year ended December 31, 2024. We observed an increase in chargeable analysis volume of 11% for the year ended December 31, 2025
- 支持 [ev_15f9c13646674e41](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Core Genomics Customers increased to 528 as of December 31, 2025 from 472 as of December 31, 2024. The increase is primarily attributable to our continued customer acquisition momentum
- 支持 [ev_2af8df4d5f9a5c7b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Net dollar retention increased to 115% as of December 31, 2025 from 104% as of December 31, 2024. The year-over-year increase in revenue growth momentum is attributable to growth across our existing customer base as well as higher average selling prices
- 支持 [ev_201c89314bb9114b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We served four biopharma customers accross multiple programs during the fiscal year ended December 31, 2025.
- 支持 [ev_c8d68e0a0d841b29](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Total revenue $ 77,271 $ 65,173 $ 62,371
- 支持 [ev_a8fea2a25dd582c5](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): EMEA $ 55,576 $ 46,929 $ 43,958
- 反证 [ev_ffa453e11a4b7078](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): partially offset by a slight decrease in biopharma revenue of $0.7 million

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件证据表明SOPH的反论已被逐维检验：供应端对Azure存在实质依赖且切换成本高，需求端短期合同结构与报销不确定性削弱营收能见度，替代威胁来自资源雄厚的大型企业，地缘政治层面瑞士→美国关税峰值曾达39%并直接冲击毛利率；上述风险已被识别但尚未消除。

- 反证 [ev_c7da2e0dc2fedb5d](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we currently use Microsoft Corporation (“Microsoft”) and Microsoft Azure Services for a substantial portion of our computing, storage, data processing, networking and other services
- 反证 [ev_8398d22dd0f0f23f](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Any transition to new cloud providers would be difficult to implement and would cause us to incur significant delays and expense.
- 反证 [ev_354f1607c69c35be](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We rely, and expect that we will continue to rely, on third parties for the manufacturing and supply of our products offered with our SOPHiA DDM Platform
- 反证 [ev_92ce9d3428415a2c](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): third-party manufacturers may fail to deliver the required commercial quantities of materials on a timely basis and at commercially reasonable prices, and we may be unable to find one or more replacement manufacturers capable of production at a substantially equivalent cost in substantially equivalent volumes and quality on a timely basis
- 反证 [ev_12eb01dd1d6550f5](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Our platform production environment currently runs on Microsoft Azure. As our platform architecture is vendor-agnostic, we could readily deploy our solutions onto any cloud infrastructure
- 反证 [ev_c1d5b89055863b80](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): The majority of the platform revenue is derived from contracts with an original expected length of one year or less.
- 反证 [ev_cb21c1ca4493821b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Revenues from one customer, a distributor for the Company, represented approximately $ 8.7 million and $ 8.2 million of the Company’s total revenues for the fiscal years ended December 31, 2025 and 2024, respectively.
- 反证 [ev_7d5f6d8ba8644d55](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): It is difficult to predict what CMS, state Medicaid programs, and other third-party payors will decide with respect to coverage and reimbursement for novel platforms, applications, products, and services such as ours.
- 反证 [ev_436635fdba34814b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We expect to experience pricing pressures in connection with the sale of any products that we develop due to the trend toward managed healthcare, the increasing influence of health maintenance organizations
- 反证 [ev_d9edf812fa925018](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): We also face competition from companies that have developed software analytics platforms for genomics data, such as Agilent, Fabric Genomics, Illumina, Qiagen Digital Insights, Velsera Inc., Congenica Ltd and Thermo Fisher.
- 反证 [ev_e3e1da4907481437](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): our competitors are likely to develop technology, platforms, applications, products, and services that offer features and functionality similar to ours. Improvements in existing competitive technology, platforms, applications, products, and services or the introduction of new competitive technology, platforms, applications, products, and services may make it more difficult for us to compete for sales, particularly if competitors demonstrate better accuracy, reliability, convenience or effectiveness or price their platforms, applications, products, and services less expensively.
- 反证 [ev_9ad315cc2882d7b8](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): under our license agreements with Normandie Valorisation, Normandie Valorisation controls the prosecution, maintenance and defense of the patents licensed to us pursuant to the agreements.
- 反证 [ev_ac26c8aadccac17b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): loss of competitive advantage if competitors offer superior or more current solutions
- 反证 [ev_7d39ca325f485598](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): An initial 31% tariff was announced on goods imported into the U.S. from Switzerland, where our headquarters are located, which was subsequently increased to 39% by Executive Order on July 31, 2025. On December 10, 2025 Switzerland announced an agreement with the U.S. to reduce the tariffs to 15% retroactive to November 14, 2025.
- 反证 [ev_268bbfbccd2967ea](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): our sale of bundles to the United States are currently subject to additional costs due to the tariffs, leading to increases in our cost of revenue and decreases in our gross margin if we are unable to fully offset such costs by increasing our prices.
- 反证 [ev_34e5b28bc7cacdbd](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): the majority of our bundles assembled at and shipped from our headquarters in Rolle, Switzerland. While the majority of our revenues are generated from the EMEA region and are not directly impacted by these tariffs
- 反证 [ev_6811ae9c6df0500b](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): we are currently defending against patent infringement claims brought by Guardant Health in multiple jurisdictions
- 证伪条件：美国关税恢复至高于15%的水平，导致美国业务（约占总收入17%）毛利率出现可量化的显著下滑
- 证伪条件：Guardant Health专利诉讼在任一司法管辖区胜诉，法院发出禁令迫使公司停售或实质性修改相关产品
- 证伪条件：EMEA地区平台合同年度续约率下降，收入增长停滞或出现绝对值下滑
- 证伪条件：主要分销商客户（单一客户收入约870万美元，占总收入约11%）流失或大幅削减采购
- 证伪条件：重要竞争对手（如Roche、Illumina）推出精度经同行评审验证更高、价格更低的竞争平台并可量化地抢占市场份额
- 证伪条件：CMS或欧洲主要国家医保机构正式拒绝或限制对SOPHiA DDM Platform的覆盖报销
- 证伪条件：微软Azure发生重大服务中断或终止与公司的合同，导致平台大规模、长时间宕机

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。三份 Form 4（2026-12-21/22）及 Q3 季报均确认 Ross Muken 为现任 CEO、George Cardoza 为现任 CFO；1 月宣布、7 月生效的 CEO 过渡（Camblong → Muken）已完成且继任人明确，无未定继任；摘录未披露任何未结调查。

- 支持 [ev_6906868a7d5f9cac](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000391/xslF345X06/wk-form4_1797962909.xml) (primary-document): Chief Executive Officer
- 支持 [ev_be7b6e3566a0664a](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex993q32026.htm) (primary-document): said Ross Muken, Chief Executive Officer of SOPHiA GENETICS
- 支持 [ev_eb5d9ea0c92378d3](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000392/xslF345X06/wk-form4_1797962914.xml) (primary-document): Chief Financial Officer
- 支持 [ev_37e44de940fc1a2a](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): George Cardoza Chief Financial Officer 64
- 支持 [ev_0dca9e8ecc5ed3d1](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000350/sophiageneticssaex991q32026.htm) (primary-document): As announced in January 2026, the Company’s President was promoted to CEO in July 2026 and, from that date, assumed the role of CODM.
- 支持 [ev_6b2a6f47e6be5f39](https://www.sec.gov/Archives/edgar/data/1840706/000162828026052125/sophiageneticssaex993q22026.htm) (primary-document): As I step into the role of CEO, my focus will be on converting our world-class AI platform
- 支持 [ev_958f6b320d7dc73c](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm) (primary-document): Jurgi Camblong Chief Executive Officer and Director 47 Ross Muken President 46 George Cardoza Chief Financial Officer 64

## TECX · complete

审查记录：`state/serenity-reviews/TECX-claudecli-9dcec462cf9e76939ca3.json`

### supply_chain_map: unknown

上游依赖关系有具体披露：公司依赖CDMO（尤其是WuXi Biologics作为TX45唯一供应商）进行药物生产，依赖Harvard提供专利许可技术。下游用户为HHT和PH-HFpEF患者群体。但公司处于临床阶段，无商业化产品，下游商业关系尚未建立。

- 支持 [ev_143969005c4b4601](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (primary-document): HHT is a rare, inherited vascular disorder affecting an estimated 75,000 people in the United States. HHT is the second most common inherited bleeding disorder and a disease for which there are currently no approved therapies
- 缺口：具体原材料供应商名称（除WuXi外）
- 缺口：TX2100的CDMO供应商身份
- 缺口：下游商业分销渠道规划
- 缺口：引用不存在或原文无法匹配
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现公司已建立多元化CDMO供应网络
- 证伪条件：发现下游商业合作伙伴或分销协议

### chokepoint_evidence: unknown

Tectonic是临床阶段生物技术公司，专注于GPCR靶向生物制剂。虽拥有专有GEODe™平台和专利组合，但证据中无供应集中度或替代壁垒的具体数据。公司本身不控制任何物理供应链瓶颈节点，其差异化来自知识产权而非供应稀缺性。

- 支持 [ev_c9f25700f0deb07d](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): Our patent portfolio includes three patent families relating to Fc-relaxin fusion protein compositions (including TX45) and methods of use thereof, consisting of two granted U.S. patents, three pending U.S. non-provisional applications, and approximately 40 pending foreign applications
- 支持 [ev_c7e7005f4a461142](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): engineering strategies that stabilize pharmacologically relevant receptor conformations, increase cell surface expression, and enable large-scale purification and formulation in the correct conformation for naïve antibody selection
- 缺口：GPCR生物制剂领域竞争格局数据
- 缺口：GEODe™平台相对竞争对手的具体技术壁垒量化
- 缺口：供应集中度或替代时间的证据
- 证伪条件：发现其他公司拥有类似GPCR工程平台且已进入临床
- 证伪条件：HHT领域出现竞争性在研疗法

### customer_dependency: unknown

公司处于临床阶段，无商业化产品，无任何客户收入或产品采用数据。Harvard许可协议和CDMO关系属于上游供应商关系而非下游客户关系。FDA Fast Track认定表明监管路径支持，但不等同于客户采用。

- 缺口：任何商业客户或合作伙伴的产品采用证据
- 缺口：与医疗机构或支付方的商业安排
- 缺口：任何预购或商业合作协议
- 证伪条件：发现已签署商业分销或合作协议
- 证伪条件：发现大型药企合作开发协议

### pure_play: unknown

公司明确为单一经营分部，专注于GPCR靶向蛋白和抗体的发现与开发。符合纯粹暴露的定义。但无收入可衡量主题收入占比，且GPCR靶向生物制剂与AI医疗的关联性未在证据中体现。

- 支持 [ev_0ef2aa9cb797092c](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (sec-8k): a clinical stage biotechnology company focused on the discovery and development of therapeutic proteins and antibodies that modulate the activity of G-protein coupled receptors (GPCRs)
- 缺口：收入分部数据（临床阶段无收入）
- 缺口：与AI医疗主题的直接关联性证据
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司进入与GPCR无关的多元化业务领域

### multi_node_control: unknown

公司拥有GEODe™发现平台、Harvard许可技术、自有专利组合以及多个临床候选药物（TX45、TX2100），但这些属于同一研发管线内的能力，不构成对多个供应链节点的控制。公司依赖外部CDMO进行生产，不拥有制造能力。

- 缺口：公司控制多个相连供应链节点的证据
- 缺口：垂直整合或自有制造能力的证据
- 证伪条件：公司收购CDMO或建立自有生产设施
- 证伪条件：公司整合上游原材料供应能力

### earnings_validation: partial

公司为临床前准备阶段（phase 2），无收入为预期状态。10-K报告截至2025年12月31日现金及等价物为$253,798千美元。smallCapContext显示截至2026-09-30现金$234.7M，月烧钱率$6.09M，跑道约38.6个月，足够资助Phase 1b（2026年底启动）和Phase 2（2027年初启动）试验。无融资风险。但缺乏最近季度的详细费用披露。

- 支持 [ev_e83f5eca5b238104](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): Cash and cash equivalents $ 253,798 $ 141,239 Restricted cash 1,072 587 Cash, cash equivalents and restricted cash 254,870 141,826
- 支持 [ev_0ef2aa9cb797092c](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (sec-8k): Company plans to initiate an open-label TX2100 Phase 1b clinical trial in patients with hematologic-support dependent HHT by year-end 2026, and initiate a Phase 2 clinical trial in parallel in patients with moderate-to-severe HHT in early 2027
- 缺口：2026年Q3季度详细损益表数据
- 缺口：临床试验预算明细
- 缺口：未来12-24个月资金需求预估
- 证伪条件：烧钱率突然大幅上升导致跑道缩短至12个月以下
- 证伪条件：意外的大额一次性支出

### counter_thesis: partial

已识别多个风险：（1）WuXi Biologics为TX45唯一供应来源，存在供应链单点故障风险；（2）临床试验失败风险——Phase 1a仅证明安全性，尚无疗效数据；（3）HHT为罕见病（美国约75,000患者），市场规模有限；（4）无已批准产品，所有价值依赖临床成功。跑道充足（>12个月），融资风险低，无需标注股权稀释为近期反论点。但缺乏竞争对手具体数据和估值分析。

- 支持 [ev_ad3d375f92efb3a5](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): We currently have a sole source relationship with WuXi Biologics for our supply of TX45. If there should be any disruption in such supply arrangement or the supply arrangement with our CDMO for TX2100, including any adverse events affecting our sole supplier for TX45, WuXi Biologics, it could have a negative effect on the clinical development of our product candidates
- 支持 [ev_143969005c4b4601](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (primary-document): HHT is a rare, inherited vascular disorder affecting an estimated 75,000 people in the United States
- 支持 [ev_25d53e80328b1cf9](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (primary-document): TX2100 is designed as a selective APJ antagonist intended to inhibit disease-associated angiogenic signaling with the goal of providing a more favorable safety profile compared to less selective anti-angiogenic approaches
- 缺口：HHT领域在研竞品的具体管线数据
- 缺口：公司估值与同类临床阶段罕见病公司的比较
- 缺口：WuXi Biologics地缘政治风险的具体评估（中美关系）
- 缺口：Phase 2疗效失败的基准概率
- 证伪条件：TX45 Phase 2试验未达主要终点
- 证伪条件：TX2100 Phase 1b出现严重安全性信号
- 证伪条件：WuXi Biologics因监管原因无法继续供应
- 证伪条件：竞争对手在HHT获得突破性疗法认定或批准
- 证伪条件：现金跑道因试验扩展意外缩短至12个月以下

### management_governance: partial

证据显示：（1）管理层评估截至2025年12月31日内部控制有效；（2）CEO为Alise Reicin医学博士，CMO为Marcella K. Ruddy医学博士；（3）董事Peter McNamara于2025年11月14日采纳10b5-1交易计划（出售最多35,102股）。未发现公开调查或继任危机。但缺乏董事会完整构成、独立董事比例及高管薪酬等详细治理信息。

- 支持 [ev_ae372927601049c0](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): Based on this assessment, management concluded that our internal control over financial reporting was effective as of December 31, 2025
- 支持 [ev_ae372927601049c0](https://www.sec.gov/Archives/edgar/data/1681087/000119312526076793/tecx-20251231.htm) (primary-document): On November 14, 2025 , Peter McNamara , a member of our Board of Directors , adopted a Rule 10b5-1 trading plan that provides for the sale of up to 35,102 shares of common stock from the exercise of vested stock options
- 支持 [ev_0ef2aa9cb797092c](https://www.sec.gov/Archives/edgar/data/1681087/000119312526407823/d20857dex991.htm) (sec-8k): said Alise Reicin, M.D., President and Chief Executive Officer of Tectonic Therapeutic
- 缺口：董事会完整构成及独立董事比例
- 缺口：高管薪酬结构及与绩效挂钩情况
- 缺口：审计委员会和薪酬委员会详情
- 缺口：关键人物流失风险评估
- 证伪条件：发现未披露的内部调查或SEC执法行动
- 证伪条件：CEO或CMO突然离职
- 证伪条件：内部控制重大缺陷披露

## TEM · complete

审查记录：`state/serenity-reviews/TEM-claude-930cd9f2380b6f326028.json`

### supply_chain_map: pass

按 Serenity 规则：上游投入、公司产品、下游用户均有具体关系的一手证据（沿用上次核实、仍在当前文件中的 15 条原文）。地图：Tempus 以 Personalis（参考实验室协议，付款上限 1200 万美元）、匿名第三方云服务商和实验室耗材供应商为主要上游投入，向制药/生技公司（含全球前 20 大药企中的 19 家）、Medicare/Medicaid/商业险付款方、遗传咨询师及通过合资公司 SB Tempus 覆盖的日本市场提供多模态诊断（肿瘤+遗传检测）、去标识化数据许可（Insights）、临床试验匹配（Trials/TIME）和分析软件（Lens）四类产品。结果：2025 全年总收入同比增长 83%、肿瘤测试量增 26%、Insights 收入三年从 1.18 亿美元增至 2.58 亿美元，2026 年前三季度临床检测收入、Insights 收入和肿瘤测试量均延续正增长，全部与"多模态数据网络持续加深、每增一份检测即强化模型和分发能力"的论点一致；无任何财务或量化指标与该论点相悖。

- 支持 [ev_a590bbcf6e41c76f](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): In November 2023, the Company entered into a Commercialization and Reference Laboratory Agreement with Personalis, which was subsequently amended in August 2024 and July 2025. The Company agreed to pay up to $ 12.0 million to Personalis over three years as certain milestones are met
- 支持 [ev_d1072fb3cbdb6ad5](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): a $25.0 million increase in related party asset, due to future services to be provided by Pathos under the Pathos Master Agreement
- 支持 [ev_62de79c5208f86ed](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Amended and Restated Master Agreement, by and between the Registrant and Pathos AI, Inc., dated February 12, 2024
- 支持 [ev_899a9df72cc566b1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Oncology testing includes revenue from diagnostics, PCR profiling, and other anatomic and molecular pathology testing to oncologists, pharmaceutical companies, biotechnology companies, researchers, and other third parties. Hereditary testing includes revenue from inherited cancer risk, whole exome and genome profiling for rare conditions
- 支持 [ev_4d854f540c046b4a](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): we license libraries of linked, de-identified clinical, molecular, and imaging data, and provide a suite of analytic and cloud-and-compute tools for discovery, research, development, and other commercial purposes
- 支持 [ev_11a6fe269baae362](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company’s Trials product includes TIME clinical trial matching services and other clinical trial services. TIME consists primarily of matching patients to clinical trial sponsors of a potential match.
- 支持 [ev_68ab6e12dcea7cb7](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Customer licenses access to the Company’s enhanced Lens application under a software-as-a-service model. Customers do not have the right to take possession of the Lens platform application
- 支持 [ev_d7de587dbbe364d1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): license libraries of linked, de-identified clinical, molecular, and imaging data, and provide a suite of analytic and cloud-and-compute tools for discovery, research, development, and other commercial purposes
- 支持 [ev_fd55cfce5100ba51](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Oncology testing includes revenue from diagnostics, PCR profiling, and other anatomic and molecular pathology testing to oncologists, pharmaceutical companies, biotechnology companies, researchers, and other third parties.
- 支持 [ev_e156885bc76ecad5](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Hereditary testing includes revenue from inherited cancer risk, whole exome and genome profiling for rare conditions, and all other inherited screening testing primarily to genetic counselors.
- 支持 [ev_6dc099b102ffef16](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): TIME clinical trial matching services and other clinical trial services. TIME consists primarily of matching patients to clinical trial sponsors of a potential match.
- 支持 [ev_fb5f20cf8d281f44](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Customer licenses access to the Company’s enhanced Lens application under a software-as-a-service model. Customers do not have the right to take possession of the Lens platform application, and the online software product is fully functional once a customer has access.
- 支持 [ev_f8993e5691ad2499](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Medicare claims represented 26% of our clinical oncology testing volume and 10% of our hereditary testing volume.
- 支持 [ev_46a3eb02dc375582](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Master Services Agreement, by and between the Registrant and AstraZeneca AB, dated November 17, 2021.
- 支持 [ev_d8772dff21591196](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Strategic Collaboration Agreement, by and between the Registrant and Glaxosmithkline LLC, dated August 1, 2022.
- 支持 [ev_bd7174920fd97fac](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Master Agreement, by and between the Registrant and Recursion Pharmaceuticals, Inc., dated November 3, 2023.
- 支持 [ev_fd5146f3e601f7e1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): the Company granted SB Tempus a limited, non-exclusive, transferable license with a limited right to sublicense certain de-identified data for certain specified uses solely in Japan.
- 支持 [ev_fe461d8f2eef77f1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We currently work with 19 of the 20 largest public pharmaceutical companies based on 2024 revenue.
- 支持 [ev_97d42a8699570e31](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Our primary customers are pharmaceutical and biotechnology companies. These customers either pay us on a per file basis or through multi-year data licensing agreements to use our de-identified patient database.
- 支持 [ev_4ef9569ff9744547](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company receives payments from Medicare, Medicaid, and commercial insurance for clinical orders and directly from research institutions, pharmaceutical companies or other third parties for direct bill orders.
- 支持 [ev_8a4e855d607df636](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): primarily to genetic counselors
- 支持 [ev_5975556c972b57b3](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Master Services Agreement, by and between the Registrant and AstraZeneca AB, dated November 17, 2021
- 支持 [ev_4000d771b7e3b86d](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Strategic Collaboration Agreement, by and between the Registrant and Glaxosmithkline LLC, dated August 1, 2022
- 支持 [ev_ea775ef924208885](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Master Agreement, by and between the Registrant and Recursion Pharmaceuticals, Inc., dated November 3, 2023
- 支持 [ev_691589af0a1e2337](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): the Company granted SB Tempus a limited, non-exclusive, transferable license with a limited right to sublicense certain de-identified data for certain specified uses solely in Japan
- 支持 [ev_afdbce98a4590179](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): the customer, which is the clinical tri

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 18 条原文）。壁垒方面：公司自控的壁垒包括"美国最大癌症基因测序机构之一"的市场份额地位、通过承担 EHR 集成费用形成的供应商切换成本、230 项已授权美国专利组合以及商业秘密保护；公司依赖的壁垒包括不可取消的第三方数据许可和云计算合同，以及收购前 Ambry 作为 Tempus|xG 胚系测序唯一供应商的关系。供应链节点方面：公司自建数据管道和五座高通量实验室（数据采集），内部开发 OCR/NLP/算法代理（模型软件），内部运营实验室及收购后的 Ambry（制造），内部开展数据许可销售（销售），内部提供分析服务（服务）；对外依赖第三方数据许可、云计算和开源软件。

- 支持 [ev_50a9281d245aadaf](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): one of the largest sequencers of cancer patients, and patients with other diseases, in the United States
- 支持 [ev_17fbd98a6e70b8d3](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): we cover the actual direct costs associated with the technical integrations needed to create a data connection. We cover these costs to help facilitate providers’ contribution of data and their corresponding use of our products
- 支持 [ev_3a15a577d02bf5b4](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): our patent portfolio and patent applications included 230 issued U.S. patents and allowed applications, 210 pending U.S. non-provisional patent applications
- 支持 [ev_02085be96e2a97f4](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We also rely on trade secrets, including know-how, unpatented technology and other proprietary information, to strengthen our competitive position
- 支持 [ev_2426b20eed75c07e](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): our relationships with healthcare institutions provide us with proprietary data to deliver on the promise of AI in healthcare
- 支持 [ev_599e980c3add6b12](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): we cover the actual direct costs associated with the technical integrations needed to create a data connection
- 支持 [ev_52d6872fde66fa95](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We generally retain the rights we acquire in de-identified data even if our contractual obligations expire or are terminated.
- 支持 [ev_cefe2f83ecc617cb](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We cover these costs to help facilitate providers’ contribution of data and their corresponding use of our products, which then makes our tests more intelligent
- 支持 [ev_ed44871db5d8ab62](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): we believe our relationships with healthcare institutions provide us with proprietary data to deliver on the promise of AI in healthcare
- 反证 [ev_4194ee8aa3d5a8d7](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): non-cancelable arrangements with third parties, primarily related to data licenses and cloud computing services
- 反证 [ev_00994bdaded2bedf](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Ambry Genetics Corporation, or Ambry, a leader in hereditary cancer screening and the supplier of our germline sequencing (Tempus|xG) for hereditary cancer risk
- 反证 [ev_a005962ad9e2bef6](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Our products contain software tools licensed by third parties under open source software licenses
- 反证 [ev_64131b026eeeda15](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company has entered into non-cancelable arrangements with third parties, primarily related to data licenses and cloud computing services
- 反证 [ev_175e99a0743d5fb1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): we will receive a license to use the Foundation Model upon its completion
- 反证 [ev_c5e74b028b24d71f](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): we will receive a license to use the Foundation Model upon its completion (with certain field restrictions and the right of sublicense to AstraZeneca)
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒（沿用上次核实、仍在当前文件中的 18 条原文）

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了大量真实付费客户使用证据：超过9000名医生和250家生物技术公司及19家头部药企已使用平台，2025年Insights/Trials/Next三条产品线合计收入超3.16亿美元，截至2026年9月30日多年期合同剩余义务5.14亿美元，并点名AstraZeneca AB为签署MSA的"客户"；Personalis协议是Tempus向其付款的上游商业合作，不属于客户采用证据。

- 支持 [ev_7a39f095a6e5eace](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): our offerings have been used by more than 9,000 physicians and we have worked with over 250 biotech companies, as well as 19 of the 20 largest public pharmaceutical companies based on 2025 revenue
- 支持 [ev_d2e5642b282e0dfe](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The Company recognized revenue from Insights products of $ 257.7 million, $ 186.8 million and $ 117.6 million for the years ended December 31, 2025, 2024 and 2023, respectively.
- 支持 [ev_274c898ea064faaf](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The Company recognized revenue from Trials products of $ 38.5 million, $ 42.4 million and $ 45.6 million for the years ended December 31, 2025, 2024 and 2023, respectively.
- 支持 [ev_3588bef4a6d1339a](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The Company recognized revenue from Next of $ 20.1 million, $ 12.3 million and $ 5.1 million for the years ended December 31, 2025, 2024 and 2023, respectively.
- 支持 [ev_b9447509c5380c65](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The Company’s remaining performance obligations related to multi-year contracts was $ 348.1 million as of December 31, 2025
- 支持 [ev_da6b50e6098a37b5](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): performance obligations related to multi-year contracts was $ 514.0 million as of September 30, 2026
- 支持 [ev_ce02139910d80900](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized revenue from Insights products of $ 88.9 million and $ 69.0 million for the three months ended September 30, 2026 and 2025, respectively
- 支持 [ev_8ce146f1512be8e0](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized revenue from Next of $ 9.6 million and $ 3.2 million for the three months ended September 30, 2026 and 2025, respectively
- 支持 [ev_ce9ae0314811a3e6](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized Diagnostics revenue for direct bill orders of $ 31.0 million and $ 17.5 million for the three months ended September 30, 2026 and 2025, respectively.
- 支持 [ev_8871623b9e62af9d](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): November 2021 Master Services Agreement (“the MSA”) with customer AstraZeneca AB (“AstraZeneca”)
- 支持 [ev_2e56c80651ca2d42](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): the Company entered into a Commercialization and Reference Laboratory Agreement with Personalis, which was subsequently amended in August 2024 and July 2025.

### pure_play: partial

约四分之三收入来自诊断检测，AI 是赋能层而非全部业务。

- 缺口：按统一口径的 AI 收入占比

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（data、model_software、design、manufacturing、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 18 条原文）。壁垒方面：公司自控的壁垒包括"美国最大癌症基因测序机构之一"的市场份额地位、通过承担 EHR 集成费用形成的供应商切换成本、230 项已授权美国专利组合以及商业秘密保护；公司依赖的壁垒包括不可取消的第三方数据许可和云计算合同，以及收购前 Ambry 作为 Tempus|xG 胚系测序唯一供应商的关系。供应链节点方面：公司自建数据管道和五座高通量实验室（数据采集），内部开发 OCR/NLP/算法代理（模型软件），内部运营实验室及收购后的 Ambry（制造），内部开展数据许可销售（销售），内部提供分析服务（服务）；对外依赖第三方数据许可、云计算和开源软件。

- 支持 [ev_4b1d4b2b9be1260e](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We have established data pipes, going to and from providers, which allow for the free exchange of data between physicians, who interpret data, and diagnostic and therapeutic companies, who provide data
- 支持 [ev_d9eb282b9dbf3447](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): we generate data for our Platform from our five high-throughput diagnostic testing labs in Chicago, Atlanta, Raleigh, Aliso Viejo and Minneapolis
- 支持 [ev_01b2a2385f762bf9](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We ingest and structure data using optical character recognition, or OCR, natural language processing, or NLP, and proprietary workflow tools along with manual data curation
- 支持 [ev_c32eb1bfff7c8331](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We have developed various software tools, including algorithmic agents that leverage large language models, to organize millions of records into a common format that spans a variety of data types
- 支持 [ev_af917f3d7d9bc03a](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Research and development expense primarily includes costs incurred to develop new assays and products, including validation costs, research and development and allocated lab personnel costs
- 支持 [ev_d236baf0dee76dfa](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Our labs offer a range of anatomical and molecular NGS tests, including a broad portfolio of solid tumor, liquid biopsy, and hereditary cancer tests
- 支持 [ev_33edcccb37fb6896](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): In February 2025, we acquired Ambry Genetics Corporation, or Ambry, a leader in hereditary cancer screening and the supplier of our germline sequencing (Tempus|xG) for hereditary cancer risk
- 支持 [ev_93305058af4ac4a0](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Analytical services and other services – Services typically involve data analysis and research performed on behalf of the customer by the Company
- 支持 [ev_9bbcf5821ddc25cb](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): clinical trial matching services or data de-identification and structuring services
- 支持 [ev_87dfe52046d2cab7](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): data licensing agreements, AI-enabled clinical trial matching, and analytical services
- 支持 [ev_6e90c496c28c0ce0](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): sequencing, clinical trial matching, organoid modeling services, algorithm development, and others
- 支持 [ev_efc3c37c6fcb8733](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We have established data pipes, going to and from providers, which allow for the free exchange of data between physicians, who interpret data, and diagnostic and therapeutic companies, who provide data.
- 支持 [ev_82b7967d08028043](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We ingest and structure data using optical character recognition, or OCR, natural language processing, or NLP, and proprietary workflow tools along with manual data curation.
- 支持 [ev_bf09486f753df2f2](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): applications and patents related to our Algos business, including claims directed to machine learning diagnostics and predictions in cancer and cardiology
- 支持 [ev_cfd724d169a633a2](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): hese transactions consist of data licensing agreements, AI-enabled clinical trial matching, and analytical services.
- 支持 [ev_924d66bc68f0e54c](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Services typically involve data analysis and research performed on behalf of the customer by the Company.
- 缺口：按 Serenity 规则：自己控制的环节（data、model_software、design、manufacturing、sales、service）不足两个或互不相连（沿用上次核实、仍在当前文件中的 18 条原文）

### earnings_validation: pass

按 Serenity 规则：有标明日期的实际财务结果支持论点。地图：Tempus 以 Personalis（参考实验室协议，付款上限 1200 万美元）、匿名第三方云服务商和实验室耗材供应商为主要上游投入，向制药/生技公司（含全球前 20 大药企中的 19 家）、Medicare/Medicaid/商业险付款方、遗传咨询师及通过合资公司 SB Tempus 覆盖的日本市场提供多模态诊断（肿瘤+遗传检测）、去标识化数据许可（Insights）、临床试验匹配（Trials/TIME）和分析软件（Lens）四类产品。结果：2025 全年总收入同比增长 83%、肿瘤测试量增 26%、Insights 收入三年从 1.18 亿美元增至 2.58 亿美元，2026 年前三季度临床检测收入、Insights 收入和肿瘤测试量均延续正增长，全部与"多模态数据网络持续加深、每增一份检测即强化模型和分发能力"的论点一致；无任何财务或量化指标与该论点相悖。

- 支持 [ev_8c496fa1d08e7ce1](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Total Net Revenue $ 1,271,789 $ 693,398 $ 578,391 83 %
- 支持 [ev_e168611c475b1bed](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Diagnostics $ 955,381 $ 451,749 $ 503,632 111 %
- 支持 [ev_88c04fc919bf208b](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Data and applications 316,408 241,649 74,759 31 %
- 支持 [ev_6b1ddc73f4738e43](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Volume of tests increased from approximately 270,800 tests for the year ended December 31, 2024 to approximately 801,000 tests for the year ended December 31, 2025
- 支持 [ev_db57d826e921bc0a](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): average revenue per Oncology test, which increased from approximately $1,510 for the year ended December 31, 2024 to approximately $1,600 for the year ended December 31, 2025
- 支持 [ev_d2e5642b282e0dfe](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The Company recognized revenue from Insights products of $ 257.7 million, $ 186.8 million and $ 117.6 million for the years ended December 31, 2025, 2024 and 2023, respectively.
- 支持 [ev_a92250c5b1c4f726](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): continued growth from within our existing customer base, as well as adoption of our services by new customers that did not purchase services in the year ended December 31, 2024.
- 支持 [ev_7d66a821e962cc94](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized revenue for clinical orders of $ 272.5 million and $ 235.4 million for the three months ended September 30, 2026 and 2025, respectively.
- 支持 [ev_2aac1b6f6ae048f3](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized revenue for clinical orders of $ 776.2 million and $ 638.6 million for the nine months ended September 30, 2026 and 2025, respectively.
- 支持 [ev_ae30055a56ae2fb2](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The Company recognized revenue from Insights products of $ 88.9 million and $ 69.0 million for the three months ended September 30, 2026 and 2025, respectively and $ 237.9 million and $ 175.7 million for the nine months ended September 30, 2026 and 2025, respectively.
- 支持 [ev_fdc85ac5cd221687](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Oncology tests increased from approximately 77,000 tests for the three months ended September 30, 2025 to approximately 101,500 tests for the three months ended September 30, 2026.
- 支持 [ev_0a0287e93a0617ef](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): increase in revenue in the three months ended September 30, 2026 is primarily attributable to continued growth from within our existing customer base as well as adoption of our services by new customers that did not purchase services prior to the three months ended September 30, 2026.
- 支持 [ev_dee6e078250bfc57](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): increase in revenue in the nine months ended September 30, 2026 is primarily attributable to continued growth from within our existing customer base, specifically the Pathos Foundation Model agreement, as well as adoption of our services by new customers

### counter_thesis: pass

按 Serenity 规则：供应、需求、替代、地缘、估值均已检验，有证伪条件和有出处的反证（不代表风险消失）。文件中可提取的反论证据集中于三点：Illumina单一供应商集中度极高（供给侧脆弱性）、付款率不足六成且政府正主动压价（需求侧不确定）、多家资金充裕的竞争者已存在（替代威胁）；地缘政治风险目前主要体现在美国国内政策层面，国际收入占比尚可忽略。

- 反证 [ev_49eea2d56f85a914](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We rely on Illumina as the sole supplier of the sequencers and as the sole provider of maintenance and repair services for these sequencers. Any disruption in operations of Illumina or other sole or limited suppliers or termination or suspension of our relationships with them could materially and adversely impact our supply chain and laboratory operations of our diagnostic testing business and thus our ability to conduct our business and generate revenue.
- 反证 [ev_9392ae83e3a27574](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Purchases from this supplier accounted for approximately 33%, 39% and 33% of total vendor payments for the years ended December 31, 2025, 2024 and 2023, respectively.
- 反证 [ev_1578eaba9725d715](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): the announcement of substantial new tariffs and other restrictive trade policies, to the extent such current and future tariffs apply to hardware, networking infrastructure or other technology infrastructure used by us or our third-party vendors, could raise costs, constrain supply or affect service reliability.
- 反证 [ev_67beadc84003522a](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): As of December 31, 2025, we had received payment on approximately 55% of our clinical oncology next generation sequencing, or NGS, tests and 50% of our hereditary tests across all payers performed from January 1, 2023 through December 31, 2024.
- 反证 [ev_2f01388ccb7ad046](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): We believe it may take several years to achieve broad coverage and adequate contracted reimbursement with a majority of payers for our tests. However, coverage policies and third-party reimbursement rates may change at any time.
- 反证 [ev_3ee350736b1adceb](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Such actions and policies may, among other things, significantly reduce U.S. medical device prices, potentially impacting manufacturers’ global pricing strategies and profitability, while increasing their operational costs and compliance risks.
- 反证 [ev_5a05ebf5c8e899b3](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Payers may resist reimbursement for our tests in favor of less expensive tests, require pre-authorization for our tests, or impose additional pricing pressure on and substantial administrative burden for reimbursement for our tests.
- 反证 [ev_f0e44e4c1da375cf](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Our competitors with respect to our Applications products include Roche Holdings, Inc., Caris Life Sciences, Guardant Health, Inc., Illumina, Inc., and others, with respect to our TO test, and Myriad Genetics, Inc., Caris Life Sciences, and others, with respect to our HRD test.
- 反证 [ev_ee2a5271ecf0957f](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Some of our competitors and potential competitors may have longer operating histories; larger customer bases; greater brand recognition and market penetration; substantially greater financial, technological and research and development resources and selling and marketing capabilities; and more experience dealing with third-party payers.
- 反证 [ev_bcb276e46555e524](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): Increased competition and cost-saving initiatives on the part of governmental entities and other third-party payers are likely to result in pricing pressures, which could harm our sales or ability to gain market share.
- 反证 [ev_379ddc5d525fa9b9](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): The majority of our revenue is generated in the United States. Through September 30, 2026, we have generated an insignificant amount of revenues denominated in foreign currencies.
- 反证 [ev_56d2e97a0f62a708](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): The current administration is pursuing policies to reduce regulations and expenditures across government agencies including at the Department of Health and Human Services, the FDA, CMS and related agencies.
- 反证 [ev_201cefed70ab49ef](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm) (primary-document): In many countries outside of the United States, reimbursement systems vary significantly by country and by region within some countries, and reimbursement approvals must be obtained on a country-by-country basis and various coverage, pricing and reimbursement approvals are required for our tests to be available to patients in significant volume.
- 证伪条件：Illumina中断供货或大幅涨价，导致Tempus测序产能明显下降
- 证伪条件：CMS或主要商业保险方大幅削减NGS检测报销价格（低于当前$1,600均值）或撤销覆盖
- 证伪条件：付款率（当前肿瘤NGS约55%）在未来报告期出现下滑而非上升
- 证伪条件：Guardant Health、Caris Life Sciences或Myriad Genetics在肿瘤NGS市场赢得规模性份额并显著压低市场价格
- 证伪条件：Data & applications业务净收入留存率（NRR）跌破100%，显示制药客户不续约
- 证伪条件：美国政府通过立法明确削减基因组诊断的Medicare报销额度

### management_governance: pass

按 Serenity 规则：领导层连续，且无未结调查或未定继任。摘录确认 Lefkofsky（CEO兼董事长）和 Rogers（CFO）均在任——最新证据为 2026-11-02 的 10-Q 签名页及 2026-12-17 的 Form 4。摘录未披露任何未结调查或继任空缺。存在若干其他治理事项：CEO 兼任董事长（无独立董事长）、向 Lefkofsky 关联实体租用飞机、高管 Fukushima 对 Pathos AI 的关联方关系持续，以及 Lefkofsky 通过多个 LLC 高度集中持股。

- 支持 [ev_430fce4670be8dee](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Eric Lefkofsky Chief Executive Officer, Founder and Chairman (Principal Executive Officer)
- 支持 [ev_ea6e05efc2b4810e](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): James Rogers Chief Financial Officer (Principal Financial Officer)
- 支持 [ev_f249219d2927fbfc](https://www.sec.gov/Archives/edgar/data/1717115/000111435726000052/xslF345X06/form4-12182026_111238.xml) (primary-document): X Officer (give title below) Other (specify below) CEO and Chairman
- 支持 [ev_430fce4670be8dee](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): Eric Lefkofsky Chief Executive Officer, Founder and Chairman (Principal Executive Officer)
- 支持 [ev_ea6e05efc2b4810e](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/tem-20260930.htm) (primary-document): James Rogers Chief Financial Officer (Principal Financial Officer)

## TLX · complete

审查记录：`state/serenity-reviews/TLX-claudecli-57ac6a76ff92af2353d3.json`

### supply_chain_map: partial

XBRL标签揭示了三个运营分部（PrecisionMedicine、Therapeutics、ManufacturingSolutions）以及RadiopharmacyOperations成本类别，提示公司具备放射性药物制造和商业化能力，但证据中无任何叙述性段落描述上游原材料输入（放射性同位素来源）、公司产品与下游客户之间的具体关系。

- 支持 [ev_54197b5332b2358f](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:RadiopharmacyOperationsMember 2025-01-01 2025-12-31
- 支持 [ev_57b0bd9ef99f3e5d](https://news.google.com/rss/articles/CBMiigJBVV95cUxQdi15QUJ5QThMdEtqWDJPZHhzYkNOQ3NmX29aYXJpcEFJTDFBTHZybzh6d2x0cGpmWUxHQW9xYXBJZVVzUzZFbFJ3LTVJeE02SkdydF9KOHRobVZtcmY5VTFERWE1dFM5VWxyQTB2NEpoMDd0NzFDeDdLMlhQbXhmWVlGZzRVandoemtkdkh6VUxadXoxbjR2UzZIZUl6YmVhM3dTVXFtOWZna0s4YjhGNkVXOFJsWjNjSFBwRVpqZWJoSTkxemVVbTh0XzlfdFBiTjA3M2l2UnQyMkZzV0Q0ZWR1bWJ4a1NTWVBhOHNrVjJxM1JIMG9wNDFBQU9JTU9uVzFIT3FFRTJBZw?oc=5) (news-feed): Kidney Cancer Imaging Agent Zircaix to U.S. FDA on December 16, 2026
- 支持 [ev_3ea9c54d65d48e54](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:ManufacturingSolutionsMember ifrs-full:OperatingSegmentsMember 2025-01-01 2025-12-31
- 缺口：上游放射性同位素供应商名称及集中度
- 缺口：下游医院/核医学中心客户名称
- 缺口：制造端到最终使用者的具体合同关系
- 证伪条件：若原材料来源高度集中于单一地缘政治风险区域且已披露，可支持/反驳卡点论点

### chokepoint_evidence: unknown

证据中无任何段落描述放射性核素原材料的供应集中度、替代壁垒或监管准入限制。XBRL标签名称不构成业务事实。

- 缺口：放射性同位素（如镥-177、锆-89）的全球供应商数量和地理分布
- 缺口：公司在关键供应节点是否具备垄断或双寡头地位的具体证据
- 缺口：替代路径的技术或监管壁垒说明
- 证伪条件：若文件披露多家竞争对手可从相同来源采购相同核素则卡点不成立

### customer_dependency: unknown

证据中无任何客户名称披露、采购协议或临床/商业使用量数据。新闻标题仅提及FDA递交事件，不涉及客户。

- 缺口：具名的医疗机构、医院系统或分销商客户
- 缺口：客户集中度数据（前N大客户占比）
- 缺口：已签署的供应或分销协议
- 证伪条件：若文件披露客户流失或关键分销协议终止，则gate fail

### pure_play: partial

XBRL显示公司设有PrecisionMedicine、Therapeutics、ManufacturingSolutions三个独立分部，新闻标题确认公司定位于放射性药物领域，主题集中度较高。但ManufacturingSolutions的存在提示可能有面向第三方的制造服务，且证据中无各分部收入占比数据。

- 支持 [ev_3ea9c54d65d48e54](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:PrecisionMedicineMember ifrs-full:OperatingSegmentsMember 2025-01-01 2025-12-31
- 支持 [ev_21845a2a547dbdb6](https://news.google.com/rss/articles/CBMi3wFBVV95cUxQbDZEZ1l1WWc0MTRpYmF6RVE1QnZoRTlCRmNsbFpoNmdVYjNKWDhPTFpRX1l1VFhvUmlYLVAxU1E2aDc1R1FpOTE1b0ZOQUNCVHN3b2JZUWJCUHA5WjkyRDVwS0I2czdNVFlhMkhrZllDbk8yYWppYkRLbU45YzJzcDIxbHBqbExZS3J1dVljU1dJaGpXVlRLX0s5TFVHaUZVX2ZIalJWNktyVVkwYzVlQlNNVU9ZdjNoTkx5VVNKNDZudlBsZ1k0bm5jVUFsSHlkQXlUbjk3eEd0YW9VeEpZ?oc=5) (news-feed): Zircaix FDA Resubmission Mean for the Radiopharmaceutical Pipeline?
- 缺口：各分部收入占总营收的具体比例
- 缺口：ManufacturingSolutions是否对外提供服务及占比
- 证伪条件：若ManufacturingSolutions收入占比超过50%且服务于非放射性药物客户，则放射性药物主题纯度不足

### multi_node_control: partial

XBRL标签揭示RadiopharmacyOperations成本类别、ManufacturingSolutions分部以及MaunaKeaTechnologies、AtoncoSAS、IRMASurgical等关联实体名称，提示公司可能控制制造与商业化多个环节，但无任何叙述性证据说明各节点如何在同一供应链中相互连接。

- 支持 [ev_54197b5332b2358f](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:MaunaKeaTechnologiesMember 2025-12-31
- 支持 [ev_54197b5332b2358f](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:GlobalManufacturingCostsMember 2025-01-01 2025-12-31
- 缺口：各关联实体（MaunaKeaTechnologies、AtoncoSAS、IRMASurgical）在供应链中的具体角色描述
- 缺口：公司对至少两个相连供应链节点行使控制的叙述性证据
- 证伪条件：若上述实体仅为财务投资而非运营控制，则多节点控制论点不成立

### earnings_validation: unknown

XBRL结构显示PrecisionMedicine分部在2025年有Commercial子类别，提示存在商业化收入，但证据中无任何具体金额、毛利率或现金流数字可引用。Zircaix产品标记为PreCommercial（尚未商业化）。无法从现有证据验证财务论点。

- 支持 [ev_0e71a6af1995c937](https://www.sec.gov/Archives/edgar/data/2007191/000162828026009943/tlx-20251231.htm) (primary-document): tlx:PrecisionMedicineMember tlx:CommercialMember 2025-01-01 2025-12-31
- 缺口：具体营收数字（金额、同比增长）
- 缺口：毛利率或EBITDA数据
- 缺口：现金余额及运营现金流
- 证伪条件：若文件披露营收低于分析师共识预期或现金不足12个月运营，则盈利论点失效

### counter_thesis: partial

证据显示Zircaix于2026年12月16日向FDA重新提交BLA（意味着此前申请曾被拒或未完成），构成重大监管风险。UBS下调目标价从18美元至16.30美元，提示卖方对估值存有疑虑。但证据未涵盖供给侧（放射性同位素供应中断）、竞争替代（其他放射性药物公司）、地缘政治或需求侧系统性压力测试。

- 支持 [ev_57b0bd9ef99f3e5d](https://news.google.com/rss/articles/CBMiigJBVV95cUxQdi15QUJ5QThMdEtqWDJPZHhzYkNOQ3NmX29aYXJpcEFJTDFBTHZybzh6d2x0cGpmWUxHQW9xYXBJZVVzUzZFbFJ3LTVJeE02SkdydF9KOHRobVZtcmY5VTFERWE1dFM5VWxyQTB2NEpoMDd0NzFDeDdLMlhQbXhmWVlGZzRVandoemtkdkh6VUxadXoxbjR2UzZIZUl6YmVhM3dTVXFtOWZna0s4YjhGNkVXOFJsWjNjSFBwRVpqZWJoSTkxemVVbTh0XzlfdFBiTjA3M2l2UnQyMkZzV0Q0ZWR1bWJ4a1NTWVBhOHNrVjJxM1JIMG9wNDFBQU9JTU9uVzFIT3FFRTJBZw?oc=5) (news-feed): Resubmits Biologics License Application for Kidney Cancer Imaging Agent Zircaix to U.S. FDA on December 16, 2026
- 支持 [ev_eac25edc9a1a1972](https://news.google.com/rss/articles/CBMi5AFBVV95cUxQSGYyZ3pOenVndzJLQlBpVU9FYTYwNzhNRDNZRFFFNUE2V1ZuUzJqWWRKYjNoNVA4WmtrcHdDa2I5d05vSndKcHhlTl85cjRqcmtmRFpqS1Y5UFg3MUQzV1dKM0E1bGZSUnBKV25OVFpHanM3c09CVXpZS1dvcE5XbmxXZUxvd2RnOFZrOFE2d0s0VDZORS02ZmRMOEl2c1ZSUE9SdmYtMG8tRVdBSEN2QTZxa2R3bzFCOElZc3pucU14VlFvaGdETmVKY1lRRVVIbEIxdmZaTzlfZUVaTEpoejlJb0k?oc=5) (news-feed): UBS Adjusts Price Target on Telix Pharmaceuticals Limited Sponsored to $16.30 From $18, Keeps Buy Rating
- 缺口：竞争对手产品（同类放射性药物）对市场份额的具体威胁
- 缺口：放射性核素供应中断场景分析
- 缺口：美国Medicare/Medicaid报销政策变化风险
- 缺口：地缘政治风险（如澳大利亚公司在美国市场的监管障碍）
- 证伪条件：若FDA对Zircaix再次发出CRL则主要催化剂消失
- 证伪条件：若竞争对手率先获批相同适应症的放射性诊断剂则市场份额受压

### management_governance: unknown

证据中仅有COO Darren Joel Patti于2026年12月16日提交Form 4的新闻标题，表明高管团队存续，但无关于治理结构、董事会独立性、高管薪酬或任何未解决调查的信息。

- 支持 [ev_38f20c509f7427f5](https://news.google.com/rss/articles/CBMi7gFBVV95cUxNTkg5eVBlZ3ZiRUtfOEtCUkVYRl9Rd2djS01hMXZGNGc3U0NOWW15cjRWTF9DUThsQk0zMGhwdkZ6UVpiZmNTOEpZOEt1ZjU0YmowNmdkZGc1alp3ei1WUm94Y3BEaGM2TDVPd2U4WFRGOEpvU2I4VWVhREtUU1cxdHpRcFRlMG9kNDltMXAteEJRbXFDS2NXbjJmQnBROEJrakw4Sms2dUJLekZYZEVha2E0a19JV0JKdUktQ29xNmJHXzgwUFV5OGVtbXBJLTVjc3FncVBZa3YtRVYxQWo3dUloZVBsWDZxdlQtYW5B?oc=5) (news-feed): Darren Joel Patti (Group Chief Operating Officer) For: 16 December
- 缺口：董事会构成及独立董事比例
- 缺口：CEO/CFO连续性或继任计划
- 缺口：内部控制或审计委员会信息
- 缺口：任何监管调查或法律纠纷披露
- 证伪条件：若文件披露高管团队重大变动或SEC调查则gate降为pending/partial

## WGS · complete

审查记录：`state/serenity-reviews/WGS-claudecli-058586559d4191a30898.json`

### supply_chain_map: partial

XBRL数据揭示上游采购诊断检测耗材（PurchaseOfDiagnosticTestingKitsAndMaterialsMember）、下游渠道分为第三方保险、机构客户和自付三类，可识别基本供应链轮廓，但缺乏具体供应商名称、产品技术描述及命名下游客户的叙述性证据，节点间具体商业关系未披露。

- 支持 [ev_047bbe73ed56d9e8](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:PurchaseOfDiagnosticTestingKitsAndMaterialsMember 2026-07-01 2026-09-30
- 支持 [ev_ac9412d4be0b900c](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:DiagnosticTestThirdPartyInsuranceMember
- 支持 [ev_ac9412d4be0b900c](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:DiagnosticTestInstitutionalCustomersMember
- 缺口：具体供应商名称及其在总成本中的占比
- 缺口：产品的技术描述（如具体检测项目名称）
- 缺口：命名下游客户或支付方的具体合同关系
- 缺口：供应链各节点间的商业安排细节
- 证伪条件：若主要供应商集中度低于20%则无法支持chokepoint论点
- 证伪条件：若下游支付方均为标准第三方保险且无锁定机制，则客户依赖性论点弱化

### chokepoint_evidence: unknown

证据仅含XBRL标签显示存在供应商集中度追踪（SupplierAMember对应总成本），但无任何具体集中比例、垄断地位或替代壁垒的叙述性证据；仅AI相关性提及（Fabric Genomics收购）不足以构成chokepoint。

- 支持 [ev_ac9412d4be0b900c](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): us-gaap:SupplierConcentrationRiskMember us-gaap:CostOfGoodsTotalMember wgs:SupplierAMember
- 缺口：SupplierA在WGS总成本中的具体百分比
- 缺口：替代供应商的转换时间或壁垒描述
- 缺口：WGS在特定检测技术或试剂供应链中的市场份额
- 缺口：具体的技术护城河或专利壁垒证据
- 证伪条件：若存在多家供应商且可快速替换，则chokepoint不成立
- 证伪条件：若主要竞争对手（如Invitae、Natera）提供等效检测并蚕食市场份额，则chokepoint论点被否

### customer_dependency: partial

XBRL标签显示PayorA、PayorB的客户集中度被追踪并出现于收入集中度披露字段，表明存在重要支付方依赖，但无具体客户名称、采用规模或依赖度百分比的披露，合作公告亦未在证据中出现。

- 支持 [ev_9b81dbb7079d4a4d](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): us-gaap:CustomerConcentrationRiskMember wgs:PayorAMember us-gaap:RevenueFromContractWithCustomerMember
- 支持 [ev_ac9412d4be0b900c](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:DiagnosticTestInstitutionalCustomersMember
- 缺口：PayorA/PayorB的具体名称及其占总收入的百分比
- 缺口：主要机构客户的具体名称和合同规模
- 缺口：客户锁定机制（长期合同、检测资质认证）的证据
- 缺口：新客户获取数量或增长趋势
- 证伪条件：若PayorA/PayorB集中度低于10%则客户依赖性较弱
- 证伪条件：若主要支付方正转向竞争对手的检测服务则为负面信号

### pure_play: partial

全部可见收入来源均为诊断检测类别（第三方保险、机构客户、自付），未见其他业务线收入，但Fabric Genomics收购引入软件/AI组件，缺乏明确的收入组合细分以量化基因组诊断主题的纯粹敞口比例。

- 支持 [ev_ac9412d4be0b900c](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:DiagnosticTestThirdPartyInsuranceMember
- 支持 [ev_758687ba18ff0607](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): our ability to realize the expected benefits of our acquisition of Fabric Genomics
- 缺口：按业务线划分的收入细分（诊断检测 vs 软件/AI服务）
- 缺口：Fabric Genomics业务对总收入的贡献比例
- 缺口：AI诊断收入占比的明确披露
- 证伪条件：若Fabric Genomics或其他非诊断业务收入占比超过30%，则纯粹性打折
- 证伪条件：若公司向非医疗基因组服务扩张则稀释主题敞口

### multi_node_control: unknown

证据包中无直接证据证明公司控制了供应链上至少两个相连节点。Fabric Genomics收购暗示向分析软件层延伸，但这是否构成对供应链节点的控制尚无叙述性证据支撑；诊断检测耗材采购属于外部采购关系而非节点所有权。

- 支持 [ev_758687ba18ff0607](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): our ability to realize the expected benefits of our acquisition of Fabric Genomics
- 支持 [ev_047bbe73ed56d9e8](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): wgs:PurchaseOfDiagnosticTestingKitsAndMaterialsMember 2026-07-01 2026-09-30
- 缺口：明确的供应链节点图谱（如：试剂采购→检测实验室→解读软件）
- 缺口：公司在每个节点的所有权或实质控制关系证据
- 缺口：垂直整合战略的管理层叙述或披露
- 证伪条件：若Fabric Genomics仅为软件工具采购而非供应链节点控制，则multi-node论点不成立
- 证伪条件：若上游试剂完全依赖外部供应商采购而无自产能力，则节点控制不存在

### earnings_validation: partial

有真实且有日期的Q3 2026财务数据：收入$1.231亿（同比+5.4%），净亏损$1,232.7万，经营现金流YTD -$7,198.8万，现金余额$9,613.9万。收入增长支持商业化进展，但年化现金燃烧约与现金余额持平（约12个月临界），且证据中无毛利率或定价能力数据以完整验证chokepoint论点，增速+5.4%属温和水平。

- 支持 [ev_eb8acd4e71ef5aeb](https://data.sec.gov/api/xbrl/companyfacts/CIK0001818331.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 123,101,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_eb8acd4e71ef5aeb](https://data.sec.gov/api/xbrl/companyfacts/CIK0001818331.json) (sec-companyfacts): Same quarter a year earlier (2025-07-01 to 2025-09-30): 116,743,000, a change of +5.4%
- 支持 [ev_eb8acd4e71ef5aeb](https://data.sec.gov/api/xbrl/companyfacts/CIK0001818331.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 96,139,000 for as of 2026-09-30
- 反证 [ev_eb8acd4e71ef5aeb](https://data.sec.gov/api/xbrl/companyfacts/CIK0001818331.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -71,988,000 for 2026-01-01 to 2026-09-30
- 缺口：毛利率趋势及其与竞争对手的对比
- 缺口：细分产品定价能力或报销率变化的证据
- 缺口：收入增速加速的证据（+5.4%属温和增长）
- 缺口：Blackstone贷款本金及偿还安排的全貌
- 证伪条件：若下一季度现金跌破$50M且无新融资披露则财务可持续性论点失败
- 证伪条件：若收入增速进一步下滑则增长论点显著弱化

### counter_thesis: partial

证据揭示两项具体风险：(1) CTO Bryan Dechairo辞职（2027年1月23日生效），高管传承未解决；(2) 现金余额$9,614万对比YTD经营现金流-$7,199万，年化燃烧率临界，叠加Blackstone债务负担。但证据包未包含对竞争替代路径（如Natera、Invitae、Illumina直接服务）、需求侧（保险报销政策）或地缘政治风险的系统性检验，反论点覆盖不完整。

- 支持 [ev_af9b58ee57356da3](https://news.google.com/rss/articles/CBMi5AFBVV95cUxNUGZNNHFTQ0w5MzJIeXZOaTlCVTkySGlER0dlaHNkSWRGdXVSRFdWaVZHQmc5MTgyb2lJSS1HNmc3bDh2UmVEM0h3dmJCZThObTgyODhvY3VZd0J4dlJZelpLb1Uyd3hpM1BZQnp4aGlHRlAxakgwVUh0QmFkQ19PRElvMXM3UHhzVlVpNnR0UXJOaUttUGFVQU5MdHVzUTdDZFJELVBfSlVlRDctSE44ZGNaZ3ZkQ3ltd21meHZTUXprczF0NFkydlRiQ2toUFBnMzRnNm54UkRqeFRYQXZMMlpzRmw?oc=5) (news-feed): Announces Resignation of Bryan Dechairo as Chief Technology & Innovation Officer, Effective January 23, 2027
- 支持 [ev_eb8acd4e71ef5aeb](https://data.sec.gov/api/xbrl/companyfacts/CIK0001818331.json) (sec-companyfacts): Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -71,988,000 for 2026-01-01 to 2026-09-30
- 反证 [ev_047bbe73ed56d9e8](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): us-gaap:SecuredDebtMember wgs:BlackstoneLoanAgreementMember 2026-02-27
- 缺口：具名竞争对手蚕食市场份额的证据
- 缺口：保险报销政策收紧或拒付率上升的证据
- 缺口：地缘政治风险（如进口试剂关税）对成本的影响分析
- 缺口：估值合理性检验（当前市值对应收入倍数与同类公司比较）
- 证伪条件：若主要支付方削减报销或移出覆盖范围则收入将大幅下降
- 证伪条件：若Illumina或其他设备商推出垂直整合的诊断服务则形成替代威胁
- 证伪条件：若CTO离职导致Fabric Genomics AI整合项目延迟则增长预期受损

### management_governance: pending

CTO Bryan Dechairo于2026年12月10日宣布辞职，2027年1月23日生效，继任者未披露，属于未解决的高管传承问题，依规则须保持pending状态。公司为大型加速申报方且SEC报告合规，属正面治理背景，但不足以推翻未解决的接班人问题。

- 支持 [ev_58136d107d59f255](https://www.sec.gov/Archives/edgar/data/1818331/000162828026072203/wgs-20260930.htm) (primary-document): Large accelerated filer x Accelerated filer o Non-accelerated filer o Smaller reporting company o
- 反证 [ev_af9b58ee57356da3](https://news.google.com/rss/articles/CBMi5AFBVV95cUxNUGZNNHFTQ0w5MzJIeXZOaTlCVTkySGlER0dlaHNkSWRGdXVSRFdWaVZHQmc5MTgyb2lJSS1HNmc3bDh2UmVEM0h3dmJCZThObTgyODhvY3VZd0J4dlJZelpLb1Uyd3hpM1BZQnp4aGlHRlAxakgwVUh0QmFkQ19PRElvMXM3UHhzVlVpNnR0UXJOaUttUGFVQU5MdHVzUTdDZFJELVBfSlVlRDctSE44ZGNaZ3ZkQ3ltd21meHZTUXprczF0NFkydlRiQ2toUFBnMzRnNm54UkRqeFRYQXZMMlpzRmw?oc=5) (news-feed): Announces Resignation of Bryan Dechairo as Chief Technology & Innovation Officer, Effective January 23, 2027
- 缺口：CTO继任者的姓名及资质
- 缺口：董事会独立性和组成披露
- 缺口：其他C-suite领导层稳定性信息
- 缺口：薪酬结构与长期股东利益对齐的证据
- 证伪条件：若公司宣布强力CTO继任者且AI整合计划不受影响，则管理层风险可降级
- 证伪条件：若存在其他高管离职或SEC调查则治理风险升级至fail

## WRBY · complete

审查记录：`state/serenity-reviews/WRBY-claudecli-bd2bfe5eae35804e3436.json`

### supply_chain_map: unknown

10-K披露了上游依赖有限供应商和合同制造商，下游通过电商和零售渠道销售眼镜、隐形眼镜和服务，但未具体命名上游供应商，供应链地图不完整。

- 支持 [ev_5fc33a6b82538a43](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): We face risks associated with suppliers from whom our products are sourced and are dependent on a limited number of suppliers.
- 支持 [ev_5fc33a6b82538a43](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): We rely on a limited number of contract manufacturers and logistics partners for our products.
- 缺口：具体上游供应商名称及各自份额
- 缺口：关键材料（镜片、镜框）的来源国家和替代周期
- 缺口：合同制造商的具体信息
- 缺口：引用不存在或原文无法匹配
- 证伪条件：若上游供应商可轻易替代，则不存在供应链瓶颈价值

### chokepoint_evidence: unknown

Warby Parker是消费眼镜零售商，非AI基础设施供应链的瓶颈节点。证据仅显示其依赖有限供应商，但未证明WRBY本身控制任何稀缺供给或存在替代壁垒。Top 5供应商集中度标签存在但无具体数据支持瓶颈论点。

- 反证 [ev_c75a6c1bd5adcc68](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): The optical industry is highly competitive, and if we do not compete successfully, our business may be adversely impacted.
- 缺口：任何证据表明WRBY控制稀缺供给
- 缺口：供给集中度数据（市场份额）
- 缺口：替代壁垒或转换成本的证据
- 缺口：反证只是通用风险条款或记录字段，不是针对公司的直接反证
- 证伪条件：光学行业高度竞争，消费者可轻松转向Luxottica/EssilorLuxottica等竞争对手

### customer_dependency: partial

WRBY是面向消费者的B2C公司，无超大规模客户设计导入。10-K提到与Google和Samsung的合作关系，但仅作为前瞻性声明出现，未披露任何具体收入贡献或采用数据。

- 支持 [ev_d183980f24baddb1](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): including the partnership with Google and Samsung and the development and timing of new products
- 缺口：Google/Samsung合作的具体条款、收入贡献
- 缺口：任何大客户收入集中度披露
- 缺口：设计导入锁定或长期合同的证据
- 证伪条件：合作仅为产品开发意向而非确认的收入驱动关系

### pure_play: unknown

WRBY是消费眼镜和视力服务零售商，收入来自眼镜产品、隐形眼镜和服务。与AI基础设施供应链瓶颈主题无实质关联，不构成主题纯度。

- 缺口：任何AI相关收入分部
- 缺口：与AI供应链瓶颈主题的实质性收入关联
- 缺口：引用不存在或原文无法匹配
- 证伪条件：全部收入来自消费眼镜零售，AI仅作为内部运营工具被提及

### multi_node_control: unknown

证据未显示WRBY控制任何AI供应链的两个或以上相连节点。其垂直整合（零售+电商+视力服务）属于消费零售领域，与AI基础设施瓶颈无关。

- 缺口：控制AI供应链多个节点的任何证据
- 缺口：上游材料或组件的自主生产能力证据
- 缺口：不通过需要直接反证，缺少证据不能等同失败
- 证伪条件：WRBY依赖外部供应商和合同制造商，不控制上游生产节点

### earnings_validation: partial

WRBY有实际财务数据：Q3 2026收入$244.7M同比+10.4%，净利润$5.6M，现金$287.9M。财务状况健康，但这些数据验证的是消费零售增长论点，而非AI瓶颈论点。无法用这些财务数据确认AI主题投资假说。

- 支持 [ev_d7af4cdc07676e87](https://data.sec.gov/api/xbrl/companyfacts/CIK0001504776.json) (sec-companyfacts): Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 244,735,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_d7af4cdc07676e87](https://data.sec.gov/api/xbrl/companyfacts/CIK0001504776.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): 5,603,000 for 2026-07-01 to 2026-09-30
- 支持 [ev_d7af4cdc07676e87](https://data.sec.gov/api/xbrl/companyfacts/CIK0001504776.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 287,914,000 for as of 2026-09-30
- 反证 [ev_c75a6c1bd5adcc68](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): We have a history of losses, and we may be unable to sustain profitability.
- 缺口：与AI主题相关的收入分部或增长驱动因素
- 缺口：Google/Samsung合作的财务贡献
- 证伪条件：盈利能力刚转正且公司自认有亏损历史，持续性存疑

### counter_thesis: partial

10-K风险因素覆盖了竞争、供应商依赖、监管和数据隐私风险，但缺乏对AI主题特有风险（替代路径、地缘政治、估值）的深入分析。作为消费零售公司，核心反面论点是：光学行业高度竞争，无护城河；Google/Samsung合作不确定性大；双重股权结构治理风险。

- 支持 [ev_c75a6c1bd5adcc68](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): The optical industry is highly competitive, and if we do not compete successfully, our business may be adversely impacted.
- 支持 [ev_c75a6c1bd5adcc68](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): Disruptions to our supply chain can have a material adverse effect on our business, financial condition, and operating results.
- 支持 [ev_5fc33a6b82538a43](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): We face risks associated with suppliers from whom our products are sourced and are dependent on a limited number of suppliers.
- 缺口：估值风险分析（$3.4B市值对应的盈利倍数是否合理）
- 缺口：AI主题替代路径和地缘政治风险的具体分析
- 证伪条件：光学行业竞争激烈且进入壁垒低
- 证伪条件：Google/Samsung合作可能终止或未产生实质收入
- 证伪条件：双重股权结构削弱外部股东权利
- 证伪条件：消费支出放缓直接冲击可选消费品类

### management_governance: partial

双重CEO结构（Neil Blumenthal和Dave Gilboa），双重股权结构（A类和B类股），创始人如联合行动可对所有股东投票事项施加重大影响。无未解决的调查或继任危机，但双重股权集中控制权构成治理隐患。

- 支持 [ev_5fc33a6b82538a43](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): Our Co-Founders and Co-CEOs, Neil Blumenthal and Dave Gilboa, if they choose to act together and if they exercise and/or settle their options, restricted stock units
- 支持 [ev_5fc33a6b82538a43](https://www.sec.gov/Archives/edgar/data/1504776/000150477626000006/wrby-20251231.htm) (primary-document): have the ability to exercise significant influence over all matters submitted to stockholders for approval, including exercising significant control over the outcome of director elections.
- 缺口：董事会独立性和构成细节
- 缺口：高管薪酬与业绩挂钩情况
- 缺口：近期高管变动或继任计划
- 证伪条件：双重股权+双CEO结构可能导致公司治理僵化或决策失误时缺乏有效制衡

## WVE · complete

审查记录：`state/serenity-reviews/WVE-codex-b31231bd24dd8889e1da.json`

### supply_chain_map: unknown

包内FDA记录的制造商名称与待审发行人不一致，存在名称碰撞，不能据此建立该公司的产品或供应链关系。

- 反证 [ev_082793d516612445](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260402) (fda-ai-device-list): FDA AI-enabled medical-device authorization record. Manufacturer: Wave Neuroscience. Device: MeRT System. Final decision date: 06/03/2026. This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：能够把FDA制造商与发行人法律实体连接起来的原始材料
- 缺口：公司产品、上游输入和下游用户的完整关系
- 证伪条件：官方实体信息确认FDA制造商与发行人无控制或隶属关系

### chokepoint_evidence: unknown

现有材料没有市场份额、供应集中度、独家数据、认证锁定或多年替代周期证据；产品获批或财务规模不能证明瓶颈。

- 反证 [ev_082793d516612445](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260402) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：市场份额或供应商数量
- 缺口：替代所需时间与成本
- 缺口：独家数据、专利或认证锁定证据
- 证伪条件：竞争者能够在12至24个月内提供等效产品
- 证伪条件：公司没有定价权或关键投入并不稀缺

### customer_dependency: unknown

证据包没有披露具体付费客户、部署量、续约率、使用量或客户收入贡献；FDA记录只证明产品记录，不证明采用和依赖。

- 反证 [ev_082793d516612445](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K260402) (fda-ai-device-list): This record supports regulatory product evidence only; it does not establish revenue contribution, customer dependence, competitive moat, or investment returns.
- 缺口：具名客户或经核验的客户数量
- 缺口：付费部署、续约和使用量
- 缺口：客户收入贡献及切换成本
- 证伪条件：客户试点未转为付费部署
- 证伪条件：续约率或实际使用量持续下降
- 证伪条件：客户采用可替代产品且切换成本很低

### pure_play: unknown

公司级财务数据或单个产品记录没有拆分目标主题收入、利润和资产贡献，不能判断业务是否为纯主题暴露。

- 缺口：目标主题收入占比
- 缺口：分部收入和利润
- 缺口：其他业务对总体结果的稀释程度
- 证伪条件：目标主题收入长期低于总收入的10%
- 证伪条件：增长主要来自与目标主题无关的业务

### multi_node_control: unknown

现有材料没有证明公司控制两个相连的供应链节点；多个产品、多个FDA记录或研发支出不等于跨节点控制。

- 缺口：至少两个相连节点的所有权或控制权
- 缺口：节点之间的经济依赖和收入传导
- 缺口：外部客户对两个节点的使用证据
- 证伪条件：关键节点实际由无关联第三方控制
- 证伪条件：所谓多个节点只是同一产品的不同版本

### earnings_validation: partial

SEC一手材料提供了带日期的实际公司级收入、利润、现金或研发数据，但没有把这些结果归因到目标主题或已识别产品，因此只能部分验证财务表现。

- 支持 [ev_fb2ce367a2370f4d](https://data.sec.gov/api/xbrl/companyfacts/CIK0001631574.json) (sec-companyfacts): SEC XBRL Companyfacts primary filing evidence for WAVE LIFE SCIENCES, INC.. Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 13,158,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-10-27, accession 0001193125-26-432714. Same period a year earlier (2025-07-01 to 2025-09-30): 7,608,000, a change of +72.9%. Net income (loss) (NetIncomeLoss): -61,912,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2
- 缺口：目标主题或产品收入贡献
- 缺口：可比期间利润率和现金流
- 缺口：管理层对关键业务驱动因素的原始解释
- 证伪条件：连续两个报告期收入或使用量恶化
- 证伪条件：增长没有转化为毛利和经营现金流改善
- 证伪条件：现金消耗迫使公司大幅稀释融资

### counter_thesis: partial

财务原始数据允许检查盈利、现金消耗和研发强度，但证据包没有完成需求、替代、竞争、监管、地缘政治和估值的系统反方压力测试。

- 支持 [ev_fb2ce367a2370f4d](https://data.sec.gov/api/xbrl/companyfacts/CIK0001631574.json) (sec-companyfacts): SEC XBRL Companyfacts primary filing evidence for WAVE LIFE SCIENCES, INC.. Revenue (RevenueFromContractWithCustomerExcludingAssessedTax): 13,158,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-10-27, accession 0001193125-26-432714. Same period a year earlier (2025-07-01 to 2025-09-30): 7,608
- 反证 [ev_fb2ce367a2370f4d](https://data.sec.gov/api/xbrl/companyfacts/CIK0001631574.json) (sec-companyfacts): Net income (loss) (NetIncomeLoss): -61,912,000 for 2026-07-01 to 2026-09-30; form 10-Q filed 2026-10-27, accession 0001193125-26-432714. Operating cash flow (NetCashProvidedByUsedInOperatingActivities): -59,553,000 for 2026-01-01 to 2026-03-31; form 10-Q filed 2026-04-28, accession 0001193125-26-183587. Cash and equivalents (CashAndCashEquivalentsAtCarryingV
- 缺口：竞争产品和替代路径
- 缺口：客户需求下行情景
- 缺口：监管与估值压力测试
- 缺口：关键假设的量化敏感度
- 证伪条件：收入增长停滞且亏损或现金消耗扩大
- 证伪条件：替代方案显著降低客户切换成本
- 证伪条件：估值隐含增长长期高于可实现增长

### management_governance: unknown

证据包没有董事会、关键管理层连续性、内部控制、关联交易、调查或继任计划材料，不能推定治理通过。

- 缺口：董事会与管理层履历
- 缺口：内部控制与重大缺陷
- 缺口：未决调查、诉讼和继任计划
- 证伪条件：关键高管突然离任且无明确继任安排
- 证伪条件：出现重大内控缺陷、监管调查或利益冲突

## XRAY · complete

审查记录：`state/serenity-reviews/XRAY-claude-fcbb9293e6e169201f0c.json`

### supply_chain_map: partial

按 Serenity 规则：缺少上游的具体关系证据。供应链图谱：XRAY从有限数量（含单一来源）的供应商采购原材料，在自有（内部唯一来源）工厂制造牙科设备与DS Core云端平台，通过Patterson Dental Holdings、Henry Schein等分销商销售给牙科专业人士。论点结果：文件中未出现DS Core Diagnose的独立收入、客户数或合作方计数；所有可量化结果均为收入下滑——2025全年净销售额下降3.0%，2026年前三季度同比再降3.9%（含DS Core所在的CTS分部），与"AI产品驱动收入或客户增长"的论点不符，无一条数据支持该论点。

- 支持 [ev_5d56204d7d7c4524](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): Dental CAD/CAM technologies are products designed for dental professionals to support numerous digital workflows for procedures such as dental restorations through integrations with DS Core, our cloud-based platform.
- 支持 [ev_022a1eceb7421dc8](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): technologically advanced dental equipment supported by cloud-enabled software solutions as well as dental products and healthcare consumable products in urology and enterology under a strong portfolio of world-class brands.
- 支持 [ev_8f0edbc77439366f](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): application of our digital services and technology, including those provided by DS Core, our cloud-based platform.
- 支持 [ev_6876cdc53d68d363](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): the Company entered into new non-exclusive distribution agreements with Patterson Dental Holdings
- 支持 [ev_e85702f2ae6c65da](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Henry Schein, Inc. 13 % Less than 10% Patterson Companies, Inc. Less than 10% 11 %
- 缺口：按 Serenity 规则：缺少上游的具体关系证据

### chokepoint_evidence: partial

按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒。原文段落绝大多数为 XBRL 对冲会计标签，仅一处（cc_884e78977c9c3e58）提及专利和商业秘密保护，另一处（cc_97b6270738eb7c42）列出各国制造与分销设施；无供应集中度、市场份额、唯一供应商或替换壁垒的具体引文，无法支持卡脖子或多环节控制门槛。公司在设计（夏洛特创新中心）、制造（德国、以色列、意大利、瑞典等多处自有或租赁设施）和销售/服务（哥斯达黎加服务中心及全球销售办公室）环节均自行运营。

- 支持 [ev_93ddf6d149522250](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): we rely on a combination of patent and trademark law, trade secret protection, confidentiality agreements and contractual arrangements with our employees, strategic partners, and others
- 缺口：按 Serenity 规则：只有专利或不具体的壁垒，缺少具体的供应集中或替代壁垒

### customer_dependency: pass

按 Serenity 规则：一手文件披露了客户采用或使用。原文披露了两名具名付费客户（Henry Schein 占 2025 年净销售额 13%，Patterson 占应收账款 11%），以及 2025 年全年总净销售额 36.80 亿美元，显示产品已被广泛采购使用；原文未出现任何合作/伙伴关系公告。

- 支持 [ev_e85702f2ae6c65da](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Henry Schein, Inc. 13 % Less than 10% Patterson Companies, Inc. Less than 10% 11 %
- 支持 [ev_e85702f2ae6c65da](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Henry Schein, Inc. 13 % Less than 10% Patterson Companies, Inc. Less than 10% 11 %
- 支持 [ev_1f6e353f941c406c](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Total net sales $ 3,680 $ 3,793 $ 3,965

### pure_play: partial

公司约四个报告业务板块中三个聚焦牙科（Connected Technology Solutions、Essential Dental Solutions、Orthodontic and Implant Solutions），第四板块Wellspect Healthcare涉及泌尿及肠道医疗耗材，属非牙科业务；但证据未提供各板块收入占比，无法量化牙科主题敞口比例。

- 支持 [ev_8c990fdd0a400606](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): The Company has four operating segments, organized primarily by product, which are also the Company’s reportable segments.
- 反证 [ev_3c635680777be946](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): the Company manufactures and sells healthcare consumable products for urological and enterological applications
- 缺口：各细分板块的具体收入金额或百分比
- 缺口：Wellspect Healthcare在总收入中的占比
- 证伪条件：若非牙科业务收入占比超过20%，则纯粹牙科主题敞口下降

### multi_node_control: partial

按 Serenity 规则：自己控制的环节（design、manufacturing、sales、service）不足两个或互不相连。原文段落绝大多数为 XBRL 对冲会计标签，仅一处（cc_884e78977c9c3e58）提及专利和商业秘密保护，另一处（cc_97b6270738eb7c42）列出各国制造与分销设施；无供应集中度、市场份额、唯一供应商或替换壁垒的具体引文，无法支持卡脖子或多环节控制门槛。公司在设计（夏洛特创新中心）、制造（德国、以色列、意大利、瑞典等多处自有或租赁设施）和销售/服务（哥斯达黎加服务中心及全球销售办公室）环节均自行运营。

- 支持 [ev_10eca70d7fb07c12](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Manufacture and distribution of dental consumable products
- 支持 [ev_2c8d899782258ac3](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Manufacture and distribution of dental equipment
- 支持 [ev_321120058f7b59bf](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Manufacture and distribution of dental implant products
- 支持 [ev_56ae813edfd6e416](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Manufacture of orthodontic products
- 支持 [ev_4214849a7743abdd](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Service provider of orthodontic products
- 支持 [ev_d4fb44487de0f6d7](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Distribution of dental consumable products
- 支持 [ev_26ab45a8e485499e](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): sales and distribution offices at certain of our foreign and domestic manufacturing facilities
- 支持 [ev_f7fe459f24af26ec](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): We conduct research and development across various locations around the world, including at our leased Innovation Center located in Charlotte, North Carolina
- 缺口：按 Serenity 规则：自己控制的环节（design、manufacturing、sales、service）不足两个或互不相连

### earnings_validation: partial

按 Serenity 规则：标明日期的实际结果不支持论点。供应链图谱：XRAY从有限数量（含单一来源）的供应商采购原材料，在自有（内部唯一来源）工厂制造牙科设备与DS Core云端平台，通过Patterson Dental Holdings、Henry Schein等分销商销售给牙科专业人士。论点结果：文件中未出现DS Core Diagnose的独立收入、客户数或合作方计数；所有可量化结果均为收入下滑——2025全年净销售额下降3.0%，2026年前三季度同比再降3.9%（含DS Core所在的CTS分部），与"AI产品驱动收入或客户增长"的论点不符，无一条数据支持该论点。

- 反证 [ev_8bf13ce4b154a7c5](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Net sales decreased 3.0% compared to the prior year. On a constant currency basis (a Non-GAAP measure as defined under the heading “Key Performance Measurements” below), net sales decreased 4.3% for the year ended December 31, 2025 compared to the prior year.
- 反证 [ev_1f6e353f941c406c](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Total net sales $ 3,680 $ 3,793 $ 3,965
- 反证 [ev_9e166e05ff576fae](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): Connected Technology Solutions 230 259 $ 715 $ 737
- 反证 [ev_2bd20f5602679683](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): Total net sales $ 836 $ 904 $ 2,614 $ 2,719
- 反证 [ev_dd4fee2db711954d](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): The net sales decrease on a constant currency basis for the nine months ended September 30, 2026 was driven by lower volumes of EDS and OIS products, the absence of the Byte business, and lower volumes of CTS products in the Americas and EMEA.
- 缺口：按 Serenity 规则：标明日期的实际结果不支持论点

### counter_thesis: partial

按 Serenity 规则：以下方面尚未检验：substitution、valuation。XRAY（登士柏希罗纳）是跨国牙科器械制造商，收入地理分散（美洲、EMEA、亚太三区），主要业务板块已连续多季度在恒定汇率口径下下滑；有实质性文本的段落集中在供应链风险、关税/地缘政治敞口和分部收入数据，替代威胁在提供的段落中没有涉及。

- 反证 [ev_f3ee3288a39feda2](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): certain raw materials are purchased from a limited number of suppliers, including in certain cases single source suppliers pursuant to agreements that are subject to periodic renewal, some of which may also compete with us.
- 反证 [ev_962f8ade39051818](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): us are manufactured in facilities that are the sole source of such products. As there are a limited number of alternative third-party suppliers for these products, any disruption at a particular Company manufacturing facility could lead to delays and increased expenses
- 反证 [ev_e25c8eec3aca70a4](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): these suppliers could discontinue the manufacture or supply of these products to us or supply products to competitors. We may not be able to identify and integrate alternative sources of supply in a timely fashion, or at all.
- 反证 [ev_1ad8e5308d537cc3](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): Total $ 836 $ 904 (7.6)% (7.0)%
- 反证 [ev_de1d4f4a1e2742cc](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Connected Technology Solutions $ 1,036 $ 1,062 (2.5)% (3.8)%
- 反证 [ev_acec6510a0f79721](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Orthodontic and Implant Solutions 850 973 (12.6)% (13.4)%
- 反证 [ev_2822d177b9ed3ecc](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Total $ 3,680 $ 3,793 (3.0)% (4.3)%
- 反证 [ev_695a3b83534400c6](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): sales in China represent less than 5% of our global sales on an annual basis.
- 反证 [ev_eebd183d63667d7b](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): a significant share of the dental equipment that we sell in the United States is manufactured in Europe.
- 反证 [ev_37f3114746a7badb](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): a significant number of dental technology and equipment products that we sell in the United States are manufactured in Europe.
- 反证 [ev_43edf782501ae4b4](https://www.sec.gov/Archives/edgar/data/818479/000081847926000287/xray-20260930.htm) (primary-document): The Company received approximately $44 million of refunds in the second quarter of 2026 and approximately $3 million of refunds in the third quarter of 2026 for its prior payment of U.S. tariffs imposed under the International Emergency Economic Powers Act
- 反证 [ev_91c89451dd3e0f23](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): tariffs enacted or proposed by the Trump Administration and retaliatory tariffs by other countries could make it significantly more difficult or costly for the Company to import certain products or materials to the United States, or export products or materials from the United States to other countries.
- 缺口：按 Serenity 规则：以下方面尚未检验：substitution、valuation
- 证伪条件：单一来源供应商停止供货或公司某核心自有制造工厂停产，导致产品交货延迟或订单大规模取消
- 证伪条件：正畸与种植板块在恒定汇率口径下连续四个季度降幅超过15%，确认结构性需求萎缩而非周期性回调
- 证伪条件：美国对欧洲进口牙科设备的关税大幅提升且关税退款渠道关闭，导致美国市场销售成本率明显上升、毛利率持续压缩
- 证伪条件：中东冲突升级致以色列两处种植体工厂关闭超过一个季度，种植体产品出现实质性供货缺口
- 证伪条件：竞争对手（包括中国低价厂商）推出价格显著更低的数字化牙科解决方案并迅速获得市场份额，致使互联技术及正畸板块加速萎缩

### management_governance: partial

Deloitte出具无保留意见审计报告，内部控制有效；但首席执行官同时兼任主要财务官（principal financial officer），属非常规治理安排，可能暗示CFO岗位空缺或过渡期；ERP系统多年期实施项目持续推进中亦带来内控变更风险。整体治理结构合规但存在关键职务兼任问题，不能评为通过。

- 支持 [ev_8d61caac5823b0b2](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): In our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025
- 支持 [ev_d72e0c3bfe88a7e6](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): Based on that evaluation, the Chief Executive Officer concluded that the Company’s disclosure controls and procedures as of December 31, 2025, the end of the period covered by this report, were effective
- 反证 [ev_a88a287bae252a3c](https://www.sec.gov/Archives/edgar/data/818479/000081847926000075/xray-20251231.htm) (primary-document): the Company’s Chief Executive Officer, who is also serving as the Company’s principal financial officer
- 缺口：CFO职位是否空缺及继任计划
- 缺口：董事会独立性和薪酬委员会构成
- 缺口：ERP实施进度及内控变更的具体影响
- 证伪条件：若CEO兼任CFO系临时安排且已有继任者宣布，则治理风险降低

## YARW · complete

审查记录：`state/serenity-reviews/YARW-claudecli-b08ff717d848d6b6e209.json`

### supply_chain_map: unknown

上游：YB-101由长春金赛（GenSci）授权许可，API由中国武汉药明康德（WuXi Apptec）生产。公司产品：YB-101抗TSHR单克隆抗体，用于治疗Graves病和甲状腺眼病。下游：美国GD/TED患者群体（估计年发病率34,000–68,000，流行患者约100万）。供应链上游的CMO依赖有限且集中于中国，存在BIOSECURE法案风险，但缺少完整的药物物质/制剂供应链细节。

- 支持 [ev_933b01d6bd69311b](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): the primary manufacturer of the active pharmaceutical ingredient ("API") in our product candidates is WuXi Apptec, located in China
- 支持 [ev_dca226c541d7e37a](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): Yarrow estimates an annual incident eligible population of approximately 34,000 to 68,000 patients and a prevalent eligible population of approximately 1,000,000 patients in the United States
- 缺口：完整的药物物质和制剂CMO供应链（除WuXi外的备选供应商）
- 缺口：关键中间体和原料的具体供应商信息
- 缺口：药品包装和分销渠道细节
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现WuXi以外的替代API供应商已签约
- 证伪条件：发现公司已内部化部分制造环节

### chokepoint_evidence: unknown

Yarrow是临床阶段药物开发公司，不控制任何供应链瓶颈节点。YB-101是从GenSci授权的候选药物，API由WuXi生产——公司本身既不是稀缺原料的唯一供应商，也不拥有任何具有高替代壁垒的制造能力。虽然抗TSHR抗体作为GD治疗的机制具有新颖性，但这属于药物差异化，而非Serenity框架定义的供应链集中度或替代壁垒。无证据支持chokepoint。

- 缺口：公司控制稀缺供应节点的证据
- 缺口：替代壁垒或供应集中度数据
- 缺口：独占性制造工艺或原料证据
- 证伪条件：发现YB-101依赖的某关键原料全球仅有极少数供应商
- 证伪条件：发现公司拥有不可替代的专有制造平台

### customer_dependency: unknown

Yarrow处于临床开发阶段（Phase 2a/2b），尚无商业化产品，无法证明客户采用或依赖。现有收入仅为极少量版税（2025年$570K），来自旧业务（VYNE时期的repibresib/VYN202许可），与核心YB-101管线无关。无下游客户（医院、支付方、患者）的采用证据。

- 支持 [ev_32a636e0daf42bae](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): Royalty revenues $ 570 $ 501
- 缺口：任何客户/支付方对YB-101的采用意向或预购协议
- 缺口：关键意见领袖或医疗机构的背书
- 缺口：保险覆盖或报销路径讨论
- 证伪条件：Phase 2数据公布后出现医疗机构合作或支付方兴趣的披露
- 证伪条件：与大型药企达成商业化合作协议

### pure_play: unknown

公司明确为单一运营部门，专注于自身免疫性甲状腺疾病（GD和TED）。10-K确认单一可报告部门，8-K进一步明确Yarrow转型后完全聚焦于YB-101管线。几乎全部资源投入该治疗领域，主题纯度极高。

- 支持 [ev_d612082406462f32](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): The Company operates in one operating segment, and therefore one reportable segment, focused on the development of differentiated therapies to treat inflammatory and immune-mediated conditions of high unmet need
- 缺口：引用不存在或原文无法匹配
- 证伪条件：公司收购或开发与自身免疫甲状腺疾病无关的管线
- 证伪条件：旧VYNE管线（repibresib/VYN202）重新成为核心资产

### multi_node_control: unknown

Yarrow不控制供应链中的多个相连节点。药物由GenSci授权、API由WuXi生产——公司角色限于临床开发和未来商业化，未纵向整合制造、原料或分销。无证据表明公司控制两个以上相连的供应链环节。

- 缺口：公司拥有自有制造设施的证据
- 缺口：纵向整合上游原料或下游分销的证据
- 证伪条件：公司收购CMO或建立自有生产线
- 证伪条件：公司获得关键原料的独占供应权

### earnings_validation: partial

临床准备阶段公司，预期无收入。XBRL数据显示2026年6月30日现金$22.9M，H1 2026经营性现金流出$6.1M（年化约$12M），可推算约23个月跑道，超过12个月门槛。研发支出Q2仅$788K，远低于2025年水平（全年约$19.2M），反映管线转型期支出结构变化。smallCapContext显示2026年9月底现金升至$268.9M（不可引用），暗示期间完成大额融资。可引用的财务数据支持公司能资助下一里程碑（Phase 2a数据预计2027年下半年），但缺少2026年Q3后的可引用融资和现金细节。

- 支持 [ev_226027f07032917c](https://data.sec.gov/api/xbrl/companyfacts/CIK0001566044.json) (sec-companyfacts): Cash and equivalents (CashAndCashEquivalentsAtCarryingValue): 22,925,000 for as of 2026-06-30
- 支持 [ev_226027f07032917c](https://data.sec.gov/api/xbrl/companyfacts/CIK0001566044.json) (sec-companyfacts): NetCashProvidedByUsedInOperatingActivities): -6,073,000 for 2026-01-01 to 2026-06-30
- 支持 [ev_226027f07032917c](https://data.sec.gov/api/xbrl/companyfacts/CIK0001566044.json) (sec-companyfacts): ResearchAndDevelopmentExpense): 788,000 for 2026-04-01 to 2026-06-30
- 缺口：2026年Q3后的可引用现金余额和融资详情
- 缺口：Phase 2临床试验的预计总成本
- 缺口：管线转型后的运营费用预算
- 证伪条件：发现可引用的Q3/Q4财务数据显示现金低于12个月烧钱率
- 证伪条件：Phase 2试验成本远超当前现金储备

### counter_thesis: partial

已识别多项风险：(1) 供应风险——API唯一供应商WuXi受BIOSECURE法案威胁；(2) 竞争风险——TED领域已有TEPEZZA和LUMVOA获批，GD领域自1950年来无新药但ATD为标准治疗；(3) 监管风险——GenSci中国临床数据可能不被FDA接受；(4) 临床风险——Phase 2a数据要到2027年下半年才有。但缺少估值角度的反面证据（$219M市值对临床阶段公司是否合理），也缺少具体竞争对手正在开发抗TSHR抗体的直接证据（仅提到K1-70的第三方数据）。

- 支持 [ev_933b01d6bd69311b](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): the primary manufacturer of the active pharmaceutical ingredient ("API") in our product candidates is WuXi Apptec, located in China. Certain Chinese biotechnology companies, including WuXi Apptec, and contract manufacturing organizations may become subject to trade restrictions, sanctions, and other regulatory requirements by the U.S. government
- 支持 [ev_b4c84cfcd851460f](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): TEPEZZA®, a humanized monoclonal antibody targeting IGF-1R, is approved in the United States for the treatment of TED and has demonstrated clinical efficacy
- 支持 [ev_b4c84cfcd851460f](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): LUMVOA™ (veligrotug-vvze) was approved by the FDA for the treatment of TED in June 2026
- 支持 [ev_9149dc43608389bf](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): there can be no assurance that the clinical data being generated by GenSci in China will be accepted by the FDA or comparable foreign regulatory authorities for purposes of supporting regulatory approval of YB-101 for TED outside of China
- 支持 [ev_dca226c541d7e37a](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): There have been no new drugs approved for GD in the United States since 1950
- 反证 [ev_159e916e0ea6ad23](https://www.sec.gov/Archives/edgar/data/1566044/000110465926106699/tm2624937d1_ex99-2.htm) (primary-document): Among moderate-to-severe TED patients who are treated with TEPEZZA® (teprotumumab-trbw), approximately 40% experience relapse
- 缺口：其他抗TSHR抗体竞争管线的详细进展
- 缺口：估值合理性的反面分析
- 缺口：GenSci在中国市场的竞争格局
- 缺口：RTW Investments锁定期和退出压力分析
- 证伪条件：Phase 2a数据未达主要终点（FT3/FT4/TSH正常化）
- 证伪条件：WuXi被正式列入BIOSECURE法案受限实体名单且无替代CMO
- 证伪条件：竞争对手的抗TSHR抗体先于YB-101进入Phase 3
- 证伪条件：FDA拒绝接受GenSci中国SAD数据用于后续申报
- 证伪条件：RTW大量减持导致股价崩溃

### management_governance: unknown

证据显示公司有分类董事会（三年交错任期）、反收购条款等标准治理结构。董事会成员包括有丰富生物技术行业经验的Barbari（前Gilead CFO、前InterMune CFO）和Basta（前VYNE前身CEO，现Phathom CEO）。公司声称已组建经验丰富的管理团队。但证据中缺少现任CEO/CFO的具体姓名和背景，无法充分评估领导层连续性。无未决调查或继任危机的证据。

- 支持 [ev_0e18320c1931b66f](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): From 1998 to 2002, she served in senior financial roles at Gilead Sciences, including as Chief Financial Officer
- 支持 [ev_afff08232bf28422](https://www.sec.gov/Archives/edgar/data/1566044/000156604426000002/vyne-20251231.htm) (primary-document): a classified board of directors with three-year staggered terms, which may delay the ability of stockholders to change the membership of a majority of our board of directors
- 缺口：现任CEO和CFO的具体姓名及完整背景
- 缺口：高管薪酬和激励结构
- 缺口：董事会独立性比例和审计委员会构成
- 缺口：引用不存在或原文无法匹配
- 证伪条件：发现关键高管近期离职或继任计划不明
- 证伪条件：发现未披露的监管调查或诉讼
- 证伪条件：RTW作为控股方存在治理利益冲突
