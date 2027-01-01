# 文档与导出

78 条 · [← 返回目录](../../README.zh-CN.md) · [English](./documents-and-export.md) · [网页版](https://dominic789654.github.io/awesome-deepseek-harness/c/documents-and-export.html)

_在工作区内外转换文档——Markdown、Word 等格式。_

- [Z8906/dsh-plugin-office-markdown](https://github.com/Z8906/dsh-plugin-office-markdown) —— 读取 Office / PDF 前先转成 Markdown，用一行路径代替整份全文——省 token 的 DSH bundle 插件。0 npm 依赖，转换全在本地，产物归你所有，卸载自动清理 Python 环境。

- [bruc3van/bruce-md2word](https://github.com/bruc3van/bruce-md2word) —— 面向 AI Agent 的 Markdown 转 Word 工具：中文排版、Mermaid 图表与可编辑数学公式，同时提供 Skill、独立 CLI 和 DSH 插件。
- [DDDMUC/dsh-chat-export](https://github.com/DDDMUC/dsh-chat-export) —— DSH 会话可读导出：把 DeepSeek Harness 会话导出成 Markdown / HTML / 纯文本 / ZIP 文字稿，含思考块、工具调用与结果、代码块、图片、时间戳、标题与用量。
- [vansonffff/dsh-kdocs-sidebar](https://github.com/vansonffff/dsh-kdocs-sidebar) —— 金山文档（WPS 云文档）接入 DeepSeek Harness：右侧栏面板 / 预览文件 / 引用文件与文件夹到对话 / 编辑器打开。
- [xionglaoshi/dsh-office-viewer](https://github.com/xionglaoshi/dsh-office-viewer) —— DSH 侧栏 Office 文档免服务预览插件：docx/xlsx/pptx、旧版 doc/xls/ppt、WPS 三件套、ofd/rtf/csv，纯浏览器端渲染，不依赖任何外部服务。
- [Lee-Hilex/dsh-mineru](https://github.com/Lee-Hilex/dsh-mineru) —— 基于 MinerU 的 DeepSeek Harness 多模态文档解析插件：PDF/Word/PPT/Excel/HTML/图片 → 结构化 Markdown（免 Token 的 Agent 轻量解析 / 精准解析双 API 模式）。
- [yueyexiayu/dsh-huoqu](https://github.com/yueyexiayu/dsh-huoqu) — DSH 桌面插件：把渲染后的网页抓取为本地离线 HTML 与 MHTML 副本。
- [mic1on/dsh-read](https://github.com/mic1on/dsh-read) —— 在 DeepSeek Harness 里读本地 EPUB / MOBI / 文本电子书：`/read` 像 AI 回复一样把正文流式送进对话，支持速度控制、暂停和进度。
- [toustifer/zotero-dsh](https://github.com/toustifer/zotero-dsh) —— Zotero 与 DeepSeek Harness 的双向桥：Zotero 右侧栏内嵌真正的 DSH 对话面板，DSH 里检索、精读、翻译、标注、整理论文。
- [rasyidmmz/dsh-paper-search](https://github.com/rasyidmmz/dsh-paper-search) —— DeepSeek Harness 文献检索插件：13 个国际数据源 + 3 个印尼期刊门户，全部走原生 HTTP，并带一个报告哪些源可用的状态工具。

- [PhysicalAI-0/dsh-paperforge](https://github.com/PhysicalAI-0/dsh-paperforge) — PaperForge —— 在 DSH 里“锻造”对论文的理解：划选取高亮、划选提问（每篇论文一个专属会话）、框选截图成笔记并带双向链接。

- [dingyiliao/dsh-bundle-pdf](https://github.com/dingyiliao/dsh-bundle-pdf) —— 面向 DeepSeek Harness 的 PDF bundle：阅读、批注、OCR、翻译与导航。
- [WuShichao/dsh-ipynb-preview](https://github.com/WuShichao/dsh-ipynb-preview) —— 在 DeepSeek Harness 的文档预览中渲染 Jupyter .ipynb 笔记本：语法高亮、离线 LaTeX、图片可缩放。
- [liuhange789/data-asset-inspector](https://github.com/liuhange789/data-asset-inspector) —— Data Asset Inspector 插件套件 —— 面向 DeepSeek Harness（DSH）的全链路数据资产登记工具箱。
- [121212165/dsh-plugin-html-report](https://github.com/121212165/dsh-plugin-html-report) —— DSH 插件：把会话记录渲染成一份自包含的 HTML 报告，可直接打开、归档或转发（/report latest、/report <前缀>、/report all）。

- [lesca/dsh-sandbox](https://github.com/lesca/dsh-sandbox) —— 在 VS Code 内为 DeepSeek Harness 提供沙箱实现。
- [lovezi0/dsh-open-in-app-base](https://github.com/lovezi0/dsh-open-in-app-base) —— dsh「Open In...」控件底座：提供一个可由同类插件补充的开放插槽，解决原生「Open In...」缺少在某些软件中打开的问题。
- [Totoro-qaq/dsh-jot](https://github.com/Totoro-qaq/dsh-jot) —— 面向 DeepSeek Harness 的人工可编辑笔记、待办与文档：支持搜索、表格、附件、导出，以及可选的 agent 协作。
- [xypang33-sketch/dsh-save-chat](https://github.com/xypang33-sketch/dsh-save-chat) — 把 DSH 对话轮次保存为 Markdown：按会话集合，外加模型可按需检索的个人知识库。零依赖。
- [copylee711/dsh-office](https://github.com/copylee711/dsh-office) —— DeepSeek Harness 插件：AI 直接在你打开的 Word / Excel / PowerPoint 里改文档，改动实时可见、可协同编辑（Windows）。

- [James-Yao-xj/dsh-plugin-handout](https://github.com/James-Yao-xj/dsh-plugin-handout) —— 共读讲义插件：把 Markdown / 文本 / PDF 讲义接进 DeepSeek Harness 会话，按节按页取文、同步阅读位置、随时提问。

- [GGboya/dsh-paper-reader](https://github.com/GGboya/dsh-paper-reader) — DeepSeek Harness（dsh）插件：论文伴读工作台 —— PDF 转录 / 检索 / 流式问答 + 内置阅读器页面。

- [ArtlexYoung/dsh-super-code](https://github.com/ArtlexYoung/dsh-super-code) —— DeepSeek Harness 编码插件：简单任务直接处理，复杂任务按需引入专业 Agent，并把任务状态与有来源的经验保留到后续对话。
- [liuhaolong16/dsh-paper-studio](https://github.com/liuhaolong16/dsh-paper-studio) —— 论文方案（编排层）+ DSH 论文插件 V3：真源唯一、双模式（用户模式默认封闭）、五种行为差异化的写作模式、确定性意图判据、可复跑自检。
- [xuhao1/whalesong-studio](https://github.com/xuhao1/whalesong-studio) —— 鲸歌工坊：用一支 AI Agent 团队写长篇小说，再发布成带插画的网站。面向 DeepSeek Harness 的插件。
- [xuhao1/whalesong-studio-site](https://github.com/xuhao1/whalesong-studio-site) —— 鲸歌工坊的发布站点，已用其写出两本书：《红楼梦》与《爱丽丝梦游仙境》。
- [feely0208/dsh-cn-doc-formatter](https://github.com/feely0208/dsh-cn-doc-formatter) —— 中文文档格式整理 · DSH 插件。
- [vi0let-dev/dsh-session-export](https://github.com/vi0let-dev/dsh-session-export) — 在设置页把 DSH 会话导出为 Markdown：可为单个会话挑选具体消息，也可批量导出多个会话（合并成一个文件或打成 ZIP）。
- [zhangzhichen18/dsh-pdf-formula](https://github.com/zhangzhichen18/dsh-pdf-formula) —— DSH 的 PDF 公式阅读器：把子集字体的数学字形解码为 LaTeX。
- [dadgrand/dsh-file-preview](https://github.com/dadgrand/dsh-file-preview) —— DSH Web 界面里的聊天内预览弹窗：本地文件、图片、PDF、Office 文档与网页链接都能直接看。
- [chengzhao-dev/dsh-quarto-book](https://github.com/chengzhao-dev/dsh-quarto-book) —— 为 Quarto Book 写章节、检查结构并维护主题。
- [logb-1/dsh-course-assistant](https://github.com/logb-1/dsh-course-assistant) —— 课程文件（PPTX/PDF/DOCX/MD）→ 目录识别、分章知识点、B 站网课推荐与 Markdown/PDF 学习报告。
- [csukingzq/dsh-pdf-translator](https://github.com/csukingzq/dsh-pdf-translator) —— AI 视觉 PDF 翻译，并重建 LaTeX 公式排版。
- [Dantwz7/dsh-doc-router](https://github.com/Dantwz7/dsh-doc-router) —— DeepSeek Harness 文档路由工具：识别文件真实格式与 PDF 页面布局，再用匹配的流程提取——多栏论文走版式感知 Markdown，其余走 MarkItDown，扫描件走图片。
- [nickzhangcomes/dsh-markup](https://github.com/nickzhangcomes/dsh-markup) —— DSH Markup · 对话批注与文档审阅：多处批注、评论对话、正文修订，读完带回主会话。

- [feely0208/dsh-deliverable-pack](https://github.com/feely0208/dsh-deliverable-pack) —— 交付包：把产出物打成一个可核对、可追溯的交付物——zip + 文件清单 + SHA256 校验。
- [Lucky020/dsh-copyright-kit](https://github.com/Lucky020/dsh-copyright-kit) —— 软著工坊：把代码仓库变成软件著作权登记材料——源程序 60 页、说明书、五屏截图与申请表推导。
- [Zm886/dsh-ruankao-essay](https://github.com/Zm886/dsh-ruankao-essay) —— 软考系统分析师论文助手：题库索引 + 10 段式写作 + Word 交付。
- [yunfong/dsh-session-md-export](https://github.com/yunfong/dsh-session-md-export) —— 把 DSH 会话一键导出成可读的 Markdown，仅保留对话。
- [wuke-luke/DSH-PaperReading](https://github.com/wuke-luke/DSH-PaperReading) —— DeepSeek Harness 的论文阅读工作台：中英整页对照翻译、划词即译、带页码引用的伴读对话，以及笔记、框架图与云同步。
- [ChuangMuLinze/dsh-session-export](https://github.com/ChuangMuLinze/dsh-session-export) —— 把 DSH 会话导出为 Markdown / HTML / JSON——agent 可调用、离线、零依赖。
- [minggemofashi/dsh-pdf-math-desk](https://github.com/minggemofashi/dsh-pdf-math-desk) —— 面向 DSH 的 PDF 数学工作台（上游未提供描述）。
- [minggemofashi/dsh-pdf-workbench](https://github.com/minggemofashi/dsh-pdf-workbench) —— DeepSeek Harness 的 PDF 工作台插件：PDF 查看、数学 / LaTeX 与书籍翻译助手（上游未提供描述）。
- [PerryLink/dsh-response-letter](https://github.com/PerryLink/dsh-response-letter) —— 审稿回复工作流：解析审稿人意见并带定位，逐条核查覆盖情况，导出含覆盖表的 Markdown 回复信。
- [PerryLink/dsh-source-cnki](https://github.com/PerryLink/dsh-source-cnki) —— 不爬取的中文文献工具：导入 RIS/EndNote 式或带标签的导出为稳定记录，输出 GB/T 7714-2015 或 APA 7 引文并做元数据结构校验。
- [scifmat/dsh-bidgenie](https://github.com/scifmat/dsh-bidgenie) —— BidGenie 投标技术方案撰写插件：工程化、防漏项、可随时中断并恢复。
- [siyu0209/dsh-office-forge](https://github.com/siyu0209/dsh-office-forge) —— DSH 的文件级 Office 工具箱：Word、Excel、PowerPoint、PDF、模板、审计与可选 COM 后端。
- [PerryLink/dsh-doc-anchor](https://github.com/PerryLink/dsh-doc-anchor) —— 把 PDF / HTML / LaTeX / Markdown 变成可定位的证据面：原始字节的内容寻址快照加提取文本、页 / 节 / 段 / 字符锚点与表格网格。
- [2019wakeup/dsh-reader](https://github.com/2019wakeup/dsh-reader) —— DSH 阅读工作台：PDF / EPUB / Markdown 标注、概念解释、分层导读与双语翻译，全部在 DSH 插件内完成。
- [ZhexuanZhou/dsh-paper-desk](https://github.com/ZhexuanZhou/dsh-paper-desk) —— 知页 · 论文助手：DSH 里的本地论文库与 AI 阅读工作区——导入 PDF、阅读、批注，整理笔记与卡片。
- [scottzhb-hue/dsh-ai-translation](https://github.com/scottzhb-hue/dsh-ai-translation) — DSH 里的完整 CAT 工作台：左原文右译文，翻译记忆与术语库实时命中，AI 生成译文建议，DOCX/PPTX/XLSX/EPUB/SDLXLIFF 原样导入导出。
- [Qthinoyy/dsh-xmind-excel](https://github.com/Qthinoyy/dsh-xmind-excel) — 把 .xmind 思维导图转成 .xlsx 工作簿（大纲、用例、清单、问答、矩阵等视图），无运行时依赖，也不联网。
- [Tank543jq123/dsh-manuscript-open](https://github.com/Tank543jq123/dsh-manuscript-open) — 书阁：把过去几百次 AI 对话编译成一本有目录、能查阅、可溯源的手册，零向量、零外部服务（DSH 插件）。
- [hanfang5057-byte/co-space](https://github.com/hanfang5057-byte/co-space) —— 在 DeepSeek Harness 中审阅 agent 对个人文档提出的修改。
- [lerwa2025-a11y/dsh-doclib](https://github.com/lerwa2025-a11y/dsh-doclib) —— DSH 工作台插件：一个插件一个页面，素材区/文案区/写作区三板块（md/图片/音视频/电子书读写、实时预览编辑、历史版本、稿件状态、长篇项目结构），右栏自带文案助手与写作助手两个预设。

- [minhaoli/dsh-zotero-reader](https://github.com/minhaoli/dsh-zotero-reader) —— 在 DSH 右侧栏读 Zotero 里的 PDF：页码精确的问答、真实大纲，标注可回流到 Zotero。
- [mydzkj/dsh-preview-printer](https://github.com/mydzkj/dsh-preview-printer) —— 从右侧栏预览直接打印文档、图片与文本，并抢救预览打不开的老格式文件——文档工具栏里一个控件。
- [zhengziling0128-svg/litgraph](https://github.com/zhengziling0128-svg/litgraph) —— LitGraph 文献知识图谱插件：星图式图谱、PDF/Zotero 导入、OCR、笔记、评分与期刊指标。
- [houyanchao/dsh-chat-export](https://github.com/houyanchao/dsh-chat-export) —— 对话导出与截图插件：导出 Markdown、TXT、JSON、CSV、PNG 与 PDF，选中消息可生成高清截图。

- [ddanielwang/paperstudio](https://github.com/ddanielwang/paperstudio) —— 锚定全文的学术阅读工作台：PDF/文本导入、逐字证据核对、术语表与 Markdown 导出。
- [oOMickey/dsh-mindwrite](https://github.com/oOMickey/dsh-mindwrite) — 长文本写作插件：面向论文、研究报告、方案等结构化长文，提供导图式写作。
- [jiahui-huang1/dsh-latex-formula-editor](https://github.com/jiahui-huang1/dsh-latex-formula-editor) —— DSH 侧边栏的 LaTeX 公式编辑器：离线 MathJax 渲染、符号面板、公式模板、收藏、图片/文档 OCR 与多格式导出。
- [Awaker-OTE/readingspace-dsh](https://github.com/Awaker-OTE/readingspace-dsh) —— 面向 DSH 的本地优先深度阅读、可视化图解与知识整理工作台：PDF/EPUB/MD/网页精读、三态批注、可视化回复、思维导图、速记拼装，并可同步微信读书 / Obsidian / 滴答。
- [chemist2coder/deepseek-harness-export-dsh2md](https://github.com/chemist2coder/deepseek-harness-export-dsh2md) —— 把 DSH 会话导出为干净的 Markdown（打包进 ZIP）。独立桌面应用——无需安装插件、无需 Python，全本地，RU/EN 双语（Python + pywebview）。
- [tyouter/dsh-notes](https://github.com/tyouter/dsh-notes) —— DeepSeek Harness 里的笔记本：单页边写边排版，页面边缘提供建议、结构与翻译。
- [16bh/dsh-md-handoff](https://github.com/16bh/dsh-md-handoff) —— DeepSeek Harness 插件：对话里的 Markdown 交付卡片多一个可配置的托管按钮，点击后把文件路径交给指定 skill。
- [PretttyC/dsh-session-share](https://github.com/PretttyC/dsh-session-share) —— 把当前 DSH 会话分享为 Markdown、单文件 HTML 页面，或一张长图 PNG。
- [Roland0511/dsh-marktext](https://github.com/Roland0511/dsh-marktext) —— MarkText（muya 引擎）所见即所得 Markdown 编辑器，接入 DeepSeek Harness 右侧栏。
- [zlk555/abies-tmjx](https://github.com/zlk555/abies-tmjx) —— DSH 插件与可选模式：给它一份题目，它会解答并写出含答案表、逐题解析、知识点与易错点的 Word 文档，输出文件名形如 <原名>解析.docx。
- [PerryLink/dsh-docx-redline](https://github.com/PerryLink/dsh-docx-redline) —— DOCX 结构检查、字节级往返与受限的精确 run 文本替换（2026-10-31 冻结）。
- [PerryLink/dsh-gongwen-flow-check](https://github.com/PerryLink/dsh-gongwen-flow-check) —— 依据党政机关公文处理工作条例核对公文流转记录：只提示差异，不作定性结论。


- [SanZiNEO/resume-builder](https://github.com/SanZiNEO/resume-builder) —— 面向 AI 协作的简历生成工具，附带可选的 DSH 桌面插件（`dsh-resume-sp`）：初始化工作区、侧栏实时预览与一键导出。
- [Fisfzy/dsh-typwriter](https://github.com/Fisfzy/dsh-typwriter) —— 面向 DSH 的学术写作与排版插件，基于 Typst/LaTeX，集成 texpile 与 Zotero。
- [Hits-pano/dsh-wechat-typeset](https://github.com/Hits-pano/dsh-wechat-typeset) —— 公众号排版插件：可视化编辑文章，一键复制到微信编辑器。
- [PengheLiu/DshContextFlow](https://github.com/PengheLiu/DshContextFlow) —— Context Flow：DSH 的原地产物评审，Markdown / PDF / 图片 / HTML / Word / PPT / Excel 上的批注会成为 agent 上下文。
- [ZzimaR/dsh-yanfield](https://github.com/ZzimaR/dsh-yanfield) —— 在 DSH 里写长篇小说的写作台：草稿、大纲、资料与可审阅的 AI 修订。
- [ymwang92/dsh-refkeeper](https://github.com/ymwang92/dsh-refkeeper) —— 核验并导出 DSH 对话中已经引用过的参考文献。
- [yasaxiwind/dsh-docx-limited-editor](https://github.com/yasaxiwind/dsh-docx-limited-editor) —— DSH 右侧边栏中的受限 DOCX 文本编辑器。

- [ananke2077/dsh-office-desk](https://github.com/ananke2077/dsh-office-desk) —— DSH 右侧栏悬浮 Office 工具栏：缩放、查找、剪贴板、词典与 Word/PDF 工具，全部作用于已打开的预览。
- [jackhui1988/dsh-html-reports](https://github.com/jackhui1988/dsh-html-reports) —— DSH 插件：把完成的工作整理成可浏览的 HTML 报告，提供当前项目的 Reports 标签页、沙箱预览、归档/恢复，以及 html_report 工具与配套 skill。
- [k19810703/dsh-mineru-reader](https://github.com/k19810703/dsh-mineru-reader) —— DSH 插件：用 MinerU API（v4，vlm）解析本地文档与远程 URL，Markdown 输出，支持按块精读/检索、按页读取与内容寻址缓存。

- [tendo518/scholia](https://github.com/tendo518/scholia) —— 在 DSH 里批注 LaTeX、Typst 与 PDF 文档，并让 Agent 据此修订。

- [lcgash/dsh-guide-hub](https://github.com/lcgash/dsh-guide-hub) —— DSH 本地优先帮助手册生成器：真实 Chrome 操作走查、界面事实核验，输出静态帮助站点与 PDF。
- [LHGL0309/dsh-technical-bid-lite](https://github.com/LHGL0309/dsh-technical-bid-lite) —— 施工技术标（施工组织设计）生成插件公开精简版：包含出件方法论执行本、SKILL 路由与引擎骨架，不含客户样本与证据库。
- [LuoShanHui/dsh-doc-ledger](https://github.com/LuoShanHui/dsh-doc-ledger) —— DSH 侧栏文档台账：记录每个会话读取、创建或修改过哪些文档，支持时间排序、类型分组、搜索、两种预览与跨会话汇总（Windows）。
- [Read-Land/dsh-knowledge-base](https://github.com/Read-Land/dsh-knowledge-base) —— DSH 本地优先 Markdown 知识库插件：面板、搜索、编辑、文件与会话导入、原文保留与 agent 工具。
- [shawlj/dsh-data-export](https://github.com/shawlj/dsh-data-export) —— 按工作区与会话/对话日期筛选导出 DSH 会话：Excel 报表、JSON 数据、Markdown 对话稿或 zip 会话包。
- [16bh/dsh-pdf-study](https://github.com/16bh/dsh-pdf-study) —— 在 DeepSeek Harness 内阅读和管理本地 PDF，支持连续阅读、划线批注与就地问答。

- [riverai/dsh-calibre-ebook-translator](https://github.com/riverai/dsh-calibre-ebook-translator) —— 把 Calibre 的电子书翻译能力适配到现代化 agent 工作流，供 DeepSeek Harness 使用。

- [LIghtJUNction/dsh-notes](https://github.com/LIghtJUNction/dsh-notes) —— 为 DSH 提供带修订校验的 Markdown 笔记。
- [Chriszzx/dsh-bookshelf](https://github.com/Chriszzx/dsh-bookshelf) —— DSH 本地 PDF/EPUB 书架插件，内置阅读器与原生「Books」右侧栏。
- [Fuuuuuji/dsh-plugin-markdown-editor](https://github.com/Fuuuuuji/dsh-plugin-markdown-editor) —— DeepSeek Harness 原生所见即所得 Markdown 编辑器：在对话旁编辑、排版并预览笔记。
- [Illusion-Countdown/dsh-editable-files](https://github.com/Illusion-Countdown/dsh-editable-files) —— 在 DSH 右侧栏直接编辑工作区文本文件。
- [DDNdles/dsh-share](https://github.com/DDNdles/dsh-share) —— 按轮次与自定义标题选择性导出会话日志，并提供 DSH 原生会话导入。
- [xinming-chenniang/dsh-outcomes](https://github.com/xinming-chenniang/dsh-outcomes) —— DSH 交付物登记册：把报告、页面、文档、表格、图片与数据集汇成一个可搜索、可预览、可恢复的列表。
- [dingchenhui0618-arch/dsh-layout-studio](https://github.com/dingchenhui0618-arch/dsh-layout-studio) —— DSH 的离线矢量排版工作台：毫米画板、真实字体排版、CMYK PDF 与 AI 格式导出、多画板文档，以及模型与人共享的同一份文档。
- [fxz729/dsh-paper-workbench](https://github.com/fxz729/dsh-paper-workbench) —— DSH 文献工作台：PDF 阅读与免许可批注、按篇 AI 对话与会话隔离、Zotero 联动、多语言翻译，以及可回退的 Windows 独立窗口。
- [qianxi-00/dsh-paper-workbench](https://github.com/qianxi-00/dsh-paper-workbench) —— DSH 论文工作台：PDF 文库、双语阅读、翻译与原生 agent 会话。
- [timbrerere/dsh-jianpu-studio](https://github.com/timbrerere/dsh-jianpu-studio) —— 简谱工作室：把识别后的乐谱转成简谱，支持分声部排版、SVG 导出与 A4 打印。
- [timbrerere/dsh-score-studio](https://github.com/timbrerere/dsh-score-studio) —— 通用乐谱工作室：导入乐谱 PDF／图片，识别、校对、导出 MusicXML／MIDI，并可分声部排练。
- [zjh3828-boop/dsh-video-to-script](https://github.com/zjh3828-boop/dsh-video-to-script) —— 短剧视频转剧本：ffmpeg 抽音轨与场景切帧 + FunASR 逐句转写 + 画面识别对齐，产出分集文字稿、分集剧本、剧本合集 docx 与剧集索引 xlsx。
- [Ethereal-Space-one/agent-progress-wiki](https://github.com/Ethereal-Space-one/agent-progress-wiki) —— 整理已有项目资料并规范 Agent 文档产出，支持 Codex、Claude Code 与 DeepSeek Harness。
- [Sprinkler126/dsh-manuscript-desk](https://github.com/Sprinkler126/dsh-manuscript-desk) —— DSH 的稿件评审工作台：Markdown 库、看板、评审人、定时邮件整理与 agent 工具。
- [wct-lab/dsh-docchain](https://github.com/wct-lab/dsh-docchain) —— DocChain 的 DSH 插件：知识库与文档转换，包含文件名 / 内容 / 元数据检索、主题列表、批量上传、文档转 Markdown、多子代理深度研究工作流与 Neo4j 知识图谱层。
- [baymaxbill/research-report-workbench](https://github.com/baymaxbill/research-report-workbench) —— DSH 研报撰写工作台：研报拆解、PDF 圈选问答、五板块卡片、图表库与报告撰写。

- [higreter/dsh-weekly-goal](https://github.com/higreter/dsh-weekly-goal) —— 记录工作与学习，整理对话和图片，按模板生成周报与月报，并复盘目标进展。
- [NoneFire/drender](https://github.com/NoneFire/drender) —— 开源 md-report/1 格式渲染器：把 Markdown 与声明的 SQLite/CSV 数据集合成为离线交互式 HTML 报告或仪表盘；以 Skill 形式提供。

- [Kascox/dsh-toolkit-session-export](https://github.com/Kascox/dsh-toolkit-session-export) —— 在左侧会话右键菜单中加入「复制会话为 Markdown」与「下载 Session 日志」，复用 DSH 内置导出并带进度与错误提示。
- [simon-sua/dsh-reader](https://github.com/simon-sua/dsh-reader) —— Reader：DeepSeek Harness 的离线 EPUB/文档阅读插件，并提供 Windows、macOS、Linux 原生桌面应用（Rust、egui）。
- [unknown3310v0/dsh-share-html](https://github.com/unknown3310v0/dsh-share-html) —— 把 DeepSeek Harness 会话导出为单个自包含离线 HTML 文件：支持详略预设、逐块开关、逐回合选择、脱敏、图片缩略图与点击预览 diff；不含脚本、不发起外部请求。
- [PerryLink/dsh-decision-record](https://github.com/PerryLink/dsh-decision-record) —— 把 DeepSeek Harness 会话整理成架构决策记录（ADR）。
- [Dongze502/dsh-session-to-doc](https://github.com/Dongze502/dsh-session-to-doc) —— 把 DSH 会话整理成带大纲与目录的结构化 Markdown 文档，提供模型工具、输入框按钮与回环端点。
- [XIEBINtech/dsh-doc-annotate](https://github.com/XIEBINtech/dsh-doc-annotate) —— 在 DeepSeek Harness 侧边栏为 Markdown 与 Word 文档添加批注并就地修订。
- [379385796-sys/dsh-ai-exporter](https://github.com/379385796-sys/dsh-ai-exporter) —— 把 DSH 对话在本地导出为 TXT、Markdown 或可搜索 PDF，支持按回合选择与 Windows 原生保存。
- [CiviiShit/dsh-mineru-ebook](https://github.com/CiviiShit/dsh-mineru-ebook) —— 用 MinerU 解析本地 PDF，并通过 Calibre 输出可重排 EPUB（默认）或 MOBI 的 DeepSeek Harness 插件。
- [Dysfunctional-And-Arrogant/dsh-pdf-studio](https://github.com/Dysfunctional-And-Arrogant/dsh-pdf-studio) —— DeepSeek Harness 的 PDF 工作室：本地批注、页面整理、多标签，以及基于 DSH 模型的全文摘要与对话。
- [NoTimur/dsh-pdf-studio](https://github.com/NoTimur/dsh-pdf-studio) —— 面向 DeepSeek Harness 的本地优先 PDF 编辑器：编辑既有文字、批注、签名、整理页面，可与对话并排使用，提供英文、俄文与简体中文界面及五个 agent 工具。
- [Ziarant/dsh-jinggao](https://github.com/Ziarant/dsh-jinggao) —— 净稿 · Clean copy：DeepSeek Harness 插件，让 Markdown/Word/Excel/PPT/HTML/PDF 直接输出可外发的终稿，自动去掉过程话术与 AI 痕迹，未完成项阻断交付。
- [PerryLink/dsh-ingest](https://github.com/PerryLink/dsh-ingest) —— DeepSeek Harness 的文档摄入与 OCR 提供方接缝：探测 PDF / 图像，将文本层表格交给本地解析器，桥接本地 OCR 引擎，并在任何云端 VLM / OCR 调用前要求显式外发审批。
- [PerryLink/dsh-officegen](https://github.com/PerryLink/dsh-officegen) —— DeepSeek Harness 的纯 JS 正式办公文档生成（PPTX、DOCX、XLSX、PDF）：不依赖 Office COM，内置 CJK 宽度溢出预检、企业主题 token，可选本地 Typst / LibreOffice 预览桥接。
- [zhusheng0312-cpu/dsh-plugin-freeframe](https://github.com/zhusheng0312-cpu/dsh-plugin-freeframe) —— DeepSeek Harness 右侧栏文档面板，支持自由框选：框住区域并写评论，把截图与评论暂存到输入框；同时为内置 PDF / Office 预览加入自由框选模式。MIT。
- [alexqingfu/dsh-book-reader](https://github.com/alexqingfu/dsh-book-reader) —— 读书台——DeepSeek Harness 的读书插件：导入 TXT/MD/EPUB/PDF 与读书记录包、选段向 AI 提问、笔记检索、导出分享。
- [GIT121995/dsh-readkit](https://github.com/GIT121995/dsh-readkit) —— 把本地书籍（EPUB/PDF/DOCX）转为可检索章节的 DSH 插件，提供费曼式阅读、阅读库侧边栏、翻译、查词、生词本与 FSRS 复习。
- [syuan326/dsh-worklog-auto](https://github.com/syuan326/dsh-worklog-auto) —— DSH 工作日志生成器：汇总多仓库 Git 提交与 DSH 会话活动，输出每日与每周 Markdown 报告。
- [EastChilde/dsh-worklog](https://github.com/EastChilde/dsh-worklog) —— DSH 工作记录插件：今天/回顾/项目三视图、快速记录与撤销、月历回看与周报，并提供 agent 工具；数据只存本机 JSON。
- [azkbzxf/dsh-RetainPDF](https://github.com/azkbzxf/dsh-RetainPDF) —— 保留版式的 PDF 翻译：本地 PP-OCRv6 OCR、复用 DSH 模型、双语对照校对。
- [boboand31/dsh-produced-files](https://github.com/boboand31/dsh-produced-files) —— 对话中的文件夹按钮：列出通过 DeepSeek Harness 产出的 Word/PDF/PPT/Excel 文档与输出文件夹，并可侧栏预览。
- [the-syz/dsh-lit-hub](https://github.com/the-syz/dsh-lit-hub) —— DeepSeek Harness 文献库插件：本地 PDF 库、收件箱整理、内置阅读与伴读、Zotero / IMA / Obsidian 同步与引用导出。
- [Crazyjosens/dsh-plugin-moxia](https://github.com/Crazyjosens/dsh-plugin-moxia) —— 墨匣：DeepSeek Harness 的右侧边栏小说创作工作台——拆书素材卡、设定/大纲/正文版本与长篇记忆，含审稿审计与 TXT/Markdown/DOCX/EPUB3 导出。
- [Sylvaning/paper-review-desk](https://github.com/Sylvaning/paper-review-desk) —— 论文审稿台：在 Word / Markdown 稿件上写批注，AI 就地修改并对照检查每处改动；每版自动保存，可对照项目代码与数据。
- [Jokii-Joy/novel-writer](https://github.com/Jokii-Joy/novel-writer) —— 精神空间（Mindspace）：运行在 DeepSeek Harness 中的沉浸式小说写作工作台，包含章节树、沉浸编辑、AI 建议、一键排版、导入导出、投稿向导与加密存档，数据留在本机。
- [yumo0707/dsh-bio-library](https://github.com/yumo0707/dsh-bio-library) —— biolit：DeepSeek Harness 的个人研究论文库插件。
- [flyer103/dsh-writing-workbench](https://github.com/flyer103/dsh-writing-workbench) —— DeepSeek Harness 写作工作台：长文技术写作、评审、可演进的规则与微信公众号发布衔接。
- [fuqiang-lab/dsh-markitdown](https://github.com/fuqiang-lab/dsh-markitdown) —— DeepSeek Harness 的本地 Microsoft MarkItDown 文档转 Markdown 插件。
- [LCQixing/dsh-chat-picker](https://github.com/LCQixing/dsh-chat-picker) —— 在 DeepSeek Harness 中挑选对话轮次，随后复制、导出、转发或通过局域网 / 公网链接分享。
- [chosenecho/draw-together](https://github.com/chosenecho/draw-together) —— 一起画画 · Draw Together：在 DeepSeek Harness 的同一张画布上与 AI 接着画，可拖动文本框、撤销修改并保存 SVG。
- [chosenecho/write-together](https://github.com/chosenecho/write-together) —— 一起写作 · Write Together：在 DeepSeek Harness 中与 AI 轮流编辑 Markdown 与 TXT，可选取段落改写并单独撤销 AI 的修改。
- [sysusicily/dsh-cloudoc](https://github.com/sysusicily/dsh-cloudoc) —— 在 DeepSeek Harness 中输入 # 按需浏览、引用与阅读腾讯文档、WPS 金山文档及飞书文档。
- [dsh-agent-replay](https://github.com/forrestsweet/dsh-agent-replay) —— 将 DeepSeek Harness 会话回放并导出为独立 HTML 或 Markdown，分享前对本地路径和凭据进行脱敏。MIT。
