# Loops (Auto-Research, Self-Improve, etc.)

82 entries · [← Index](../../README.md) · [简体中文](./loops-auto-research-self-improve-etc.zh-CN.md) · [Web version](https://dominic789654.github.io/awesome-deepseek-harness/c/loops-auto-research-self-improve-etc.html)

_Long-running loop workflows: auto-research, deep-research, self-refine, iterative build._

- [wangqiqi/planrun](https://github.com/wangqiqi/planrun) — DSH-native plan→run→verify workflow: a `.growing/` mirror with 28 bundled skills and 4 subagent presets, plus bash guards that block a turn when the working tree changed without a verify stamp.

- [mi-lu-uncle/dsh-pelican-watch](https://github.com/mi-lu-uncle/dsh-pelican-watch) — DSH plugin: a scheduled pelican-on-a-bicycle model-quality probe.

- [janpauldahlke/dsh-local-long-horizon](https://github.com/janpauldahlke/dsh-local-long-horizon) — DeepSeek Harness plugin: host-owned long-horizon task board for local coding agents — Next≤3, in-flight, done+verify, injecting a file, STATUS.md and a rightbar/dock chip.
- [huchunlinnk/deepseek-desk-rsi](https://github.com/huchunlinnk/deepseek-desk-rsi) — Recursive Self-Improvement (RSI) engine for DeepSeek Harness: a bounded perceive→integrate→verify→parity→repair→propose loop that keeps a downstream app in 1:1 feature parity with upstream — DSH maintains DSH.
- [jaaty/dsh-gsd-bundle](https://github.com/jaaty/dsh-gsd-bundle) — DeepSeek Harness bundle reimplementing opengsd-core (Git Ship Done) as host-plane Cordis plugins, replacing the default agent-loop behaviour with the GSD phase loop.

- [btspoony/mstar-harness](https://github.com/btspoony/mstar-harness) — Skill-driven harness/loop engineering workflow agent plugin.  `⭐39`
- [csyangwen/dsh-memory-evolve](https://github.com/csyangwen/dsh-memory-evolve) — Plugin-only cross-session long-term memory with background self-evolution: five memory tracks, in-turn self-review, skill self-evolution and a skill manager, todo tracks, and session search — zero core modifications.  `⭐14`
- [vlln/dsh-loop](https://github.com/vlln/dsh-loop) — Timed loop plugin (`/loop` command + loop tool + activity status bar).
- [william-jin-cmu/dsh-evolve](https://github.com/william-jin-cmu/dsh-evolve) — Self-evolving plugin: hot-mount/unmount Cordis plugins inside a session.
- [fuhefei/dsh-sentinel](https://github.com/fuhefei/dsh-sentinel) — Condition-driven wakeup: durable file/command/HTTP/process/webhook watches that wake the agent, with a dock and a global dashboard.
- [lzszq/dsh-scholar](https://github.com/lzszq/dsh-scholar) — AI research workbench for computational research: materials, project conversations, code and data, experiment runs, an evidence ledger, and TeX manuscripts in one recoverable project.
- [omdsh-dev/dsh-revive](https://github.com/omdsh-dev/dsh-revive) — One-click revive: automatically sends "continue" to all interrupted sessions after a restart (`/revive` command, tool, and browser button).
- [jingzhao-l/iterate-plugin](https://github.com/jingzhao-l/iterate-plugin) — DeepSeek Harness (dsh) plugin: turns the iterate skill into an autonomous closed-loop code iteration — multi-round parallel review, deterministic dedup convergence, atomic fix + verify self-stop, meta-review consistency audit, dry-run read-only review. Maintained by the iterate-skill main repo.
- [lmzhen/dsh-evolution](https://github.com/lmzhen/dsh-evolution) — Hermes-inspired agent self-evolution plugin family, purpose-built for DeepSeek Harness.
- [timwhitez/dsh-self-evolving](https://github.com/timwhitez/dsh-self-evolving) — Evidence-first, crash-resumable self-evolution engine: bounded Cordis candidate generation, one-shot real-Loader admission, Harbor evaluation, and an auditable journaled lineage.
- [WayneJin0918/dsh-wm](https://github.com/WayneJin0918/dsh-wm) — World-model research toolkit: inspect frames, name 3D / pixel / latent routes, score pred vs GT, and RSI skills / wm.yaml.
- [zhao-wuyan/dsh-maestro-runtime](https://github.com/zhao-wuyan/dsh-maestro-runtime) — DSH host plugin for maestro-flow: guard, context, KG sync, delegate/team/coordinator runtime.
- [tbxy09/dsh-replay-lab](https://github.com/tbxy09/dsh-replay-lab) — Controlled request-surface replay and regression workbench for DeepSeek Harness.
- [wxxb789/dsh-raven-research](https://github.com/wxxb789/dsh-raven-research) — Source-grounded deep research, writing, and learning plugin for DeepSeek Harness (dsh): steerable checkpoints, mid-run steering, and citations verified against retrieved sources.
- [openma-ai/Martty](https://github.com/openma-ai/Martty) — Self-Improvement TUI Plugin of DeepSeek Harness (formerly deepseek-harness-tui). Everything here is also a plugin.
- [Apageoflove/DSH-arena](https://github.com/Apageoflove/DSH-arena) — Local-first experiment and evaluation workbench plugin for DeepSeek Harness (DSH).
- [InterPSS-Project/ipss-agent](https://github.com/InterPSS-Project/ipss-agent) — InterPSS Agentic Power System Simulation Agent for AC load flow, DC-based contingency analysis, and NERC TPL style reporting. Integrated into DeepSeek Harness as a DSH Plugin.
- [maskshell/solidforge-dsh](https://github.com/maskshell/solidforge-dsh) — A convergence-engineering (Loop-Engineering) system for DeepSeek Harness, shipped both as a DSH preset and as a global plugin usable from any session. Converge → spec → implement: parallel dual-loop TDD convergence gates, adversarial cross-source review, claim-by-claim citation checks against sources, and prior-art collision search — every gate leaves an honest record and never silently turns green.
- [leinasi2014/dsh-rlm](https://github.com/leinasi2014/dsh-rlm) — Minimal persistent Python RLM loop plugin for DeepSeek Harness
- [que3sui/dsh-darwin](https://github.com/que3sui/dsh-darwin) — DeepSeek Harness (dsh) 双插件自进化架构：dsh-sentinel 机械挖掘会话日志生成问题工单 + dsh-forge 分级合成/评测门/确定性回滚 | Two-plugin self-evolution for DSH: hindsight mining, gated synthesis, deterministic rollback (verified in simulation lab)
- [grloper/dsh-deep-research](https://github.com/grloper/dsh-deep-research) — Kestrel — a research engine that can't cite what a source never said: citations are admitted only when the quote is mechanically located in the source, and corroboration is counted in independent origins rather than source count. DeepSeek Harness plugin + standalone library, zero dependencies.

- [2672243194/dsh-read-url](https://github.com/2672243194/dsh-read-url) — DeepSeek Harness URL reader: fetch any page and return clean main-content text/Markdown. Auto charset detection (GBK/GB2312/UTF-8/Big5), token-efficient (6000-char cap, cache, offset), zero deps, no API key.
- [guo6x/dsh-pilot](https://github.com/guo6x/dsh-pilot) — Give your DSH agent hands: drive a real browser (Edge/Chrome over CDP) from the chat — ref-driven clicking, per-session browsers, and a live cockpit panel. Zero runtime deps, no API key.
- [sharewiner/dsh-model-management](https://github.com/sharewiner/dsh-model-management) — DSH model management, synchronized model visibility, and OpenAI Responses web search.
- [wertyBSd/dsh-local-llm](https://github.com/wertyBSd/dsh-local-llm) — Local LLM integration plugin for DeepSeek Harness.
- [yhyfhgs/dsh-model-hub](https://github.com/yhyfhgs/dsh-model-hub) — DeepSeek Harness plugin: provider sign-in, model catalog, and selection routing over a loopback-only /model-hub channel.
- [chinosk6/dsh-roleplay](https://github.com/chinosk6/dsh-roleplay) — Deepseek Harness 角色扮演插件: role-play conversations, character-card authoring and image generation for DeepSeek Harness.
- [ChongCyrus/Vibe-Mathematics](https://github.com/ChongCyrus/Vibe-Mathematics) — Vibe Mathematics —— a multi-agent math problem-solving and formal-verification framework.
- [Wang-Lin-Chang/dsh-mesh](https://github.com/Wang-Lin-Chang/dsh-mesh) — Multi-Agent Mesh: crash-isolated multi-agent coordination — files are the messages, adoption replaces all-hands-on-deck failure. Built on asmfs-spec.
- [aleleppy/leppy-loop-deepseek](https://github.com/aleleppy/leppy-loop-deepseek) — Native Leppy Loop bundle for DeepSeek Harness.
- [alin-ever/dsh-plugin-autoqueue](https://github.com/alin-ever/dsh-plugin-autoqueue) — Unattended task-queue plugin for DeepSeek Harness: drop a `.md` file into an inbox, the AI executes it automatically, and it produces a report.
- [weibaohui/dsh-continue](https://github.com/weibaohui/dsh-continue) — Auto-continue plugin for DeepSeek Harness — ordered rule table routing by failure type: keep going / switch model / compact then continue / stop.
- [weibaohui/hermes-loop](https://github.com/weibaohui/hermes-loop) — DeepSeek Harness plugin: Hermes loop — review/curator automation and session-loop management.
- [weibaohui/dsh-tasks](https://github.com/weibaohui/dsh-tasks) — DeepSeek Harness plugin: cron scheduled items — scheduled/immediate new-agent-session prompt submission with a full-screen management UI.
- [TT-Wang/dsh-slice-agent-loop](https://github.com/TT-Wang/dsh-slice-agent-loop) — A drop-in DeepSeek Harness agent loop whose context engine is a bounded slice instead of a growing transcript.
- [dushaobindoudou/dsh-refine](https://github.com/dushaobindoudou/dsh-refine) — DeepSeek Harness (dsh) plugin — a /refine command plus settings panel for the dsh-continual-harness self-refinement engine. npm: dsh-refine.
- [MichengAI/dsh-pua](https://github.com/MichengAI/dsh-pua) — PUA for DeepSeek Harness: task persistence, personas, and verification loops.
- [HiccupGeng/whale-notebook](https://github.com/HiccupGeng/whale-notebook) — DeepSeek Harness experience-learning plugin that extracts lessons from session logs and injects them into global rules after human confirmation.

- [toustifer/dsh-harvest](https://github.com/toustifer/dsh-harvest) — DSH-native multi-platform research pipeline plugin: scout / extract / verify / audit, zero dependencies.
- [CZ-ZL/duo](https://github.com/CZ-ZL/duo) — DSH evaluation and optimization plugin with custom evaluators: let an agent try improvements within budget, then compare the results and the cost before adopting a change.
- [Porphyrioon/ironlaw](https://github.com/Porphyrioon/ironlaw) — IronLaw: host-agnostic, evidence-backed completion and repair layer for coding agents (DSH / OpenCode / Claude / Codex / Qoder …) — task constraints, factual evidence, a completion gate and bounded repair live outside the assistant.
- [ckk-09/dsh-refix](https://github.com/ckk-09/dsh-refix) — Self-diagnosing, self-repairing, self-iterating dynamic plugin for DSH (DeepSeek Harness).
- [yunxiyang/dsh-loop-continue](https://github.com/yunxiyang/dsh-loop-continue) — Continue a DeepSeek Harness agent turn whose model narrated its next action but called no tool.
- [mozi-desk/mozi-forge](https://github.com/mozi-desk/mozi-forge) — A foundation for self-evolving AI agents, built on DeepSeek Harness: session evidence, feedback collection, reflection, training plans, isolated evaluation, and human-reviewed integration.
- [hj01857655/dsh-verdict](https://github.com/hj01857655/dsh-verdict) — Measure whether a change to your dsh setup actually helped: register repeatable cases, run them, diff before/after. DeepSeek Harness plugin.
- [wsbagnsv1/dream-rsi-dsh](https://github.com/wsbagnsv1/dream-rsi-dsh) — Dream-RSI recursive self-improvement as a DeepSeek Harness plugin: discovery history becomes a replay simulator; candidate exploration policies are dream-evaluated off-policy and redeployed under a no-regression guarantee.
- [juzikexue/dsh-paper-digest](https://github.com/juzikexue/dsh-paper-digest) — Daily paper-digest plugin for DeepSeek Harness: fetches high-quality Chinese and English papers on a schedule, ranks them by transparent auditable quality signals, and writes a topic-grouped Markdown digest into the workspace (configured under Settings → Paper Digest).
- [FreePeak/dsh-feature-loop](https://github.com/FreePeak/dsh-feature-loop) — Bounded agent loop for DeepSeek Harness: budget ceilings, cheap-first routing, loop hygiene detectors, and a human-in-the-loop ops dashboard.
- [GooDAnDReaDY/dsh-goal](https://github.com/GooDAnDReaDY/dsh-goal) — Autonomous goal execution and multi-turn task-tracking engine for DeepSeek Harness, with a sticky header that keeps the active goal in view; i18n support.

- [dshworks/dsh-watch](https://github.com/dshworks/dsh-watch) — Put a watch on a stream: background listeners that wake the DeepSeek Harness agent with new matching lines, plus a daemon host so a watcher runs unattended for weeks with no task and no browser.
- [cglyvip/dsh-auto-continue](https://github.com/cglyvip/dsh-auto-continue) — DeepSeek Harness plugin: when a model request fails it automatically injects "continue" and switches to a fallback model, so no manual intervention is needed.
- [MyRemme/dsh-loop-guard](https://github.com/MyRemme/dsh-loop-guard) — Multi-agent supervisor: an independent model reviews reasoning text and tool calls in real time, detecting dead loops / idling / slacking, and acts in three tiers (WARN / BLOCK / STOP). DSH host plugin plus a browser settings UI.
- [Tommy00748/dsh-self-evolution](https://github.com/Tommy00748/dsh-self-evolution) — Self-evolution for DeepSeek Harness: bounded self-managed memory, an automatic per-turn review that refines skills instead of duplicating them, a skill health check, cross-session recall, and a learning card that appears only when it has something to say.
- [dxxCaO/dsh-self-improvement](https://github.com/dxxCaO/dsh-self-improvement) — Cross-session self-improvement for DeepSeek Harness: persistent weighted memory, retrospectives, SOP skills and improvement proposals.
- [wycto/dsh-evolution](https://github.com/wycto/dsh-evolution) — Local-first self-evolution plugin for DSH: records your coding-agent sessions to a local ledger, reviews them across sessions with the model you already configured, and turns repeated pitfalls into local knowledge. Zero uploads by default.

- [mfallah/dsh-mcp-studio](https://github.com/mfallah/dsh-mcp-studio) — Visual MCP Studio for DeepSeek Harness: browse a catalog, install, connect, test and manage MCP servers from inside the harness UI, without editing YAML.
- [Oliveryfaso/dsh-babel](https://github.com/Oliveryfaso/dsh-babel) — Let DeepSeek Harness use the MCP servers and plugins from other AI coding-tool ecosystems — read existing configs instead of asking authors to port, and clearly report what runs, what lacks keys and what cannot run.

- [miketako3/dsh-fracture](https://github.com/miketako3/dsh-fracture) — Reads your finished sessions, finds where the harness makes the agent stumble, and keeps only the changes that a second run proves.
- [MakeBlackSheepGreat/dsh-neural-workflow](https://github.com/MakeBlackSheepGreat/dsh-neural-workflow) — Neural-network research workflow constraints for DSH: a stage graph, an evidence ledger folded from the session log, and a Rust middleware that blocks out-of-order progress.
- [citydirector/dsh-loop-rescue](https://github.com/citydirector/dsh-loop-rescue) — Cuts model repetition loops mid-stream, prunes them from the session log and resumes automatically.
- [OLDyade/SparkVolve](https://github.com/OLDyade/SparkVolve) — SparkVolve — evolve the harness, not the model: native DSH plugin evolution driven by real task feedback.
- [240xu/dsh-nightly-automation](https://github.com/240xu/dsh-nightly-automation) — Cron-driven unattended task engine: per-task model, a fresh headless run per firing, records and reports (archived — superseded by the built-in Automation tasks page).
- [HuangShengZeBlueSky/HookEvo](https://github.com/HuangShengZeBlueSky/HookEvo) — Evolves coordinated plugins for tool-using agents: the method, four benchmark checkpoints and reproducible evaluation code.
- [fan56/dsh-self-improve](https://github.com/fan56/dsh-self-improve) — Self-improvement loop: session signals settle into automatically applied lessons and human-approved skill drafts, fed by the topics-memory ledger.
- [planrun](https://github.com/wangqiqi/planrun) — Plan-to-run-to-verify growth workflow for DSH: a .growing/ mirror (plan, per-task retros, lessons ledger) the repository dogfoods on itself, 28 bundled skills, 4 subagent presets, and a portable bash guard with a retro gate, ranked lesson injection, and a turn-end verify-stamp guard.
- [Eason-22/dsh-goal-contract](https://github.com/Eason-22/dsh-goal-contract) — Helps keep an AI agent's goal under control while you are away. It cannot silently change the goal, completing a milestone needs a real command exit code, and it stops on repeated failures, loops or text repetition instead of grinding all night.
- [xiaobu573040026/dsh-autonomy](https://github.com/xiaobu573040026/dsh-autonomy) — Self-governance plugin for DSH: a sidebar console ("advisor"), verification-level gates, an anchor memory network and tool self-discovery.
- [yongzhangwhu/dsh-autoharness](https://github.com/yongzhangwhu/dsh-autoharness) — Autonomous, verifiable task execution for DSH: plan → execute → verify → reflect, with a live panel.
- [Equinox-ando/dsh-autoloop](https://github.com/Equinox-ando/dsh-autoloop) — Autonomous closed-loop delivery plugin driven by requirement→evidence gates: G0–G11 machine verdicts, a project skeleton template and a zero-dependency CLI.
- [veritaswiki/dsh-evolution](https://github.com/veritaswiki/dsh-evolution) — Closed-loop skill self-evolution plugin for DSH: post-turn review, optional directive fusion, gated safety validation, SHA-256 ledger rollback, Tidy review and a mobile PWA.

- [super3ben/agent-feedback-loop](https://github.com/super3ben/agent-feedback-loop) — Turns user dissatisfaction into a local, severity-aware rule that returns on the next matching prompt, with a native DSH plugin.
- [xiaobaga281/dsh-goal-iteration](https://github.com/xiaobaga281/dsh-goal-iteration) — Goal self-iteration plugin for DeepSeek Harness: a verbatim anchor, a per-round independent verifier, and auto-continue until the goal passes.
- [FlyingPureGRoach/feiyugang](https://github.com/FlyingPureGRoach/feiyugang) — Plugin set that programmatically constrains long-task drift and stalling in DeepSeek Harness models — if it says it is done, it has to be verified.
- [KunKun24/dsh-until-done](https://github.com/KunKun24/dsh-until-done) — Auto-continues a turn that ended unfinished; stops only when the reply ends with the completion keyword.
- [kara-aiassistant-aquelegabes/dsh-self-improvement](https://github.com/kara-aiassistant-aquelegabes/dsh-self-improvement) — Self-improvement loop for the DSH agent: a Markdown learning store, model-callable tools, local signal detection, a promotion ledger gated on human approval, and a panel to read and edit it.
- [DarknessLED/dsh-loom](https://github.com/DarknessLED/dsh-loom) — Human-in-the-loop recursive self-improvement: turns one objective into an auditable, self-optimizing work chain running in child sessions while the main agent stays idle.

- [Qingzhu093/greatwall-agent](https://github.com/Qingzhu093/greatwall-agent) — Open-source multi-agent base for long-horizon autonomous scientific discovery (AI for Science), built on DSH, MCP and a Python single-writer control plane.

- [zeroandcat/dsh-plugin-deposon](https://github.com/zeroandcat/dsh-plugin-deposon) — Pre-registered memory-probe experiment harness: frozen criteria, self-contained readings packages, a dual-review evidence chain and Lean + Python gate implementations (preview).

- [Missher12/Missher-MSE-Learning](https://github.com/Missher12/Missher-MSE-Learning) — Persistent learning product for DSH and other agents: keeps long-term corrections and failure experience available in later related tasks (standalone, no personal learning data).

- [ALexoyXD/dsh-free-time](https://github.com/ALexoyXD/dsh-free-time) — Gives DSH a block of free time: real-world hours act as a budget, and the agent starts the next round of work on its own until the window ends.

- [yancanny/dsh-plugin-melete](https://github.com/yancanny/dsh-plugin-melete) — Melete for DSH: a DeepSeek Harness plugin to debrief and reflect on your AI collaboration habits and literacy.
- [CrepuscularIRIS/poteto-wish-coding](https://github.com/CrepuscularIRIS/poteto-wish-coding) — Wish-driven development template for native DSH PTC, with asynchronous advisors, visual polish and evidence-based review.
- [YannByte/wombat](https://github.com/YannByte/wombat) — Use what you learn from one task to improve how the agent handles the next: find gaps in the workspace's agent harness and test changes on real tasks.
- [edsml-jz2321/dsh-evokit](https://github.com/edsml-jz2321/dsh-evokit) — Measured self-improvement for AI systems in DSH: paired experiments, noise-aware gates and holdout confirmation.
- [Aampidy/dsh-mcmp](https://github.com/Aampidy/dsh-mcmp) — Pipeline plugin for fully automatic mathematical modeling competition paper writing.
- [Sinkear/pstack-for-dsh](https://github.com/Sinkear/pstack-for-dsh) — Unofficial pstack (rigorous agent workflows) port for DeepSeek Harness, with a reusable prompt bar.
- [kuaizhongqiang/dsh-novel](https://github.com/kuaizhongqiang/dsh-novel) — Web-novel writing mode for DSH: an agent loop of discussion, outline, writing and review, with a reader design.
- [NANA7MI0/dsh-loop-breaker](https://github.com/NANA7MI0/dsh-loop-breaker) — Thinking-loop interceptor for DSH: table-based plus periodic detection, reminding you to save state before compressing context when interruptions repeat.
- [zaki-zeyi/dsh-follow](https://github.com/zaki-zeyi/dsh-follow) — Set a topic in one sentence and track it across the web daily, with automatic WeChat and Feishu push and a structured intelligence library.
- [icyaaaww/dsh-soul](https://github.com/icyaaaww/dsh-soul) — DSH experience compilation and evolution across eight harness components, with paired validation, trial activation, rollback and budget auditing.

- [kabuda2004/dsh-wake-loop](https://github.com/kabuda2004/dsh-wake-loop) — Keeps one DSH session working on a long task: wakes it on a schedule with a role and an action until it reports done.

- [kw-96/dsh-mission-tower](https://github.com/kw-96/dsh-mission-tower) — Mission Tower: a design-stage plugin for 7x24 autonomous product delivery in DeepSeek Harness, covering discovery, planning, implementation, independent verification, merge, release and iteration.

- [Kascox/dsh-toolkit-plan-goal](https://github.com/Kascox/dsh-toolkit-plan-goal) — Adds an 'execute in goal mode' option to the plan review card: turns the pending plan into a persistent goal and approves it, then continues automatically after each turn until the goal is complete or needs human input.
- [idoall/dsh-oath](https://github.com/idoall/dsh-oath) — Oath plugin for supervised long-running work in DSH: frozen goals, deterministic acceptance, scope guardrails, and zero-history session relay.
- [CarryChang/dsh-prd-studio](https://github.com/CarryChang/dsh-prd-studio) — DeepSeek Harness plugin that traces raw requirements to quantifiable signal rules, generates test cases and bench scripts, records data, proposes evidence-based revisions after failures, and runs versioned regressions after human approval.
- [hhpositive9-star/Learning-and-creating-machine](https://github.com/hhpositive9-star/Learning-and-creating-machine) — Learning and Creating Machine (XCJ): a DSH plugin that packages a learning-and-creation pipeline as a tool suite with memory search, gated intake and a loop state machine. MIT.
- [TryWorld2026/dsh-astra-mode](https://github.com/TryWorld2026/dsh-astra-mode) — Astra-style infinity persistent mode for DeepSeek Harness: native goal loop, machine acceptance gate and wall-clock/stall brakes.
- [zuishengmengsi2026/dsh-task-watchdog](https://github.com/zuishengmengsi2026/dsh-task-watchdog) — Hard timeout for stuck AI turns: blocks runaway tool calls and forces the model to wrap up; a DeepSeek Harness plugin.
- [RomanticMysteryLH/dsh-workday-schedule](https://github.com/RomanticMysteryLH/dsh-workday-schedule) — Workday-aware scheduling for DSH automation tasks: holiday and compensatory-workday rules, including "Nth workday / rest day" combinations.
- [6zev/dsh-self-evolve](https://github.com/6zev/dsh-self-evolve) — Hermes-style self-learning plugin for DeepSeek Harness: the agent proactively saves skills and lessons, decides when to reflect, runs a split-cadence background review, and keeps a ledger with undo.
- [dataelement/mimico](https://github.com/dataelement/mimico) — Self-hosted autonomous agent that builds itself: explores recursive self-improvement, writes its own tools and plugins, and creates other agents for long-term goals; its agents, plugins and sessions run on DeepSeek Harness.
- [Zaljun/dsh-ralph](https://github.com/Zaljun/dsh-ralph) — Foreground fresh-agent Ralph loop plugin for DeepSeek Harness.

- [dixieWithHeart/dsh-doom-loop-guard](https://github.com/dixieWithHeart/dsh-doom-loop-guard) — DSH plugin that detects repetitive reasoning loops (doom loop) and responds with a nudge, a cut, or a chime; logs each hit. Upstream notes it is no longer maintained; features are merged into dsh-comfort.
