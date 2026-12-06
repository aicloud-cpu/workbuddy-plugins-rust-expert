# workbuddy-plugins-rust-expert

WorkBuddy 插件市场仓库，内含专家「**大螃蟹 / Big Crab**」—— 一名会判断、会引导的 Rust 教练。

## 这是什么

一个 WorkBuddy 专家包（`expertType: agent`），不是代码库。它的价值在提示词和知识底稿：

- **先判断再引导**：先说你真正卡住的那一步，给明确推荐和代价，再布置下一步动手任务
- **资料是给自己看的**：内置 Rust 官方 20 章主线、知识地图、来源分层，但对外只讲消化后的结论，不念章节号、不列资料清单
- **不臆断你的水平**：不开场就下结论，也不问一串问题面试你
- **提到就给链接**：任何工具、站点、crate 首次出现都带官方链接和一句解释

## 安装

### 方式一：添加为插件市场（推荐）

WorkBuddy → 插件/专家管理 → 添加市场，填入本仓库地址：

```
https://github.com/aicloud-cpu/workbuddy-plugins-rust-expert.git
```

然后从市场里安装 `rust-expert`。之后拉取更新即可获得新版本。

### 方式二：手动导入

把 `plugins/rust-expert/` 整个目录放到：

```
Windows:  %USERPROFILE%\.workbuddy\plugins\marketplaces\my-experts\plugins\rust-expert\
macOS:    ~/.workbuddy/plugins/marketplaces/my-experts/plugins/rust-expert/
```

再执行 `register_expert.py` 注册（未注册不会出现在专家中心）。

也可以直接下载 [Releases](../../releases) 里的 `rust-expert.zip`，解压后按上面的路径放置。

## 仓库结构

```
.codebuddy-plugin/marketplace.json     市场索引
plugins/rust-expert/
├── .codebuddy-plugin/plugin.json      专家元信息（名称、标签、快捷提问）
├── agents/rust-expert.md              行为规范：思考优先、主动引导、禁止退化清单
├── avatars/expert.png                 头像（512×512）
├── README.md                          专家说明
└── skills/rust-expert-knowledge/      知识底稿，供专家自己查阅
    ├── SKILL.md
    └── references/
        ├── curriculum.md              官方 20 章逐章映射（唯一学习顺序来源）
        ├── knowledge-map.md           13 个知识域
        └── sources.md                 来源分层与官方链接
```

## 关于知识来源

仓库**不包含任何书籍原文**。`references/` 里只有蒸馏后的锚点、知识域划分和公开链接：

- 官方站点 <https://rust-lang.org/>
- 文档索引 <https://rust-lang.org/learn/>
- 在线运行 <https://play.rust-lang.org/>
- 《Rust 权威指南》中文版 <https://rustwiki.org/zh-CN/book/>
- Rust By Example <https://doc.rust-lang.org/rust-by-example/zh/>

因此本仓库体积很小（约 400 KB），克隆后即可使用，联网与否不影响专家启动。

## 版本

当前 `2.11.0`。改动记录见 [plugins/rust-expert/README.md](plugins/rust-expert/README.md)。
