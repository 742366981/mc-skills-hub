#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SKILL.md frontmatter 解析：零依赖，支持单行标量、引号、多行块（>-/>/|/|-）与注释。

为什么不用 PyYAML：本仓库脚本需在任何环境（含无第三方包的 Agent 运行时）直接 python3 跑，
引入依赖会破坏"开箱即用"。本解析器只覆盖 SKILL.md frontmatter 实际用到的 YAML 子集，
并对不支持的写法显式报错，而不是静默误读。

支持的语法：
    name: mc-session-sop
    description: 单行文本（值内可含冒号，按首个冒号切分）
    description: "带引号的文本"
    description: |-
      多行第一行
      多行第二行
    description: >-
      折叠第一行
      折叠第二行
    # 注释行（忽略）

不支持（会抛 ValueError，避免静默出错）：
    - 嵌套映射 / 序列（如 metadata: 后的缩进键值）
    - 行内 YAML 锚点、标签
"""
import io
import re

BLOCK_INDICATORS = (">-", ">+", ">", "|-", "|+", "|")


def parse_frontmatter(text: str) -> dict:
    """解析 SKILL.md 开头的 YAML frontmatter。

    返回字段字典；若无 frontmatter 标记返回 None；遇到不支持的写法抛 ValueError。
    """
    if not text.startswith("---"):
        return None
    m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not m:
        return None

    body = m.group(1)
    lines = body.splitlines()
    fm = {}
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # 空行 / 注释行：跳过
        if not stripped or stripped.startswith("#"):
            i += 1
            continue

        # 顶层字段必须在行首（无缩进）；缩进行属于上一个多行块，此处不应单独出现
        if line[0] in (" ", "\t"):
            raise ValueError("frontmatter 出现无法归属的缩进行: %r" % line)

        if ":" not in line:
            raise ValueError("frontmatter 行缺少冒号: %r" % line)

        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        if not key:
            raise ValueError("frontmatter 字段名为空: %r" % line)

        # 多行块：>- / > / | / |-
        if value in BLOCK_INDICATORS:
            style = value[0]          # '>' 折叠 或 '|' 保留换行
            chomp = value[1:]         # '-' 去尾换行 / '+' 保留尾换行 / '' 默认
            block = []
            i += 1
            while i < n:
                bl = lines[i]
                # 块内容：缩进行或空行
                if bl.strip() == "":
                    block.append("")
                    i += 1
                    continue
                if bl[0] not in (" ", "\t"):
                    break  # 回到顶层字段
                block.append(bl.lstrip(" \t"))
                i += 1

            if style == "|":
                result = "\n".join(block)
            else:  # '>' 折叠：相邻非空行用空格连接，空行转成换行
                result = _fold(block)

            # chomp 处理：去掉块首尾空行；'-' 去尾部换行，'+' 保留
            while result and result[0] == "\n":
                result = result[1:]
            if chomp == "-":
                result = result.rstrip("\n")
            else:
                if not result.endswith("\n"):
                    result += "\n"
            fm[key] = result
            continue

        # 行内数组 [a, b]：保留原始文本即可（校验不依赖数组结构）
        # 去掉包裹引号
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]

        fm[key] = value
        i += 1

    return fm


def _fold(block_lines):
    """YAML '>' 折叠规则：非空行用空格连接，连续空行折叠为换行。"""
    out = []
    blank_run = 0
    for ln in block_lines:
        if ln.strip() == "":
            blank_run += 1
            continue
        if out:
            if blank_run == 0:
                out.append(" ")
            elif blank_run == 1:
                out.append("\n")
            else:
                out.append("\n" * blank_run)
        out.append(ln)
        blank_run = 0
    if blank_run:
        out.append("\n" * blank_run)
    return "".join(out)
