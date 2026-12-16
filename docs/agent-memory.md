# 共享记忆：Claude 与 Codex

这份文件是两个代理共用的项目记忆。Codex 从 AGENTS.md 读到它，Claude 从 CLAUDE.md 读到它。
谁做出新的长期决定，就在“决定记录”里加一行，写上日期和是谁定的。不要写入任何邮箱、API key 或 SEC 联系方式。

## 项目
- AI 医疗投资研究代理，给 Peter 用。只做纸面交易：系统只生成下单建议，每一张都要人工批准，不连接券商。
- 网页：英文 dashboard/dist/top5.html，中文 dashboard/dist/top5.zh.html（由 scripts/translate_page.py 生成）。
- 给 Peter 的一页演示简报：dashboard/dist/brief.html，由 scripts/build_peter_brief.py 按当天数据填 docs/templates/peter-brief.html，每日脚本最后生成。
- 用户希望用中文汇报。

## 硬规则
1. **Serenity 门槛只按原文评分。** 模型只摘录带引文的事实，由代码按 scripts/serenity_evidence_review.py 里 GATES 的规则文字判分。模型不能自己给门槛打 pass。引文必须在原文里核实（prepare_claude_review.locate），且至少 20 个字符。
2. **SEC 联系方式和 USPTO key 只放在命令行环境变量里**（SEC_USER_AGENT=… / USPTO_API_KEY=…），绝不写进文件、缓存或 git。每日脚本没有 SEC_USER_AGENT 就会停下，不会覆盖已有结果。
3. 不处理 ANTHROPIC_API_KEY；不调用需要付费 API key 的服务。
4. 读取下载文件的 Python 要用 `-I` 运行。
5. 只提交、推送用户要求的内容；Claude 的改动和 Codex 的改动分开提交，提交说明写明是谁的改动。
6. 深审队列只收 AI 公司。新药公司（因 IND 或大药厂合作进入的）留在信号页面，不进队列。
7. TradingAgents 默认关闭（RUN_TRADINGAGENTS_FULL_REVIEW=1 才会运行）。
8. 主目录始终留在 serenity-signals-backtest 分支，不要在这里新建分支或切换分支（流水线和 Claude 的提交都在这个目录里进行）。需要独立分支时，另开一个 git worktree，例如 ../x20-wps-people-signals。

## 分工
- **Claude**：运行每日研究（AGENT_MODE=deep，命令行里带 SEC 联系方式），按规则重评门槛，重建并发布网页，提交并推送。
- **Codex**：在 "Serenity Trade" 会话里接活。任务写在 state/codex-task-inbox.md，结果写到 state/codex-task-results.md。
  Codex 的沙盒不能写 .git，所以由 Claude 代它提交，并标明是 Codex 的改动。
- 同一时间只能有一个进程写 state/serenity-claude-citations.json：各重评脚本都是整份读入、整份写回。流水线运行期间，不要再跑另一条流水线。

## 常用命令
- 测试：`PYTHONPATH=scripts python3 -m pytest -q -p no:cacheprovider scripts/tests`
- 重建：prepare_claude_review.py → finalize_codex_serenity.sh state/serenity-claude-response.json → serenity_review_status.py → build_top5_brief.py → order_tickets.py → candidate_filter.py --no-model → data_freshness.py → build_top5_brief.py → translate_page.py
- 门槛重评脚本（模型只摘事实）：claude_customer_review.py、claude_management_review.py --proxy、claude_chain_review.py、claude_control_review.py、claude_counter_review.py

## 决定记录
- 2026-12-11 Peter、用户、Codex：Peter 的 benchmark 目标定义为“我们的最高优先候选中，有哪些也被顶级专业生命科学基金独立选中”。实现顺序固定为先按 Serenity 证据和估值排名、再匹配 SEC 13F/13D/13G；基金重合只作 conviction overlay，不提高 Serenity 分数、不改变排名、不自动触发下单。主网页和 Peter 一页简报显示逐股基金匹配及 SEC 链接。
- 2026-12-11 用户、Codex：业界 benchmark 不再只限原演示配置中的 5 家基金；13D/13G 采用机构持仓代理已标记的专业生命科学基金，13F 采用 fund_13f.py 的人工策展基金宇宙。历史回填按基金拆分，但因当前样本只覆盖仍上市公司，达到门槛者仅称“历史候选”，必须经过之后的独立留出期才可成为正式合格 benchmark。
- 2026-12-11 用户、Codex：业界投资人对标采用预注册资格门槛。投资人需至少 20 个成熟的 120 交易日个股判断、方向调整后超额 XBI 为正且命中率不低于 50%，才称为正式 benchmark；与 Agent 选中同股只算独立交叉验证，不算预测能力证明，事后重合与漏选必须单列。
- 2026-11-25 用户：深审队列只收 AI 公司。
- 2026-11-26 Claude：每日脚本没有 SEC_USER_AGENT 就停止；TradingAgents 默认关闭。
- 2026-11-26 Claude：卡脖子证据和多环节控制改为按规则重评；所有 claude -p 调用改走 scripts/claude_cli.py（超时后整个进程组一起结束）。
- 2026-11-27 用户：Codex 的 serenity-trade 自动任务改成派活通道，不再跑每日脚本、不再打分；Codex 的改动由 Claude 代为提交并标明。
- 2026-11-27 Codex 审查、Claude 修复：market_share 必须挨着 market 或 share；相连的两个环节，引文要相距 400 个字符以内；只有一条点名协议也要保留。
- 2026-11-27 Codex：多环节控制还必须由原文绑定到同一具体产品/平台/工作流，并按两段引文的实际间隔而不是起点距离计算；已终止协议保留作反证，但点名关系召回时排在有效关系之后。
- 2026-11-27 Codex T1 复核、Claude 修复：市场份额只认两种证据，一是带份额语义的百分比，二是明确的排名；独家许可（exclusive license）不算唯一供应；供应链的点名关系补上 depend on / supplied by / purchase from 等写法。
- 2026-11-27 Codex：瓶颈证据必须区分方向；只有市场或客户依赖该公司（company_controls）才能支持门槛，公司依赖单一供应商、许可方、平台或付款方（company_depends）一律作为反证，不能通过瓶颈门槛。
- 2026-11-27 Codex T2、Claude 复核：卡脖子证据区分方向，只有"市场依赖本公司"（company_controls）才能支持门槛，"公司依赖别人"计入反证；多环节控制要求两个相邻环节属于同一产品、来自同一段落，引文间隔 ≤ 400 字符；已终止的协议在选段落时排在仍有效的关系之后。
- 2026-11-27 Claude：Codex 做 T2 时把主目录切到了 codex/t1-followup-hardening，导致 Claude 的提交落到新分支、推送失败；已把原分支快进到同一提交并切回。由此定下硬规则第 8 条。
- 2026-11-27 Claude：全局 git 配置 core.autocrlf=true，会在工作区里把文件改成 CRLF，导致 sh 读不了每日脚本。本仓库已单独设为 core.autocrlf=input。改完 shell 脚本先跑一次 sh -n run-daily-investment-agent.sh。
- 2026-11-27 Claude：把 Codex 的关键人物信号追踪（4e6ff69，people_signal_tracker.py）合并进主分支，提交为 933c06a。它只生成人工复核队列，不改动门槛。
- 2026-11-27 用户：门槛一律按 Serenity 原文判。财报门槛只要有支持论点的标明日期的实际结果就 pass，反向结果记为反证、不拦门槛；去掉导入时"带反证就降级"的全局规则（只有反方门槛的原文提到反证）。
- 2026-11-28 Claude：外国公司（20-F/40-F）不提交季度高管认证，治理门槛以最新年报名单为准。有核实过的年报原文点名 CFO、并有核实过的原文点名 CEO，就算领导层在任，由代码判断；离职或空缺仍由"继任未定"拦住。治理重评改为读取最近 3 份 6-K。
- 2026-11-28 Codex：公开大 V 对标新增自动发现、人工逐字核验队列；没有公司映射和原文时不推断观点方向。已有 13F 专业基金持仓正式并入 opinion benchmark，与 13D/13G 分栏且不作为买入信号。
- 2026-11-28 Claude：按 Peter 的阶段术语，8-K 抽取新增"首位患者入组"，IND 抽取新增"动物证据"字段；有首位患者入组的药物开发公司也进入小盘股名单。docs/peter-requirements.md 的状态表更新到 11-28。基金行为组对比交给 Codex 做（T4）。
- 2026-11-29 Claude：接入行业会议信号（scripts/conference_signals.py）：从公司自己的 8-K 新闻稿里找 JPM、ASH、ASCO、AACR、ESMO、SABCS、RSNA、BIO 等会议，按全名匹配核心人物，不用模型。fund_vs_serenity.py 改用预测记录库里逐日冻结的 Serenity 评级来配对。
- 2026-11-29 Claude：会议信号补充新闻通稿来源，按公司全称（单个常见词不算）和会议缩写（ASH、SABCS、RSNA 等）匹配标题，标为"未经 SEC 文件核实"；同一公司、同一会议已有 8-K 记录时不重复收。
- 2026-12-01 Claude：深审队列里不在排名名单的公司也生成下单建议（order_tickets.queue_rows），区间来自情景模型或可用 rNPV，规则不变。10 亿以下的 AI 公司现在只有 SOPH 可下单；候选池扩大交给 Codex（T5）。
- 2026-12-01 Claude：平台型药企（rNPV 标为 platform）改用净现金法定价：限价 = 每股净现金，底线 = 扣除两年现金消耗后的每股现金，单资产 rNPV 只作参考。CARL 的深度折价查下来不是坏消息，而是模型给器械公司套用了 AI 同行 8.6 倍市销率；待改为器械同行倍数。
- 2026-12-01 Claude（按 Codex 的演示前清单）：首页加"潜力、证据、价格"三栏总表，说明排名不等于买入顺序；所有买入和试探仓标注"仅为纸面模拟建仓，需人工批准"；新增"10 亿美元以下早期机会"小节（阶段、里程碑、专业基金、现金跑道、催化剂、失败风险）；Markdown 报告按总排名排序。
- 2026-12-01 Claude：总表和 10 亿以下小节标上来源和日期（门槛审查日期、收盘价日期、8-K/13F/10-Q 链接），并写明"这些数字目前都还没有经过人工核对"。组合风险（T6）和历史回放补案例（T7）交给 Codex。
- 2026-12-01 Claude：第三方文章的事件关键词必须出现在公司名前后约 300 字符内，才算关于这家公司的重大事件（NVIDIA 新闻稿把 SDGR 列为兼容软件，却触发了合作、治理复核）；公司自己的公告和 SEC 文件仍按全文判断。供应链选段落时，点名协议的权重提到付款方提及的 3 倍。
- 2026-12-01 Claude：每次运行后都要核对 research-ready 名单的变化。模型每次摘录的原文不同，同一条规则下，门槛结果可能来回翻（11-30 CBLL 供应链掉回 partial、GRAL 升到 pass）。组合风险报告（Codex T6）已接入每日脚本和网页。
- 2026-12-01 Claude：门槛证据沿用（prepare_claude_review.carry_forward）：上次核实过的原文，只要来源文件仍是当前最新文件、且原文还能逐字找到，就和本次摘录合并后再按规则判分，理由里注明沿用条数。已用于供应链（从下次重评起开始积累）和卡脖子、多环节控制。目的是让门槛只随文件更新或证据消失而变化，不随模型这次读了哪些段落而变化。
- 2026-12-01 Claude：客户门槛也加上证据沿用（采用、合作分开存储）。治理门槛不沿用：它判断的是领导层现状，旧原文可能掩盖新变动。盲测补 120 日收益和最大回撤交给 Codex（T8）。
- 2026-12-01 Claude：演示简报改为每天自动生成，数字全部取自当天数据，"排名第一为什么不是买入"那句也按当天动作自动写。
- 2026-12-01 Codex T8、Claude 复核：盲测加 120 日、持有期最大回撤（最多为 0）和未命中样本的同期事件；benchmark_outcomes 只加列、改为 INSERT OR IGNORE，已冻结的收益不会被重算。已在数据库副本上验证旧数据不变。
- 2026-12-01 Claude 更正：我们覆盖的器械公司（ISRG 12.8、CBLL 8.7、CARL 5.7、GEHC 1.7）中位数和 AI 同行几乎一样，换成它们不会改变 CARL 的限价。真正可比的脊柱和骨科同行是 1–5 倍（GMED 3.1、SIBN 5.2、SYK 4.6、ZBH 2.3、ATEC 1.3），CARL 按过去 12 个月收入已是 7.8 倍，比它们贵。所以 CARL 并不便宜，"深度折价"来自 8.6 倍的基准假设。
- 2026-12-01 用户：器械公司的倍数暂不改，写明风险；等某家器械公司接近买入区间时，再为它单独配一组可比公司。
- 2026-12-01 Claude：每日变化报告（scripts/daily_changes.py）：每次运行保存快照（state/daily-snapshots/），和上一次比较 research-ready 进出、下单动作、门槛翻转、限价变动超过 5%，显示在网页顶部和简报里。基线是 11-30 的备份。
- 2026-12-01 Claude：每日上市观察（scripts/ipo_watch.py）：近 180 天 S-1/F-1/424B4 和 SPAC 合并 8-K 里用第一人称描述自家 AI 产品的医疗公司，注明是否已上市（按 CIK 查 SEC 代码表）。同时修正 universe_sources 的上市来源：S-1 上没有股票代码，以前所有 IPO 都在这一步被丢掉了。新发现的公司要先做 Serenity 审查才能进候选过滤器，而这一步在每日脚本里默认关闭（RUN_CLAUDE_SERENITY_REVIEW=0），待用户决定是否开启。
- 2026-12-01 用户：打开新公司的 Serenity 审查，每次 deep 运行最多 3 家（SERENITY_NEW_MAX）；上市观察里已上市的公司排在审查队列最前面。候选过滤器：新上市公司从 SEC 代码表取全名；诊断研究没有药物阶段也算注册临床研究；没有细分领域时按 AI 用途补；出现在 AI 筛选或上市观察里的公司按 AI 公司处理；深审队列在前 15 家之外，给还没按规则重评过的新公司留 3 个位置。
- 2026-12-01 Claude：深审队列里还没写过 Serenity 备忘录的新公司，每日脚本先补备忘录（每次最多 3 家），再做按规则的门槛重评。IAM、FRNM、PBLS 已重评，IAM 和 GRAL 进入 research-ready；IAM 现价远高于限价，动作是等待。
- 2026-12-02 Claude：卡脖子证据的"唯一供应"不认所有权措辞（sole and exclusive property、sole discretion 等）；SOPH 因"Insights 是我们唯一且独有的财产"被误判 pass，已按存量证据改回 partial。
- 2026-12-02 Claude（按 12-01 用户决定）：CARL 进入买入区间后改用自己的可比公司（scripts/peer_multiples.py，GMED/SIBN/SYK/ZBH/ATEC，市值÷过去 12 个月收入，每日刷新）：基准=可比中位数、乐观=上四分位、悲观=Damodaran 行业与可比中位数取低。至少 3 家可比才生效，否则退回 AI 同行。CARL 限价 $30.34 → $16.38，等待。
- 2026-12-02 Claude：深审队列里没有 5 年情景模型的非药物公司（如 FRNM：收入是一次性 1.8 亿美元里程碑，服务收入每年约 400 万）用净现金法定价（rnpv_valuation.net_cash_rows），里程碑和分成不计价；新上市、不在财务表里的公司从 SEC XBRL 取股数和现金（sec_inputs）。修正 small_cap_stage.prices 单个代码取不到价格；candidate_filter 缺 yfinance 时报警（手动重建要用 ai-fund-lab/.venv/bin/python）。
- 2026-12-02 Claude：每日变化报告、网页和简报新增"接近买入区间"：等待中、现价高出限价不到 20% 的公司，附上次的差距。它是状态提示，不算变化，不影响"无变化"的判断。
- 2026-12-02 Claude：卡脖子证据里，公司自己的专利、版权、商业秘密（"we rely on unpatented trade secrets"、"we owned 40 patents"）算公司自己的保护（最多 partial），不再被"we rely"规则误判为依赖别人；授权进来的仍算依赖。SDGR 因此从 unknown 回到 partial。T10 历史回测名单已生成（15/33/29 家，含后来退市公司）。
- 2026-12-03 Claude：事件监控的别名只放公司名和产品名，不放行业术语。CERT 的别名原来含 "biosimulation" 和 "model-informed drug development"，FDA 更新 MIDD 项目页被当成"公司名称直接匹配"，打开复核、把 CERT 试探仓改成了等待；已改为 Certara、Simcyp。
- 2026-12-03 用户问 changedetection.io 是否继续：Claude 建议不部署常驻服务，改由 Codex 做轻量版官网页面监控（scripts/page_watch.py，T14），已加入每日脚本（python3 -I），先只报告变化，观察几天噪音后再接入事件复核。Codex T11–T14 已合并。手动重建：SEC_USER_AGENT=… sh scripts/rebuild_pages.sh [--from tickets]。门槛历史回测里，AI 是"核心"或"功能"都算 AI 医疗（模型对同一公司的 core/feature 标签逐年来回变）。
- 2026-12-05 Claude：官网页面监控第一条真实变化：ODTX 管线页删掉 IRAK4 Scaffolding Inhibitor，TSLP/IL-33 改名 OD-004；11-04 的 10-Q 已不提 IRAK4，所以是网站补上文件已有的信息，不算新事件。门槛回测里"非医疗的 AI 公司"（NVDA、MTTR 等，AI 用途为 other）单独分组、不作对照，基准是 XBI，先看中位数。
- 2026-12-05 Claude（按 Codex T18 审查修复）：净现金法扣除有息负债（rnpv_valuation.debt_m，取 SEC 债务科目最大值，不累加）；现金消耗未知时不算底线（不再当作 0）；非药物公司的净现金区间也适用"现金不足 6 个月不下单"；回测里 AI 检查没拿到答案记为 incomplete（不记成非 AI）；卡脖子：含 license 字样的专利句不改判为自有，唯一供应按分句判断。page_watch 在 -I 下显式加入 scripts/ 目录以做文件核对；delisted_prices 用系统证书。
- 2026-12-05 用户：耗额度的工作先分给 Codex。Claude：模型摘录可改由 Codex 执行（Codex T20，scripts/claude_cli.py，EXTRACT_BACKEND=claude|codex|auto）；每日脚本默认 auto（先用 Claude，额度用完自动换 Codex）；门槛历史回测剩余部分用 codex。规则不变：模型只摘录引文，代码逐字核对并按规则判分。换模型后头几天留意每日变化里的门槛翻转。
- 2026-12-05 Claude：Serenity 门槛历史回测完成（outputs/gate-backtest.md）：research-ready 29、watch 16（3 个时点合计）；两组都大幅跑输 XBI；research-ready 中位数比 watch 高 24/31/15 个百分点（1/2/3 年），90% 区间都跨 0。门槛只作研究排序，不作为买入信号；买入仍以价格区间为准。
- 2026-12-05 Claude：稀释率改用 SEC 股数校准（calibrate_dilution.py，Codex T21/T22），只用于有上市后自身历史的公司；年轻的烧钱公司（GRAL、CBLL、CARL、HTFL、CAI、TEM）沿用人工设定，等有基于现金消耗的规则再换。限价变化：SOPH +15%、SDGR +5%、CERT +5%、GH -8%、RDNT -18%、NTRA -19%、OABI -26%；SOPH 现价低于新安全底线，按规则从模拟买入改为模拟试探仓。退出倍数历史检验：2020–2025 同行市销率中位数 6.9–8.5 倍，今天 8.6 倍接近历史，不改。
- 2026-12-07 Claude：烧钱公司（上市不足 2 年、经营现金流为负）的稀释率 = 5 年资金缺口 ÷ 市值 + 近 4 季股权激励 ÷ 市值（Codex T24/T28）；只算资金缺口的旧版本不采用（TEM 会变成 0%）。限价：TEM +6%、HTFL +10%、CBLL +3%、CARL -1%、GRAL -13%，动作不变。跌破安全底线的单子附 20/60 交易日个股、XBI、同行涨跌和近 45 天 8-K/6-K、新闻（窗口要盖住季报：CAI、SDGR、CERT 的下跌都始于 11 月初的 Q3 财报）。
- 2026-12-07 Claude：Form D 私募雷达（Codex T23）原来把 SEC 联系方式发给了 DuckDuckGo 和公司官网；已改为只有 SEC 请求带联系方式，其他网站用通用客户端名（form_d_radar.WEB_AGENT），并加测试。官网查询超时 8 秒、8 线程并行，已处理的文件按 accession 缓存在 state/form-d-cache.json，每日只处理新文件。以后凡是访问非 SEC 网站的脚本，都不得传入 SEC_USER_AGENT。
- 2026-12-07 Claude：冻结评级账本 11-02 才开始，之前的基金信号没有当时的 Serenity 评级。新增 scripts/fund_signal_regrade.py：只用信号日当天或之前的 10-K/10-Q，按门槛回测同一套规则（Codex 后端摘录、代码判分）事后重算，fund_vs_serenity 单列为"历史重评"，不并入事前配对，也不用今天的评级回填。52 条：research-ready 9、watch 13、非 AI 医疗 25、外国公司无 10-K 5；配对数 8 → 8+27。一次性补齐，不进每日脚本（新信号已有冻结评级）。AUGX（$2.35）、Asensus（$0.35）的现金收购价已按 8-K 原文填入回测。
- 2026-12-07 Claude（会前）：跌破安全底线的单子自动从季报 8-K/6-K 的 EX-99 原文抽全年指引方向（order_tickets.guidance_from_text，只按措辞，逐字引用）：CAI、SDGR 上调，SOPH 指引上沿，CERT 收窄；简报的"跌破底线"一条改为按当天数据生成（原来写死的"CAI 期间没有公告"是错的）。Form D 关联人与我们追踪的核心人物按全名对接（new_company_funding.tracked_person，同名需人工确认）：Pathos AI（已售 2.38 亿美元）的董事里有 TEM 的 Eric Lefkofsky 和 Ryan Fukushima。翻译支持 {n:K} 换序（IAM/IRD 数字错位已修）。Codex T32 把 5000 万–3 亿美元的 AI 医疗公司纳入筛选：10 家微盘过了一遍，没有一家过硬过滤（6 家 AI 只是功能，HYPR 成交额 34 万不够，IBIO 有退市风险）。
- 2026-12-07 Claude：下单就绪度。Codex T34–T37：下单前第二来源核对（ticket_verification：价格 yfinance vs Nasdaq，股数、现金、收入 vs SEC XBRL，同口径、期末日期不同或数据超过 150 天或单位差 50 倍时只标"无法核对"）；人工审批台账（approve_order.py → outputs/order-approvals.jsonl，只追加）、可照着下单的订单单子（order_sheet.py，股数、限价单、5 个交易日有效、下单前检查）、"已批准组合"（只执行有批准记录的单子，两种组合都计 10 个基点滑点和 1 美元佣金）；认错条件每日检查（invalidation_monitor.py）。三步已接入每日脚本和 rebuild_pages.sh，简报新增"离真实下单还差什么"。离真实下单的硬差距是业绩记录（纸面组合 9/60 个交易日），以及按规则不连接券商、由人批准后自己下单。TEM 的"现金"854 百万里有 259 百万是有价权益证券，口径待讨论。
- 2026-12-07 用户：真实下单采用"人工下单"——硬规则不变（不连接券商、不自动下单、每张单子人工批准），系统负责单子、下单前实时检查（pretrade_check.py）、成交登记（record_fill.py → outputs/real-fills.jsonl）和真实持仓盈亏（real_portfolio.py），人在券商手动下单（Codex T38）。
- 2026-12-07 Claude：净负债逐家按 10-Q/6-K 资产负债表核实（之前 TEM 写 0、RDNT 按比率估、SOPH 漏了借款）：TEM 可转债 11.749 亿 − 现金和受限现金 5.952 亿 = 5.797 亿（有价权益证券 2.592 亿不算现金）；SOPH 现金 9370 万 − Perceptive 借款 4810 万；RDNT 净负债 5.80 亿 + 少数股东权益 3.156 亿（账面）= 8.956 亿；SDGR、HTFL、CBLL 核实无有息负债。限价：TEM $70.06→$68.41、SOPH $9.54→$9.25、RDNT $48.33→$45.21，动作都不变。rebuild_pages.sh 全量重建现在先重算情景模型（改了估值输入才会生效）。
- 2026-12-08 Claude：回测"指引上调但股价大跌"（scripts/guidance_drop_backtest.py，SEC 全文检索 2021–2025 医疗公司 2.02 季报 8-K，逐份按 order_tickets.guidance_from_text 确认"上调"，1075 次，有股价 942 次）：上调后 20 个交易日相对 XBI 跌 15% 以上的 109 次，之后 12 个月中位超额 -15.1%（90% 区间 -23.8% 至 -3.1%，不跨 0），只有 41% 跑赢；没大跌组 -9.2%。不是机会，跌破底线后只给试探仓、不抄底加仓的规则保留；简报对 CAI、SDGR 自动加这条提示。新增前瞻事件日历（scripts/event_calendar.py：市场日历财报日、公司 8-K 原文里的 PDUFA/数据读出/大会日期、ClinicalTrials.gov 主要完成日），接入每日脚本和简报。Codex 为 12-09 会议做的冻结演示（dashboard/demo-2026-12-07/）和会议稿已提交，zip 备份不进 git。
- 2026-12-08 Claude：Form D 有线索的私募公司（核心人物、强匹配科学家、名字带 AI）每天查 SEC 有没有 S-1/F-1/424B4/8-A，递交了就在报告和简报里标出。新增每周英文纯文本摘要（scripts/weekly_digest.py → outputs/weekly-digest.txt，每天重建）：本周变化、当前单子（含跌破底线和指引方向）、回测提示、未来两周事件、私募新公司、需要 Peter 决定的事；系统不发邮件，由用户复制发送。中文会议口语稿在 outputs/peter-meeting-script-zh.md。
- 2026-12-08 Claude：上调指引事件按之后 20 日走势分档（942 次，基准：全部上调事件 12 个月中位 -10%）：大跌 15%+ 为 -15%，小涨 0–15% 为 -4%（最好），大涨 15%+ 为 -22%（90% 区间 -30% 至 -12%，比基准明显差）。新增追涨提醒（order_tickets.chase_check）：买入或等待的单子，上调指引后 20 日相对 XBI 涨 15% 以上时提醒不要追涨，只提醒、不改动作；首例 CARL（+73%）。
- 2026-12-08 Claude：纸面组合按真实限价单成交：开盘价不高于限价就按开盘价加 10 个基点成交（不超过限价），开盘高于限价、但当日最低价碰到限价就按限价成交，否则不成交（12-03 SDGR 原来按 $28.54 成交，高于限价 $27.93）；持仓偏离目标不到 25% 不调仓；已持有的股票转为"等待"后最多持有 5 个建议日、不加仓，再等待才卖（SDGR 12-01、CERT 12-03 都是临时提醒，一两天后恢复）。成交笔数 47 → 6。真实持仓按同一规则每天给出动作（卖出、认错复核、减仓、持有不加仓、加仓）。
- 2026-12-08 Claude：SEC 新文件提醒（scripts/filing_alerts.py）：单子和真实持仓公司，按表格类型和 8-K 条目分级，季报读原文判断指引方向，下调即为"高"；接入每日脚本、周报、每日变化、网页和简报，会话期间工作日每小时补查。指引方向规则修正：方向词必须在"指引"80 个字符内，不认 lower end、share count、borrowing 等固定说法，费用、亏损类指引不算方向，收入优先于 EPS。原规则抽查 20 条"下调"只有约 7 条是真的。
- 2026-12-08 Claude 更正：用修正后的指引方向规则重跑回测。上调 912 次（有股价 911），全部上调 12 个月中位 -8%；上调后 20 日大跌 15% 以上 93 次，中位 -7%（90% 区间 -18% 至 +3%），和基准差不多（之前的 -15% 部分来自误判）：没有证据说明是机会，试探仓规则不变，措辞改为"没有证据是机会"。上调后大涨 15% 以上约 198 次，中位 -19%（-28% 至 -12%），仍明显差于基准，追涨提醒保留。下调 54 次（有股价 46）：公告反应中位 -5.8%，之后一年 -12%，与上调对照区间重叠，认错规则只作复核、不算止损。简报、周报和会议稿里的回测数字都改为从结果文件生成。
- 2026-12-08 Claude（按 Codex T40/T42 审查）：指引规则再收紧（否定、季度、支出类、跨分句不算；读取新旧区间对比），回测再跑：上调 983 次（有股价 866），全部上调 12 个月中位 -7%；大跌 15% 以上 85 次 -4%（与基准无差别）；大涨 15% 以上约 188 次 -17%（-27% 至 -8%，仍明显差）；下调 51 次（有股价 45）公告反应 -5%。结论不变。纸面组合在没有当日最低价时，成交价也不超过限价。
- 2026-12-08 Claude（按 Codex T43 抽查：下调 26/30、上调 28/30 判对）：撤回指引单列为 withdrawn（认错监控标需人工、文件提醒标高），融资 raised $、杠杆率、分析师提问不再算方向。回测再跑：大跌组 83 次 -3%、基准 -7%、大涨组 192 次 -17%、下调 43 次公告反应 -6.6%，结论不变。
- 2026-12-08 Claude（用户问管理层变化有没有强调）：新增 scripts/management_changes.py，把 8-K 5.02 原文（谁走谁来、什么职务）、Form 3（新任高管或董事首次申报；同日 3 份以上视为上市批量，不算）、官网管理层页面合并成一张表，CEO/CFO/总裁离任或临时 CEO/CFO 为"高"，分部 CEO 不算公司 CEO；股权激励条款、签名栏等不算。接入每日脚本、每日变化、首页、简报和周报。现有 16 条：HNGE 总裁离任（高），SOPH 新首席增长官，HTFL 官网新首席科学官。
- 2026-12-08 Claude：离任背景核查（按 Peter 的清单）：每条 8-K 离任按措辞判断退休/辞职/解职、立即生效还是提前宣布、继任安排（已有/临时/正在找）、是否声明无分歧；前后 30 天的季报、融资（424B/S-3/S-1）、重组、减值、退市通知、财报延迟；180 天内多人离任；离任者是否创始人或核心科学家（key-people 名单）；前后 30 天 Form 4 公开市场买卖（10b5-1 和为缴税卖出单列）。结论只分"像有序交接/需复核/需重点复核"，是复核优先级，不是对公司的判断。管理层门槛重评改为也读 management-changes（覆盖全部单子和深审公司，不只雷达里的 16 家），management_changes 移到每日脚本前段。HNGE：有序迹象 3 条，但 22 笔未注明计划的内部人卖出，需重点复核。
- 2026-12-08 Claude（参考公开项目：BioCatalystFeed 读 NIH RePORTER 和 openFDA，edgartools 等 Form 4 解析器读 10b5-1 勾选框）：新增 scripts/nih_sbir.py（NIH SBIR/STTR 里 AI 医疗小公司的政府资助，三个财年 217 家、二期 107 家，与 Form D、核心人物对接，进简报"新公司"一节）和 scripts/fda_recalls.py（openFDA 器械和药品召回，按公司名匹配，一级召回进认错检查"需人工"、每日变化和周报；目前 ISRG 一级 1 条、GEHC 二级 12 条）。Form 4 改为直接读 aff10b5One 勾选框。两个外部接口都只发通用客户端名，不发 SEC 联系方式。
- 2026-12-08 Claude（Codex T41 写代码、Claude 联网运行）：首位患者给药回测（outputs/first-patient-backtest.md）：875 次事件、有股价 659 次，公告反应中位 -0.7%，之后 12 个月中位 -29%，同公司随机日期 -31%，各期限区间重叠，分期、分市值都一样。结论：首位患者给药只作阶段标记，不作买入信号；小盘股名单的阶段分类不变。
- 2026-12-08 Claude：订单单子加波动参考（参考开源 ai-hedge-fund 的风控代理）：60 日年化波动，按单只股票年波动风险不超过账户 0.5% 给出参考上限，只作参考、单子不变（TEM 89%、SDGR 107%，参考上限都低于单子金额）。门槛历史回测和基金信号历史重评的报告加上前视偏差说明（Look-Ahead-Bench）。
- 2026-12-08 Claude（参考 deflated-sharpe / pypbo 等回测过拟合工具）：新增回测总账（scripts/backtest_ledger.py）：19 个假设统一用置换检验或 z 检验算 p 值，再做 Benjamini-Hochberg 校正（错误发现率 10%）。名义显著 2 个（上调后大涨更差 p=0.012、10% 大股东买入 p=0.043），校正后 0 个站得住；拒批信 heavy vs light p=0.37。所有对外说法改为"方向一致、校正后不显著，只作提醒"，规则（不追、不抄底、heavy 拒批信先等待）偏保守，保留。另新增 MIT Project ALPHA 成功率敏感性（scripts/mit_pos_sensitivity.py，Wong-Siah-Lo 2019 Table 2 按治疗领域）：只作参考，下单区间仍用 BIO；会上问 Peter 是否就是这篇 MIT 论文。
- 2026-12-08 Claude（参考开源 Asclepius 的 rNPV 蒙特卡洛）：新增 scripts/rnpv_monte_carlo.py：峰值销售在三档间三角分布、获批概率在 BIO 与 MIT 领域值之间、折现率 10%–14%，每家 5000 次，给 10/50/90 分位和"价值高于现价"比例，只作参考。rnpv_valuation 加 POS_SOURCE 开关（默认 bio；=mit 时按 MIT 治疗领域成功率），等 Peter 确认 MIT 论文后再决定是否切换。周报新增"研究笔记"（回测总账、MIT 对比、蒙特卡洛）。
- 2026-12-08 Claude：离任背景核查回测（scripts/departure_backtest.py，规则判断、不用模型）：2021–2025 医疗公司 CEO/CFO/总裁离任 990 次、有股价 724 次；"需重点复核" 616 次 6 个月中位 -21.2%，"像有序交接" 75 次 -0.5%，进回测总账后（22 个假设）6 个月这一档校正后 p=0.049，是唯一站得住的结论；3、12 个月名义显著、校正后不算。用作持仓风险复核信号，不是买入信号。注意清单太宽（85% 被标为需重点复核）。门槛回测扩到 10 个时点，周额度在打分途中用完（美东 22:30 重置），已打分的保留，重跑会接着打。
- 2026-12-09 Claude（用户要求继续升级离任核查）：离任背景核查改为打分（management_changes.assess）：退市通知/破产/财报不可依赖 +3，财报延迟 +2，融资、立即或两周内生效、临时接任、正在找继任者、被解职、终止协议、重组、减值、特别声明"没有分歧" 各 +1，退休、提前宣布、已有继任、内部人买入各 -1（创始人、科学家、内部人卖出各 +1 为先验，回测测不到）；≤0 低风险（像有序交接）、1–2 中风险（需复核）、≥3 高风险（需重点复核）。权重只用 2021–2023 定，2024–2025 检验。全样本 724 次：6 个月 -6%/-19%/-33%，12 个月 -14%/-25%/-50%；检验期高风险 vs 低风险 3 个月 p=0.002、6 个月 p=0.014，回测总账校正后都站得住；"没有分歧"原来当缓和信号，数据显示更差，改为 +1。追涨提醒在总账里边缘通过（校正后 0.08）。
- 2026-12-09 用户：每日运行的模型摘录可以交给 Codex（定时任务带 EXTRACT_BACKEND=codex），Claude 额度留给门槛回测等工作；新公司审查和备忘录两个脚本直接调用 Claude，不受影响。
- 2026-12-09 Claude：门槛历史回测扩到 2019–2023 年 7 个已打分时点（2023 年底、2024、2025 三个时点因用户决定不再消耗额度而未打分，重跑 gate_backtest_grade.py 会接着打）：research-ready 49 家次、watch 25 家次，research-ready 中位数好 11–21 个百分点，统计上不显著，两组都跑输 XBI；中间一度 2 年区间不跨 0，加几家后又跨 0，不稳，不采用。退市价格补到 17 家（5 家有现金对价），原有手工条目保留。12-09 每日运行改用 Codex 摘录，名单和单子无变化。完整中文汇报：outputs/peter-report-2026-12-09-zh.md。
- 2026-12-09 Claude（用户问限价有没有说服力、有没有开源模型）：没有成熟的开源估值模型可直接替换（开源 DCF 工具本质同样是增长 × 倍数假设）。新增限价交叉核对（scripts/valuation_crosscheck.py）：反向 DCF（Rappaport–Mauboussin，价格隐含的 5 年年增长 vs 公司最近增速）、Damodaran 行业倍数下的限价、分析师一致目标价（yfinance）。6 张买入/试探仓单子价格隐含增长都低于实际增速，但换成行业倍数（4–5 倍）后都不再低于限价，现有限价偏宽松；进简报、口语稿和书面汇报。
- 2026-12-09 用户：高管离任单独成一个模块。简报新增"高管离任：按清单打分"一节（规则、三档回测、检验期、现在的离任打分），首页在"管理层变化"后新增同名一节（中英文），口语稿新增"四之二"一段，书面汇报和演示手册同步。
- 2026-12-09 用户确认、Claude 核对 SEC 原文：Pathos AI 的董事 Eric Lefkofsky 就是 Tempus 创始人；联合创始人兼 CEO Ryan Fukushima 自 2015 年 9 月起任 Tempus 首席运营官，Tempus 2025 年 S-1 写明其工资因 Pathos 工作按 75% 折算（Pathos 2023-12 SC TO-T、Tempus 2025-02 S-1）。新增 trend-agent/identity-confirmations.json 记录人工确认的身份匹配（附 SEC 原文），new_company_funding 和简报对已确认的匹配不再显示"需人工确认"。
- 2026-12-09 用户：新开讲稿网页（scripts/build_talk_page.py → dashboard/dist/talk.html）：左边目录只放口语稿各段，每段左栏讲稿、右栏当天数据（复用简报的生成函数），每日运行重建。
- 2026-12-09 用户：讲稿和网页分开。讲稿网页（dashboard/dist/talk.html，同一链接）改为从中文完整页精选的小节，按讲解顺序分 9 组（新公司、药企与临床、资金、人、离任、FDA、价格和下单、生物安全、对标与跟踪），左侧目录只列这些；不放讲稿文字，页面上不出现指向 Peter 本人的说法（名单里其他叫 Peter 的人保留）。
- 2026-12-09 用户：精选页"六、价格和下单"新增"建议买入价是怎么来的"：每张单子的收入基数、增速、退出倍数、净负债与稀释、限价和底线、交叉核对逐项列出并附原文链接（公司财报、Damodaran 增速和市销率、SEC 季报、Yahoo 分析师预期、Nasdaq 行情、Expectations Investing），另列 18 家同行倍数和 2019–2025 历史中位数。
- 2026-12-09 Claude：仓位规则回测（scripts/sizing_backtest.py，下单规则回测的买入信号，等权 vs 现在的规则 vs 波动率反比）：现在的规则（在区间且增速未放缓，76 个信号）1 年 -2.7% vs 等权 -3.8%，3 年 +19.4% vs +17.0%，大亏信号占的仓位 4%/16% vs 6%/20%；波动率反比风险最低但回报更低，波动参考继续只作参考。差距小、样本小，只看方向。
- 2026-12-09 Claude：手动补跑每周一次的 Serenity 审查队列（这次纳入 FDA 器械名单 12 家），审查 12 家新公司；AI 检查后 IRTC、BFLY、XRAY、BRKR、CV 通过硬过滤，BFLY、XRAY、BRKR 进深审队列（新公司 3 个位置），写备忘录并按规则重评后三家都是 watch；没有 5 年情景模型，暂无限价，动作等待。IRTC 通过硬过滤但未排进队列。
- 2026-12-10 Claude（接手 Codex 未完成的 T45）：BFLY、XRAY、BRKR、IRTC 写入 trend-agent/ai-medicine-financials.json（SEC 10-Q XBRL 与季报 EX-99；净负债：XRAY 20.05 亿、BRKR 15.94 亿、IRTC 0.73 亿、BFLY 净现金 1.22 亿），行业归"医疗产品"，XRAY、BRKR 按 GEHC 先例算成熟公司（基准沿用自身倍数）。四家暂不计入同行中位数（加入后中位数会从 8.6 倍变为 8.2 倍，待用户决定）。新限价：BFLY $2.97、BRKR $26.74、IRTC $180.34（现价都高于或尚无备忘录，动作等待）。深审队列加同分规则：有纸面仓位的优先、已在队列的其次（加数据后 HNGE 在 77 分四家并列中被字母序挤出，已修复）。
- 2026-12-10 Claude：门槛历史回测 10 个时点全部打完（2019–2025，research-ready 83 家次/28 家，watch 68 家次/37 家）。同一公司跨时点重复出现，区间改为按公司重抽样，回测总账改为每家公司一个值：1 年 research-ready 中位数好 28 个百分点（90% 区间 7–47），总账校正后 0.089 边缘站得住；2 年好 35 个百分点但校正后不算；3 年无差别。两组都跑输 XBI，watch 缺行情 40 个，7 个时点时还不显著。用法不变：门槛只作研究排序，不作买入信号。
- 2026-12-10 用户：Claude 额度快用完，每日运行改用 Codex 摘录。新公司审查（claude_serenity_review.py）和备忘录（claude_serenity_memo.py）也改走 scripts/claude_cli.py，带 EXTRACT_BACKEND=codex 时同样交给 Codex（之前这两个脚本直接调用 Claude）。规则不变：模型只摘录，代码核对判分。今天的运行前半段（含门槛重评）用 Claude，从 market_validation 起用 Codex 接着跑。
- 2026-12-10 Claude（按 12-01 用户决定）：IRTC 写完备忘录后现价 $105 低于按 AI 同行 8.6 倍算的限价 $180，进入买入区间，因此给它配自己的可比公司（peer_multiples.py：DXCM、PODD、TNDM、BSX，MASI 未取到报价；可穿戴监测和心脏器械，BSX 旗下 Preventice 是直接竞争对手），基准 2.9 倍。限价 $180.34 → $60.11，动作由模拟试探仓改回等待。XRAY、BRKR 重评后不再占新公司位置，按完整度（56、77）排出深审队列；CV、IRTC 进入（Codex 写的备忘录，均为 watch）。
- 2026-12-11 用户/Codex：顶级生物医药基金 benchmark 不降低正式资格门槛（至少 20 个成熟 120 交易日样本、平均方向调整后超额 XBI 为正、命中率至少 50%）。扩大追踪后共有 37 个投资人/基金、249 条披露，其中 111 条有明确方向；8 条已满 120 个交易日、103 条等待成熟，正式合格仍为 0。页面必须同时显示成熟与等待样本，历史回填只能标作候选并须经过独立留出期，不能冒充正式证明。
- 2026-12-12 Codex：投资人 benchmark 将 111 条原始方向披露合并为 107 个独立论点事件（同一投资人、同一股票、同方向的重复披露只算一次；反向才开启新事件），8 个已成熟、99 个等待。新增负对照：research-ready 与顶级基金重合 3/7，其他排名公司 3/8，超几何检验 p=0.622；目前没有证据说明基金重合集中在 Agent 的高排名组，页面不得把重合描述成预测验证。
- 2026-12-12 Codex：模型审查脚本在队列非空但全部审查失败时必须返回非零，主流程因此保留旧门槛，不再把空响应当成功导入。今日嵌套 Codex 因本机 memories SQLite 权限失败，NVDA 新 packet 保持 pending，已有评级未被覆盖。
- 2026-12-13 Codex：Benchmark 新增预注册顶级基金组合（Baker Brothers、Cormorant、Perceptive、RA Capital、RTW），同股票同方向的跨基金披露只算一个公司论点，正式资格仍为 20 个成熟 120 日样本、平均方向调整后超额 XBI 为正且命中率至少 50%。当前 35 个基金事件折叠为 28 个独立论点（7 个跨基金重复、4 个多基金共识），3 个成熟、25 个等待，仍为样本不足。另新增只认事前 Serenity 判断的双方看多/基金单独/方向冲突盲测分组；Agent-only 在接入逐日冻结账本前明确标为不可测，不事后推断。
- 2026-12-13 用户、Codex：Agent-only benchmark 改用周度盲测账本中的事前冻结判断，只查询冻结日已经公开的重点基金披露；后来的基金申报不能重分组。市值、发展阶段、冻结日前 60 日动量和波动率匹配对照从下一次新判断开始只追加冻结，旧判断不使用后来生成的公司画像倒填。20/60/120 日样本成熟前只报告收集进度，不宣称预测有效。
- 2026-12-14 用户、Codex：停止新增所有盲测及匹配对照样本，网页和 Peter 报告不再展示盲测板块。已有盲测账本与结果只作历史审计、不删除；正式验证只比较 XBI、随机/动量基准和预注册专业生命科学基金 benchmark。
- 2026-12-15 用户：盲测以后不再需要，整块删除：blind_test.py、agent_matched_control.py 及其测试、盲测账本和结果（outputs/blind-test*、state/blind-test*）、docs/blind-research-benchmark.md；对标脚本去掉依赖盲测账本的 Agent-only 分组和匹配对照，简报去掉相应一句。正式验证只比较 XBI、随机/动量基准和预注册专业生命科学基金 benchmark。
- 2026-12-15 Claude（用户要求继续升级基金对标）：新增 13F 历史成绩单（scripts/fund_13f_history.py，每周一次接入每日脚本，python3 -I）：26 家专业基金 2018 年以来 821 份 13F、2444 次新建仓（上季未持有、占组合至少 0.5%），从 13F 公开后的第一个收盘价起算 120/252 个交易日相对 XBI。门槛沿用 Codex 预注册的（至少 20 个成熟样本、平均跑赢、命中率至少 50%），2018–2022 定规则、2023 起检验。结果：合计 120 日中位数 -8.2%、跑赢 41%；没有一家基金两段都通过（Great Point、Deerfield、Vivo 规则期通过、检验期没通过）。发行人按名称对今天的 SEC 代码表（简称匹配要求其余词前三个字母一致，避免 Turning Point Therapeutics 误配成 TPB），25% 持仓市值对不上，有幸存者偏差。网页基金对标一节和简报已显示；基金持有我们的公司仍只算印证。
- 2026-12-15 Claude（预注册，看结果之前写下）：13F 强信号回测三条假设，主期限 120 个交易日、对 XBI、2018–2022 定规则 / 2023 起检验，并进回测总账做 BH 校正：(1) 重仓新建：新建仓时占该基金 13F 组合至少 3%；(2) 多家共识：同一报告季度至少 2 家专业基金新建同一只股票，从第二家 13F 公开后起算；(3) 五家顶级基金（Baker、RA、Perceptive、RTW、Cormorant）的新建仓。三组都和"全部新建仓"比（置换检验）。持仓改按 CUSIP 前 6 位认同一发行人，对不上名称的用 OpenFIGI 按 CUSIP 查代码（只发通用客户端名）。
- 2026-12-15 Claude（13F 强信号结果）：持仓改按 CUSIP 前 6 位认发行人、OpenFIGI 补代码后，新建仓 3989 次，有股价 2673 次（33% 查不到，多为退市/被收购）。合计 120 日中位数 -8.4%、跑赢 40%，没有基金两段都通过。预注册的三条：重仓新建（≥3%）p=0.11、五家顶级基金 p=0.36，都不显著；多家基金同季新建同一只股票反而更差（中位数 -13.5% vs 其余 -4.5%，p=0.001，回测总账校正后站得住，两段时期都更差；只用名称匹配的样本也一样）。原因主要是新上市公司（共识组 30% 上市不足一年 vs 11%），新上市股票在各组都差（约 -21%）；上市满一年的部分共识组仍略差（-8.2% vs -4.0%）。用法：基金共识不当作加分，挤进同一次融资不算独立看好；不改单子。
