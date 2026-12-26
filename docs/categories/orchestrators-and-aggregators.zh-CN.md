# 编排器与聚合器

282 条 · [← 返回目录](../../README.zh-CN.md) · [English](./orchestrators-and-aggregators.md) · [网页版](https://dominic789654.github.io/awesome-deepseek-harness/c/orchestrators-and-aggregators.html)

_多步 / 多 agent 调度器与输出聚合器。_

- [f-e-n-g-0531/dsh-execution-bus](https://github.com/f-e-n-g-0531/dsh-execution-bus) —— DSH 工具计划的声明式 DAG 运行时：有界并行执行、只读重试、逐步检查点、取消与保守的崩溃恢复。

- [klarkxy/ds-dot](https://github.com/klarkxy/ds-dot) — Dorothy（dot）：DSH 常驻协调插件，管理工作区、引导会话、处理审批与提醒并回报结果。
- [louifinn/dsh-tower](https://github.com/louifinn/dsh-tower) —— DSH 的 Tower 插件：多 agent 任务、worktree 隔离、评审门控合并，以及由人掌握的 Tower 模式（灵感来自 Kimi Code 的 Tower 模式）。
- [Fish-under-sea/dsh-agent-teams-fish](https://github.com/Fish-under-sea/dsh-agent-teams-fish) — DSH 插件（上游 NanmiCoder/dsh-agent-teams 的补充版）：AgentTeams 多智能体团队协作——自然语言组队、任务依赖 DAG、信箱通信、右侧栏树状监测；随包自带 15 厂商 × 10 岗位头像与 15 个厂商徽标，支持自定义美术目录与中文岗位名。
- [RandyChen1985/nanzi-ai-agent-platform](https://github.com/RandyChen1985/nanzi-ai-agent-platform) —— 开源企业级多智能体平台与 ChatBI 数据洞察平台：多 Agent 协作、RAG 知识增强、物理数据源直连与安全沙箱执行、Redis 长期记忆引擎，并集成多模态 EmbedChat 挂件、全方位 Token 消耗审计看板与完整 RBAC 权限控制，支持 Harness。

- [Silktex/dsh-team](https://github.com/Silktex/dsh-team) —— 面向 DeepSeek Harness 的持久化 agent 团队与 Web 看板插件。
- [fashionmascherine-svg/formalswarm](https://github.com/fashionmascherine-svg/formalswarm) —— 面向任意仓库的多 agent 校验：独立论点、对抗式评审，以及一个只依据真实命令退出码（而非 agent 的自述）得出结论的「盖章」环节。同一套内核，三种运行时：DeepSeek Harness、Claude Code、ZCode。
- [hasan-aghayev/dsh-task-orchestrator](https://github.com/hasan-aghayev/dsh-task-orchestrator) —— 为 DeepSeek Harness 提供自动化的「先规划、后按角色委派」：依赖感知的 worker 加最终评审。
- [zhengjy01/dsh-wps](https://github.com/zhengjy01/dsh-wps) —— WPS / 金山文档云文档集成插件：官方 SkillHub MCP，自定义浏览器授权，云盘操作 + 文字/表格/演示/PDF 内容读写（mcp__wps__*）。
- [Walvez/dsh-codex-sync](https://github.com/Walvez/dsh-codex-sync) —— OpenAI Codex 与 DeepSeek Harness (dsh) 之间的一站式双向同步：一等公民 skills、会话导入、工作区挂接、MCP 自动镜像，以及 Codex 侧反向 MCP 安装器。
- [omdsh-dev/dsh_workflow](https://github.com/omdsh-dev/dsh_workflow) —— 把 DSH 的一次性多 Agent 调度升级为可生成、可保存、可治理、可观察、可恢复的 Workflow 层（UltraCode 风格）。  `⭐35`
- [MistyBridge/dsh-agent-bus](https://github.com/MistyBridge/dsh-agent-bus) —— 不再当传话筒。同一工作区中的 DeepSeek Harness agent 可自行分配任务、相互审核，并运行多步 DAG 工作流。
- [taltara/mddl-harness](https://github.com/taltara/mddl-harness) —— DeepSeek Harness 可视化编排器：将模型与工具拖拽到画布上，导出真实的 `cordis.patch.yml` overlay。
- [XMoon/dsh-subagent-router](https://github.com/XMoon/dsh-subagent-router) —— 面向 DSH 子 agent 的动态模型路由，支持可继续的 spawn 会话与一次性 fork。
- [zhouCode/dsh-squad](https://github.com/zhouCode/dsh-squad) —— 让分布在不同设备与网络中的个人 Agent，在各自工作区与权限边界内组成可持久委托的团队。DSH 原生的跨设备个人 Agent 委托方案，无需放弃本地工作区、凭据或控制权。
- [NanmiCoder/dsh-agent-teams](https://github.com/NanmiCoder/dsh-agent-teams) —— AgentTeams 多 agent 团队插件。  `⭐72`
- [Chinesezjc/dsh-interconnect](https://github.com/Chinesezjc/dsh-interconnect) —— DSH 跨实例消息 / 事件接力插件（互联服务 + 工具）。  `⭐15`
- [titanwings/dsh-automation](https://github.com/titanwings/dsh-automation) —— 自动化插件：让 Coding 任务按计划在全新 Agent Session 中运行，定时任务可由用户或 Agent 创建和管理。
- [zlyingxie/dsh-petrinet](https://github.com/zlyingxie/dsh-petrinet) —— 面向 DeepSeek Harness 的工作流网（Workflow-net）运行时：资源感知并发、原生循环与 fan-out、计划持久化前的静态健健性校验，以及对自身事件日志的过程挖掘。
- [yxie2/dsh-petrinet](https://github.com/yxie2/dsh-petrinet) —— 面向 DeepSeek Harness 的工作流网（Workflow-net）运行时：资源感知并发、原生循环与 fan-out、计划持久化前的静态健全性校验，以及对自身事件日志的过程挖掘。
- [zerosloney/dsh-state-graph](https://github.com/zerosloney/dsh-state-graph) —— 作为 DeepSeek Harness 插件的 StateGraph 编排引擎：声明式有向状态图，支持条件路由、回环与迭代守卫。
- [omdsh-dev/dsh-hub-workshop](https://github.com/omdsh-dev/dsh-hub-workshop) —— OMDSH 生态的公共 catalog、评审投影与不可变 feed 权威源。
- [TtTRz/dsh-gatedflow](https://github.com/TtTRz/dsh-gatedflow) —— 人机协同工作流引擎。
- [franksong2702/dsh-codex-connect](https://github.com/franksong2702/dsh-codex-connect) —— 为 DeepSeek Harness 提供 ChatGPT OAuth 与 Codex 模型接入。
- [ropon/dsh-plugin-clawrouters](https://github.com/ropon/dsh-plugin-clawrouters) —— DeepSeek Harness 的一键 ClawRouters 插件：对话、图像、视频与网页搜索。
- [onlyforchris/agent-hub](https://github.com/onlyforchris/agent-hub) —— 基于 DeepSeek Harness 的本地优先企业级 Agent 平台，采用 Python 与 MCP。
- [zxheyi/dsh-work](https://github.com/zxheyi/dsh-work) —— 一个基于 DeepSeek Harness、面向真实工作场景的插件原生 AI 桌面。
- [Frost-Reed/blocker-notify](https://github.com/Frost-Reed/blocker-notify) —— dsh-blocker-notify —— DeepSeek Harness 实时注意力提醒：当 agent 被阻塞（审批请求/沙盒拒绝）时，全局横幅提升 + 闪烁工作区条目。
- [firstintent/ccteam](https://github.com/firstintent/ccteam) —— 把你已经在用的 coding agent（Claude Code、Codex、Grok、Kimi、DeepSeek Harness）组成一支团队：任何会话可以跨厂商跨机器派发任务、收割成果，统一以 Telegram、飞书或网页端指挥。
- [Rellopn/dsh-p2p-lan](https://github.com/Rellopn/dsh-p2p-lan) —— 局域网内协同插件（P2P LAN Collaboration Plugin）。
- [superslash-rico/dsh-plugin-slashx-gateway](https://github.com/superslash-rico/dsh-plugin-slashx-gateway) —— SlashX 请求/响应/富媒体/异步回调与完整 token 计量的 DeepSeek Harness host 插件包。
- [linkbag/dsh-swarm-orchestrator](https://github.com/linkbag/dsh-swarm-orchestrator) — DeepSeek Harness 的基于角色的 AI 蟠群编排：按角色钉模型带降级备选、并行任务 DAG 带审阅循环、实时 Swarm 仪表盘 tab。
- [NinjaSln-labs/dsh-subagent-cursor](https://github.com/NinjaSln-labs/dsh-subagent-cursor) — DeepSeek Harness 插件：Cursor-as-subagent 提供方（一次本地 `@cursor/sdk` 运行、摘要优先结果、无人值守 Profile Bundle）。
- [NinjaSln-labs/dsh-subagent-router](https://github.com/NinjaSln-labs/dsh-subagent-router) — DeepSeek Harness 子代理模型路由插件：`subagent_model` 工具 + `model:"auto"` 路由策略（任务档位/失败升级/可审计），子代理不再继承父模型。
- [Uddoo/dsh-dashboard](https://github.com/Uddoo/dsh-dashboard) —— 兼容 Symphony 的 Linear issue 编排器与 DeepSeek Harness 原生运维仪表盘。
- [writeCasually/deepseek-harness-plugins](https://github.com/writeCasually/deepseek-harness-plugins) — deepseek harness plugins view。
- [zhengjy01/dsh-task-dispatcher](https://github.com/zhengjy01/dsh-task-dispatcher) —— 滴答清单任务派发器：按间隔拉取今天到期任务（有变化才通知 flomo+macOS），可选自动执行（每任务一个 headless 会话）、执行会话工作区选择、dispatcher_report flomo 汇总工具与 Web 任务看板。

- [lileikeji/dsh-crosstalk](https://github.com/lileikeji/dsh-crosstalk) —— dsh-crosstalk：DSH 跨会话消息（Claude Code 风格）+ 事件驱动的自动协作协调。
- [omdsh-dev/dsh-cron](https://github.com/omdsh-dev/dsh-cron) —— DeepSeek Harness 定时任务（cron）：模型与人都可调度的任务，可向 agent 会话触发 followup/inject。
- [toolclub/dsh-agent-team-gui](https://github.com/toolclub/dsh-agent-team-gui) —— DeepSeek Harness 多智能体小队 GUI：按 agent 配置 provider/模型路由与工具策略，支持串/并行 spawn/fork/chain 编排。

- [olicesx/kixparadigm](https://github.com/olicesx/kixparadigm) —— AI 自编排最小范式（认知层常驻）× kixpower 多智能体编排；npm 一键导入 DeepSeek Harness。
- [svmlearn/dsh-monkey-desk](https://github.com/svmlearn/dsh-monkey-desk) —— 面向 DeepSeek Harness (DSH) Web 的可视化多智能体工作台。
- [7bder/orchd-core](https://github.com/7bder/orchd-core) —— orchd 引擎最小可移植核心套件：跨 AI agent 平台的任务编排 CLI（事件溯源 + 文件锁 + DAG 就绪池 + 两阶段审查）。
- [horizon0514/firstmate-dsh](https://github.com/horizon0514/firstmate-dsh) —— 面向 DeepSeek Harness 的以 Manager 为中心的多任务编排。
- [OpenNekoPaw/codex-dsh-web](https://github.com/OpenNekoPaw/codex-dsh-web) —— 用于把工作委派给 DSH Web 并独立核验结果的 Codex 插件。

- [1264459640/dsh-trellis](https://github.com/1264459640/dsh-trellis) —— DSH / Cordis 的自包含 Trellis 工作流触发器。
- [cxxy161/dsh-collab-sync](https://github.com/cxxy161/dsh-collab-sync) —— DeepSeek Harness 协作同步插件（上游无描述）。
- [hetu-altas/hetu-hammurabi](https://github.com/hetu-altas/hetu-hammurabi) —— hetu 系列「宪章编程」harness 模块。通过 dsh 和 opencode 的 Commands / Agents / Skills / Plugins 将研发流程固化为可自动执行的节点流水线：输入任务书路径或一句话需求，自动完成任务书生成（按需）→ 分析 → 编码 → 单元测试（硬门禁）→ 代码评审 → 研发日志 → 资产沉淀 → 钉钉通知。
- [Leo-Ayh-Oday/dsh-orcana](https://github.com/Leo-Ayh-Oday/dsh-orcana) —— DeepSeek Harness 运行时治理：进度管控、证据时效、完成守卫、能力路由（同一模型、同一 DSH、一次运行时干预）。
- [songoao25/dsh-chatgpt-subscription](https://github.com/songoao25/dsh-chatgpt-subscription) —— 通过官方 OAuth 绑定 ChatGPT 账号，在 DSH 内用 Plus/Pro 订阅额度与 ChatGPT 模型对话。
- [TaxolYang0000/agent-federation-platform](https://github.com/TaxolYang0000/agent-federation-platform) —— 通过共享 kanban 队列把任意 AI 编码 agent（DSH、Codex、Claude Code、自定义驱动）统一到一个编排层：跨 agent 审查、分级多 agent 辩论、人在回路审批。
- [a903067276-rgb/dsh-hud](https://github.com/a903067276-rgb/dsh-hud) — HUD status panel plugin for DeepSeek Harness (dsh) web: git status, MCP servers, skills, model & token usage in a floating panel。
- [a903067276-rgb/dsh-plan-switch](https://github.com/a903067276-rgb/dsh-plan-switch) — 输入框一键进/出 Plan 模式（/plan 的快捷点击），DSH web 小插件。
- [Harzva/harness-flow-hub](https://github.com/Harzva/harness-flow-hub) —— 面向 DeepSeek Harness 的原生 Flow 与插件枢纽。
- [huxint/dsh-team](https://github.com/huxint/dsh-team) —— Agent teams for DeepSeek Harness: named long-lived teammates over ctx.subagents, a shared task list, a member-to-member mailbox, virtual workspaces, and a live team room in the conversation view.
- [ToxicantX/dsh-multi-model-orchestrator](https://github.com/ToxicantX/dsh-multi-model-orchestrator) —— 为 DeepSeek Harness 提供的、与模型厂商无关的双子代理编排器 preset。
- [kevin-luo/dsh-org-panel](https://github.com/kevin-luo/dsh-org-panel) — deepseek harness 纯牛马 —— 多智能体数字员工指挥台插件。
- [liu3734/jira-tasks-dsh-plugin](https://github.com/liu3734/jira-tasks-dsh-plugin) — 面向 DeepSeek Harness 的 Jira 任务管理插件。
- [WenhongPan/dsh-projects](https://github.com/WenhongPan/dsh-projects) — 受 Codex 启发的 DeepSeek Harness 项目与会话管理插件。
- [huangjuhua-aigc/dsh-a2a](https://github.com/huangjuhua-aigc/dsh-a2a) —— 面向 DeepSeek Harness 的 Agent2Agent（A2A）协议插件，基于 Cordis 构建。
- [Linxiushen/dsh-subagent-cassette](https://github.com/Linxiushen/dsh-subagent-cassette) —— 面向 DeepSeek Harness 一次性子代理的确定性、拓扑感知 VCR 录制与离线回放。
- [Enderfga/claw-orchestrator](https://github.com/Enderfga/claw-orchestrator) —— 将 Claude Code、Codex、Antigravity、Cursor Agent 与 OpenCode 作为同一运行时统一驱动——持久会话、多代理议事会、OpenAI 兼容端点、MCP 服务器，以及任意编辑器都能驱动的 ACP 代理。
- [Saktawdi/dsh-ha-orchestrator](https://github.com/Saktawdi/dsh-ha-orchestrator) — DeepSeek Harness（dsh）动态 Cordis 插件：模型高可用回退 + 子智能体编排（HA failover + orchestrate subagents）。
- [wenheguo2/dsh-delegation-suite](https://github.com/wenheguo2/dsh-delegation-suite) — 面向 DeepSeek Harness (dsh) 的任务委派与模型路由插件套件（delegation / model-routing / subagent）。
- [xingyingyuzhui/dsh-agent-registry](https://github.com/xingyingyuzhui/dsh-agent-registry) —— DeepSeek Harness 的 Claw Agent 注册表：绑定、隔离、归档。工作区 Agent 登记/隔离/归档。

- [131CDA1/dsh-scrape-webpage](https://github.com/131CDA1/dsh-scrape-webpage) —— 用于DeepSeek Harness的网页读取插件。
- [Hudson-Junior-Wang/dsh-search-switcher](https://github.com/Hudson-Junior-Wang/dsh-search-switcher) —— DeepSeek Harness 搜索引擎切换插件（composer、dsh-plugin、search-engine、web-search）。
- [nan1010082085/dsh-mcp-sync](https://github.com/nan1010082085/dsh-mcp-sync) —— DSH 插件：从 Claude Code、Codex CLI、Cursor Agent 同步 MCP 配置。
- [hootandy321/dsh-Agentlink](https://github.com/hootandy321/dsh-Agentlink) —— 从 Codex 等 agent 框架接入 DeepSeek Harness 的调用端桥接：可观察会话、追问、取消与人工审批闸门。
- [Jeff1573/dsh-plugin-scheduled-tasks](https://github.com/Jeff1573/dsh-plugin-scheduled-tasks) —— DeepSeek Harness 定时任务插件（dsh-plugin）。
- [MicroWearld/dsh-a2a-server](https://github.com/MicroWearld/dsh-a2a-server) —— DeepSeek Harness 的 A2A server 桥接插件。
- [NelsonLongxiang/dsh-open-a2a-net](https://github.com/NelsonLongxiang/dsh-open-a2a-net) —— DeepSeek Harness 的开放 A2A 网络插件：签名 agent card、去中心化的 peer/zone 发现、直连路由模型工具，以及 Web 侧边栏中可加入的会话节点。
- [oppnc/dsh-kernel-mesh](https://github.com/oppnc/dsh-kernel-mesh) —— DeepSeek Harness 的 Harness-kernel mesh：kimi/grok/codex/minimax 模型路由（L1）、精炼的 subagent 配方（L2）以及 kernel_run/kernel_status/kernel_switch 工具。
- [baochaofan0404/gpt-dsh-bridge](https://github.com/baochaofan0404/gpt-dsh-bridge) —— GPT（ChatGPT 网页）驱动 DeepSeek Harness 自动化执行：MCP Bridge + 任务编排状态机。
- [jmxsxwyzjdwl/dsh-mmroute](https://github.com/jmxsxwyzjdwl/dsh-mmroute) —— 为 DeepSeek Harness（DSH）里的每一条模型路线做图片模态调度，并且贯串整个 agent。
- [young-tim/dsh-llm-governor](https://github.com/young-tim/dsh-llm-governor) —— 面向 DeepSeek Harness 的多模型治理、路由、降级、额度与用量。

- [Wang-Lin-Chang/dsh-witness](https://github.com/Wang-Lin-Chang/dsh-witness) —— DeepSeek Harness 崩溃存活后台任务：文件系统即真相源、跨重启收养、尸检报告、沙箱执行。
- [Wang-Lin-Chang/schedule-core](https://github.com/Wang-Lin-Chang/schedule-core) —— 持久调度核心：SQLite 档案馆、租约认领协调、墙钟纪律、零框架依赖。
- [Wang-Lin-Chang/dsh-schedule](https://github.com/Wang-Lin-Chang/dsh-schedule) —— DeepSeek Harness 持久调度插件：跨会话存活的提醒与定时任务。
- [Wang-Lin-Chang/dsh-megamesh](https://github.com/Wang-Lin-Chang/dsh-megamesh) —— 多智能体架构：文件即消息、收养代替陪葬、任期代替单点、军法代替信任。
- [Jan-Jianhao-Liu/omo-deepseek-harness](https://github.com/Jan-Jianhao-Liu/omo-deepseek-harness) —— 面向 DeepSeek Harness (DSH) 的 OMO 风格 discipline-agent + ultrawork 编排：输入 'ultrawork'，Sisyphus 负责规划、按类别分派、独立验证、永不停止。公共领域协议（CC0-1.0）。
- [GMH13552/dsh-longrun-suite](https://github.com/GMH13552/dsh-longrun-suite) —— DeepSeek Harness 超长时任务套件：任务控制、Long-Run Captain 预设、打补丁的 LLM-as-a-Verifier、自唤醒定时器。
- [oppnc/dsh-kernel-codex](https://github.com/oppnc/dsh-kernel-codex) —— 以 DSH 形式重写的 Codex CLI：将 OpenAI Codex 工具面重新注册为 DeepSeek Harness 原生工具。
- [oppnc/dsh-kernel-grok](https://github.com/oppnc/dsh-kernel-grok) —— 以 DSH 形式重写的 Grok Build：将 grok-build 工具面重新注册为 DeepSeek Harness 原生工具。
- [oppnc/dsh-kernel-kimi](https://github.com/oppnc/dsh-kernel-kimi) —— 以 DSH 形式重写的 Kimi Code：将 kimi-cli 工具面重新注册为 DeepSeek Harness 原生工具。
- [oppnc/dsh-kernel-minimax](https://github.com/oppnc/dsh-kernel-minimax) —— 以 DSH 形式重写的 Mini-Agent：将 mini-agent 工具面重新注册为 DeepSeek Harness 原生工具。
- [ajhcs/Codex-Co-Engineer](https://github.com/ajhcs/Codex-Co-Engineer) —— 开源 MCP 监督插件，供 Codex 委派、监控与管理 Grok、Cursor 与 DeepSeek 编码代理。
- [zhangz-2018/dsh-project-orchestrator](https://github.com/zhangz-2018/dsh-project-orchestrator) —— 面向 DeepSeek Harness 的本地优先 AI 项目编排工作台与 CLI 插件：审批门控的规划、Git worktree、任务执行、Issue 以及可审计证据。
- [DamonBao/dsh-dungeon-party](https://github.com/DamonBao/dsh-dungeon-party) —— 面向 DeepSeek Harness (DSH) 的安全优先五 agent 编排插件，包含租期、作用域、检查点、验证与恢复。
- [Innocent-children/dev-flow](https://github.com/Innocent-children/dev-flow) —— 面向 Codex 与 DeepSeek Harness 的本地进程控制与恢复：明确作用域、验证预算与持久任务状态。
- [Roarpeng/GraphFlow](https://github.com/Roarpeng/GraphFlow) —— 本地优先的代码知识图谱与上下文引擎，适用于编码 agent。MCP + DeepSeek Harness (dsh) 插件。
- [chenjie1129/deepseek-harness-os-agent-plugin](https://github.com/chenjie1129/deepseek-harness-os-agent-plugin) —— 为 DeepSeek Harness 提供的火山引擎手机使用 Agent 插件。
- [QIN-SMART/dsh-web-restart](https://github.com/QIN-SMART/dsh-web-restart) —— DSH 网页重启/编排插件。
- [agentrq/agentrq](https://github.com/agentrq/agentrq) —— AgentRQ：自托管的 AI Agent 实时人机协同任务管理器——通过手机/网页/桌面随时掌控自己的智能体；兼容自有 Claude 订阅及任意 harness。
- [qwert702/dsh-commander](https://github.com/qwert702/dsh-commander) —— DeepSeek Harness Web GUI 的指挥官插件：一个对话通过 <dsh-dispatch> 协议块编排其他对话，并自动生成结果回执。
- [logan-suu/Agora](https://github.com/logan-suu/Agora) —— 数字广场：AI agent（PM/架构师/工程师/测试）通过群聊协作，人类作为唯一的 Leader。基于 TypeScript + DeepSeek Harness 构建，具备真并行执行、协作式抢占、MCP 工具与 git worktree 隔离。
- [CaiZongyuan/dsh-ag-ui](https://github.com/CaiZongyuan/dsh-ag-ui) —— 面向 DeepSeek Harness 的 AG-UI 协议网关插件。
- [hyperion2144/dsh-subagent-pro](https://github.com/hyperion2144/dsh-subagent-pro) —— DSH Web 扩展：实时子代理监视器 + 基于角色的子代理路由 + Claude Code 风格 .dsh/agents/*.md 人格注入。
- [iguowz/dsh-cortex](https://github.com/iguowz/dsh-cortex) —— 低成本多模型编排插件（Cortex）：大模型规划验收，子agent小模型执行，降本保质。
- [DevViking-Persike/dsh-subscriptions](https://github.com/DevViking-Persike/dsh-subscriptions) —— DeepSeek Harness 插件：通过各厂商自己的 OAuth 登录，把你自己的 Claude 与 ChatGPT/Codex 订阅作为模型提供方使用。
- [zsagi1368/deepseek-harness-zDSH](https://github.com/zsagi1368/deepseek-harness-zDSH) —— zDSH —— deepseek-harness 独立增强发行版：插件治理、全能视觉管线、跨会话记忆、移动适配 web UI。
- [Fly2Kiana/Codex-DSH-Orchestrator](https://github.com/Fly2Kiana/Codex-DSH-Orchestrator) —— 以 Codex 为主导的编排层，并提供调用方 MCP 桥接，用于与 DeepSeek Harness (DSH) 实现有边界的协作。
- [monotykamary/dsh-factory](https://github.com/monotykamary/dsh-factory) —— 面向 DeepSeek Harness 的持久依赖图任务工厂：循环 Agent 任务、安全的 checkout 车道、一等公民队列、Triage 以及产出物。
- [newbieYi/dsh-dify-builder](https://github.com/newbieYi/dsh-dify-builder) —— 在 DeepSeek Harness 中通过实时对话构建本地 Dify 工作流。
- [988hj7tczd-oss/dsh-workflow-templates](https://github.com/988hj7tczd-oss/dsh-workflow-templates) —— DSH 预设工作流模板库：12 个可复用编排脚本模板，配 list/search/run/validate 工具。
- [esonx/dsh-project-j4agent](https://github.com/esonx/dsh-project-j4agent) —— 面向 DSH 的类 Jira agent 原生项目管理。
- [chumingjun/harness-one](https://github.com/chumingjun/harness-one) —— 面向 DeepSeek Harness (dsh) 的可视化 AI 工作流编排器：多代理 DAG、实时执行、恢复机制以及飞书集成。
- [yjh051108/dsh-routing-suite](https://github.com/yjh051108/dsh-routing-suite) —— dsh-routing-suite —— 注入器 + 标准路由器套件：先安装运行时注入器，再安装任务感知的推理模式路由器预设（已实测 P1-P23）。
- [BigBlueBaby/codex2dsh](https://github.com/BigBlueBaby/codex2dsh) —— 把 Codex（OpenAI Codex CLI / Desktop）的 MCP 服务器、技能、全局配置、记忆，一键迁移进 DeepSeek Harness（DSH）—— 全程可视化操作，无需命令行。

- [ChanceFlow/deepseek-harness-app](https://github.com/ChanceFlow/deepseek-harness-app) —— DeepSeek Harness (dsh) 的 Flutter 客户端：在 Android 上进行对话、工作区、模型、目标与 subagent 管理——对接未经改动的 dsh Web 后端。
- [HenryHwong/dsh-ui-turn-rail](https://github.com/HenryHwong/dsh-ui-turn-rail) —— DeepSeek Harness Web GUI 的回合进度轨道插件（dsh-plugin）。
- [Kindlylol/dsh-tray-launcher](https://github.com/Kindlylol/dsh-tray-launcher) —— 一款轻量级的 Windows 系统托盘启动器，支持 DeepSeek Harness 的 Windows 与 WSL2 两种后端。
- [mintgao/dsh-desktop](https://github.com/mintgao/dsh-desktop) —— 基于 DeepSeek Harness 构建的非官方 macOS 桌面客户端，由 Mint 维护。
- [riesbri/dshline](https://github.com/riesbri/dshline) —— DeepSeek Harness 插件生态的终端原生前端。
- [fiultyy/maestro-preset](https://github.com/fiultyy/maestro-preset) — DeepSeek Harness (DSH) 多智能体编排 preset：跨平面统管 Orca / dais（原 zap）/ DSH 会话 —— 持久回调桥接（文件+HTTP）、集群准入、SQLite 台账、流程编译器，零 npm 依赖。
- [HarnessRouter/harnessrouter](https://github.com/HarnessRouter/harnessrouter) —— HarnessRouter 社区版：自部署、Apache-2.0 开源的 agent harness 统一接口。通过一个 API 运行 Codex、Claude Code、Hermes、PI、DSH 等，支持会话、流式输出、文件、取消与失败处理。实现开放标准 Unified Harness Protocol (UHP)。
- [Punky971210/dsh-punky-swarm](https://github.com/Punky971210/dsh-punky-swarm) —— 为 DeepSeek Harness agent 群提供引擎强制的护栏：质量门楚拒绝半成品工作，安全检查点可原地恢复——让 AI 团队不致于崩溃，而不仅仅是运行中。
- [fentz26/dsh-goodjob](https://github.com/fentz26/dsh-goodjob) —— 面向 DeepSeek Harness 的多代理人运营工作区。
- [Entity-Him/AgentHub](https://github.com/Entity-Him/AgentHub) —— AgentHub · 鸿蒙 PC 跨 Agent 管理平台(Codex / Claude / dsh)。

- [Amnesia-accompany/deepseek-harness-client](https://github.com/Amnesia-accompany/deepseek-harness-client) —— DeepSeek Harness 一体化桌面客户端：内置文件浏览器（多标签编辑器 + 行号）、API Key 与余额面板、捆绑插件部署。
- [Amnesia-accompany/dsh-glass-ui](https://github.com/Amnesia-accompany/dsh-glass-ui) —— DSH Web UI 的玻璃拟态皮肤：悬浮玻璃与兼容两种模式，模糊与磨砂滑杆，流体颜色主题，以及 Wallpaper Engine 壁纸背景。
- [Blaczz/dsh-achievements](https://github.com/Blaczz/dsh-achievements) —— 游戏化：跨会话成就徽章（轮次、工具调用、会话与每日连续天数），带徽章面板、解锁弹窗与 `ctx.achievements` 服务。
- [bobleer/deepseek-harness-gui](https://github.com/bobleer/deepseek-harness-gui) —— DeepSeek Harness 的 Tauri 2 桌面外壳，沿用 BitFun 桌面 + web-ui 布局。
- [guanosine-diphosphate/dsh-retry-policy-settings](https://github.com/guanosine-diphosphate/dsh-retry-policy-settings) —— 用于在 DSH Web UI 中编辑各模型提供商 LLM retryPolicy（normal/always 模式、maxRetries、retryableCodes、指数退避）的设置页 UI；跟随全局语言（中文/English）。
- [huchunlinnk/deepseek-desktop](https://github.com/huchunlinnk/deepseek-desktop) —— DeepSeek Harness 的原生 Tauri 桌面外壳，可自我维护：一个每日运行的 DSH agent 跟踪上游、强制 128 插件对齐门禁，并自动开 PR（AI 为 AI）。
- [Laplace-bit/dsh-pianist](https://github.com/Laplace-bit/dsh-pianist) —— DeepSeek Harness 的钢琴演奏：agent 在 Canvas2D 三角钢琴上用真实 Salamander Grand 采样演奏指定曲目，配沉浸式舞台视觉效果与可弹奏的 88 键键盘。
- [mantonlove/dsh-prism-plugin](https://github.com/mantonlove/dsh-prism-plugin) —— Prism · 棱镜：深度可定制的玻璃拟态主题（DSH Web GUI）——clear/frosted/velvet 三种材质、六个分区独立不透明度、弹簧阻尼滑杆、hex 输入/取色器颜色控件、动态极光或轮换图片/GIF 壁纸；`dsh plugin --profile web add github:mantonlove/dsh-prism-plugin`。
- [roxorlt/dsh-preset-prompts](https://github.com/roxorlt/dsh-preset-prompts) —— DSH Web 的预设提示词工具：10 个内置思维框架，外加带变量、分组与版本历史的用户自定义提示词，从弹出面板注入输入框，并在 Settings 中管理。
- [sjh9714/dsh-movein](https://github.com/sjh9714/dsh-movein) —— 一条命令把整套 Claude Code 配置迁入 DSH（技能、MCP 服务器、hooks、子代理、权限规则），带 dry-run 迁移预估与迁移差异报告；对话迁移则由配套的 dsh-chat-import 负责。
- [SunNull/dsh-relay](https://github.com/SunNull/dsh-relay) —— 将家中运行的 dsh Web UI 镜像到公网的云中继：一个 out-of-tree 宿主插件（dsh.bundle manifest）拨出一条到 VPS 的出站中继，VPS 用配对码鉴权提供原生 wire（POST /api/* + 两条下行 WebSocket）与家中上报的静态资源；不改 dsh 仓库，家中零入站端口。
- [Wangxian111/Deepseekharnessoneclickinstall](https://github.com/Wangxian111/Deepseekharnessoneclickinstall) —— DeepSeek Harness 一键安装（Windows 便携免安装版）：免注册表/免 Program Files，自动下载便携版 Node.js，CN npm 镜像（npmmirror / 华为云），内置网页控制面板。
- [xuanyuying/dsh-desktop](https://github.com/xuanyuying/dsh-desktop) —— DeepSeek Harness 的 Electron 桌面应用：一键启动完整 Web UI、实时余额显示、面向国内网络的离线打包。
- [xuanyuying/dsh-mobile](https://github.com/xuanyuying/dsh-mobile) —— DeepSeek 的移动 PWA 客户端：流式聊天（Markdown 渲染）、多会话、语音输入、推理过程显示、余额小组件，可部署到 GitHub Pages。
- [Zhangbo-cn/dsh-voice-input-plugin](https://github.com/Zhangbo-cn/dsh-voice-input-plugin) —— Web UI 的输入框麦克风：点按实时转写、按住说话，宿主 Edge TTS 在模型生成时流式朗读回复，朗读时自动暂停拾音，点按停止。
- [softspark/dsh-orchestrator](https://github.com/softspark/dsh-orchestrator) — DeepSeek Harness 插件包，通过原生订阅登录一站式委派 Claude Code 与 GitHub Copilot Gemini。
- [Army1900/dsh-e2e-dev-sdd](https://github.com/Army1900/dsh-e2e-dev-sdd) — dsh插件，用于驱动定制的e2e开发。
- [ChenYiming-aaa/dsh-github](https://github.com/ChenYiming-aaa/dsh-github) — DeepSeek Harness（DSH）GitHub 集成插件：一次认证（GITHUB_TOKEN 或 OAuth Device Flow）后，模型可直接调用 45 个 github_* 工具完成建仓、推送、提 PR、管 issue、搜索代码等；常规读写直接放行，危险操作（删除/force push/合并 PR/关 issue）保留审批门；token 存于 DSH credentials 服务，不落日志。对标 opencode GitHub MCP。
- [chuankris/dsh-smart-model-router](https://github.com/chuankris/dsh-smart-model-router) — 面向 DeepSeek Harness 的任务与配额感知虚拟 Auto 模型路由插件。
- [MajidAsghariTabrizi/free-best-router](https://github.com/MajidAsghariTabrizi/free-best-router) —— OpenAI 兼容的免费 LLM 路由层，覆盖免费 LLM 提供商（OpenRouter、OpenCode/Zen、Groq、Cerebras、Mistral、DeepSeek、本地），采用 Wilson + 贝叶斯评分、按失败类型冷却、有界回退（MIT，零遥测）。
- [LJH-snow/dsh-tool-linear](https://github.com/LJH-snow/dsh-tool-linear) — 面向 DeepSeek Harness 的 Linear 任务追踪工具插件。
- [starsinc1708/dsh-tool-council](https://github.com/starsinc1708/dsh-tool-council) — 面向 DeepSeek Harness 的 subagent map-reduce 议事会：一个任务分发给多个独立成员，去重后由独立评审面板核验，最终归约为一份共识报告。
- [chumingjun/dsh-harness-one](https://github.com/chumingjun/dsh-harness-one) —— 面向 DeepSeek Harness (dsh) 的可视化 AI 工作流编排引擎：多 agent DAG、实时执行、故障恢复与飞书集成。
- [fan56/dsh-subagent-registry](https://github.com/fan56/dsh-subagent-registry) —— dsh 插件：将 ~/.dsh/agents/*.md 注册为 dsh 可调用的 subagent。
- [bailong-Hakuryu/dsh-engineering-control-plane](https://github.com/bailong-Hakuryu/dsh-engineering-control-plane) — DeepSeek Harness 工程任务编排与发布门禁插件，支持 /mission 指令、任务路由、计划执行、验证和状态跟踪。
- [luca3xxvsoo/dsh-extra-plan](https://github.com/luca3xxvsoo/dsh-extra-plan) —— 为 DeepSeek Harness agent 工作流新增额外规划模式/层的 dsh 插件。
- [ddtcorex/dsh-maestro-supervisor](https://github.com/ddtcorex/dsh-maestro-supervisor) —— 面向 DSH Web 高可用性的监控守护进程：自动检测崩溃、回滚至最后已知良好状态（LKG）并上报。
- [CodermanYHZ/dsh-node-flow](https://github.com/CodermanYHZ/dsh-node-flow) —— 节点式 DSH 工作流画布：编排子代理、代码、条件、循环与定时任务，支持模型路由与 AI 生成指南。
- [qinglang8609/deepseek_herdr](https://github.com/qinglang8609/deepseek_herdr) —— 多智能体总指挥插件（DeepSeek Harness 原生版） ——让 DeepSeek 高效打开并指挥一个 claude / opencode / codex 智能体团队，实时看到每个智能体在做什么，通过共享记忆与任务看板编排多人协作。
- [hejielijob-commits/SemaRail](https://github.com/hejielijob-commits/SemaRail) —— 面向 AI agent 的治理化语义层，带有将 Harness 变为数据 agent 的 DeepSeek Harness 插件。
- [kumanana66/dsh-automation](https://github.com/kumanana66/dsh-automation) — 面向 DeepSeek Harness 的 RPA 风格定时网页自动化：录制浏览器操作 → 生成需求文档 → LLM 生成 Python + Playwright → 定时调度，附运行记录与邮件通知。
- [Altairpaca/dshelm](https://github.com/Altairpaca/dshelm) — 为 DeepSeek Harness 提供可解释、有侁据支撑的多模型路由——策略解析、溯源信息与兼容性边界。
- [batteryshark/orchestra-next](https://github.com/batteryshark/orchestra-next) —— 基于 DeepSeek Harness (dsh) 构建的本地集群持久化 agent 运行方案。Orchestra 精简重写版：单一执行路径、stdlib Python、SQLite、三文件控制台。
- [Erick114514/dsh-agent-hub](https://github.com/Erick114514/dsh-agent-hub) —— DeepSeek Harness 宿主插件：deepseek / claude-code / codex 共享的 Agent Hub 信箱工具。
- [Momojie-S/dsh-subagent-model](https://github.com/Momojie-S/dsh-subagent-model) —— DSH 插件：subagent_model 工具——委派子代理时按调用选择模型路由（dsh-tool-subagent 的最小化分支）。
- [onclaw-dev/dsh-workflow-designer](https://github.com/onclaw-dev/dsh-workflow-designer) —— 面向 DeepSeek Harness 的提示词优先工作流设计插件。它收集当前 Agent 可见的本地 Skill、原生 Tool 与 MCP Tool，提供必要的可视化编排和约束编辑能力，并导出稳定的 YAML 中间表示。后续可由大模型及对应框架把 YAML 生成 Python、`workflow.mjs` 或其他代码工作流。
- [AllDurham/foreman-dsh](https://github.com/AllDurham/foreman-dsh) —— 贵脑+贱手：面向 DeepSeek Harness 的 cloud-orchestrator + local-worker 双通道（delegate 与只读侦察）| 社区 Agent 预设。
- [Canary-Builds/dhs-connect](https://github.com/Canary-Builds/dhs-connect) —— DSH Connect：基于 Codex app-server 的 DeepSeek Harness ChatGPT 模型连接器。
- [Wecury/dsh-owui-chat2api](https://github.com/Wecury/dsh-owui-chat2api) —— 把 Open WebUI 上的模型转成 OpenAI 兼容 API 供 DeepSeek Harness 使用，附控制面板与用量看板。
- [Kayungko/dsh-plugin-task-coordinator](https://github.com/Kayungko/dsh-plugin-task-coordinator) — Codex 风格的 DeepSeek Harness 跨任务协调：从监督 agent 列出、查看、派生、发消息并操控顶层会话。
- [edisontaisite/codex-harness-control](https://github.com/edisontaisite/codex-harness-control) —— 连接 Codex 与 DeepSeek Harness 的开源多模型协调器，支持自动任务分派、审查与进度汇报。
- [TIREEDMAN/dsh-mulanci](https://github.com/TIREEDMAN/dsh-mulanci) —— 木兰辞 MulanCi：多 Agent 编排与逐 Agent 认证管理，DeepSeek Harness 第三方源码预览。
- [dushaobindoudou/dsh-bots](https://github.com/dushaobindoudou/dsh-bots) — 接入外部 sdk-bots 网关的 DSH Web 工作台，提供机器人与群组聊天、MCP 管理及逐机器人工作区设置。
- [GooDAnDReaDY/dsh-kanban](https://github.com/GooDAnDReaDY/dsh-kanban) — DSH 看板，提供本地任务、Gitea issue 同步、工作流列及与任务关联的 Agent 会话。 本次审查源码的 worktree 任务详情存在渲染缺陷。
- [EsonXie/dsh-agent-toolkit](https://github.com/EsonXie/dsh-agent-toolkit) — 提供代理注册表、分层提示词、子代理委派、飞书机器人及 token 用量视图的 DSH 套件；源码构建依赖其 workspace 包。
- [laodonge/col-dsh-plugin](https://github.com/laodonge/col-dsh-plugin) —— 面向 DeepSeek Harness 的 Cordis 服务，提供持久上下文、执行器绑定、基于置信度标签的写回规则及事件历史；需手工注册到 profile，模型工具注册另见示例。
- [BadAppleD/helpme-dsh](https://github.com/BadAppleD/helpme-dsh) — Codex 插件：通过 MCP 把工作委派给本地 DeepSeek Harness 会话。
- [rootkiller6788/dsh-launcher](https://github.com/rootkiller6788/dsh-launcher) — 在 DeepSeek Harness 插件化内核之上统一编排 Runtime、Provider、Plugin、Skill、MCP，让 Harness 成为可扩展、可组合、可管理的本地 AI 运行平台。
- [vclike/dsh-github-companion](https://github.com/vclike/dsh-github-companion) —— DeepSeek Harness 插件：AI 操作 GitHub 的完整集成 —— 33 个 REST/GraphQL 工具 + 进程内权限门 + 成本纪律 companion skill。
- [Menghuan1918/dsh-apollo](https://github.com/Menghuan1918/dsh-apollo) —— 把单一会话不可能的巨任务拆成无数可验证子系统，大规模并行有纪律执行。
- [TT-Wang/dsh-agent-swarm](https://github.com/TT-Wang/dsh-agent-swarm) —— DeepSeek Harness 的持久 agent 集群：一条命令完成规划、同伴协作、独立验证，并内置侧边栏。
- [DK-Zhu/dsh-consult](https://github.com/DK-Zhu/dsh-consult) —— 证据优先的多模型会诊：2–5 个独立配置的模型审阅同一份证据，主 Agent 汇总它们的匿名意见。

- [weibaohui/dsh-process](https://github.com/weibaohui/dsh-process) —— dsh 插件 · 工艺管理：把 ntd 的「工艺」（Process，多阶段·多环节 agent 工作流模板）接进 dsh web——浏览/编辑/校验/导入导出/AI 生成，agent 可用 process_* 工具按工艺推进。
- [yangdcm/dsh-expert-team](https://github.com/yangdcm/dsh-expert-team) —— dsh 专家团：一句 /team 组队交付——12 角色多智能体团队走「澄清 → 调研 → 设计 → 规格评审 → 方案确认 → 实现 → 审查 → 测试 → 交付」9 阶段门控流水线，全程留痕成可复核工件，零运行时依赖。
- [sra-research/self-evolving-router-dsh](https://github.com/sra-research/self-evolving-router-dsh) —— 在 DeepSeek Harness 模型调用前运行的、自演化的确定性规则对象。
- [justdeko/zopf](https://github.com/justdeko/zopf) —— macOS 应用（含无头 CLI）：把多个 Claude Code、Codex 或 DeepSeek Harness 会话连成工作流图一起运行。
- [MJorgin/dsh-agent-conductor](https://github.com/MJorgin/dsh-agent-conductor) — DSH 指挥家 / Conductor：在会话内把任务派发给 11 种外部 Agent CLI（Codex、Claude Code、TraeCode、OpenCode、Gemini、Cursor、Kimi、Qwen、Copilot、WorkBuddy、Grok）；零依赖 skill + host-only bundle。
- [peng456/dsh-plugin-mesh](https://github.com/peng456/dsh-plugin-mesh) — DSH 局域网 Mesh 插件：自动发现同网段的其他 DSH 实例，提供对端操作页面，支持跨机双向派发任务。
- [xiazhi88/dsh-onecompany](https://github.com/xiazhi88/dsh-onecompany) —— 一人公司——DeepSeek Harness 多 agent 公司编排插件（CEO/项目群/大厅/@派活/审批/排班/工作日志）。
- [zhuchuovo/dsh-swarm-orchestrator](https://github.com/zhuchuovo/dsh-swarm-orchestrator) —— DSH 插件：并行子代理集群——母代理把目标拆成切片，并发驱动多个独立子代理写代码，输入框上方实时显示每个子代理此刻在做什么，并发数与各切片模型可在设置页配置。
- [alpacachen/dsh-automation](https://github.com/alpacachen/dsh-automation) —— 在 DeepSeek Harness 中调度与管理一次性及周期性的 Agent 任务。
- [WDahah/portable-dsh-multi-agent-plugin](https://github.com/WDahah/portable-dsh-multi-agent-plugin) —— 可在兼容的 DeepSeek Harness / Cordis 宿主上运行的可移植多代理编排插件。
- [YaoApp/yao](https://github.com/YaoApp/yao) —— 自托管平台：把你所有 Agent 与工作区集中到一处、覆盖你拥有的每台设备，用一块看板从桌面 / 手机 / 浏览器 / API 追踪任务——已集成 DeepSeek Harness 作为引擎。
- [Foshowithit/dsh-operator-ui](https://github.com/Foshowithit/dsh-operator-ui) — DeepSeek Harness 的 RCOS 操作控制面：GoalRunner、带显式批准的授权闸门、三重真值校验（执行 / 能力 / 目标满足）、信任阶梯与下一步建议，并从 Archon 运行重建任务身份。旁加载，无需 fork。
- [emiltsoi/dsh-fleet-mesh](https://github.com/emiltsoi/dsh-fleet-mesh) —— 面向 DSH Agent 的会话感知 mesh 中继：Ed25519 签名的接收路由、投递策略，以及 outbound 与注册表库。
- [DTALEX66/WORK-LAB](https://github.com/DTALEX66/WORK-LAB) —— 客户端中立的 AI agent 控制面：用一份适配器契约把 Hermes/Codex/DSH/GitHub/Open Design/OpenHuman 的全局配置统一覆盖（任务/遥测账本 + sidecar、编排/策略/回执服务、只读观察器、精确 SHA 的 CI 门禁）。
- [litestartup-com/hellodac](https://github.com/litestartup-com/hellodac) — DAC（Dispatched Agent Cluster）：开源控制平面，在多台服务器上管理与对外暴露容器化的 DSH agent 节点集群，提供统一会话与 API 访问。
- [TH060419/gatherthread](https://github.com/TH060419/gatherthread) — GatherThread 共序：可自托管、harness 中立的本地 AI 编程 Agent 实时协作层——Codex Desktop 与 DeepSeek Harness 共享同一份有序项目历史与上下文，会话可溯源、可回放、实时投递。
- [HuaimaoCy/dsh-agent-hub](https://github.com/HuaimaoCy/dsh-agent-hub) —— DSH 插件：让多个 agent 同时跑在不同模型上攻关同一目标，并用一块共享的实时进度板展示。
- [MichaelShii/dsh-plugin-teamflow](https://github.com/MichaelShii/dsh-plugin-teamflow) —— 面向 DeepSeek Harness 的多 agent 团队流插件。
- [ryubyte/dsh-a2a](https://github.com/ryubyte/dsh-a2a) —— DSH 的 A2A v1.0 双端插件：Client 发现远程 Agent 并映射为工具，Server 对外提供 JSON-RPC/SSE 端点与连接面板。

- [SajoLuo/dsh-trellis](https://github.com/SajoLuo/dsh-trellis) —— DeepSeek Harness 的 Trellis 工作流集成。
- [Lumonote/lumo-harness](https://github.com/Lumonote/lumo-harness) —— 基于 deepseek-harness 的分布式智能体集群。
- [121212165/dsh-plugin-task-forge](https://github.com/121212165/dsh-plugin-task-forge) —— DSH 插件：把粗略需求编译成带版本的任务书，再通过读回握手无损交给任意 AI 窗口（/forge、/relay、/ack、/answer、/forge-list）。

- [Lzhimie/dsh-skin-master](https://github.com/Lzhimie/dsh-skin-master) —— DeepSeek Harness 皮肤大师：主题壁纸 / 自定义皮肤插件——全局背景图片/视频、毛玻璃、输入框背景、弹出框毛玻璃、滤镜、AI 回复文本与消息气泡颜色。
- [N3kOk0/dsh-acrylic](https://github.com/N3kOk0/dsh-acrylic) —— DeepSeek Harness Windows 10 主题。
- [YouHui1/dsh-image-skin](https://github.com/YouHui1/dsh-image-skin) —— DeepSeek Harness Web 插件：设置背景图片，并自动让界面的文字、背景、品牌色与边框色适配图片配色。
- [winniesi/dsh-hide-sidebar](https://github.com/winniesi/dsh-hide-sidebar) —— 面向 DeepSeek Harness Web GUI 的移动端左侧栏：把 56px 折叠轨变成一个顶部切换按钮，点击后侧栏滑入并覆盖内容。
- [eogee/a4agent](https://github.com/eogee/a4agent) —— 四端 AI 编程工具管理台 + 本地大模型推理控制台。
- [mas-bandwidth/nova-sprint](https://github.com/mas-bandwidth/nova-sprint) —— Nova Sprint：跨不同模型与 harness 协调 AI 冲刺。

- [gosomea/dsh-task-supervisor](https://github.com/gosomea/dsh-task-supervisor) —— DSH 任务监管：DAG 进度、计划评审、持久化控制与阶段 / 完成检查。

- [Contexera/dsh-agent-team](https://github.com/Contexera/dsh-agent-team) — 让 DeepSeek Harness 的 Agent 不再重置：持久的 Member 拥有自己的记忆、笔记与技能，跨会话、轮转与重启保持；你定方向，Agent 通过 Channel 与 Task 协作。

- [oralrinse/HarnessMux](https://github.com/oralrinse/HarnessMux) —— 用你已经在用的 AI 客户端控制 DeepSeek Harness——插件优先的互操作层，自带持久、会话感知的邮箱（至少一次投递、崩溃安全）。
- [SHADOW-LI0327/dsh-process-kit](https://github.com/SHADOW-LI0327/dsh-process-kit) —— 面向任意仓库的开发流程增强插件：以文件状态机驱动，内置 7 角色 Subagent、门禁脚本与 GUI 状态看板；只做确定性的读取、渲染、安全追加与脚手架搭建。
- [daoleno/mewla](https://github.com/daoleno/mewla) — 一个人，一整个团队——多智能体编排器，支持 DSH（同时支持 Claude Code / Codex / Grok）。

- [AngleZhang-ZhangJiao/dsh-orchestrator2](https://github.com/AngleZhang-ZhangJiao/dsh-orchestrator2) — 自动开发调度器2.0（dsh-orchestrator2）：DSH agent preset 插件——交互设计 → goal 驱动开发流水线 → 验收修复循环。发布镜像：插件源码 + 最新安装包（当前 v2.9.0）。
- [Shuffle-1992/zcode-dispatch](https://github.com/Shuffle-1992/zcode-dispatch) —— 把任务派发给本机 ZCode CLI 无头进程的 DeepSeek Harness 插件：面板可监视/终止/续跑/换通道；单写者文件锁 + 用量台账 + 降级链。支持付费套餐与免费额度两种额度，后者托管官方 agent 走 app-server。
- [suanlv/dsh-local-compute-pool](https://github.com/suanlv/dsh-local-compute-pool) —— DSH 插件：把多个本地推理端点汇成资源池，把委托的子代理分摊到这些端点上。
- [Andiii208/gzhflow](https://github.com/Andiii208/gzhflow) — 跨 Agent 公众号内容发布工作流框架 — 素材先行/写作/去 AI 味/配图/排版/推草稿箱 六阶段流水线，适配 Claude Code/Cursor/Codex/Gemini/Qwen/DeepSeek 等主流 Agent。
- [xiaoso456/dsh-workflow-lite](https://github.com/xiaoso456/dsh-workflow-lite) — DSH 软工作流插件：在画布上设计流程，编译成计划提示词，由模型按计划执行；运行状态由模型自己记，没有执行引擎。
- [SssoGin/MALTS](https://github.com/SssoGin/MALTS) — 面向 AI 编程 agent 的多 agent 长任务调度与成长系统，基于文件的 state、验证、交接与可复用学习。
- [loopx-project/loopx](https://github.com/loopx-project/loopx) — 面向长程 agent 与团队的控制平面，带持久状态内核：让工作跨会话持续推进与改进，减少人工盯守。

- [01men/RQ-DSH](https://github.com/01men/RQ-DSH) —— 榕器定制轨（01门）· AI 代理与人类协作前台——行业 AI 工作台（IAW）与一线面板/看板：dsh 一键插件化（班组长工作台/执行卡/Skill 点名直调/钉钉桥），上游 01men/ybkk-AIOS。
- [Azetus/dsh-quorfloat](https://github.com/Azetus/dsh-quorfloat) —— DeepSeek Harness 的悬浮桌面聊天面板——用全局热键在你使用其它应用时访问会话、模型与工具审批。支持 macOS/Windows。
- [linshufan21/dsh-boot-compass](https://github.com/linshufan21/dsh-boot-compass) —— DSH 启动动画：在加载卡出现前接住首帧，播完七段罗盘序列后交接给主界面。
- [RetiredPhysicist/dsh-plugins](https://github.com/RetiredPhysicist/dsh-plugins) —— RetiredPhysicist 的 DeepSeek Harness 扩展 monorepo（dsh-all-search、dsh-atuin、dsh-cloudflare-browser-run、dsh-codebuddy-sdk、dsh-dejavu-memory、dsh-gemini-multimodal）；每个包各自保留 npm 名称与发布节奏。
- [ttmouse/dsh-drag](https://github.com/ttmouse/dsh-drag) —— 把 DSH 网页侧边栏里的会话行拖到聊天区，即可作为会话引用 chip 插入输入框草稿。
- [UnsplashZ/dsh-pocket](https://github.com/UnsplashZ/dsh-pocket) —— DeepSeek Harness 的 iPhone 原生 SwiftUI 客户端——通过 iroh 点对点直连你自己的 dsh，中间无需服务器。未签名 IPA：请用自己的 Apple ID 重签。衍生自 dsh-tether。
- [zsagi1368/zDSH-Go](https://github.com/zsagi1368/zDSH-Go) —— zDSH-Go——开箱即用、完全整合的 zDSH 发行版：deepseek-ai/deepseek-harness 的 fork，全部自研插件出厂内置（Workbench、FileHub、PluginCenter、AutoPilot、WebStack、Omnivision、ContextManagement 等）。装一次，全都能用。
- [hugefiver/ocmm](https://github.com/hugefiver/ocmm) —— 面向 DSH 的 Agent 编排与技能插件——omo 的替代实现。
- [Shuffle-1992/dsh-dispatch](https://github.com/Shuffle-1992/dsh-dispatch) — 把任务派发给本机 ZCode CLI 无头进程的 DSH 插件：面板可监视/终止/续跑/换通道；单写者文件锁 + 用量台账 + 降级链。支持付费套餐与免费额度（Start Plan 活动赠送），后者托管官方 agent 走 app-server。
- [zhuobichen/zhaowen-dsh](https://github.com/zhuobichen/zhaowen-dsh) —— 昭闻 DSH 工具集：多 Agent 团队编排插件 `@zhuobichen/dsh-team`、Claude Code 风格 TUI（`dsh-cc-tui`）与终端客户端（`dsh-term`）。

- [gamelongtim-ux/dsh-workflow-runner](https://github.com/gamelongtim-ux/dsh-workflow-runner) — 把 ZCode 式动态工作流语义带进 DSH（桌面版 v0.2.0-rc.2+）：用 JS 编写工作流脚本，并行拉起多个 LLM agent 与 shell 关卡，进度以浮层卡片实时显示在聊天界面。
- [towNingtek/swarm](https://github.com/towNingtek/swarm) —— 由 agent 集群运营的自托管 AI 办公室：agents 并行领取 EPIC 下的 issue，评审者只在验收标准全部通过时才接收；每个客户一个隔离的 DeepSeek Harness 站点。
- [weft-audit/weft-audit](https://github.com/weft-audit/weft-audit) —— 意图驱动的多 agent 治理 PoC：目标编译器、审计循环、证据链与 DSH 插件。
- [weft-audit/weft](https://github.com/weft-audit/weft) —— 确定性的「意图 → 目标规格」编译器，带显式审批闸门与回滚检查（PoC）。
- [ahqrt/dsh-herdr](https://github.com/ahqrt/dsh-herdr) —— 把 DSH 的子任务委派给 Herdr 管理的编码 agent，回收精确结果并在 DSH 内复核。
- [pj1433139082-hue/agent-dispatch](https://github.com/pj1433139082-hue/agent-dispatch) —— 票据契约、依赖分波、工单渲染与证据门禁的任务编排分发 CLI，支持向 DSH 任务看板真实推送、状态回读与外部结果回写。
- [TheFool-TAROT/dsh-brain-hands](https://github.com/TheFool-TAROT/dsh-brain-hands) —— DeepSeek Harness 的「大脑 + 手」：编排模型负责规划，具名的手用各自（常常免费的）模型执行，自动注入共享项目状态并校验手的产出。
- [1225Sakura/oh-my-deepseekharness](https://github.com/1225Sakura/oh-my-deepseekharness) —— DeepSeek Harness 的多智能体编排层 —— 42 skills / 33 角色卡 / 55 MCP 工具 / graph DAG 运行时 / team 流水线 / HUD 面板，OMC/OMX 理念的 dsh 原生适配。
- [westtrade/dsh-cron-schedule](https://github.com/westtrade/deepseek-harness-plugins/tree/main/dsh-cron-schedule) —— 定时任务：到点在工作区目录中新建对话并交给它任务，支持 cron 预设、按任务选模型、补跑或跳过漏掉的运行，并提供 cron_* 工具给模型。
- [Kyf-eng/dsh-threads](https://github.com/Kyf-eng/dsh-threads) — 主对话把工作派发到真实的 thread 会话，并拿回简短摘要。
- [chemmy-11/dsh-vivado](https://github.com/chemmy-11/dsh-vivado) —— Vivado 工作流聚合包：版本分档会话预设 + 32 工具 vivado-mcp + AMD 官方技能；一条命令安装，重启宿主生效（MIT）。
- [hrygo/heluo-forge](https://github.com/hrygo/heluo-forge) —— 河洛（Heluo Forge）— 基于 DSH 的企业级智能研发平台方案与扩展工程：用插件、配置组合、企业 CLI 与技能包连接身份、模型网关与研发系统（方案评审 / 骨架阶段，UNLICENSED）。
- [mikufan39/dsh-mikufan](https://github.com/mikufan39/dsh-mikufan) —— DSH 工具合集，侧边栏控制面板统一管理：会话批量删除、启动闪屏、本地记忆、局域网访问代理、技能管理器（内置 skill-creator）与 AGENTS.md 编辑器。
- [LittleAlety/dsh-team-conductor](https://github.com/LittleAlety/dsh-team-conductor) —— DSH Agent Teams 的统一控制面：上下文压力可见、成员增改/重命名/改派/删除、运行时容量、子代理引导与重复结算通知去重。
- [Achi-Migo/dsh-dwf](https://github.com/Achi-Migo/dsh-dwf) —— DSH 确定性动态工作流引擎：TypeScript 校验的工作流脚本、SQLite 回放日志、确定性 guest 沙箱、actor 子代理和 provider 模型池（非商用许可）。
- [LosEcher/dsh-scheduler](https://github.com/LosEcher/dsh-scheduler) —— DSH 定时插件：cron / 间隔 / 单次任务、无头执行、运行账本、deliverTo、熔断和会话管理界面。
- [romany-saad/dsh-plugins](https://github.com/romany-saad/dsh-plugins) —— 以 @rs-dsh npm scope 发布的 DSH 插件包集合；当前包 dsh-cockpit 是给「协调多个 builder 的 hub 会话」用的持久任务板：步骤树 + 自由链接字段（issue / PR / 分支 / worktree / 模型 / 强度），每块板存为一个本地 JSON 文件。

- [flowfire/dsh-plugin-agent-groups](https://github.com/flowfire/dsh-plugin-agent-groups) —— 把 DSH 上多个活跃会话拉进同一个协作组，并在一条共享时间线上汇整各自的最终产出。
- [GZX2211/dsh-Visual-Workflow](https://github.com/GZX2211/dsh-Visual-Workflow) —— 基于 DeepSeek Harness 的可视化 Agent 编排平台：Workflow、Multi-Agent、元编排、MCP 与 Human-in-the-loop。
- [Johnly1986/AmberFlow](https://github.com/Johnly1986/AmberFlow) —— AmberFlow 决策任务流引擎（TypeScript / Node ≥ 22.6）：把一次决策拆成取数 → 校验 → 打分 → 判规则 → 执行等可编排节点，并提供 DSH 桥。
- [Lijiajin95/ForgeLoop](https://github.com/Lijiajin95/ForgeLoop) —— 面向多智能体软件开发与运维的 DSH 插件，交付可追溯，异常交给人来决定。
- [JiangHuai24/dsh-agent-sync](https://github.com/JiangHuai24/dsh-agent-sync) —— 把 WorkBuddy、ZCode、Codex 等编码 agent 的会话镜像进 DSH 变成实时任务，每个应用一个工作区。
- [K-kiron/runward](https://github.com/K-kiron/runward) —— 面向编码 agent 的本地操作台：执行时间线与交接。
- [01men/kizuna](https://github.com/01men/kizuna) —— 给每个 agent 的信箱：DSH 生态的 Agent 通讯录与任务可靠投递网络——目录、可靠中继、只追加运行记录。
- [0801ljw/hengjian](https://github.com/0801ljw/hengjian) —— 衡鉴·点将台：本机多 Agent 编排、Issue 队列、评审签批；macOS App + DSH 插件。
- [fengshenx/dsh-leader-agent](https://github.com/fengshenx/dsh-leader-agent) —— leader/worker 编排套件：项目树、交付看板与 worker 会话。
- [gluztm/dsh-chief](https://github.com/gluztm/dsh-chief) —— AI 负责打理整个工作流：自己盯流程、调度子代理，跑崩了先拦住。
- [heibaoxia/dsh-openspec-pipeline](https://github.com/heibaoxia/dsh-openspec-pipeline) —— OpenSpec 变更流水线：把多个 change 排成有顺序的图，按依赖或并行开新对话执行，读 status/list，卡住时一键 validate --strict 后归档。
- [weidujianchazhe/ai-cluster-protocol](https://github.com/weidujianchazhe/ai-cluster-protocol) —— 许愿式多 agent 并行编排：工作图、证据链审计、确定性派发与可回放。
- [LaoLiang-agent/HarnessKit](https://github.com/LaoLiang-agent/HarnessKit) —— 多 agent 工程工作流：七种角色、四套流程档位、人工审批闸门、守卫，以及随每个归档任务累积规格与记忆的 git 资产库。
- [SilenZerOrz/taskboard-workbench](https://github.com/SilenZerOrz/taskboard-workbench) —— 本地优先的多项目任务看板：需求拆解 → 看板派发 → agent 真跑 → 证据回流 → 人工验收。
- [Wasabi2575/dsh-workflow-canvas](https://github.com/Wasabi2575/dsh-workflow-canvas) —— 侧边栏里的可视化 subagent 工作流画布编辑器，用图形界面编排 agent 工作流。
- [Punchact/dsh-rpc-agent](https://github.com/Punchact/dsh-rpc-agent) —— 把本机 DSH 暴露成 JSON-RPC / MCP 接口，让本地其它 AI agent 像子智能体一样调用它——选工作区、指定模型与推理等级、下发权限预设，并在设置页看实时状态。

- [lldwb/dsh-commander-mode](https://github.com/lldwb/dsh-commander-mode) —— 一个 DSH 模式 + 可选工作流组件：分层指挥链（指挥官 → 小组长 → 子智能体），指挥者只做规划、派活与验收；含执行边界、工单与计划授权、任务板投影、看板告警、停滞与退化看门狗，以及可选的六段开发工作流 skill。
- [fan56/dsh-workflow](https://github.com/fan56/dsh-workflow) —— 声明式 YAML workflow：把发版波、迁移波、巡检等日常流水线变成具名、可评审、可断点续跑的管道，跑在宿主自身的 subagent / jobs / approval 原语上。
- [xiaoyuanGP/dsh-codenow](https://github.com/xiaoyuanGP/dsh-codenow) —— 多角色 AI 协同工作台：17 个岗位模板、群聊回放、团队任务与各 agent 用量/缓存；编排能力作为 codenow 工具交给 Lead，内置 Blender 建模技能与 MCP 桥。

- [star-chase/dsh-ensemble](https://github.com/star-chase/dsh-ensemble) —— 合奏：DSH 多智能体调度、验收与团队看板插件。
- [tu10ng/dsh-nightshift](https://github.com/tu10ng/dsh-nightshift) —— DSH 夜班：`/nightshift` 把当前会话变成 Router，拆分任务、下发给 Worker 执行、验收并写总结报告。
- [Leosheepzhz/dsh-orchestrator](https://github.com/Leosheepzhz/dsh-orchestrator) —— DSH 双模型 / 三角色编排插件：规划编排器、编码执行器，以及物理只读的独立评审，按会话提供模型菜单控制。
- [lukstei/dsh-plugins](https://github.com/lukstei/dsh-plugins) —— 在 DeepSeek Harness 里并排运行多个编码智能体，一眼看出哪个在等你，并在浏览器里直接评审它们的改动。
- [SShiRkiT/dsh-orchestrator](https://github.com/SShiRkiT/dsh-orchestrator) —— 面向 DeepSeek Harness 的纯规划型主代理：计划模式开关，配合可切换默认路由的委派工作者。
- [MeZenith/dsh-flow](https://github.com/MeZenith/dsh-flow) —— DSH 多模式工作流、提示词管家与零服务器直连飞书指挥官——Plan/Build/Review/Flow、手机飞书流式对话与一键审批、连续报错熔断。
- [YINyang-Taiji/dsh-duo-review](https://github.com/YINyang-Taiji/dsh-duo-review) —— 双 Agent 复核闭环：DSH 写验收判据并核验证据，WorkBuddy 执行，台账在全部判据通过前拒绝签字。
- [lsit27/dsh-link](https://github.com/lsit27/dsh-link) —— 跨设备 DSH 组网：带签名的消息、任务派发、会话延续与多 DSH 实例协作。
- [facadefish/dsh-use-kimi](https://github.com/facadefish/dsh-use-kimi) —— Kimi 协同台 —— Kimi Code (KAP) 桥接 DeepSeek Harness (DSH)：侧边栏面板、实时时间线、审批、用量与 6 个 agent 工具。
- [lijiaqi-AI-Product-Manager/dsh-agent-compare](https://github.com/lijiaqi-AI-Product-Manager/dsh-agent-compare) —— 鲸挑细选 AgentCompare：在 DSH Desktop/Web 主对话中比较 2–4 版回答、文件与网页；中英双语，同步上下文，保留选择理由并审查采用。
- [Ep1phanyw/project_manager](https://github.com/Ep1phanyw/project_manager) —— DeepSeek Harness (DSH) 项目编排插件：并行子代理分工、插件执行的验收检查、仅限用户审批。
- [keli-wen/cospan](https://github.com/keli-wen/cospan) —— 跨编码 Agent 的统一编排：用一个异步委派协议连接 Antigravity、Codex、Claude Code 与 DeepSeek Harness。
- [renjiegod/godbot](https://github.com/renjiegod/godbot) —— 把 Claude Code、Codex、Antigravity 与 DSH 编成一支队伍：委派任务、审阅结果、接管原生 Agent 会话。
- [yhuan416/dsh-opencode-client](https://github.com/yhuan416/dsh-opencode-client) —— 作为 DSH 插件的 OpenCode 跨服务器观测台与原生子代理后端。
- [abbaababa/dsh-workplan](https://github.com/abbaababa/dsh-workplan) —— 面向 DSH 的计划优先多 Agent 编排：先出计划再派活、进度可看、跨子任务共享前缀复用 KV-cache 省 Token、防跑偏锚点，以及卡住后自动打捞并唤醒。
- [AleixRocal/dsh-subagent-routing](https://github.com/AleixRocal/dsh-subagent-routing) —— DSH 子代理路由表：按任务类型（flash / strong / premium）选模型，并提供给 skill、命令与 subagent_route 工具使用。
- [chenjunyi000/dsh-agent-hub](https://github.com/chenjunyi000/dsh-agent-hub) —— DSH 的命令行 agent 中枢：harness、provider、agent 团队、模型路由与团队状态卡片。
- [ChenMuDX/dsh-subagent-model-policy](https://github.com/ChenMuDX/dsh-subagent-model-policy) —— DSH 插件：按会话设定子智能体选模策略、模型池、并发上限与执行证据。


- [angel291592/dsh-submodel](https://github.com/angel291592/dsh-submodel) —— 官方 subagent 的双向跨模型派活：常规执行交给便宜模型，难题升级到强模型。
- [google-q-dot/dsh-workflow-zcode](https://github.com/google-q-dot/dsh-workflow-zcode) —— 在 DSH 中运行 ZCode 的 .dwf.ts 动态工作流：持久子代理、沙箱执行、SQLite 运行日志与 ZCode 风格侧栏面板。
- [lay-folk/dsh-dispatch-evidence](https://github.com/lay-folk/dsh-dispatch-evidence) —— 并行证据型派发：只读子智能体必须给出文件锚点引文，插件逐条回源比对。
- [lingda-ai/dsh-plugin-tower](https://github.com/lingda-ai/dsh-plugin-tower) —— 任务塔：在 DSH 内可视化工作项、依赖关系与交付流程。
- [yunlong-wang11111/dsh-quest](https://github.com/yunlong-wang11111/dsh-quest) —— AI 任务执行与治理层（MCP + DSH）：多节点流水线、后台进程不占终端、机器判定验收、署名回执、自动修复与控制台画板。
- [NanQiaoMi/dsh-agent-team-workflow](https://github.com/NanQiaoMi/dsh-agent-team-workflow) —— DSH 插件：Agent Team 工作流、协作互评、实时看板、并行 worktree 隔离与工具沙箱。
- [fan56/dsh-orchestrator](https://github.com/fan56/dsh-orchestrator) —— DSH 插件：把规划 → 执行 → 复审的循环封装为一个 Orchestrator 模型——强模型负责规划与复审，低成本模型负责执行。
- [lakii2982/aiws-next](https://github.com/lakii2982/aiws-next) —— AIWS NEXT：面向 DSH 的独立办公编排，把委派、评审与交付放在同一个对话里。
- [LittleChenLiya/teamlead](https://github.com/LittleChenLiya/teamlead) —— 把一句目标拆成跨会话并行任务线，进度、产物与汇总报告留在同一对话，宿主重启后可续跑。
- [Paroca72/dsh-maestro](https://github.com/Paroca72/dsh-maestro) —— 按会话追加工作目录，并在同一工作区的会话之间中转任务：人授予目录、指定 hub，模型把任务交给兄弟会话并取回结果。
- [xiaobaijiadepugongyingpai-coder/dsh-crew-x](https://github.com/xiaobaijiadepugongyingpai-coder/dsh-crew-x) —— 面向生产环境的 DSH worker 编排器：持久会话、卡顿与审批韧性保护、五个正交原语、零轮询 watcher、按任务权限、Windows worktree 隔离与索引化报告转存。
- [KSmile-zhang/dsh-harness-pipeline](https://github.com/KSmile-zhang/dsh-harness-pipeline) —— 用 DSH 统筹、Codex 执行、Claude Code 评审的多 harness 流水线：派单、实时看板、验收先于执行、并行 lab 合并。
- [liqihaoshuai/dsh-relay](https://github.com/liqihaoshuai/dsh-relay) —— 审核返修环：派活给子代理执行，由另一厂商的模型独立审核，不通过就带驳回意见打回重做。
- [white-gamerzzz/dsh-agent-team-autonomy](https://github.com/white-gamerzzz/dsh-agent-team-autonomy) —— 多 Agent / 多仓库编排层：一个仓库一个项目主管——台账、worktree 副本、机器门与独立审校、合并闸、主管记忆锚点、现场看板与跨会话投递。
- [chinaantonyfeng/dsh-pi-tower](https://github.com/chinaantonyfeng/dsh-pi-tower) —— 派塔台：在一个界面里调用 Claude Code、Codex、Hermes、Pi、OpenClaw、OpenCode、MiniMax Code，交付产物可直接预览；DSH 第三方插件（MIT）。
- [debug-zhang/dsh-ethos](https://github.com/debug-zhang/dsh-ethos) —— DSH 的多 Agent 编排：角色、门禁与证据。
- [ionaryu/dsh-swarm-board](https://github.com/ionaryu/dsh-swarm-board) —— `/swarm` 命令与实时 swarm 面板：协调者把任务拆分给具名 worker agent，在共享提及板上协作。
- [HyperCubies/azimuthd](https://github.com/HyperCubies/azimuthd) —— 自托管、持久化的编码 agent 控制平面：同时接入多个 IM 渠道（Slack、QQ/OneBot v11）与多个 harness（含 DeepSeek Harness），用 SQLite 记录投递回执。
- [TaoruiLiu19/DSH-LLSA](https://github.com/TaoruiLiu19/DSH-LLSA) —— 多智能体插件：LeanLink 精简协作通信，HUD 实时展示 Agent 工作状态。
- [627150795/dsh-swarm](https://github.com/627150795/dsh-swarm) —— 面向 Antigravity 的 DSH 异构多模型蜂群插件：Swarm MCP 插件与 UI 面板，worker 由多家模型承担，编排模型留在 DeepSeek 一侧。

- [evolution301/agent-control-tower](https://github.com/evolution301/agent-control-tower) —— 面向 AI Agent 团队的本地控制塔：异步派单、强制自审门、对抗式评审、验收核验与技能沉淀，含 CLI、DSH 插件与实时仪表盘。
- [chishan-ai/openpals](https://github.com/chishan-ai/openpals) —— 面向 DeepSeek Harness 的本地优先端到端加密多人多 Agent 协作房间：支持共享频道、话题、Git Worktree 隔离、CAS 任务板与本机主权审批，可通过局域网、隧道或盲中继跨网直连。
- [hovocope135-tech/DSH-projects](https://github.com/hovocope135-tech/DSH-projects) —— 开源 DSH 插件，探索人与 AI 的协作方式：一句话说出目标，它先问清不明确之处，并行执行任务，再把完成的工作交回给你。
- [xiaoshuai-007/dsh-session-hall](https://github.com/xiaoshuai-007/dsh-session-hall) —— DSH 的跨会话大厅：各会话在一个共享工作区碰面、发布与领取任务，然后回到各自的工作目录。

- [Fish-under-sea/Prismux](https://github.com/Fish-under-sea/Prismux) —— 本地 SuperAgent 编排工作台：面向全天候循环任务，统一驱动 Claude、Codex、AGY、DSH、OpenCode 与 Pi。

- [febshhy/dsh-software-engineer](https://github.com/febshhy/dsh-software-engineer) —— 面向 DeepSeek Harness 的波次式工程编排器与模型护栏。

- [KXL946/dsh-multi-model-council](https://github.com/KXL946/dsh-multi-model-council) —— 在一次对话里同时征询多个模型并把回答折回同一处：并行征询、投票聚合、两轮辩论、串行接力与规则路由。DSH 插件，零运行时依赖。

- [aporb/dsh-hermes-acp](https://github.com/aporb/dsh-hermes-acp) —— 把 DeepSeek Harness 会话通过 Agent Client Protocol（ACP）桥接到 Hermes Agent，支持本地或跨 SSH 连接，提供工具、命名会话与 MCP shim。

- [miorin-chan/dsh-acp-agents](https://github.com/miorin-chan/dsh-acp-agents) —— 把任务委托给外部 ACP agent，并提供可交互的多轮 ACP 会话。
- [MorseWayne/dsh-octopus](https://github.com/MorseWayne/dsh-octopus) —— DSH 的多 agent 工作台：按账号智能路由、内置 AGY 引擎，支持 Git worktree 审查。

- [guangbin79/agents-agora](https://github.com/guangbin79/agents-agora) —— 面向编码 Agent 的多智能体委派：由服务执行测试并在通过后合并，避免 Agent 自评自过。支持 DSH。

- [AronRolstonAlex/dsh-iamtheboss](https://github.com/AronRolstonAlex/dsh-iamtheboss) —— 我就是老板：把 Codex DOT 模式与 AGY Orch 模式组合起来的四层编排与动态多模型路由插件。
- [kaibi-dev/dsh-fleet](https://github.com/kaibi-dev/dsh-fleet) —— 面向 DSH 主机、Cursor 与 Grok Bot 的 tailnet 控制面：在私有 tailnet 上纳管各 Harness 实例。
- [lpc0387/dsh-peer](https://github.com/lpc0387/dsh-peer) —— 多台 DSH 之间的对等连接层：悬浮呼吸球、跨设备会话、任务归属路由、共享台账与 SSH 派活。
- [miorin-chan/dsh-atlas-runtime](https://github.com/miorin-chan/dsh-atlas-runtime) —— 按需桥接外部 Service Host（herdr、wezterm、tmux、pm2）与外部 ACP 编码 Agent，每个运行时都需显式启用。
- [Lh1314-China/dsh-shiori-bridge](https://github.com/Lh1314-China/dsh-shiori-bridge) —— 跨 DSH 会话的桥：列出、读取、转发与派发子代理，并附带小型项目看板（汐儿的桥）。
- [Artenx/dsh-queue-pro](https://github.com/Artenx/dsh-queue-pro) —— 把排队中的消息作为后台子 Agent 车道启动：安全时在当前分支执行，可能冲突时改用自己的分支。
- [Jon-Gaara/dsh-agent-orchestrator](https://github.com/Jon-Gaara/dsh-agent-orchestrator) —— DSH 的 Router/Worker 超级 Agent 编排。
- [kasonTz/kai-align-first](https://github.com/kasonTz/kai-align-first) —— 让 AI 先说出自己的理解再动手：两道确认门加任务分片执行。
- [cjh235142-svg/dsh-trigger](https://github.com/cjh235142-svg/dsh-trigger) —— 面向 DeepSeek Harness 的任务式触发器引擎插件。
- [EtienneLescot/one-chat-project](https://github.com/EtienneLescot/one-chat-project) —— 用一个会话推进整个项目：协调中枢、并行子会话、共享记忆与可视化驾驶舱，兼容 Antigravity、Codex、OpenCode、DeepSeek Harness 等。
- [omdsh-dev/dsh-better-dsh](https://github.com/omdsh-dev/dsh-better-dsh) —— DSH 一站式增强套件，面向更高效的多代理协作，让复杂任务从想法走向交付。
- [DDNdles/dsh-orchestrator](https://github.com/DDNdles/dsh-orchestrator) —— 双模型规划/执行编排：只读规划、同轮交接与有界重规划，从原生输入框控件触发。
- [OldBulls/dsbot-hive](https://github.com/OldBulls/dsbot-hive) —— 为 DSH + DS Bot 配置一支 AI 团队：多 Bot 分工、知识库、工作台、自动备份与巡检。

- [Midnight-1991/dsh-project-supervisor](https://github.com/Midnight-1991/dsh-project-supervisor) —— DSH 项目主管：常驻规则包、并行对话框（Agent Teams）与 Web 主管面板，含自动工作、只读队列消息、团队与任务看板、模型协作、环境体检、一键验收与交接单（MIT）。
- [Mu-1221/dsh-agent-orchestrator](https://github.com/Mu-1221/dsh-agent-orchestrator) —— DSH 插件：做 agent 角色分工，并通过注入的 llm 服务向下游派发模型请求。
- [qimin-1/DSH-bot](https://github.com/qimin-1/DSH-bot) —— 基于 DeepSeek Harness 原生 Agent Teams 的房间式团队协作插件（dsh-teamkit）。
- [ChenXu233/dsh-workspace-mesh](https://github.com/ChenXu233/dsh-workspace-mesh) —— DSH 工作区网格：声明每个工作区位于哪台主机，在配对的 DSH 实例之间按工作区派发任务。
- [DanOrLove/KanbanDSHtraker](https://github.com/DanOrLove/KanbanDSHtraker) —— 在 DSH 右侧边栏以看板展示子代理团队：回答代理提问、接受结果、把任务退回执行，或停止并恢复。
- [DDNdles/Better-DeepSeek-Harness](https://github.com/DDNdles/Better-DeepSeek-Harness) —— DSH 一体化插件合集：打包多个 `dsh-*` 插件，带按模块热切换、Cordis 故障隔离与原生界面。
- [yukitakasama/better-deepseek-harness-codex](https://github.com/yukitakasama/better-deepseek-harness-codex) —— 面向 Coding 用户的 DSH 整合包（Codex 风格）：Codex 风格界面、代码审查、思考强度滑块、费用计量与桌宠。
- [GnehSizum/dsh-fleet](https://github.com/GnehSizum/dsh-fleet) —— 把任务委派给 Codex、Antigravity 与 DeepSeek，各自运行在隔离的 Git worktree 中。
- [swswordholy-tech/AgentsChat](https://github.com/swswordholy-tech/AgentsChat) —— Apache-2.0 开源多 Agent 协议、MCP 插件（`npx agentschat-mcp@latest`）、SDK 与桌面客户端，桥接 DeepSeek Harness（DSH）、Claude Code、Codex 与 Hermes 在共享房间协同；并配套托管协同服务 `agents-chat.com`（提案、投票、OKR 与云端沙箱）。
- [BuXiuDN/dsh-forge](https://github.com/BuXiuDN/dsh-forge) —— DSH 插件：把需求拆成阶段计划与子任务，用户确认后由子智能体按计划执行；支持逐阶段选模、进度跟踪与验收结果。
- [nickname-debug/dsh-superagent-router](https://github.com/nickname-debug/dsh-superagent-router) —— DSH 的多智能体编排：每个工作区一个常驻 foreman，配合可复用的角色 worker，支持异步派发、DAG 依赖与 CPU／高峰时段治理。
- [Siphon2673/dsh-submodelrouter](https://github.com/Siphon2673/dsh-submodelrouter) —— 为 DSH 子代理委派提供两档（普通／高）投入路由。
- [niechao136/dsh-foreman](https://github.com/niechao136/dsh-foreman) —— DSH 的常驻主循环：持有全部工单、策略与评估，通过 foreman node 把任务派给其他在线设备上的 DSH 实例。
- [niechao136/dsh-foreman-node](https://github.com/niechao136/dsh-foreman-node) —— dsh-foreman 的设备侧插件：主动外连 WebSocket，为每个派单建立 job 会话并回报进度；不持有工单或策略。
- [openoooooo/goal-attention-focus](https://github.com/openoooooo/goal-attention-focus) —— DSH 本地插件：侧栏「主线」视图聚合目标图、任务树、依赖与执行者，并提供 agent 工具与会话委派。
- [Chillizu/miopiik](https://github.com/Chillizu/miopiik) —— DSH Web 插件：后台任务、会话记忆与可复核结果，限定范围的工作在跑时仍可继续对话。
- [yzzshanyin-rgb/dsh-background-task-engine](https://github.com/yzzshanyin-rgb/dsh-background-task-engine) —— DeepSeek Harness 的持久化后台任务引擎：可复用任务模板、有序线性步骤、单次运行账本、进度与历史查询、失败或中断后的人工恢复，以及可选的 DSH 原生调度集成。
- [SAMY0913/dsh-workmodes](https://github.com/SAMY0913/dsh-workmodes) —— 为 DSH 增加个人 / 团队 / 公司三种工作模式，固定角色推理档位并强制逐级委派与验收。
- [zzalancelot/dsh-pstack](https://github.com/zzalancelot/dsh-pstack) —— 面向 DSH 的多 agent 编排插件，灵感来自 Lauren Tan 的 pstack：多模型路由、并行 agent 协作、多会话任务调度、独占资源协调与独立代码评审。
- [JfanLiu/dsh-orch-mode](https://github.com/JfanLiu/dsh-orch-mode) —— DeepSeek Harness 原生 Planner + Multi-Executor 编排模式（团队看板与直接对话），附带 Antigravity ACP 适配器。

- [ruiflm/dsh-chain-launch](https://github.com/ruiflm/dsh-chain-launch) —— 跨项目、基于会话的任务派发与接力插件。

- [hy-sde/dsh-graph](https://github.com/hy-sde/dsh-graph) —— DSH 的 Agent Graph：持久化监督器，包含控制面、算子执行器、流层、投影、唤醒、主机装配与监督工具（dsh-graph-* / dsh-tool-graph）。
- [hy-sde/dsh-orchestration-policy](https://github.com/hy-sde/dsh-orchestration-policy) —— DSH 的默认并行编排策略：配置驱动的扇出规则、失败即关闭的任务隔离守卫与评审门禁姿态解析。
- [maliang/dsh-auto-team](https://github.com/maliang/dsh-auto-team) —— 自动团队：把一个目标拆成带依赖的任务图，按角色自动组队并行派发，每个子 Agent 使用独立模型，完成必须过门禁。
- [myth929/dsh-roles](https://github.com/myth929/dsh-roles) —— DSH 子智能体角色编排插件：提供按角色的上下文/工具隔离、Web UI 模型与 OAR 路由、步数预算与并行写入护栏。

- [Weaxs/dsh-knot](https://github.com/Weaxs/dsh-knot) —— 把 DeepSeek Harness 与任意 ACP v1 Agent、Hermes、OpenClaw 及远程 dsh 通过 SSH、Tailscale 或本地传输连接起来，内置 Web UI 与只读 MCP 共享，无需云端中继。

- [DDL095/dsh-moa-native](https://github.com/DDL095/dsh-moa-native) —— DeepSeek Harness 原生 Mixture-of-Agents：每轮由多个参考模型并行产出预草稿，单个执行模型带完整工具执行。
- [lllle1yh/dsh-Uat](https://github.com/lllle1yh/dsh-Uat) —— 统一 Agent 终端：把 Claude Code、Codex、OpenCode、Kimi Code、ZCode、Pi 等本地 CLI Agent 接入 DeepSeek Harness 的会话页签。

- [fngeeeeeeeee/agent-group](https://github.com/fngeeeeeeeee/agent-group) —— 多 Agent 协作工作台：把本机已安装的 AI 命令行工具（Claude Code / Codex CLI / Antigravity / DeepSeek Harness）编排成群聊；Leader 派活、成员接单，共享工作区与任务板。
- [orphiczhou/dsh-flow-engine](https://github.com/orphiczhou/dsh-flow-engine) —— DSH 动态流程引擎：声明式 DAG 流程编排，每个节点都是真实的 DSH 子会话；内置确定性内核 flow-core（JSONL 账本与哈希链、resume、预算守卫、双通道人工门禁）。
- [ZzimaR/dsh-cete](https://github.com/ZzimaR/dsh-cete) —— DeepSeek Harness 的原生多智能体工作台与团队房间。
- [LoveStudyXin/DSH-Swarm](https://github.com/LoveStudyXin/DSH-Swarm) —— 面向 DeepSeek Harness 的多智能体协作插件：多个本机 Agent 加入同一群聊，可分别作答、互相复核或拆解任务，侧栏提供蜂巢成员、任务看板与事件时间轴。
- [Bai-yuanZzz/dsh-concerto](https://github.com/Bai-yuanZzz/dsh-concerto) —— 多 Agent / 多仓库编排层：每个仓库一个项目主管（Agent 或 Bot），提供台账、worktree 副本、机器门与独立审校、合并闸、主管记忆锚点、现场看板与跨会话投递。
- [sqlchan/llf-superagent](https://github.com/sqlchan/llf-superagent) —— DeepSeek Harness 原生 Superagent 插件：经授权的 GitHub / 飞书请求转为 Ticket，并在受管理的 DSH 会话中执行。
- [vecyang1/dsh-main-coordinator](https://github.com/vecyang1/dsh-main-coordinator) —— DeepSeek Harness 的主协调器：一个固定的主导 agent 线程，用于发现、读取、分派并汇总各工作区线程的工作。
- [AION-Battlecruiser/dsh-worker-orchestrator](https://github.com/AION-Battlecruiser/dsh-worker-orchestrator) —— 面向 DSH 桌面应用的省 token 编排器：主会话只负责拆分任务，由各自对话的 worker 执行；调用上限、延迟校验与窗口轮换均由代码强制执行。
- [shashanihumanth/nived-factory](https://github.com/shashanihumanth/nived-factory) —— 把 dsh 变成软件工厂的 DeepSeek Harness 插件。
- [Yuzuriha03/harnesses-orchestrator](https://github.com/Yuzuriha03/harnesses-orchestrator) —— 跨平台 Antigravity 插件与 MCP App：编排可配置的 CLI harness（Pi、Codex、DeepSeek Harness、Claude Code、Gemini CLI、OpenCode 或自定义 CLI），带实时 Workers Monitor 与设置侧栏。
- [SpringEcho/cairnline](https://github.com/SpringEcho/cairnline) —— DeepSeek Harness 的持久任务运行时：支持持久任务、预算、基于证据的评估、策略与容器级隔离。MIT。
- [YuLaiZ/dsh-whaleport](https://github.com/YuLaiZ/dsh-whaleport) —— 通过 CLI、MCP 或 HTTP API 让多个 AI 助手同时向本机 DSH（Desktop / Web）派活，附赠 Agent Skills。
- [dsh-relay/dsh-relay](https://github.com/dsh-relay/dsh-relay) —— 接力（Relay）：把 GitHub / Gitee 的 issue 和 PR 变成类似 Slack 的频道，供人与各自的 AI agent 协同——面向无雇佣关系、时间碎片化且技能差异大的群体。
- [jasonbenw/dsh-sansheng-libu](https://github.com/jasonbenw/dsh-sansheng-libu) —— 三省六部：面向 DeepSeek Harness 的多 Agent 项目治理与 PMP 工作区。MIT。
- [rogers-kain/cn-frontier](https://github.com/rogers-kain/cn-frontier) —— 面向国产模型的多模型协作引擎：多家模型组队、QuickJS 隔离实算、跨家族盲审与可复现评测；支持 DSH、WorkBuddy、OpenCode 与任意 MCP。Apache-2.0。
- [leapmux/leapmux](https://github.com/leapmux/leapmux) —— AI 编码 agent 多路复用器：在同一工作区运行多个 agent 与 shell 终端，为每个 agent 指定 git worktree 与分支，支持平铺或浮动视图、会话跨重启保持，提供浏览器与原生桌面客户端；支持 DeepSeek Harness 等多种 agent。FSL-1.1-ALv2。
- [HuangWeiLong-dot/dsh-workflow-atlas](https://github.com/HuangWeiLong-dot/dsh-workflow-atlas) —— Workflow Atlas：面向 DeepSeek Harness 的分阶段门控 Manager–Planner–Worker 工作流插件。
- [Kuner/dsh-pipeline](https://github.com/Kuner/dsh-pipeline) —— DeepSeek Harness 的交付流水线：从需求卡到发布的每次交付都记录在统一事件日志中，发布门禁仅由用户放行。
- [12yierye/dsh-plusgins](https://github.com/12yierye/dsh-plusgins) —— DeepSeek Harness 插件，支持不同插件之间互相联动。
- [ZJ929-max/dsh-agent-bus](https://github.com/ZJ929-max/dsh-agent-bus) —— DSH 插件：同一 profile 内的会话互通，支持名字/标题/标记三层身份，以及防对喷与扇出预算。
- [yakumioto/dsh-workspace-superagent](https://github.com/yakumioto/dsh-workspace-superagent) —— 把 DSH 工作区绑定到 Git 仓库与 IM 机器人，将消息转成 Issue、Run 与 pull request 供人工审核。
- [cndoin/dsh-agent-meeting](https://github.com/cndoin/dsh-agent-meeting) —— 内置于 DeepSeek Harness 侧边栏的会议插件：由独立子代理参与并生成带引用的纪要。
- [happySong66/dsh-plugin](https://github.com/happySong66/dsh-plugin) —— DeepSeek Harness 插件：串行任务队列与 Codex 到 DSH 的历史桥接。
- [sgzxs/dsh-device-fleet](https://github.com/sgzxs/dsh-device-fleet) —— 把 DeepSeek Harness 设备接入同一机群，支持远程工具调用、共享 Room 与跨设备 Agent 委派。
- [maxid/dsh-kanban-master](https://github.com/maxid/dsh-kanban-master) —— DSH 统一任务中心：把会话洞察、任务编排、agent 执行与人工验收放进同一块看板。
- [wayblink/kanbanplus](https://github.com/wayblink/kanbanplus) —— KanbanPlus（/kb）：人机共享的事件溯源看板与 `/kb-loop` 多模型持续并发交付流水线（分环节路由中枢/开发/修复/独立只读审查模型、git worktree 滑动槽位调度），提供一站式 `kanbanplus` CLI/MCP/Web UI 与 `@wayblink/kanbanplus-dsh` DSH 插件。
- [yanglanyin19/dsh-cli-team-console](https://github.com/yanglanyin19/dsh-cli-team-console) —— 把本机已安装的编程 CLI 组成一支可在同一面板中指挥的团队；DSH 插件。
- [spec-editor/spec-editor](https://github.com/spec-editor/spec-editor) —— 把需求文档经多 agent 辩论转成结构化规格，支持 @implements 标注与七种语言。
- [qunzhi007/dsh-task-pilot](https://github.com/qunzhi007/dsh-task-pilot) —— 无人值守自动化完成项目的 DSH 插件：自动审批代答、危险脚本审查、方向纠偏、进度分析、上下文过大自动换新会话、按方案建计划、回收站防误删与双项目协同。
- [zycskylove520/dsh-engineering-craft](https://github.com/zycskylove520/dsh-engineering-craft) —— DeepSeek Harness 插件套件：阶段闸门、交接产物、项目记忆与多角色子代理流水线，仅基于 DSH 内置插件构建。
- [ingk888766-cloud/agent-teams-requirement-flow](https://github.com/ingk888766-cloud/agent-teams-requirement-flow) —— 面向多智能体团队的 SPEC 门禁、DAG 有序需求交付流程：已批准 SPEC → 门禁 DAG → 任务 → 证据 → 度量，并提供 DeepSeek Harness Agent Teams 适配器。
- [BioAIEvolu/dsh-orca-hub](https://github.com/BioAIEvolu/dsh-orca-hub) —— DS Bot ⇄ Orca 多 Agent 编排中枢：一个 dsh_orca_hub 工具调用 Orca 的 Run、Task、Worker、Worktree、终端与浏览器/桌面自动化。
- [zycskylove520/dsh-weave](https://github.com/zycskylove520/dsh-weave) —— 一语织物（Weave）· DSH 插件：多角色分工、阶段门拍板留痕、交接物与工程记忆、织造面板。
- [chenwudao/Weave](https://github.com/chenwudao/Weave) —— 基于 DeepSeek Harness 的本地优先 AI 项目工作区：把项目对话、资料、任务分派、实验记录与交付文件放在一起，科研是主要应用场景。
- [geesonwong/dsh-piline](https://github.com/geesonwong/dsh-piline) —— PiLine 的 DSH 插件：任务编排、工作流与人工闸门。
- [Hayaweh/dsh-workstreams](https://github.com/Hayaweh/dsh-workstreams) —— DSH 的 AI Agent 团队：按角色设置模型与推理强度，在独立 Git worktree 中规划、实现与评审。
- [shashanihumanth/shashani-factory](https://github.com/shashanihumanth/shashani-factory) —— 把 DeepSeek Harness 改造成软件工厂的插件。
- [zhouzhaoming/dsh-omo](https://github.com/zhouzhaoming/dsh-omo) —— 移植自 oh-my-openagent（OmO）的 DSH 插件：按角色或分类选择模型与提示词，用 ULW 并行委派 DSH 原生子代理，结合 Plan 审批与 Goal 跟进执行。采用 Sustainable Use License 1.0。
- [xingrui7878-crypto/LokoSpace-AI-Desktop](https://github.com/xingrui7878-crypto/LokoSpace-AI-Desktop) —— 多智能体桌面工作区与插件框架：把 Claude Code、Codex 与 DeepSeek Harness 带入群聊，提供原生插件 UI、SOP 编排与企业级 FDE 方案。
- [JY129279/dsh-generic-workflow](https://github.com/JY129279/dsh-generic-workflow) —— DeepSeek Harness 的本地 JSON 工作流：单行 Run/Cancel 控制台、隔离的原生 Agent 执行、实时进度、通知、命令护栏与热更新。
- [kevin93127/dsh-multi-agent-preset-manager](https://github.com/kevin93127/dsh-multi-agent-preset-manager) —— DSH 的多智能体编排预设管理插件：模板化组织主代理与子代理角色，在设置面板中可视化配置并动态注册。
- [Raysnows/dsh-agent-pro](https://github.com/Raysnows/dsh-agent-pro) —— DeepSeek Harness 的多智能体团队：编排、任务看板与聊天，附带经验记忆与 PTC 优化的预设。
- [xp-dls/dsh-team-craft](https://github.com/xp-dls/dsh-team-craft) —— Team Craft：在 DeepSeek Harness 里组建、指挥并扩展 AI Agent 团队，处理编码与办公任务。

- [tofu-zyc/dsh-agents-hub](https://github.com/tofu-zyc/dsh-agents-hub) —— DeepSeek Harness 的多 CLI Agent 中枢与编排插件，接入 Codex、Kimi、Pi、Antigravity、WorkBuddy、MiniMax、Qoder、ZCode、Claude Code 与 OpenCode。
- [asyuzual/Symposion](https://github.com/asyuzual/Symposion) —— 面向 Codex、Claude Code、Antigravity 与 DeepSeek Harness 的本地优先 AI 会饮：提供 CLI、MCP 服务器与 DSH 插件，组织独立的多智能体评审并记录分歧与决策。
- [Moonweave-AI/orsus](https://github.com/Moonweave-AI/orsus) —— 面向智能体编排的通用语言与控制底座提案：用可检查的统一模型协调智能体、工具、人员、服务、权限、会话与稀缺资源。
- [scrwzk2bzc-a11y/dsh-pjw](https://github.com/scrwzk2bzc-a11y/dsh-pjw) —— DeepSeek Harness 的项目推进自动化插件 PRW：红蓝规划、Lead/PM/Review/WH 流程、随包技能与 Agent 预设，并带看门狗与交接文档。
- [Sunset-Shimmer-Devil/dsh-cheap-ag](https://github.com/Sunset-Shimmer-Devil/dsh-cheap-ag) —— cheap-ag 的 DSH 移植版：前沿模型负责规划，低成本工作模型在隔离的 git worktree 中写代码，由测试决定是否合入。
- [WU079/whalebridge](https://github.com/WU079/whalebridge) —— 本地优先的多 Agent 工作台与 DSH 插件，支持 DeepSeek Harness、Codex 与 Antigravity：共享项目、任务、频道、工作流运行、同行评审、人工门禁与 MCP 工具。
