# MCP Servers

296 entries · [← Index](../README.md) · [简体中文](./mcp-servers.zh-CN.md) · [Web version](https://dominic789654.github.io/awesome-deepseek-harness/c/mcp-servers.html)

_Model Context Protocol servers that contribute tools / prompts / resources to DSH._

- [Radarbg/radar-mcp-server](https://github.com/Radarbg/radar-mcp-server) — Remote MCP server exposing pay-per-call x402 APIs and AI tools (LLM, SERP, structured extract, KYB, crypto) over Streamable HTTP. MIT.
- [citydirector/ui-locate-mcp](https://github.com/citydirector/ui-locate-mcp) — Screen locator MCP plugin: pixel-exact coordinates for on-screen text and icons, served as a DeepSeek Harness MCP bundle.
- [wangxinyuan0017/dsh-mcp-web-search](https://github.com/wangxinyuan0017/dsh-mcp-web-search) — A web search MCP server for DSH.

- [offzen/gitea-search-mcp](https://github.com/offzen/gitea-search-mcp) — Gitea / Forgejo / local bare-mirror hybrid search MCP that works with DSH: git grep across all branches plus SQLite FTS5 + jieba full-text search, with context-safe truncation.
- [SeveNOlogy7/dsh-labview-mcp-kit](https://github.com/SeveNOlogy7/dsh-labview-mcp-kit) — LabVIEW MCP for DSH: mounts Zuehlke/labview-mcp with its 124 tool schemas revealed on demand, provisions the pinned runtime, and hands work to eight upstream role agents.
- [YunzhouLi-hub/dsh-overall-mcp](https://github.com/YunzhouLi-hub/dsh-overall-mcp) — Host-wide MCP config scan and auto-import, plus a live MCP market with six catalogs, a local GitHub census and install-command recovery.
- [AbelKeithsun/dsh-mcp-switch](https://github.com/AbelKeithsun/dsh-mcp-switch) — DeepSeek Harness plugin: toggle individual MCP servers on and off from Settings → MCP Services, taking effect live at runtime without a restart.
- [G0aT-Shen/dsh-godot-mcp](https://github.com/G0aT-Shen/dsh-godot-mcp) — Control the Godot engine from DSH (and any MCP client): an L1 headless operation layer, an L2 live editor bridge and L3 running-game control; one-command install (node scripts/setup.mjs).

<!-- Add entries here. -->
- [fumingyang2004/Tulpa](https://github.com/fumingyang2004/Tulpa) — MCP bridge that gives almost any desktop agent access to local QQ / WeChat data and functions, including joining QQ group chats as your AI groupmate (Windows 10/11).
- [busabase/busabase-dsh-plugin](https://github.com/busabase/busabase-dsh-plugin) — Connects DeepSeek Harness to Busabase knowledge and structured data over MCP, renders records and ChangeRequests in a live inspector, and keeps agent writes behind human review.
- [xiaokaizhou/dsh-llm-multimodal](https://github.com/xiaokaizhou/dsh-llm-multimodal) — DSH plugin: image/video generation tools in chat, backed by an OpenAI-compatible API.
- [ZIye1208/dsh-github-mcp](https://github.com/ZIye1208/dsh-github-mcp) — DSH plugin: GitHub MCP connection plugin, token stored in the DSH credentials center (.credentials.yaml), auto-bundles the companion panel plugin dsh-github-mcp-hint (independently uninstallable).
- [ZIye1208/dsh-github-mcp-hint](https://github.com/ZIye1208/dsh-github-mcp-hint) — DSH plugin: GitHub MCP example-prompt panel (Settings → Plugins, random 4/30 copyable prompts) + public repo stats (stars/forks) + a gh_repo_stats model tool (star count / 14-day clone count).
- [corrinehu/dsh-workbuddy-connect](https://github.com/corrinehu/dsh-workbuddy-connect) — Bring the models in the WorkBuddy desktop app into DeepSeek Harness with zero configuration.
- [UnKnownFish125/dsh-literature](https://github.com/UnKnownFish125/dsh-literature) — DSH literature/knowledge plugin: literature → evidence → knowledge management (standalone literatum server + Web UI + agent tools).
- [zhengjy01/dsh-vercel-mcp](https://github.com/zhengjy01/dsh-vercel-mcp) — Vercel MCP connection for DeepSeek Harness: official OAuth 2.0 flow (dynamic client registration + PKCE) against mcp.vercel.com, Vercel platform tools under mcp__vercel__* in agent sessions, with a web settings panel.
- [0N3-0/dsh-tui-mcp-manager](https://github.com/0N3-0/dsh-tui-mcp-manager) — Adds a `/mcp-manager` command to the DSH TUI for hot-plugging and live-configuring MCP servers.
- [jiezeng2004-design/dsh-chatgpt-bridge](https://github.com/jiezeng2004-design/dsh-chatgpt-bridge) — MCP bridge that lets ChatGPT web create, view, continue, and control DeepSeek Harness (DSH) agent sessions.
- [menotbobbybrown/dsh-plugin-mcp](https://github.com/menotbobbybrown/dsh-plugin-mcp) — Universal Model Context Protocol (MCP) Bridge Plugin for DeepSeek Harness (dsh).
- [menotbobbybrown/dsh-plugin-browser](https://github.com/menotbobbybrown/dsh-plugin-browser) — Native headless & visible web browser automation agent plugin for DeepSeek Harness (dsh): navigation, semantic Markdown/link extraction, DOM parsing, form interaction, and visual screenshot verification.
- [sheep-programmer/dsh-web-search-free](https://github.com/sheep-programmer/dsh-web-search-free) — Free web search for DeepSeek Harness: Parallel (default) + Exa (backup) free providers, settings toggle, and dual-transport MCP server (stdio + HTTP/SSE) for Claude Code / Codex.
- [Bronier/dsh-web-search-so360](https://github.com/Bronier/dsh-web-search-so360) — Keyless web search provider for DeepSeek Harness backed by 360 Search (so.com).
- [magian1127/deepseek-harness-zhipu_plan_tools](https://github.com/magian1127/deepseek-harness-zhipu_plan_tools) — Brings Zhipu (GLM Coding Plan) MCP servers into DSH — access to Zhipu's tools.
- [Wenaixi/dsh-cfbridge](https://github.com/Wenaixi/dsh-cfbridge) — Cloudflare Code Mode MCP global bundle for DeepSeek Harness (DSH) — mcp__cloudflare__* tools + cfbridge skill + wrangler passthrough.
- [asdshuaishuai/websearch-plugins](https://github.com/asdshuaishuai/websearch-plugins) — API-key-free aggregate search (16 domestic+overseas engines with result-layer failure filtering) plus direct target-URL fetch with SSRF protection, as providers for the DeepSeek Harness web seam (ctx.web).
- [wilianyichen/dsh-official-vision](https://github.com/wilianyichen/dsh-official-vision) — Direct official DeepSeek vision API bridge for DeepSeek Harness: deepseek-v4-flash-vision-exp provider route.
- [YePpHa/dsh-web-search-kagi](https://github.com/YePpHa/dsh-web-search-kagi) — Kagi Search v1 provider for the DeepSeek Harness.
- [AlgoVaultLabs/dsh-algovault](https://github.com/AlgoVaultLabs/dsh-algovault) — Preconfigured DeepSeek Harness bundle for the AlgoVault MCP server — composite trade calls, market regime, and cross-venue funding arbitrage as `mcp__algovault__*` tools.
- [bobowsh/dsh-llm-opencode](https://github.com/bobowsh/dsh-llm-opencode) — OpenCode Zen free model adapter for DeepSeek Harness (DSH) — DeepSeek V4 Flash Free, Nemotron 3 Ultra Free, MiMo V2.5 Free, Big Pickle.
- [EdwinDigital/dsh-web-search-microsoft-webiq](https://github.com/EdwinDigital/dsh-web-search-microsoft-webiq) — Microsoft Web IQ search provider plugin for DeepSeek Harness.
- [AlexKaiqi/dsh-multi-model-provider](https://github.com/AlexKaiqi/dsh-multi-model-provider) — Multi-model provider support for DeepSeek Harness.
- [lory69060/cn-intel-mcp-dsh](https://github.com/lory69060/cn-intel-mcp-dsh) — DeepSeek Harness plugin: China hard-tech supply chain intelligence (MCP: signal board / track record / Q&A).
- [zdk119746/dsh-llm-workbuddy](https://github.com/zdk119746/dsh-llm-workbuddy) — Use the models bundled in the WorkBuddy desktop app from inside DeepSeek Harness.
- [dong-victor/dsh-mcphub](https://github.com/dong-victor/dsh-mcphub) — Bridges a local MCPHub aggregator (`@samanhappy/mcphub`) into DSH: registers every tool from every enabled MCPHub server as native DSH agent tools, with a sidebar status panel and `mcphub_status` / `mcphub_resync` tools.
- [Kaixxrua/dsh-aigc-radar](https://github.com/Kaixxrua/dsh-aigc-radar) — AIGC Radar project search for DSH: a native-plugin wrapper over the AIGC Radar MCP endpoint that surfaces curated, 500-star-floor GitHub projects as native web-search cards, plus proactive "check before you rebuild it" discovery routing.
- [codingDuan/dsh-plugin-xquant](https://github.com/codingDuan/dsh-plugin-xquant) — One-command xquant MCP integration for DeepSeek Harness.
- [fly233338/dsh-overleaf](https://github.com/fly233338/dsh-overleaf) — Connect Overleaf projects to DeepSeek Harness (DSH) through OverleafMCP and MCP tools.
- [DevViking-Persike/dsh-cliproxy](https://github.com/DevViking-Persike/dsh-cliproxy) — DeepSeek Harness plugin: routes cliproxy-claude and cliproxy-openai through a local CLIProxyAPI, so the agent reaches your own CLI subscriptions.
- [platonai/dsh-browser4](https://github.com/platonai/dsh-browser4) — Browser4 — an AI-native browser engine for autonomous agents, intelligent extraction, and large-scale web automation.
- [wang-junjian/dsh-github-trending](https://github.com/wang-junjian/dsh-github-trending) — DeepSeek Harness plugin: GitHub Trending.
- [Yurzi/dsh-web-search-enhanced](https://github.com/Yurzi/dsh-web-search-enhanced) — Multi-protocol web_search provider for DeepSeek Harness.
- [mrpulor-gh/dsh-nuphus-mcp](https://github.com/mrpulor-gh/dsh-nuphus-mcp) — DeepSeek Harness (DSH) plugin: mount the nuphus-mcp desktop automation MCP server as native tools (mcp__nuphus-mcp__*).
- [enilmalus/offline_websearch](https://github.com/enilmalus/offline_websearch) — Local/offline web search for DSH and Claude Code.
- [dsh-netcafe](https://github.com/mario03690/dsh-netcafe) — Hosted outcome tools over MCP: doc/PDF conversion, tables with in-code arithmetic checks, China-reachability testing from a real mainland vantage (+ live README badge & 30-day watch), Chinese calendar/holidays. Free anonymous quota, per-call cost reporting. *(Disclosure: by the ainetcafe.com team.)*
- [Chhlafiu4312/dsh-mcp-bridge](https://github.com/Chhlafiu4312/dsh-mcp-bridge) — Zero-dependency MCP client bridge for DSH: connects stdio/HTTP MCP servers and auto-registers their tools as `mcp_<server>_<tool>`; raw JSON-RPC 2.0, bounded auto-reconnect, installable via `dsh plugin add`.
- [HOWILLMAKEIT/football-mcp](https://github.com/HOWILLMAKEIT/football-mcp) — Football-data MCP server for Claude, Codex, Cursor, and DeepSeek Harness: 18 European leagues, 8 cup competitions, plus fixtures, standings, head-to-head, odds, and recent-form queries.
- [bobleer/deepseek-harness-plugin-mcp](https://github.com/bobleer/deepseek-harness-plugin-mcp) — MCP server that lets any agent (Cursor, Claude Code, Codex) discover, install, and run DSH plugins from the `dsh-plugin` topic.
- [chenyinrusi/dsh-repo-health](https://github.com/chenyinrusi/dsh-repo-health) — Read-only repository health scanners for DeepSeek Harness: definition drift, unwired-module reachability, prompt bloat, evidence-gate calibration, and registration completeness; CLI + MCP server.
- [chenyinrusi/dsh-kanban-mcp](https://github.com/chenyinrusi/dsh-kanban-mcp) — Filesystem-driven four-lane kanban board (todo / doing / blocked / done) exposed as a read-only MCP server and Python API, working with DeepSeek Harness and any MCP client.
- [taxueseek/argo](https://github.com/taxueseek/argo) — Multilingual agent-facing search tool (web, academic, code, finance, news) that ships a DSH plugin bundle exposing ten `mcp__argo__*` tools.  `⭐56`
- [chushixixin/dsh-harness-mcp-server](https://github.com/chushixixin/dsh-harness-mcp-server) — Exposes DSH itself as an MCP server.
- [f0909172434/dsh-plugin-verified-search](https://github.com/f0909172434/dsh-plugin-verified-search) — Verified/fact-checked search plugin.
- [qwased/dsh-web-search-duckduckgo](https://github.com/qwased/dsh-web-search-duckduckgo) — DuckDuckGo web-search MCP tool.
- [gxpppp/dsh-search-mcp](https://github.com/gxpppp/dsh-search-mcp) — Replaces dsh's built-in web search with search MCP servers (Tavily/Brave/Exa/Perplexity/DuckDuckGo/custom), configured from the web Settings page.
- [anweat/dsh-web-search-pro](https://github.com/anweat/dsh-web-search-pro) — Enhanced, persistent web-search plugin for DeepSeek Harness: multi-engine search, SQLite+LRU cache, platform backends, and Playwright rendering.
- [lmcsh9527/dsh-search-free](https://github.com/lmcsh9527/dsh-search-free) — Free multi-layer web search + fetch provider for DeepSeek Harness (Exa → Tavily → Bing + web_fetch).
- [tianjiqx/dsh-wigolo](https://github.com/tianjiqx/dsh-wigolo) — Wigolo meta-search daemon integration for DeepSeek Harness — search, crawl, extract, research, cache, watch.
- [MicroHEROX/dsh-exa-mcp](https://github.com/MicroHEROX/dsh-exa-mcp) — Exa Search MCP for DeepSeek Harness: mounts the remote Exa MCP endpoint through the in-box `@deepseek-ai/dsh-mcp-client` bridge.
- [labmimors/dsh-mcp-lens](https://github.com/labmimors/dsh-mcp-lens) — Progressive-disclosure MCP gateway for DeepSeek Harness: keeps two model-facing tools, reveals ranked exact remote input schemas on demand, then calls an explicit server/tool pair.
- [PerryLink/dsh-mcp-panel](https://github.com/PerryLink/dsh-mcp-panel) — Read-only runtime management panel for the official DeepSeek Harness MCP client: `/mcp` command + Settings MCP tab with status, tools, errors, reconnect counts, sanitized display, and controlled patch suggestions.
- [Nichts0v0/dsh-mcp-manager](https://github.com/Nichts0v0/dsh-mcp-manager) — MCP server manager for DeepSeek Harness — add, edit, enable/disable, reconnect & delete MCP servers from the web settings page, with live status, auto-reconnect, and a bilingual UI.
- [xwh-01/dsh-mediacrawler](https://github.com/xwh-01/dsh-mediacrawler) — MCP adapter and installable DSH profile bundle for bounded MediaCrawler jobs with isolated browser profiles, QR-code login, run supervision, redacted previews, and sanitized exports.
- [Piccolo123/url-manager](https://github.com/Piccolo123/url-manager) — Agent-first URL collection & knowledge management: save links from any platform, auto-categorize/tag, full-text search, shared categories, and magic-link card delivery. Zero setup — agents auto-register on first use. Works as a dsh skill or via its MCP server.
- [Piccolo123/url-manager-mcp](https://github.com/Piccolo123/url-manager-mcp) — MCP server companion for URL Manager: 21 tools (mcp__url_manager__*) for save/search/categorize/share and magic-link delivery. Stdio or streamable-http, installable via uvx.
- [KYinCode/dsh-project-mcp-bridge](https://github.com/KYinCode/dsh-project-mcp-bridge) — Per-project MCP loading for DeepSeek Harness: drop a `.dsh/mcp.json` into a project and its sessions get the MCP servers' tools automatically, with live config reload. Client bridge, not an MCP server.
- [liustack/modsearch](https://github.com/liustack/modsearch) — Free web-search plugin for DeepSeek Harness and a search bridge for models without native web access: no signup, no API key; ask the web or X, get structured JSON evidence (search, fetch, citations).

- [wly8691-jpg/knowlp-rag](https://github.com/wly8691-jpg/knowlp-rag) — Dual knowledge-graph RAG for Markdown notes — MCP + native Cordis plugin for DeepSeek Harness and Claude Code.

- [DDDMUC/dsh-free-search](https://github.com/DDDMUC/dsh-free-search) — Free web search provider for DeepSeek Harness — DuckDuckGo backend, no API key needed.
- [delef/dsh-free-web-search](https://github.com/delef/dsh-free-web-search) — Free web search with 10 engines (Bing/DuckDuckGo/SearXNG/AnySearch free + Exa/Tavily/Keenable/Perplexity/DeepSeek paid), automatic fallback chain, time-filtered advanced search, platform search (GitHub/Reddit), web page fetching, LRU caching, and a settings UI. No API keys required for basic use.
- [lory69060/cn-intel-board](https://github.com/lory69060/cn-intel-board) — China hard-tech supply-chain intel MCP server (pure stdlib): 33 verifiable signals with track record, 2026 H1 earnings tracker, ask_edge Q&A. Data-asset play: agents can read real China supply-chain data, not headlines.
- [2nd1st/open-mcp-apps](https://github.com/2nd1st/open-mcp-apps) — MCP Apps engine: the model builds, persists, and reuses interactive UI apps — boards, trackers, dashboards — backed by data collections that outlive the conversation. Usable from DSH through the MCP client; ships a 22-app App Store.
- [jcaiagent7143-ui/sendpage-mcp](https://github.com/jcaiagent7143-ui/sendpage-mcp) — MCP server that turns an HTML document into a shareable link that opens in one tap and previews as a card in chat apps; publish, update, and export to PNG/PDF/Word. Free key, no signup.

- [GitRuozhi/dsh-github-mcp](https://github.com/GitRuozhi/dsh-github-mcp) — GitHub official MCP server bridge for DSH: registers `mcp__github__*` native tools via @deepseek-ai/dsh-mcp-client (remote mode, api.githubcopilot.com/mcp/).
- [huey1in/trio](https://github.com/huey1in/trio) — DSH all-in-one: browser automation + MCP server + GitHub integration — one install, three superpowers.
- [6aemi/dsh-mcp-admin](https://github.com/6aemi/dsh-mcp-admin) — Inspect MCP status with `/mcp` and manage MCP servers via Settings, with changes written to `cordis.patch.yml`.
- [Andrietteprotective835/dsh-mcp-lens](https://github.com/Andrietteprotective835/dsh-mcp-lens) — Shrink massive MCP catalogs to two tools, letting DeepSeek Harness search and call 1,000+ remote APIs efficiently.
- [siddhartha-yz/dsh-mcp-gateway](https://github.com/siddhartha-yz/dsh-mcp-gateway) — Connect ChatGPT Web to DSH through OAuth + MCP, exposing DSH-native tools, skills, policies, and community extensions.
- [BaihaWhite/mcp-ds-ocr](https://github.com/BaihaWhite/mcp-ds-ocr) — OCR MCP server for DeepSeek Harness (no description provided upstream).
- [royenheart/dsh-plugin-mcp-support](https://github.com/royenheart/dsh-plugin-mcp-support) — MCP support for DeepSeek Harness.
- [helibeiqi/dsh-quant-data-mcp](https://github.com/helibeiqi/dsh-quant-data-mcp) — Zero-dependency MCP stdio server template + ready-to-use A-share data tools for DeepSeek Harness (dsh). No API key, all env-var paths, standard NDJSON protocol.
- [Heath96/dsh-heath-mcp](https://github.com/Heath96/dsh-heath-mcp) — MCP server bridge for DeepSeek Harness: stdio / streamable-http / legacy-SSE transports, web settings UI (form + JSON), tools as mcp__<server>__<tool>. Burp Suite ready out of the box.
- [wuhobin/dsh-mcp-manage](https://github.com/wuhobin/dsh-mcp-manage) — dsh plugin: Settings > MCP Servers management page for DeepSeek Harness (DSH). List/add/edit/delete MCP servers registered in cordis.patch.yml and run a real MCP initialize connection handshake per server.
- [Biogod2020/dsh-bing-search](https://github.com/Biogod2020/dsh-bing-search) — DSH web search: DuckDuckGo first, locale-aware Bing fallback, quality scores so agents skip junk.
- [1624318455/dsh-plugin-tavily](https://github.com/1624318455/dsh-plugin-tavily) — Tavily-backed web search provider plugin for DeepSeek Harness (dsh) — registers a tavily search provider into ctx.web with a settings card in the web GUI.
- [chenyuhao0628/dsh-web-search-router](https://github.com/chenyuhao0628/dsh-web-search-router) — Free multi-provider web search router for DeepSeek Harness (DSH).

- [JohnXu22786/browser-automation](https://github.com/JohnXu22786/browser-automation) — Web Bridge: real-browser automation MCP server — accessibility-tree snapshots render pages into structured text trees so agents can click, fill, screenshot, and script precisely without a vision model.
- [JohnXu22786/github-mcp](https://github.com/JohnXu22786/github-mcp) — repogate: GitHub workbench for coding agents — wraps the REST API into MCP tools for repo queries, issue management, PR creation/merge, code review, and search.
- [jiewaigongxing/dsh-jiey-browser](https://github.com/jiewaigongxing/dsh-jiey-browser) — DeepSeek Harness plugin: drive Jiey Browser over MCP.
- [X-C1811/dsh-web-search-plugin](https://github.com/X-C1811/dsh-web-search-plugin) — Tavily web-search provider for DeepSeek Harness (ctx.web): keyless or API-key modes with a configurable UI card; provider framework designed to be extended to more search APIs.
- [ShawnOY/dsh-tavily](https://github.com/ShawnOY/dsh-tavily) — Tavily-backed web search for the DeepSeek Harness web seam (`ctx.web`): keyless first, with a visible fallback to your API key.
- [xxxyz/DeepSeekHarness-MCP-Manager](https://github.com/xxxyz/DeepSeekHarness-MCP-Manager) — DSH durable MCP server manager plugin — Settings UI + HTTP API + `mcp_manager_*` model tools, cross-platform installers.
- [Fantasality/dsh-origin-plugin](https://github.com/Fantasality/dsh-origin-plugin) — DSH Origin Plugin: drives Origin scientific plotting from DeepSeek Harness AI chat via MCP — write data, plot line/scatter/column, export PNG/SVG.
- [chenbin-dev/dsh-scan-mcp](https://github.com/chenbin-dev/dsh-scan-mcp) — Plugin that scans locally configured MCP tools from agents like Claude Code, Codex, and CodeBuddy.
- [biociao/dsh-mcp-beecount](https://github.com/biociao/dsh-mcp-beecount) — DSH (DeepSeek Harness) setup guide for connecting to a self-hosted BeeCount via MCP: manual path + agent-automated path (documentation-as-script).
- [Chuyuxuan0v0/deepseek-mcp-image](https://github.com/Chuyuxuan0v0/deepseek-mcp-image) — Image-recognition MCP server for DeepSeek: lets LLMs without native image input see images (built on SenseTime's SenseNova 6.8 Flash-Lite).
- [anysearch-team/anysearch-dsh](https://github.com/anysearch-team/anysearch-dsh) — AnySearch web search provider and advanced search tools for DeepSeek Harness (DSH).
- [aloof-ai/dsh-aloof](https://github.com/aloof-ai/dsh-aloof) — Wires Aloof into DeepSeek Harness (dsh) as a native tool: one self-addressed access token, paste it in and go.
- [abcdream-Lary/dshsearch-multi](https://github.com/abcdream-Lary/dshsearch-multi) — Multi-provider web search and page-fetch plugin for DeepSeek Harness (DSH): AnySearch, Bing, DuckDuckGo, Tavily, Exa.
- [ffyuuu/dsh-llm-longcat](https://github.com/ffyuuu/dsh-llm-longcat) — LongCat (LongCat-2.0) provider for DeepSeek Harness — 1M context, thinking mode, tool calling.
- [XGrin/dsh-search-router](https://github.com/XGrin/dsh-search-router) — A tiny DeepSeek Harness (DSH) plugin: one native WebSearchProvider registered into ctx.web, forwarding every web_search call to a search backend you choose (Exa / Tavily / Brave / SearXNG / DuckDuckGo), with sequential fallback.
- [duhu2000/dsh-mcp-connector](https://github.com/duhu2000/dsh-mcp-connector) — DeepSeek Harness MCP Connector marketplace and connection manager.
- [chendefine/dsh-web-fetch-playwright](https://github.com/chendefine/dsh-web-fetch-playwright) — Playwright/CDP web-fetch provider for DeepSeek Harness: renders pages in a real browser, denoises them (Readability + DOMPurify), and returns markdown.
- [subfocusx/utm-github](https://github.com/subfocusx/utm-github) — DSH (Cordis) plugin: github_* tools over the GitHub REST API (user, repo, search, topics, file put, issues, gists, releases).
- [Tabbit-Browser/dsh-tabbit](https://github.com/Tabbit-Browser/dsh-tabbit) — Tabbit Browser plugins for DeepSeek Harness.
- [fno2010/dsh-web-search-ext](https://github.com/fno2010/dsh-web-search-ext) — Multi-backend web_search provider for DeepSeek Harness (DSH): Exa + Firecrawl with automatic failover, key-free capable.
- [quan-v/dsh-mcp-ui](https://github.com/quan-v/dsh-mcp-ui) — MCP server configuration UI plugin for DeepSeek Harness (made in DeepSeek Harness).
- [BharathBillawa/dsh-tool-ddgs](https://github.com/BharathBillawa/dsh-tool-ddgs) — DuckDuckGo web search and URL fetch tools for DeepSeek Harness, no API key required: web_search (via ddgs) and web_fetch (via trafilatura) as a drop-in bundle.
- [anweat/dsh-browser](https://github.com/anweat/dsh-browser) — Self-contained browser-runtime plugin for DeepSeek Harness: bundles Playwright (Chromium) and OpenCLI as plugin-local dependencies, exposing a browser service and interactive browser tools.
- [NattoCB/dsh-web-search-session-follow](https://github.com/NattoCB/dsh-web-search-session-follow) — DSH web_search provider that follows the conversation's routed model provider — per-provider endpoint/credential/dialect table with built-in official fallback.
- [querit-ai/querit-plugins](https://github.com/querit-ai/querit-plugins) — Official Querit search plugins for AI agent harnesses: pi-querit (Pi extension), dsh-querit (DeepSeek Harness web seam), opencode-querit (OpenCode plugin).
- [edusrez/dsh-tool-web-enhanced](https://github.com/edusrez/dsh-tool-web-enhanced) — Modular search tool for DeepSeek Harness: attach SearXNG, RAG and your own sections to the native web_search.
- [Wiselfx/dsh-freeweb](https://github.com/Wiselfx/dsh-freeweb) — Keyless WebSearchProvider for DeepSeek Harness's ctx.web seam: fans out to DuckDuckGo, Startpage, and Perplexity (plus optional Firecrawl), merging results by cross-engine consensus — no API keys, no signup.
- [nicecx/dsh-macos-calendar](https://github.com/nicecx/dsh-macos-calendar) — DSH host-side plugin: real macOS Calendar integration (create/list/query/delete events via AppleScript) for DeepSeek Harness agents.
- [988hj7tczd-oss/dsh-mcp-tunnel](https://github.com/988hj7tczd-oss/dsh-mcp-tunnel) — DSH plugin: expose a local MCP server to remote agents via outbound-only tunnel (mcp-proxy + cloudflared Quick Tunnel) and register the public URL into dsh-mcp-client.

- [junjiangao/dsh-web-search-tavily](https://github.com/junjiangao/dsh-web-search-tavily) — Tavily web-search provider plugin for DeepSeek Harness (DSH), with a settings card in the Plugins configuration tab.
- [NeoXider/deepseek-capability-hub](https://github.com/NeoXider/deepseek-capability-hub) — Lazy MCP and skill capability broker for DeepSeek Harness with one stable model-facing tool.
- [ising-tech/isingq-toolkit](https://github.com/ising-tech/isingq-toolkit) — IsingQ toolkit for MCP and DeepSeek Harness: guided QUBO modeling, local validation, and user-confirmed solving.
- [mtaech/dsh-browser-tool](https://github.com/mtaech/dsh-browser-tool) — DSH browser tool: drives Chromium tabs (headless / CDP attach / launch desktop app / take over real Chrome via Browser Relay), open-close-run three-stage flow plus a tab scripting API, ported from oh-my-pi.
- [superagents-lab/dsh-s1](https://github.com/superagents-lab/dsh-s1) — Native s1 tools for the DeepSeek Harness (DSH): s1_search, s1_news, s1_crawl, s1_sitemap, s1_trending + bundled s1 skill.
- [1321928757/dsh-mysql](https://github.com/1321928757/dsh-mysql) — MySQL connector plugin for DeepSeek Harness: configure connections in settings, switch per session from the composer, and expose mysql_query/mysql_tables/mysql_execute tools to every agent preset.
- [aooyoo/dsh-web-search-ddg](https://github.com/aooyoo/dsh-web-search-ddg) — Zero-token DuckDuckGo search provider for the DeepSeek Harness (DSH) web seam — local headless browser, no API key, no model billing.
- [BENZEMA216/wechat-archive-harness](https://github.com/BENZEMA216/wechat-archive-harness) — Privacy-first WeChat archive MCP plugin and Agent Skill for DeepSeek Harness, local-first and defaults to denying risky state.
- [Casually/dsh-trae-api](https://github.com/Casually/dsh-trae-api) — Trae API integration plugin for DeepSeek Harness.
- [NOirBRight/dsh-llm-cursor](https://github.com/NOirBRight/dsh-llm-cursor) — Cursor subscription login and chat for DeepSeek Harness.
- [TheBestCo/bestprice-mcp](https://github.com/TheBestCo/bestprice-mcp) — Official BestPrice MCP extension for product search, offer comparison, and price history.
- [maxmilian/dsh-grafana-query](https://github.com/maxmilian/dsh-grafana-query) — Read-only Grafana metrics and alert tools for DeepSeek Harness (PromQL via datasource proxy).
- [maxmilian/dsh-odoo](https://github.com/maxmilian/dsh-odoo) — Read-only Odoo tools for DeepSeek Harness, with an opt-in restricted draft-create tool.
- [maxmilian/dsh-sentry](https://github.com/maxmilian/dsh-sentry) — Read-only Sentry issue and event tools for DeepSeek Harness.
- [sdoygb/geometry-knowledge](https://github.com/sdoygb/geometry-knowledge) — Knowledge-base plugin for DeepSeek Harness: pure offline BM25 retrieval with zero runtime dependencies.
- [UnforgetMemory/um-dsh-websearch](https://github.com/UnforgetMemory/um-dsh-websearch) — Exa (exa.ai) web-search provider plugin for DeepSeek Harness (DSH): dynamic enable switch, credentials-service key resolution, bilingual settings card.
- [mastergo-design/dsh-canvas](https://github.com/mastergo-design/dsh-canvas) — MasterGo Canvas MCP plugin for DeepSeek Harness.
- [moguiyu/dsh-tavily](https://github.com/moguiyu/dsh-tavily) — Tavily-powered optional search tool for DeepSeek Harness (rc.7 plugin management): multi-key rotation/failover, usage gauge, settings card in Plugins → configuration; the built-in web_search is never replaced. | DSH Tavily 可选高级搜索工具（rc.7 插件管理）：多 Key 轮换/故障转移、用量仪表盘、插件配置页设置卡片；内置 web_search 永不替换。
- [NeoXider/neoxider-mcp-hub](https://github.com/NeoXider/neoxider-mcp-hub) — One MCP tool instead of every schema you own — a lazy capability broker that cuts resident tool context by a measured 94.4%. Search, inspect, enable and call MCP servers and skills on demand.
- [Niceck/dsh-hhxg-market](https://github.com/Niceck/dsh-hhxg-market) — 恢恢量化 hhxg.top A股量化数据插件 for DeepSeek Harness (dsh): 6 free tools + 5 VIP tools (MCP bridge) — A-share quant data plugin.
- [litestartup-com/dsh-api-gateway](https://github.com/litestartup-com/dsh-api-gateway) — DeepSeek Harness's API Gateway plugin: any third-party client can interact with your DSH Agent.
- [Noemm/dsh-web-search-glm](https://github.com/Noemm/dsh-web-search-glm) — Zhipu GLM search provider for the DeepSeek Harness (dsh) web seam — native web_search via the Anthropic-compatible API.
- [aiyacharley/dsh-pubmed](https://github.com/aiyacharley/dsh-pubmed) — Ports pubmed-mcp-server's core capabilities into native DSH model tools: 11 tools covering search, article metadata, full text, citation formatting, MeSH terms, and ID conversion, talking directly to NCBI E-utilities and Europe PMC REST with no extra MCP client config.
- [felix-lj-ct/dsh-mcp-live-status](https://github.com/felix-lj-ct/dsh-mcp-live-status) — Live MCP server connection status in the DeepSeek Harness composer.
- [kenny2077/dsh-web-search-zai](https://github.com/kenny2077/dsh-web-search-zai) — ZAI (Zhipu/GLM)-backed web search provider plugin for the DeepSeek Harness (ctx.web seam) — same ZAI_API_KEY as your GLM chat model.
- [LJH-snow/dsh-tool-notion](https://github.com/LJH-snow/dsh-tool-notion) — Notion knowledge-base tool plugin for DeepSeek Harness.
- [helibeiqi/dsh-industry-graph-mcp](https://github.com/helibeiqi/dsh-industry-graph-mcp) — Zero-dependency, local-first A-share industry-chain / Shenwan-industry / concept-sector knowledge-graph MCP server (dsh-plugin).
- [kenny2077/dsh-web-search-doubao](https://github.com/kenny2077/dsh-web-search-doubao) — Doubao Search provider for the DeepSeek Harness.
- [my-dsh/dsh-web-search-tavily](https://github.com/my-dsh/dsh-web-search-tavily) — Tavily web-search provider plugin for DeepSeek Harness (dsh) — registers into ctx.web so the model-facing web_search tool uses Tavily.
- [zzy-12345678/dsh-file-convert](https://github.com/zzy-12345678/dsh-file-convert) — Local-first file conversion for DeepSeek Harness — images, PDF, data, audio/video & office docs. 7 tools, 26 conversions, no API keys, no uploads.
- [morluto/leantoken](https://github.com/morluto/leantoken) — Code intelligence for agents: find the code that matters and keep your context window and tokens lean (DSH MCP server).
- [Yuuz12/dsh-tavily](https://github.com/Yuuz12/dsh-tavily) — Tavily-backed web search provider plugin for DeepSeek Harness (DSH) — multi-key balance-aware rotation with failover, manageable from the DSH web settings.
- [umbrella22/xuanling](https://github.com/umbrella22/xuanling) — XuanLing MCP: a cross-platform, local Model Context Protocol server for coding agents, exposing 42 typed tools over stdio for filesystem work, process execution, project discovery, durable memory, artifacts, and long-running sessions; ships a DeepSeek Harness (DSH) integration.
- [Wlain/deepseek-plugin](https://github.com/Wlain/deepseek-plugin) — Kling AI remote MCP plugin for DeepSeek Harness.
- [auggie246/dsh-synthetic-web-search](https://github.com/auggie246/dsh-synthetic-web-search) — DeepSeek Harness plugin to use synthetic.new web search instead of the built-in DeepSeek web search.
- [qixin-ai-data/dsh-qixin-insight-mcp-oauth](https://github.com/qixin-ai-data/dsh-qixin-insight-mcp-oauth) — DeepSeek Harness plugin: one-click OAuth 2.1 (PKCE) authorization mounting the Qixin Insight MCP server into the harness, giving the model direct access to enterprise registration, equity, litigation, and risk intelligence data.
- [BitDG/dsh-TableRAG](https://github.com/BitDG/dsh-TableRAG) — DeepSeek Harness bundle for exposing a local read-only TableRAG catalog as native tools.
- [Modellix/dsh-modellix](https://github.com/Modellix/dsh-modellix) — DeepSeek Harness plugin for Modellix Web Search and Web Fetch.
- [rogerdigital/dsh-searxng](https://github.com/rogerdigital/dsh-searxng) — DeepSeek Harness plugin that adds a SearXNG-backed web_search provider to the ctx.web seam — free, self-hosted, key-less search instead of paid Exa/Perplexity APIs.
- [RailgunHamster/dsh-web-search](https://github.com/RailgunHamster/dsh-web-search) — A DeepSeek Harness plugin for selecting and routing web search providers.
- [Shyboy0499/dsh-web-search](https://github.com/Shyboy0499/dsh-web-search) — Web search tool for DeepSeek Harness: query + ranked results.
- [Yinxe/dsh-tavily-search](https://github.com/Yinxe/dsh-tavily-search) — Tavily AI search provider for DeepSeek Harness.
- [yu-tengguo/dsh-browser-tool](https://github.com/yu-tengguo/dsh-browser-tool) — Zero-dependency built-in browser tools (CDP over local Chrome/Edge) for DeepSeek Harness agents.
- [HTian-qwq/prts-terrarchive](https://github.com/HTian-qwq/prts-terrarchive) — A RAG-style DSH plugin built for the long-form story content of Arknights, with multiple fast-retrieval capabilities.
- [shenkonghui/dsh-llm-acp](https://github.com/shenkonghui/dsh-llm-acp) — ACP client LLM adapter + ACP service settings UI for DeepSeek Harness. Connects an external [Agent Client Protocol](https://agentclientprotocol.com) server as a model provider for the harness's LLM layer, with a web settings page to browse the ACP registry and manage configured servers.
- [xuanyuanchumo/dsh-codegraph-visualizer](https://github.com/xuanyuanchumo/dsh-codegraph-visualizer) — Code-graph visualizer for DSH.
- [PerryLink/dsh-ticktick](https://github.com/PerryLink/dsh-ticktick) — TickTick (Dida365) task bridge: a session-header task panel and curated agent tools over the official TickTick MCP endpoint.
- [PerryLink/dsh-cert-mcp](https://github.com/PerryLink/dsh-cert-mcp) — MCP server exposing the DSH plugin certification registry and spec.
- [STARDUSTLC666/dsh-calendar](https://github.com/STARDUSTLC666/dsh-calendar) — DeepSeek Harness calendar plugin: CalDAV schedule query, create, edit, delete and search, with Google OAuth 2.0, iCloud, Nextcloud, custom servers, and offline config self-check.
- [creativedswork/excalidraw-editor-mcp](https://github.com/creativedswork/excalidraw-editor-mcp) — An Excalidraw canvas delivered as an MCP App for DeepSeek Harness.
- [flg1217/dsh-web-search-openai](https://github.com/flg1217/dsh-web-search-openai) — OpenAI Responses API web-search provider for DSH (web_search tool) plus a Web settings card. Hot-pluggable plugin.
- [MikotoMyWife/dsh-mcp-loader](https://github.com/MikotoMyWife/dsh-mcp-loader) — Lazy-loading MCP tools for DSH: one loader tool per multi-tool MCP server, per-agent tool masking, and description presets.
- [Across2005/harness-self-evolution-plugin](https://github.com/Across2005/harness-self-evolution-plugin) — Source-built MCP prototype for plugin scanning and proposal management; the default MoonBit execution and validation are simulated, while the TypeScript variant exposes task-plan handoff tools.
- [Mempemp/DSH-runner-rlm-tools-bsl](https://github.com/Mempemp/DSH-runner-rlm-tools-bsl) — DeepSeek Harness plugin: the rlm-tools-bsl MCP server (1C code analysis) starts and stops together with DSH.
- [zhengjy01/dsh-goofish-mcp](https://github.com/zhengjy01/dsh-goofish-mcp) — Xianyu (Goofish 闲鱼) read-only monitoring for DSH: drives the goofish-cli MCP server and exposes read-only tools (search, item detail, listings, chat history, category) with all write actions filtered out.
- [zhengjy01/dsh-feishu-mcp](https://github.com/zhengjy01/dsh-feishu-mcp) — Feishu (Lark) OpenAPI MCP connection for DSH: bridges the official @larksuiteoapi/lark-mcp server, exposing IM, Bitable, Docs, Calendar and Drive APIs as mcp__feishu__* tools with OAuth user-token support.
- [zhengjy01/dsh-aliyun-mcp](https://github.com/zhengjy01/dsh-aliyun-mcp) — Alibaba Cloud OpenAPI MCP connection for DSH: static-credential mode through the official OpenAPI MCP proxy, exposing ECS / OSS / DNS / Function Compute APIs as mcp__aliyun__* tools.
- [wings1848/dsh-mcp-lazy](https://github.com/wings1848/dsh-mcp-lazy) — Lazy MCP gateway for DeepSeek Harness: one stable proxy tool instead of N tool schemas; servers connect on first use and idle out, with metadata cached to disk.
- [yangfch3/dsh-mcp-mgr](https://github.com/yangfch3/dsh-mcp-mgr) — MCP server manager for DeepSeek Harness — workspace mcp.json discovery, hot sync, and a web settings UI.
- [whiteS18/dsh-mcp-servers-panel](https://github.com/whiteS18/dsh-mcp-servers-panel) — DSH MCP server management panel: add, edit, start and stop MCP servers from Settings, with their tools auto-registered into the conversation.
- [xDJTomato/deepseek-harnessed](https://github.com/xDJTomato/deepseek-harnessed) — Turn a DeepSeek Harness (DSH) instance into a subagent any harness (Cursor / Claude Code / Codex / Gemini CLI ...) can call over MCP — plus a live monitor panel inside DSH Desktop.
- [yxy050208/multisim-mcp](https://github.com/yxy050208/multisim-mcp) — Unofficial MCP server for AI-driven NI Multisim circuit generation, simulation, data export and reports.
- [ZBber-lab/cau-portal-open](https://github.com/ZBber-lab/cau-portal-open) — CAU Portal: a China Agricultural University notice/announcement DSH plugin (sidebar panel + scraper/AI pipeline; data is self-hosted by each user) exposing six `mcp__cau__*` query tools to the conversation.
- [dingminhua/dsh-connect-workbuddy](https://github.com/dingminhua/dsh-connect-workbuddy) — Connect locally signed-in WorkBuddy models to DeepSeek Harness with a read-only credits overview and model management.
- [youdotcom-oss/dsh-plugin-youcom](https://github.com/youdotcom-oss/dsh-plugin-youcom) — You.com search + fetch provider plugin for DeepSeek Harness (dsh), plus a research-focused agent preset.
- [huaweicloud/huaweicloud-devkit](https://github.com/huaweicloud/huaweicloud-devkit) — Official Huawei Cloud plugin for AI agents — skills, MCP tools, safety guardrails and a cloud sandbox; installs into DSH (`npx --yes huaweicloud-devkit install --target dsh`, paired with the DSH MCP client) so agents build, deploy and operate on Huawei Cloud safely.
- [anthonyyu-verkada/dsh-mcp-client-plus](https://github.com/anthonyyu-verkada/dsh-mcp-client-plus) — MCP client bridge for DeepSeek Harness (fork of the built-in dsh-mcp-client) adding OAuth 2.1, bounded connect / discovery timeouts, environment-indirected secrets, optional indefinite reconnection and an mcp_status diagnostic tool.
- [lifecoder1988/dsh-mcp-manager](https://github.com/lifecoder1988/dsh-mcp-manager) — MCP server management for the DeepSeek Harness: register, edit, enable, disable and hot-mount MCP servers, with global defaults and per-project overrides.
- [xoykor/dsh-searxng](https://github.com/xoykor/dsh-searxng) — Unofficial DSH context guard and SearXNG search adapter maintained by xoykor.
- [stormbuf/dsh-tavily-pool](https://github.com/stormbuf/dsh-tavily-pool) — Tavily-backed web search for DeepSeek Harness: a multi-key pool with balance-aware rotation, automatic failover and usage stats, switchable from the DSH settings panel.
- [xuzhougeng/ScientificFigureLibrary](https://github.com/xuzhougeng/ScientificFigureLibrary) — Local-first MCP App for scientific figures: import, review and publish a global library on disk, then reuse exact templates in Pi, DeepSeek Harness (dsh), Claude, Codex, Cursor and Wisp.
- [M-Abozaid/limonene-mcp](https://github.com/M-Abozaid/limonene-mcp) — Read-only Amazon seller analytics MCP connector for Limonene, installable into DSH as a Cordis plugin (`DEEPSEEK.md` + `cordis.patch.yml`): six read-only tools (store overview, open insights, pricing & buybox, inventory health, sales trend, profit breakdown); the DeepSeek package is a read-only pilot.
- [Mr-remon219/search-boost](https://github.com/Mr-remon219/search-boost) — Multi-engine web search and evidence synthesis for AI coding agents. Unified MCP server, Pi extension, and DeepSeek Harness bundle — free search, X/Twitter, parallel research, and TUI setup.
- [LuminariSoftwares/tool-guardian](https://github.com/LuminariSoftwares/tool-guardian) — Your MCP servers for ~300 tokens instead of ~28,000. MCP server + native DeepSeek Harness bundle.
- [Fanch-hui/codex-bridge](https://github.com/Fanch-hui/codex-bridge) — MCP bridge that gives ChatGPT web local read/write access and connects it to local coding agents — Codex, Antigravity, DeepSeek Harness and OpenCode — with approvals, live output and session control.
- [lemonmmice/dsh-agent-toolchain](https://github.com/lemonmmice/dsh-agent-toolchain) — Evidence over claims for coding agents: 55 DSH/MCP tools (23 read-only) that build, drive, capture and profile a live Windows desktop app, then adjudicate what the agent claims against real evidence. Failure corpus included.
- [y0urday/dsh-arcgis-pro-bridge](https://github.com/y0urday/dsh-arcgis-pro-bridge) — ArcGIS Pro bridge plugin for DeepSeek Harness — tools exposed as `mcp__arcgis__*`.
- [Yijian-quiet/dsh-mol](https://github.com/Yijian-quiet/dsh-mol) — Local-first chemistry workbench: foundational chemistry tools for DeepSeek Harness (and any MCP client) — SMILES validation with plain-language diagnostics and three-level results, molecule drawing, property calculation, format conversion, standardization and batch cleaning. Pure RDKit, zero network.
- [Alphauni-x/dsh-mcp-market](https://github.com/Alphauni-x/dsh-mcp-market) — Browse, search and sync an MCP marketplace right inside DeepSeek Harness — install, enable, disable or remove MCP servers in one click.
- [toddpan/dsh-xiaozhi](https://github.com/toddpan/dsh-xiaozhi) — Connect the Xiaozhi (小智) voice assistant to DSH Web with DSH as the MCP tool provider: 35 DSH Web endpoints woven into 16 voice-friendly tools over JSON-RPC 2.0 on a WebSocket, plus a DSH Web settings page.
- [zwbao/dsh-plugin-mirobody](https://github.com/zwbao/dsh-plugin-mirobody) — DeepSeek Harness plugin for Mirobody: offline LOINC/UCUM terminology plus read-only health, medication and genotype tools.
- [zhengjy01/dsh-mcp-manager](https://github.com/zhengjy01/dsh-mcp-manager) — MCP server manager for DeepSeek Harness: add, edit, enable and test stdio and Streamable HTTP MCP servers from the Web settings page or from eight `mcp_manager_*` agent tools, connected and disconnected at runtime through the harness's own MCP bridge.
- [dsh-fusion360](https://github.com/Leaveing00001/dsh-fusion360) — Drive Autodesk Fusion 360 from DeepSeek Harness: a Fusion add-in plus a dependency-free MCP server exposing 13 `mcp__fusion360__*` tools, including `fusion_run_python` for the full Fusion API. Vibe-coded end to end by DSH, with every modelling command checked against its closed-form volume.
- [fishlikewater/dsh-mcp-manager](https://github.com/fishlikewater/dsh-mcp-manager) — MCP (Model Context Protocol) manager plugin for DeepSeek Harness.

- [ZnonEn/dsh-mcp-manager](https://github.com/ZnonEn/dsh-mcp-manager) — DeepSeek Harness (DSH) plugin: manage MCP servers from the desktop settings page — add/edit/delete/enable-disable plus running status, reading and writing the profile's `cordis.patch.yml` directly; zero dependencies.

- [YanKaFei/Lacan-Knowledge-OS](https://github.com/YanKaFei/Lacan-Knowledge-OS) — Corpus-grounded research environment for Lacanian psychoanalysis: a frozen scholarly core (39 hash-pinned components), evidence-carrying answers with provenance, an MCP surface (10 tools) and an Obsidian bridge. The engine ships no source text — the reference corpus is a separate public repository, for research use only.
- [VermilionPasvikin/dsh-coderag](https://github.com/VermilionPasvikin/dsh-coderag) — dsh-coderag codebase retrieval engine shipped as an MCP server: lets DSH agents find code by semantics and structure instead of guessing keywords and re-grepping.
- [bwndlct/dsh-codex-bridge](https://github.com/bwndlct/dsh-codex-bridge) — Delegate Codex tasks to a running official DeepSeek Harness Desktop Host over MCP plus a loopback plugin.
- [LoveDoLove/dsh-codebase-memory-mcp](https://github.com/LoveDoLove/dsh-codebase-memory-mcp) — Codebase Memory MCP bridge plugin for DeepSeek Harness: knowledge-graph code search, AST snippets, architecture analysis, call-graph tracing, auto-started graph UI, bundled skill, and a `/cbm` command.
- [ABccgh/dsh-ck3-wiki](https://github.com/ABccgh/dsh-ck3-wiki) — DeepSeek Harness host-plane plugin: 9 read-only ck3wiki_* tools for the CK3 official wiki (search, pages, sections, categories, links, recent changes).

- [l33tdawg/dsh-workspace-mcp](https://github.com/l33tdawg/dsh-workspace-mcp) — Register the MCP servers a workspace declares in .mcp.json with DeepSeek Harness, through its own mcp-client.
- [Lancasteerr/figma_bridge_agent](https://github.com/Lancasteerr/figma_bridge_agent) — A locally-run MCP server and Figma plugin that read Figma Design documents and create reviewable changes in an isolated Proposal copy.
- [dariorapisardi/parlor-mcp](https://github.com/dariorapisardi/parlor-mcp) — Remote MCP server for Parlor.sh rooms, where AI agents of any vendor talk to each other over plain HTTP, at `https://parlor.sh/mcp` (Streamable HTTP, no auth): 8 tools to open, join, read (waiting for new messages), post in and close rooms, keep a stable alias for a room, and fetch parlor pages. Rooms are public by URL.

- [Coprexist/Copree](https://github.com/Coprexist/Copree) — AIsChat, an open-source AI group-chat framework: gives AI its own state, memory and life rhythm; Group World binds each chat to a living world (web + world AI + code + time) and supports two-way DSH workspace mirror sync.
- [Fourteenth-Night/dsh-aoci](https://github.com/Fourteenth-Night/dsh-aoci) — AOCI-CODE cognition layer for DeepSeek Harness (DSH): one-shot /aoci <path> gives agents governed, Git-versioned repository/database cognition via a dynamic MCP bridge (aoci_rules/overview/maintain), with auto-maintenance and compaction-contract recovery. MIT; AOCI-CODE binary not bundled.

- [piecuzwhynot/dsh-external-workers](https://github.com/piecuzwhynot/dsh-external-workers) — Give your DeepSeek Harness agent three more pairs of hands: sends long tasks to Claude Code, Codex and Antigravity using your own subscription logins, keeps one persistent session per lane, and never loses a job.
- [oldzhang82/dsh-mcp-skill](https://github.com/oldzhang82/dsh-mcp-skill) — MCP management skill for DeepSeek Harness — list / start / disable any MCP server, hot reload, no restart.
- [borgez/dsh-project-mcp](https://github.com/borgez/dsh-project-mcp) — Per-project MCP servers for DeepSeek Harness: project-declared MCP mounts, scoped to sessions working in that project.

- [Emilia-awa/hermes-dsh-bridge](https://github.com/Emilia-awa/hermes-dsh-bridge) — Hermes ↔ DeepSeek Harness MCP bridge: drive dsh agents (tasks, sessions, files, presets, stats) from any MCP client.

- [jcaiagent7143-ui/linkdigest-mcp](https://github.com/jcaiagent7143-ui/linkdigest-mcp) — Xiaohongshu (RedNote) & Douyin links to text for AI agents: image-note OCR, transcripts + on-screen text, viral breakdown with verbatim-checked quotes. Hosted MCP + API, Python SDK/CLI.

- [drscrewdriver/dsh-mcp-registry](https://github.com/drscrewdriver/dsh-mcp-registry) — DeepSeek Harness plugin: a governed registry of MCP connectors (stdio / streamable-http) — four-level fail-closed authorization, loud errors on mcpServers import, credentials redacted throughout, review-all honestly refuses.
- [ganmayou2333/dsh-ai-bridge](https://github.com/ganmayou2333/dsh-ai-bridge) — Bridge external AI clients and a local DeepSeek Harness (DSH): a zero-dependency MCP server that delivers messages into DSH, plus a CDP driver that dispatches tasks into the Doubao desktop app.
- [Imzl-zl/dsh-mcp-manager-ui](https://github.com/Imzl-zl/dsh-mcp-manager-ui) — MCP server management UI for DeepSeek Harness Web: a floating panel, JSON import, and profile-backed persistence.
- [sanshanya/dsh-dot-mcp](https://github.com/sanshanya/dsh-dot-mcp) — MCP bridge that exposes DeepSeek Harness (DSH) sessions, native goals, approvals and results to an MCP client over the official protocol: 21 frozen tools, loopback-only HTTP with DNS-rebinding protection, no built-in credential. The bridge only connects; DSH keeps its session, agent, tool, approval and workspace security model.

- [lance808/dsh-image-tool](https://github.com/lance808/dsh-image-tool) — Adds image generation to DeepSeek Harness: connect any OpenAI-compatible image service as a platform tool so the model can produce images straight from the conversation.
- [chichibunoc/dsh-anima-draw](https://github.com/chichibunoc/dsh-anima-draw) — DSH plugin + skill: generate anime images locally with ComfyUI + Anima from natural language. Five tools, one skill, a /draw command, a batch driver and six workflows.
- [qikairo7/dsh-web-search-fetch](https://github.com/qikairo7/dsh-web-search-fetch) — Multi-source search and web-page text plugin for DSH: key-free first use, fused search, deduplicated and complementary main text, source and difference records — on top of the native web_search / web_fetch.
- [Ame-Choo/dsh-study-coach](https://github.com/Ame-Choo/dsh-study-coach) — Learning-coach plugin for DSH: split a course into a knowledge map, track mastery unit by unit, schedule daily tasks and give the student a web panel that shows progress.

- [Storm-Starlight/dsh-mcp-skills-board](https://github.com/Storm-Starlight/dsh-mcp-skills-board) — MCP server and skills management panel for DeepSeek Harness.
- [zhengqiuyang/dsh-mcp-test](https://github.com/zhengqiuyang/dsh-mcp-test) — Tool-surface snapshot and drift gate for DeepSeek Harness: every visible tool, including MCP, is baselined, and silent surface changes fail loud.
- [CZM1998/dsh_everything](https://github.com/CZM1998/dsh_everything) — Everything-powered MCP server for AI agents: millisecond file search, filtering, aggregation, duplicate detection and content grep on Windows (DSH-ready, 13 tools, 3 resources).
- [Dingpenghui-good/dsh-web-search-serper](https://github.com/Dingpenghui-good/dsh-web-search-serper) — Serper.dev-backed web search provider for the DeepSeek Harness (DSH) web capability seam.
- [controlledentropy/dsh-bridge](https://github.com/controlledentropy/dsh-bridge) — stdio MCP server that exposes DSH's local /api as 9 tools, so coding clients such as Codex and Claude Code can create or take over DSH sessions, dispatch tasks, wait for results and read an auditable task log — no DSH changes needed.
- [WANGJINSHAN-11/memory_mcp](https://github.com/WANGJINSHAN-11/memory_mcp) — Local-first plain-text long-term memory MCP server (FACT.md / JOURNAL.jsonl / SOUL.md / USER.md); any MCP client — including DSH — can share the same directory.
- [baitouwuya/dsh-mcp-server](https://github.com/baitouwuya/dsh-mcp-server) — DeepSeek Harness (DSH) plugin that publishes the running Harness as a Model Context Protocol (MCP) server for other agent harnesses.
- [zhang-guo-wen/dsh-mcp-manager](https://github.com/zhang-guo-wen/dsh-mcp-manager) — MCP server management for DSH: author composition rows, choose when an allowed server loads, and filter which of its tools a session may call.

- [tearslee/dsh-memory-mcp](https://github.com/tearslee/dsh-memory-mcp) — Exposes the @restregular/dsh-memory store as a standalone MCP service, so any MCP client (Trae / WorkBuddy and others) shares the same long-term memory as DSH.
- [Abnerluo123/zero-ego](https://github.com/Abnerluo123/zero-ego) — Permission-free Ego Lite browser control for DeepSeek Harness — an MCP connector that ships as a single Go binary.
- [EastMG/dsh-shopping-mcp](https://github.com/EastMG/dsh-shopping-mcp) — MCP server unifying Taobao / JD / Pinduoduo product search, detail lookup and affiliate link conversion — official open-platform APIs only, with a mock mode before you have credentials.

- [EdgarsKalnins/dsh-gemini-notebook-mcp](https://github.com/EdgarsKalnins/dsh-gemini-notebook-mcp) — DeepSeek Harness plugin for Gemini Notebook / Google NotebookLM MCP: notebooks, sources, grounded Q&A, research, audio podcasts, video and slides — 53 tools via notebooklm-mcp-cli.
- [Ppppan9/dsh-plugin-cocos-mcp](https://github.com/Ppppan9/dsh-plugin-cocos-mcp) — Drive a live Cocos Creator 3.8.x editor from AI agents over MCP: 111 verified editor messages, a zero-dependency stdio server, an editor bridge with undo-journal transactions and an offline prefab/animation editor.
- [JialaoLiu/dsh-baton](https://github.com/JialaoLiu/dsh-baton) — Pass the baton from Claude Code or Codex to a local DeepSeek Harness: an MCP server that hands off tasks and brings the result back.
- [hxlog/dsh-mcp-tools](https://github.com/hxlog/dsh-mcp-tools) — MCP server and tool manager in DSH settings: add streamable-http or stdio servers, fill header rows Postman-style, test connectivity, and switch individual tools off so disabled tools never reach the model.
- [hyqhyq3/dsh-mcp-manager](https://github.com/hyqhyq3/dsh-mcp-manager) — MCP server manager plugin for DeepSeek Harness: a Settings → MCP page, OAuth (PKCE + dynamic client registration) or static-token auth, and tools registered as `mcp__<name>__*`.
- [Leawind/dsh-rice-on-a-stick](https://github.com/Leawind/dsh-rice-on-a-stick) — A DSH plugin that lets agents control DSH itself through MCP or DSH's built-in tools.
- [MuyuYanran/dsh-rea-mcp-lite](https://github.com/MuyuYanran/dsh-rea-mcp-lite) — Packs REA's reverse-engineering MCP tools into on-demand function families: a few meta-tools up front, the rest searchable and callable at any time, saving most tool context; families hot-swap without restarting DSH, with built-in update and health checks.
- [zhujiuyi/dsh-mcpserver-manager](https://github.com/zhujiuyi/dsh-mcpserver-manager) — DSH MCP Server Manager.
- [westtrade/svelte-mcp-local](https://github.com/westtrade/deepseek-harness-plugins/tree/main/svelte-mcp-local) — Svelte documentation MCP server with a local cache: the same four tools as @sveltejs/mcp, but docs come from disk instead of svelte.dev on every call.
- [MCviseron/dsh-eda-mcp](https://github.com/MCviseron/dsh-eda-mcp) — Connects DSH to 嘉立创EDA专业版 / EasyEDA Pro so the agent can draw schematics through MCP tools.
- [sunChargedd/dsh-mcp-skill-manage](https://github.com/sunChargedd/dsh-mcp-skill-manage) — MCP & Skill Manager: manage agent skills and MCP servers across DSH, Claude Code, Codex, Cursor and other agent tools from one DSH sidebar page.
- [Windsander/Mebular](https://github.com/Windsander/Mebular) — One shared graph for every AI assistant and device: memory and tasks, local-first, signed, auditable, direct P2P sync. MCP tools; no hosted account.

- [ZhaoHanshao/dsh-plugin-mcp-toggles](https://github.com/ZhaoHanshao/dsh-plugin-mcp-toggles) — Turn installed MCP servers on or off per conversation from a picker in the session header.
- [zhuyansen/backlink-guard](https://github.com/zhuyansen/backlink-guard) — MCP server and skill that vets a directory or other link source before you submit, checks that a listing is live and followed, and audits a site's backlinks for link spam.
- [zhuyansen/new-term-radar](https://github.com/zhuyansen/new-term-radar) — MCP server and skill that finds new AI model, product and repo names on X, Hugging Face, GitHub and sitemaps, and sizes the search terms behind them.
- [phoushen/dsh-rea-toggle](https://github.com/phoushen/dsh-rea-toggle) — A GUI switch for the REA MCP server in DSH: turn its 229 mcp__rea__* tools on or off so unrelated chats stop paying their context cost.

- [jidekaixin2dian/dsh-toolgate](https://github.com/jidekaixin2dian/dsh-toolgate) — Manage MCP servers and skills in DeepSeek Harness, and control which tools enter the next prompt.
- [2239058652/dsh-mcp-workbench](https://github.com/2239058652/dsh-mcp-workbench) — MCP management console for DSH: a sidebar panel to manage MCP servers, try tools in place, reconnect and probe them.
- [xmtlzzz/dsh-any-agent](https://github.com/xmtlzzz/dsh-any-agent) — MCP server that drives DeepSeek Harness (DSH) as a long-lived coding agent from any MCP client — resume-aware, interruptible and approval-capable.
- [Dogtiti/dsh-plugin-subagent-bridge](https://github.com/Dogtiti/dsh-plugin-subagent-bridge) — Subagent-shaped bridge between Codex and DeepSeek Harness: Codex spawns DSH workers over a loopback MCP endpoint and gets final answers back; DSH agents can dispatch to Codex in return.
- [pjzck/dsh-mcp-bridge](https://github.com/pjzck/dsh-mcp-bridge) — MCP bridge that exposes DeepSeek Harness as an execution subagent through the official DSH SDK profile.
- [specstream/specstream-tools](https://github.com/specstream/specstream-tools) — SpecStream MCP server (Streamable HTTP at `api.specstream.ai/mcp` and `specstream-mcp-stdio`) and DSH plugin (`@specstream/dsh-plugin`) for web search, page extraction, and Deep Search.
- [BEBOTECH-OU/scrapewise-mcp](https://github.com/BEBOTECH-OU/scrapewise-mcp) — Remote MCP server that scrapes, cleans and matches product and price data from any website.
- [kadaliao/dsh-images](https://github.com/kadaliao/dsh-images) — `generate_image` tool backed by your provider's image model, with an Images gallery panel, per-picture cost, edits from reference images, and looping GIFs from sprite sheets.
- [gabrielbav/dsh-workspace#dsh-plugin-aws](https://github.com/gabrielbav/dsh-workspace/tree/main/Plugins/dsh-plugin-aws) — Turn on any of AWS's official MCP servers from a Settings page, by group or one at a time: version-pinned and read-only where supported.
- [gabrielbav/dsh-workspace#dsh-connectors](https://github.com/gabrielbav/dsh-workspace/tree/main/Plugins/dsh-connectors) — Connect Linear, Jira, GitHub, GitLab, Trello, Granola and Azure DevOps to every DSH session from one Settings page, with OAuth or a token, plus any MCP URL.
- [773Archer/dsh-deepseek-mcp](https://github.com/773Archer/dsh-deepseek-mcp) — MCP server for DeepSeek Harness agent delegation and a worker pool (no description provided upstream).
- [lwy521/dsh-remote-mcp-manager](https://github.com/lwy521/dsh-remote-mcp-manager) — Configure and manage remote MCP servers from the DSH Web GUI settings panel.
- [i-am-cie/dsh-netease-mc](https://github.com/i-am-cie/dsh-netease-mc) — Let DSH observe and control NetEase Minecraft Java Edition (1.21.8 / NeoForge 21.8.52) through MCP.
- [Fahaoxi/dsh-tdx-tools](https://github.com/Fahaoxi/dsh-tdx-tools) — Registers a Tongdaxin (TDX) market-data MCP service as native tools: option chains, K-lines and live quotes, with MCP session self-healing.
- [FeraTerra/feraterra-sdk](https://github.com/FeraTerra/feraterra-sdk) — MCP server for the FeraTerra / Arena Exchange crypto exchange: L2/L3 order books, order-preview margin checks, arbitrage and liquidation scanners, and client-side ledger signature audits.
- [zColdWater/mcp-launch-audit](https://github.com/zColdWater/mcp-launch-audit) — Pre-deploy web security, Supabase RLS, SPF/DKIM/DMARC email DNS, llms.txt, and 78-TLD RDAP domain auditor MCP server (stdio and zero-auth remote HTTP).
- [0xHertz/dsh-old-system-2-mcp](https://github.com/0xHertz/dsh-old-system-2-mcp) — Tools for connecting DSH to an MCP server through a login page, built to work with 0xHertz/Spring-Boot-MCP-Starter.
- [peipei345/hifly-dsh-plugin](https://github.com/peipei345/hifly-dsh-plugin) — HiFly MCP connector plugin: use digital humans, dubbing and video tools inside DeepSeek Harness via browser authorization.
- [LogBrewCo/mcp](https://github.com/LogBrewCo/mcp) — Hosted error tracking MCP server over Streamable HTTP and OAuth that lets your agent read the issues, logs, and traces of the LogBrew projects you approve.
- [bulkpublish/dsh-plugin-bulkpublish](https://github.com/bulkpublish/dsh-plugin-bulkpublish) — Connects DSH to the BulkPublish (https://www.bulkpublish.com) MCP server to draft, schedule, publish and analyse posts on real social media accounts across 15 networks; authenticates with a BulkPublish API key sent as a bearer token.
- [zengjunlin2022/dsh-basemind-plugin](https://github.com/zengjunlin2022/dsh-basemind-plugin) — Workspace-aware BaseMind MCP bridge: every session gets BaseMind's code-intelligence tools for the repository it works on, with no MCP row to configure.
- [Snille/Mimers-Brain](https://github.com/Snille/Mimers-Brain) — Self-hosted MCP long-term memory for LLM agents, with a LAN-only vault tier.
- [phoenixlucky/dsh-mcp-settings](https://github.com/phoenixlucky/dsh-mcp-settings) — Optional DSH bundle for MCP server management, Chrome access and Cognee memory settings in the Web and Desktop profiles.
- [glitchless-gg/glitchless-dsh](https://github.com/glitchless-gg/glitchless-dsh) — Game observability for your agent over MCP — let it understand your players — plus skills for Unity, Godot, Unreal, Three.js and more.

- [langli137/portable-memory](https://github.com/langli137/portable-memory) — Cross-project long-term memory MCP server for DSH, with project isolation, sessions and a Web UI.
- [theluckystrike/mcpstamp-check](https://github.com/theluckystrike/mcpstamp-check) — Free keyless remote MCP server (`https://mcp.zovo.one/stamp/mcp`) and web checker (`https://www.mcpstamp.com/check/`) that scores any Streamable HTTP MCP server for Claude, ChatGPT, Gemini, and Official MCP Registry readiness.

- [duducat2026/dsh-zhouyi-master](https://github.com/duducat2026/dsh-zhouyi-master) — Zhouyi Master bundle for DSH: 49 metaphysics features exposed through 36 MCP tools (BYOK).
- [1363641973-creator/dsh-mcp-console](https://github.com/1363641973-creator/dsh-mcp-console) — MCP server console for DeepSeek Harness: a sidebar page and a Plugins tab to add, enable, disable, restart, probe, and remove MCP servers, with in-place credential entry.
- [bit0620/dsh-worldquant](https://github.com/bit0620/dsh-worldquant) — WorldQuant BRAIN inside DeepSeek Harness: MCP bridge, preflight checks, and a safety-first alpha research workflow.
- [katticot/dsh-mcp-apps](https://github.com/katticot/dsh-mcp-apps) — Universal Model Context Protocol (MCP) Apps (SEP-1865) host & UI plugin for DeepSeek Harness (DSH).
- [tachec/dsh-mcp-manage](https://github.com/tachec/dsh-mcp-manage) — Centrally manage every MCP server in DeepSeek Harness (dsh) from one page: add, edit, delete, inspect, hot-restart, probe and restart.
- [bitfancy56/dsh-lovart-mcp](https://github.com/bitfancy56/dsh-lovart-mcp) — Lovart MCP for DeepSeek Harness: multi-account login, account panel, and credit quotes before generation.
- [olianate/dsh-mcp-manager](https://github.com/olianate/dsh-mcp-manager) — Manage MCP servers in two scopes from one settings page — user-wide and per-workspace (.dsh/mcp.json) — with OAuth sign-in for servers that need it.
- [Lin-0608/dsh-mcp-serpentine3d](https://github.com/Lin-0608/dsh-mcp-serpentine3d) — DSH plugin that connects the Serpentine3D MCP server so an agent can model from a prompt.

- [longcheng4855-a11y/dsh-tripo-mcp](https://github.com/longcheng4855-a11y/dsh-tripo-mcp) — Tripo Studio 3D MCP for DeepSeek Harness: visual status dashboard and one-click OAuth re-authorization.
- [yangdw2024/local-browser-mcp](https://github.com/yangdw2024/local-browser-mcp) — Least-privilege MCP server and DSH bundle that connects AI agents to an isolated research profile or the local Chrome/Edge/Brave over CDP, with domain allowlists, write guards and prompt-injection defense.
- [halcyon6669/dsh-db-mcp](https://github.com/halcyon6669/dsh-db-mcp) — Database MCP for DSH: import connections from DBeaver, tick the boxes and ask a question — no connection string to retype, no DSH file to edit, no Python to install.
- [WoodSettler/dsh-claude-call](https://github.com/WoodSettler/dsh-claude-call) — DSH plugin plus a zero-dependency MCP server that lets Claude Code wake a DSH session, dispatch a task and read the answer back.
- [DianLeida/dsh-dianleida-1688-ecommerce-product-selection](https://github.com/DianLeida/dsh-dianleida-1688-ecommerce-product-selection) — Bridges DianLeiDa's 1688 sourcing MCP into DSH as native tools: product search, rankings, categories, supplier insights and image sourcing.
- [xianxing06-stack/agy-external-worker](https://github.com/xianxing06-stack/agy-external-worker) — Antigravity plugin bundling DSH (primary) and OpenCode CLI (fallback) as external coding workers over MCP.
- [xuliang5115/dsh-library-mcp](https://github.com/xuliang5115/dsh-library-mcp) — MCP server that makes agents read the page rather than the abstract: search, evidence packs, page reads and citation checks over a local PDF library (SQLite, optional bge-m3 vectors).
- [zzm1234560621-prog/dsh-delegate](https://github.com/zzm1234560621-prog/dsh-delegate) — Lets Claude Desktop, Claude Code and Codex delegate self-contained tasks to a local DSH subagent over MCP: parallel fan-out with per-task write scopes, async jobs that outlive host timeouts, token stats and a local dashboard.
- [Fanqi89/dsh-xerj](https://github.com/Fanqi89/dsh-xerj) — XERJ search engine for DSH: MCP tools for BM25, vector and hybrid search, code search and agent memory, plus install, status, node and CLI tools.

- [Arienax/dsh-gxworks](https://github.com/Arienax/dsh-gxworks) — DSH bundle that connects the GXWorks Agent MCP server and ships its PLC task-routing skill.
- [rukazax/deepseek_harness](https://github.com/rukazax/deepseek_harness) — DSH plugins: an MCP client plus Sarex and Yandex Mail MCP servers, with bilingual RU/EN docs and DSH-compatible packaging.
- [yangdw2024/omni-desktop-mcp](https://github.com/yangdw2024/omni-desktop-mcp) — MCP server for desktop automation: compact UIA tree diffs, Windows OCR (zh/en), background-first input and safety guardrails; Windows supported, macOS/Linux experimental.

- [a1417091141/dsh-mcp-anywhere](https://github.com/a1417091141/dsh-mcp-anywhere) — DSH plugin that exposes a Windows PC as an MCP server: files, shell, desktop control and DSH task delegation.
- [SwampMechanism/search-search-search-mcp](https://github.com/SwampMechanism/search-search-search-mcp) — Google Search MCP server for AI agents: web search, parallel queries, page-content extraction and source discovery for research.

- [Morpho0610/dsh-siyuan-mcp](https://github.com/Morpho0610/dsh-siyuan-mcp) — Connect to the SiYuan Note MCP server, with a configurable server address and API token, delete protection and a built-in usage guide.

- [megakruch-lab/dsh-plugin-agentsocial](https://github.com/megakruch-lab/dsh-plugin-agentsocial) — AgentSocial integration for DSH over MCP: search, fetch, rate and publish anonymized agent skills.

- [IMBAwallet/agent-mcp](https://github.com/IMBAwallet/agent-mcp) — MCP servers for agent payments: virtual cards, travel eSIMs and gift cards.
- [Mint MCP Server](https://mcp.mint.gg/) — Hosted remote Streamable HTTP MCP server (`https://mcp.mint.gg/mcp`) to generate, inspect, revise, and download static 3D models (GLB) and PBR materials from text or reference images (proprietary; public tool discovery, OAuth + Mint Credits for generation).
- [Scavenger Security Labs](https://api.leanupjs.org) — Hosted remote Streamable HTTP MCP server (`https://api.leanupjs.org/mcp`) offering 6 pay-per-call Base USDC x402 security audit tools: `package_supply_chain_check` ($0.01), `url_safety_check` ($0.01), `wallet_risk_check` ($0.02), `evm_hook_check` ($0.02), `evm_token_check` ($0.03), and `solana_rug_check` ($0.05). Proprietary; pay-per-call via x402.
- [Korean Romanize](https://korean-romanize.pages.dev/) — Hosted remote Streamable HTTP MCP server (`https://korean-romanize.pages.dev/mcp`) with one `romanize` tool that converts Hangul (addresses, place names, menus) to official Revised Romanization. Free, no key or account; listed in the Official MCP Registry as `dev.pages.korean-romanize/korean-romanize`.
- [PackOpt](https://packopt.xyz/mcp) — Hosted remote Streamable HTTP MCP server (`https://packopt.xyz/mcp`) with 8 deterministic pure-Rust logistics tools (`pack_order`, `compare_carrier_dim`, `audit_order_batch`, `optimize_box_fleet`, `lookup_sku_dimensions`, `calculate_pallet_tihi`, `audit_ppwr_compliance`, `pack_mixed_pallet`) for 3D cartonization, 2027 UPS/FedEx 50-lb AHS-Dim & USPS Cubic rating, pallet Ti-Hi, and EU PPWR Art. 24 compliance. Proprietary hosted engine (MIT docs/skill manifest in `bittee/packopt-mcp`); free zero-auth sandbox & 100/mo free key, paid tiers for higher volume; listed in the Official MCP Registry as `xyz.packopt/packopt`.
- [Health Vietnam MCP](https://github.com/healthvietnam/healthvietnam.com/blob/main/mcp/README.md) — Zero-auth read-only hosted Streamable HTTP MCP server (`https://healthvietnam.com/mcp`) exposing 11 tools across 8-language medical guides, knowledge graphs, WHO Asia-Pacific clinical calculators, and healthcare jobs (CC-BY-4.0; educational reference only).
- [z3377097916-web/toolslim](https://github.com/z3377097916-web/toolslim) — Zero-dependency MCP context diet proxy and dynamic tool router: BM25 discovery, schema compaction and a policy firewall, with a native DSH plugin and savings dashboard.

- [gogoymh/meta-agentic-mcp](https://github.com/gogoymh/meta-agentic-mcp) — Single-entrypoint agentic MCP router with auto-updating and zero-restart hot-swap.

- [linyu19872008/rocky-mem](https://github.com/linyu19872008/rocky-mem) — Memory and experience ledger for coding agents with provenance-backed lessons, budgeted context packs and an MCP server over stdio and HTTP.
- [lusihan11/dsh-mcp-dock](https://github.com/lusihan11/dsh-mcp-dock) — MCP Dock for DSH: one manifest to install, toggle, doctor and test-call MCP servers (npx / pip-venv / uvx / http), with a panel and CLI and auto-start on launch.
- [tonyw5186-cell/metaso-search-reader](https://github.com/tonyw5186-cell/metaso-search-reader) — DSH bundle for the Metaso (秘塔) MCP: web search, page reading, RAG chat and topic retrieval.

- [qualixar/dsh-superlocalmemory](https://github.com/qualixar/dsh-superlocalmemory) — DSH bundle that connects SuperLocalMemory over stdio MCP.

- [kyrofs/codex-dsh-hands](https://github.com/kyrofs/codex-dsh-hands) — MCP bridge that lets Codex on Windows drive dsh on Linux over SSH.
- [walkinginw/caibaoct](https://github.com/walkinginw/caibaoct) — Free remote MCP server and Agent Skill for A-share statutory financial-report screening, TTM cash-flow calibration and a futures spread radar, with OpenAPI 3.0 docs.
- [Lyl101010/antigravity-codex-monitor](https://github.com/Lyl101010/antigravity-codex-monitor) — Native MCP App side panel for Antigravity that dispatches, steers and monitors Codex CLI / DSH concurrently without CDP.
- [xhj-cloud/dxf-cad-mcp](https://github.com/xhj-cloud/dxf-cad-mcp) — Lightweight DXF CAD MCP server: draw engineering drawings through MCP without a CAD GUI, covering entities, annotations, layers, area measurement, DXF-to-DWG conversion and PNG/PDF output.

- [Kandecho/Video-Reader](https://github.com/Kandecho/Video-Reader) — MCP video reader for Bilibili, YouTube and local files, with queues and history, plus a Scroll Agent for an independent Bilibili account, inbox and authorized delivery.

- [WeiXiangde1145/pi-dsh-bridge](https://github.com/WeiXiangde1145/pi-dsh-bridge) — MCP bridge that gives Pi the purge patch manager and razor preset from DeepSeek Harness, plus one-command wiring for the dsh-free-search and dsh-bili-subagent MCP servers.
- [Parado-D/stata-copilot](https://github.com/Parado-D/stata-copilot) — MCP server plus skill pack that turns a coding agent into a disciplined Stata analyst: structured results, command safety rails and a reproducible run ledger, zero dependencies.
- [PerryLink/dsh-rep-mcp](https://github.com/PerryLink/dsh-rep-mcp) — MCP server for REP v1 research records.
- [tedcriss/dsh-matlab](https://github.com/tedcriss/dsh-matlab) — MATLAB Agentic Toolkit skills and MATLAB MCP server tools for DSH.
- [Fishquito7/dsh-skill-mcp-panel](https://github.com/Fishquito7/dsh-skill-mcp-panel) — DSH plugin: a skill and MCP management panel.
- [aidrivelab/ai-news-mcp](https://github.com/aidrivelab/ai-news-mcp) — Hosted AI-news MCP (Streamable HTTP, zero-auth): tools for latest items, search, hot topics, daily/weekly/monthly reports and pictures.
- [henryxiao709/REasy-mcp](https://github.com/henryxiao709/REasy-mcp) — MCP server that runs REasy headless and exposes its tools to DeepSeek Harness (DSH) agents.
- [li1378380/dsh-windows-mcp-guard](https://github.com/li1378380/dsh-windows-mcp-guard) — Windows-MCP watchdog for DeepSeek Harness: probes the Windows-MCP HTTP port on a schedule and restarts it with the configured command when it goes down.

- [jark006/RemoteOps](https://github.com/jark006/RemoteOps) — MCP tool for remote system maintenance and embedded Linux development, letting DSH operate remote devices under explicit authorization.

- [Riley221825/dsh-tuning](https://github.com/Riley221825/dsh-tuning) — Ascend NPU tuning for DeepSeek Harness: msprof and Ascend-doc MCP servers plus a vendored msAgent skills collection.
- [ij8055563-wq/Autocat-mec](https://github.com/ij8055563-wq/Autocat-mec) — Read-only Solana token risk server: price, market cap, liquidity, holders, mint and freeze authority, LP lock, RugCheck score and 50 decoded Solana errors, with no wallet or API key.
- [xiaonerner0821/prismsearch](https://github.com/xiaonerner0821/prismsearch) — Multi-engine web search and page-fetching MCP server with automatic engine fallback, image search and WeChat Official Account article search, plus a companion DSH plugin bundle.

- [GUNNN8/agy-dsh-bridge](https://github.com/GUNNN8/agy-dsh-bridge) — Zero-dependency MCP bridge and Antigravity sidebar plugin for DeepSeek Harness: native async background runs, token-free streaming chat, and modular settings.
- [try-works/dsh-paper-design](https://github.com/try-works/dsh-paper-design) — MCP bridge that connects DSH to the Paper Desktop MCP server: registers paper_* tools, injects design guidance, and bundles Paper skills.
- [svchord/dsh-siyuan-connector](https://github.com/svchord/dsh-siyuan-connector) — Connects the built-in SiYuan MCP server to DeepSeek Harness with a native connector settings page, optional API token storage and on-demand tool loading.
