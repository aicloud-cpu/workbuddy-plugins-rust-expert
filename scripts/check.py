#!/usr/bin/env python3
"""仓库自检 —— 不依赖 WorkBuddy 安装目录，纯标准库。

用法：
    python3 scripts/check.py            # 校验整个市场仓库
    python3 scripts/check.py plugins/rust-expert   # 只校验单个插件

校验项：
  market   marketplace.json 存在、plugins 声明齐全、source 目录存在、版本与插件一致
  plugin   plugin.json 必备字段、name 为 kebab-case、version 语义化
  agent    agents 声明的文件存在，frontmatter 不声明 tools
  skill    skills 声明的目录存在且含 SKILL.md
  meta     tags / quickPrompts 各 3 个、defaultInitPrompt 与首条一致、中文简介 40-50 字
  avatar   头像存在、PNG、正方形、边缘 ≤ 1024、体积 ≤ 500KB
"""
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {
    "01-ProductDesign", "02-Engineering", "03-GameSpatial", "04-DataAI",
    "05-MarketingGrowth", "06-ContentCreative", "07-SalesCommerce",
    "08-FinanceInvestment", "09-OperationsHR", "10-ProjectQuality",
    "11-SecurityCompliance", "12-IndustryConsultant",
}
AVATAR_MAX_BYTES = 500 * 1024
CJK = re.compile(r"[\u4e00-\u9fff]")

errors = []
notes = []


def err(scope, msg):
    errors.append(f"[{scope}] {msg}")


def load_json(path, scope):
    if not path.exists():
        err(scope, f"缺少文件 {path.relative_to(ROOT)}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(scope, f"{path.relative_to(ROOT)} JSON 解析失败：{e}")
        return None


def png_size(path):
    """从 IHDR 读取宽高，不解码像素。"""
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def check_avatar(plugin_dir, rel, scope):
    if not rel:
        err(scope, "plugin.json 未声明 avatar")
        return
    p = plugin_dir / rel
    if not p.is_file():
        err(scope, f"头像不存在：{rel}")
        return
    size = p.stat().st_size
    if size > AVATAR_MAX_BYTES:
        err(scope, f"头像 {size / 1024:.0f}KB 超过 500KB 上限")
    dims = png_size(p)
    if dims is None:
        notes.append(f"[{scope}] 头像不是 PNG（JPG 亦可，仅提示）")
        return
    w, h = dims
    if w != h:
        err(scope, f"头像非正方形：{w}x{h}")
    if max(w, h) > 1024:
        err(scope, f"头像边长 {max(w, h)} 超过 1024")


def check_agent(plugin_dir, plugin, scope):
    agents = plugin.get("agents")
    if not isinstance(agents, list) or not agents:
        err(scope, "agents 必须是非空路径数组")
        return
    name = plugin.get("agentName")
    for rel in agents:
        p = (plugin_dir / rel).resolve()
        if not p.is_file():
            err(scope, f"agents 声明的文件不存在：{rel}")
            continue
        if name and p.stem != name:
            err(scope, f"agentName({name}) 与文件名({p.stem}) 不一致")
        text = p.read_text(encoding="utf-8", errors="replace")
        if text.startswith("---"):
            fm = text.split("---", 2)[1]
            if re.search(r"^\s*tools\s*:", fm, re.M):
                err(scope, f"{rel} 的 frontmatter 不应声明 tools 字段")


def check_skills(plugin_dir, plugin, scope):
    skills = plugin.get("skills") or []
    if not isinstance(skills, list):
        err(scope, "skills 必须是数组")
        return
    for rel in skills:
        d = plugin_dir / rel
        if not d.is_dir():
            err(scope, f"skills 声明的目录不存在：{rel}")
        elif not (d / "SKILL.md").is_file():
            err(scope, f"{rel} 缺少 SKILL.md")


def check_meta(plugin, scope):
    tags = plugin.get("tags")
    if not isinstance(tags, list) or len(tags) != 3:
        err(scope, f"tags 必须恰好 3 个，当前 {len(tags or [])}")
    else:
        for t in tags:
            if not (isinstance(t, dict) and t.get("zh") and t.get("en")):
                err(scope, f"tags 项需同时含 zh 与 en：{t}")

    qp = plugin.get("quickPrompts")
    if not isinstance(qp, list) or len(qp) != 3:
        err(scope, f"quickPrompts 必须恰好 3 个，当前 {len(qp or [])}")

    dip = plugin.get("defaultInitPrompt")
    if not dip:
        err(scope, "缺少 defaultInitPrompt")
    elif isinstance(qp, list) and qp and isinstance(dip, dict):
        if dip.get("zh") != qp[0].get("zh"):
            err(scope, "defaultInitPrompt 应与第一条 quickPrompt 一致")

    dd = plugin.get("displayDescription")
    if not isinstance(dd, dict) or not dd.get("zh"):
        err(scope, "缺少 displayDescription.zh")
    else:
        n = len(CJK.findall(dd["zh"]))
        if not 40 <= n <= 50:
            err(scope, f"displayDescription.zh 中文字数 {n}，应为 40-50")

    cat = plugin.get("categoryId")
    if cat not in CATEGORIES:
        err(scope, f"categoryId 非法：{cat}")

    if plugin.get("expertType") not in ("agent", "team"):
        err(scope, f"expertType 应为 agent 或 team，当前 {plugin.get('expertType')}")


def check_plugin_dir(plugin_dir):
    scope = f"plugin:{plugin_dir.name}"
    plugin = load_json(plugin_dir / ".codebuddy-plugin" / "plugin.json", scope)
    if plugin is None:
        return None

    name = plugin.get("name")
    if not name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)):
        err(scope, f"name 需为 kebab-case：{name}")
    ver = str(plugin.get("version", ""))
    if not re.fullmatch(r"\d+\.\d+\.\d+", ver):
        err(scope, f"version 需为 MAJOR.MINOR.PATCH：{ver}")
    if plugin.get("name") and plugin.get("name") != plugin_dir.name:
        err(scope, f"目录名({plugin_dir.name}) 与 name({plugin.get('name')}) 不一致")

    check_agent(plugin_dir, plugin, scope)
    check_skills(plugin_dir, plugin, scope)
    check_meta(plugin, scope)
    check_avatar(plugin_dir, plugin.get("avatar"), scope)
    return plugin


def check_readme_version(expected):
    """根 README 的版本声明必须与插件版本一致，防止文档漂移。"""
    md = ROOT / "README.md"
    if not md.is_file():
        return
    text = md.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"版本[：:]\s*\*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", text)
    if not m:
        notes.append("[market] README 未声明版本号，跳过一致性检查")
        return
    if m.group(1) != expected:
        err("market", f"README 声明版本 {m.group(1)} 与插件版本 {expected} 不一致")


def check_market():
    scope = "market"
    mkt = load_json(ROOT / ".codebuddy-plugin" / "marketplace.json", scope)
    if mkt is None:
        return
    if not mkt.get("name"):
        err(scope, "marketplace.json 缺少 name")
    declared = mkt.get("plugins") or []
    if not declared:
        err(scope, "marketplace.json 未声明任何插件")
    plugins_root = ROOT / "plugins"

    for entry in declared:
        src = (entry.get("source") or "").replace("\\", "/").lstrip("./")
        target = (ROOT / src).resolve()
        if not target.is_dir():
            err(scope, f"{entry.get('name')} 的 source 目录不存在：{src}")
            continue
        try:
            rel = target.relative_to(plugins_root.resolve())
        except ValueError:
            err(scope, f"{entry.get('name')} 的 source 必须位于 plugins/ 下：{src}")
            continue
        plugin = check_plugin_dir(target)
        if plugin and entry.get("version") and entry["version"] != plugin.get("version"):
            err(scope, f"{entry['name']} 版本不一致：marketplace={entry['version']} plugin={plugin.get('version')}")
        if plugin and entry.get("name") != plugin.get("name"):
            err(scope, f"插件名不一致：marketplace={entry.get('name')} plugin={plugin.get('name')}")
        del rel

    # 反向检查：plugins/ 下有目录但没在市场里声明
    if plugins_root.is_dir():
        declared_names = {e.get("name") for e in declared}
        for d in sorted(p for p in plugins_root.iterdir() if p.is_dir()):
            if d.name not in declared_names:
                err(scope, f"plugins/{d.name} 存在但未在 marketplace.json 声明")

    # README 版本与插件版本对齐
    for entry in declared:
        src = (entry.get("source") or "").replace("\\", "/").lstrip("./")
        pj = ROOT / src / ".codebuddy-plugin" / "plugin.json"
        if pj.is_file():
            try:
                check_readme_version(json.loads(pj.read_text(encoding="utf-8")).get("version"))
            except json.JSONDecodeError:
                pass
            break


def main():
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        if not target.is_absolute():
            target = (ROOT / sys.argv[1]).resolve()
        if not target.is_dir():
            print(f"目录不存在：{target}")
            return 2
        plugin = check_plugin_dir(target)
        print(f"校验插件：{target.name}")
        if plugin:
            print(f"  版本 {plugin.get('version')} · 类型 {plugin.get('expertType')}")
    else:
        check_market()

    for n in notes:
        print(f"  · {n}")
    if errors:
        print(f"\n发现 {len(errors)} 个问题：")
        for e in errors:
            print(f"  ✗ {e}")
        return 1
    print("\n全部检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
