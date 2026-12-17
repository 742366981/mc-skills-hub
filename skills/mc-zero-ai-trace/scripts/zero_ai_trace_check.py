#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零 AI 痕迹终验：扫描项目文本产出，报告痕迹字面串命中。

本脚本只读：逐行读取、报告命中，不写入文件、不改动配置值或任何功能产物。
命中若落在配置/标识符等功能载体上，仅作提示，由人按语义判定。

用法：
    python3 zero_ai_trace_check.py <目录或文件>
    python3 zero_ai_trace_check.py <目录> --review   # 只列出需人工复核项

退出码：0=归零；1=有 BLOCK 命中；2=用法错误。
"""
import argparse
import codecs
import pathlib
import re
import sys

EXEMPT_START = "AI-TRACE-EXEMPT:START"
EXEMPT_END = "AI-TRACE-EXEMPT:END"

BLOCK_WORDS = {
    # AI-TRACE-EXEMPT:START
    "① 溯源/拍板": ["用户决策", "用户明确", "用户指定", "拍板", "对齐参考项目", "根据用户要求", "经确认", "按指示"],
    "② 历史演进": ["旧实现", "原先", "原来的", "已删除", "已废弃", "已下线", "已移除", "已迁移", "已过时", "废止", "BREAKING", "变化：删除"],
    "④ 元话语（确定性）": ["见上文", "如前所述", "如上所述", "综上所述", "值得注意的是", "需要指出的是", "总而言之", "以下是", "本节介绍", "本文将"],
    "⑤ 对话腔": ["好的", "明白了", "为您", "帮您", "已按要求", "抱歉"],
    "⑥ 含糊与修饰": ["应该可以", "大概", "没准", "试试看", "待确认再定", "强大", "完美", "优雅地", "极致", "非常"],
    "⑦ 残缺标点": ["（）", "（，", "（。", "）,）", "> ****"],
    # AI-TRACE-EXEMPT:END
}

REVIEW_WORDS = {
    # AI-TRACE-EXEMPT:START
    # 高误报词：在"讨论规范/术语"语境中是正常用词，只提示、不判失败。
    # 典型误报：命令参考、参考实现、详见某规范、按规范执行、我来负责。
    "② 历史演进（边界词）": ["不再", "取代"],
    "④ 引用（语境相关）": ["详见", "参见", "参考", "按规范"],
    "⑤ 对话腔（语境相关）": ["我来"],
    # AI-TRACE-EXEMPT:END
}

# 白名单：命中词作为这些复合词的一部分时视为正常术语，跳过。
WHITELIST = [
    # AI-TRACE-EXEMPT:START
    "命令参考", "参考实现", "参考文档", "参考文献", "参考链接", "参考项目",
    "详见某链接", "按规范产出", "按规范执行",
    # AI-TRACE-EXEMPT:END
]

DATE_PATTERNS = [
    # AI-TRACE-EXEMPT:START
    re.compile(r"(实测|压测|测试|事故)\s*20\d{2}[-年./ ]\d{0,2}"),
    re.compile(r"自\s*20\d{2}[-年./ ]\d{1,2}\s*起"),
    re.compile(r"生产事故\s*[·:：]?\s*20\d{2}"),
    # AI-TRACE-EXEMPT:END
]

def is_text_file(path):
    """按内容判定文本，不依赖后缀：含 NUL 字节或无法按 UTF-8 解码即视为二进制。"""
    try:
        with path.open("rb") as f:
            chunk = f.read(8192)
    except OSError:
        return False
    if b"\x00" in chunk:
        return False
    try:
        # 增量解码(final=False)容忍采样末尾被截断的多字节字符；
        # 只有确属非 UTF-8 的字节序列才判为二进制。
        codecs.getincrementaldecoder("utf-8")("strict").decode(chunk, final=False)
    except UnicodeDecodeError:
        return False
    return True


SKIP_DIRS = {
    ".git", ".svn", ".hg", "node_modules", "venv", ".venv", "__pycache__",
    "site-packages", "dist", "build", "coverage", ".idea", ".vscode",
    ".pytest_cache", ".mypy_cache", ".tox",
}
MAX_BYTES = 10 * 1024 * 1024


def exempt_kind(line):
    """整行恰为豁免标记时返回 start/end，否则 None。
    允许裸标记与 <!-- -->、#、// 注释包裹，标记必须独占该行；
    仅在文字中提到标记字面串不算，避免误开豁免吞掉后续命中。"""
    s = line.strip()
    if s.startswith("<!--") and s.endswith("-->"):
        s = s[4:-3].strip()
    elif s.startswith("#"):
        s = s[1:].strip()
    elif s.startswith("//"):
        s = s[2:].strip()
    if s == EXEMPT_START:
        return "start"
    if s == EXEMPT_END:
        return "end"
    return None


def scan_text(lines, block_words, review_words, date_patterns, whitelist):
    exempt = False
    out = []
    for no, line in enumerate(lines, 1):
        kind = exempt_kind(line)
        if kind == "start":
            exempt = True
            continue
        if kind == "end":
            exempt = False
            continue
        if exempt:
            continue
        # 白名单只对 REVIEW 生效：移除复合词，避免其中的语境词被误报。
        # BLOCK 用原始行检测——白名单词可能是某个 BLOCK 词的子串，
        # 若对遮蔽行检测 BLOCK，此类痕迹会被吃掉造成漏报。
        masked = line
        for w in whitelist:
            masked = masked.replace(w, "")
        for cat, words in block_words.items():
            for w in words:
                if w in line:
                    out.append(("BLOCK", cat, w, no, line.strip()[:100]))
        for cat, words in review_words.items():
            for w in words:
                if w in masked:
                    out.append(("REVIEW", cat, w, no, line.strip()[:100]))
        for pat in date_patterns:
            m = pat.search(masked)
            if m:
                out.append(("REVIEW", "③ 证据日期锚定", m.group(0), no, line.strip()[:100]))
    return out


def main():
    ap = argparse.ArgumentParser(description="零 AI 痕迹终验")
    ap.add_argument("target", nargs="?", help="待扫描的目录或单个文件")
    ap.add_argument("--review", action="store_true", help="仅列出需人工复核项")
    args = ap.parse_args()

    if not args.target:
        ap.print_help()
        return 2
    target = pathlib.Path(args.target)
    skipped_large = 0
    if target.is_file():
        files = [target] if is_text_file(target) else []
    elif target.is_dir():
        candidates = [
            p for p in target.rglob("*")
            if p.is_file()
            and is_text_file(p)
            and not set(p.relative_to(target).parts) & SKIP_DIRS
        ]
        files = [p for p in candidates if p.stat().st_size <= MAX_BYTES]
        skipped_large = len(candidates) - len(files)
    else:
        print("路径不存在: %s" % target, file=sys.stderr)
        return 2

    hits = []
    for p in sorted(files):
        try:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as e:
            print("跳过 %s: %s" % (p, e), file=sys.stderr)
            continue
        for h in scan_text(lines, BLOCK_WORDS, REVIEW_WORDS, DATE_PATTERNS, WHITELIST):
            hits.append((str(p),) + h)

    blocks = [h for h in hits if h[1] == "BLOCK"]
    reviews = [h for h in hits if h[1] == "REVIEW"]

    print("=== 零 AI 痕迹终验 ===")
    print("扫描文件: %d 个" % len(files))
    if skipped_large:
        print("提示：%d 个文本文件超过 %d 字节上限被跳过（单文件直传仍会检查）"
              % (skipped_large, MAX_BYTES))
    for label, group in (("BLOCK 确定痕迹", blocks), ("REVIEW 需人工复核", reviews)):
        if args.review and label.startswith("BLOCK"):
            continue
        print("\n[%s] %d 处" % (label, len(group)))
        for path, _, cat, word, no, snippet in group:
            print("  %s:%d [%s] %s" % (path, no, word, snippet))

    print("\n=== 结果 ===")
    print("BLOCK %d / REVIEW %d" % (len(blocks), len(reviews)))
    print("归零标准：BLOCK 零命中；REVIEW 逐条复核后归零")
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main())
