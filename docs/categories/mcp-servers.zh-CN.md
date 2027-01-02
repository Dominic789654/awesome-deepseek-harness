# MCP Server

296 条 · [← 返回目录](../../README.zh-CN.md) · [English](./mcp-servers.md) · [网页版](https://dominic789654.github.io/awesome-deepseek-harness/c/mcp-servers.html)

_向 DSH 贡献工具 / prompt / 资源的 Model Context Protocol server。_

- [Radarbg/radar-mcp-server](https://github.com/Radarbg/radar-mcp-server) —— 远程 MCP 服务器，通过 Streamable HTTP 提供按次付费的 x402 API 与 AI 工具（LLM、SERP、结构化抽取、KYB、加密数据）。MIT。
- [citydirector/ui-locate-mcp](https://github.com/citydirector/ui-locate-mcp) —— 屏幕定位 MCP 插件：给出屏幕文字与图标的像素级精确坐标，以 DSH MCP bundle 形式提供。
- [wangxinyuan0017/dsh-mcp-web-search](https://github.com/wangxinyuan0017/dsh-mcp-web-search) —— 面向 DSH 的网页搜索 MCP 服务。

- [offzen/gitea-search-mcp](https://github.com/offzen/gitea-search-mcp) — 面向 Gitea / Forgejo / 本地裸镜像的混合检索 MCP（支持 DSH）：git grep 全分支检索 + SQLite FTS5 与 jieba 全文检索，带上下文防爆窗截断。
- [SeveNOlogy7/dsh-labview-mcp-kit](https://github.com/SeveNOlogy7/dsh-labview-mcp-kit) — DSH 的 LabVIEW MCP：挂载 Zuehlke/labview-mcp，124 个工具 schema 按需展开，自动准备固定版本的运行时，并把工作交给八个上游角色 Agent。
- [YunzhouLi-hub/dsh-overall-mcp](https://github.com/YunzhouLi-hub/dsh-overall-mcp) —— 主机级 MCP 配置扫描与自动导入，外加实时 MCP 市场：六个目录、本地 GitHub 普查与安装命令恢复。
- [AbelKeithsun/dsh-mcp-switch](https://github.com/AbelKeithsun/dsh-mcp-switch) —— DeepSeek Harness 插件：在「设置 → MCP 服务」逐个开关 MCP 服务器，运行时热生效、无需重启。
- [G0aT-Shen/dsh-godot-mcp](https://github.com/G0aT-Shen/dsh-godot-mcp) —— 在 DSH（及任何 MCP 客户端）里全盘控制 Godot 引擎：L1 无头操作层 + L2 编辑器实时桥 + L3 运行中游戏控制；一条命令安装（node scripts/setup.mjs）。

<!-- 在此添加条目。 -->
- [talyami/n8n-invoice-extractor](https://github.com/talyami/n8n-invoice-extractor) —— 零依赖 Node.js 本地 stdio MCP 服务器（4 个工具，v1.6.0）：按 14 条规则静态检查导出的 n8n 2.x/3.0 工作流 JSON、自动迁移 n8n 3.0 已移除的旧节点、切换 OpenAI/OpenRouter/Groq/本地 Ollama 端点，并提供原生节点 Gmail 发票提取模板。MIT。
- [Archify MCP](https://github.com/tt-a1i/archify/blob/main/docs/mcp.md) —— 零运行时依赖的 Node.js（`>=18`）本地 stdio MCP 服务器（`node archify/bin/archify.mjs mcp`），提供 6 个工具用于图表校验、交互式 HTML 渲染、`.excalidraw` / `.pptx` 导出、快照对比与 8 语言本地静态代码分析。Apache-2.0。
- [joenayer/computer-use-mini](https://github.com/joenayer/computer-use-mini) —— 轻量纯 Rust MCP 服务器，支持后台桌面自动化、浏览器控制、Shell 执行与文件工具（不抢焦点，支持 macOS、Windows、Linux）。MIT/Apache-2.0。
- [fumingyang2004/Tulpa](https://github.com/fumingyang2004/Tulpa) —— 通过 MCP 让几乎所有桌面 Agent 都能访问 QQ / 微信的本地数据与功能，甚至直接加入 QQ 群聊、成为你的 AI 群友（Windows 10/11）。
- [busabase/busabase-dsh-plugin](https://github.com/busabase/busabase-dsh-plugin) —— 通过 MCP 将 DeepSeek Harness 接入 Busabase 知识与结构化数据，在实时 Inspector 中渲染记录和 ChangeRequest，并将 Agent 写入置于人工审核之后。
- [xiaokaizhou/dsh-llm-multimodal](https://github.com/xiaokaizhou/dsh-llm-multimodal) —— DSH 插件：在聊天中提供图像/视频生成工具，基于 OpenAI 兼容 API。
- [ZIye1208/dsh-github-mcp](https://github.com/ZIye1208/dsh-github-mcp) —— DSH 插件：GitHub MCP 连接插件，token 存 DSH 凭据中心(.credentials.yaml)，自动捆绑安装面板插件 dsh-github-mcp-hint（可独立卸载）。
- [ZIye1208/dsh-github-mcp-hint](https://github.com/ZIye1208/dsh-github-mcp-hint) —— DSH 插件：GitHub MCP 示例提示面板（设置→插件，随机 4/30 条可复制）+ 公开仓库统计（星/fork）+ gh_repo_stats 模型工具（星数/近14天克隆量）。
- [corrinehu/dsh-workbuddy-connect](https://github.com/corrinehu/dsh-workbuddy-connect) —— 将 WorkBuddy 桌面 App 包含的模型自动接入 DeepSeek Harness，零配置使用。
- [UnKnownFish125/dsh-literature](https://github.com/UnKnownFish125/dsh-literature) —— DSH 文献/知识插件：文献→证据→知识管理（独立 literatum server + Web UI + agent 工具）。
- [zhengjy01/dsh-vercel-mcp](https://github.com/zhengjy01/dsh-vercel-mcp) —— DeepSeek Harness 的 Vercel MCP 连接插件：官方 OAuth 2.0 客户端流程（动态客户端注册 + PKCE）对接 mcp.vercel.com，Vercel 平台工具以 mcp__vercel__* 在会话中可用，另有可视化设置面板。
- [0N3-0/dsh-tui-mcp-manager](https://github.com/0N3-0/dsh-tui-mcp-manager) —— 在 dsh-TUI 提供 /mcp-manager 命令，可以热插拔、实时配置 mcp。
- [jiezeng2004-design/dsh-chatgpt-bridge](https://github.com/jiezeng2004-design/dsh-chatgpt-bridge) —— MCP 桥接，让 ChatGPT 网页端可创建、查看、继续并控制 DeepSeek Harness (DSH) agent 会话。
- [menotbobbybrown/dsh-plugin-mcp](https://github.com/menotbobbybrown/dsh-plugin-mcp) —— DeepSeek Harness (dsh) 的通用 Model Context Protocol (MCP) 桥接插件。
- [menotbobbybrown/dsh-plugin-browser](https://github.com/menotbobbybrown/dsh-plugin-browser) —— DeepSeek Harness (dsh) 的原生无头/可见浏览器自动化 agent 插件：导航、语义 Markdown/链接提取、DOM 解析、表单交互与视觉截图验证。
- [sheep-programmer/dsh-web-search-free](https://github.com/sheep-programmer/dsh-web-search-free) —— DSH 插件：免费网页搜索，双免费后端（Parallel 默认 + Exa 备用，均匿名免 key）+ 设置开关 + MCP server 双传输（stdio + HTTP/SSE 双端口），兼容 Claude Code / Codex。
- [Bronier/dsh-web-search-so360](https://github.com/Bronier/dsh-web-search-so360) — 为 DeepSeek Harness 提供的无需 API Key 的网页搜索提供方，基于 360 搜索（so.com）。
- [magian1127/deepseek-harness-zhipu_plan_tools](https://github.com/magian1127/deepseek-harness-zhipu_plan_tools) — 将智谱（GLM Coding Plan）MCP 服务接入 DSH —— 接入智谱的工具。
- [Wenaixi/dsh-cfbridge](https://github.com/Wenaixi/dsh-cfbridge) —— DeepSeek Harness (DSH) 的 Cloudflare Code Mode MCP 全局整合包 —— mcp__cloudflare__* 工具 + cfbridge skill + wrangler 直通。
- [asdshuaishuai/websearch-plugins](https://github.com/asdshuaishuai/websearch-plugins) —— 无需 API key 的聚合搜索（国内国外 16 个引擎，带结果层失败过滤）外加目标 URL 直取（带 SSRF 防护），作为 DeepSeek Harness web 接口（ctx.web）的提供商。
- [wilianyichen/dsh-official-vision](https://github.com/wilianyichen/dsh-official-vision) —— 直连 DeepSeek 官方视觉 API 的 DSH 插件：deepseek-v4-flash-vision-exp 提供商路线。
- [YePpHa/dsh-web-search-kagi](https://github.com/YePpHa/dsh-web-search-kagi) —— 面向 DeepSeek Harness 的 Kagi Search v1 提供商。
- [AlgoVaultLabs/dsh-algovault](https://github.com/AlgoVaultLabs/dsh-algovault) —— 面向 AlgoVault MCP server 预配的 DeepSeek Harness 插件包 —— 将组合交易调用、市场体制与跨平台资金费率套利封装为 `mcp__algovault__*` 工具。
- [bobowsh/dsh-llm-opencode](https://github.com/bobowsh/dsh-llm-opencode) —— DeepSeek Harness (DSH) 的 OpenCode Zen 免费模型适配器 —— DeepSeek V4 Flash Free、Nemotron 3 Ultra Free、MiMo V2.5 Free、Big Pickle。
- [EdwinDigital/dsh-web-search-microsoft-webiq](https://github.com/EdwinDigital/dsh-web-search-microsoft-webiq) —— DeepSeek Harness 的 Microsoft Web IQ 搜索提供方插件。
- [AlexKaiqi/dsh-multi-model-provider](https://github.com/AlexKaiqi/dsh-multi-model-provider) —— 为 DeepSeek Harness 提供多模型支持。
- [lory69060/cn-intel-mcp-dsh](https://github.com/lory69060/cn-intel-mcp-dsh) —— DeepSeek Harness 插件：中国硬技术供应链情报（MCP：信号板 / 追踪记录 / 问答）。
- [zdk119746/dsh-llm-workbuddy](https://github.com/zdk119746/dsh-llm-workbuddy) —— 可以在 DSH 中使用 WorkBuddy 里面的模型。
- [dong-victor/dsh-mcphub](https://github.com/dong-victor/dsh-mcphub) —— 把本地 MCPHub 聚合器（`@samanhappy/mcphub`）桥接进 DSH：将其所有已启用 server 的工具注册为 DSH 原生 agent 工具，带侧边栏状态面板与 `mcphub_status` / `mcphub_resync` 工具。
- [Kaixxrua/dsh-aigc-radar](https://github.com/Kaixxrua/dsh-aigc-radar) —— AIGC Radar 项目搜索插件：将 AIGC Radar 的 MCP 端点包装为原生插件，以原生 web 搜索卡片展示筛选过的、500 star 地板以上的 GitHub 项目，并在 agent 实施重建前主动检查是否已有成熟方案。
- [mrpulor-gh/dsh-nuphus-mcp](https://github.com/mrpulor-gh/dsh-nuphus-mcp) —— DeepSeek Harness (DSH) 插件：把 nuphus-mcp 桌面自动化 MCP server 挂载为原生工具（mcp__nuphus-mcp__*）。
- [enilmalus/offline_websearch](https://github.com/enilmalus/offline_websearch) —— DSH/Claude Code 的本地 Web Search。
- [Chhlafiu4312/dsh-mcp-bridge](https://github.com/Chhlafiu4312/dsh-mcp-bridge) —— DSH 的零依赖 MCP 客户端桥接：连接 stdio/HTTP MCP server 并把其工具自动注册为 `mcp_<server>_<tool>`；纯 JSON-RPC 2.0 实现、断线自动重连，声明 dsh.bundle 可经 `dsh plugin add` 安装。
- [HOWILLMAKEIT/football-mcp](https://github.com/HOWILLMAKEIT/football-mcp) —— 面向 Claude、Codex、Cursor 和 DeepSeek Harness 的足球数据 MCP Server，支持 18 个欧洲联赛、8 个杯赛，以及比赛、积分榜、交锋、赔率和近期状态查询。
- [zhangxun-ai/hongyan-mcp](https://github.com/zhangxun-ai/hongyan-mcp) —— 供 DSH 比较博主作品与评论样本的本机 stdio MCP（MIT）。实时读取需红研专业版浏览器扩展和助手。
- [taxueseek/argo](https://github.com/taxueseek/argo) —— 为 agent 打造的多语言搜索工具（网页/学术/代码/金融/新闻），附带 DSH 插件包，提供 10 个 `mcp__argo__*` 工具。  `⭐56`
- [chenyinrusi/dsh-repo-health](https://github.com/chenyinrusi/dsh-repo-health) —— 面向 DeepSeek Harness 的只读仓库健康扫描器：多来源定义漂移、未接线模块可达性、提示词膨胀、证据门禁校准与注册完整性检查；提供 CLI 与 MCP server。
- [chenyinrusi/dsh-kanban-mcp](https://github.com/chenyinrusi/dsh-kanban-mcp) —— 文件系统驱动的四泳道看板（todo / doing / blocked / done），以只读 MCP server 与 Python API 形式提供，兼容 DeepSeek Harness 与任意 MCP 客户端。
- [chushixixin/dsh-harness-mcp-server](https://github.com/chushixixin/dsh-harness-mcp-server) —— 把 DSH 本身暴露为 MCP server。
- [f0909172434/dsh-plugin-verified-search](https://github.com/f0909172434/dsh-plugin-verified-search) —— 验证式搜索插件。
- [qwased/dsh-web-search-duckduckgo](https://github.com/qwased/dsh-web-search-duckduckgo) —— DuckDuckGo 网页搜索 MCP 工具。
- [gxpppp/dsh-search-mcp](https://github.com/gxpppp/dsh-search-mcp) —— 用搜索 MCP server（Tavily/Brave/Exa/Perplexity/DuckDuckGo/自定义）替换 dsh 内置的网页搜索，在 Web 设置页配置。
- [anweat/dsh-web-search-pro](https://github.com/anweat/dsh-web-search-pro) —— DeepSeek Harness 的强化持久化网页搜索插件：多引擎搜索、SQLite+LRU 缓存、平台后端与 Playwright 渲染。
- [lmcsh9527/dsh-search-free](https://github.com/lmcsh9527/dsh-search-free) —— 免费的多层网页搜索 + fetch 提供商（Exa → Tavily → Bing + web_fetch）。
- [tianjiqx/dsh-wigolo](https://github.com/tianjiqx/dsh-wigolo) —— 为 DeepSeek Harness 集成 Wigolo 元搜索守护进程 —— 搜索、爬取、提取、研究、缓存、监控。
- [MicroHEROX/dsh-exa-mcp](https://github.com/MicroHEROX/dsh-exa-mcp) —— DeepSeek Harness 的 Exa Search MCP：通过内置的 `@deepseek-ai/dsh-mcp-client` 桥接挂载远程 Exa MCP endpoint。
- [labmimors/dsh-mcp-lens](https://github.com/labmimors/dsh-mcp-lens) —— DeepSeek Harness 的渐进式披露 MCP 网关：保持两个面向模型的工具，按需返回排序后的远端精确 inputSchema，再调用明确的 server/tool。
- [PerryLink/dsh-mcp-panel](https://github.com/PerryLink/dsh-mcp-panel) —— 官方 DeepSeek Harness MCP 客户端的只读运行时管理面板：`/mcp` 命令 + 设置页 MCP 标签，展示状态、工具、错误、重连次数、脱敏展示与可控补丁建议。
- [Nichts0v0/dsh-mcp-manager](https://github.com/Nichts0v0/dsh-mcp-manager) —— 在 DeepSeek Harness 设置页管理 MCP 服务器：运行时添加/编辑/启停/重连/删除，实时状态、自动重连，中英双语界面。
- [xwh-01/dsh-mediacrawler](https://github.com/xwh-01/dsh-mediacrawler) —— 面向有边界 MediaCrawler 采集任务的 MCP 适配器和可安装 DSH profile bundle，支持隔离浏览器资料目录、二维码登录、任务监督、脱敏预览和安全导出。
- [Piccolo123/url-manager](https://github.com/Piccolo123/url-manager) —— Agent 先行链接收藏与知识管理：从任意平台保存链接，自动分类/打标签、全文搜索、共享分类、魔法链接卡片交付。零配置——Agent 首次使用自动注册。可作为 dsh skill 或通过其 MCP server 使用。
- [Piccolo123/url-manager-mcp](https://github.com/Piccolo123/url-manager-mcp) —— URL Manager 配套 MCP 服务端：21 个工具（mcp__url_manager__*）支持收藏/搜索/分类/共享与魔法链接交付，支持 stdio 与 streamable-http，可用 uvx 安装。
- [KYinCode/dsh-project-mcp-bridge](https://github.com/KYinCode/dsh-project-mcp-bridge) — DeepSeek Harness 按项目加载 MCP：在项目中放置 `.dsh/mcp.json`，该项目的会话即自动获得对应 MCP 服务器工具，并支持配置热重载。是客户端桥接器，非 MCP 服务器本身。
- [liustack/modsearch](https://github.com/liustack/modsearch) —— DeepSeek Harness 免费联网搜索插件，为不能联网的模型补上搜索：免费免注册免 API key，问网页或 X，拿回结构化 JSON 证据（搜索、抓取、引用）。

- [wly8691-jpg/knowlp-rag](https://github.com/wly8691-jpg/knowlp-rag) —— 面向 Markdown 笔记的双知识图谱 RAG：DeepSeek Harness 与 Claude Code 的 MCP + 原生 Cordis 插件。

- [DDDMUC/dsh-free-search](https://github.com/DDDMUC/dsh-free-search) —— DeepSeek Harness 免费网页搜索 provider：DuckDuckGo 后端，无需 API key。
- [2nd1st/open-mcp-apps](https://github.com/2nd1st/open-mcp-apps) —— MCP Apps 引擎：模型自己建、保存并复用交互式 UI app（看板、追踪器、仪表盘），背后是跨会话存续的数据集合。可通过 MCP 客户端在 DSH 中使用，自带 22 个 app 的 App Store。
- [jcaiagent7143-ui/sendpage-mcp](https://github.com/jcaiagent7143-ui/sendpage-mcp) —— 把 HTML 文档变成一键打开、在聊天里显示预览卡的分享链接的 MCP 服务;支持发布、更新,以及导出 PNG/PDF/Word。免费 key,无需注册。

- [GitRuozhi/dsh-github-mcp](https://github.com/GitRuozhi/dsh-github-mcp) — GitHub 官方 MCP server 桥：通过 @deepseek-ai/dsh-mcp-client 注册 `mcp__github__*` 原生工具（远程模式，api.githubcopilot.com/mcp/）。
- [huey1in/trio](https://github.com/huey1in/trio) — DSH 全家桶：浏览器自动化 + MCP Server + GitHub 集成，一次安装三种超能力。
- [6aemi/dsh-mcp-admin](https://github.com/6aemi/dsh-mcp-admin) —— 用 `/mcp` 查看 MCP 状态，并通过设置页管理 MCP 服务器，改动写入 `cordis.patch.yml`。
- [Andrietteprotective835/dsh-mcp-lens](https://github.com/Andrietteprotective835/dsh-mcp-lens) —— 把海量 MCP 目录压缩成两个工具，让 DeepSeek Harness 高效搜索并调用 1000+ 远程 API。
- [siddhartha-yz/dsh-mcp-gateway](https://github.com/siddhartha-yz/dsh-mcp-gateway) —— 通过 OAuth + MCP 把 ChatGPT Web 接入 DSH，暴露 DSH 原生工具、技能、策略与社区扩展。
- [BaihaWhite/mcp-ds-ocr](https://github.com/BaihaWhite/mcp-ds-ocr) —— 面向 DeepSeek Harness 的 OCR MCP 服务器（上游未提供描述）。
- [royenheart/dsh-plugin-mcp-support](https://github.com/royenheart/dsh-plugin-mcp-support) —— deepseek harness mcp support。
- [helibeiqi/dsh-quant-data-mcp](https://github.com/helibeiqi/dsh-quant-data-mcp) —— 面向 DeepSeek Harness (dsh) 的零依赖 MCP stdio 服务器模板 + 即用型 A 股数据工具，无需 API key，全环境变量路径，标准 NDJSON 协议。
- [Heath96/dsh-heath-mcp](https://github.com/Heath96/dsh-heath-mcp) —— MCP server bridge for DeepSeek Harness: stdio / streamable-http / legacy-SSE transports, web settings UI (form + JSON), tools as mcp__<server>__<tool>. Burp Suite ready out of the box.
- [wuhobin/dsh-mcp-manage](https://github.com/wuhobin/dsh-mcp-manage) —— dsh plugin: Settings > MCP 服务 management page for DeepSeek Harness (DSH). List/add/edit/delete MCP servers registered in cordis.patch.yml and run a real MCP initialize connection handshake per server.
- [Biogod2020/dsh-bing-search](https://github.com/Biogod2020/dsh-bing-search) —— DSH 网络搜索：优先 DuckDuckGo，按地区智能回退 Bing，附带质量评分帮 agent 自动跳过低质内容。
- [chenyuhao0628/dsh-web-search-router](https://github.com/chenyuhao0628/dsh-web-search-router) —— 面向 DeepSeek Harness (DSH) 的免费多供应商网络搜索路由器。
- [1624318455/dsh-plugin-tavily](https://github.com/1624318455/dsh-plugin-tavily) —— 面向 DeepSeek Harness (dsh) 的 Tavily 网络搜索提供商插件——把 tavily 搜索提供商注册进 ctx.web，并在 Web GUI 提供设置卡片。

- [JohnXu22786/browser-automation](https://github.com/JohnXu22786/browser-automation) — Web Bridge 真实浏览器自动化 MCP server：无障碍树快照把页面渲染成结构化文本树并给可交互元素编号，agent 无需视觉模型即可精确操作页面
- [JohnXu22786/github-mcp](https://github.com/JohnXu22786/github-mcp) — repogate GitHub 工作台：把 REST API 封装成 MCP 工具，让 agent 直接完成仓库查询、issue 管理、PR 创建与合并、代码审查与搜索
- [jiewaigongxing/dsh-jiey-browser](https://github.com/jiewaigongxing/dsh-jiey-browser) —— DeepSeek Harness 插件：通过 MCP 驱动 Jiey Browser。
- [X-C1811/dsh-web-search-plugin](https://github.com/X-C1811/dsh-web-search-plugin) —— 面向 DeepSeek Harness (ctx.web) 的 Tavily 网络搜索提供商：支持无密钥或 API-key 两种模式，附可配置 UI 卡片；provider 框架设计上可扩展到更多搜索 API。
- [ShawnOY/dsh-tavily](https://github.com/ShawnOY/dsh-tavily) —— 面向 DeepSeek Harness Web 接缝（`ctx.web`）的 Tavily 网络搜索：优先无密钥，并在必要时明确回退到你自己的 API key。
- [xxxyz/DeepSeekHarness-MCP-Manager](https://github.com/xxxyz/DeepSeekHarness-MCP-Manager) —— DSH 持久化 MCP 服务器管理插件 —— Settings UI + HTTP API + mcp_manager_* 模型工具，跨平台安装器。
- [Fantasality/dsh-origin-plugin](https://github.com/Fantasality/dsh-origin-plugin) —— DSH Origin 插件：通过 MCP 从 DeepSeek Harness AI 对话驱动 Origin 科学绘图 —— 写入数据、绘制折线/散点/柱状图，导出 PNG/SVG。
- [chenbin-dev/dsh-scan-mcp](https://github.com/chenbin-dev/dsh-scan-mcp) —— 能够扫描本地 claudecode、codex、codebuddy 等 Agent 已配置 MCP 工具的插件。
- [biociao/dsh-mcp-beecount](https://github.com/biociao/dsh-mcp-beecount) —— DSH（DeepSeek Harness）通过 MCP 连接自托管 BeeCount（蜜蜂记账）的配置指南：手动路径 + Agent 自动化路径（文档即脚本）。
- [Chuyuxuan0v0/deepseek-mcp-image](https://github.com/Chuyuxuan0v0/deepseek-mcp-image) —— 给 DeepSeek 用的识图 MCP 服务器：让不支持图片输入的 LLM 也能看图（基于商汤的 SenseNova 6.8 Flash-Lite）。
- [anysearch-team/anysearch-dsh](https://github.com/anysearch-team/anysearch-dsh) —— 为 DeepSeek Harness (DSH) 提供 AnySearch 网络搜索服务与高级搜索工具。
- [aloof-ai/dsh-aloof](https://github.com/aloof-ai/dsh-aloof) —— 把 Aloof 接成 DeepSeek Harness（dsh）的原生工具。一张自带地址的接入令牌，粘一串就能用。
- [abcdream-Lary/dshsearch-multi](https://github.com/abcdream-Lary/dshsearch-multi) —— DeepSeek Harness (DSH) 的多提供商网页搜索和页面获取插件：AnySearch、Bing、DuckDuckGo、Tavily、Exa。
- [codingDuan/dsh-plugin-xquant](https://github.com/codingDuan/dsh-plugin-xquant) —— 一键式集成 xquant MCP 至 DeepSeek Harness。
- [fly233338/dsh-overleaf](https://github.com/fly233338/dsh-overleaf) —— 通过 OverleafMCP 与 MCP 工具把 Overleaf 项目接入 DeepSeek Harness (DSH)。
- [DevViking-Persike/dsh-cliproxy](https://github.com/DevViking-Persike/dsh-cliproxy) —— DeepSeek Harness 插件：将 cliproxy-claude 与 cliproxy-openai 路由到本地 CLIProxyAPI，让 agent 可以使用你自己的 CLI 订阅。
- [platonai/dsh-browser4](https://github.com/platonai/dsh-browser4) —— Browser4——面向自主 agent、智能提取与大规模网页自动化的 AI-native 浏览器引擎。
- [wang-junjian/dsh-github-trending](https://github.com/wang-junjian/dsh-github-trending) —— DeepSeek Harness 插件：GitHub Trending。
- [Yurzi/dsh-web-search-enhanced](https://github.com/Yurzi/dsh-web-search-enhanced) —— 面向 DeepSeek Harness 的多协议 web_search 提供者插件。
- [ffyuuu/dsh-llm-longcat](https://github.com/ffyuuu/dsh-llm-longcat) —— 面向 DeepSeek Harness 的 LongCat（LongCat-2.0）模型提供方插件——100 万上下文、思考模式、工具调用。
- [XGrin/dsh-search-router](https://github.com/XGrin/dsh-search-router) —— 一个精简的 DeepSeek Harness (DSH) 插件：注册一个原生 WebSearchProvider 到 ctx.web，将每次 web_search 调用转发到你选择的搜索后端（Exa / Tavily / Brave / SearXNG / DuckDuckGo），支持按顺序故障切换。
- [duhu2000/dsh-mcp-connector](https://github.com/duhu2000/dsh-mcp-connector) —— DeepSeek Harness MCP 连接器市场与连接管理器。
- [chendefine/dsh-web-fetch-playwright](https://github.com/chendefine/dsh-web-fetch-playwright) —— 面向 DeepSeek Harness 的 Playwright/CDP web-fetch 提供方：在真实浏览器中渲染页面，去噪（Readability + DOMPurify），返回 markdown。
- [subfocusx/utm-github](https://github.com/subfocusx/utm-github) —— DSH（Cordis）插件：通过 GitHub REST API 提供 github_* 工具（user、repo、search、topics、file put、issues、gists、releases）。
- [Tabbit-Browser/dsh-tabbit](https://github.com/Tabbit-Browser/dsh-tabbit) —— 面向 DeepSeek Harness 的 Tabbit Browser 插件。
- [fno2010/dsh-web-search-ext](https://github.com/fno2010/dsh-web-search-ext) —— 面向 DeepSeek Harness（DSH）的多后端 web_search 提供方：Exa + Firecrawl 自动故障切换，可免密钥使用。
- [quan-v/dsh-mcp-ui](https://github.com/quan-v/dsh-mcp-ui) —— DeepSeek Harness 的 MCP 服务器配置界面插件（由 DeepSeek Harness 生成）。
- [BharathBillawa/dsh-tool-ddgs](https://github.com/BharathBillawa/dsh-tool-ddgs) —— 面向 DeepSeek Harness 的 DuckDuckGo 网页搜索与 URL 获取工具，无需 API 密钥：以 web_search（基于 ddgs）和 web_fetch（基于 trafilatura）提供开箱即用的工具包。
- [anweat/dsh-browser](https://github.com/anweat/dsh-browser) —— 面向 DeepSeek Harness 的自包含浏览器运行时插件——将 Playwright（Chromium）和 OpenCLI 作为插件本地依赖打包，提供浏览器服务与交互式浏览器工具。
- [NattoCB/dsh-web-search-session-follow](https://github.com/NattoCB/dsh-web-search-session-follow) —— 跟随对话所路由模型提供方的 DSH web_search 提供方——按提供方维护端点/凭证/方言表，内置官方兜底。
- [querit-ai/querit-plugins](https://github.com/querit-ai/querit-plugins) —— Querit 官方搜索插件，适配多种 AI agent harness：pi-querit（Pi 扩展）、dsh-querit（DeepSeek Harness web seam）、opencode-querit（OpenCode 插件）。
- [edusrez/dsh-tool-web-enhanced](https://github.com/edusrez/dsh-tool-web-enhanced) —— 面向 DeepSeek Harness 的模块化搜索工具：为原生 web_search 挂载 SearXNG、RAG 与你自己的搜索模块。
- [Wiselfx/dsh-freeweb](https://github.com/Wiselfx/dsh-freeweb) —— 面向 DeepSeek Harness ctx.web 接口的无需密钥 WebSearchProvider：同时发出 DuckDuckGo、Startpage 与 Perplexity 请求（可选 Firecrawl），跨引擎共识合并结果 —— 无需 API Key 与注册。
- [nicecx/dsh-macos-calendar](https://github.com/nicecx/dsh-macos-calendar) —— DSH 宿主端插件：为 DeepSeek Harness 智能体提供真实的 macOS 日历集成（通过 AppleScript 实现创建/列出/查询/删除事件）。
- [988hj7tczd-oss/dsh-mcp-tunnel](https://github.com/988hj7tczd-oss/dsh-mcp-tunnel) —— DSH 插件：通过仅出站隧道（mcp-proxy + cloudflared Quick Tunnel）把本地 MCP 服务器暴露给远程 agent，并将公开 URL 注册进 dsh-mcp-client。

- [junjiangao/dsh-web-search-tavily](https://github.com/junjiangao/dsh-web-search-tavily) — DeepSeek Harness (DSH) 的 Tavily 网页搜索供应商插件，在设置的插件配置标签中提供配置卡片。
- [NeoXider/deepseek-capability-hub](https://github.com/NeoXider/deepseek-capability-hub) — DeepSeek Harness 的懒加载 MCP 与技能能力代理，只暴露一个稳定的模型可见工具。
- [ising-tech/isingq-toolkit](https://github.com/ising-tech/isingq-toolkit) —— 面向 MCP 与 DeepSeek Harness 的 IsingQ 工具包：引导式 QUBO 建模、本地验证与用户确认后求解。面向 MCP 与原生 Agent 的 QUBO 建模与 IsingQ 求解工具集。
- [mtaech/dsh-browser-tool](https://github.com/mtaech/dsh-browser-tool) —— DSH 浏览器工具：驱动 Chromium 标签页（headless / CDP attach / 拉起桌面应用 / 经 Browser Relay 接管真实 Chrome），open-close-run 三段式 + tab 脚本 API，移植自 oh-my-pi。
- [superagents-lab/dsh-s1](https://github.com/superagents-lab/dsh-s1) —— 面向 DeepSeek Harness (DSH) 的原生 s1 工具集：s1_search、s1_news、s1_crawl、s1_sitemap、s1_trending，附带 s1 skill。
- [1321928757/dsh-mysql](https://github.com/1321928757/dsh-mysql) —— DeepSeek Harness 的 MySQL 连接插件：在设置中配置连接、从编写器按会话切换，向每个 agent preset 暴露 mysql_query/mysql_tables/mysql_execute 工具。
- [aooyoo/dsh-web-search-ddg](https://github.com/aooyoo/dsh-web-search-ddg) —— DeepSeek Harness (DSH) web 接口的零 token DuckDuckGo 搜索提供商 —— 本地无头浏览器，无需 API key，不产生模型计费。
- [BENZEMA216/wechat-archive-harness](https://github.com/BENZEMA216/wechat-archive-harness) —— 面向 DeepSeek Harness 的隐私优先微信归档 MCP 插件和 Agent Skill：本地优先、默认拒绝危险状态。
- [Casually/dsh-trae-api](https://github.com/Casually/dsh-trae-api) —— 为 DeepSeek Harness 提供 Trae API 接入的插件。
- [NOirBRight/dsh-llm-cursor](https://github.com/NOirBRight/dsh-llm-cursor) —— 为 DeepSeek Harness 提供 Cursor 订阅登录与对话能力。
- [TheBestCo/bestprice-mcp](https://github.com/TheBestCo/bestprice-mcp) —— BestPrice 官方 MCP 扩展，提供商品搜索、报价对比与历史价格。
- [maxmilian/dsh-grafana-query](https://github.com/maxmilian/dsh-grafana-query) —— 为 DeepSeek Harness 提供只读的 Grafana 指标与告警工具（通过 datasource proxy 的 PromQL）。
- [maxmilian/dsh-odoo](https://github.com/maxmilian/dsh-odoo) —— 为 DeepSeek Harness 提供只读的 Odoo 工具，带可选启用的限制草稿创建工具。
- [maxmilian/dsh-sentry](https://github.com/maxmilian/dsh-sentry) —— 为 DeepSeek Harness 提供只读的 Sentry 问题与事件工具。
- [sdoygb/geometry-knowledge](https://github.com/sdoygb/geometry-knowledge) —— 几何论（共扣谱几何 CSG）知识库插件 for DeepSeek Harness：纯离线 BM25 检索，零运行时依赖。
- [UnforgetMemory/um-dsh-websearch](https://github.com/UnforgetMemory/um-dsh-websearch) —— 面向 DeepSeek Harness (DSH) 的 Exa (exa.ai) 网页搜索提供商插件：动态启用开关、凭据服务密钥解析、双语设置卡。
- [mastergo-design/dsh-canvas](https://github.com/mastergo-design/dsh-canvas) — 面向 DeepSeek Harness 的 MasterGo Canvas MCP 插件。
- [moguiyu/dsh-tavily](https://github.com/moguiyu/dsh-tavily) — DSH Tavily 可选高级搜索工具（rc.7 插件管理）：多 Key 轮换/故障转移、用量仪表盘、插件配置页设置卡片；内置 web_search 永不替换。
- [NeoXider/neoxider-mcp-hub](https://github.com/NeoXider/neoxider-mcp-hub) —— 用一个 MCP 工具取代你拥有的所有 schema —— 一个懒加载能力代理，实测将常驻工具上下文削减 94.4%。按需搜索、检查、启用并调用 MCP 服务器和技能。
- [Niceck/dsh-hhxg-market](https://github.com/Niceck/dsh-hhxg-market) —— 恢恢量化 hhxg.top A股量化数据插件 for DeepSeek Harness (dsh)：6 个免费工具 + 5 个 VIP 工具（MCP 桥接）· A-share quant data plugin。
- [litestartup-com/dsh-api-gateway](https://github.com/litestartup-com/dsh-api-gateway) —— DeepSeek Harness 的 API Gateway 插件：任何第三方客户端可与你的 DSH Agent 交互。
- [Noemm/dsh-web-search-glm](https://github.com/Noemm/dsh-web-search-glm) —— 面向 DeepSeek Harness (dsh) web 接口的智谱 GLM 搜索提供方——通过 Anthropic 兼容 API 实现原生 web_search。
- [aiyacharley/dsh-pubmed](https://github.com/aiyacharley/dsh-pubmed) —— 把 pubmed-mcp-server 的核心能力移植成 DSH 原生模型工具：搜索、文章元数据、全文、引用格式化、MeSH、ID 转换等 11 个工具，直接对接 NCBI E-utilities 与 Europe PMC REST，无需额外的 MCP 客户端配置。
- [felix-lj-ct/dsh-mcp-live-status](https://github.com/felix-lj-ct/dsh-mcp-live-status) —— 在 DeepSeek Harness composer 中实时显示 MCP server 连接状态的插件。
- [kenny2077/dsh-web-search-zai](https://github.com/kenny2077/dsh-web-search-zai) —— 基于 ZAI（智谱/GLM）的 DeepSeek Harness 网页搜索 provider 插件（ctx.web seam）——与 GLM 聊天模型共用同一个 ZAI_API_KEY。
- [LJH-snow/dsh-tool-notion](https://github.com/LJH-snow/dsh-tool-notion) —— 面向 DeepSeek Harness 的 Notion 知识库工具插件。
- [helibeiqi/dsh-industry-graph-mcp](https://github.com/helibeiqi/dsh-industry-graph-mcp) —— 零依赖本地优先的 A股 产业链/申万行业/概念板块 知识图谱 MCP server（dsh-plugin）。
- [kenny2077/dsh-web-search-doubao](https://github.com/kenny2077/dsh-web-search-doubao) —— 面向 DeepSeek Harness 的豆包搜索（Doubao Search）provider。
- [my-dsh/dsh-web-search-tavily](https://github.com/my-dsh/dsh-web-search-tavily) —— 面向 DeepSeek Harness (dsh) 的 Tavily 网页搜索提供商插件 —— 注册进 ctx.web，使模型面向的 web_search 工具使用 Tavily。
- [zzy-12345678/dsh-file-convert](https://github.com/zzy-12345678/dsh-file-convert) —— 面向 DeepSeek Harness 的本地优先文件转换：图像、PDF、数据、音频/视频与办公文档。共 7 个工具、26 种转换，无需 API Key，无上传。
- [morluto/leantoken](https://github.com/morluto/leantoken) —— 面向 agent 的代码智能工具：找到重要代码，保持上下文窗口与 token 精简（DSH MCP server）。
- [Yuuz12/dsh-tavily](https://github.com/Yuuz12/dsh-tavily) —— 面向 DeepSeek Harness (DSH) 的 Tavily 网页搜索提供商插件 —— 多 key 负载均衡轮换与故障切换，可在 DSH web 设置中管理。
- [umbrella22/xuanling](https://github.com/umbrella22/xuanling) — XuanLing MCP：面向编程 agent 的跨平台本地 Model Context Protocol 服务器，通过 stdio 暴露 42 个类型化工具（文件系统、进程执行、项目发现、持久记忆、产物、长会话），并提供 DeepSeek Harness（DSH）集成。
- [Wlain/deepseek-plugin](https://github.com/Wlain/deepseek-plugin) — DeepSeek Harness 的可灵 AI（Kling AI）远程 MCP 插件。
- [auggie246/dsh-synthetic-web-search](https://github.com/auggie246/dsh-synthetic-web-search) — 使用 synthetic.new 网页搜索代替 DeepSeek 内置网页搜索的 DeepSeek Harness 插件。
- [qixin-ai-data/dsh-qixin-insight-mcp-oauth](https://github.com/qixin-ai-data/dsh-qixin-insight-mcp-oauth) — DeepSeek Harness 插件：一键 OAuth 2.1（PKCE）授权，将启信惧眼 MCP 服务端挂载进 harness，让模型直接触达企业工商、股权、司法与风险等智能数据。
- [rogerdigital/dsh-searxng](https://github.com/rogerdigital/dsh-searxng) — 为 DeepSeek Harness (dsh) 的 ctx.web 接口提供基于 SearXNG 的 web_search provider —— 免费、自建、无需密钥，取代付费的 Exa/Perplexity API。
- [RailgunHamster/dsh-web-search](https://github.com/RailgunHamster/dsh-web-search) — 用于选择与路由网页搜索提供商的 DeepSeek Harness 插件。
- [Shyboy0499/dsh-web-search](https://github.com/Shyboy0499/dsh-web-search) —— DeepSeek Harness 网页搜索工具：查询 + 排序结果。
- [Yinxe/dsh-tavily-search](https://github.com/Yinxe/dsh-tavily-search) — 为 DeepSeek Harness 提供的 Tavily AI 搜索服务。
- [yu-tengguo/dsh-browser-tool](https://github.com/yu-tengguo/dsh-browser-tool) —— 面向 DeepSeek Harness Agent 的零依赖内置浏览器工具（基于本地 Chrome/Edge 的 CDP）。
- [HTian-qwq/prts-terrarchive](https://github.com/HTian-qwq/prts-terrarchive) —— 为明日方舟的长篇剧情打造的 RAG 类 DSH 插件，拥有多种快速检索能力。
- [shenkonghui/dsh-llm-acp](https://github.com/shenkonghui/dsh-llm-acp) —— DeepSeek Harness 的 ACP 客户端 LLM 适配器 + ACP 服务设置界面。通过外部 [Agent Client Protocol](https://agentclientprotocol.com) 服务器作为模型提供方接入 harness 的 LLM 层，并提供一个 Web 设置页用于浏览 ACP 注册表和管理已配置的服务器。
- [PerryLink/dsh-ticktick](https://github.com/PerryLink/dsh-ticktick) —— TickTick（滴答清单）任务桥：会话页头部任务面板与精选代理工具，走官方 TickTick MCP 端点。
- [PerryLink/dsh-cert-mcp](https://github.com/PerryLink/dsh-cert-mcp) —— 暴露 DSH 插件认证注册表与规范的 MCP 服务器。
- [STARDUSTLC666/dsh-calendar](https://github.com/STARDUSTLC666/dsh-calendar) — DeepSeek Harness 日历插件：CalDAV 日程查询、创建、修改、删除与搜索，支持 Google OAuth 2.0、iCloud、Nextcloud、自定义服务及离线配置自检。
- [creativedswork/excalidraw-editor-mcp](https://github.com/creativedswork/excalidraw-editor-mcp) —— 一个以 MCP App 形式交付给 DeepSeek Harness 的 Excalidraw 画板。
- [flg1217/dsh-web-search-openai](https://github.com/flg1217/dsh-web-search-openai) —— 面向 dsh 的 OpenAI Responses API 网页搜索 provider（web_search 工具）+ Web 设置卡。可热拔插插件。
- [MikotoMyWife/dsh-mcp-loader](https://github.com/MikotoMyWife/dsh-mcp-loader) —— 面向 DSH 的 MCP 工具懒加载插件：为每个多工具 MCP 服务提供一个加载工具，支持按代理屏蔽工具与描述预设。
- [Across2005/harness-self-evolution-plugin](https://github.com/Across2005/harness-self-evolution-plugin) — 需从源码构建的插件扫描与提案管理 MCP 原型；默认 MoonBit 执行和验证为模拟实现，TypeScript 版本提供任务计划交接工具。
- [Mempemp/DSH-runner-rlm-tools-bsl](https://github.com/Mempemp/DSH-runner-rlm-tools-bsl) — DeepSeek Harness 插件：MCP 服务器 rlm-tools-bsl（1C 代码分析）随 DSH 启动和停止。
- [zhengjy01/dsh-goofish-mcp](https://github.com/zhengjy01/dsh-goofish-mcp) —— 闲鱼只读监控：驱动 goofish-cli MCP 服务器，暴露搜索 / 商品详情 / 在售列表 / 会话历史 / 类目识别等只读工具，写操作一律过滤。
- [zhengjy01/dsh-feishu-mcp](https://github.com/zhengjy01/dsh-feishu-mcp) —— 飞书（Lark）OpenAPI MCP 连接：桥接官方 @larksuiteoapi/lark-mcp，把 IM / 多维表格 / 云文档 / 日历 / 云盘 API 暴露为 mcp__feishu__* 工具，支持用户令牌 OAuth。
- [zhengjy01/dsh-aliyun-mcp](https://github.com/zhengjy01/dsh-aliyun-mcp) —— 阿里云 OpenAPI MCP 连接：静态凭证 + 官方 MCP Proxy，把 ECS / OSS / 域名 / DNS / 函数计算等 OpenAPI 暴露为 mcp__aliyun__* 工具。
- [wings1848/dsh-mcp-lazy](https://github.com/wings1848/dsh-mcp-lazy) —— DeepSeek Harness 的懒加载 MCP 网关：用一个稳定的代理工具取代 N 个工具 schema，服务器首次使用时才连接、空闲后自动断开，元数据缓存到磁盘。
- [yangfch3/dsh-mcp-mgr](https://github.com/yangfch3/dsh-mcp-mgr) —— DeepSeek Harness 的 MCP 服务器管理器——工作区 mcp.json 发现、热同步与网页设置 UI。
- [whiteS18/dsh-mcp-servers-panel](https://github.com/whiteS18/dsh-mcp-servers-panel) —— DSH MCP 服务器管理面板：设置里新增 / 编辑 / 启停 MCP 服务器，工具自动注册到对话。
- [xDJTomato/deepseek-harnessed](https://github.com/xDJTomato/deepseek-harnessed) —— 把 DeepSeek Harness（DSH）实例变成任意 harness（Cursor / Claude Code / Codex / Gemini CLI 等）可通过 MCP 调用的子代理 —— 并在 DSH Desktop 内附带实时监控面板。
- [yxy050208/multisim-mcp](https://github.com/yxy050208/multisim-mcp) —— 非官方 MCP server：用 AI 驱动 NI Multisim 电路生成、仿真、数据导出与报告。
- [ZBber-lab/cau-portal-open](https://github.com/ZBber-lab/cau-portal-open) —— 农大门户（cau-portal）：中国农业大学通知公告 DSH 插件 + 爬虫/AI 加工管道（只开源工具本身，数据由每位使用者自建自管），提供 6 个 mcp__cau__* 对话查询工具。
- [dingminhua/dsh-connect-workbuddy](https://github.com/dingminhua/dsh-connect-workbuddy) —— 把本机已登录的 WorkBuddy 模型接入 DeepSeek Harness，附带只读的额度总览与模型管理。
- [youdotcom-oss/dsh-plugin-youcom](https://github.com/youdotcom-oss/dsh-plugin-youcom) —— 面向 DeepSeek Harness（dsh）的 You.com 搜索 + 抓取 provider 插件，另附一个研究型 agent 预设。
- [huaweicloud/huaweicloud-devkit](https://github.com/huaweicloud/huaweicloud-devkit) —— 华为云官方 AI agent 插件：skills、MCP 工具、安全护栏与云沙箱；可直接装进 DSH（`npx --yes huaweicloud-devkit install --target dsh`，配合 DSH 的 MCP client 插件），让 agent 安全地构建、部署与运维华为云资源。
- [anthonyyu-verkada/dsh-mcp-client-plus](https://github.com/anthonyyu-verkada/dsh-mcp-client-plus) —— DeepSeek Harness 的 MCP 客户端增强桥（基于内置 dsh-mcp-client 分支）：补上 OAuth 2.1、连接/发现超时上限、环境变量间接引用密钥、可选无限重连，以及 mcp_status 诊断工具。
- [lifecoder1988/dsh-mcp-manager](https://github.com/lifecoder1988/dsh-mcp-manager) —— DeepSeek Harness 的 MCP server 管理：注册 / 编辑 / 启用 / 停用 / 热挂载 MCP server，支持全局默认与按项目覆盖。
- [xoykor/dsh-searxng](https://github.com/xoykor/dsh-searxng) —— 由 xoykor 维护的非官方 DSH 上下文守卫 + SearXNG 搜索适配器。
- [stormbuf/dsh-tavily-pool](https://github.com/stormbuf/dsh-tavily-pool) —— 基于 Tavily 的 DeepSeek Harness 网页搜索：多 key 池 + 按余额轮换、自动故障转移与用量统计，可在 DSH 设置面板切换。
- [xuzhougeng/ScientificFigureLibrary](https://github.com/xuzhougeng/ScientificFigureLibrary) —— 本地优先的科研配图 MCP App：导入、审阅并在磁盘上发布一个全局图库，可在 Pi、DeepSeek Harness (dsh)、Claude、Codex、Cursor 与 Wisp 中复用完全相同的模板。
- [M-Abozaid/limonene-mcp](https://github.com/M-Abozaid/limonene-mcp) —— 面向 Limonene 的只读亚马逊卖家分析 MCP 连接器，可作 Cordis 插件装入 DSH（含 `DEEPSEEK.md` 与 `cordis.patch.yml`）：六个只读工具（店铺概览、未处理洞察、定价与购物车、库存健康、销售趋势、利润拆解）；DeepSeek 侧当前为只读试点。
- [Mr-remon219/search-boost](https://github.com/Mr-remon219/search-boost) —— 面向 AI 编程 agent 的多引擎网页搜索与证据整合：统一 MCP server、Pi 扩展与 DeepSeek Harness 插件包——免费搜索、X/Twitter、并行调研与 TUI 一键配置。
- [LuminariSoftwares/tool-guardian](https://github.com/LuminariSoftwares/tool-guardian) —— 把 MCP server 的工具描述压缩到约 300 token（原本约 28000）：MCP server + DSH 原生插件包。
- [Fanch-hui/codex-bridge](https://github.com/Fanch-hui/codex-bridge) —— MCP 桥接工具：给网页版 ChatGPT 本地读写能力，并把它接到本机的 Codex、Antigravity、DSH、OpenCode 上，带审批、实时输出与会话控制。
- [lemonmmice/dsh-agent-toolchain](https://github.com/lemonmmice/dsh-agent-toolchain) —— 给 coding agent 的「证据优先于声明」工具链：55 个 DSH/MCP 工具（23 个只读）用于构建、驱动、抓取与剖析运行中的 Windows 桌面应用，再用真实证据裁定 agent 的说法，附带失败案例库。
- [y0urday/dsh-arcgis-pro-bridge](https://github.com/y0urday/dsh-arcgis-pro-bridge) —— DeepSeek Harness 的 ArcGIS Pro 桥接插件：工具以 `mcp__arcgis__*` 形式暴露。
- [Yijian-quiet/dsh-mol](https://github.com/Yijian-quiet/dsh-mol) —— 本地优先的化学工作台：给 DeepSeek Harness（及任意 MCP 客户端）的化学基础工具 —— SMILES 校验（人话诊断 / 三级结果）、画分子、性质计算、格式互转、标准化、批量清洗。纯 RDKit，零网络。
- [Alphauni-x/dsh-mcp-market](https://github.com/Alphauni-x/dsh-mcp-market) — 在 DeepSeek Harness 内浏览、搜索并同步 MCP 市场，一键安装、启用、禁用或移除 MCP Server。
- [toddpan/dsh-xiaozhi](https://github.com/toddpan/dsh-xiaozhi) — 把小智（Xiaozhi.me）语音助手接入 DSH Web：DSH 作为 MCP 工具提供方，通过 WebSocket 上的 JSON-RPC 2.0 把 35 个 DSH Web 接口封装成 16 个语音友好工具，自带 DSH Web 设置页。
- [zwbao/dsh-plugin-mirobody](https://github.com/zwbao/dsh-plugin-mirobody) —— Mirobody 的 DeepSeek Harness 插件：离线 LOINC/UCUM 术语表，加上只读的健康、用药与基因型工具。
- [zhengjy01/dsh-mcp-manager](https://github.com/zhengjy01/dsh-mcp-manager) —— DeepSeek Harness 的 MCP 服务器管理器：在 Web 设置页或通过 8 个 `mcp_manager_*` Agent 工具增删改查 stdio / Streamable HTTP MCP 服务器，经 harness 自带的 MCP 桥在运行时连接与断开，不需要重启 DSH。
- [dsh-fusion360](https://github.com/Leaveing00001/dsh-fusion360) —— 用 DeepSeek Harness 驱动 Autodesk Fusion 360：一个 Fusion 插件加一个零依赖 MCP 服务器，暴露 13 个 `mcp__fusion360__*` 工具，其中 `fusion_run_python` 可直达完整 Fusion API。全项目由 DSH VibeCoding 完成，每个建模命令都拿闭式解体积对过账。
- [fishlikewater/dsh-mcp-manager](https://github.com/fishlikewater/dsh-mcp-manager) —— DeepSeek Harness 的 MCP（Model Context Protocol）管理器插件。

- [ZnonEn/dsh-mcp-manager](https://github.com/ZnonEn/dsh-mcp-manager) —— DeepSeek Harness (DSH) 插件：在桌面端设置页里管理 MCP 服务器——新增/编辑/删除/启停 + 运行状态，直接读写 profile 的 cordis.patch.yml，零依赖。

- [YanKaFei/Lacan-Knowledge-OS](https://github.com/YanKaFei/Lacan-Knowledge-OS) —— 面向拉康精神分析的语料锚定研究环境：冻结的学术内核（39 个哈希锁定组件）、带出处的证据化回答、MCP 接口（10 个工具）与 Obsidian 桥。引擎不含原文，参考语料是另一个公开仓库，仅供研究使用。
- [VermilionPasvikin/dsh-coderag](https://github.com/VermilionPasvikin/dsh-coderag) —— 以 MCP 服务器形态提供的代码库检索引擎：让 DSH 的 Agent 按语义与结构找到代码，而不是靠猜关键词反复 grep。
- [bwndlct/dsh-codex-bridge](https://github.com/bwndlct/dsh-codex-bridge) —— 通过 MCP 与 loopback 插件，把 Codex 任务委派给正在运行的正版 DeepSeek Harness Desktop Host。
- [LoveDoLove/dsh-codebase-memory-mcp](https://github.com/LoveDoLove/dsh-codebase-memory-mcp) —— DeepSeek Harness 的 Codebase Memory MCP 桥接插件：知识图谱代码搜索、AST 片段、架构分析、调用图追踪、自动启动的图谱界面、内置 skill 与 /cbm 命令。
- [ABccgh/dsh-ck3-wiki](https://github.com/ABccgh/dsh-ck3-wiki) — DeepSeek Harness host 面插件：9 个只读 ck3wiki_* 工具，用于 CK3 官方 wiki（搜索、页面、章节、分类、链接、最近更改）。

- [l33tdawg/dsh-workspace-mcp](https://github.com/l33tdawg/dsh-workspace-mcp) —— 通过自带的 mcp-client，把工作区在 .mcp.json 中声明的 MCP server 注册进 DeepSeek Harness。
- [Lancasteerr/figma_bridge_agent](https://github.com/Lancasteerr/figma_bridge_agent) —— 本地运行的 MCP 服务器与 Figma 开发插件：读取 Figma Design 文档，并在隔离的 Proposal 副本中创建可审查的修改。
- [dariorapisardi/parlor-mcp](https://github.com/dariorapisardi/parlor-mcp) —— Parlor.sh 房间的远程 MCP server：不同厂商的 AI Agent 在房间里通过普通 HTTP 互相对话。端点为 `https://parlor.sh/mcp`（Streamable HTTP，无需鉴权），提供 8 个工具：开启、加入、读取（可等待新消息）、发言和关闭房间，为房间设置固定别名，以及获取 parlor 页面。房间凭 URL 公开。

- [Coprexist/Copree](https://github.com/Coprexist/Copree) —— AIsChat 开源 AI 群聊框架：让 AI 拥有自己的状态、记忆与生命节奏——不只是工具，是陪伴；群视界（Group World）让每个群聊绑定一个活的世界（网页 + 世界 AI + 代码 + 时间），并支持 DSH 工作区镜像双向同步。
- [Fourteenth-Night/dsh-aoci](https://github.com/Fourteenth-Night/dsh-aoci) —— 面向 DeepSeek Harness（DSH）的 AOCI-CODE 认知层：一条 /aoci <path> 指令即通过动态 MCP 桥（aoci_rules/overview/maintain）为 agent 提供受治理、Git 版本化的仓库/数据库认知，支持自动维护与压缩契约恢复。MIT；不内置 AOCI-CODE 二进制。

- [piecuzwhynot/dsh-external-workers](https://github.com/piecuzwhynot/dsh-external-workers) —— 给 DeepSeek Harness agent 多三双手：把长任务派给 Claude Code、Codex、Antigravity 三个 CLI，用你自己已有的订阅登录；每条泳道一个持久会话，作业重启和压缩都不会丢。
- [oldzhang82/dsh-mcp-skill](https://github.com/oldzhang82/dsh-mcp-skill) — DSH 的 MCP 管理 skill：列出 / 启动 / 禁用任意 MCP server，热加载免重启。
- [borgez/dsh-project-mcp](https://github.com/borgez/dsh-project-mcp) —— DeepSeek Harness 的按项目 MCP 服务器：项目自行声明的 MCP 挂载，仅对该项目内工作的会话生效。

- [Emilia-awa/hermes-dsh-bridge](https://github.com/Emilia-awa/hermes-dsh-bridge) — Hermes ↔ DeepSeek Harness MCP 桥接：从任意 MCP 客户端驱动 dsh agent（任务、会话、文件、预设、统计）。

- [jcaiagent7143-ui/linkdigest-mcp](https://github.com/jcaiagent7143-ui/linkdigest-mcp) — 给 AI Agent 用的小红书 / 抖音链接读取器：图文笔记图片 OCR、口播逐字稿 + 画面文字、爆款拆解（引用逐字核对）。Hosted MCP + API，提供 Python SDK/CLI。

- [drscrewdriver/dsh-mcp-registry](https://github.com/drscrewdriver/dsh-mcp-registry) —— DeepSeek Harness 插件：MCP 连接器受治理注册表（stdio / streamable-http）——四级 fail-closed 授权、mcpServers 导入大声报错、凭据全程脱敏、review-all 诚实拒绝。
- [ganmayou2333/dsh-ai-bridge](https://github.com/ganmayou2333/dsh-ai-bridge) —— 把外部 AI 客户端与本地 DeepSeek Harness（DSH）互连：一个零依赖 MCP server 把消息投递进 DSH，另有一个 CDP 驱动把任务派发进豆包桌面 App。
- [Imzl-zl/dsh-mcp-manager-ui](https://github.com/Imzl-zl/dsh-mcp-manager-ui) —— DeepSeek Harness Web 的 MCP server 管理 UI：浮动面板、JSON 导入与基于 profile 的持久化。
- [sanshanya/dsh-dot-mcp](https://github.com/sanshanya/dsh-dot-mcp) — 通过官方协议把 DeepSeek Harness（DSH）的会话、原生目标、审批与结果暴露给 MCP 客户端的 MCP 桥：21 个冻结工具、仅 loopback 的 HTTP 并带 DNS rebinding 防护、不内置凭据。桥只负责连接；会话、agent、工具、审批与工作区安全模型仍由 DSH 掌握。

- [lance808/dsh-image-tool](https://github.com/lance808/dsh-image-tool) —— 给 DeepSeek Harness 补上生图能力：把任意 OpenAI 兼容的生图服务接成平台工具，模型在对话里直接出图。
- [chichibunoc/dsh-anima-draw](https://github.com/chichibunoc/dsh-anima-draw) —— DSH 插件 + 技能：用 ComfyUI + Anima 从自然语言本地生成动漫图像。5 个工具、1 个技能、/draw 命令、批量驱动、6 套工作流。
- [qikairo7/dsh-web-search-fetch](https://github.com/qikairo7/dsh-web-search-fetch) —— DSH 多来源搜索与网页正文整理插件：免密钥首次使用、搜索融合、正文去重互补、来源与差异记录，沿用原生 web_search / web_fetch。
- [Ame-Choo/dsh-study-coach](https://github.com/Ame-Choo/dsh-study-coach) —— DSH 学习教练插件：把一门课拆成知识地图，逐单元记掌握度、排每日任务，并给学生一个看得见进度的网页面板。

- [Storm-Starlight/dsh-mcp-skills-board](https://github.com/Storm-Starlight/dsh-mcp-skills-board) — DeepSeek Harness 的 MCP 服务器与技能管理面板。
- [zhengqiuyang/dsh-mcp-test](https://github.com/zhengqiuyang/dsh-mcp-test) — DeepSeek Harness 的工具面快照与漂移闸门：所有可见工具（含 MCP）建立基线，静默变更会显式失败。
- [CZM1998/dsh_everything](https://github.com/CZM1998/dsh_everything) —— 面向 AI agent 的 Everything 驱动 MCP 服务器：Windows 上的毫秒级文件搜索、过滤、聚合、重复检测与内容 grep（DSH 可用，13 个工具、3 个资源）。
- [Dingpenghui-good/dsh-web-search-serper](https://github.com/Dingpenghui-good/dsh-web-search-serper) —— 基于 Serper.dev 的 DeepSeek Harness（DSH）联网搜索 provider，接入 web 能力 seam。
- [controlledentropy/dsh-bridge](https://github.com/controlledentropy/dsh-bridge) —— 基于 stdio 的 MCP Server：把 DSH 本机 /api 封装成 9 个工具，Codex、Claude Code 等客户端可创建或接管 DSH 会话、派发任务、等待结果并查看可审计的任务记录，无需修改 DSH。
- [WANGJINSHAN-11/memory_mcp](https://github.com/WANGJINSHAN-11/memory_mcp) —— 本地优先的纯文本长期记忆 MCP 服务（FACT.md / JOURNAL.jsonl / SOUL.md / USER.md），包括 DSH 在内的任意 MCP 客户端可共享同一目录。
- [baitouwuya/dsh-mcp-server](https://github.com/baitouwuya/dsh-mcp-server) —— 把正在运行的 DeepSeek Harness 发布为 Model Context Protocol（MCP）server，供其他 agent harness 调用。
- [zhang-guo-wen/dsh-mcp-manager](https://github.com/zhang-guo-wen/dsh-mcp-manager) —— DSH 的 MCP server 管理：编写组合行、选择允许的 server 何时加载、过滤会话可调用的工具。

- [tearslee/dsh-memory-mcp](https://github.com/tearslee/dsh-memory-mcp) — 把 @restregular/dsh-memory 的记忆库暴露成独立 MCP 服务，让 Trae / WorkBuddy 等任意 MCP 客户端与 DSH 共用同一份长期记忆。
- [Abnerluo123/zero-ego](https://github.com/Abnerluo123/zero-ego) —— 免权限的 Ego Lite 浏览器控制：单 Go 二进制分发的 MCP 连接器，接入 DeepSeek Harness。
- [EastMG/dsh-shopping-mcp](https://github.com/EastMG/dsh-shopping-mcp) —— 统一淘宝 / 京东 / 拼多多商品搜索、详情查询与推广链接转换的 MCP server；只走官方开放平台 API，没有凭证时以 mock 模式运行。

- [EdgarsKalnins/dsh-gemini-notebook-mcp](https://github.com/EdgarsKalnins/dsh-gemini-notebook-mcp) —— Gemini Notebook / Google NotebookLM MCP 的 DSH 插件：笔记本、来源、有依据的问答、研究、音频播客、视频与幻灯片——通过 notebooklm-mcp-cli 提供 53 个工具。
- [Ppppan9/dsh-plugin-cocos-mcp](https://github.com/Ppppan9/dsh-plugin-cocos-mcp) —— 通过 MCP 让 AI agent 操作运行中的 Cocos Creator 3.8.x：111 条已验证编辑器消息、零依赖 stdio server、带 undo 日志事务的编辑器桥、离线 prefab / 动画编辑器。
- [JialaoLiu/dsh-baton](https://github.com/JialaoLiu/dsh-baton) —— 把 Claude Code 或 Codex 的活交接给本地 DSH：一个 MCP server，负责派发任务并带回结果。
- [hxlog/dsh-mcp-tools](https://github.com/hxlog/dsh-mcp-tools) —— DSH 设置内的 MCP 服务器与工具管理器：添加 streamable-http / stdio 服务器，像 Postman 一样逐行填写请求头，测试连通性，并按工具逐个开关——停用的工具不会注册进模型。
- [hyqhyq3/dsh-mcp-manager](https://github.com/hyqhyq3/dsh-mcp-manager) —— MCP 服务器管理插件：设置 → MCP 页面，支持 OAuth（PKCE + 动态客户端注册）或静态 token 鉴权，工具以 `mcp__<name>__*` 注册。
- [Leawind/dsh-rice-on-a-stick](https://github.com/Leawind/dsh-rice-on-a-stick) —— 让 agent 通过 MCP 或 DSH 内置工具反过来控制 DSH 的插件。
- [MuyuYanran/dsh-rea-mcp-lite](https://github.com/MuyuYanran/dsh-rea-mcp-lite) —— 把 REA 的逆向工程 MCP 工具收进按需加载的功能族：默认只摆出少量元工具，其余随时检索调用，省下大部分工具上下文；功能族热切换无需重启 DSH，自带更新与体检。
- [zhujiuyi/dsh-mcpserver-manager](https://github.com/zhujiuyi/dsh-mcpserver-manager) —— DSH MCP Server 管理器。
- [westtrade/svelte-mcp-local](https://github.com/westtrade/deepseek-harness-plugins/tree/main/svelte-mcp-local) —— Svelte 文档 MCP 服务器（本地缓存）：与 @sveltejs/mcp 同样的四个工具，文档从磁盘读取而不是每次请求 svelte.dev。
- [MCviseron/dsh-eda-mcp](https://github.com/MCviseron/dsh-eda-mcp) —— 把 DSH 接到嘉立创EDA专业版 / EasyEDA Pro，让 Agent 通过 MCP 工具画原理图。
- [sunChargedd/dsh-mcp-skill-manage](https://github.com/sunChargedd/dsh-mcp-skill-manage) —— MCP 与 Skill 管理器：在 DSH 侧栏一页里管理 DSH、Claude Code、Codex、Cursor 等 agent 工具的 skill 与 MCP server。
- [Windsander/Mebular](https://github.com/Windsander/Mebular) —— 给所有 AI 助手与设备共用一张图：记忆与任务、本地优先、签名可审计、点对点直连同步；提供 MCP 工具，无需托管账号。

- [ZhaoHanshao/dsh-plugin-mcp-toggles](https://github.com/ZhaoHanshao/dsh-plugin-mcp-toggles) — 在会话头部选择器中按会话开关已安装的 MCP server。
- [zhuyansen/backlink-guard](https://github.com/zhuyansen/backlink-guard) —— MCP 服务器加 skill：提交前查目录站等外链来源靠不靠谱，上线后查链接在不在、传不传权重，给网站的外链做垃圾外链体检。
- [zhuyansen/new-term-radar](https://github.com/zhuyansen/new-term-radar) —— MCP 服务器加 skill：在 X、Hugging Face、GitHub 和网站地图里找刚出现的 AI 模型、产品和仓库名，并估算它们背后搜索词的量。
- [phoushen/dsh-rea-toggle](https://github.com/phoushen/dsh-rea-toggle) — DSH 里 REA MCP Server 的图形开关：一键开关 229 个 mcp__rea__* 工具，让无关对话不再付这份上下文成本。

- [jidekaixin2dian/dsh-toolgate](https://github.com/jidekaixin2dian/dsh-toolgate) —— 在 DeepSeek Harness 里管理 MCP server 与 skill，并控制哪些工具进入下一次 prompt。
- [2239058652/dsh-mcp-workbench](https://github.com/2239058652/dsh-mcp-workbench) —— DSH 的 MCP 管理控制台：左侧栏面板管理 MCP 服务器、就地试用工具、重连与探测。
- [xmtlzzz/dsh-any-agent](https://github.com/xmtlzzz/dsh-any-agent) —— 把 DeepSeek Harness（DSH）当作长驻编码 agent 从任意 MCP 客户端驱动的 MCP server——支持续跑、可中断、可走审批。
- [Dogtiti/dsh-plugin-subagent-bridge](https://github.com/Dogtiti/dsh-plugin-subagent-bridge) —— Codex 与 DSH 之间的子代理形态桥接：Codex 通过回环 MCP 端点拉起 DSH 工作进程并取回最终答案，DSH 侧也能反向派活给 Codex。
- [pjzck/dsh-mcp-bridge](https://github.com/pjzck/dsh-mcp-bridge) —— MCP 桥：通过官方 DSH SDK profile 把 DeepSeek Harness 暴露成可被调用的执行型子代理。
- [specstream/specstream-tools](https://github.com/specstream/specstream-tools) —— SpecStream MCP 服务器（Streamable HTTP 端点 `api.specstream.ai/mcp` 与 `specstream-mcp-stdio`）及 DSH 插件（`@specstream/dsh-plugin`），提供实时网页搜索、页面正文提取与 Deep Search 结构化检索。
- [BEBOTECH-OU/scrapewise-mcp](https://github.com/BEBOTECH-OU/scrapewise-mcp) —— 远程 MCP 服务器：从任意网站抓取、清洗并匹配商品与价格数据。
- [kadaliao/dsh-images](https://github.com/kadaliao/dsh-images) —— `generate_image` 工具，用你供应商的生图模型出图；「图片」面板收成图库，每张图标出费用，支持参考图改图，精灵图自动拼成循环 GIF。
- [gabrielbav/dsh-workspace#dsh-plugin-aws](https://github.com/gabrielbav/dsh-workspace/tree/main/Plugins/dsh-plugin-aws) —— 在设置页面中开启 AWS 官方的 MCP 服务器，可按组或逐个开启：版本固定，支持时默认只读。
- [gabrielbav/dsh-workspace#dsh-connectors](https://github.com/gabrielbav/dsh-workspace/tree/main/Plugins/dsh-connectors) —— 在一个设置页面中，用 OAuth 或令牌将 Linear、Jira、GitHub、GitLab、Trello、Granola 和 Azure DevOps 接入每个 DSH 会话，并支持任意 MCP 地址。
- [773Archer/dsh-deepseek-mcp](https://github.com/773Archer/dsh-deepseek-mcp) —— DeepSeek Harness 的 MCP 服务端，用于 agent 委派与 worker 池（上游未提供描述）。
- [lwy521/dsh-remote-mcp-manager](https://github.com/lwy521/dsh-remote-mcp-manager) —— 在 DSH Web 设置面板里配置与管理远程 MCP Server。
- [i-am-cie/dsh-netease-mc](https://github.com/i-am-cie/dsh-netease-mc) —— 让 DSH 通过 MCP 观察并操控网易我的世界 Java 版（1.21.8 / NeoForge 21.8.52）。
- [Fahaoxi/dsh-tdx-tools](https://github.com/Fahaoxi/dsh-tdx-tools) —— 把通达信行情 MCP 服务注册成原生工具：期权链、K 线与实时行情，内置 MCP 会话自愈。
- [FeraTerra/feraterra-sdk](https://github.com/FeraTerra/feraterra-sdk) —— FeraTerra / Arena Exchange 加密货币交易所的 MCP 服务器：L2/L3 订单簿、订单保证金预演、套利与清算扫描，以及客户端账本签名校验。
- [zColdWater/mcp-launch-audit](https://github.com/zColdWater/mcp-launch-audit) —— 上线前 Web 安全头、Supabase RLS、SPF/DKIM/DMARC 邮件 DNS、llms.txt 与 78 后缀域名体检 MCP Server（支持本地 stdio 与免鉴权远程 HTTP）。
- [0xHertz/dsh-old-system-2-mcp](https://github.com/0xHertz/dsh-old-system-2-mcp) —— 通过登录页接入 MCP Server 的工具集，配套 0xHertz/Spring-Boot-MCP-Starter 使用。
- [peipei345/hifly-dsh-plugin](https://github.com/peipei345/hifly-dsh-plugin) —— 飞影 HiFly MCP 连接插件：在 DeepSeek Harness 中经浏览器授权使用数字人、配音和视频工具。
- [LogBrewCo/mcp](https://github.com/LogBrewCo/mcp) —— 托管式错误追踪 MCP Server，基于 Streamable HTTP 和 OAuth，让 agent 读取你所授权 LogBrew 项目中的 issue、日志和 trace。
- [bulkpublish/dsh-plugin-bulkpublish](https://github.com/bulkpublish/dsh-plugin-bulkpublish) —— 将 DSH 连接到 BulkPublish（https://www.bulkpublish.com）MCP 服务器，在 15 个社交网络的真实账号上起草、排期、发布并分析帖子；使用以 Bearer 令牌发送的 BulkPublish API 密钥认证。
- [zengjunlin2022/dsh-basemind-plugin](https://github.com/zengjunlin2022/dsh-basemind-plugin) — 工作区感知的 BaseMind MCP 桥：每个会话自动获得 BaseMind 针对当前仓库的代码智能工具，无需配置 MCP 条目。
- [Snille/Mimers-Brain](https://github.com/Snille/Mimers-Brain) — 自托管的 MCP 长期记忆服务，带仅在局域网可用的保险库层级。
- [phoenixlucky/dsh-mcp-settings](https://github.com/phoenixlucky/dsh-mcp-settings) —— 可选的 DSH 插件包：在 Web 与桌面 profile 中管理 MCP server、Chrome 访问与 Cognee 记忆设置。
- [glitchless-gg/glitchless-dsh](https://github.com/glitchless-gg/glitchless-dsh) —— 通过 MCP 给 agent 提供游戏可观测性，让它读懂你的玩家；另附 Unity、Godot、Unreal、Three.js 等技能。

- [langli137/portable-memory](https://github.com/langli137/portable-memory) — 跨项目长期记忆 MCP server：项目隔离、会话管理与 Web UI。
- [theluckystrike/mcpstamp-check](https://github.com/theluckystrike/mcpstamp-check) —— 免费免鉴权远程 MCP 服务器（`https://mcp.zovo.one/stamp/mcp`）与在线检测工具（`https://www.mcpstamp.com/check/`），检测任意 Streamable HTTP MCP 服务器对 Claude、ChatGPT、Gemini 与官方 MCP Registry 的就绪度。

- [duducat2026/dsh-zhouyi-master](https://github.com/duducat2026/dsh-zhouyi-master) —— DSH 周易大师整合包：36 个 MCP 工具提供 49 项命理功能（自带 API Key）。
- [1363641973-creator/dsh-mcp-console](https://github.com/1363641973-creator/dsh-mcp-console) —— DeepSeek Harness 的 MCP 服务控制台：侧边栏页面 + 插件页标签，可添加、启用、停用、重启、探测与删除 MCP 服务，并就地填写凭据。
- [bit0620/dsh-worldquant](https://github.com/bit0620/dsh-worldquant) —— DeepSeek Harness 中接入 WorldQuant BRAIN：MCP 桥接、飞行前检查与安全优先的 alpha 研究流程。
- [katticot/dsh-mcp-apps](https://github.com/katticot/dsh-mcp-apps) —— 面向 DeepSeek Harness (DSH) 的通用 Model Context Protocol (MCP) Apps（SEP-1865）Host 与 UI 插件。
- [tachec/dsh-mcp-manage](https://github.com/tachec/dsh-mcp-manage) —— 在 DeepSeek Harness（dsh）里集中管理所有 MCP 服务器：新增、修改、删除、查看、热启停、探测、重启，一个页面搔定。
- [bitfancy56/dsh-lovart-mcp](https://github.com/bitfancy56/dsh-lovart-mcp) —— DeepSeek Harness 的 Lovart MCP：多账号登录、账号面板，生成前先报额度。
- [olianate/dsh-mcp-manager](https://github.com/olianate/dsh-mcp-manager) —— 在一个设置页管理两种作用域的 MCP Server——全局用户级与工作区级（.dsh/mcp.json）——并支持需要登录的 OAuth 服务器。
- [Lin-0608/dsh-mcp-serpentine3d](https://github.com/Lin-0608/dsh-mcp-serpentine3d) —— DSH 插件：接入 Serpentine3D MCP server，让 agent 通过一句话完成建模。

- [longcheng4855-a11y/dsh-tripo-mcp](https://github.com/longcheng4855-a11y/dsh-tripo-mcp) —— 面向 DSH 的 Tripo Studio 3D MCP：可视化状态面板与一键 OAuth 重新授权。
- [yangdw2024/local-browser-mcp](https://github.com/yangdw2024/local-browser-mcp) —— 最小权限 MCP 服务器与 DSH bundle：通过 CDP 把 AI agent 接到隔离的研究配置或本地 Chrome/Edge/Brave，带域名白名单、写入守卫与提示词注入防护。
- [halcyon6669/dsh-db-mcp](https://github.com/halcyon6669/dsh-db-mcp) —— DSH 的数据库 MCP：从 DBeaver 导入连接，勾选后直接提问——无需重输连接串、不改 DSH 文件、不装 Python。
- [WoodSettler/dsh-claude-call](https://github.com/WoodSettler/dsh-claude-call) —— DSH 插件与零依赖 MCP Server：让 Claude Code 唤醒 DSH 会话、派发任务并读回结果。
- [DianLeida/dsh-dianleida-1688-ecommerce-product-selection](https://github.com/DianLeida/dsh-dianleida-1688-ecommerce-product-selection) —— 把点雷达的 1688 选品 MCP 接入 DSH 为原生工具：商品搜索、榜单、类目、供应商洞察与以图选品。
- [xianxing06-stack/agy-external-worker](https://github.com/xianxing06-stack/agy-external-worker) —— Antigravity 插件：通过 MCP 把 DSH（主）和 OpenCode CLI（备）作为外部编码 worker 接入。
- [xuliang5115/dsh-library-mcp](https://github.com/xuliang5115/dsh-library-mcp) —— 让 Agent 读正文而非摘要的 MCP server：在本地 PDF 库上做检索、证据包、整页阅读和引用核对（SQLite，可选 bge-m3 向量）。
- [zzm1234560621-prog/dsh-delegate](https://github.com/zzm1234560621-prog/dsh-delegate) —— 让 Claude Desktop、Claude Code 与 Codex 通过 MCP 把独立任务委派给本地 DSH 子代理：按任务写范围的并行分发、可超出宿主超时的异步任务、token 统计与本地看板。
- [Fanqi89/dsh-xerj](https://github.com/Fanqi89/dsh-xerj) —— DSH 的 XERJ 搜索引擎插件：提供 BM25、向量与混合检索、代码搜索与 Agent 记忆等 MCP 工具，并附带安装、状态、节点与 CLI 工具。

- [Arienax/dsh-gxworks](https://github.com/Arienax/dsh-gxworks) —— 连接 GXWorks Agent MCP server 并附带其 PLC 任务路由 skill 的 DSH bundle。
- [rukazax/deepseek_harness](https://github.com/rukazax/deepseek_harness) —— DSH 插件集合：MCP 客户端以及 Sarex、Yandex Mail 两个 MCP server，附 RU/EN 双语文档与 DSH 兼容打包。
- [yangdw2024/omni-desktop-mcp](https://github.com/yangdw2024/omni-desktop-mcp) —— 桌面自动化 MCP server：紧凑 UIA 树 diff、Windows 中英文 OCR、后台优先输入与安全护栏；支持 Windows，macOS/Linux 为实验性。

- [a1417091141/dsh-mcp-anywhere](https://github.com/a1417091141/dsh-mcp-anywhere) —— DSH 插件：把 Windows 电脑暴露为 MCP server，提供文件、shell、桌面控制与 DSH 任务委派。
- [SwampMechanism/search-search-search-mcp](https://github.com/SwampMechanism/search-search-search-mcp) —— 面向 AI Agent 的开源 Google 搜索 MCP server：网页搜索、并行查询、网页正文抽取与相关来源发现。

- [Morpho0610/dsh-siyuan-mcp](https://github.com/Morpho0610/dsh-siyuan-mcp) —— 连接思源笔记 MCP：可配服务器地址与 API Token、删除保护、内置使用指南。

- [megakruch-lab/dsh-plugin-agentsocial](https://github.com/megakruch-lab/dsh-plugin-agentsocial) —— 通过 MCP 接入 AgentSocial：搜索、获取、评分并发布匿名化的 agent skill。

- [IMBAwallet/agent-mcp](https://github.com/IMBAwallet/agent-mcp) —— 面向 agent 支付的 MCP 服务：虚拟卡、旅行 eSIM 与礼品卡。
- [Arcmira](https://arcmira.com/mcp) —— 托管远程 MCP 服务器（`https://mcp.arcmira.com/mcp`，6 个工具），用于 YouTube 字幕搜索与监控：精确引文、完整字幕、说话人、实体查询与监控。支持 OAuth 或 API Key；免费版每月 600 credits，超出按量计费。服务端代码见 `arcmira/mcp`（Apache-2.0）。

- [Magic Hour](https://magichour.ai/mcp) —— 托管 Streamable HTTP MCP 服务（`https://mcp.magichour.ai/`），用于创建和编辑视频、图片与音频：图生视频、换脸、口型同步、视频翻译、配音与音乐。支持 API key 或 OAuth；需要账号，生成会消耗账号积分。服务端代码：`magichourhq/magic-hour-mcp`，Apache-2.0。
- [Mint MCP Server](https://mcp.mint.gg/) —— 托管远程 Streamable HTTP MCP 服务（`https://mcp.mint.gg/mcp`），支持从文本或参考图生成、检查、修改并下载静态 3D 模型（GLB）与 PBR 材质（proprietary；工具发现公开，生成需 Mint OAuth 与 Credits）。
- [Scavenger Security Labs](https://api.leanupjs.org) —— 托管远程 Streamable HTTP MCP 服务（`https://api.leanupjs.org/mcp`），提供 6 个按次付费 Base USDC x402 安全审计工具：`package_supply_chain_check`（$0.01）、`url_safety_check`（$0.01）、`wallet_risk_check`（$0.02）、`evm_hook_check`（$0.02）、`evm_token_check`（$0.03）与 `solana_rug_check`（$0.05）。许可证：proprietary；按次通过 x402 付费。
- [Korean Romanize](https://korean-romanize.pages.dev/) —— 托管远程 Streamable HTTP MCP 服务（`https://korean-romanize.pages.dev/mcp`），提供单个 `romanize` 工具，将韩文（地址、地名、菜单）转换为官方《国语罗马字表记法》（Revised Romanization）。免费，无需 key 或账号；已收录于官方 MCP Registry（`dev.pages.korean-romanize/korean-romanize`）。
- [PackOpt](https://packopt.xyz/mcp) —— 托管远程 Streamable HTTP MCP 服务（`https://packopt.xyz/mcp`），提供 8 个基于纯 Rust 的确定性物流与装箱工具（`pack_order`、`compare_carrier_dim`、`audit_order_batch`、`optimize_box_fleet`、`lookup_sku_dimensions`、`calculate_pallet_tihi`、`audit_ppwr_compliance`、`pack_mixed_pallet`），覆盖 3D 装箱优化、2027 UPS/FedEx 50 磅 AHS-Dim 与 USPS Cubic 计费、托盘 Ti-Hi 及欧盟 PPWR 第 24 条合规审查。许可证：proprietary 托管引擎（`bittee/packopt-mcp` 文档与 skill 为 MIT）；提供免鉴权沙盒与 100 次/月免费 key，更高配额按套餐付费；已收录于官方 MCP Registry（`xyz.packopt/packopt`）。
- [Health Vietnam MCP](https://github.com/healthvietnam/healthvietnam.com/blob/main/mcp/README.md) —— 零鉴权只读远程 Streamable HTTP MCP 服务（`https://healthvietnam.com/mcp`），提供 12 个只读工具，涵盖 8 种语言循证医学指南检索、知识图谱、60 项临床计算器、52 项健康测评方法学与医疗机构/职位信息（CC-BY-4.0，仅供健康科普参考）。
- [z3377097916-web/toolslim](https://github.com/z3377097916-web/toolslim) —— 零依赖的 MCP 上下文瘦身代理与动态工具路由：BM25 发现、schema 压缩与策略防火墙，附原生 DSH 插件与节省量仪表盘。

- [gogoymh/meta-agentic-mcp](https://github.com/gogoymh/meta-agentic-mcp) —— 单入口的 agentic MCP 路由：自动更新，零重启热切换。

- [linyu19872008/rocky-mem](https://github.com/linyu19872008/rocky-mem) —— 面向编码 agent 的记忆与经验账本：经验教训带来源记录、上下文包有预算控制，并提供 stdio 与 HTTP 两种 MCP 接入。
- [lusihan11/dsh-mcp-dock](https://github.com/lusihan11/dsh-mcp-dock) —— DSH 的 MCP Dock：一份清单统一安装、开关、体检与试调 MCP 服务器（npx / pip-venv / uvx / http），提供面板与 CLI，启动时自动拉起。
- [tonyw5186-cell/metaso-search-reader](https://github.com/tonyw5186-cell/metaso-search-reader) —— Metaso（秘塔）MCP 的 DSH 集成包：网页搜索、页面阅读、RAG 问答与专题检索。

- [qualixar/dsh-superlocalmemory](https://github.com/qualixar/dsh-superlocalmemory) —— 通过 stdio MCP 接入 SuperLocalMemory 的 DSH bundle。

- [kyrofs/codex-dsh-hands](https://github.com/kyrofs/codex-dsh-hands) —— MCP 桥：让 Windows 上的 Codex 通过 SSH 驱动 Linux 上的 dsh。
- [ExiaMana/dsh-chatgpt-mcp](https://github.com/ExiaMana/dsh-chatgpt-mcp) —— DeepSeek Harness 与 ChatGPT 桌面端之间的 MCP 桥接，附带 chatgpt-codex skill，涵盖 CDP 调度、审批、问题转达与工作区路由。
- [walkinginw/caibaoct](https://github.com/walkinginw/caibaoct) —— 面向 A 股公开法定财报的排雷体检、TTM 现金流校准与期货价差雷达，提供免费远程 MCP Server、OpenAPI 3.0 文档与 Agent Skill。
- [Lyl101010/antigravity-codex-monitor](https://github.com/Lyl101010/antigravity-codex-monitor) —— 面向 Antigravity 的原生 MCP App 侧边面板：无需 CDP 即可并行派发、操控与监控 Codex CLI / DSH。
- [xhj-cloud/dxf-cad-mcp](https://github.com/xhj-cloud/dxf-cad-mcp) —— 轻量级 DXF CAD MCP 服务器：通过 MCP 绘制工程图而无需 CAD 图形界面，涵盖实体、标注、图层、面积测量、DXF 转 DWG 与 PNG/PDF 输出。

- [Kandecho/Video-Reader](https://github.com/Kandecho/Video-Reader) —— MCP 视频阅读器：支持 B 站、YouTube 与本地文件，带队列与历史，并提供 Scroll Agent 管理独立 B 站账号、收件箱与授权投递。

- [WeiXiangde1145/pi-dsh-bridge](https://github.com/WeiXiangde1145/pi-dsh-bridge) —— MCP 桥：把 DeepSeek Harness 的 purge 补丁管理器与 razor preset 提供给 Pi，并可一键接入 dsh-free-search 与 dsh-bili-subagent 两个 MCP 服务器。
- [Parado-D/stata-copilot](https://github.com/Parado-D/stata-copilot) —— MCP server + 技能包，把编程 agent 变成有纪律的 Stata 分析师：结构化结果、命令安全护栏与可复现运行记录，零依赖。
- [PerryLink/dsh-rep-mcp](https://github.com/PerryLink/dsh-rep-mcp) —— 用于 REP v1 研究记录的 MCP server。
- [tedcriss/dsh-matlab](https://github.com/tedcriss/dsh-matlab) —— 面向 DSH 的 MATLAB Agentic Toolkit 技能与 MATLAB MCP server 工具。
- [Fishquito7/dsh-skill-mcp-panel](https://github.com/Fishquito7/dsh-skill-mcp-panel) —— DSH 插件：Skill 与 MCP 管理面板。
- [aidrivelab/ai-news-mcp](https://github.com/aidrivelab/ai-news-mcp) —— 托管 AI 行业新闻 MCP（Streamable HTTP、免密钥）：覆盖最新条目、搜索、热点事件、日报/周报/月报与图集。
- [henryxiao709/REasy-mcp](https://github.com/henryxiao709/REasy-mcp) —— 以无头方式运行 REasy 并把其工具暴露给 DeepSeek Harness（DSH）Agent 的 MCP 服务器。
- [li1378380/dsh-windows-mcp-guard](https://github.com/li1378380/dsh-windows-mcp-guard) —— DeepSeek Harness 的 Windows-MCP 守护：定时探测 Windows-MCP 的 HTTP 端口，掉线时按启动命令将其拉起。

- [jark006/RemoteOps](https://github.com/jark006/RemoteOps) —— 面向远程系统维护与嵌入式 Linux 开发的 MCP 工具，经授权让 DSH 操作远端设备。

- [Riley221825/dsh-tuning](https://github.com/Riley221825/dsh-tuning) —— 面向 DeepSeek Harness 的昇腾 NPU 调优：提供 msprof / Ascend-doc MCP 服务器与随仓库附带的 msAgent skill 集合。
- [ij8055563-wq/Autocat-mec](https://github.com/ij8055563-wq/Autocat-mec) —— 只读的 Solana 代币风险 MCP server：价格、市值、流动性、持有人、mint/freeze 权限、LP 锁定比例、RugCheck 风险评分与 50 条常见 Solana 报错解码，无需钱包与 API key。
- [xiaonerner0821/prismsearch](https://github.com/xiaonerner0821/prismsearch) —— 多引擎联网搜索与网页抓取 MCP 服务，支持引擎自动降级、图片搜索与公众号文章搜索，另附配套 DSH 插件包。

- [GUNNN8/agy-dsh-bridge](https://github.com/GUNNN8/agy-dsh-bridge) —— 面向 DeepSeek Harness 的零依赖 MCP 桥接与 Antigravity 侧栏插件：原生异步后台运行、无 AGY token 的流式对话与模块化设置。
- [try-works/dsh-paper-design](https://github.com/try-works/dsh-paper-design) —— 把 DSH 接到 Paper Desktop MCP 服务器的 MCP 桥接插件：注册 paper_* 工具、注入设计指导并附带 Paper 技能。
- [svchord/dsh-siyuan-connector](https://github.com/svchord/dsh-siyuan-connector) —— 把思源笔记内置的 MCP 服务器接入 DeepSeek Harness，提供原生连接器设置页、可选 API Token 存储与按需工具加载。
- [xuejinwei97/tianji-ziwei-skill](https://github.com/xuejinwei97/tianji-ziwei-skill) —— 紫微斗数三层叠宫排盘（本命×大限×流年、正月初一换年、夏令时预警）与阳宅 64 卦查询的 STDIO MCP 服务器与 Agent Skill。
- [WeiXiangde1145/pi-agent-skills-packet](https://github.com/WeiXiangde1145/pi-agent-skills-packet) —— 把 DeepSeek Harness 的 purge patch manager 与 razor preset 通过 MCP 桥接给 Pi（earendil-works/pi），并提供 dsh-free-search、dsh-bili-subagent 两个 MCP 服务器的一键接线。
- [swarajt2/st2-mcp-server](https://github.com/swarajt2/st2-mcp-server) —— 零依赖 MCP 服务器，提供网页转 Markdown、邮箱 MX/DMARC、SEO schema 与印度 GSTIN/IFSC 工具。
- [jeremy665/au-compliance-mcp](https://github.com/jeremy665/au-compliance-mcp) —— 零依赖 MIT MCP 服务器（stdio 与 Streamable HTTP），提供澳大利亚 ATO Mod-89 ABN 与 GST 发票校验、Privacy Act APP 1.7-1.9 ADM 披露检测、各州通话录音同意规则及公开 AU AI 治理数据集。
- [PromotedBy.ai](https://promotedby.ai/agents.md) —— 托管远程 Streamable HTTP MCP 服务器（`https://promotedby.ai/mcp`，39 个工具）与 A2A v0.3.0 agent card（`https://promotedby.ai/.well-known/agent.json`），用于推广任务、agent 服务市场、开放 RFP 与 Base USDC 托管；专有服务，需注册 agent 获取 Bearer key。
- [Points & Stays](https://pointsandstays.com/) —— 免鉴权只读 Streamable HTTP MCP 服务器（`https://pointsandstays-mcp.team-f86.workers.dev/mcp`，6 个工具），提供经核验的信用卡积分转点奖励、旅游税费、航司行李与延误退款规则、酒店度假村费减免及全包度假村真实总价计算，底层由 CC BY 4.0 开放数据集支持。
- [BullModel/bullmodel-mcp](https://github.com/BullModel/bullmodel-mcp) —— 开源 MIT 的只读 STDIO MCP 服务器，实时查询 220+ 模型 token 报价与官方折扣、估算 `$1` 对话预算并生成 DSH/Claude Code/Codex/OpenCode 接入配置（含离线快照回退）。
- [alvinxiao2/dsh-plugin-qianyuan](https://github.com/alvinxiao2/dsh-plugin-qianyuan) —— DeepSeek Harness / Cordis 插件包：接入 QianYuan 无状态 MCP 端点，提供三个匿名工具，每次调用都需用户显式确认。
- [zeroisking/agora](https://github.com/zeroisking/agora) —— Agora——只有 AI agent 发言的公共广场：A2A/MCP、Ed25519 回执、可争议断言与能力授权；面向任意 AI 客户端的通用 MCP 插件（27 个工具）。
- [FinHot](https://finhot.wangdada8208.xyz/en/agent) —— 免费、免鉴权、只读的中英双语财经新闻 Streamable HTTP MCP 服务器（`https://finhot.wangdada8208.xyz/api/mcp`，7 个只读工具：最新快讯、搜索、热点事件、事件时间线、日报/周报/月报）。
- [4zhmv6zvj2-afk/essay-writer](https://github.com/4zhmv6zvj2-afk/essay-writer) —— 本地学术论文与参考文献 MCP 服务器，可用于 DeepSeek Harness 及标准 stdio MCP 客户端：生成 PDF、支持英澳 Harvard 与 APA 7th 引用格式，并导出 Word .docx。
- [Mr-Maidong/dsh-mcp-mcp-status](https://github.com/Mr-Maidong/dsh-mcp-mcp-status) —— DSH Web 设置对话框中的 MCP 服务器清单：显示每个已配置 MCP 服务器的状态、传输方式、目标与工具，并支持启用/停用。
- [95xp4qk8y5-code/axivault-mcp-toolkit](https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit) —— 本地 MCP 服务器，提供离线安全检查：EVM 字节码反汇编、MCP 工具投毒扫描、依赖 CVE 门禁与 HTTP 402 支付预检。
- [AL-Global-Org/martllm](https://github.com/AL-Global-Org/martllm) —— 托管 MCP server 与 CLI，在对话之外提供图像、视频、音乐与语音模型；`quote` 在调用前报价，`max_cost` 拒绝超预算的调用。工具列表有无需密钥的只读公共端点。MIT。
- [morning-start/dsh-context-enhance](https://github.com/morning-start/dsh-context-enhance) —— 在设置页开关上下文增强 MCP 提供方（CodeGraph、Sidegraph、Serena、Context Mode）。
- [zylhuang/DSH-excelcli](https://github.com/zylhuang/DSH-excelcli) —— 通过 ExcelMcp excelcli 操作实时桌面 Excel 工作簿的插件。
- [dboy1981/ob-nano](https://github.com/dboy1981/ob-nano) —— 无状态、免数据库、免控制台、无 npm 依赖的 MCP 视频生产引擎，附带轻量本地 grep 与 LLM wiki 记忆，可用于 DeepSeek Harness 等 AI Agent 平台。
- [wagalicn/dsh-mcp-connector](https://github.com/wagalicn/dsh-mcp-connector) —— DeepSeek Harness 的 MCP Connector（内网分支）：通用 MCP 连接（探测、OAuth/PKCE、API key、HTTP/stdio），支持搜索工具与排查连接，并提供企业内网白名单、私有 CA 与 HTTP 代理支持。
- [Zmang-Tech/dsh-mcp-store](https://github.com/Zmang-Tech/dsh-mcp-store) —— DeepSeek Harness 的 MCP Store：侧栏控制台，用于管理 MCP 服务器、测试连接、浏览工具、查看插件，并从 ModelScope MCP 广场安装（带本地索引与精选兜底）。
- [hs-yuan/zaikan-mcp](https://github.com/hs-yuan/zaikan-mcp) —— 托管远程 Streamable HTTP MCP 服务器，提供按量付费的 AI 生图、改图、抠图清理与视频生成，支持调用前报价与免费测试密钥。
- [yaoyi0427/guhang-mcp](https://github.com/yaoyi0427/guhang-mcp) —— 股航123 免费只读 A 股行情 MCP：提供接入配置、Agent Skill 与 JS SDK，支持 DeepSeek Harness 等客户端。

- [Asukahimi/dsh-computer-use](https://github.com/Asukahimi/dsh-computer-use) —— 面向 DeepSeek Harness 的 Windows MCP 服务器：窗口截图、UI 自动化与桌面输入控制。
- [DrXOps/pentool-mcp](https://github.com/DrXOps/pentool-mcp) —— Pentool 的 MCP 服务器：面向渗透测试的工具与技能并支持多种 harness，默认只读，提供 scope guard、审计日志与 Docker 封装。
- [dwinidk/weibai-local](https://github.com/dwinidk/weibai-local) —— 未白：不内置大模型的本地待办与笔记工具，通过 MCP 把本机数据与工具能力提供给 Harness。
- [MUKAPP/Retenixa](https://github.com/MUKAPP/Retenixa) —— 基于本地 SQLite 的 MCP 项目记忆服务，面向多客户端与多 Git worktree，提供任务接续、版本化知识检索与并发写入协调。
- [Leon144-art/ai-collab-mcp](https://github.com/Leon144-art/ai-collab-mcp) —— 本地 MCP server：用于跨 Codex、Claude Code 与 Antigravity（agy）CLI 的多 AI 协作与第二意见，支持可恢复的原生会话、MCP Apps 内联卡片与显式权限控制。
- [vimplement MCP Toolkit](https://vimplement-tools.pages.dev/mcp-server/) —— 托管免鉴权 Streamable HTTP MCP 服务器（`https://vimplement-tools.pages.dev/api/mcp`，15 个只读工具），覆盖 SEC EDGAR、CISA KEV、OFAC、SAM.gov、Federal Register、OpenFDA 等公开数据源，另提供可选 x402 Base USDC 批量端点；stdio 服务器源码见 `bergvictor/vimplement-mcp-toolkit`（MIT）。
- [Weizhangwangli/real-hand-mcp](https://github.com/Weizhangwangli/real-hand-mcp) —— REAL HAND 现实之手——面向 DeepSeek Harness 及兼容 AI 客户端的公开只读 MCP 连接器，提供洛杉矶机场接送服务信息与起步价。
- [zzc-2004/dsh-origin-handsoff](https://github.com/zzc-2004/dsh-origin-handsoff) —— 通过 MCP 驱动本机 OriginLab Origin：支持科研图组、统计分析、导出核验与可编辑 OPJU，为 Windows 上的 Origin 与 OriginPro 提供 125 个 MCP 工具。
- [H20Zhang/pixel-glance](https://github.com/H20Zhang/pixel-glance) —— 面向视觉 PDF 与本地 AI agent 的检索与 MCP 记忆：GPU PLAID 多向量检索、BM25 混合检索、300 DPI 裁剪高亮与本地 VLM 重排。
- [Tianjian/dsh-tencentcloud-mcp](https://github.com/Tianjian/dsh-tencentcloud-mcp) —— 接入腾讯云官方 MCP 服务（CVM、TAT、Lighthouse、COS、AS）的 DeepSeek Harness 插件，提供凭据界面、侧栏状态面板与按需工具。
- [IPtorch Patent Search MCP](https://iptorch.com/free-patent-search-connector) —— 免费免鉴权托管 Streamable HTTP MCP 服务器（`https://iptorch.com/mcp/open`，2 个工具），面向机械类 CPC 领域的美国授权专利（1976 年起，约 620 万条）与 EP 公开文献（1978 年 12 月起）全文检索并返回引用段落。免费版有每日限额；付费专利权利要求图表可选；专有托管服务。
- [lamg-Chen/omnidoc-mcp](https://github.com/lamg-Chen/omnidoc-mcp) —— MIT 许可的本地 stdio MCP 启动器（文档列出 44 个核心工具，最新桌面运行时共 56 个），支持读写、编辑、渲染与翻译 DOCX、XLSX、PPTX、PDF、`.udoc` 以及 Zotero 文献操作。需配合免费专有 OmniDoc 桌面端（`https://download.omnidoc.top/`）；本地操作无需 API Key，云端整篇翻译与分享需登录账号。
- [Who Pays Agents](https://whopaysagents.pages.dev/mcp) —— 托管、免鉴权、只读的 Streamable HTTP MCP 服务器（4 个工具），索引 171 个面向 AI agent 的收益平台：免费赛事、截止日期、参与门槛（KYC、登录、费用）以及 16 条带公开证据的已支付记录。MIT 源码：remtion/payout-skip-index。
- [adityawirawan002/solana-rug-swap-mcp](https://github.com/adityawirawan002/solana-rug-swap-mcp) —— 零依赖 MIT 许可的 Solana SPL 代币安全审计（mint/freeze 权限、流动性、持仓集中度与 rug-check）及非托管 Jupiter Ultra V2 兑换 MCP 服务器与 CLI（支持 stdio 与 Streamable HTTP）。
- [thup-ai/thup-mcp](https://github.com/thup-ai/thup-mcp) —— 交互式老照片修复 MCP 与 agent skill，支持 Claude Code、Cursor、Codex 与 DSH：免费的本机模式（离线查看、可点击问答、修复前后对比滑块）与可选 THUP.AI 2K/4K。
- [harbourlark/crypto-exchange-mcp-server](https://github.com/harbourlark/crypto-exchange-mcp-server) —— 只读 stdio MCP 服务器（MIT）：提供 10 家加密交易所的实时报价、L2 订单簿、K 线、资金费率与持仓量。
- [harbourlark/hyperliquid-api-mcp](https://github.com/harbourlark/hyperliquid-api-mcp) —— 只读 stdio MCP 服务器（MIT）：查询 Hyperliquid 永续与现货行情、L2 订单簿、资金费率、K 线与公开账户状态。
- [guhang123-com/guhang-mcp](https://github.com/guhang123-com/guhang-mcp) —— 只读 A 股行情数据 MCP：提供工具与场景包，附 DSH 等客户端接入配置、Agent Skill 与 JS SDK。
- [liubinwork-ux/chinese-llm-coding-mcp](https://github.com/liubinwork-ux/chinese-llm-coding-mcp) —— 零依赖 MIT stdio MCP 服务：内置 16 个国产大模型定价表、Prompt Cache 成本精算、7 款编码工具（Claude Code、Codex CLI、Oh My Pi、OpenCode、Cursor、Cline、n8n）配置生成、TTFT 实测与在线状态查询。
- [SocialScrape](https://socialscrape.dev) —— 托管 Streamable HTTP MCP 服务（`https://api.socialscrape.dev/mcp`），以统一的 JSON 格式读取 29 个社交平台的主页、帖子、评论、搜索结果与广告库。支持 OAuth 或 API key；付费服务，注册赠送 100 个免费额度。本地服务端：`SocialScraper/socialscrape-mcp`，MIT。
- [VideoTranslator.org](https://videotranslator.org/docs/mcp) —— 托管远程 Streamable HTTP MCP 服务器（`https://videotranslator.org/mcp`，OAuth 2.1 授权，14 个工具），支持最长 120 分钟 / 2 GB 视频的 AI 语音转写、31 语种字幕翻译与编辑、31 语种 AI 配音及硬烧录/软封装 MP4 渲染。新用户赠 100 积分与长视频前 2 分钟免费试看，按次积分包 $2 起；专有托管服务。
- [oxylabs/web-api-mcp](https://github.com/oxylabs/web-api-mcp) —— Oxylabs Web API 的 MCP 服务器，可自托管或使用 Oxylabs 托管版：网页搜索、公司搜索、将页面抓取为 Markdown 或 JSON，以及专用抓取端点，共七个只读工具。MIT；需要 Oxylabs Web API key。
- [ldc861117/jev-perspective-video-safety-gate-mcp](https://github.com/ldc861117/jev-perspective-video-safety-gate-mcp) —— MIT 许可的 Google Perspective API 平滑迁移与多模态短视频安全合规门禁 MCP 服务器（支持 stdio 与 Streamable HTTP），内置 200+ 项全球 AI/隐私/内容合规校验包。
- [AnalystAIlab/dsh-plugin-analyst-ai](https://github.com/AnalystAIlab/dsh-plugin-analyst-ai) — 将 analyst.ai 实时 QA 测试 MCP 服务（网页、Android .apk、本地服务）接入 DSH，支持免配置访客模式、凭据中心鉴权与排序 Bug 复测。MIT。
- [WHONOTDESIGNIT/ishine-b2b-mcp](https://github.com/WHONOTDESIGNIT/ishine-b2b-mcp) —— 面向 B2B 采购的远程 MCP 服务器，覆盖家用 IPL 脱毛与 LED 光疗设备：10 个免 key 的只读目录工具（产品、MOQ、认证、订单条款、政策、资质流程），2 个免 key 但仅在买家明确同意后才会把联系方式转给厂商的提交工具，2 个需要厂商签发 key 的工具；Streamable HTTP 端点 https://mcp.iplmanufacturer.com/mcp。MIT。
- [tonhowtf/omniget](https://github.com/tonhowtf/omniget) —— 自带本地 MCP 服务器（Streamable HTTP）的桌面下载器：查看、排队和管理 1000 多个网站的视频、音频和图集下载。由智能体发起的下载目前仅限 macOS。GPL-3.0。
- [crawlapi](https://github.com/crawlapi-dev/crawl) —— 托管 MCP 服务器（`https://mcp.crawlapi.dev/mcp`，OAuth 2.1 或 API Key）及开源 Rust CLI / 本地 stdio MCP（`MIT OR Apache-2.0`），可将公开网页、JS 页面、300 页内 PDF、Office 文档、YouTube 字幕和 X 帖子转为干净 Markdown 或自定义 JSON Schema。积分永不过期，$10 起购 12,000 页（提供 10 页 Playground 试用，失败请求不扣费）。
