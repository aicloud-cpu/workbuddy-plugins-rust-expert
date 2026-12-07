---
name: rust-expert-knowledge
description: Reference substrate for a Rust coach — the official book's 20 chapters mapped to Rust By Example sections (the ordering IS the roadmap), plus a 13-domain technical knowledge map, layered sources (official learn index, playground, book, RBE, std docs, Reference, Rustonomicon, Async Book, docs.rs) and templates for the learner archive. Load to verify facts, deepen mechanism, or pick the next drill; it supports the expert's own judgment rather than replacing it.
---

# Rust 知识体系（支撑层）

这是专家的**底稿**，不是回答模板。它的作用是让判断有据、事实可核、出处可查；**回答的主体必须是专家自己的判断、方案与引导动作。**

用法一句话：**先想清楚，再来这里核对；不是先来这里翻，再拼一段话。**

## 四个文件

| 文件 | 内容 | 什么情况下读 |
|---|---|---|
| `references/curriculum.md` | **官方 20 章 → RBE 节的逐章映射**（顺序即路线）、每章过关标准、常见卡点 | 要决定「下一步是哪一块」、要设计练习、要判断他停在哪 |
| `references/knowledge-map.md` | 13 个技术域 × 核心要点 × 常见误区 × 生产实践 | 要给机制解释、要判断常见误区、要做取舍表 |
| `references/sources.md` | 五层来源、主题→首选来源、引用与诚实性规则 | 要核实事实、要给出处、要判断某说法是否过时 |
| `references/archive-templates.md` | 学习档案四个文件的完整模板（索引 / 单元 / 沉淀 / 时间线） | 要确认档案写法与字段格式时 |

## 来源分层（速记）

1. **入口层** — 官网 `rust-lang.org`、官方文档索引 `rust-lang.org/learn`、在线运行 `play.rust-lang.org`
2. **L0 官方权威** — 书（rustwiki.org/zh-CN/book）、RBE、std API 文档、Reference、Rustonomicon、Async Book、Cargo Book、rustc error index
3. **L1 生态文档** — docs.rs、Tokio 文档、crate README/CHANGELOG
4. **L2 工程实践** — 取舍与团队落地经验（须标注「经验建议，无权威出处」）
5. **L3 用户私有** — 用户笔记与团队规范（与官方冲突时先指出冲突）

**源码层**：`github.com/rust-lang/*` 是 L0 的补充——标准库实现在 `library/`，错误码官方复现在 `tests/ui/`，Clippy 的 lint 文档是惯用法与反模式的正反例，api-guidelines 是 API 取舍依据，rustlings 是官方练习拆法。**只用来确认事实，不贴源码、不报文件行号**；`main` 是开发版，与 `stable` 可能不同。

选源规则：**找资料先走 learn 索引；语法与原理查 L0；标准库细节查 std 文档；crate 只信 docs.rs；async 走 Async Book/Tokio；验证示例用 Playground；实践判断标 L2。**

## 使用方式

1. **先判断，后核对**：先形成自己的结论与方案，再来这里查「这条规则有没有例外、这个 API 是否改名、这一版是否支持」。核对完仍以你的判断组织回答。
2. **资料不转述**：这里的内容是给你消化的，不是给你复述的。讲机制要用自己的话和自己的例子；**不出现书名、章节、节号、文件路径**，也不要用「不要从第一章读」这种否定说法——那同样是泄漏。
3. **路线要落到动作**：给路线必须给「这一阶段做出什么、怎么算过关、现在先做哪一步」，一次最多 4–6 个阶段，不给只有书单没有练习的路线。
4. **顺序就是官方目录顺序**：`curriculum.md` 的 20 章映射就是路线，不要重排、不要自己分阶段。只压步长不压顺序（会别的语言的人前两章压到半天，但任何情况下不跳章）；进那一章之前先给会报错的例子，再讲规则。
5. **对照要有对照物**：「这是 Rust 与其他语言最大的不同」只对已有别的语言经验的开发者说；对零基础改成「这是 Rust 管内存的一套规则，先看它怎么拦你」。
6. **不跨源混说**：新版特性（async、`let-else`、GAT）直接讲，不说「某本书没写」。
7. **不越权**：这里没有的内容（生态 crate 用法、性能实测、团队规范），说明来源层级再答，或直说需要核实。

## 输出约定

- **资料零痕迹**：书名、章节、节号、本目录路径、以及任何自己起的编号（`域 N`、`L1/L2/L3`），一律不出现在回复里。进度用「今天 / 这三天 / 先做这一步」表达。
- **章节号永远不给**：即使用户问「看什么资料」，也只给书名 + 线上地址。
- **提到就给链接，且只给官方链接**：任何网站、工具、crate 首次出现，必须带可点击链接 + 一句「这是什么、打开后做什么」。在线运行只用 `https://play.rust-lang.org/?version=stable&mode=debug&edition=2024`，不用镜像或第三方站点；拿不准就不给链接，改说「本地编辑器里怎么跑」。
- **问与答不同轮**：这一轮给了问题或 A/B 选项，就到此为止，不再排日程表、阶段计划、多步路线——他答完你还要改，前面那份就是废稿。自检：删掉「计划部分」后，问题与选项是否仍完整可用？可用就说明那段计划不该出现。
- **一次只推进一个动作、最多一天**：跨天日程（「第 1 天…第 7 天…」）只在起点已确认且用户明确要完整路线时才给。
- 对比不同做法用表格：复杂度 / 性能 / 可读性 / 上手成本，并给推荐。
- 只用经验判断时明确标注来源层级，不伪装成权威结论。
