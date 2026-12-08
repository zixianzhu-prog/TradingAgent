# Peter meeting report · 2026-12-09 3:30 PM

> 目标：用 7 分钟说明系统解决什么问题、已经做到了什么、真实发现了什么，以及哪些结论仍未被证明。  
> 数据截至：2026-12-07。所有订单均为 paper-only，必须人工批准，不连接券商。

## 一句话定位

这是一个面向 AI 医疗的前瞻研究 Agent。它每天从科研、监管、融资、公司披露和市场数据中寻找变化，把变化映射到公司，再用 Serenity 证据门槛和独立估值判断哪些公司值得继续研究、现在的价格是否值得参与。

它不依靠新闻情绪直接预测股价，也不会自动下单。

## 建议演示顺序

1. 打开冻结演示首页：`dashboard/demo-2026-12-07/index.html`
2. 用 `brief.html` 说明系统和当前结果。
3. 展示一个“更早发现”的案例：Pathos AI Form D 融资。
4. 展示一个“避免误判”的案例：ODTX 官网管线变化与 SEC 文件交叉核对。
5. 用 `soph-decision-card.html` 一分钟讲清一只可交易公司的完整判断。
6. 用 `validation-summary.html` 展示历史验证结果和系统边界。
7. 最后询问 Peter 对研究方向和输出形式的意见。

## 英文口语稿

### 1. Opening

Thanks for meeting with me again. Based on our last conversation, I focused the project on one specific track: AI medicine, especially smaller companies that may still be in the preparation or early growth stage.

The goal is to find important changes earlier, connect them to the companies that may benefit, verify the business connection with primary evidence, and then ask a separate question: is the opportunity already reflected in the stock price?

### 2. What the agent does every day

The agent now runs a daily research workflow.

It monitors scientific papers, SEC filings, FDA decisions, clinical trials, private financing, pharma partnerships, insider and institutional filings, management changes, company pipeline pages, and market data.

When it finds a new signal, it maps the event to relevant companies. It then checks each company against the Serenity framework using exact quotes from SEC filings. The model extracts evidence, but the code applies the rules. This makes each conclusion traceable to its source.

The final step is separate from the Serenity review. For research-ready companies, the system estimates a valuation range using a five-year scenario model, rNPV, net cash, or company-specific peers. It can then prepare a paper-only order ticket with a limit price, position size, and conditions that would invalidate the thesis.

### 3. Example one: finding a company before it is public

One recent example is Pathos AI. The Form D monitor found that the private company reported about $237.5 million sold in a $300 million financing. The filing also connects the company to executives we already track at Tempus.

Pathos cannot be traded today, so the system does not create an order. It places the company on the private-company watchlist and waits for later milestones such as an S-1 filing, pharma payments, clinical progress, or changes in leadership.

This is the kind of early signal Peter described: a research direction becomes a company, the company attracts capital, and the system begins tracking it before it becomes a widely discussed public stock.

### 4. Example two: avoiding a false alert

The system also monitors official company pages. Odyssey Therapeutics recently removed an IRAK4 program from its pipeline page and renamed another program.

Instead of immediately treating that as new bad news, the agent compared the website change with the latest SEC filing. The filing had already stopped mentioning the IRAK4 program, so the system labeled the website update as information already reflected in the filing rather than a new event.

This matters because a simple webpage-change alert could have produced a false warning. The research agent checks whether the change is actually new before reopening the Serenity review.

### 5. Example three: company quality is separate from price

SOPHiA GENETICS is a useful example of the full decision process. It is below a $1 billion market value and currently passes the research evidence review. The system then evaluates price separately.

The current price is below the model's limit price, but it has also moved below the safety floor. That creates a warning rather than an automatic buy. The system currently assigns only a small paper starter position and asks for a human review of the recent earnings, guidance, cash runway, and the reason for the price decline.

This shows an important difference between the system and a simple ranking. A company can be research-ready without being a full-size buy, and a low price can be a warning rather than an opportunity.

### 6. What has and has not been validated

I also tested several parts of the process instead of assuming they work.

One useful result came from FDA rejection letters. In a historical sample of 114 letters, companies required to run a new trial underperformed XBI by a median of about 19.8% over the following year. Companies with lighter information or documentation issues underperformed by only about 2.1%. This supports Peter's point that different types of FDA rejection should not be treated the same way.

The broader Serenity backtest is more cautious. Research-ready companies performed better than the watch group on a median basis, but both groups underperformed XBI, and the confidence intervals cross zero. That means the Serenity framework may help organize research, but it has not yet been shown to select stocks that beat the biotechnology index.

The live paper portfolio is also too new. It has only nine trading sessions, with a return of about 0.19%, compared with about 0.29% for the same-sized XBI exposure. I will not claim predictive ability until the sample is much larger.

### 7. Difference from asking ChatGPT once

A normal ChatGPT answer is generated from one prompt at one point in time. This system keeps a dated evidence trail, monitors changes every day, reopens only the affected parts of the thesis, freezes every recommendation before seeing the future return, and compares the result with XBI and random baselines.

The value today is continuous and auditable research. Predictive performance is still being tested.

### 8. Close and questions for Peter

The system can now discover early signals, trace them to companies, apply the Serenity framework, separate company quality from price, and generate a paper decision with explicit risks and invalidation conditions.

I would especially like your feedback on three questions:

1. Is this the right interpretation of the early-stage opportunity you had in mind?
2. Would you prefer the final output to emphasize a small Top 3 watchlist, or a broader research pipeline by stage?
3. Which MIT paper did you have in mind, and are there specific investors or industry experts whose public views you want the system to benchmark?

## 中文提示词

### Peter 的要求与目前对应关系

| Peter 要求 | 当前实现 | 演示重点 |
|---|---|---|
| 从理论找到新方向 | OpenAlex、PubMed、MIT 三层证据栈 | 论文不直接变成股票推荐 |
| 新领域产生新公司并获得融资 | Form D、S-1、融资、创始人与论文关系图 | Pathos AI 案例 |
| 大药厂是否真正使用 | 8-K 合作、首付款和里程碑 | 合作公告不等于收入，必须看付款证据 |
| 动物实验到进入临床 | 动物证据、IND 生效、首位患者分别记录 | 三个阶段不能合并 |
| 管理层和核心人物 | SEC 5.02、Form 4、论文、会议、官网变化 | LinkedIn 只人工核验，不违规抓取 |
| 解读 FDA 坏消息 | CRL 严重度分类和历史回测 | 目前最有说服力的已验证结果 |
| 判断价格并接近下单 | 情景估值、rNPV、净现金、纸面订单 | Serenity 过关不等于买入 |
| 不断迭代并对标 | 冻结评级、XBI、随机组合和基金行为 | 样本不足时不下结论 |

### 当前数字

- 全候选池：71 家。
- 通过硬过滤：29 家。
- 深度审查：15 家。
- Research-ready：12 家。
- 当前纸面动作：1 家模拟买入，5 家模拟试探仓，合计 5% 仓位。
- 纸面组合：9 个交易日，约 +0.19%；同等仓位 XBI 约 +0.29%。
- Serenity 历史回测：research-ready 29 家，watch 16 家；research-ready 中位数相对更好，但两组都跑输 XBI，区间跨 0。
- 公开“大 V”可核验观点：0 条；基金持仓行为已经接入，但成熟样本仍不足。

## Peter 可能追问的问题

### “最后推荐哪家公司？”

当前系统给 TEM 模拟买入；CAI、SDGR、SOPH、CERT、HNGE 只给试探仓。对于 Peter 特别关注的 10 亿美元以下公司，可以重点讲 SOPH，但必须明确它目前只是小仓位观察，不是已经验证的长期赢家。

### “为什么相信这些分数？”

不要求 Peter 相信一个黑箱总分。每一道 Serenity 门槛都能回到 SEC 原文、支持证据、反证和缺口。估值、价格和研究证据分开显示。

### “预测准确吗？”

尚未证明。FDA 拒批严重度这一项表现出区分力；整体股票选择和纸面组合仍没有足够证据跑赢 XBI。

### “为什么不直接问 ChatGPT？”

ChatGPT 给一次性答案；这个系统每天监控、保存证据、冻结判断、根据事件局部重审，并用未来数据检验旧判断。

### “为什么不自动下单？”

系统仍处于验证阶段，而且 AI 医疗小盘股存在临床、融资、稀释和跳空风险。自动执行会把研究误差直接变成真实损失，因此所有订单必须人工批准。

### “LinkedIn 为什么不是全自动？”

有非官方开源爬虫，但不稳定并可能违反 LinkedIn 条款。系统从 SEC、官网、论文、专利、新闻和会议自动发现人物变化，LinkedIn 只作为人工核验层。

## 会议前两天的升级计划

> 2026-12-07 状态：前三项已完成，并已打包为 `outputs/demo-backups/serenity-demo-2026-12-07.zip`。页面与数字核对记录见 `dashboard/demo-2026-12-07/QA.md`。

### 第一优先：准备一个稳定、可信的演示版本

1. 冻结一份 `2026-12-07` 演示快照，现场不依赖重新跑完整流水线。
2. 检查英文、中文页面以及所有 SEC、FDA、Form D 链接是否能打开。
3. 把首页数字与状态文件逐项核对，尤其是 12 家 research-ready、1+5 张纸面单和 5% 总仓位。
4. 准备断网备用版：本地 HTML、截图和本文件。

完成标准：Peter 不需要等待模型运行，也不会因为当天数据变化而看到前后矛盾。

### 第二优先：做一张 SOPH 决策卡

决策卡只放六项：

1. 为什么被发现。
2. Serenity 哪些门槛通过、哪些仍不足。
3. 三条最重要的 SEC 原文。
4. 当前价格、限价和安全底线。
5. 下一催化剂。
6. 什么事实出现时必须放弃论点。

完成标准：Peter 在一分钟内可以理解“为什么研究、为什么现在只给试探仓”。

### 第三优先：把验证结果做成一张图

同一张图显示：

- FDA heavy rejection：12 个月中位数落后 XBI 19.8%。
- FDA light rejection：落后约 2.1%。
- Serenity research-ready 相对 watch 的中位数差。
- 两组均未跑赢 XBI，置信区间跨 0。
- 纸面组合只有 9 个交易日。

完成标准：同时展示有效发现与失败结果，不让演示看起来像只挑好结果。

### 第四优先：人工补 3 条可冻结的专家观点

只使用本人文章、采访、播客文字稿或机构原文。每条记录发布日期、公司、方向、理由和期限。如果找不到合格原文，就保持 0，不用媒体转述凑数。

完成标准：建立对标示例，不要求两天内形成胜率结论。

### 第五优先：演示“变化不是事件”的防误报能力

把 ODTX 案例整理成三行：

```text
官网删除 IRAK4 项目
→ 对照最新 10-Q，文件此前已经不再提及
→ 标记为“文件已反映”，不触发新的投资结论
```

完成标准：解释为什么该系统比单纯的 changedetection.io 或新闻提醒更有价值。

## 两天内不建议做的事

- 不连接真实券商。
- 不为了让结果好看而修改历史评分规则。
- 不宣称已经能预测长期赢家。
- 不部署违规的 LinkedIn 自动抓取。
- 不在会议前重写整套估值模型。
- 不现场运行完整每日流程；只展示已生成结果和一个很短的局部演示。

## 最后的核心信息

当前版本已经证明它能把分散信息整理成可追溯的研究决策，并能主动发现和纠正部分误报。它还没有证明能够稳定跑赢市场。下一阶段的重点不是增加更多信号，而是积累冻结样本、完善历史盲测，并找出哪些信号真正具有增量预测价值。
