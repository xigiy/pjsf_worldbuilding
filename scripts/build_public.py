#!/usr/bin/env python3
"""构建"公开版"站点（VitePress）：剔除二创词条及其链接，其余内容保持原样。

用法：
    python3 scripts/build_public.py            # 构建到 .build/dist
    python3 scripts/build_public.py --serve    # 本地预览公开版

不修改 docs/ 中的任何源文件，全部在 .build/ 下生成副本：
    .build/docs/            ← docs/ 的副本，已删掉二创词条
    .build/nav-public.mjs   ← 过滤掉二创条目后的导航数据（config 按 PUBLIC_BUILD=1 读取）
    .build/dist/            ← vitepress build 的产物（上传到 GitHub Pages 的目录）
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BUILD = ROOT / ".build"
OUT_DOCS = BUILD / "docs"
NAV_DATA = ROOT / ".vitepress" / "nav-data.mjs"
PUBLIC_NAV = BUILD / "nav-public.mjs"
OUT_DIST = BUILD / "dist"

# 二创词条：暂不参与公开部署，待内容规范后移除本清单
EXCLUDED = [
    "地点/罗小黑战记副本.md",
    "地点/哪吒区.md",
    "地点/limbowiki与phigros分城.md",
    "事件/罗小黑副本OOC事故.md",
    "事件/登记系统故障.md",
]

# 整行过滤的页面：行内指向二创词条的条目直接删行
INDEX_PAGES = {"index.md", "索引.md", "时间轴.md", "关键词目录.md"}

LINK = re.compile(r"\[([^\]]+)\]\(([^)#\s]+\.md)(#[^)]*)?\)")


def norm(p: str) -> str:
    return os.path.normpath(p).replace(os.sep, "/")


def resolve(target: str, base_dir: Path) -> str:
    """把 markdown 里的链接目标（相对路径或站内绝对路径）换算成 docs 内的相对路径。"""
    if target.startswith("/"):
        return norm(target.lstrip("/"))
    return norm(os.path.relpath((base_dir / target).resolve(), OUT_DOCS))


def load_nav() -> dict:
    """读取 .vitepress/nav-data.mjs（用 node 序列化成 JSON，避免重复维护一份数据）。"""
    script = (
        "import(%s).then((m) => process.stdout.write("
        "JSON.stringify({ topLinks: m.topLinks, groups: m.groups })))"
        % json.dumps(NAV_DATA.as_uri())
    )
    try:
        out = subprocess.check_output(
            ["node", "--input-type=module", "-e", script], cwd=ROOT
        )
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        print(f"读取导航数据失败（需要 node 环境）：{exc}", file=sys.stderr)
        raise SystemExit(1)
    return json.loads(out)


def filter_nav(groups: list, excluded: set) -> tuple[list, int]:
    """去掉导航/侧边栏里指向二创条目的项，返回（过滤后的分组，剔除项数）。"""
    result = []
    dropped = 0
    for group in groups:
        items = []
        for item in group.get("items", []):
            link = item.get("link", "")
            if link.endswith(".md") or "/" in link:
                path = link.lstrip("/")
                if not path.endswith(".md"):
                    path += ".md"
                if norm(path) in excluded:
                    dropped += 1
                    continue
            items.append(item)
        if items:
            result.append({**group, "items": items})
    return result, dropped


def main() -> int:
    if not DOCS.is_dir():
        print("找不到 docs/ 目录", file=sys.stderr)
        return 1

    if BUILD.exists():
        shutil.rmtree(BUILD)
    shutil.copytree(DOCS, OUT_DOCS)

    excluded = {norm(p) for p in EXCLUDED}
    removed = 0
    for rel in excluded:
        target = OUT_DOCS / rel
        if target.exists():
            target.unlink()
            removed += 1

    stripped_links = 0
    dropped_lines = 0
    for md in OUT_DOCS.rglob("*.md"):
        rel = norm(md.relative_to(OUT_DOCS).as_posix())
        if rel in excluded:
            continue
        base_dir = md.parent
        lines = md.read_text(encoding="utf-8").splitlines(keepends=True)
        out = []

        for line in lines:
            hit = False

            def repl(m: re.Match) -> str:
                nonlocal stripped_links, hit
                if resolve(m.group(2), base_dir) in excluded:
                    hit = True
                    stripped_links += 1
                    return m.group(1)
                return m.group(0)

            new_line = LINK.sub(repl, line)
            if hit and rel in INDEX_PAGES:
                dropped_lines += 1
                continue
            out.append(new_line)

        md.write_text("".join(out), encoding="utf-8")

    nav = load_nav()
    public_groups, nav_dropped = filter_nav(nav["groups"], excluded)
    PUBLIC_NAV.write_text(
        "// 本文件由 scripts/build_public.py 生成，请勿手工编辑。\n"
        "// 与 .vitepress/nav-data.mjs 相同，但已剔除二创条目。\n"
        f"export const topLinks = {json.dumps(nav['topLinks'], ensure_ascii=False, indent=2)}\n\n"
        f"export const groups = {json.dumps(public_groups, ensure_ascii=False, indent=2)}\n",
        encoding="utf-8",
    )

    print(
        f"已剔除 {removed} 个二创词条；改写链接 {stripped_links} 处；"
        f"删除索引行 {dropped_lines} 行；剔除导航/侧边栏项 {nav_dropped} 个"
    )

    env = os.environ.copy()
    env["PUBLIC_BUILD"] = "1"
    env["VP_SRC"] = ".build/docs"
    env["VP_OUT"] = ".build/dist"
    args = ["dev"] if "--serve" in sys.argv else ["build"]

    npx = shutil.which("npx")
    local = ROOT / "node_modules" / ".bin" / "vitepress"
    if npx:
        cmd = [npx, "vitepress", *args]
    elif local.exists():
        cmd = [str(local), *args]
    else:
        print("找不到 npx 或本地 vitepress，请先执行 npm install", file=sys.stderr)
        return 1
    return subprocess.call(cmd, cwd=ROOT, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
