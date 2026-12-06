#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描 skills/ 生成 README.md 中的技能索引表（INDEX:START / INDEX:END 之间）。

用法：python3 scripts/build_index.py
退出码：0 成功；非 0 失败。
"""
import io
import json
import os
import re
import sys

# 共享 frontmatter 解析器（零依赖，支持多行块/注释/值内冒号）
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frontmatter import parse_frontmatter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
README = os.path.join(ROOT, "README.md")
START = "<!-- INDEX:START -->"
END = "<!-- INDEX:END -->"


def esc(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def main():
    if not os.path.isdir(SKILLS_DIR):
        print("未找到 skills/ 目录")
        return 2
    rows = []
    for d in sorted(os.listdir(SKILLS_DIR)):
        skill_dir = os.path.join(SKILLS_DIR, d)
        if not os.path.isdir(skill_dir):
            continue
        skill_md = os.path.join(skill_dir, "SKILL.md")
        meta_path = os.path.join(skill_dir, "metadata.json")
        display, desc, src = d, "", ""
        if os.path.isfile(meta_path):
            meta = json.load(io.open(meta_path, "r", encoding="utf-8"))
            display = meta.get("display_name") or display
            src = os.path.basename(meta.get("source_file") or "")
        if os.path.isfile(skill_md):
            text = io.open(skill_md, "r", encoding="utf-8").read()
            try:
                fm = parse_frontmatter(text) or {}
                desc = (fm.get("description") or "").strip()
            except ValueError as e:
                print("  [警告] %s frontmatter 解析失败: %s" % (d, e))
        desc_short = desc[:40] + ("…" if len(desc) > 40 else "")
        rows.append("| [%s](skills/%s/) | %s | %s | `%s` |" % (
            esc(d), esc(d), esc(display), esc(desc_short), esc(src)))

    table = "\n".join(["| 技能 | 名称 | 说明 | 源文档 |", "| :--- | :--- | :--- | :--- |"] + rows)

    content = io.open(README, "r", encoding="utf-8").read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(content):
        print("README.md 中未找到索引标记 %s / %s" % (START, END))
        return 2
    new_content = pattern.sub(START + "\n" + table + "\n" + END, content)
    if new_content != content:
        io.open(README, "w", encoding="utf-8").write(new_content)
        print("索引已更新：%d 个技能" % len(rows))
    else:
        print("索引已是最新：%d 个技能" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
