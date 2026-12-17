#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""SOP 交付门禁：检查命名/格式，提取附录源码到空目录，编译并查硬编码。

用法：python3.11 verify_landing.py <SOP文档.md>
退出码：0 全部通过；非 0 有未通过项。
"""
import io
import os
import re
import sys
import tempfile
import subprocess


def check(name, ok, detail=""):
    print(("  [PASS] " if ok else "  [FAIL] ") + name + (("  -> " + detail) if detail else ""))
    return bool(ok)


def main():
    if len(sys.argv) < 2:
        print("用法: python3.11 verify_landing.py <SOP文档.md>")
        return 2
    path = sys.argv[1]
    if not os.path.isfile(path):
        print("文件不存在: " + path)
        return 2
    doc = io.open(path, "r", encoding="utf-8").read()
    results = []

    print("=== A. 命名与格式门禁（强制） ===")
    base = os.path.basename(path)
    results.append(check("产物为 Markdown(.md)", path.lower().endswith(".md")))
    first = doc.splitlines()[0] if doc.splitlines() else ""

    # 强制命名格式：XXX从零通用SOP.md（XXX 至少 1 个字符，其余逐字固定）
    name_ok = bool(re.match(r"^.+从零通用SOP\.md$", base, re.I))
    results.append(check("文件名严格为 XXX从零通用SOP.md", name_ok, base))

    # 标题（去掉首行 # 与空格）必须与文件名主体一致，且以 SOP 结尾
    title = re.sub(r"^#\s*", "", first).strip()
    title_sop = title.upper().endswith("SOP")
    results.append(check("标题以 SOP 结尾", title_sop, first[:60]))

    name_stem = os.path.splitext(base)[0]          # 去掉 .md
    title_norm = title.replace(" ", "")            # 容忍标题里 SOP 前的空格
    results.append(check("标题与文件名主体一致", name_stem == title_norm,
                         "文件名主体=%s | 标题=%s" % (name_stem, title_norm)))

    results.append(check("标题无版本号/日期", not re.search(r"v\d|V\d|20\d{6}|\d+年\d+月|草案|最终版", first)))
    results.append(check("文档名无版本号/日期", not re.search(r"v\d|V\d|20\d{6}|草案|最终版", base)))

    print("=== B. 自包含门禁 ===")
    results.append(check("无外部链接引用式占位", not re.search(r"(详见|见链接|参考链接)\s*https?://", doc)))
    results.append(check("含验证清单章节", "验证" in doc))

    print("=== C. 源码块提取与编译门禁 ===")
    blocks = re.findall(r"```python\n(.*?)\n```", doc, re.S)
    results.append(check("至少含 1 个 python 源码块", len(blocks) >= 1, "共 %d 个" % len(blocks)))
    tmp = tempfile.mkdtemp(prefix="sop_landing_")
    written = []
    for i, code in enumerate(blocks):
        fp = os.path.join(tmp, "block_%d.py" % i)
        io.open(fp, "w", encoding="utf-8").write(code + "\n")
        written.append(fp)
    if written:
        try:
            r = subprocess.run([sys.executable, "-m", "py_compile"] + written,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
            results.append(check("全部源码块语法编译通过", r.returncode == 0, r.stderr.strip()[:200]))
        except Exception as e:
            results.append(check("全部源码块语法编译通过", False, str(e)))
    allcode = "\n".join(blocks)
    hardcode = re.findall(r"/workspace|/root/|supervisord|固定端口\s*[:=]\s*3000", allcode)
    results.append(check("业务源码无写死路径/平台词", len(hardcode) == 0, ("命中 %d 处" % len(hardcode)) if hardcode else ""))

    print("=== 结果 ===")
    passed = sum(results)
    total = len(results)
    print("%d/%d 通过" % (passed, total))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
