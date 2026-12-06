#!/usr/bin/env python3
"""发布 Release：按插件版本创建 tag 与 release，并可上传资产（如 zip）。

令牌只从环境变量 `WORK_BUDDY_GITHUB_TOKEN` 读取，**不打印、不写文件、不进提交**。

用法：
    python3 scripts/release.py                       # 创建本次版本的 release（无资产）
    python3 scripts/release.py --asset dist/x.zip    # 同时上传资产
    python3 scripts/release.py --notes-file CHANGELOG.md --section "2.11.0"
    python3 scripts/release.py --dry-run             # 只看将创建什么

版本来源：plugins/rust-expert/.codebuddy-plugin/plugin.json 的 version，tag 形如 v2.11.0。
若该 tag 的 release 已存在，则跳过创建、直接补齐资产（可重复执行）。

环境变量：
    WORK_BUDDY_GITHUB_TOKEN      需要 contents: write
    WORK_BUDDY_GITHUB_OWNER / WORK_BUDDY_GITHUB_REPO   可选，覆盖默认仓库
"""
import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_JSON = ROOT / "plugins" / "rust-expert" / ".codebuddy-plugin" / "plugin.json"

OWNER = os.environ.get("WORK_BUDDY_GITHUB_OWNER", "aicloud-cpu")
REPO = os.environ.get("WORK_BUDDY_GITHUB_REPO", "workbuddy-plugins-rust-expert")
API = "https://api.github.com"
UPLOADS = "https://uploads.github.com"


def call(method, url, token, payload=None, raw=None, content_type=None):
    data = None
    if raw is not None:
        data = raw
    elif payload is not None:
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", f"{OWNER}/{REPO}-release-script")
    if data is not None:
        req.add_header("Content-Type", content_type or "application/json")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = resp.read().decode("utf-8", "replace")
            return resp.status, (json.loads(body) if body else {})
    except urllib.error.HTTPError as e:
        return e.code, {"message": e.read().decode("utf-8", "replace")[:500]}
    except urllib.error.URLError as e:
        return 0, {"message": f"网络错误：{e.reason}"}


def plugin_version():
    data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    return data["version"]


def notes_from_changelog(version, path):
    """从 CHANGELOG 里抽出版本小节作为 release notes。"""
    if not path or not Path(path).is_file():
        return None
    text = Path(path).read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^##\s*{re.escape(version)}\b.*?(?=^##\s|\Z)", re.M | re.S
    )
    m = pattern.search(text)
    if not m:
        return None
    body = m.group(0)
    body = re.sub(r"^##\s*" + re.escape(version) + r"\s*—?\s*", "", body).strip()
    return body or None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asset", action="append", default=[], help="要上传的文件，可多次指定")
    ap.add_argument("--notes-file", default=str(ROOT / "CHANGELOG.md"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    version = plugin_version()
    tag = f"v{version}"
    notes = notes_from_changelog(version, args.notes_file)
    print(f"仓库：{OWNER}/{REPO}")
    print(f"版本：{version}  →  tag {tag}")
    if notes:
        print(f"release notes：取自 CHANGELOG（{len(notes)} 字符）")
    for a in args.asset:
        p = Path(a)
        print(f"资产：{a}  {'存在 %.0f KB' % (p.stat().st_size / 1024) if p.is_file() else '缺失'}")

    if args.dry_run:
        print("\n--dry-run，未发送请求")
        return 0

    token = os.environ.get("WORK_BUDDY_GITHUB_TOKEN", "").strip()
    if not token:
        print("\n环境变量 WORK_BUDDY_GITHUB_TOKEN 未设置。")
        print("  会话内：$env:WORK_BUDDY_GITHUB_TOKEN = [Environment]::GetEnvironmentVariable('WORK_BUDDY_GITHUB_TOKEN','User')")
        print("  永久：  setx WORK_BUDDY_GITHUB_TOKEN \"...\"  → 需彻底退出客户端再启动")
        return 2

    for a in args.asset:
        if not Path(a).is_file():
            print(f"\n资产不存在：{a}")
            return 1

    repo_url = f"{API}/repos/{OWNER}/{REPO}"

    # 1) 创建 release（已存在则复用）
    code, body = call("POST", f"{repo_url}/releases", token, {
        "tag_name": tag,
        "name": f"{tag} — 大螃蟹",
        "body": notes or f"Release {tag}",
        "draft": False,
        "prerelease": False,
    })
    if code == 201:
        release_id = body["id"]
        print(f"\n[1/2] release {tag} 已创建")
    elif code == 422:
        code2, body2 = call("GET", f"{repo_url}/releases/tags/{tag}", token)
        if code2 != 200:
            print(f"\n[1/2] release 创建失败且无法读取已有：{body2.get('message')}")
            return 1
        release_id = body2["id"]
        print(f"\n[1/2] release {tag} 已存在，复用（id={release_id}）")
    else:
        print(f"\n[1/2] release 创建失败（HTTP {code}）：{body.get('message')}")
        return 1

    # 2) 上传资产
    if not args.asset:
        print("[2/2] 未指定资产，跳过")
    for a in args.asset:
        p = Path(a)
        name = p.name
        ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
        url = f"{UPLOADS}/repos/{OWNER}/{REPO}/releases/{release_id}/assets?name={name}"
        code, body = call("POST", url, token, raw=p.read_bytes(), content_type=ctype)
        if code == 201:
            print(f"[2/2] 资产已上传：{name}（{p.stat().st_size / 1024:.0f} KB）")
            print(f"      下载：{body.get('browser_download_url')}")
        elif code == 422:
            print(f"[2/2] 资产 {name} 已存在，跳过")
        else:
            print(f"[2/2] 资产上传失败（HTTP {code}）：{body.get('message')}")
            return 1

    code, body = call("GET", f"{repo_url}/releases/latest", token)
    if code == 200:
        print(f"\n最新 release：{body.get('tag_name')}  {body.get('html_url')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
