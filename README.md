# workbuddy-plugins-rust-expert

[![validate](https://github.com/aicloud-cpu/workbuddy-plugins-rust-expert/actions/workflows/validate.yml/badge.svg)](https://github.com/aicloud-cpu/workbuddy-plugins-rust-expert/actions/workflows/validate.yml)

WorkBuddy 插件市场仓库，内含专家「**大螃蟹 / Big Crab**」—— 一名会判断、会引导的 Rust 教练。

- 版本：**2.19.0**
- 类型：单角色专家（`expertType: agent`）
- 分类：技术工程（`02-Engineering`）
- 许可：[MIT](LICENSE)

## 这是什么

一个 WorkBuddy 专家包，不是代码库。它的价值在提示词和知识底稿：

- **先判断再引导**：先说你真正卡住的那一步，给明确推荐和代价，再布置下一步动手任务
- **资料是给自己看的**：内置 Rust 官方 20 章主线、知识地图、来源分层，对外只讲消化后的结论，不念章节号、不列资料清单
- **不臆断你的水平**：不开场就下结论，也不问一串问题面试你
- **提到就给链接**：任何工具、站点、crate 首次出现都带官方链接和一句解释

## 安装

### 方式一：添加为插件市场（推荐）

WorkBuddy → 插件/专家管理 → 添加市场，填入本仓库地址：

```
https://github.com/aicloud-cpu/workbuddy-plugins-rust-expert.git
```

然后从市场安装 `rust-expert`。之后拉取更新即可获得新版本。

> 若用 SSH 且配了 GitHub 别名，也可填 `git@<your-alias>:aicloud-cpu/workbuddy-plugins-rust-expert.git`。

### 方式二：手动导入

把 `plugins/rust-expert/` 整个目录放到：

```
Windows:  %USERPROFILE%\.workbuddy\plugins\marketplaces\my-experts\plugins\rust-expert\
macOS:    ~/.workbuddy/plugins/marketplaces/my-experts/plugins/rust-expert/
```

再执行 `register_expert.py` 注册（未注册不会出现在专家中心）。也可以下载 [Releases](../../releases) 里的 `rust-expert.zip` 解压后按此路径放置。

## 仓库结构

```
.codebuddy-plugin/marketplace.json     市场索引（name / owner / plugins 声明）
plugins/rust-expert/
├── .codebuddy-plugin/plugin.json      专家元信息：名称、标签、快捷提问、许可
├── agents/rust-expert.md              行为规范：思考优先、主动引导、禁止退化清单
├── avatars/expert.png                 头像 512×512，≤500KB
├── README.md                          专家说明与版本演进
└── skills/rust-expert-knowledge/      知识底稿，供专家自己查阅
    ├── SKILL.md
    └── references/
        ├── curriculum.md              官方 20 章逐章映射（唯一学习顺序来源）
        ├── knowledge-map.md           13 个知识域
        └── sources.md                 来源分层与官方链接
scripts/check.py                       仓库自检（纯标准库，无需 WorkBuddy）
.github/workflows/validate.yml         提交即校验
CHANGELOG.md                           版本演进与设计教训
LICENSE                                MIT
```

## 维护

**提交前自检**（不依赖 WorkBuddy 安装目录，只需 Python 3.8+）：

```bash
python3 scripts/check.py                      # 校验整个市场
python3 scripts/check.py plugins/rust-expert  # 只校验单个插件
```

它检查：marketplace 声明与目录是否对齐、插件版本两边是否一致、`plugin.json` 必备字段、`name` 为 kebab-case 且与目录名一致、`version` 语义化且与市场索引一致、`agentName` 与 MD 文件名一致、agent frontmatter 不声明 `tools`、`skills` 目录含 `SKILL.md`、`tags` 与 `quickPrompts` 各 3 个、`defaultInitPrompt` 与首条一致、中文简介 40–50 字、`categoryId` 合法、头像为正方形 PNG 且 ≤500KB、**本 README 声明的版本与插件版本一致**。

**发版流程**：

1. 改 `plugins/rust-expert/` 下的内容
2. 提升 `plugins/rust-expert/.codebuddy-plugin/plugin.json` 的 `version`
3. **同步** `.codebuddy-plugin/marketplace.json` 里该插件的 `version`（不一致会被 CI 拦下）
4. 在 `CHANGELOG.md` 记一条，说明改了什么、为什么
5. 跑 `python3 scripts/check.py`，通过后提交
6. 发 Release：tag 与插件版本一致，notes 自动取 `CHANGELOG.md` 里对应版本的小节

   ```bash
   python3 scripts/release.py --asset dist/rust-expert.zip
   ```

   已存在的 release 不会重复创建，只补资产，可安全重跑

### 仓库页面元信息（description / topics / homepage）

这三项不在仓库文件里，只能通过 GitHub API 或网页设置。仓库提供一个脚本，值集中写在脚本顶部，改完直接跑：

```bash
python3 scripts/set-repo-meta.py --dry-run    # 先看要写什么
python3 scripts/set-repo-meta.py              # 真正写入
```

令牌只从环境变量 `WORK_BUDDY_GITHUB_TOKEN` 读取（需要该仓库的 `Administration: Read and write`），脚本不打印、不落盘、不接受命令行参数传入。`setx` 设置后需重启客户端，已在运行的进程不会热更新环境变量。

## 关于知识来源

仓库**不包含任何书籍原文**。`references/` 里只有蒸馏后的锚点、知识域划分和公开链接：

- 官方站点 <https://rust-lang.org/>
- 文档索引 <https://rust-lang.org/learn/>
- 在线运行 <https://play.rust-lang.org/>
- 《Rust 权威指南》中文版 <https://rustwiki.org/zh-CN/book/>
- Rust By Example <https://doc.rust-lang.org/rust-by-example/zh/>

因此本仓库体积很小（约 400 KB），克隆后即可使用，联网与否不影响专家启动。头像由 AI 生成，风格是卡通螃蟹，可自行替换（正方 PNG/JPG，≤500KB）。

## 许可

[MIT](LICENSE) © 2026 aicloud-cpu。可自由使用、修改、分发，保留版权声明即可。
