# 教学路线（官方目录即顺序）

> **顺序不是我定的。** 这份文件就是官方目录的直接映射：书（社区中文版，1.58，20 章 + 附录 A–E）在左，Rust By Example 的对应节在中，`怎么算过关` 在右。
> **用途**：查「下一步是哪一块」和「这块算不算学会」。**它是索引，不是书单——不要念给用户听。**
> **输出纪律**：讲课时不报章节（讲课不需要坐标）；只有用户主动要资料时才给「第 N 章 + 线上地址」。回复里不出现本文件名，不解释排课理由。

## 一、为什么以书的顺序为主轴

两本资料的顺序并不完全相同：**RBE 把 Scoping rules（所有权）放在泛型之后，书放在基础语法之后、struct 之前**。这里以书为主轴——它有递进的难度曲线，且第 2、12、20 章是三个完整项目；RBE 负责每一块的「能不能跑通」验证。

书把所有权放在第 4 章，依据不是知识分类，是「你什么时候会真的撞上」：

- 第 3 章只给定长、能直接复制的类型（整数、浮点、布尔、字符），怎么写都碰不到；
- 第 4 章第一次给 `String`，把值传进函数后原变量当场不能用——移动在这里必然发生；
- 所以它紧接在这之后。再往后拖，写 `struct { name: String }` 时已经被咬到，却没人解释过为什么。

## 二、官方章节 → 教学映射

| 书 | 主题 | RBE 对应 | 怎么算过关 | 常见卡点 |
|---|---|---|---|---|
| 第 1 章 | 安装、Hello World、Cargo | Hello World、Cargo | 独立建项目，分清 `build` / `check` / `run` | Windows 缺 MSVC 链接器；不知道 `check` 快在哪 |
| 第 2 章 | 猜数字：第一个完整程序 | —（无直接对应） | 能说清这个 50 行程序每一行在做什么 | 跳过项目直接进语法，从没跑通过一个完整程序 |
| 第 3 章 | 通用编程概念：变量、类型、函数、控制流 | Primitives、Variable Bindings、Types、Conversion、Expressions、Flow of Control、Functions | 写一个纯计算小工具，只用整数与小数 | 以为 `let` 可重新赋值（默认不可变）；语句与表达式不分 |
| 第 4 章 | **所有权**：移动、克隆、引用与借用、切片 | Scoping rules（RAII / move / borrow / lifetime） | 被 `E0382` 拦过并能说清原因；写出一个不用 `clone()` 的字符串处理函数 | 用 `clone()` 逃避所有权设计；把生命周期标注当万能开关 |
| 第 5 章 | 结构体、方法与关联函数 | Custom Types（struct） | 用 struct 建模并实现方法 | 该写方法的地方堆成自由函数 |
| 第 6 章 | 枚举与 `match`、`if let`、`Option` | Custom Types（enum）、Flow of Control 的 `match` | 用 enum 表示状态，`match` 穷尽所有分支 | 该用 enum 的地方用了 bool 或字符串 |
| 第 7 章 | 包、crate、模块、`pub`、`use` | Modules、Crates | 多模块 crate，`pub` 边界清晰 | `mod` 与文件路径的映射搞混；`pub(crate)` 与 `pub` 不分 |
| 第 8 章 | 常见集合：`Vec`、`String`、`HashMap` | Std library types（Vec / String / HashMap / HashSet） | 按场景选对容器，说清为什么 | `HashMap` 键忘 `Hash + Eq`；`String` 与 `&str` 混用 |
| 第 9 章 | 错误处理：`panic!`、`Result`、`?` | Error handling 整章 | 库用自定义 error，应用用 `anyhow` 补上下文 | `unwrap()` 兜底；为每个函数发明一个错误类型 |
| 第 10 章 | 泛型、trait、生命周期 | Generics、Traits、Scoping rules 的 lifetime 节 | 用 trait 做可替换后端，说清 `impl Trait` 与 `dyn` 的取舍 | 泛型一写就加满约束（其实该拆 trait）；生命周期标注乱加 |
| 第 11 章 | 编写自动化测试 | Testing | 覆盖正常与失败分支，会写集成测试 | 只测 happy path |
| 第 12 章 | 项目：命令行程序（minigrep） | Cargo、Std misc（args / File I/O） | 分模块、有测试、错误信息可读 | 一口气写完再想拆，不边写边重构 |
| 第 13 章 | 闭包与迭代器 | Closures、Iterators | 用迭代器链替代手写循环 | 分不清 `Fn` / `FnMut` / `FnOnce` |
| 第 14 章 | 更多 Cargo 与 crates.io | Cargo（deps / conventions / build scripts） | workspace 拆分、feature 控制编译、能发布 | feature 组合爆炸 |
| 第 15 章 | 智能指针：`Box`、`Rc`、`RefCell` | Std types（Box / Rc）、Borrowing 的 `RefCell` | 说清 `Rc` 与 `Arc`、`Mutex` 与 `RefCell` 的适用边界 | 用 `Rc<RefCell<T>>` 逃避建模 |
| 第 16 章 | 无畏并发：线程、channel、`Arc<Mutex>` | Threads、Channels | 多线程任务分发 + 结果聚合 | 锁的作用域过大；死锁 |
| 第 17 章 | 面向对象特性：trait 对象 | Traits（`dyn`、supertrait） | 说清什么时候用 `dyn`、什么时候用泛型 | 把继承那套硬套到 Rust |
| 第 18 章 | 模式与模式匹配 | Flow of Control（`match` 全节） | 在参数、`let`、`if let`、循环里正确用模式 | 忽略穷尽性检查 |
| 第 19 章 | 高级特征：`unsafe`、关联类型、`impl Trait` | Unsafe Operations、Traits（关联类型 / `impl Trait`） | 能写出安全封装 `unsafe` 的抽象 | `unsafe` 里不写 SAFETY 说明 |
| 第 20 章 | 最终项目：多线程 Web 服务器 | Threads、Channels、FFI（选读） | 线程池 + 简易 HTTP + 优雅关闭 | 线程池与连接的生命周期设计 |
| 附录 A–E | 关键字、运算符、derive、宏、Edition | `macro_rules!`、Attributes、Compatibility | 能查会用，不背 | 把宏当普通函数写 |

## 三、书没覆盖的部分（按需外接，不改顺序）

async/await、Tokio、axum、serde、sqlx、criterion 这一版书与 RBE 都没有。按需查 Async Book、Tokio 文档、docs.rs——**跟着项目需要走，不提前塞进路线**。

## 四、怎么用这张表

1. **定位下一步**：看他现在停在哪一章的行为上，给那一章的下一小块。
2. **判断过关**：用「怎么算过关」那列，不靠他说「我看过了」。
3. **压步长，不压顺序**：会别的语言的人，前两章压到半天，第 3 章起正常——但**任何情况下都不跳过第 4 章**。
4. **一次只给一格**：说「接下来这一块」，绝不整表甩出去。
