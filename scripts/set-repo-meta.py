#!/usr/bin/env python3
"""维护 GitHub 仓库元信息：description / topics / homepage。

令牌只从环境变量 `WORK_BUDDY_GITHUB_TOKEN` 读取，**不打印、不写文件、不进提交**。
脚本自身也不接受命令行传令牌，避免留在 shell 历史里。

用法：
    python3 scripts/set-repo-meta.py             # 写入
    python3 scripts/set-repo-meta.py --dry-run   # 只打印将要发送的字段，不请求

环境变量：
    WORK_BUDDY_GITHUB_TOKEN   需要该仓库的 Administration: Read and write
    （可选）WORK_BUDDY_GITHUB_OWNER / WORK_BUDDY_GITHUB_REPO 覆盖下方默认值

退出码：0 成功；1 失败；2 缺少令牌
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = os.environ.get("WORK_BUDDY_GITHUB_OWNER", "aicloud-cpu")
REPO = os.environ.get("WORK_BUDDY_GITHUB_REPO", "workbuddy-plugins-rust-expert")

DESCRIPTION = (
    "WorkBuddy plugin — 大螃蟹: a Rust coach that judges first, "
    "coaches next, cites sources last."
)
HOMEPAGE = "https://www.workbuddy.cn/"
TOPICS = [
    "workbuddy",
    "workbuddy-plugin",
    "rust",
    "rust-lang",
    "ai-agent",
    "prompt-engineering",
    "learning-path",
    "coding-coach",
]

API = "https://api.github.com"


def request(method, path, token, payload=None):
    url = f"{API}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", f"{OWNER}/{REPO}-meta-script")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", "replace")
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:400]
        return e.code, {"message": detail}
    except urllib.error.URLError as e:
        return 0, {"message": f"网络错误：{e.reason}"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="只打印将要写入的字段")
    args = ap.parse_args()

    plan = {"description": DESCRIPTION, "homepage": HOMEPAGE, "topics": TOPICS}
    print(f"仓库：{OWNER}/{REPO}")
    print("将要写入：")
    print(json.dumps(plan, ensure_ascii=False, indent=2))

    if args.dry_run:
        print("\n--dry-run，未发送请求")
        return 0

    token = os.environ.get("WORK_BUDDY_GITHUB_TOKEN", "").strip()
    if not token:
        print("\n环境变量 WORK_BUDDY_GITHUB_TOKEN 未设置。")
        print("Windows（当前会话）：$env:WORK_BUDDY_GITHUB_TOKEN = \"...\"")
        print("Windows（永久）：    setx WORK_BUDDY_GITHUB_TOKEN \"...\"  → 之后需重启 WorkBuddy")
        print("macOS / Linux：      export WORK_BUDDY_GITHUB_TOKEN=...")
        return 2

    repo_path = f"/repos/{OWNER}/{REPO}"

    # 1) description + homepage
    code, body = request("PATCH", repo_path, token,
                         {"description": DESCRIPTION, "homepage": HOMEPAGE})
    if code == 200:
        print("\n[1/2] description / homepage  已写入")
    else:
        print(f"\n[1/2] description / homepage  失败（HTTP {code}）：{body.get('message')}")
        if code in (401, 403, 404):
            print("      令牌无效、过期，或对仓库没有 Administration 写权限。")
        return 1

    # 2) topics
    code, body = request("PUT", f"{repo_path}/topics", token, {"names": TOPICS})
    if code == 200:
        print(f"[2/2] topics  已写入 {len(body.get('names', []))} 个")
    else:
        print(f"[2/2] topics  失败（HTTP {code}）：{body.get('message')}")
        return 1

    # 回读确认
    code, body = request("GET", repo_path, token)
    if code == 200:
        print("\n当前仓库元信息：")
        print(f"  description: {body.get('description')}")
        print(f"  homepage:    {body.get('homepage')}")
        print(f"  topics:      {', '.join(body.get('topics') or [])}")
        lic = (body.get("license") or {}).get("spdx_id")
        print(f"  license:     {lic}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
