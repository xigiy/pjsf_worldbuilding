#!/usr/bin/env python3
"""构建"公开版"站点：剔除二创词条及其链接，其余内容保持原样。

用法：
    python3 scripts/build_public.py            # 构建到 site/
    python3 scripts/build_public.py --serve    # 本地预览公开版

不修改 docs/ 中的任何源文件，全部在 .build/ 下生成副本。
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BUILD = ROOT / ".build"
OUT_DOCS = BUILD / "docs"
CONFIG = ROOT / "mkdocs.yml"
PUBLIC_CONFIG = BUILD / "mkdocs.yml"
SITE = ROOT / "site"

# 二创词条：暂不参与公开部署，待内容规范后移除本清单
EXCLUDED = [
    "地点/罗小黑战记副本.md",
    "地点/哪吒区.md",
    "地点/limbowiki与phigros分城.md",
    "事件/罗小黑副本OOC事故.md",
    "事件/登记系统故障.md",
]

# 整行过滤的页面：行内指向二创词条的条目直接删行
INDEX_PAGES = {"索引.md", "时间轴.md", "关键词目录.md"}

LINK = re.compile(r"\[([^\]]+)\]\(([^)#\s]+\.md)(#[^)]*)?\)")


def norm(p: str) -> str:
    return os.path.normpath(p).replace(os.sep, "/")


def main() -> int:
    if not DOCS.is_dir():
        print("找不到 docs/ 目录", file=sys.stderr)
        return 1

    if BUILD.exists():
        shutil.rmtree(BUILD)
    shutil.copytree(DOCS, OUT_DOCS)

    excluded = {norm(p) for p in EXCLUDED}
    for rel in excluded:
        target = OUT_DOCS / rel
        if target.exists():
            target.unlink()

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
                target = norm(os.path.relpath((base_dir / m.group(2)).resolve(), OUT_DOCS))
                if target in excluded:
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

    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    config["docs_dir"] = str(OUT_DOCS)
    config["site_dir"] = str(SITE)

    def clean_nav(items):
        result = []
        for item in items:
            if isinstance(item, dict):
                kept = {}
                for key, value in item.items():
                    if isinstance(value, list):
                        sub = clean_nav(value)
                        if sub:
                            kept[key] = sub
                    else:
                        path = str(value) if value is not None else key + ".md"
                        if norm(path) in excluded or key in {Path(p).stem for p in excluded}:
                            kept = None
                            break
                        kept[key] = value
                if kept:
                    result.append(kept)
            elif isinstance(item, str):
                if item.endswith(".md") and norm(item) in excluded:
                    continue
                result.append(item)
            else:
                result.append(item)
        return result

    if "nav" in config:
        config["nav"] = clean_nav(config["nav"])

    BUILD.mkdir(parents=True, exist_ok=True)
    PUBLIC_CONFIG.write_text(
        yaml.safe_dump(config, allow_unicode=True, sort_keys=False), encoding="utf-8"
    )

    print(f"已剔除 {len(EXCLUDED)} 个二创词条；改写链接 {stripped_links} 处；删除索引行 {dropped_lines} 行")

    mkdocs = shutil.which("mkdocs")
    cmd = [mkdocs] if mkdocs else [sys.executable, "-m", "mkdocs"]
    cmd.append("serve" if "--serve" in sys.argv else "build")
    cmd += ["-f", str(PUBLIC_CONFIG)]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
