# Peter 要求完成度与下一步

更新时间：2026-11-28（America/New_York）

## 结论

Peter 提出的功能方向已经基本覆盖，但系统仍不能宣称具备独立预测能力。当前最准确的定位是：

> 一个持续发现 AI 生物医药信号、用一手证据执行 Serenity 审查、生成纸面下单方案并积累前瞻验证样本的可审计研究 Agent。

“有脚本”不等于“预测有效”。目前最大的剩余缺口是长期样本、科研发现到上市公司的精准映射，以及人工假设较多的早期药物估值。

## 逐项检查

| Peter 的要求 | 当前状态 | 已经做到 | 仍然缺少 |
|---|---|---|---|
| MIT/科研理论 → 新领域 | 部分完成 | OpenAlex、PubMed 与 MIT 三层理论证据栈；126 篇论文与 42 条 PubMed 记录 | Peter 指定论文尚未确认；最新一轮论文直接提及公司为 0，不能把技术相似自动当成公司受益 |
| 新领域 → 新公司 → 融资 | 第二版 | 科研、创始人、技术许可、USPTO、股权融资、专业基金、药企合作、IND 进入公司级证据链 | 论文到公司仍多依赖术语重合；需要更强的作者—专利—许可—公司实体解析 |
| 大药厂真实采用 | 第一版 | 近 90 天 8-K 药企合作、首付款、里程碑与合作方提取 | 合作公告仍需区分试用、研究合作、付费采用和可持续收入；需继续回填后续里程碑 |
| 动物实验 → IND → 人体临床 | 部分完成 | IND clearance、ClinicalTrials.gov、首位患者和试验阶段链路 | “动物模型有效”尚未形成独立、结构化、逐实验审查；目前不能把 IND 自动解释为动物疗效可靠 |
| 管理层、创始人和核心人物 | 第一版 | 42 家、158 人；SEC 职务、创始人、论文、Form 4、离职、人工 LinkedIn 清单 | LinkedIn 按确认方案仍需人工查看；人物级会议活动当前为 0，需要接入会议官方议程、摘要和演讲材料，而不只依赖新闻标题 |
| 内部人和专业基金资金行为 | 已接通 | Form 4、13D/13G、13F；本轮把 40 条选定基金 13F 变化并入同一对标报告 | 13F 最多滞后 45 天；不能当实时买入。历史回测显示基金或内部人信号单独使用并没有稳定超额 |
| FDA 拒批原因 | 已完成第一版 | 454 封 CRL 按轻重分类；114 个上市公司事件回测；区分补资料与需要新试验 | 仍需持续检查幸存者偏差、退市样本和公司公告与 FDA 原文差异 |
| 价格合理性与纸面下单 | 第三版 | 收入公司情景模型、无收入公司 rNPV、限价、仓位、加仓和认错条件；所有订单需人工批准 | rNPV 的患者数、峰值销售、概率、稀释和授权经济性仍有人工假设；收入公司规则的样本内外回测均未证明稳定跑赢 XBI |
| 对标投资大 V | 部分完成并升级 | Brad Loncar、Adam Feuerstein、Peter Kolchinsky；观点冻结规则；13D/13G + 13F 资金行为 | 当前符合严格标准的公开个股观点仍为 0；本轮新增自动发现与人工核验队列。2026-11-28 扫描 19 条，因未提及当前深审公司而未硬塞入盲测 |
| 10 亿美元以内准备期/增长期 | 第二版 | 小盘阶段分类、现金跑道、交易流动性、融资与 Serenity 审阅 | 候选来源仍受现有主题词和 SEC 映射覆盖限制；需要回测“早期发现”是否优于行业随机样本 |
| 生物安全、疫情和政府合同 | 第一版 | WHO、CDC HAN、ASPR/BARDA、USAspending；病原和上市公司合同映射 | 当前病原字符串匹配较粗，毒株、适应症和产品有效范围必须逐项核验 |
| 持续迭代与盲测 | 刚开始 | Serenity、普通联网模型、机械估值三组冻结；引用准确率可检查 | 只有 1 周、26 个冻结周目标中的 1 个样本，尚无 20/60/120/250 日表现，不能宣称预测能力 |

## 本轮完成

1. 新增 `scripts/opinion_discovery.py`：每天搜索三位公开评论者的近期内容，只把提到当前深审公司的文章放进人工核验队列。
2. 新增 `outputs/opinion-review-queue.md`：显示扫描覆盖、映射结果和未映射示例；没有逐字引用与人工确认时不推断方向。
3. 将已有 `state/fund-13f.json` 接入 `scripts/opinion_benchmark.py`，和 13D/13G 分栏展示。
4. 当前报告为 21 条 13D/13G、40 条选定专业基金 13F；基金行为保持背景信号，不改变 Serenity 门槛。
5. 完整测试：394 项通过；每日脚本语法检查通过。

## 下一步优先级

### P0：积累真实前瞻样本

- 每周冻结候选、Serenity 判断、公开观点和机械基线。
- 到 20/60/120/250 个交易日统一回填 XBI 超额、最大回撤和方向准确率。
- 未达到足够样本前，UI 只显示“研究中”，不能显示“预测有效”。

### P1：补动物实验独立层

- 从论文和公司一手材料中分别抽取动物种类、模型、样本量、对照组、终点、效应大小和重复验证。
- 把 `animal evidence`、`IND cleared`、`first patient dosed` 分开，禁止合并为“可以上市”。
- 动物结果只提高研究优先级，不直接通过客户、财务或瓶颈门槛。

### P2：提高科研到公司的实体映射

- 建立作者 → 专利发明人 → 专利受让人 → 大学许可 → 上市公司链路。
- 使用 DOI、ORCID、ROR、USPTO 和 SEC 法人名称做确定性连接；术语相似只作为候选。
- 对每条映射保存支持证据、反证和无法确认的别名。

### P3：估值校准

- 记录每个 rNPV 假设的来源、日期和敏感度。
- 纳入未来融资稀释、合作方经济权益、临床成本和上市时间分布。
- 用历史临床项目做时间切片回测，防止把今天知道的成功率和峰值销售倒灌到过去。

### P4：核心人物活动覆盖

- 接入 ASCO、AACR、JPM、BIO、学术会议官方议程和公司 IR 活动页。
- 系统生成 LinkedIn 人工检查清单；人工确认后才写入证据库。
- 离职、加入竞争对手、论文方向变化和演讲取消触发相应 Serenity 门槛复审，但不自动改变投资结论。

## 对 Peter 应该怎么表述

不要说“系统已经可以预测股票”。更有说服力的说法是：

> The agent now covers the full research loop Peter described: scientific discovery, early-company mapping, financing and management signals, FDA interpretation, Serenity evidence review, valuation, paper-order planning, and forward validation. The remaining work is not adding more impressive-looking scores; it is accumulating honest out-of-sample evidence and improving the weakest links—animal-study quality, science-to-company identity resolution, and valuation calibration.
