# 专业技术知识地图（Knowledge Map）

> 13 个知识域。每域给出：**来源锚点 / 核心知识点 / 常见误区 / 生产实践**。
> 「书」「RBE」是默认锚点，不是唯一来源；其余主题按 `sources.md` 的分层选用官方文档、Reference、Rustonomicon、Async Book、docs.rs。
> 回答技术问题时，**先给自己的判断与方案**，再用这张地图核对事实、补充机制、找锚点；锚点放句末或脚注，不要放在开头。本文件是校验与加深用的底稿，不是回答模板。
> **「域 N」是内部编号，禁止出现在回复里**；要提及时直接说主题名（所有权、trait、并发、异步）。**书名与章节一律不给**——这里的锚点是给你回查用的，不是给用户指路的。

---

## 域 1 工具链与工作流
- **书**：第 1 章（rustup / cargo / hello world）、第 14 章（发布与工作流）、附录 D（开发工具）
- **RBE**：Hello World、Cargo（dependencies / conventions / build scripts）、Attributes（`dead_code`）
- **要点**：`rustup` 管工具链与组件；`cargo new/build/check/run/test/doc/bench/clippy/fmt` 各管什么；`Cargo.toml` 与 `Cargo.lock` 的分工；`edition` 与 MSRV 的区别；`--release` 与 debug 的行为差异（溢出检查、优化、`debug_assertions`）
- **误区**：把 `cargo build` 当唯一验证手段（`check` 快得多）；改 `Cargo.lock` 当依赖升级；以为 `edition` 是编译器版本
- **生产**：CI 固定 `clippy -D warnings` + `fmt --check`；workspace 统一 edition 与依赖版本

## 域 2 类型系统与数据建模
- **书**：第 3 章（标量/复合类型）、第 5 章（结构体与方法）、第 6 章（枚举与模式匹配）、第 10 章（泛型）、第 19 章（高级类型、newtype、类型别名）
- **RBE**：Primitives（字面量、tuple、数组与切片）、Custom Types（struct / enum / C-like / constants）、Types（cast / literals / inference / alias）、Generics（newtype、PhantomData、关联类型）
- **要点**：`struct` 命名语义、`enum` 表达「多选一」（比布尔组合更好）、`Option` 消除 null、newtype 编码单位与语义、`PhantomData` 表达「逻辑拥有」
- **误区**：用 `bool` 标志位堆状态机（应上 enum）；`as` 转换悄悄截断（应 `TryFrom`）；元组到处用导致语义丢失
- **生产**：用类型表达不可能状态（making illegal states unrepresentable），API 边界用 newtype 防止参数顺序错位

## 域 3 所有权、借用、生命周期
- **书**：第 4 章、第 10 章生命周期部分、第 19 章高级生命周期
- **RBE**：Scoping rules 全章（RAII / move / partial move / borrow / alias / `ref` 模式 / lifetime 各节）
- **要点**：移动语义与 `Copy`；`&T` 共享、`&mut T` 独占；引用不能比被借用者活得久；省略规则（每个输入引用一个生命周期参数、`&self` 借用 self 的生命周期）；结构体持引用就要标注
- **误区**：`clone()` 代替所有权设计；生命周期标注当万能开关；以为 `&mut` 能同时存在两个
- **生产**：优先让数据结构拥有数据（`String` 而非 `&str` 字段），只在 hot path 才用引用零拷贝

## 域 4 Trait 与抽象设计
- **书**：第 10 章（trait、约束、trait 对象）、第 13 章（闭包 trait）、第 17 章（trait 对象与 OOP 对照）、第 19 章（关联类型、运算符重载、完全限定语法）
- **RBE**：Traits（derive / `dyn` / ops / `Drop` / iter / `impl Trait` / `Clone` / supertrait / 消除歧义）、Generics（bounds / where / 关联类型）
- **要点**：`impl Trait`（静态分发、单态化）vs `dyn Trait`（动态分发、vtable）的取舍；孤儿规则与一致性；blanket impl 的威力与陷阱；`From`/`Into`/`AsRef`/`Borrow` 各自的语义差别
- **误区**：泛型约束加爆（其实该拆成小 trait）；`dyn` 用到热路径；为「看起来统一」给一切加 trait
- **生产**：公共 API 用 `impl Trait` 参数、返回处必要时用 `Box<dyn Error>`；库设计以 trait 为扩展点

## 域 5 错误处理
- **书**：第 9 章、第 11 章（测试失败场景）
- **RBE**：Error handling 全章（panic / abort & unwind / Option 家族 / Result / `?` / 多错误类型 / 自定义错误 / `Box`ing / 包装 / 迭代 Result）
- **要点**：可恢复 vs 不可恢复；`?` 的转换机制（`From`）；库定义 error 枚举 + `thiserror`，应用用 `anyhow`；`unwrap` 的三类合法场景（原型、测试、已证明的不可能）
- **误区**：全链路 `unwrap`；在库 API 里返回 `anyhow::Error`（丢失可匹配性）；用 `panic` 做控制流
- **生产**：错误要带上下文（`Context`）、要能 `source()` 溯源；对外 API 的错误类型稳定

## 域 6 集合与字符串
- **书**：第 8 章（`Vec` / `String` / `HashMap`）、第 13 章（迭代器与集合变换）
- **RBE**：Std library types（Vectors / Strings / HashMap 自定义键 / HashSet）、Primitives（数组与切片）
- **要点**：`String`（拥有、可增长）vs `&str`（借用、切片）；`Vec<T>` 的容量与扩容；`HashMap` 键需 `Hash + Eq`；切片与索引边界；UTF-8 导致不能按字节索引字符串
- **误区**：`s[0]` 取字符（编译不过，应 `chars().nth`）；字符串拼接疯狂 `+`（应用 `push_str` / `format!`）；`HashMap` 用 `&str` 键跨作用域失败
- **生产**：预分配 `with_capacity`；用迭代器链替代手写循环与临时 Vec

## 域 7 智能指针与内部可变性
- **书**：第 15 章（`Box` / `Deref` / `Drop` / `Rc` / `RefCell` / 循环引用）
- **RBE**：Std library types（Box 与栈堆 / `Rc` / `Arc`）、Traits（`Drop`）
- **要点**：`Box` 堆分配与递归类型；`Rc` 单线程共享计数、`Arc` 原子的；`RefCell` 运行期借用检查、`Mutex`/`RwLock` 线程安全版；`Weak` 破环；`Deref` 强转的实际影响
- **误区**：`Rc<RefCell<T>>` 当万能药（编译期检查退化为运行期 panic）；`Arc<Mutex<T>>` 层层包裹却不懂为何；忘了 `Drop` 顺序
- **生产**：能用所有权表达就别用共享；确实需要图结构时明确用 `Weak` 断环

## 域 8 并发
- **书**：第 16 章（线程、`mpsc`、`Mutex`、`Arc`、`Send`/`Sync`）
- **RBE**：Std misc（Threads、map-reduce 案例、Channels）
- **要点**：`spawn` + `join`；`move` 闭包带走所有权；`mpsc` 多生产者单消费者；`Mutex` 锁的粒度；`Send`/`Sync` 是自动 trait，`Rc` 不是 `Send` 所以不能跨线程
- **误区**：在持锁期间做 I/O；用共享可变状态代替消息传递；以为「无 GC」就自动无数据竞争（是编译器帮你挡）
- **生产**：优先消息传递（channel）降低共享；锁内只做内存操作；考虑 `rayon` 做数据并行（外部 crate）

## 域 9 模块化与工程结构
- **书**：第 7 章、第 14 章（`pub use`、文档、workspace）
- **RBE**：Modules（visibility / struct visibility / use / super self / file hierarchy）、Crates（建库 / 用库）
- **要点**：`mod` 与文件树映射；`pub` / `pub(crate)` / `pub(super)` 的边界；`use` 与重导出；workspace 共享依赖与版本；feature 的可选依赖
- **误区**：`pub` 一切（API 无法演进）；`mod` 与 `use` 混为一谈；单 crate 塞到几千行才想起拆
- **生产**：库 crate 只暴露稳定 API，`internal` 一律 `pub(crate)`；feature 命名互斥且可组合

## 域 10 宏与元编程
- **书**：第 19 章（声明宏与过程宏概览）
- **RBE**：`macro_rules!` 全章（syntax / designators / overload / repeat / DRY / DSL / variadics）、Attributes（`cfg` / 自定义 / `dead_code`）
- **要点**：`macro_rules!` 的匹配与展开；何时用宏（消除样板）何时不用（可读性优先）；属性宏决定条件编译；过程宏需要独立 crate（外部）
- **误区**：用宏写业务逻辑导致报错难读；以为宏能替代 trait 抽象
- **生产**：宏只做样板消除，逻辑仍放函数/trait；宏内给出清晰的编译期错误

## 域 11 unsafe 与 FFI
- **书**：第 19 章（`unsafe`、裸指针、`extern`）
- **RBE**：Unsafe Operations（含内联汇编）、Std misc（FFI）
- **要点**：`unsafe` 只解锁 5 类能力（解引用裸指针、调用 unsafe 函数、访问可变静态、实现 unsafe trait、访问 union 字段）；安全不变式必须写成注释；FFI 边界要 `#[no_mangle]` + `extern "C"`；`unsafe` 不等于「关掉检查」
- **误区**：`unsafe` 当绕过借用检查的工具；FFI 忘记处理 null 与生命周期
- **生产**：尽量用成熟 crate 封装；自写 `unsafe` 必须配 Miri / 测试 / 文档三件套

## 域 12 测试与质量
- **书**：第 11 章（单元 / 集成 / 文档测试、`#[should_panic]`、测试组织）
- **RBE**：Testing（unit / doc / integration / dev-dependencies）、Cargo（tests）
- **要点**：`#[cfg(test)]` 模块；集成测试在 `tests/` 下作为独立 crate；文档测试即示例；`dev-dependencies` 只用于测试
- **误区**：只测 happy path；用 `assert!(a == b)`（应 `assert_eq!` 看差异）；集成测试里放辅助函数导致编译告警
- **生产**：测试命名表达「场景-期望」；错误路径必测；`cargo test -- --nocapture` 排查

---

## 域 13 异步与生态（来源：Async Book / Tokio 文档 / docs.rs）

两本书不涉及这部分——1.58 版书稿早于 async 入书，RBE 也没有。这不是能力缺失，而是**换一层来源**：本域一律以官方异步文档与 crate 文档为锚点，回答时标明出处。

| 主题 | 最小必要知识 | 锚点 |
|---|---|---|
| `async`/`await` | `Future` 是惰性的、需要 executor 驱动；`.await` 展开为状态机；`async fn` 返回不透明 Future | Async Book |
| Tokio | `#[tokio::main]`、`spawn`、`select!`、`mpsc`/`oneshot`、`timeout`、阻塞操作要 `spawn_blocking` | Tokio 官方文档 |
| `Send + Sync + 'static` | 为什么 `spawn` 要求 `'static`（需拥有所有权）；为什么跨 await 持有 `MutexGuard` 会失败 | Tokio 文档 + `std` 文档 |
| serde | `Serialize`/`Deserialize` derive、`#[serde(rename_all)]`、`Option` 与缺失字段、`skip_serializing_if` | docs.rs/serde |
| axum | `Router`、`State`、提取器、中间件、错误映射 | docs.rs/axum |
| sqlx | 编译期 SQL 校验、`query_as`、连接池、事务 | docs.rs/sqlx |
| criterion | 基准分组、`black_box`、统计显著性 | docs.rs/criterion |

**处理规则**：说明「这两本书这一版没写」，同时给出官方锚点，别让用户去书里白找；不要把异步知识说成书上的内容。

---

## 附：问题定位速查

| 用户症状 | 先查域 | 再查 |
|---|---|---|
| 编译不过、借用报错 | 3 | 7（是否该共享）、4（是否该抽象） |
| 「为什么不能同时有两个可变借用」 | 3 | 7（`RefCell` 的代价） |
| 类型对不上、`String` 与 `&str` 打架 | 6 | 2 |
| 想设计接口但不知用泛型还是 dyn | 4 | 2 |
| 错误处理写得又长又乱 | 5 | 9（模块划分） |
| 多线程卡死 / 死锁 | 8 | 7（锁的粒度与所有权） |
| 性能不如预期 | 6（分配） | 7（共享与克隆）、3（是否多余拷贝） |
| 项目大了不知道如何拆 | 9 | 4（抽象边界） |
| 想上 async / Tokio | 13 | 8（并发基础是否扎实） |
