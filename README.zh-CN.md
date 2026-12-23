<p align="center">
  <img src="https://raw.githubusercontent.com/Dominic789654/awesome-deepseek-harness/main/assets/logo-256.png" alt="Awesome DeepSeek Harness" height="96">
</p>

# Awesome DeepSeek Harness [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<p align="center">
  <img src="assets/badge-stats.svg" alt="10,201 entries · 458 stars · 251 contributors · updated today">
  <a href="./CONTRIBUTING.md"><img src="assets/badge-prs.svg" alt="PRs welcome"></a>
  <a href="./docs/official-picks.md"><img src="assets/badge-picks.svg" alt="Official Picks"></a>
</p>

> 面向 **DeepSeek Harness（DSH）** 的 **插件 / Skill / MCP / Patch（Profile）层 / 编排器 / 聚合器 / UI** 精选清单 —— DeepSeek 官方 agent 运行框架，核心理念 **`Model + Harness = Agent`**。

[English](./README.md) | **简体中文**

DeepSeek Harness（简称 "DSH"）是 DeepSeek 的 agent 运行框架 / harness 层 —— 把模型的推理变成真实行动的那双"手"（上下文管理、工具调用编排、执行沙箱、反馈循环、会话持久化）。它最大的特点是**开放的插件生态**：由社区贡献 plugin、Skill、MCP server、orchestrator、aggregator 和 UI。

本清单收录这个生态里最好的项目。欢迎贡献 —— 见 [贡献指南](#贡献指南)。

> 🔎 **可搜索的网页版：** [dominic789654.github.io/awesome-deepseek-harness](https://dominic789654.github.io/awesome-deepseek-harness/) —— 按分类筛选、搜索全部 10,201 条、中英切换。

> **给作者的提示：** DeepSeek 要求插件仓库带上 **`#dsh`** GitHub topic 以便被发现。给你的仓库加上它，然后来这里提 PR。

![DeepSeek Harness 生态地图](https://raw.githubusercontent.com/Dominic789654/awesome-deepseek-harness/main/assets/dsh-ecosystem.svg)

<!-- RECENT-ADDED:START -->
<details>
<summary>🆕 最近新增（近 7 天）</summary>

_由 `.scripts/dsh_recent_added.py` 自动生成_

- [ccch1mneyyy/dsh-TUI](https://github.com/ccch1mneyyy/dsh-TUI) — Claude-Code-style full-screen terminal UI for DSH: pixel-whale top bar, live work-status line, streaming thoughts, double-Esc rollback, context progress bar + TPS gauge.  `⭐3689` · Team pick 2026-09-26 · [post](https://x.com/tianyi/status/2103821968944533526)
- [omdsh-dev/DSH-better-sidebar](https://github.com/omdsh-dev/DSH-better-sidebar) — Open sidebar foundation: third-party tab registration plus built-in file rendering/editing, terminal, side chat, Git, and sub-agent pages.  `⭐3842` · Team pick 2026-09-27 · [post](https://x.com/tianyi/status/2104125200048746899)
- [JackZo400/dsh-voice-transcribe](https://github.com/JackZo400/dsh-voice-transcribe) — Local speech-to-text for dsh: SILK decoding + SenseVoice (sherpa-onnx int8), no API cost, about 0.1 s per clip.
- [leolee9086/SAC_search](https://github.com/leolee9086/SAC_search) — Multi-engine meta-search plugin for DeepSeek Harness: roughly 200 API-key-free search engines, zero runtime dependencies.
- [qujinting/dsh-web-search-clinepass](https://github.com/qujinting/dsh-web-search-clinepass) — DSH plugin (DeepSeek Harness): a web_search provider that searches with the session's selected model via gateway-native search tools, replacing the built-in DeepSeek-only provider.
- [9087/dsh-diff-approval](https://github.com/9087/dsh-diff-approval) — Make every agent edit approvable in DeepSeek Harness: full-diff review, per-file / per-block keep & revert, undo/redo.
- [JackZo400/dsh-memory-search](https://github.com/JackZo400/dsh-memory-search) — Long-term memory for dsh agents: hybrid search (local embeddings + SQLite FTS5) over your markdown notes, with optional secrecy-level filtering.
- [jipika/dsh-memory](https://github.com/jipika/dsh-memory) — Two-layer long-term memory for DeepSeek Harness (DSH): global + per-project markdown, live re-read, zero extra LLM cost, with a Settings panel.
- [lpf20200901/dsh-memory-delta](https://github.com/lpf20200901/dsh-memory-delta) — Cross-session long-term memory for AI coding assistants: automatic injection, changes only. DSH plugin + zero-dependency CLI.
- [Kihara777/dsh-api-balance](https://github.com/Kihara777/dsh-api-balance) — API usage / balance plugin for DeepSeek Harness: a "usage / balance" tab switch inside the Web UI usage ring, showing account balance and usage detail.
- [JackZo400/dsh-onebot](https://github.com/JackZo400/dsh-onebot) — OneBot 11 client channel for dsh: your agent in QQ groups and DMs, zero dependencies (forward WebSocket + HTTP).
- [JackZo400/dsh-sticker-library](https://github.com/JackZo400/dsh-sticker-library) — Sticker library for dsh: dedup, vision tagging, pick by meaning; unsafe stickers rejected at ingest.

_…and 391 more this week._

</details>
<!-- RECENT-ADDED:END -->

## 快速开始

```bash
# 启动 DSH Web UI
npx @deepseek-ai/dsh web

# 把清单中的社区插件安装到指定 profile
dsh plugin --profile web add "github:owner/repo#main"
```

安装前请确认目标仓库带有 **`#dsh`** GitHub topic，便于社区 hub 收录。

## 目录

- [快速开始](#快速开始)
- [官方推荐](#官方推荐)
- [官方](#官方)
- [按分类浏览](#按分类浏览)
  - [Profile 与 Patch 层](docs/categories/profiles-and-patch-layers.zh-CN.md) — 277
  - [Harness 与运行时](docs/categories/harnesses-and-runtimes.zh-CN.md) — 1165
  - [安全与权限](docs/categories/security-and-permissions.zh-CN.md) — 402
  - [会话与记忆管理](docs/categories/session-and-memory-management.zh-CN.md) — 1025
  - [成本与用量统计](docs/categories/cost-and-usage-tracking.zh-CN.md) — 522
  - [Channel / IM 桥接](docs/categories/channel-im-bridges.zh-CN.md) — 311
  - [插件市场与生态](docs/categories/plugin-marketplaces-and-ecosystem.zh-CN.md) — 270
  - [可视化](docs/categories/visualization.zh-CN.md) — 332
  - [幻灯片 / PPT](docs/categories/slides-ppt.zh-CN.md) — 26
  - [文档与导出](docs/categories/documents-and-export.zh-CN.md) — 78
  - [写代码](docs/categories/coding.zh-CN.md) — 472
  - [Agent](docs/categories/agents.zh-CN.md) — 469
  - [循环（自动研究 / 自我改进等）](docs/categories/loops-auto-research-self-improve-etc.zh-CN.md) — 81
  - [MCP Server](docs/categories/mcp-servers.zh-CN.md) — 296
  - [工具与集成](docs/categories/tools-and-integrations.zh-CN.md) — 1095
  - [编排器与聚合器](docs/categories/orchestrators-and-aggregators.zh-CN.md) — 280
  - [UI / 客户端](docs/categories/ui-clients.zh-CN.md) — 2536
  - [Skill](docs/categories/skills.zh-CN.md) — 521
  - [资源](docs/categories/resources.zh-CN.md) — 44
- [贡献指南](#贡献指南)
- [Star 趋势](#star-趋势)
- [许可](#许可)

## 官方推荐

_由 DeepSeek Harness 团队负责人 **崔添翼（[@tianyi](https://x.com/tianyi)）** 在其 X 的 **【DSH 社区插件推荐】** 系列中亲自推荐。最新在前，每条附原始推荐链接，与 [README.md](./README.md) 保持同步。_

- [meshy-dev/meshy-dsh](https://github.com/meshy-dev/meshy-dsh) —— Meshy 3D 生成与 3D 打印插件：在 DSH 对话里用文字或图片生成 3D 模型并贴图，自带 Meshy CLI 与 3D 生成/3D 打印技能，提供侧栏 Meshy 页面与设置、GLB 3D 预览，付费生成前展示积分预估并等待确认。  `⭐6` · 官方推荐 2026-12-18 · [原推](https://x.com/tianyi/status/2133948867569987930)
- [PixVerseAI/enterprise](https://github.com/PixVerseAI/enterprise) —— PixVerse V7 视频生成插件：在 DSH 对话里用提示词、单图或图像/视频/音频混合参考生成视频（单次最长 60 秒、2K、原生音视频同步、0.1 秒级镜头控制），带 PixVerse 任务与积分面板，首次使用时自动下载并校验运行时。  `⭐31` · 官方推荐 2026-12-18 · [原推](https://x.com/tianyi/status/2133915917084213272)
- [oh-my-dsh/dsh-plugin-upgrade-skill](https://github.com/oh-my-dsh/dsh-plugin-upgrade-skill) —— 帮 DSH 插件作者升级插件的 skill 集合：195 张按版本排列的升级说明卡（覆盖 0.1.0-rc.8 → 0.2.0-rc.1）+ 11 个 skill，分别负责查破坏性变更、改插件代码、测试、发布和整批巡检，让 Claude Code / Codex / Gemini 把老插件安全迁到新版本，并配 63 题公开 benchmark 验收。  `⭐287` · 官方推荐 2026-10-05 · [原推](https://x.com/tianyi/status/2107030904233460208)
- [bowenliang123/dsh-context](https://github.com/bowenliang123/dsh-context) —— 上下文透视与管理套件：Context 面板、浏览器、侧栏和 `context` 命令，看清模型上下文窗口由什么组成——组成占比与窗口大小、逐请求历史、压缩与注入事件、逐消息 token 统计，以及多 Agent 视图。  `⭐2304` · 官方推荐 2026-09-30 · [原推](https://x.com/tianyi/status/2105256532657267119)

### 🔍 插件导航站（官方推荐 · 第三期 · 2026-09-28）

- [dshfind](https://dshfind.com/) · [hikariming/dshfind](https://github.com/hikariming/dshfind) —— 学习站 + 插件市场二合一：从入门到 Cordis 论文的系统课程，按 GitHub `dsh-plugin` topic 自动聚合的插件市场，S/A/B/C 评分 + 开发指南 + 作者项目榜。  `⭐280`
- [dshmarket](https://dshmarket.com/) · [dsh-market/dsh-market](https://github.com/dsh-market/dsh-market) —— 唯一能装进 DSH 设置页的插件市场：浏览 / 搜索 / 一键安装 / 主题切换，4000+ 插件，多数刷新即生效。  安装：`dsh plugin --profile web add dshmarket`  `⭐4837`
- [awesome-dsh-plugin](https://awesome-dsh-plugin.com/) · [awesome-dsh-plugin/awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) —— 社区精选目录：必须能用 `dsh plugin add` 安装才收录，双语分类、持续人工核验。  `⭐17192`
- 官方原话：“今天提名几个广泛使用、内容丰富、更新及时的 DSH 插件导航站吧～ dshfind.com / dshmarket.com / awesome-dsh-plugin.com。其中 dshmarket 也可直接作为 DSH 插件安装到设置页中。（不代表公司立场，不对非官方网站的内容负责。）”
- 新手路径：先装 dshmarket → 用 awesome-dsh-plugin 筛质量 → 用 dshfind 学原理看评分。[原推](https://x.com/tianyi/status/2104565558712959065)

- [ccch1mneyyy/dsh-TUI](https://github.com/ccch1mneyyy/dsh-TUI) —— Claude Code 风格全屏终端界面：像素鲸鱼顶栏、实时工作状态行、流式思考展开、双击 Esc 时间回溯、上下文进度条 + TPS 仪表。  `⭐3689` · 官方推荐 2026-09-26 · [原推](https://x.com/tianyi/status/2103821968944533526)
  - 官方原话：“推荐一下从 DeepSeek Harness 内测期间就持续开发的 dsh-TUI。做得非常用心，补齐了 DSH 缺失的 TUI 界面，并持续随 DSH 版本更新及打磨功能。”
  - 安装：`dsh plugin --profile web add "github:ccch1mneyyy/dsh-TUI#main"`
- [omdsh-dev/DSH-better-sidebar](https://github.com/omdsh-dev/DSH-better-sidebar) —— 开放的侧边栏底座：支持三方扩展注册新页面，内置文件渲染编辑 / 终端 / 侧边对话 / Git / 子代理页面。  `⭐3842` · 官方推荐 2026-09-27 · [原推](https://x.com/tianyi/status/2104125200048746899)
  - 官方原话：“dsh-better-sidebar 插件为 DeepSeek Harness 添加了侧边栏、底边栏、分栏、可浮动栏等 UI 定制化能力。属于『为其它插件提供基础能力』的底座类插件，体现了 Cordis 插件系统中可组合性的特点。”
  - 安装：`dsh plugin --profile web add "github:omdsh-dev/DSH-better-sidebar#main"`

<p align="center">
  <a href="https://github.com/ccch1mneyyy/dsh-TUI"><img src="https://raw.githubusercontent.com/ccch1mneyyy/dsh-TUI/main/docs/assets/readme/preview-zh.svg" width="48%" alt="dsh-TUI —— DSH 的 Claude Code 风格终端界面"></a>
  <a href="https://github.com/omdsh-dev/DSH-better-sidebar"><img src="https://github.com/user-attachments/assets/dfdb875e-a1a8-4d4b-8340-353736b1708f" width="48%" alt="dsh-better-sidebar —— DSH 的侧边栏工作台"></a>
</p>

## 官方

- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) —— DeepSeek 官方 agent 运行框架（`Model + Harness = Agent`），基于 Cordis 的"一切皆插件"架构（TypeScript，MIT）。  `⭐38238`
- [deepseek-ai/awesome-deepseek-integration](https://github.com/deepseek-ai/awesome-deepseek-integration) —— 官方 DeepSeek API 集成清单。  `⭐38654`
- [deepseek-ai/awesome-deepseek-agent](https://github.com/deepseek-ai/awesome-deepseek-agent) —— 官方支持 DeepSeek 的 agent / harness 清单。  `⭐5426`

- [Temoa/dsh-rules-paths](https://github.com/Temoa/dsh-rules-paths) —— Claude Code 风格的路径规则注入，适配 DeepSeek Harness (DSH)。
- [mycodesite/dsh-rules](https://github.com/mycodesite/dsh-rules) —— DeepSeek Harness (dsh) 插件：全局+项目两级 Markdown 规则注入（RuleBase）。
- [Ruszero01/dsh-tang-governance](https://github.com/Ruszero01/dsh-tang-governance) —— DeepSeek Harness 三省六部治理模式插件 | Three Departments and Six Ministries governance mode plugin for DeepSeek Harness。
- [Ndsanes/dsh-rules](https://github.com/Ndsanes/dsh-rules) —— 移植自 OMP 的 DeepSeek Harness 规则引擎：规则手册、始终生效注入、rule:// 寻址，以及可中断违规模型输出的「时间旅行流规则」。

- [bigunmd/gold](https://github.com/bigunmd/gold) —— 面向 DeepSeek Harness 的自适应 AI 工程预设：架构、开发、QA、DevOps，共用统一准则并可配置协作方式。
- [qianai05233/dsh-codex-preset](https://github.com/qianai05233/dsh-codex-preset) —— DSH 的 Codex 模式 agent 预设：探索 → 计划 → 实现 → 验证 → 集成。
- [yue-xiaxing/dsh-chang-kaishen-mode](https://github.com/yue-xiaxing/dsh-chang-kaishen-mode) —— 常凯申模式：纯娱乐向的 DSH 人物饰演开关，位于「设置 → 通用」；本插件的代码与插件发布流程全部由 AI 完成。
- [xuanke66/dsh-thinking-slider](https://github.com/xuanke66/dsh-thinking-slider) —— 把 DeepSeek 的推理档位 off/low/high/max 做成一根滑杆的 DSH 插件（滑动变祖器）。

## 按分类浏览

_每个分类一个文件。请编辑对应语言的文件；目录与站点都由这些文件生成。_

### Profile 与 Patch 层

277 条 · [简体中文](docs/categories/profiles-and-patch-layers.zh-CN.md) · [English](docs/categories/profiles-and-patch-layers.md)

### Harness 与运行时

1165 条 · [简体中文](docs/categories/harnesses-and-runtimes.zh-CN.md) · [English](docs/categories/harnesses-and-runtimes.md)

### 安全与权限

402 条 · [简体中文](docs/categories/security-and-permissions.zh-CN.md) · [English](docs/categories/security-and-permissions.md)

### 会话与记忆管理

1025 条 · [简体中文](docs/categories/session-and-memory-management.zh-CN.md) · [English](docs/categories/session-and-memory-management.md)

### 成本与用量统计

522 条 · [简体中文](docs/categories/cost-and-usage-tracking.zh-CN.md) · [English](docs/categories/cost-and-usage-tracking.md)

### Channel / IM 桥接

311 条 · [简体中文](docs/categories/channel-im-bridges.zh-CN.md) · [English](docs/categories/channel-im-bridges.md)

### 插件市场与生态

270 条 · [简体中文](docs/categories/plugin-marketplaces-and-ecosystem.zh-CN.md) · [English](docs/categories/plugin-marketplaces-and-ecosystem.md)

### 可视化

332 条 · [简体中文](docs/categories/visualization.zh-CN.md) · [English](docs/categories/visualization.md)

### 幻灯片 / PPT

26 条 · [简体中文](docs/categories/slides-ppt.zh-CN.md) · [English](docs/categories/slides-ppt.md)

### 文档与导出

78 条 · [简体中文](docs/categories/documents-and-export.zh-CN.md) · [English](docs/categories/documents-and-export.md)

### 写代码

472 条 · [简体中文](docs/categories/coding.zh-CN.md) · [English](docs/categories/coding.md)

### Agent

469 条 · [简体中文](docs/categories/agents.zh-CN.md) · [English](docs/categories/agents.md)

### 循环（自动研究 / 自我改进等）

81 条 · [简体中文](docs/categories/loops-auto-research-self-improve-etc.zh-CN.md) · [English](docs/categories/loops-auto-research-self-improve-etc.md)

### MCP Server

296 条 · [简体中文](docs/categories/mcp-servers.zh-CN.md) · [English](docs/categories/mcp-servers.md)

### 工具与集成

1095 条 · [简体中文](docs/categories/tools-and-integrations.zh-CN.md) · [English](docs/categories/tools-and-integrations.md)

### 编排器与聚合器

280 条 · [简体中文](docs/categories/orchestrators-and-aggregators.zh-CN.md) · [English](docs/categories/orchestrators-and-aggregators.md)

### UI / 客户端

2536 条 · [简体中文](docs/categories/ui-clients.zh-CN.md) · [English](docs/categories/ui-clients.md)

### Skill

521 条 · [简体中文](docs/categories/skills.zh-CN.md) · [English](docs/categories/skills.md)

### 资源

44 条 · [简体中文](docs/categories/resources.zh-CN.md) · [English](docs/categories/resources.md)

## 贡献指南

欢迎 PR！添加插件的步骤：

1. 确保你的仓库带有 **`#dsh`** GitHub topic。
2. 在 `docs/categories/` 下对应分类的文件里添加一条（`<name>.md` 与 `<name>.zh-CN.md` 同步修改），格式：
   `- [名称](https://链接) —— 简洁的一句话描述。`
3. 每个分区内尽量按字母 / 拼音顺序排列。
4. 一次 PR 只做一件事；描述客观、不吹水。

详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## Star 趋势

<a href="https://star-history.com/#Dominic789654/awesome-deepseek-harness&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dominic789654/awesome-deepseek-harness&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dominic789654/awesome-deepseek-harness&type=Date">
    <img alt="Star 趋势图" src="https://api.star-history.com/svg?repos=Dominic789654/awesome-deepseek-harness&type=Date" width="600">
  </picture>
</a>

## 许可

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

在法律允许的范围内，贡献者已放弃本作品的所有版权及相关权利。