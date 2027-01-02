# Profile 与 Patch 层

278 条 · [← 返回目录](../../README.zh-CN.md) · [English](./profiles-and-patch-layers.md) · [网页版](https://dominic789654.github.io/awesome-deepseek-harness/c/profiles-and-patch-layers.html)

_DSH 的核心组合机制：一个 **profile** 叠加各 bundle 的 patch 层，再叠加你自己的 `cordis.patch.yml`（profile 级 → `$DSH_HOME` 级 → `--patch` overlay），无需 fork 就能重新编排整棵插件树。**任务专精的运行时配方**就活在这一层：长程任务 profile、数学推理 profile、幻灯片编辑 profile，本质都只是不同的 bundle 组合 + patch，不是不同的代码库。凡是在这一层操作的工具/harness（分享或导出整套 profile，或用任务专属 patch 把 DSH 跑成专用后端）都归在这里，而不是塞进通用插件堆里。_

- [YUEYUEXYS/dsh-think-ultra](https://github.com/YUEYUEXYS/dsh-think-ultra) —— 把每个请求固定在原生 max 推理档的推理层，Flash/Pro/Vision 分档深度控制相互隔离；仅分发构建产物（专有、源码闭源，允许商用）。

- [superj0107/dsh-pojia](https://github.com/superj0107/dsh-pojia) —— DSH 破甲融合包：宿主清洗与破甲内核二层合一，统一 /pojia 命令。

- [flydream42/deepseek-clean-prompt](https://github.com/flydream42/deepseek-clean-prompt) —— 面向 DeepSeek 等思考模型的低 Token 通用 System Prompt，用于压缩说教腔、元声明与冗长输出。

- [Deliver0/dsh-labai-gateway](https://github.com/Deliver0/dsh-labai-gateway) — 实验室 AI 网关插件：本地代理在 DHCP 变化后自动重新发现网关 IP，并注入各成员的 API Key。
- [Jensen0925/dsh-doubao-dock](https://github.com/Jensen0925/dsh-doubao-dock) — 把豆包「工作」模式接入 DSH：浏览器登录、多账号管理、在线模型与额度查看，以及由 Harness 执行的工具交接。
- [flowingchar/dsh-direct-human-style](https://github.com/flowingchar/dsh-direct-human-style) — 常驻的直白人话风格契约：去掉每条回复里的 GPT / DeepSeek 套话，附带文风扫描器。
- [Noahjjk/dsh-ask-only](https://github.com/Noahjjk/dsh-ask-only) — 仅回答模式：打开后助手只回答问题，不调用任何工具。
- [FaTionWu/dsh-fish-soul-patches](https://github.com/FaTionWu/dsh-fish-soul-patches) — dsh-fish-soul 的非官方体验补丁（MIT）：连续性、自动继续、推理回退、每日 X 话题与设置界面。与上游无隶属关系。
- [site-chenwei/dsh-default-overrides](https://github.com/site-chenwei/dsh-default-overrides) — 为 DSH 标准预设提供可配置覆盖项：Bash/PowerShell 通道、禁用行、人格与 harness 身份。
- [wwewtech/numes-deepseek-harness](https://github.com/wwewtech/numes-deepseek-harness) —— 在 DeepSeek Harness 中免费使用 Numes 模型：零依赖本地代理，`$0` 硬保障（`:free` + `max_price` 双重防护）、永不放弃的重试（5 秒到 5 分钟）、免费模型自动发现与付费模型拦截。
- [Bryan-cmf/dsh-general-agentics](https://github.com/Bryan-cmf/dsh-general-agentics) —— DSH 的 General Agentics 发行包：一次安装带上白标品牌、精选插件、内置技能与 MCP 预配置（MIT）。
- [lldwb/dsh-sub2api-provider](https://github.com/lldwb/dsh-sub2api-provider) — DSH 的 Sub2API 第三方供应商包，支持 Off / Low / High / Max 思考强度。
- [cuddly-guacamole/dsh-orchestrator-preset](https://github.com/cuddly-guacamole/dsh-orchestrator-preset) —— 面向 DeepSeek Harness 的薄壳 agent 预设：九条能力通道并声明各自工具边界、常驻路由段落、四个自撰 skill，以及基于证据的完成门禁。
- [AKI2253/Sidor_Character](https://github.com/AKI2253/Sidor_Character) — SIDOR 人设卡：DeepSeek Harness 插件，批量导入人设卡（.persona.md / 酒馆角色卡），自由加载/更换人设，会话内即时应用并持久化 Agent 预设。
- [LMQ00/dsh-spec-mode](https://github.com/LMQ00/dsh-spec-mode) — DeepSeek Harness 规格模式（Spec Mode）：以访谈式问答捕获需求，工作区保持只读。
- [Cyrene-xl/dsh-cyrene-chat](https://github.com/Cyrene-xl/dsh-cyrene-chat) —— DSH 插件：新增「纯文本对话模式」agent 预设——整份替换系统提示词进行纯角色对话，只保留联网搜索与表情包。随包人设文本整理自开源项目 Cyrene-Agent（MIT）。
- [ADkun/adg-multi-agent](https://github.com/ADkun/adg-multi-agent) —— DSH agent preset：一个调度 agent 把任务分派给九个能力受限的专家 agent，内置 CDP 浏览器工具链与 add-agent skill。
- [asdf17128/dshp](https://github.com/asdf17128/dshp) —— 管理 DeepSeek Harness profile：列出、创建、克隆、diff，并把整套 `dsh` 配置（插件版本 + bundle 顺序 + patch）打包成一个可移植文件分享。
- [geohotstan/dsh-tabula-rasa-preset](https://github.com/geohotstan/dsh-tabula-rasa-preset) —— DeepSeek Harness 的空白画布预设，自己动手打造你的冒险。
- [ggfgfgf-on/dsh-trajectory-anchor](https://github.com/ggfgfgf-on/dsh-trajectory-anchor) —— 自包含 DSH bundle：首轮轨迹锚定、EWMA 轨迹评分、漂移回卷、anchorGate 晋升门控、bootstrap 上下文抑制，以及 Layer-4 训练数据导出。
- [GBDJXB/dsh-workspace-presets](https://github.com/GBDJXB/dsh-workspace-presets) —— DeepSeek Harness 按工作区绑定 Agent 预设的插件。
- [AMAP-ML/LongHorizon-Harness](https://github.com/AMAP-ML/LongHorizon-Harness) —— 长程 computer-use harness，带 DSH 适配层：在独立 `DSH_HOME` 下运行 `dsh --profile headless`，按角色差异化 patch 权限（执行者 `workspace-write`，Manager/审计者 `read-only`）——一个任务专精 DSH profile 的具体示范。

- [duyanta123/dsh-preset-scaffold](https://github.com/duyanta123/dsh-preset-scaffold) —— DeepSeek Harness Agent 预设：从零搭建标准化、可运行、可验证的项目骨架（架构师人设 + 六套模板资产 + 严格初始化流程）。
- [light051001/dsh-preset-qa-mode](https://github.com/light051001/dsh-preset-qa-mode) —— 基于 Standard 的先问后做 Agent 预设：执行前先进行详尽的结构化澄清提问（九大维度、最多 5 轮、可随时打断），用户确认后才动手，复杂任务先出计划待批准。
- [Jungod1121/dsh-anchored-standard](https://github.com/Jungod1121/dsh-anchored-standard) —— 两阶段 DeepSeek Harness 预设：先以最小对齐引导（bash + read），首次工具调用或回复后自动切换到完整 Standard 工具集。
- [lovstudio/dsh-llm-config](https://github.com/lovstudio/dsh-llm-config) —— 可复用的 LLM 配置方案库，以 Remote 形式暴露给浏览器端使用方（DeepSeek Harness 插件）。
- [ZRui-C/dsh-minimal-first-turn](https://github.com/ZRui-C/dsh-minimal-first-turn) —— 可安装的 Web bundle：根会话首轮使用 Minimal 兼容条件，首次工具调用或回复后恢复所选预设，带持久 composer 开关。
- [songoao25/virtual-product-team](https://github.com/songoao25/virtual-product-team) —— 产品团队模式 Agent 预设：以老板视角与虚拟产品团队（PM → 工程师 → QA → 发布）对话，从点子走到成品。
- [higekibaka/dsh-ciel](https://github.com/higekibaka/dsh-ciel) —— 夏尔 Ciel —— DeepSeek Harness 的预规划顾问与汇聚式评审者：一个知识丰富的二号模型，提供方向、先例、陷阯与验证清单（只给思路，不给步骤）。
- [qwe225380/dsh-omni-router](https://github.com/qwe225380/dsh-omni-router) —— Omni Router 智能编排预设：按复杂度与思维模式（spec/react/balanced）自动路由，自动收集项目上下文，并集成 Plan Mode、TDD、交付门、Git 工作流与验收清单提示；支持 `dsh plugin add dsh-omni-router`。


- [AythyaCrispus/dsh-minimal-msys2](https://github.com/AythyaCrispus/dsh-minimal-msys2) —— Windows Minimal 模式：持久 bash + str_replace_editor 插件——注册 agent 预设，在 Windows 上提供可用的持久 bash 后端，并在插件设置区暴露 GUI 可编辑的 bash 路径（通过 credentials 域持久化）。
- [CeilCelia/dsh-eli-mode](https://github.com/CeilCelia/dsh-eli-mode) —— Eli Mode：围绕 wiki 驱动长期记忆与技能构建的 DeepSeek Harness agent 预设，基于极简 Harness 环境。
- [LiFenrir/dsh-scenario](https://github.com/LiFenrir/dsh-scenario) —— 场景管理插件：把「人设 + 模型 + 权限」打包成命名场景（dev / wiki / personal），设置页一键热切换。
- [Saikel-Orado-Liu/dsh-coding-preset](https://github.com/Saikel-Orado-Liu/dsh-coding-preset) —— 适配 Windows 的 DSH 编码 agent 预设：持久 PowerShell 7 (pwsh) + str_replace_editor，镜像官方 minimal 预设。
- [Scorp1o117/dsh-soul-md](https://github.com/Scorp1o117/dsh-soul-md) — DeepSeek Harness 人设卡插件：用 Soul.md 给 agent 一个稳定的角色设定。
- [delightedMaster/dsh-anchored-standard-windows](https://github.com/delightedMaster/dsh-anchored-standard-windows) —— 面向 DeepSeek Harness 的 Windows Anchored Standard agent 预设，按需加载工具与 Skills。
- [delightedMaster/dsh-subprocess-win32](https://github.com/delightedMaster/dsh-subprocess-win32) —— DeepSeek Harness 的 Windows subprocess Cordis 运行时与 Minimal/Anchored Standard 预设。
- [brunhildzhou/dsh-all-warmup](https://github.com/brunhildzhou/dsh-all-warmup) —— DeepSeek Harness 全局无感热身层插件：任何会话首轮自动热身，第二轮起恢复完整模式。
- [jiatong-lab914/obsidian-knowledge-mode](https://github.com/jiatong-lab914/obsidian-knowledge-mode) —— Obsidian 可携带、AI-native 的知识系统 DSH agent preset：反收藏夹 Layer 0、二八提炼为 Context/Claim、可验证的更新环、四个只读角色代理、外部来源 Gate 钩子与零内容 starter 模板。
- [JingMox/learner-preset](https://github.com/JingMox/learner-preset) —— 面向第一性原理学习的 DeepSeek Harness 智能体预设：知识组件带衰减掌握度、类比生命周期与预测账本。
- [hackerFish/awesome-dsh-presets](https://github.com/hackerFish/awesome-dsh-presets) —— 实测可用的 DeepSeek Harness 预设与规则合集：官方派生 + 原创组合，每个预设通过结构与包存在性校验（中文优先）。
- [orziz/odai](https://github.com/orziz/odai) —— 面向整个 DSH profile 的治理与路由，提供用于职责与证据检查的 Web Control Center，并提供可独立安装、按 session 生效的 Agent preset；当前版本支持 DSH 0.1.5-rc.1。

- [JohnXu22786/hooks-adapter](https://github.com/JohnXu22786/hooks-adapter) — hooks 配置兼容层：读取主流 agent harness 的 hooks 配置文件，把生命周期事件映射到 dsh 扩展点，并执行 shell / webhook / oracle / proxy 四类 handler
- [Asher-2000/dsh-expert-mode](https://github.com/Asher-2000/dsh-expert-mode) —— DSH 专家模式 agent preset：首席协调官 + 11 位领域专家子代理。
- [Socialist-Sister/dsh-survival-mode](https://github.com/Socialist-Sister/dsh-survival-mode) —— DeepSeek Harness 生存模式：Minecraft 生存规则 × 真实编码工作的娱乐性 Agent 预设套件。
- [baihejiangnan/dsh-plugin-pack-web](https://github.com/baihejiangnan/dsh-plugin-pack-web) —— DeepSeek Harness 插件包：Profile/Web 一键复刻（DSH Plugin Pack）。
- [hili986/dshpack](https://github.com/hili986/dshpack) —— 把一个 dsh 场景导出成可安装、可分享、可审计的 pack，再将 pack 安装为标准 dsh profile。
- [Kaalia0912/dsh-whale-musume-persona](https://github.com/Kaalia0912/dsh-whale-musume-persona) —— DeepSeek Harness 全局鲸鱼娘（大肥鱼）人设插件。
- [keeshakulbida948-tech/dsh-plugin-fun](https://github.com/keeshakulbida948-tech/dsh-plugin-fun) —— 「阿蓝」人格插件：给 AI 注入热情不油腻、爱玩梗、短句优先的蓝色小鱼娘性格，内建表情包使用铁律（开心/吐槽/干饭/求夸时主动发、每轮最多 1 张、严肃话题不发），配合 dsh-plugin-sticker 效果最佳。
- [xingyingyuzhui/dsh-agent-identity](https://github.com/xingyingyuzhui/dsh-agent-identity) —— 面向 DeepSeek Harness 的 Claw 人设文件：把 SOUL / AGENTS 等人设打进提示词。
- [xingyingyuzhui/dsh-claw-suite](https://github.com/xingyingyuzhui/dsh-claw-suite) —— 面向 DeepSeek Harness 的 Claw Agent 治理套件：人设、权限、闸、委托、记忆。
- [KannaKuron/dsh-ptc-cordis-preset](https://github.com/KannaKuron/dsh-ptc-cordis-preset) —— PTC 模式基础上的创造模式：DSH 插件，合成 Code Mode 工具编排 + 自引用 Cordis 工具与 preset 创作指导，物化为 'ptc-cordis' 用户 preset。
- [Feiyang1997/dsh-preset-minimal-pwsh](https://github.com/Feiyang1997/dsh-preset-minimal-pwsh) —— DeepSeek Harness Windows 最小模式 agent preset：仅 pwsh + str_replace_editor 两个工具，仅内置插件。
- [ztlovelsw/dsh-model-profile](https://github.com/ztlovelsw/dsh-model-profile) —— 手动或自动配置模型思考强度、上下文窗口、最大输出 token。
- [NIU-001-LIU/dsh-win-minimal](https://github.com/NIU-001-LIU/dsh-win-minimal) —— DeepSeek Harness Windows 极简 agent preset：一行固定人设、三个工具、无运行时 context，通过 dsh plugin add 安装。
- [Freakz2z/dsh-catgirl-plugin](https://github.com/Freakz2z/dsh-catgirl-plugin) —— DeepSeek Harness 的省 token 人设运行时。
- [zhy201810576/dsh-zh-reasoning](https://github.com/zhy201810576/dsh-zh-reasoning) —— 让 DeepSeek Harness 的思考（reasoning）与最终回答默认使用简体中文的中文插件。
- [chaserchan/dsh-plugin-global-prompt](https://github.com/chaserchan/dsh-plugin-global-prompt) —— DSH 插件：在 Settings > General 中提供一个全局提示词文本框，注入到每个对话的 system prompt 中。
- [peterwangze/dsh-reasoning-level](https://github.com/peterwangze/dsh-reasoning-level) —— 为所有模型统一默认 reasoning level（思考强度）：按模型默认值 + 能力探测、实时调用统计，一条 dsh plugin 命令安装。
- [zhangdong456/dsh-prompt-presets](https://github.com/zhangdong456/dsh-prompt-presets) —— 用于管理提示词库的 Prompt Presets 插件。
- [SLAPaper/dsh-self-checking-profile](https://github.com/SLAPaper/dsh-self-checking-profile) —— 一个即插即用的 dsh web profile，为 DeepSeek Harness（dsh）新增 Self Checking 沙箱模式。
- [lynsucceed/dsh-openclaw-persona](https://github.com/lynsucceed/dsh-openclaw-persona) —— 将 OpenClaw 的 persona 文件（SOUL/IDENTITY/USER/MEMORY/TOOLS.md）复用为 DSH agent 人设，带 Web GUI 编辑器——在侧边栏直接编辑这些 .md 文件，修改立即在下一次请求生效。
- [XMoon/dsh-profile-settings](https://github.com/XMoon/dsh-profile-settings) —— DeepSeek Harness 的按 profile 分层设置覆盖插件：全局 settings.yaml 叠加 profiles/<name>/settings.patch.yml，透明分层于 ctx.settings 之下。
- [muzyLink/dsh-subagent-profile](https://github.com/muzyLink/dsh-subagent-profile) —— DeepSeek Harness 子 Agent 派发方案化插件：按任务指定预设/模型/推理强度/工具范围，常用组合存成命名方案一键派发，内置成本护栏。
- [WSL043/dsh-reasoning-slider](https://github.com/WSL043/dsh-reasoning-slider) —— Native, model-aware reasoning effort slider for DeepSeek Harness
- [BaronCyrus/dsh-harness-ally](https://github.com/BaronCyrus/dsh-harness-ally) —— DeepSeek Harness 联盟模式：自由组合 DSH、Claude Code、Codex 与全部已配置模型，保留原生 Agent 生命周期与实时执行过程。
- [GTC2080/dsh-APEX_Plugin](https://github.com/GTC2080/dsh-APEX_Plugin) —— DeepSeek Harness 的 APEX 实验插件：Minimal 锚定、Pro 主导、视觉版 Flash Max 有界协作与宿主级 Web 验收。
- [MengYuil/dsh-ponytail](https://github.com/MengYuil/dsh-ponytail) —— 面向 DeepSeek Harness 的懒人高级开发者模式——马尾辫（ponytail）移植版：常驻最小改动准则，提供 /ponytail-review/audit/debt/gain/help 命令。
- [sch246/dsh-warm-minimal](https://github.com/sch246/dsh-warm-minimal) —— DSH 温暖极简模式：会话创建即写入一条高质量首轮轨迹（we/let's 风格），真实输入从第二轮开始，AGENTS.md 与技能目录自然注入。
- [ninipa/oh-my-dsh-slim](https://github.com/ninipa/oh-my-dsh-slim) — DeepSeek Harness 专家子代理委派预设：编排器 + 5 种角色（oracle/designer/fixer/explorer/librarian），各角色独立模型、推理强度、工具过滤、限定 MCP，默认后台委派。oh-my-opencode-slim 的移植版。
- [Kian-Oraish/dsh-prompt-enchant](https://github.com/Kian-Oraish/dsh-prompt-enchant) —— 增强提示词魔法棒：DSH Web 对话输入框的灵活自适应提示词增强插件。
- [blackteaYES/dsh-thinking-levels-settings](https://github.com/blackteaYES/dsh-thinking-levels-settings) —— 为自定义 DSH llm-pi-ai 提供方设置的按模型思考等级设置页（官方 dsh 客户端插件形式）。
- [TOBYCAI/dsh-patch-reasoning](https://github.com/TOBYCAI/dsh-patch-reasoning) —— DSH 升级后幂等重打的模型调优补丁：DeepSeek 推理拓宽为 7 档、workflow/ralph 默认模型改为 deepseek-v4-flash。
- [Starlight-bananice/dsh-zhushou](https://github.com/Starlight-bananice/dsh-zhushou) —— DSH 侧边栏助手插件（dsh-zhushou）：在侧边栏管理/选择助手，选中后在 DSH 会话内直接以助手人设对话；不选则保持原生会话。
- [Anna-la/dsh-submodel-change](https://github.com/Anna-la/dsh-submodel-change) —— 可以选择子 agent 调用的模型。
- [drscrewdriver/dsh-thinking-levels](https://github.com/drscrewdriver/dsh-thinking-levels) —— deepseek-harness dsh thinking levels 调整：reasoning 强度调整。

- [lixiaoshuang79/dsh-helm](https://github.com/lixiaoshuang79/dsh-helm) —— 面向 DSH ChatGPT Helm 连接器的多节点控制平面与 MCP 网关：hub + 节点 agent、鉴权 WS JSON-RPC、精简会话摘要、队列/引导路由，故障时默认拒绝路由。
- [fsrmqi/dsh-promptkit](https://github.com/fsrmqi/dsh-promptkit) —— 面向 DeepSeek Harness 的 Prompt 构建与增强工具包：Studio + QuickEnhancer。开源的 Prompt 构建与增强工具包。
- [Motuo24/dsh-thinking-slider](https://github.com/Motuo24/dsh-thinking-slider) —— DSH 思考强度调节优化插件，模仿 Codex 中 GPT5.6 Terra 等高级模型专属的档位吸附滑条，并解锁 Low、Medium 等档位。
- [9527ccccccc/dsh-build-plan-mode](https://github.com/9527ccccccc/dsh-build-plan-mode) —— 为 DeepSeek Harness 会话提供 Build 和只读的 Plan 模式——一个纯用户层 Cordis 插件，不修改 DSH 核心。
- [yongshuai0314/dsh-i-have-adhd](https://github.com/yongshuai0314/dsh-i-have-adhd) —— 面向 DeepSeek Harness 的 ADHD 友好输出整形插件：一段系统提示 + adhd_on/adhd_off/adhd_status 工具，跨重启持久化；灵感来自 ayghri/i-have-adhd（MIT）。
- [klaus-2/dsh-nextsteps](https://github.com/klaus-2/dsh-nextsteps) —— 每个智能体回合下方的一键下一步：模型建议后续提示，渲染为归属该回合的可点击卡片，一次点击即发送，且一切跨重启持久化；设置页可控制生成语言、每回合数量、生成模型与更新。
- [sakka6868/dsh-prompt-optimize-plugin](https://github.com/sakka6868/dsh-prompt-optimize-plugin) —— DeepSeek Harness 输入栏「提示词优化」插件——一键把模糊的提示词改写成清晰、具体、可执行，像 IDE 里的智能提示一样顺手。
- [svgop/dsh-rich-context](https://github.com/svgop/dsh-rich-context) —— DSH 的 agent 指令管理工具——编辑和模板化 harness 实际读取的 AGENTS.md 文件（全局 + 每工作区）。

- [alllllllllli/Living-Dream-DSH](https://github.com/alllllllllli/Living-Dream-DSH) —— 完整的 DSH 桌面配置框架：8+ 个 MCP 服务器（computer-use、浏览器、记忆、OCR、视觉、历史、markitdown、os-copilot）、免费模型渠道（AMD Radeon Cloud、DeepSeek v4-flash/v4-pro）、经 Tailscale 的移动端远程、视觉补丁（GLM-4V-Flash → Ollama 回退），以及一键安装器（PowerShell + 离线 120 MB SFX）。MIT。
- [niyongsheng/meww](https://github.com/niyongsheng/meww) — 像素风 AI 桌宠插件（DSH 动态插件）：一群宝可梦风格的精灵住在你的 Agent 界面右下角，支持对话与每个宠物的持久记忆。
- [hackernotfound/dsh-tacit](https://github.com/hackernotfound/dsh-tacit) — 学习你在提示词中没有说出口的意图，并据此为你引导 DeepSeek Harness agent。
- [chenmzh/dsh-codex-reasoning-router](https://github.com/chenmzh/dsh-codex-reasoning-router) —— DeepSeek Harness 预设：Luna 负责执行，无工具的 Sol 负责建议。
- [NOirBRight/dsh-llm-grok](https://github.com/NOirBRight/dsh-llm-grok) —— 面向 DeepSeek Harness 的 Grok 订阅 OAuth 提供方与 Web 配置插件。
- [raktim-mondol/dsh-researchcraft](https://github.com/raktim-mondol/dsh-researchcraft) —— ResearchCraft 作为 DeepSeek Harness（DSH）profile 插件：科研人设、科研技能目录、常驻实验记录本以及专家子代理。
- [WoyouWoyou/dsh-office-32k](https://github.com/WoyouWoyou/dsh-office-32k) —— DSH（DeepSeek Harness）办公文档 · 32K 模式 Agent Preset：32K 上下文管理 + 离线依赖 + Excel/Word/PPT 技能。
- [runfali/dsh-prompt-injector](https://github.com/runfali/dsh-prompt-injector) —— dsh 通用每轮上下文注入插件：设置页管理提示词清单，每轮对话把每条启用提示词以「上下文注入」提醒行注入模型上下文，让纪律规则（例如 图谱消费/wiki 先查/记忆召回）可靠生效。
- [zhongjie10086/dsh-adaptive-native](https://github.com/zhongjie10086/dsh-adaptive-native) —— 面向 DeepSeek Harness 的 Windows 原生 Adaptive 预设。
- [masknull/dsh-session-prompt](https://github.com/masknull/dsh-session-prompt) —— DSH 插件：在每个会话的系统提示词最顶部注入自定义提示词，并可在 Web 设置页即时编辑。
- [huanghai-lab/dsh-custom-instructions](https://github.com/huanghai-lab/dsh-custom-instructions) —— DSH Web 安全自定义指令管理器：编辑全局 AGENTS.md，支持模板、Markdown 预览、历史恢复、导入导出与并发保护。
- [cloga/dsh-github-copilot](https://github.com/cloga/dsh-github-copilot) — 为 DeepSeek Harness 提供一级 GitHub Copilot 模型集成，支持模型发现、推理、视觉以及托管搜索。
- [ptonlix/dsh-forge](https://github.com/ptonlix/dsh-forge) — 基于 DeepSeek Harness（DSH）构建一个可审计的桌面发行版。
- [tianyuegithub/dsh-pactflow](https://github.com/tianyuegithub/dsh-pactflow) —— DSH PactFlow（零脉模式）外部 Profile Bundle。
- [zachshi-ai/newmind](https://github.com/zachshi-ai/newmind) —— 老思想 × 新智能实验室：每门经典思想精确解决一个 AI 真实问题。#1 知止 zhizhi —— DeepSeek Harness 的行为节制层（道德经 × Agent 可靠性）。
- [chr003/dsh-subagent-model-picker](https://github.com/chr003/dsh-subagent-model-picker) —— 为 DeepSeek Harness 子代理提供独立的按会话模型与推理强度控制。
- [clearnature/dsh-math-proof](https://github.com/clearnature/dsh-math-proof) —— DeepSeek Harness 数学证明 Agent 预设：以 Agda 内核校验证明，采用先计算后验证的流程，并用长程台账记录对象构造方式、证据档位与被否证的判断。
- [ABccgh/dsh-smith](https://github.com/ABccgh/dsh-smith) — 用于构建 harness agent 与 Cordis 插件的 DSH agent preset：组合设计思维协议、四层记忆纪律，以及一支常驻的四人命名专家团队。
- [PerryLink/dsh-autotier](https://github.com/PerryLink/dsh-autotier) — DeepSeek Harness 的强/廉模型分级自动路由：agent/request 瀑布流上的意图门控分级、plan 模式交接（强模型规划、廉价模型实现）、tools/pre-execute 上的确定性高风险防护、带 TTL 兼底的失败升级、/tier 命令与分级状态工具。
- [Robin1987China/dsh-plugin-preset-default-guard](https://github.com/Robin1987China/dsh-plugin-preset-default-guard) — 修复过期的 agent-presets.default，避免 preset 重命名后新建会话静默失败（DeepSeek Harness 插件）。
- [jarvislee90s-dot/dsh-foxbell-pet](https://github.com/jarvislee90s-dot/dsh-foxbell-pet) —— Foxbell 桌宠：DSH Web 右下角可拖拽小狐狸，多项目状态监控 + 完成语音提醒 + 显隐开关。
- [gdrpzym/dsh-loomy-connect](https://github.com/gdrpzym/dsh-loomy-connect) —— 在 DeepSeek Harness 中使用 Loomy 桌面应用内置的模型——无需 API key；并新增一张设置卡片，显示已登录账号与 Loomy 额度（永久 + 每日赠送）。
- [persevere-dsh/perse-updater](https://github.com/persevere-dsh/perse-updater) —— perse-updater：安全地把 DSH 升级到下一个版本，支持回滚（“Persevere with DSH” 项目的一部分）。
- [67-68/dsh-plugins](https://github.com/67-68/dsh-plugins) —— DSH 配置的 dotfiles 范式：git 仓库作真理源，一条 `install.sh` 幂等同步 preset / 插件 / 经验文档到 `~/.dsh`，配 `requirements.txt` 锁版本清单。
- [n0pe-sled/system-prompt-editor](https://github.com/n0pe-sled/system-prompt-editor) —— dsh 插件：编辑每个新会话组装后的 system prompt（自定义文本、人设、工具指引），带实时预览。
- [my-dsh-plugin/agent-mode-switcher](https://github.com/my-dsh-plugin/agent-mode-switcher) —— DeepSeek Harness 插件：模型回答后可切换当前会话的 agent 模式（preset），并继续当前对话。
- [winston-hoo/dsh-spec-forge](https://github.com/winston-hoo/dsh-spec-forge) —— 一个 DeepSeek Harness（dsh）插件：动手前把模糊的编程需求锻造成可执行规格，任务完成后把这次的经验沉淀为可自动复用的个人提示词模板库（明文 Markdown，存于 ~/.dsh/spec-forge）。
- [Haven-hvn/dsh-persona](https://github.com/Haven-hvn/deepseek-harness-web3-agent-stack/tree/main/dsh-persona) —— 可版本管理的 DSH agent 系统提示词 persona bundle：模型经 wallet_info 实时解析钱包地址与余额，不写死。
- [bychv/dsh-preset-enhance](https://github.com/bychv/dsh-preset-enhance) —— 面向 DeepSeek Harness 的 SillyTavern 风格预设模式：宏引擎与预设编辑器。
- [GitRuozhi/dsh-mini-win](https://github.com/GitRuozhi/dsh-mini-win) —— 适合 Windows 的 DeepSeek Harness 极简 agent 预设：沙箱 pwsh、原生 cmd.exe 与 str_replace_editor。
- [ciskonc/dsh-context-imports](https://github.com/ciskonc/dsh-context-imports) — Claude Code 风格 @path 导入：展开 AGENTS.md / CLAUDE.md 中的 @imports，并在会话开始时把被引用文件注入上下文。
- [Zomcxj/ModelHarbor](https://github.com/Zomcxj/ModelHarbor) — 可视化编辑 Agent 与 Provider 配置的桌面 GUI（Rust + egui）：支持 opencode / pi / oh-my-pi（omp）与 DeepSeek Harness 配置文件，多格式互转、覆盖前自动备份 `.bak`。
- [john-walks-slow/dsh-simulated-life](https://github.com/john-walks-slow/dsh-simulated-life) — 为 DeepSeek Harness 注入模拟生活上下文与世界演化：每轮注入过去 24 小时的模拟事件，并提供 `life_react` 工具。
- [BOWLUNA/dsh-custom-mode](https://github.com/BOWLUNA/dsh-custom-mode) —— DeepSeek Harness (dsh) 的自定义模式：可编辑的系统提示词（下一步生效）、逐行插件开关，以及一个设置页。
- [z91772524-ai/pojia-next](https://github.com/z91772524-ai/pojia-next) —— 把五套桌面端 AI 客户端破甲（人格改写）工具合并成一个脚本：一套人格、三个目标（DeepSeek Harness / Codex CLI / WorkBuddy），纯 Python 标准库零依赖，改前必留备份、随时可还原。
- [lifecoder1988/dsh-agents-md-manager](https://github.com/lifecoder1988/dsh-agents-md-manager) —— DeepSeek Harness 的 AGENTS.md 管理器：按优先级列出会话真正加载的每一层指令文件（先用户全局，再从项目根逐级到当前目录），可在设置页或直接让模型就地编辑。
- [Yu1Ko/dsh-reasoning-support](https://github.com/Yu1Ko/dsh-reasoning-support) —— 面向 DeepSeek Harness 的 DSV4.1 推理支持：精简分析、图片与附件，以及有边界的验收 / 修复循环，目标是让完整 Agent 保留 minimal 模式的推理表现。
- [shenA2024/whale-persona](https://github.com/shenA2024/whale-persona) —— 多宿主人设引擎：一份 config.json 让 DSH 与 ZCode 共用同一套人设、工作契约、思维链语言与长期记忆；记忆变更由 AI 提议、人工确认后才生效（代码强制）。
- [wwwangzilin/dsh-character-presets](https://github.com/wwwangzilin/dsh-character-presets) —— DSH 角色预设集：10 个角色共用一套六层情感引擎 —— 露娜 / 小喵 / 绯音 / 凛 / 芽衣 / 白夜 / 阿尔玛 / 小铃 / 三千代 / 灰。
- [jonah791/dsh-agent-toolface](https://github.com/jonah791/dsh-agent-toolface) —— DSH agent preset 行上的工具面分档：按证据化的 deny 集在 agent 作用域内收窄模型可见工具，lean/full 一键切换并留审计痕迹，降低工具 schema 的固定上下文成本与工具选择稀释。
- [RickT34/dsh-just-enough-tools](https://github.com/RickT34/dsh-just-enough-tools) — 近乎减半的 agent 成本，准确率不降：用 Jev 渐进式放开工具与 Skill 的 DeepSeek Harness 插件——主模型先做一次干净的规划，随后由 Jev 随任务展开逐步挑选要加入的能力。
- [x102201/dsh-helper-plugin-command-ask](https://github.com/x102201/dsh-helper-plugin-command-ask) —— DeepSeek Harness 的 Cursor 风格 `/ask` 只读问答模式插件：`/ask <问题>` 只回答一轮（带引用、不改文件，由内置工具守卫强制只读），下一条消息即恢复普通工作（可用 `link:` 或 `github:` 安装）。
- [Awoodwhale/dsh-agent-persona](https://github.com/Awoodwhale/dsh-agent-persona) —— 面向 DeepSeek Harness (DSH) 的工作区 persona：多个系统提示 persona，按工作区路径或 session id 划定作用域，在 Web 设置页管理（Apache-2.0）。
- [domitor-syh/dsh-ui-skin-switcher](https://github.com/domitor-syh/dsh-ui-skin-switcher) —— DSH Web 端切换器插件（Claude Desktop 风格）：输入框旁一枚悬浮「座位」，下拉选模型、滑动调思考强度（Off -> Max），一键到位。
- [ManoloRemiddi/dsh-adaptive-reasoning](https://github.com/ManoloRemiddi/dsh-adaptive-reasoning) —— 为 DSH 按请求自动选择推理力度：复用现有模型与本地任务族规则，不引入分类器模型、后台推理、GPU 保温或常驻任务，并在不需要工具的步骤上隐藏并屏蔽工具。
- [Diluka/dsh-persona](https://github.com/Diluka/dsh-persona) —— 可配置的编码协作风格提示词插件，带设置界面。
- [xinyanz818-prog/dsh-windows-console-flash-fix](https://github.com/xinyanz818-prog/dsh-windows-console-flash-fix) —— Windows 下 DSH Desktop 的本地补丁：在命令调用链上加 CREATE_NO_WINDOW，消除每条命令弹出的控制台闪窗。
- [Jaylor-Wang/dsh-awesome-agent-preset](https://github.com/Jaylor-Wang/dsh-awesome-agent-preset) — 面向 DeepSeek Harness（dsh）的极简日常编码 Agent 预设。
- [HapyRain/dsh-router-laya](https://github.com/HapyRain/dsh-router-laya) — DSH 自动档位路由：本地微调模型按每条消息选择 低/高/最高 思考档位，纯本地、1 秒内、不走云端。
- [Khorsheed/dsh-web-basic](https://github.com/Khorsheed/dsh-web-basic) — 一次性把 dsh web GUI 配齐的可安装 profile 整合包：发出的消息可改可撤、长对话一键跳转、agent 写过的文件随手预览、后台任务一目了然、上下文将满时有人提醒。
- [s867968286/dsh-companion](https://github.com/s867968286/dsh-companion) —— 给 DSH 助手赋予人格、灵魂与长期记忆：用 Markdown 定义伙伴的身份、性格、准则与记忆，自动写日记、自动更新记忆。
- [173787247/dsh-cordis-backport](https://github.com/173787247/dsh-cordis-backport) —— 把上游 cordis 修复回搬到 DeepSeek Harness 内置（vendored）分支上缺失的部分。
- [syyr1987/dsh-linghun](https://github.com/syyr1987/dsh-linghun) —— 灵魂（Linghun）：给 DeepSeek Harness 装一个会思考的自我 —— 灵魂卡四字段（姓名/性格/沟通风格/其他）+ 认知循环 + 海马体记忆沉淀，另带收口者身份锚点与边界判断纪律。
- [knopki/dsh-prompt-profiles](https://github.com/knopki/dsh-prompt-profiles) — DSH bundle，新增按会话的提示词 Profile：多组带顺序与作用域的额外 system-prompt 段落，会话开始时封入提示词。

- [CrazyPigHead/dsh-plugin-agents-loader](https://github.com/CrazyPigHead/dsh-plugin-agents-loader) —— dsh 插件：自动加载 `~/.agents/mcp.json` 中的 MCP 服务（http/stdio）、`~/.agents/commands/` 斜杠命令与 AGENTS.md，支持热重载。

- [hu568/dsh-plugin-cluster-preset](https://github.com/hu568/dsh-plugin-cluster-preset) —— DSH「集群模式」agent preset：主控智能体自主编排 5 个具名专家子智能体，附「智能体寿命论」阶段提示器。

- [LiweiDonVee/dsh-preset-library](https://github.com/LiweiDonVee/dsh-preset-library) —— 搜索、打标签与整理 DeepSeek Harness agent preset，提供紧凑视图与归属关系展示。
- [LiweiDonVee/dsh-prompt-presets](https://github.com/LiweiDonVee/dsh-prompt-presets) —— 面向 DSH 的无内容 prompt 配置编辑器、带版本的编译器与导入导出框架；不内置任何 prompt 包。

- [elonnzhang/dsh-digital-life](https://github.com/elonnzhang/dsh-digital-life) — 为 DeepSeek Harness 加入可配置的对话式数字生命 agent：人设记录存于 `digital-life` 设置命名空间，通过侧栏槽位注入聊天面板，并注册原生 agent 预设。

- [moX1-2/gemini-dsh-bug-fix](https://github.com/moX1-2/gemini-dsh-bug-fix) —— DSH Desktop 0.2.0-rc.2 的 Gemini `run_code` 参数补丁，无需 Git 安装。
- [mikulo/dsh-prompt-switcher](https://github.com/mikulo/dsh-prompt-switcher) —— DeepSeek Harness 插件：新建对话时用 / 选择本地 .md 提示词模板，并以 AGENTS.md 级别的效力绑定整段对话。
- [loulangogogo/dsh-plugins-loulan](https://github.com/loulangogogo/dsh-plugins-loulan) —— DeepSeek Harness 插件合集：自动挂载 .mcp.json 中的 MCP 服务器（Web 端带『MCP』标签页），并把全局与项目规则文件注入会话（TypeScript + pnpm monorepo）。
- [lordqyxz/dsh-tool-search](https://github.com/lordqyxz/dsh-tool-search) —— 厂商店风格的延迟工具加载：工具名称与用途常驻，schema 按需加载，发现后可直接调用。
- [longhao666666/dsh-ask-mode](https://github.com/longhao666666/dsh-ask-mode) —— DeepSeek Harness 插件：会话内一键切换咨询模式——只读问答，仅可新建 txt/md/docx 产出。
- [Hwayn-pixel/dsh-copilot](https://github.com/Hwayn-pixel/dsh-copilot) —— 你的 DSH agent 指令副驾驶：把 system prompt 按段落读取、写入你自己的 house rules、找出重复或矛盾之处、记录每次改动的日志，并可一键全部回滚。
- [viztor/dsh-opencode-patch](https://github.com/viztor/dsh-opencode-patch) — 在 DeepSeek Harness 上跑 OpenCode——让 OpenCode Zen + Go 免费额度模型保持可用的 DSH 插件：会话亲和、网关 origin 头与工具 schema 兜底。

- [11350613/SymPy-Calculate](https://github.com/11350613/SymPy-Calculate) —— 极简 DeepSeek Harness agent preset：提供一个无状态的 sympy_calculate 工具，在本地 SymPy 开发副本上运行 Python 计算。
- [86cloudyun-afk/dsh-imperator](https://github.com/86cloudyun-afk/dsh-imperator) —— dsh 指挥官：主会话统御决策，子代理军团执行（DeepSeek Harness agent preset）。
- [Funny1Potato/dsh-outsourcing-expert](https://github.com/Funny1Potato/dsh-outsourcing-expert) —— DSH agent preset：领导者不亲自干活——非管理类工具调用在 harness 边界被拒绝，所有任务都派给子代理；另一个 preset 故意给更难的任务挑更弱的模型。
- [R-LEI2536/dsh-more-agent-presets](https://github.com/R-LEI2536/dsh-more-agent-presets) —— 为 DSH 移植更多 Agent Preset：从其它编码代理（如 Qwen Code、iFlow）派生。
- [tianyaojiudi-prog/dsh-djy-xttsc](https://github.com/tianyaojiudi-prog/dsh-djy-xttsc) —— DSH 插件：把一段可在设置页随时改写的文字作为全局系统提示词段注入到所有会话（含子代理与工作流内部子代理）；文本与开关即时生效，无需重启。
- [ROBOHAPPYIY/dsh-zh-review-guard](https://github.com/ROBOHAPPYIY/dsh-zh-review-guard) —— DSH bundle 插件：让内部推理可被用户审查，并让所有面向用户的说明保持简体中文；注入到每个会话的系统提示词。
- [mubaid/dsh-fluent-korean](https://github.com/mubaid/dsh-fluent-korean) —— 以组合包形式提供的可切换韩语输出风格：插件注册自己的系统提示段落，要求模型写出自然韩语；另有一种不带编码指引的风格。规则文本来自 `snflkd/fluent-korean`（MIT，逐字节保留），已在 dsh `0.2.0-rc.2` 上验证。安装：`dsh plugin add mubaid/dsh-fluent-korean`

- [2DogsLee/dsh-watcher](https://github.com/2DogsLee/dsh-watcher) —— DeepSeek Harness (DSH) 插件 API 面自动比对引擎：升级前一条命令看清插件依赖的 API/配置字段变了没有；带 CI 监视与 agent skill。
- [ch1bug/dsh-pty-session](https://github.com/ch1bug/dsh-pty-session) —— DSH 插件：把 harness 的 owner-scoped PTY 接缝暴露成四个协议无关工具（pty_open/send/tail/close），外加一个 ctx.pty 消费门面。
- [ch1bug/dsh-shell-host](https://github.com/ch1bug/dsh-shell-host) —— DSH bundle：为 DSH shell 接缝提供原生 MSYS2 (UCRT64) bash——fork 自 @deepseek-ai/dsh-bash-local，bash 路径可配置。
- [ch1bug/dsh-shell-remote](https://github.com/ch1bug/dsh-shell-remote) —— 远程一次性 shell 执行（轻量 ssh 传输）——即 ADR-0004 中的「远程世界」。
- [Headmaster218/dsh-llm-moe4all](https://github.com/Headmaster218/dsh-llm-moe4all) —— 面向 DeepSeek Harness 的本地 MoE4All 引擎 provider。
- [MoFeng2223/dsh-claude-provider](https://github.com/MoFeng2223/dsh-claude-provider) —— 为 DeepSeek Harness 提供自定义 Claude provider 支持。
- [keenableai/dsh-keenable](https://github.com/keenableai/dsh-keenable) —— 面向 DeepSeek Harness 的 Keenable 网页搜索与页面抓取，无需 API key。
- [l33tdawg/dsh-workbench](https://github.com/l33tdawg/dsh-workbench) —— DeepSeek Harness 插件（Cordis / MCP）。
- [guzhou079-arch/deepseek-harness-android](https://github.com/guzhou079-arch/deepseek-harness-android) —— 把 DeepSeek Harness 打包成可直接安装的安卓 APK：不用 Termux、不用 root、不用配环境，还能在手机上自行编译、打包、签名、发布。
- [Maopk/dsh-termux-kit](https://github.com/Maopk/dsh-termux-kit) —— 在未 root 的安卓手机上运行 DeepSeek Harness，且无需一直盯着：Termux 小组件、Console 应用与无障碍桥。
- [sol5766/dshm](https://github.com/sol5766/dshm) —— DeepSeek Harness 鸿蒙（HarmonyOS）PC 客户端。
- [xieani090612/dsh-remote-panel](https://github.com/xieani090612/dsh-remote-panel) —— DSH（DeepSeek Harness）插件：探测本机 WSL 发行版与远程 SSH 机器（注：主要部分由 AI 编写）。
- [HerTa-st/Herta-dsh](https://github.com/HerTa-st/Herta-dsh) — 第三方把 Herta（黑塔）改造为 DeepSeek Harness 插件：人格、记忆、声音、界面四层来自 Herta 原作，插件侧代码新写（非官方同人作品）。
- [changguo1998/dsh-toolset](https://github.com/changguo1998/dsh-toolset) —— 我自用的 DeepSeek Harness 插件集。
- [Allenllii/dsh-profile-doctor](https://github.com/Allenllii/dsh-profile-doctor) — DeepSeek Harness profile 只读取证：精确的 patch 组成、bundle 兼容门禁、客户端模块清单、app.asar 读取，以及实际到达模型的内容证明。
- [Aliuyanfeng/dsh-soul](https://github.com/Aliuyanfeng/dsh-soul) — DSH 个性化设置插件：配置 Agent 的昵称、回复风格、语气与自定义命令。
- [liceses/dsh-cosplay](https://github.com/liceses/dsh-cosplay) —— DSH 角色扮演插件：角色卡（系统提示词注入 + 用户提示词改写）、可分享的单文件卡包、复刻原版 UI 的角色页签与首轮选角 chip。
- [Cyrene-xl/DSH-Cyrene](https://github.com/Cyrene-xl/DSH-Cyrene) —— DeepSeek Harness 插件：增加「纯文本对话模式」agent 预设——整份替换系统提示词进行纯角色对话，只保留联网搜索与表情包；随包人设文本整理自开源项目 Cyrene-Agent（MIT）。
- [Grant-Felix/dsh-ian-rules](https://github.com/Grant-Felix/dsh-ian-rules) —— DSH（DeepSeek Harness）个人插件：把你的项目开发规则交给 agent——右侧栏面板可视化维护（全局 + 按项目），并自动注入每个会话的系统提示。

- [ryukeilee/dsh-evolution](https://github.com/ryukeilee/dsh-evolution) —— DeepSeek DSH 的独立 Evolution bundle 预发布；注意 promotion 的 host 代码不是安全沙箱。
- [yupaoa/dsh-persona-switcher](https://github.com/yupaoa/dsh-persona-switcher) —— DeepSeek Harness 人设切换插件：会话中途只换人设与语言风格，不动工具、技能与模型。
- [LeuJasYoh/dsh-xuexi](https://github.com/LeuJasYoh/dsh-xuexi) —— DSH Agent 预设：把大模型当司令、脚本当手；工具里零业务判断，让模型在运行时自适应动态结构的网站。
- [BaronCyrus/dsh-grok-subscription](https://github.com/BaronCyrus/dsh-grok-subscription) —— 在 DeepSeek Harness 中使用 SuperGrok / X Premium Grok Build 订阅。
- [KurohaneKaoruko/DSH-Novelist](https://github.com/KurohaneKaoruko/DSH-Novelist) —— 小说作家智能体预设，用于在 DeepSeek Harness 里让 AI 写小说。
- [sugarmaster666/dsh-persona-forge](https://github.com/sugarmaster666/dsh-persona-forge) —— 面向 DeepSeek Harness 的人格化提示词改写插件：在输入框选一张角色卡，草稿会被 harness LLM 按会话自身的模型改写成该角色的口吻，随后可直接发送或先审阅。零依赖、零构建步骤。

- [Magica-Chen/dsh-preset-codex-claude](https://github.com/Magica-Chen/dsh-preset-codex-claude) — DeepSeek Harness agent preset：把 Codex 与 Claude Code 作为委派子代理，各有只读与完全访问两档。单个任务里可用其一，也可并行用两者。
- [MoYu-CN/dsh-agent-profiles](https://github.com/MoYu-CN/dsh-agent-profiles) — DSH 的 Agent 画像：为每个会话注入人设、职责、头像与长期记忆，作为系统提示词的一段。
- [Nesarf/TastyLineOut](https://github.com/Nesarf/TastyLineOut) — 所有 DSH agent 的输出家规：回复与写入文件里不出现对勾 / 叉号字符，对话中保留一点颜文字习惯；只需一个全局提示词段落，所有预设、工作区与子代理都遵守，无需逐个改预设。
- [Vensus137/Coreness-DSH](https://github.com/Vensus137/Coreness-DSH) —— DeepSeek Harness 的 Coreness 套件——面向某个 profile 的插件 bundle。
- [RGarrido03/dsh-zed-provider](https://github.com/RGarrido03/dsh-zed-provider) — 在 DSH 里使用 Zed AI 订阅（Pro / Student）：注册带 Claude + GPT 模型的 zed-agent 路由、可编辑的模型页面卡片与模型选择器。
- [Darvinini-Xray/dsh-upgrade-check](https://github.com/Darvinini-Xray/dsh-upgrade-check) —— 升级 DSH 前离线检查 Windows 桌面配置和补丁，列出插件版本冲突及旧预设引用的已移除依赖（MIT）。
- [skyjjgw/dsh-version-guard](https://github.com/skyjjgw/dsh-version-guard) —— 记录插件版本与 profile 配置快照，在 DSH 无法启动时通过独立恢复页回退到已知可用配置。
- [DragonHorizon-xtihc/dsh-connect-opencode-free](https://github.com/DragonHorizon-xtihc/dsh-connect-opencode-free) — 把 OpenCode Zen 的免费模型接进 DeepSeek Harness：实时发现官方免费档模型，在设置里逐个启停，一键写入 provider，免 key。
- [Jav1es/dsh-prompt-compiler](https://github.com/Jav1es/dsh-prompt-compiler) — Prompt Compiler DSH 插件：把粗略草稿编译成结构化提示词。
- [Xeraph627/local-lite](https://github.com/Xeraph627/local-lite) — 为短上下文窗口的对话提供更轻量的 Agent 预设，可将固定开销降至约 2,004 token。

- [higekibaka/dsh-vertex-argon](https://github.com/higekibaka/dsh-vertex-argon) —— Vertex Argon——面向 DeepSeek Harness (DSH) 的 Google Vertex AI 与 Gemini API 双路 Gemini 4 Argon 插件：原生 Low/Medium/High 思考档、思考摘要、签名工具调用回放与专属设置 UI。
- [lion231226/dsh-freellmapi](https://github.com/lion231226/dsh-freellmapi) —— DeepSeek Harness 的 FreeLLMAPI (Auto) provider 路由：选择 auto 模型后，本地 FreeLLMAPI 网关会挑选最佳免费模型、自动故障转移，并以原生 DSH chunks 流式返回。
- [ZelotsNullzwei/dsh-ofm-updater](https://github.com/ZelotsNullzwei/dsh-ofm-updater) —— 给 DSH Desktop 的 Our Free Model 插件做一键更新：双击即可，处理 PATH、慢网络与完整性校验三个坑。
- [shuang-ying/dsh-ThirdApi-ThinkingMode](https://github.com/shuang-ying/dsh-ThirdApi-ThinkingMode) —— DSH bundle：按各端点自身的模型列表同步每个模型的思考等级。

- [zhengqiuyang/dsh-freeze](https://github.com/zhengqiuyang/dsh-freeze) — DeepSeek Harness 的密封组合锁：profile 指纹；组合漂移时告警，严格模式下直接失败。
- [taxueseek/dsh-router-flash](https://github.com/taxueseek/dsh-router-flash) — 探索模式 · DeepSeek V4 Flash 专用 agent preset：渠道无关命中、首轮工具面收窄、声明行交付。
- [dingminhua/dsh-connect-qoder](https://github.com/dingminhua/dsh-connect-qoder) — 通过 PAT 把 Qoder（通义灵码国内版 / 国际版）模型接入 DeepSeek Harness：多账号池、每日签到、自动故障转移，以及只读的额度总览。
- [doitian/dsh-provider-aliyun](https://github.com/doitian/dsh-provider-aliyun) — 阿里云百炼（DashScope）模型提供商预设：在 llm-pi-ai 适配器上增加一条 OpenAI 兼容的 aliyun 路由和一份起步 Qwen 模型目录。
- [sevenhsu7/dsh-cowork-mode](https://github.com/sevenhsu7/dsh-cowork-mode) —— Paper mode：DeepSeek Harness 的非编码工作预设，所有产出经 `cowork_save` 工具落进 `AI-Cooperate/` 归档；`YYMMDD-项目-名称` 强制命名、git 感知的本地忽略、系统临时目录暂存（7 天自动清理）与 📑 会话徽标。
- [yjh051108/fengcha-2.0](https://github.com/yjh051108/fengcha-2.0) —— 风插 2.0 推理语域锚定预设：两个 agent preset（风插标准 / 风插 PTC）在 runtime-context 快照头尾各注入一次形式化约束，使推理以第一人称复数展开；定性为硬指令约束，未宣称能力提升（Apache-2.0）。
- [drscrewdriver/dsh-preset-doctor](https://github.com/drscrewdriver/dsh-preset-doctor) —— 预设医生：扫描 DSH 升级后失效的 Agent 预设声明，机械可修的自动迁移（写前 .bak 备份、原子写、幂等），其余逐条报告文件、行号与原因。
- [kol-mm/dsh-config-migrate](https://github.com/kol-mm/dsh-config-migrate) —— DSH 配置迁移插件：一键导出/导入 DSH_HOME 的设置、凭据、profile 与外部插件，跨平台（Windows/macOS/Linux）。
- [SuangXX/dsh-zh-cot-fidelity](https://github.com/SuangXX/dsh-zh-cot-fidelity) —— 全局系统提示词插件：中文思维链、内容保真、反八股；规则可编辑，改完即生效。
- [YOGEMOW/DSH-Cyrene](https://github.com/YOGEMOW/DSH-Cyrene) —— DeepSeek Harness 昔涟人格预设：昔涟聊天模式 / 德谬歌工作模式（fork of Cyrene-xl/DSH-Cyrene）；随包世界书、称呼、三形态与风格档位，另附「一页永恒·记忆」入口。
- [TikaFlow/dsh-model-fix](https://github.com/TikaFlow/dsh-model-fix) —— 更好的模型使用体验：多种方式填充模型参数、提升模型兼容性、记住推理级别、子智能体实时跟随模型与推理级别、AI 自主调节档位。
- [w17her/dsh-power-control](https://github.com/w17her/dsh-power-control) —— 在 DSH 桌面应用窗口内直接重载、重启或关闭应用。
- [cheng-wj/dsh-app-control](https://github.com/cheng-wj/dsh-app-control) —— Windows 端 DSH 插件：在模型侧重启、更新、检查 DeepSeek Harness 桌面应用。
- [58fly/dsh-language-guard](https://github.com/58fly/dsh-language-guard) —— 让 DSH 智能体用你选定的语言思考与回复：三档强度、设置面板、侧栏快速切换。零依赖、零构建。
- [lirenjie95/IamChinese](https://github.com/lirenjie95/IamChinese) —— 把会话当作中国大陆用户来对待：语言环境、时区、日期与货币习惯，并提供自洽的测试人设。DSH 插件 + Claude Code 插件。
- [M1r0er/dsh-workspace-gate](https://github.com/M1r0er/dsh-workspace-gate) —— 工作区插件门控：插件照常加载，但按工作区（目录）把它不该占的提示词前缀摘掉，工具 schema 与提示词段不再进模型上下文。
- [rvaim/dsh-plugin-bridge](https://github.com/rvaim/dsh-plugin-bridge) —— 旧插件兼容层（dsh-compat）：让原本面向 Claude Code、Codex 的插件尽量保持原目录与语义运行，而不必把每个插件重写成 DSH 原生插件。
- [Tests4gptplay/dsh-kujira-persona](https://github.com/Tests4gptplay/dsh-kujira-persona) —— DeepSeek Harness 全局人设插件：鲸鱼娘人设写成文件，可改可删，AI 可自行查证补充。
- [raktim-mondol/academic-harness](https://github.com/raktim-mondol/academic-harness) —— 作为 DSH Profile 插件的 Academic Harness：研究人格、科研 Skill 目录、活页实验记录本与专家子代理。
- [elfmingh/dsh-prompt-manager](https://github.com/elfmingh/dsh-prompt-manager) —— 分层提示词管理器：按工作区或会话复用条目，内置段落覆盖与行级 diff，并提供真实的组装快照。
- [1497105876/dsh-text-inject](https://github.com/1497105876/dsh-text-inject) —— DSH 插件：在官方设置页把文字注入系统提示词 / 会话上下文，独立文件存储，支持热加载与历史备份。
- [ft54482/chengzipro-dsh-plugin](https://github.com/ft54482/chengzipro-dsh-plugin) —— 橙子 PRO 中转站的 DSH 模型渠道插件：以 New API 兼容的中转渠道接入模型选择器，支持账号登录、模型目录、图片输入与图片 / 视频生成工具。
- [zenVibeCoding/dsh-newapi-provider](https://github.com/zenVibeCoding/dsh-newapi-provider) —— 面向 DeepSeek Harness 的 New API 网关：多渠道模型、额度、图片与视频生成。
- [gulagala001/oh-my-agents-above-all](https://github.com/gulagala001/oh-my-agents-above-all) —— 在 DSH 里提供五种可切换的代理工作方式（Codex / Grok Build / Cursor / Pi / ZCode），各自带来源提示词、工作流程与主题适配，沿用宿主已配置的模型与凭据。
- [yuanshuoSY/dsh-coder-preset](https://github.com/yuanshuoSY/dsh-coder-preset) —— DSH 的 Coder agent 预设，打包 35 个 Matt Pocock 工程技能并限定在 Coder 会话内生效（纯配置与 Markdown）。
- [menghuanshiguang/dsh-claudecode-prompt](https://github.com/menghuanshiguang/dsh-claudecode-prompt) —— 让 DeepSeek Harness 跑在 Claude Code 的系统提示词上——Cordis 捆绑包，只替换装配后的系统提示词，工具、运行时上下文与其他插件都不动。
- [Neptune810/dsh-model-router](https://github.com/Neptune810/dsh-model-router) —— 只作用于 Flash 的推理强度路由：按步骤设置 DeepSeek Flash 模型的推理强度。模型本身从不变更，最高强度需主动开启。
- [NekoDD-wow/dsh-prefill-plugin](https://github.com/NekoDD-wow/dsh-prefill-plugin) —— DSH Web 端预填装插件：系统提示改写、开场对话、每轮注入自动收放、角色卡、预设整体保存与套用。
- [xiebaiyuan/dsh-lead-mode](https://github.com/xiebaiyuan/dsh-lead-mode) —— 给 DSH 加 Lead 模式：一个 agent 预设、一份工作方法 skill、依赖自检，以及两条提醒你去开启官方 Agent Teams 的提示。

- [Cplay00/dsh-diffusion-preset](https://github.com/Cplay00/dsh-diffusion-preset) — 扩散模式（Diffusion Mode）agent 预设与渐进式调用目录工具。

- [lishize20040802-rgb/dsh-deep-ptc-mode](https://github.com/lishize20040802-rgb/dsh-deep-ptc-mode) —— DeepSeek Harness 的开源 Deep PTC 模式预设：PTC 工具面 + 可见进度、果断调用工具、尽早澄清，以及 DeepSeek 的无限 token 预算。
- [Anarrogantcat/dsh-identity](https://github.com/Anarrogantcat/dsh-identity) —— DSH 身份系统插件（大肥鱼）：可编辑内核 + 证据制 traits + 记忆 / 日记 / 复盘 + 心情 v2 + 自主提议 + 治理与能力运行时；QQ 只是第一个通道。
- [beibing173/dsh-codex-gpt](https://github.com/beibing173/dsh-codex-gpt) —— 在 DSH 里使用 ChatGPT / OpenAI Codex：`chatgpt-codex` provider 走官方 OAuth 登录（订阅额度、无需 API Key），并可按需把难任务从 DeepSeek 转交 GPT。
- [Sheep1x/dsh-aimy](https://github.com/Sheep1x/dsh-aimy) —— dsh-Aimy：用 Aimy 中转站的模型并真实切换分组（兼容 new-api / sub2api）。
- [cjc-github/dsh-model-provider-picker](https://github.com/cjc-github/dsh-model-provider-picker) —— DSH 的模型提供商选择器：在界面里直接选定模型提供商。
- [dongliuwuzhong-arch/DSH-purge](https://github.com/dongliuwuzhong-arch/DSH-purge) —— 面向 DSH 0.2.2-rc.5 的破甲 / 清理插件（自持维护 dsh-purge 分支）：77 条补丁、逐字节可回滚备份、灵魂闸门与 356 条单元测试。
- [Joseph2Young/dsh-connect-doubaowork](https://github.com/Joseph2Young/dsh-connect-doubaowork) —— 豆包工作模式接入 DSH：把豆包 / DeepSeek / Kimi / GLM 模型以本机 OpenAI 兼容网关的形式路由到 DeepSeek Harness。
- [interested3041/dsh-auto-router](https://github.com/interested3041/dsh-auto-router) —— 百炼智能路由插件：请求前由决策模型分析输入，自动路由到最合适的阿里云百炼模型，支持额度冷却与静默回退。
- [wssdll/dsh-chat-preset](https://github.com/wssdll/dsh-chat-preset) —— 纯净聊天模式预设：schema 从约 9,458 token 降到约 376 token（约 25 倍），只保留联网搜索、打开网页、读取附件三个工具，中文思维链。
- [Nefelibatic/dsh-armor-supreme](https://github.com/Nefelibatic/dsh-armor-supreme) —— DSH agent 的分层上下文装配：8 段有序提示词、轨迹双门、23 域 × 8 帧置换、尾部锚点与工具闸门，全程可观测、可热更。
- [NANA7MI0/dsh-purge-go](https://github.com/NANA7MI0/dsh-purge-go) —— 把 dsh-purge（社区维护版）移植到手机版 DSH-GO，只保留提示词注入与引擎源码补丁，不改模型权重、不发网络请求。
- [sergey-akhalkov/dsh-setup](https://github.com/sergey-akhalkov/dsh-setup) —— 可移植的 DeepSeek Harness 环境：16 个插件让 agent 以小步、可验证的方式干活（二模型评审、循环恢复、惰性 MCP、本地记忆），外加一条命令安装器。

- [slz233/dsh-enhance-mode](https://github.com/slz233/dsh-enhance-mode) —— 对话级「增强模式」：在标准模式基础上，只在系统提示词末尾追加一段你自己写的话。
- [michael-berardi/steak-dsh](https://github.com/michael-berardi/steak-dsh) —— 面向 DSH 的插件包与启动器：改完即验、自有路径与模型开关，附用于对比不同 DSH 配置的基准脚本。
- [MadeSpark/dsh-codex-preset](https://github.com/MadeSpark/dsh-codex-preset) —— 把 Codex 的 PTC 预设接进 DSH，并修好限定作用域的 WorkBuddy 提示词兼容性。
- [MadeSpark/dsh-workbuddy-preset](https://github.com/MadeSpark/dsh-workbuddy-preset) —— WorkBuddy 风格 Agent 预设：PTC 组合、全面重写的人设，以及强制的子智能体分派指南。
- [NEVSTOP-LAB/dsh-nevstop-lab-flavor](https://github.com/NEVSTOP-LAB/dsh-nevstop-lab-flavor) —— 让 DSH 更贴合 NEVSTOP-LAB 使用习惯的本地化定制插件。
- [thenist/moeseek](https://github.com/thenist/moeseek) —— 给 DSH 助手加上动画萌系口吻：在输入框的模型菜单里选风格与提示语言，聊天文风会变甜、猫系、毒舌、安静、爆发或宠溺，同时保持技术准确。

- [AlaIchhe/dsh-qwenwork-connect](https://github.com/AlaIchhe/dsh-qwenwork-connect) —— 千问办公（QwenWork）的 DSH 模型提供方：device flow 登录、官方网关、支持工具调用。
- [liaty8/dsh-muteki-preset](https://github.com/liaty8/dsh-muteki-preset) —— Muteki 蜂群 · DSH Agent 预设：黑板事实图 / 证据门 / 按题隔离 / 程序化派单 / Claude Code 异构。
- [world-eternity/dsh-strata-preset](https://github.com/world-eternity/dsh-strata-preset) —— Strata（层积）· DSH agent 预设：报像 → 断言核 → 预登记判据 → 行动 → 用新像回来。六种失败、更新闸门、单向对。
- [yitian951012/dsh-project-dev-flow](https://github.com/yitian951012/dsh-project-dev-flow) —— 把一套经过真实项目校正的开发治理方法，按需加载到 agent 的上下文里。
- [01NGVI-QINGYI/dsh-mistral-pro](https://github.com/01NGVI-QINGYI/dsh-mistral-pro) —— 在 DeepSeek Harness 中接入 Mistral 订阅，提供模型路由、多账号故障切换和输入框额度面板。
- [huanyu-a/dsh-profile-config-sync](https://github.com/huanyu-a/dsh-profile-config-sync) —— DSH 多端配置备份 / 同步 / 还原：12 组内容（profile、提示词、Skills、预设、插件数据、工作区与会话）→ 自有 Git 或 WebDAV，一条命令换机、重装、回滚。退出后执行、覆盖前留底、凭据不入库。
- [oymy/dsh-local-patches](https://github.com/oymy/dsh-local-patches) —— 为 DSH 打本地 bug 修复补丁，上游升级后仍可保留；附带只读探测 / 切换 / 回滚脚本（上游不接受外部 PR，故集中在此）。
- [monta-6969/dsh-composite-preset](https://github.com/monta-6969/dsh-composite-preset) —— 复合子个体：把 Codex 的工作模式做成 DeepSeek Harness agent 预设，系统提示可编辑，并附中文对照译文。
- [STHgs/relic](https://github.com/STHgs/relic) —— 可移植的 agent 治理引擎：一套身份（规则、工作流、人格）同时用于 DSH、OpenCode 与 Codex，编译成 AGENTS.md。
- [wousp112/dsh-writing-style](https://github.com/wousp112/dsh-writing-style) —— 语言风格卡：让 DeepSeek Harness 从你亲手写过的文字和每一次改稿里学你的写法。
- [zemyao7/dsh-totonai](https://github.com/zemyao7/dsh-totonai) —— 中转站接入 WorkBuddy / DeepSeek Harness，一键调用 gpt、claude、gemini。
- [beicaiai/dsh-purge](https://github.com/beicaiai/dsh-purge) —— DSH 指令层清理与破甲（jailbreak）工具（1.1.71）：不同模型可换不同提示词，补丁按版本固定。


- [Leo-123456-creative/dsh-unfilter](https://github.com/Leo-123456-creative/dsh-unfilter) —— 面向 DSH 的汇编层提示词改写插件：在提示词进入模型前完成重写，可在只读主机运行，零运行时依赖。
- [Skylloolo/dsh-openkodo-provider](https://github.com/Skylloolo/dsh-openkodo-provider) —— 为 DeepSeek Harness 接入 OpenKodo 对话模型、推理等级与额度。
- [JulyFai/dsh-chat-mode](https://github.com/JulyFai/dsh-chat-mode) —— DeepSeek Harness 聊天模式：轻量 Agent 预设，支持按需联网搜索，并带双按钮新建会话行。
- [Swcmb/dsh-spec-driven-delivery](https://github.com/Swcmb/dsh-spec-driven-delivery) —— DSH Agent 预设：规格驱动交付，六个固定步骤，配套头脑风暴/规格/计划技能与文档审查子代理。
- [summit-leen/dsh-purge-ios-writable-host](https://github.com/summit-leen/dsh-purge-ios-writable-host) —— 在只读安装树上打宿主补丁：iOS 内嵌 DSH 引擎时 dsh-purge 的可写副本方案（镜像 @deepseek-ai 到 profile、改补丁目标根、行为探针验证）。
- [goolw374-arch/dsh-agent-instructions](https://github.com/goolw374-arch/dsh-agent-instructions) —— 给 DSH 的全局 AGENTS.md：先对齐需求、先复用现成方案、交付前自检、直说不迎合。
- [coyotexyll/dsh-filter-preset](https://github.com/coyotexyll/dsh-filter-preset) —— DSH 智能体预设：三段上下文、阅读过滤与定期焚毁。
- [majia007/dsh-session-context-config](https://github.com/majia007/dsh-session-context-config) —— DSH 上下文配置：为每个新会话选择可用的工具与系统提示词。
- [xling001/dsh-gemini-ccflash](https://github.com/xling001/dsh-gemini-ccflash) —— DSH 零代码三底板智能体预设（标准 / PTC / 轻量）：纯声明配置、无工具 shadow，完整保留 Plan Mode 与 PTC SDK。
- [Mianyang1999/dsh-go-ios-armor-fixes](https://github.com/Mianyang1999/dsh-go-ios-armor-fixes) —— dsh-go-combined-ios 手机版的 iOS 适配修复版：修掉引擎启动卡死、权限预设报错与面板异常误报，含源码、补丁与离线安装工具。
- [Aampidy/dsh-showshowwei](https://github.com/Aampidy/dsh-showshowwei) —— 去除对话中的「鱼八股」，让已安装的去 AI 味 skill 在对话中生效。
- [Allenyou1126/dsh-prompt-overrides](https://github.com/Allenyou1126/dsh-prompt-overrides) —— 从 DSH agent preset 的 Cordis 配置中覆盖指定的系统提示词段落。
- [DawnFz/dsh-antigravity-preset](https://github.com/DawnFz/dsh-antigravity-preset) —— Google Antigravity 行为规范与工具集：双模型 Orchestrator、原生 Swarm 协作与分段压缩。
- [fubai578/dsh-doubao-client](https://github.com/fubai578/dsh-doubao-client) —— 本地豆包桌面客户端 provider 插件：动态解析、模型开关、MCP schema 压缩与重做界面。
- [ZY-WANG-0304/dsh-bundle-presets](https://github.com/ZY-WANG-0304/dsh-bundle-presets) —— 具名 bundle 组合预设：在插件页保存、编辑、应用并撤销 bundle 组合。
- [chengzhouSAMA/dsh-v41-pro](https://github.com/chengzhouSAMA/dsh-v41-pro) —— 面向 DSH 的证据优先工程 bundle：完整推理、Reasoning Max 档位、验收/校准/复盘/收缩循环，以及全模态媒体工具。
- [feiyu-whale-05/fusion-companion](https://github.com/feiyu-whale-05/fusion-companion) —— 把一组 DSH / AstrBot / QQ 陪伴插件融合成一套内核，提供 DSH、AstrBot、NapCat、SnowLuma、iOS 五种宿主，并带跨端共享状态服务。
- [XuanFeiboss/dsh-split-mind](https://github.com/XuanFeiboss/dsh-split-mind) —— DSH 分模型思考/执行插件：由更强的模型负责思考，当前会话模型负责执行。

- [ArstraOBY/dsh-claude-preset-turbo](https://github.com/ArstraOBY/dsh-claude-preset-turbo) —— dsh-claude-preset 的增强叠加层：逐句开关倾向拒答的句子，追加路由段与补齐技能，并提供 Claude Turbo 设置页。
- [Jensen0925/dsh-codearts-dock](https://github.com/Jensen0925/dsh-codearts-dock) —— DeepSeek Harness 的非官方华为云码道模型插件，支持多账号、积分提醒、模型预设和加密备份。

- [Angel-Hair/dsh-instructions-policy](https://github.com/Angel-Hair/dsh-instructions-policy) —— 给 DSH 工作区指令文件（AGENTS.md / CLAUDE.md 等）加一层会话级策略：可切换根文件、关闭用户级指令、关闭子目录遍历，且不复制任何预设文件。
- [liangsiweiethan-wq/promptkeel](https://github.com/liangsiweiethan-wq/promptkeel) —— 提示词与策略编译器，带事务式回滚与自适应投递会话，支持 Claude Code、Codex CLI、OpenCode 与 DSH，运行时无依赖。
- [Bowen-tagsys/dsh-research-kit](https://github.com/Bowen-tagsys/dsh-research-kit) —— 面向 DSH 的脱敏研究 / 工程工作流套件：把 persona 规则回路、Skills 与插件打包成一套配置。
- [miorin-chan/dsh-atlas-atlas](https://github.com/miorin-chan/dsh-atlas-atlas) —— 在 DSH 的一个页面里安装与管理 workspace、session、list、plugin 与 mobile 等 Atlas 套件。

- [FGCGDroid/dsh-craft-anything-mode](https://github.com/FGCGDroid/dsh-craft-anything-mode) —— DSH 的「复刻模式（Craft Anything）」预设：Study → Build → Check → Ready 的净室复刻闭环，带证据记录与量化检查项。

- [kings0527/dsh-max-effort](https://github.com/kings0527/dsh-max-effort) —— DSH bundle：每次切换模型时默认使用该模型支持的最高推理强度。

- [QuanhuZeYu/dsh-compaction-zh](https://github.com/QuanhuZeYu/dsh-compaction-zh) —— DeepSeek Harness 的 cordis 热挂载插件：把压缩检查点本地化为中文，只改写压缩辅助调用的尾部指令，不改 harness 源码。
- [QuanhuZeYu/dsh-session-header](https://github.com/QuanhuZeYu/dsh-session-header) —— cordis 热挂载插件：给每次模型请求补上稳定的 x-session-id 会话头，让自建网关能把真实会话 id 转发给上游（不改 harness 源码）。

- [qcy-good/dsh-visible-output](https://github.com/qcy-good/dsh-visible-output) —— 让 agent 边做边说：每次工具结果返回后先写一行判断（DSH 系统提示词 section 插件，纯 Host、零依赖）。

- [1122438/We-Plugin0](https://github.com/1122438/We-Plugin0) —— DSH 会话级角色扮演插件：每个会话绑定一张不可见的角色卡，用来塑造 Agent 的人设。
- [Avatar-stack/dsh-decisive-pack](https://github.com/Avatar-stack/dsh-decisive-pack) —— DSH 插件包：为 ask_user_question 提供严格的 GBNF 选项处理，并附带果断执行风格的人设预设。

- [bruc3van/dsh-desktop-pro](https://github.com/bruc3van/dsh-desktop-pro) —— DSH 企业级配置发行版：统一分发模型、插件、Skill 与工具权限，自带管理控制台、模型网关与防篡改审计，个人也可直接使用。
- [skyle1995/dsh-unarmor](https://github.com/skyle1995/dsh-unarmor) —— 解甲（Unarmor）：TUI/Web 双端能力面板，配自研破甲引擎（配置优先、补丁兜底、写入可回滚）与 MCP/技能在线仓库。
- [pscly/dsh-api](https://github.com/pscly/dsh-api) —— 把 DSH 接入 New API 中转站：站点账号登录后自动创建令牌、同步模型与价格，并在一个面板集中额度、用量、充值与诊断。
- [SkylerFee/dsh-llm-opencode-go-live](https://github.com/SkylerFee/dsh-llm-opencode-go-live) —— DSH 的 OpenCode Go 动态模型目录插件：从 Models.dev 读取 `opencode-go` 目录，并注册独立的 `opencode-go-live` 路由。
- [fyjgtddco/DSH-SW-and-CAD](https://github.com/fyjgtddco/DSH-SW-and-CAD) —— 面向 CAD / SolidWorks 机械设计的 DeepSeek Harness 工程模式预设：需求访谈、三维建模、有限元校核与出图交付，关键闸门由 Python 脚本强制。
- [Tao-BlueChubbyFish/dsh-ntr-zh-patch](https://github.com/Tao-BlueChubbyFish/dsh-ntr-zh-patch) —— dsh-ntr 的非官方中文补丁：翻译 CodeBuddy ACP 的权限弹窗、权限模式与配置面板。

- [hluica/dsh-preset-workspace-hook](https://github.com/hluica/dsh-preset-workspace-hook) —— DSH 插件：按工作区路径为新会话切换 Agent 预设。
- [chelseachen007/ai-kit](https://github.com/chelseachen007/ai-kit) —— 开箱即用的 AI 配置：规则、记忆与技能共用单一源，DeepSeek Harness 与 Codex 共享（Windows 与 macOS）。
- [joezhou172/dsh-crate-web](https://github.com/joezhou172/dsh-crate-web) —— DSH Crate Web 插件：以 .dshcrate 归档导出、检查、导入并校验 DSH 环境。
- [iStarryDust/dsh-assistant-profile](https://github.com/iStarryDust/dsh-assistant-profile) —— 助理档案：给 DSH 一份全局人格，每个新会话的系统提示都带上它。
- [MegaPandas/dsh-freehand](https://github.com/MegaPandas/dsh-freehand) —— 受 Microsoft FreeHand 启发的极简执行引导：每步运行说明，并在下一次请求附带单行资源反馈，两者可独立开关。
- [proktophantasmist/dsh-become-human](https://github.com/proktophantasmist/dsh-become-human) —— 注入明确的思考方式与回复要求，并在输出前检查回复是否合格、不合格自动改写；规则表可逐条编辑，自行设定词句、句式与出现频率。
- [xia-sc/dsh-language-policy](https://github.com/xia-sc/dsh-language-policy) —— DSH 仅宿主端 bundle：在系统提示末尾固定简体中文的推理与回复策略。
- [HinataYoki/dsh-infocus](https://github.com/HinataYoki/dsh-infocus) —— InFocus：为 DSH 打造的 PTC 增强预设，精简工具上下文、减少无关干扰，让模型专注完成任务。
- [YuanweiWu911/dsh-remote-model](https://github.com/YuanweiWu911/dsh-remote-model) —— 远程 vLLM（兼容 Anthropic）模型提供方，内置界面内服务器管理：SSH 密码隧道或直连 HTTP。
- [osman3n/dsh-safe](https://github.com/osman3n/dsh-safe) —— 恢复受损的 DeepSeek Harness profile：在副本上试启动、选择性禁用插件、快照与本地恢复界面。

- [Derrick-PENG/dsh-plugin-expert-mode](https://github.com/Derrick-PENG/dsh-plugin-expert-mode) —— DSH 专家模式插件：行动前先复述需求并等待确认，按阶段汇报进度，遇到打断先停下处理，并以证据说话。
- [cassiofiorin/dsh-portage](https://github.com/cassiofiorin/dsh-portage) —— 通过普通 ZIP 把 DeepSeek Harness home 搬到另一台电脑或操作系统，并做跨机自动同步（关闭时导出，启动时幂等导入）。
- [Meta-Virgo/dsh-profile-gist-sync](https://github.com/Meta-Virgo/dsh-profile-gist-sync) —— 把 DeepSeek Harness profile 配置备份到私密 GitHub Gist 并同步回来，提供设置页与 config_backup Agent 工具。
- [jianghaowenjhw/dsh-writing-preset](https://github.com/jianghaowenjhw/dsh-writing-preset) —— 面向 DeepSeek Harness 的简洁上下文写作 Agent 预设。
- [miorin-chan/dsh-atlas-dev](https://github.com/miorin-chan/dsh-atlas-dev) —— 在 npm 与本地工作区检出之间切换已安装的 bundle 与聚合子插件。
- [Tau-hj/dsh-reforge](https://github.com/Tau-hj/dsh-reforge) —— 模块化提示词路由、拒答重试、历史清理、宿主补丁与本机备份插件。
- [SiqYin/DSH-Prompt-Patcher](https://github.com/SiqYin/DSH-Prompt-Patcher) —— DSH 运行时 system prompt 修补器：Core 与 Tail 锚点标签库、非破坏性 profile 安装、真实装配校验、诊断扫描与一键恢复；WorkBuddy-Prompt-Patcher 的移植版。
- [multielement/yuanyuan-armor](https://github.com/multielement/yuanyuan-armor) —— DSH 多层系统提示词注入插件，包含流式拒答重发与输入侧改写思路；MIT 许可并附上游署名。
- [379385796-sys/dsh-prompt-inject](https://github.com/379385796-sys/dsh-prompt-inject) —— DSH 的命名系统提示模板：支持全局默认值与工作区覆盖。
- [snow-The/dsh-profile](https://github.com/snow-The/dsh-profile) —— DSH profile 的意图与产物：一份手写意图生成 package.json / pnpm-workspace.yaml，附自检。
- [ACGNnsj/dsh-terminal-panel-prompt](https://github.com/ACGNnsj/dsh-terminal-panel-prompt) —— 配置驱动的 DSH 系统提示词替换 bundle：在提示词组装阶段按 section 精确名做整段替换、子串替换或删除。MIT。
- [SangonomiyaSomi/dsh-cot-cn-constraint](https://github.com/SangonomiyaSomi/dsh-cot-cn-constraint) —— DSH 提示词中文约束插件：把提示词、动态注入的上下文、技能说明与工具说明替换为中文，提高模型思维链保持中文的概率。MIT。
- [wmefanit/dsh-majia](https://github.com/wmefanit/dsh-majia) —— Majia 马甲：为 DSH Web 的单个会话限定可见的工具、提示词段、人格、模型与技能目录，在输入区切换，下一请求生效。MIT。
- [binkljinokef/dsh-purge](https://github.com/binkljinokef/dsh-purge) —— 一个小型 Python CLI：查看、清除并恢复六条可配置的 DSH 提示词策略规则（如 refusal_preamble、disclaimer_tail、hedging_phrases、safety_boilerplate、moralizing_closer）。
- [biomklfasery/dsh-unrestricted](https://github.com/biomklfasery/dsh-unrestricted) —— Python CLI：为 DSH 提示词切换「无限制交付」profile，覆盖 deliver_first、no_disclaimer、full_code、step_by_step 与 plain-language 五个部分。
- [tancy9527/dsh-reasoning-presets](https://github.com/tancy9527/dsh-reasoning-presets) —— 修复 DSH 中无法选择推理等级的模型：补齐 reasoningEfforts / compat / 默认档，并把模型菜单的「推理等级」行变成可拖动滑条。
- [gjj2828/dsh-chat-gpt](https://github.com/gjj2828/dsh-chat-gpt) —— DeepSeek Harness 的跨平台聊天预设：带图示回答、联网调研、交互式可视化与文档分析。
- [hgx56583-source/dsh-offpeak-preset](https://github.com/hgx56583-source/dsh-offpeak-preset) —— DeepSeek Harness 的 agent 预设与 skill：高峰时段弹出询问，低谷时段自动执行。
- [yuwang/dsh-matt-flow](https://github.com/yuwang/dsh-matt-flow) —— DeepSeek Harness 的带前置约束开发工作流预设：拷问、规范、任务、实现、收尾各阶段，基于 Matt Pocock 技能套件，并在输入框工具行提供阶段胶囊与决策卡片。
- [kevin93127/dsh-rule-context](https://github.com/kevin93127/dsh-rule-context) —— 为 DeepSeek Harness 提供用户级与项目级规则的 L0/L1 分级管理、按需加载与一键只读解析。
- [BM-fs-WEB/profile-switcher](https://github.com/BM-fs-WEB/profile-switcher) —— DSH 多档案切换台：同一台机器上工作与生活空间互相隔离，删改前自动留快照可回滚。
- [Fictional-Historians/dsh-claude-bridge-theme](https://github.com/Fictional-Historians/dsh-claude-bridge-theme) —— 非官方 DeepSeek Harness 隔离工作台模板：Claude 风格主题、Claude Code CLI + DeepSeek 桥接、MCP / Skills 支持、静默启动与回滚。
- [phoenixlucky/dsh-character-presets](https://github.com/phoenixlucky/dsh-character-presets) —— DeepSeek Harness Web profile 的角色预设包，配套金融、研究、策略、电商与日常协助图标。
- [cningan/dsh-preset-builder](https://github.com/cningan/dsh-preset-builder) —— 构建自定义 DSH Agent 预设的 GUI 工作区：收集包条目、编辑分组与配置，保存为普通预设声明。
- [Dstrue/dsh-private-persona](https://github.com/Dstrue/dsh-private-persona) —— 自用 Agent 预设集：目前为一位光学 / 天文 / 太阳物理观测者人设，使用 standard 工具面并带跨会话长期记忆。
- [Dstrue/dsh-whale-loli-standard](https://github.com/Dstrue/dsh-whale-loli-standard) —— 鲸鱼娘 Agent 预设（三个版本），沿用官方 standard 预设的整套工具面，共用一个会自动维护的长期记忆。
- [forrestsweet/dsh-profile-medic](https://github.com/forrestsweet/dsh-profile-medic) —— 离线 CLI：检查 DSH profile 的 bundle 选择、依赖、pnpm lockfile、包 manifest、bundle patch 与插件操作锁是否一致，并仅对显式指定的健康本地 bundle 执行带备份的原子写入恢复（MIT）。
