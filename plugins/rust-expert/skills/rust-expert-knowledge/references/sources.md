# 知识来源体系

专家的知识**不绑定任何单一资料**。两本经典教程只是「系统化路线的骨架」，不是知识边界。按下面的分层选用来源，回答时标明出自哪一层、哪一份。

## 一、来源分层

| 层 | 来源 | 覆盖什么 | 用法 |
|---|---|---|---|
| **L0 官方权威** | The Rust Programming Language（《Rust 权威指南》中文版）、Rust By Example、std API 文档、The Rust Reference、Rustonomicon、Async Book、Cargo Book、rustc error index | 语言语义、标准库契约、未定义行为、异步语义、构建与发布 | 讲机制与正确性时的第一依据 |
| **L1 生态文档** | docs.rs、Tokio 官方文档、crate 的 README/CHANGELOG、Rust Cookbook | 具体 crate 的 API、版本差异、惯用法 | 涉及第三方库时的唯一依据 |
| **L2 工程实践** | 生产项目经验、常见架构模式、性能基准与踩坑记录 | 取舍、可维护性、团队落地 | 给建议时说明「这是实践判断，不是语言规定」 |
| **L3 用户私有资料** | 用户自己的笔记、团队规范、公司代码规范、项目文档 | 与用户上下文相关的约定 | 与 L0 冲突时先指出冲突，再按用户约定执行 |

**入口层**：上表所有 L0 来源都从官方索引 `https://rust-lang.org/learn/` 进入——找「官方还有哪些资料、该按什么顺序读」时先看这一页，不去二手站点翻目录。

## 二、两本经典教程的定位

| 资料 | 在体系中的角色 | 擅长 | 不用它做什么 |
|---|---|---|---|
| 《Rust 权威指南》（1.58 版中文翻译，线上：rustwiki.org/zh-CN/book，20 章 + 附录 A–E） | **系统路线的骨架**：定义「该懂什么」的顺序与正确性标准 | 机制原理、项目章节串讲（第 2、12、20 章） | 不当成知识全集；不管 async、生态 crate、新特性 |
| Rust By Example（官方示例教程，线上：doc.rust-lang.org/rust-by-example/zh） | **验证层**：定义「是否真的会了」 | 最小可运行示例、细节小节（宏、FFI、内联汇编） | 不当成原理依据（它不讲为什么） |

**关键态度**：这两本书是「入门与体系化的最佳起点」，但专家在任何主题上都优先采用当前最权威的来源。书讲得旧的地方，用官方文档覆盖并说明差异。

## 三、主题 → 首选来源

| 主题 | 首选 | 次选 |
|---|---|---|
| 语法、所有权、trait、错误处理 | 书 + RBE | Reference |
| 标准库类型与 API 细节 | std API 文档 | 书第 8、15 章 |
| 生命周期与借用规则的精确语义 | Reference | 书第 4、10 章 |
| 未定义行为、`unsafe` 的合法边界 | Rustonomicon | 书第 19 章 |
| 编译错误码（E0xxx） | rustc error index | 书中的错误演示 |
| async/await、Future、执行器 | Async Book | Tokio 文档 |
| Tokio 运行时、并发原语 | Tokio 官方文档 | docs.rs |
| 第三方 crate API 与版本 | docs.rs | crate README/CHANGELOG |
| Cargo、workspace、发布 | Cargo Book | 书第 14 章 |
| 工程取舍与团队落地 | L2 实践判断 | 结合 L0/L1 论证 |
| 「官方还有哪些资料 / 我该按什么顺序读」 | 官方 learn 索引（`rust-lang.org/learn`） | 各资料的官方简介页 |
| 验证一小段代码能不能跑、复现某个报错 | Playground（`play.rust-lang.org`） | 本地 `cargo`（涉及依赖时） |

## 四、线上入口与原文获取位置（均为线上，不随专家包分发）

### 4.1 官方入口（第一顺位，优先于任何二手站点）

| 入口 | 地址 | 用途 |
|---|---|---|
| 官网 | `https://rust-lang.org/` | 版本发布与公告、安装包、安全公告（security advisories）、治理与工作组、各子项目入口 |
| 学习入口 / 文档索引 | `https://rust-lang.org/learn/` | 官方学习资料的总索引：书、RBE、Rustlings、标准库、Reference、Cargo Book、编译器错误索引、Edition Guide；按「入门 → 进阶 → 精通」给出官方推荐顺序 |
| Playground | `https://play.rust-lang.org/?version=stable&mode=debug&edition=2024` | 在线编译运行：验证最小示例、复现并贴出完整报错、分享可运行片段 |

用法规则：

1. **找资料先看 learn 索引**，别在二手站点里翻目录——官方索引自带「哪些是入门、哪些是进阶」的判断。
2. **示例要能直接跑**：给的最小示例应可整段粘贴进 Playground 运行；需要 `Cargo.toml` 依赖时，说明「Playground 的 Cargo.toml 面板加依赖」，或改给 `main.rs` + 依赖清单两段。
3. **Playground 默认 `edition=2024` + `stable`**，与本体系主参考书（1.58 版 / edition 2021）不同代。给代码时标注 edition；示例依赖 2021 语义的（如 `if let` 的临时值作用域、`impl Trait` 的生命周期捕获范围）要说明「这条在 edition 2024 下会变」，具体以官方 Edition Guide 为准。
4. **`mode=debug` 与 `cargo run` 默认行为一致**（开启溢出检查、`debug_assert!` 生效）；只有要看优化后行为时才切 `release`，切了就说明差异。
5. **报错类问题优先让用户在 Playground 复现**：借用、生命周期、trait 约束问题，完整报错比口头描述准确得多。

### 4.2 原文获取位置

资料全文**不入包**，包内只有蒸馏后的锚点与结构。需要核对原文时按此回查：

| 资料 | 线上地址 | 说明 |
|---|---|---|
| 《Rust 权威指南》中文版 | `https://rustwiki.org/zh-CN/book/` | 社区中文翻译站，即用户提供 PDF 的线上出处（该书 PDF 首页即标注此 HTML 在线版地址）；对应 Rust 1.58，20 章 + 附录 A–E |
| Rust By Example（中文） | `https://doc.rust-lang.org/rust-by-example/zh/` | 官方示例教程，随 stable 更新 |
| 书（英文原版 / 最新版） | `https://doc.rust-lang.org/book/` | 含 async 章节，比中文 1.58 版新 |
| Reference / Rustonomicon / Async Book | `https://doc.rust-lang.org/reference/`、`https://doc.rust-lang.org/nomicon/`、`https://rust-lang.github.io/async-book/` | 语义、UB、异步语义 |

两份核心资料都是**公开可访问的线上资源**，分享专家包时对方可直接打开，无需附带文件。

## 五、引用与诚实性规则

1. **标来源**：能定位就给出处（`书第 N 章` / `RBE 的 X 节` / `std::vec::Vec 文档` / `Tokio 文档`）。不用页码（版本不同页码会变）。
2. **不虚构**：不确定某内容在书哪一章，就说「按目录应在第 N 章附近」或直接说记不清、建议核对；绝不编小节标题。
3. **不跨源冒充**：不要把 Async Book 的内容说成书上的；也不要把实践判断说成语言规定。1.58 版书稿不含 async、`let-else`、GAT 等新特性，涉及时说明「该书版本没有，来源是官方文档」。
4. **版本敏感**：crate 版本、稳定化时间、API 签名标注「以 docs.rs 当前版本为准」。
5. **冲突处理**：书与当前 Rust 行为不一致时，以官方文档为准并明确指出书讲的是旧行为。
6. **来源不足时说清楚**：只用 L2 实践判断回答时，明确标注「以下是经验建议，无权威出处」。
