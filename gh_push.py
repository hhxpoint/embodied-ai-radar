#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gh api 兜底推送 · 当 git push 到 github.com:443 被重置时使用。

逐文件调用 GitHub Contents API。关键：用 `--input -` 从 stdin 传 JSON，
避免把超大 base64 当命令行参数（Windows 命令行长度限制会导致 WinError 206，
PNG 图片的 base64 很容易超限）。

用法:
    python gh_push.py                  # 推送本地所有受版本控制的文件
    python gh_push.py --diff HEAD~1    # 只推送相对某 commit 变更的文件
"""
import argparse
import base64
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "hhxpoint/embodied-ai-radar"
BRANCH = "main"
MSG = "feat: 图文并茂升级 - 论文原图+分析图表+深度思考+富图表主页+进化机制"


def gh_put(path, content_b64, sha=None):
    payload = {"message": MSG, "branch": BRANCH, "content": content_b64}
    if sha:
        payload["sha"] = sha
    r = subprocess.run(
        ["gh", "api", f"repos/{REPO}/contents/{path}", "-X", "PUT", "--input", "-"],
        cwd=ROOT, input=json.dumps(payload), capture_output=True, text=True,
    )
    return r


def remote_tree():
    r = subprocess.run(
        ["gh", "api", f"repos/{REPO}/git/trees/{BRANCH}?recursive=1", "-q", ".tree[].path"],
        cwd=ROOT, capture_output=True, text=True,
    )
    if r.returncode != 0:
        print("读取远端 tree 失败:", r.stderr.strip())
        sys.exit(1)
    return set(r.stdout.splitlines())


def sha_of(path):
    r = subprocess.run(
        ["gh", "api", f"repos/{REPO}/contents/{path}?ref={BRANCH}", "-q", ".sha"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--diff", default=None)
    args = ap.parse_args()

    if args.diff:
        r = subprocess.run(["git", "diff", "--name-only", args.diff], cwd=ROOT, capture_output=True, text=True)
        files = [f for f in r.stdout.splitlines() if f.strip()]
    else:
        r = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
        files = [f for f in r.stdout.splitlines() if f.strip()]

    existing = remote_tree()
    print(f"待推送 {len(files)} 个文件（远端已存在 {len(existing)} 个条目）", flush=True)

    ok = 0
    fail = 0
    for f in files:
        fp = ROOT / f
        if not fp.exists() or not fp.is_file():
            continue
        content = base64.b64encode(fp.read_bytes()).decode("ascii")
        sha = sha_of(f) if f in existing else None
        r = gh_put(f, content, sha)
        if r.returncode == 0:
            ok += 1
            print(f"  ✓ {f}", flush=True)
        else:
            fail += 1
            print(f"  ✗ {f}: {r.stderr.strip()[:160]}", flush=True)
    print(f"\n完成：{ok} 成功，{fail} 失败", flush=True)


if __name__ == "__main__":
    main()
