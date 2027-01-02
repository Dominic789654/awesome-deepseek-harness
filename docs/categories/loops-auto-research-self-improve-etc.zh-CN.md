# 循环（自动研究 / 自我改进等）

82 条 · [← 返回目录](../../README.zh-CN.md) · [English](./loops-auto-research-self-improve-etc.md) · [网页版](https://dominic789654.github.io/awesome-deepseek-harness/c/loops-auto-research-self-improve-etc.html)

_长时运行的循环工作流：自动研究、深度调研、自我精炼、迭代构建。_

- [wangqiqi/planrun](https://github.com/wangqiqi/planrun) —— DSH 原生的「计划→执行→验证」工作流：`.growing/` 镜像内置 28 个 Skill 与 4 个 subagent preset，配套 bash 守卫在改动未通过验证时拦住本轮。

- [mi-lu-uncle/dsh-pelican-watch](https://github.com/mi-lu-uncle/dsh-pelican-watch) —— DSH 插件：定时执行的「pelican-on-a-bicycle」模型质量探针。

- [janpauldahlke/dsh-local-long-horizon](https://github.com/janpauldahlke/dsh-local-long-horizon) —— DeepSeek Harness 插件：面向本地 coding agent 的宿主级长程任务板——Next≤3、in-flight、done+verify，注入文件 + STATUS.md + 右栏/停靠角标。
- [jaaty/dsh-gsd-bundle](https://github.com/jaaty/dsh-gsd-bundle) —— 一个 DeepSeek Harness bundle，把 opengsd-core（Git Ship Done）重新实现为 host 层 Cordis 插件，用 GSD 阶段循环替换默认的 agent-loop 行为。
- [btspoony/mstar-harness](https://github.com/btspoony/mstar-harness) —— Skill 驱动的 Harness / Loop 工程化工作流 agent 插件。  `⭐39`
- [csyangwen/dsh-memory-evolve](https://github.com/csyangwen/dsh-memory-evolve) —— 纯插件实现的跨会话长期记忆 + 后台自我进化：五轨记忆、回合内自我审查、技能自我进化与技能管理器、四轨待办、会话搜索 —— 零核心修改、零运行时依赖。  `⭐14`
- [vlln/dsh-loop](https://github.com/vlln/dsh-loop) —— 定时循环插件（`/loop` 命令 + loop 工具 + 活动状态条）。
- [william-jin-cmu/dsh-evolve](https://github.com/william-jin-cmu/dsh-evolve) —— 自进化插件：在会话内热挂载/卸载 Cordis 插件。
- [fuhefei/dsh-sentinel](https://github.com/fuhefei/dsh-sentinel) —— 条件驱动唤醒：持久化的文件/命令/HTTP/进程/webhook 监视，触发即唤醒 agent，含 dock 与全局仪表盘。
- [lzszq/dsh-scholar](https://github.com/lzszq/dsh-scholar) —— 面向纯计算研究的 AI 科研工作台：研究资料、项目对话、代码数据、实验运行、证据账本与 TeX 手稿放在同一个可恢复项目中。
- [omdsh-dev/dsh-revive](https://github.com/omdsh-dev/dsh-revive) —— 一键复活：重启后自动给所有被打断的会话发送「继续」（`/revive` 命令 + 工具 + 浏览器按钮）。
- [jingzhao-l/iterate-plugin](https://github.com/jingzhao-l/iterate-plugin) —— DeepSeek Harness (dsh) 插件：把 iterate 技能落成自治闭环代码迭代——多轮并行审查、确定性去重收敛、原子修复+验证自停、meta-review 一致性审计、dry-run 只读审查。由 iterate-skill 主仓库统一维护。
- [lmzhen/dsh-evolution](https://github.com/lmzhen/dsh-evolution) —— 受 Hermes 启发的 agent 自进化插件族谱，专为 DeepSeek Harness 打造。
- [timwhitez/dsh-self-evolving](https://github.com/timwhitez/dsh-self-evolving) —— 证据优先、可崩溃恢复的自进化引擎：有界 Cordis 候选生成、一次性真实 Loader 准入、Harbor 评估，以及可审计的日志化谱系。
- [WayneJin0918/dsh-wm](https://github.com/WayneJin0918/dsh-wm) —— 世界模型研究插件：看帧、认 3D / pixel / latent 路线、给 pred vs GT 打分，并对 skill / wm.yaml 做 RSI。
- [zhao-wuyan/dsh-maestro-runtime](https://github.com/zhao-wuyan/dsh-maestro-runtime) —— DSH host plugin for maestro-flow: guard, context, KG sync, delegate/team/coordinator runtime.
- [tbxy09/dsh-replay-lab](https://github.com/tbxy09/dsh-replay-lab) —— 面向 DeepSeek Harness 的受控请求面重放与回归测试工作台。
- [wxxb789/dsh-raven-research](https://github.com/wxxb789/dsh-raven-research) —— 面向 DeepSeek Harness (dsh) 的源头化深度研究、写作与学习插件：可引导检查点、运行中引导转向，并对引用进行溯源验证。
- [openma-ai/Martty](https://github.com/openma-ai/Martty) —— DeepSeek Harness 的自我改进型 TUI 插件（前身 deepseek-harness-tui），这里的每一个部分同时也都是一个插件。
- [Apageoflove/DSH-arena](https://github.com/Apageoflove/DSH-arena) — 面向 DeepSeek Harness (DSH) 的本地优先实验与评测工作台插件。
- [InterPSS-Project/ipss-agent](https://github.com/InterPSS-Project/ipss-agent) —— InterPSS 电力系统仿真智能体，支持交流潮流计算、基于直流法的适线分析与 NERC TPL 风格报告；已作为 DSH 插件接入 DeepSeek Harness。
- [maskshell/solidforge-dsh](https://github.com/maskshell/solidforge-dsh) —— 面向 DeepSeek Harness 的收敛工程（Loop-Engineering）系统，以 DSH 预设与任意会话皮可使用的全局插件两种形式交付。收敛 → 规格化 → 实现：并行 TDD 双环收敛门禁、对抗式跨源评审、对源逐条引用核查、先行技术碰撞检索——每道门控均提供诚实记录，绝不静默转绥。
- [leinasi2014/dsh-rlm](https://github.com/leinasi2014/dsh-rlm) —— 面向 DeepSeek Harness 的极简持久化 Python RLM 循环插件。
- [que3sui/dsh-darwin](https://github.com/que3sui/dsh-darwin) —— DeepSeek Harness (dsh) 双插件自进化架构：dsh-sentinel 机械挖掘会话日志生成问题工单 + dsh-forge 分级合成/评测门/确定性回滚。
- [grloper/dsh-deep-research](https://github.com/grloper/dsh-deep-research) —— Kestrel —— 一个不会引用来源中不存在说法的研究引擎：只有引文在源中可被机械定位时才能被引用，企及以独立来源数而非来源总数计量交叉验证。DeepSeek Harness 插件 + 独立库，零依赖。

- [2672243194/dsh-read-url](https://github.com/2672243194/dsh-read-url) —— DeepSeek Harness 网页阅读器：抓取任意网页并返回干净的正文文本/Markdown。自动识别编码（GBK/GB2312/UTF-8/Big5），省 token（6000 字符上限、缓存、offset），零依赖，无需 API key。
- [guo6x/dsh-pilot](https://github.com/guo6x/dsh-pilot) —— 给你的 DSH agent 一双手：在对话中驱动真实浏览器（通过 CDP 连接 Edge/Chrome）——基于 ref 的点击、按会话隔离的浏览器实例，以及一个实时驾驶舱面板。零运行时依赖，无需 API key。
- [sharewiner/dsh-model-management](https://github.com/sharewiner/dsh-model-management) —— DSH 模型管理、模型可见性同步，以及 OpenAI Responses 网络搜索。
- [wertyBSd/dsh-local-llm](https://github.com/wertyBSd/dsh-local-llm) —— DeepSeek Harness 本地 LLM 接入插件。
- [yhyfhgs/dsh-model-hub](https://github.com/yhyfhgs/dsh-model-hub) —— DeepSeek Harness 插件：提供商登录、模型目录，以及通过仅本机可访问的 /model-hub 通道进行选择路由。
- [chinosk6/dsh-roleplay](https://github.com/chinosk6/dsh-roleplay) —— Deepseek Harness 角色扮演插件：角色扮演对话、角色卡制作与图像生成。
- [ChongCyrus/Vibe-Mathematics](https://github.com/ChongCyrus/Vibe-Mathematics) —— Vibe Mathematics —— 多代理数学问题求解与形式化验证框架。
- [Wang-Lin-Chang/dsh-mesh](https://github.com/Wang-Lin-Chang/dsh-mesh) —— Multi-Agent Mesh：崩溃隔离的多代理协作——文件即消息，以采纳取代全员出动式失败。基于 asmfs-spec。
- [bobleer/deepseek-harness-plugin-mcp](https://github.com/bobleer/deepseek-harness-plugin-mcp) —— MCP 服务器，让任意 agent（Cursor、Claude Code、Codex）都能从 `dsh-plugin` 主题中发现、安装并运行 DSH 插件。
- [delef/dsh-free-web-search](https://github.com/delef/dsh-free-web-search) —— 免费网页搜索，内置 10 个引擎（Bing/DuckDuckGo/SearXNG/AnySearch 免费 + Exa/Tavily/Keenable/Perplexity/DeepSeek 付费），自动回退链、时间过滤高级搜索、平台搜索（GitHub/Reddit）、网页抓取、LRU 缓存与设置界面。基础使用无需 API Key。
- [lory69060/cn-intel-board](https://github.com/lory69060/cn-intel-board) —— 中国硬科技供应链情报 MCP 服务器（纯标准库）：33 个可验证信号（带跟踪记录）、2026 H1 财报追踪、ask_edge 问答。数据资产玩法：agent 能读到真实的中国供应链数据，而非新闻标题。
- [aleleppy/leppy-loop-deepseek](https://github.com/aleleppy/leppy-loop-deepseek) — DeepSeek Harness 的原生 Leppy Loop 插件包。
- [alin-ever/dsh-plugin-autoqueue](https://github.com/alin-ever/dsh-plugin-autoqueue) —— DeepSeek Harness 无人值守任务队列插件：丢 .md 进收件箱 → AI 自动执行 → 产出报告。
- [weibaohui/dsh-continue](https://github.com/weibaohui/dsh-continue) — 自动续跑插件 for DeepSeek Harness — 有序规则表：按失败类型路由 继续续跑 / 换模型 / 压缩后继续 / 停止。
- [weibaohui/hermes-loop](https://github.com/weibaohui/hermes-loop) — DeepSeek Harness 插件：Hermes 循环——review/curator 自动化与会话循环管理。
- [weibaohui/dsh-tasks](https://github.com/weibaohui/dsh-tasks) — DeepSeek Harness 插件：cron 定时事项——定时/立即执行新建 agent 会话提交提示词，全屏管理界面。
- [BitDG/dsh-TableRAG](https://github.com/BitDG/dsh-TableRAG) — DeepSeek Harness 插件，将本地只读 TableRAG 目录暴露为原生工具。
- [Modellix/dsh-modellix](https://github.com/Modellix/dsh-modellix) — 适配 Modellix Web Search 与 Web Fetch 的 DeepSeek Harness 插件。
- [TT-Wang/dsh-slice-agent-loop](https://github.com/TT-Wang/dsh-slice-agent-loop) — 一个可直插的 DeepSeek Harness agent 循环，其上下文引擎是一个有边界的切片，而不是不断增长的对话记录。
- [dushaobindoudou/dsh-refine](https://github.com/dushaobindoudou/dsh-refine) — DeepSeek Harness (dsh) 插件：/refine 命令 + 设置面板，驱动 dsh-continual-harness 自我精炼引擎。npm: dsh-refine。
- [MichengAI/dsh-pua](https://github.com/MichengAI/dsh-pua) — DeepSeek Harness 的 PUA 插件：任务持续推进、人设与验证循环。
- [HiccupGeng/whale-notebook](https://github.com/HiccupGeng/whale-notebook) —— DeepSeek Harness 经验学习插件：从会话日志中提炼踩坑经验，经人工确认后注入全局规则。

- [toustifer/dsh-harvest](https://github.com/toustifer/dsh-harvest) —— DSH 原生多平台调研流水线插件：scout / extract / verify / audit 四件套，零依赖。
- [CZ-ZL/duo](https://github.com/CZ-ZL/duo) —— DSH 评测与优化插件（自定义 evaluator）：让 Agent 在预算内尝试改进，用测试比较结果与花费，再决定是否采用。
- [Porphyrioon/ironlaw](https://github.com/Porphyrioon/ironlaw) —— IronLaw：面向编码 agent 的证据驱动完成与修复层（支持 DSH / OpenCode / Claude / Codex / Qoder 等宿主）——把任务约束、事实证据、完成门与有界修复放在助手之外。
- [ckk-09/dsh-refix](https://github.com/ckk-09/dsh-refix) —— DSH 自诊断 · 自修复 · 自迭代动态插件。
- [yunxiyang/dsh-loop-continue](https://github.com/yunxiyang/dsh-loop-continue) —— 当模型只叙述了下一步动作、却没调用工具时，继续这个 DeepSeek Harness agent 回合。
- [mozi-desk/mozi-forge](https://github.com/mozi-desk/mozi-forge) —— 基于 DeepSeek Harness 的自我进化 AI agent 基座：会话证据、反馈收集、反思、训练计划、隔离评测与人工审阅后的整合。
- [hj01857655/dsh-verdict](https://github.com/hj01857655/dsh-verdict) —— 量化「你这次改动到底有没有用」：登记可重复的用例、跑一遍、对比改动前后。DeepSeek Harness 插件。
- [wsbagnsv1/dream-rsi-dsh](https://github.com/wsbagnsv1/dream-rsi-dsh) —— 以 DeepSeek Harness 插件形式实现的 Dream-RSI 递归自我改进：发现历史变成回放模拟器，候选探索策略在离策略下被「做梦式」评估，并在无回归保证下重新部署。
- [juzikexue/dsh-paper-digest](https://github.com/juzikexue/dsh-paper-digest) —— DeepSeek Harness 每日论文日报插件：按设定时间自动检索中英文高质量论文，按透明可审计的质量信号排序，生成按主题分组的 Markdown 日报写入工作区（在「设置 → 论文日报」中配置）。
- [FreePeak/dsh-feature-loop](https://github.com/FreePeak/dsh-feature-loop) —— DeepSeek Harness 的有界 agent 循环：预算上限、cheap-first 路由、循环卫生检测器，以及人在环中的运维看板。
- [GooDAnDReaDY/dsh-goal](https://github.com/GooDAnDReaDY/dsh-goal) —— 面向 DeepSeek Harness 的自主目标执行与多轮任务追踪引擎：用吸顶头部常驻展示当前目标，支持多语言。

- [dshworks/dsh-watch](https://github.com/dshworks/dsh-watch) — 给一条流上表：后台监听器在新匹配行出现时唤醒 DSH agent，并带一个守护宿主让 watcher 无人值守地连跑数周，不需要任务也不需要浏览器。
- [cglyvip/dsh-auto-continue](https://github.com/cglyvip/dsh-auto-continue) —— DeepSeek Harness 插件：模型请求失败时自动注入「继续」并切换到兜底模型，无需手动干预。
- [MyRemme/dsh-loop-guard](https://github.com/MyRemme/dsh-loop-guard) —— 多智能体监工：一个独立模型实时审阅推理文本与工具调用，检测死循环 / 空转 / 偷懒，并按 WARN / BLOCK / STOP 三档落地。DSH 宿主插件 + 浏览器设置界面。
- [Tommy00748/dsh-self-evolution](https://github.com/Tommy00748/dsh-self-evolution) —— DeepSeek Harness 的自我演化：有边界的自管理记忆、每回合自动复盘并精炼技能（而非复制）、技能健康检查、跨会话召回，以及只在有话可说时出现的“学习卡片”。
- [TwinsEarth/NewAgentUniverseByDeepSeek](https://github.com/TwinsEarth/NewAgentUniverseByDeepSeek) —— NewAgentUniverseByDeepSeek V3.4.5 —— agent-universe 群体智能体设计的净室重写：DID 身份、精确整数账本、带认证的 BFT-lite 校验、agent 市场，以及「一切皆插件」、支持热更新的内核。自带 DeepSeek Harness 插件。上游：https://github.com/TwinsEarth/agent-universe（MIT）。
- [dxxCaO/dsh-self-improvement](https://github.com/dxxCaO/dsh-self-improvement) — DeepSeek Harness 跨会话自我改进：持久化加权记忆、复盘、SOP skills 与改进提案。
- [wycto/dsh-evolution](https://github.com/wycto/dsh-evolution) —— 本地优先的 DSH 自动进化插件：会话账本 + 跨会话复盘（用你已配置的模型），把反复踩到的坑沉淀成本地知识，默认不联网、不上传。

- [mfallah/dsh-mcp-studio](https://github.com/mfallah/dsh-mcp-studio) —— 面向 DeepSeek Harness 的可视化 MCP Studio：在 harness UI 内浏览目录、安装、连接、测试与管理 MCP 服务器，无需编辑 YAML。
- [Oliveryfaso/dsh-babel](https://github.com/Oliveryfaso/dsh-babel) —— 让 DeepSeek Harness 直接使用其它 AI 编码工具生态里的 MCP 服务器与插件——读取已有配置而非要求作者重新移植，并明确报告哪些能跑、哪些缺密钥、哪些跑不了。

- [miketako3/dsh-fracture](https://github.com/miketako3/dsh-fracture) — 读已结束的会话，找出 harness 让 agent 绊倒的地方，只保留第二次运行能验证的改动。
- [MakeBlackSheepGreat/dsh-neural-workflow](https://github.com/MakeBlackSheepGreat/dsh-neural-workflow) —— 神经网络研究工作流约束：阶段图 + 从会话日志折叠出的证据账本，加一层 Rust 中间件拦截乱序推进。
- [citydirector/dsh-loop-rescue](https://github.com/citydirector/dsh-loop-rescue) —— 在流式中途切断模型的重复循环，把它们从会话日志里清掉，然后自动继续。
- [OLDyade/SparkVolve](https://github.com/OLDyade/SparkVolve) —— SparkVolve——演进 Harness 而不是换模型：基于真实任务反馈做原生 DSH 插件演化。
- [240xu/dsh-nightly-automation](https://github.com/240xu/dsh-nightly-automation) —— cron 驱动的无人值守任务引擎：按任务指定模型、每次触发新开无头运行、留记录与报告（已归档——被内置 Automation 任务页取代）。
- [HuangShengZeBlueSky/HookEvo](https://github.com/HuangShengZeBlueSky/HookEvo) —— 为工具型 agent 演化协同插件的方法：含四个 benchmark checkpoint 与可复现的评测代码。
- [fan56/dsh-self-improve](https://github.com/fan56/dsh-self-improve) —— 自我改进回路：session 信号沉淀为自动应用的教训与人工审批的技能草稿，以 topics-memory 账本为输入。
- [planrun](https://github.com/wangqiqi/planrun) —— 面向 DSH 的 plan→run→verify 成长型开发工作流：仓库自身 dogfood 的 .growing/ 镜像（计划、逐任务复盘、教训台账）、28 个内置技能、4 个子代理预设，外加可移植 bash 守卫（复盘必交门、教训排名注入、回合收尾 verify 印记守卫）。
- [Eason-22/dsh-goal-contract](https://github.com/Eason-22/dsh-goal-contract) —— 在你离开时守住 AI 智能体的目标：不能悄悄改目标，里程碑完成必须有真实命令退出码，遇到重复失败、死循环或文字复读就停下，而不是空转一整夜。
- [xiaobu573040026/dsh-autonomy](https://github.com/xiaobu573040026/dsh-autonomy) — DSH 自我治理插件：侧边栏「智囊」控制台、验证分级闸门、锚点记忆网络与工具自发现。
- [yongzhangwhu/dsh-autoharness](https://github.com/yongzhangwhu/dsh-autoharness) —— DSH 的自主、可验证任务执行：计划 → 执行 → 验证 → 反思，带实时面板。
- [Equinox-ando/dsh-autoloop](https://github.com/Equinox-ando/dsh-autoloop) —— 需求→证据门禁驱动的自主闭环交付插件：G0–G11 机器判定 + 项目骨架模板 + 零依赖 CLI。
- [veritaswiki/dsh-evolution](https://github.com/veritaswiki/dsh-evolution) —— DSH 的技能自进化闭环插件：轮次后复盘、可选指令融合、多重安全校验、SHA-256 账本回滚、Tidy 复核与移动端 PWA。

- [super3ben/agent-feedback-loop](https://github.com/super3ben/agent-feedback-loop) —— 把用户的不满转成本地、带严重度的规则，在下一次匹配的提示词时重新生效；附带原生 DSH 插件。
- [xiaobaga281/dsh-goal-iteration](https://github.com/xiaobaga281/dsh-goal-iteration) —— DSH 目标自迭代插件：锚点逐字不改，轮末由独立验证器对照锚点审计，通过才收工、未通过自动续轮。
- [FlyingPureGRoach/feiyugang](https://github.com/FlyingPureGRoach/feiyugang) —— 用程序约束 DeepSeek Harness 模型长任务漂移与摸鱼划水的插件组——说了完成就得验。
- [KunKun24/dsh-until-done](https://github.com/KunKun24/dsh-until-done) —— 回合结束但任务未完成时自动续跑，直到回复以完成关键词收尾。
- [kara-aiassistant-aquelegabes/dsh-self-improvement](https://github.com/kara-aiassistant-aquelegabes/dsh-self-improvement) —— DSH agent 的自我改进回路：Markdown 学习库、可被模型调用的工具、本地信号检测、需人工批准的晋升账本，以及可查看与编辑的面板。
- [DarknessLED/dsh-loom](https://github.com/DarknessLED/dsh-loom) —— 人在环的递归自我改进：把单个目标变成可审计、自优化的任务链，在子会话中运行，主智能体保持空闲。

- [Qingzhu093/greatwall-agent](https://github.com/Qingzhu093/greatwall-agent) —— 面向长周期自主科学发现（AI for Science）的开源多智能体实验基座，基于 DSH、MCP 与 Python 单写者控制面构建。

- [zeroandcat/dsh-plugin-deposon](https://github.com/zeroandcat/dsh-plugin-deposon) —— 预注册式的记忆探针实验框架：冻结的判据、自包含的读取包、双人复核证据链，以及 Lean + Python 双闸门实现（预览版）。

- [Missher12/Missher-MSE-Learning](https://github.com/Missher12/Missher-MSE-Learning) —— 面向 DSH 及其他 agent 的持久学习产品：让长期纠正与失败经验在后续相关任务中复用（独立运行，不依赖个人学习数据）。

- [ALexoyXD/dsh-free-time](https://github.com/ALexoyXD/dsh-free-time) —— 给 DSH 一段自由时间：拿现实世界的小时当预算，一轮一轮往下做事，窗口走完自动停。

- [yancanny/dsh-plugin-melete](https://github.com/yancanny/dsh-plugin-melete) —— Melete：DSH 插件，用于复盘你与 AI 的协作习惯与协作素养。
- [CrepuscularIRIS/poteto-wish-coding](https://github.com/CrepuscularIRIS/poteto-wish-coding) —— 面向原生 DSH PTC 的愿望驱动开发模板，含异步顾问、视觉打磨与基于证据的评审。
- [YannByte/wombat](https://github.com/YannByte/wombat) —— 把一次任务中学到的东西用于改进 agent 下一次的表现：找出工作区 Agent Harness 的缺口，并在真实任务上验证改动。
- [edsml-jz2321/dsh-evokit](https://github.com/edsml-jz2321/dsh-evokit) —— 可度量的自我改进：配对实验、噪声感知门限与留出集确认，以 DSH 插件形式提供。
- [Aampidy/dsh-mcmp](https://github.com/Aampidy/dsh-mcmp) —— 数学建模竞赛论文全自动撰写流水线插件。
- [Sinkear/pstack-for-dsh](https://github.com/Sinkear/pstack-for-dsh) —— pstack（面向严谨 Agent 工作流）的 DSH 非官方移植版，附可复用的提示词栏。
- [kuaizhongqiang/dsh-novel](https://github.com/kuaizhongqiang/dsh-novel) —— 用 DSH 写网络小说的模式：探讨 / 大纲 / 写作 / 审核 的智能体循环，附阅读器设计。
- [NANA7MI0/dsh-loop-breaker](https://github.com/NANA7MI0/dsh-loop-breaker) —— DSH 思考复读拦截：查表与周期性两套判定，连续多轮被打断时提醒先落盘再压缩上下文。
- [zaki-zeyi/dsh-follow](https://github.com/zaki-zeyi/dsh-follow) —— 一句话设定主题，每日追踪全网动态；自动推送微信/飞书，并沉淀结构化情报库。
- [icyaaaww/dsh-soul](https://github.com/icyaaaww/dsh-soul) —— DSH 经验沉淀与演化：覆盖八个 harness 组件，支持成对验证、试用激活、回滚与预算审计。

- [kabuda2004/dsh-wake-loop](https://github.com/kabuda2004/dsh-wake-loop) —— 让单个 DSH 会话持续推进长任务：按计划以指定角色与动作唤醒，直到其报告完成。

- [kw-96/dsh-mission-tower](https://github.com/kw-96/dsh-mission-tower) —— 任务塔：面向 DeepSeek Harness 的 7×24 自驱产品交付插件设计（设计阶段，尚无实现代码），覆盖发现、规划、实现、独立验证、合并、发布与迭代。

- [Kascox/dsh-toolkit-plan-goal](https://github.com/Kascox/dsh-toolkit-plan-goal) —— 在计划评审卡上增加「以目标模式执行」：把待审计划创建为持久目标并批准，之后每轮自动续行，直到目标完成或需要人工处理。
- [idoall/dsh-oath](https://github.com/idoall/dsh-oath) —— 守约（Oath）：面向受监督长任务的 DSH 插件，提供冻结目标、确定性验收、范围护栏与零历史会话接力。
- [CarryChang/dsh-prd-studio](https://github.com/CarryChang/dsh-prd-studio) —— DeepSeek Harness 插件：把原始需求转成可量化的信号规则，自动生成用例与 bench 脚本、记录仿真与实测数据，失败后给出基于证据的修订，人工批准后建版本并跑回归。
- [hhpositive9-star/Learning-and-creating-machine](https://github.com/hhpositive9-star/Learning-and-creating-machine) —— 学创机（XCJ）：DSH 插件，把学习与创造机流水线封装为工具集，包含记忆检索、入库门禁与循环状态机。MIT。
- [TryWorld2026/dsh-astra-mode](https://github.com/TryWorld2026/dsh-astra-mode) —— 面向 DeepSeek Harness 的 Astra 风格无限持久模式：原生目标循环、机器验收关卡与实际耗时/停滞刹车。
- [zuishengmengsi2026/dsh-task-watchdog](https://github.com/zuishengmengsi2026/dsh-task-watchdog) —— 为卡住的 AI 回合提供硬超时：阻断失控的工具调用并强制模型收尾；DeepSeek Harness 插件。
- [RomanticMysteryLH/dsh-workday-schedule](https://github.com/RomanticMysteryLH/dsh-workday-schedule) —— 为 DSH 自动化任务加上节假日与调休规则：按真实工作日执行，支持「第几个工作日 / 休息日」等组合。
- [6zev/dsh-self-evolve](https://github.com/6zev/dsh-self-evolve) —— DeepSeek Harness 的 Hermes 风格自学习插件：agent 主动保存技能与经验、自行决定何时反思，按不同节奏做后台复盘，并带台账与撤销。
- [dataelement/mimico](https://github.com/dataelement/mimico) —— 自托管自治 agent：探索递归自我改进，自己编写工具与插件、创建其他 agent 来推进长期目标，其 agent、插件与会话运行在 DeepSeek Harness 上。
- [Zaljun/dsh-ralph](https://github.com/Zaljun/dsh-ralph) —— DSH 的前台 fresh-agent Ralph 循环插件。

- [dixieWithHeart/dsh-doom-loop-guard](https://github.com/dixieWithHeart/dsh-doom-loop-guard) —— DSH 插件：检测推理中的重复循环（doom loop），命中时提醒、截断或响铃，并写入防护记录（上游已不再维护，功能并入 dsh-comfort）。
