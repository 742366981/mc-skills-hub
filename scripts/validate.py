#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""仓库全量校验：技能结构、frontmatter、命名、源文件与 spec.md 一致性。

用法：python3 scripts/validate.py
退出码：0 全部通过；非 0 有未通过项。
"""
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")

REQUIRED_FRONTMATTER = ["name", "description"]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with io.open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check(label, ok, detail=""):
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", label, ("  -> " + detail) if detail else ""))
    return bool(ok)


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return None
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def validate_skill(skill_dir: str):
    skill_id = os.path.basename(os.path.normpath(skill_dir))
    print("\n[%s]" % skill_id)
    results = []

    skill_md = os.path.join(skill_dir, "SKILL.md")
    spec_md = os.path.join(skill_dir, "references", "spec.md")
    meta_path = os.path.join(skill_dir, "metadata.json")

    results.append(check("SKILL.md 存在", os.path.isfile(skill_md)))
    results.append(check("references/spec.md 存在", os.path.isfile(spec_md)))
    results.append(check("source/ 目录存在", os.path.isdir(os.path.join(skill_dir, "source"))))
    results.append(check("metadata.json 存在", os.path.isfile(meta_path)))
    if not all(results):
        return results

    text = io.open(skill_md, "r", encoding="utf-8").read()
    fm = parse_frontmatter(text)
    results.append(check("frontmatter 可解析", fm is not None))
    if fm is None:
        return results
    for k in REQUIRED_FRONTMATTER:
        results.append(check("frontmatter.%s 非空" % k, bool(fm.get(k))))
    results.append(check("frontmatter.name 与目录名一致", fm.get("name") == skill_id,
                         "name=%s 目录=%s" % (fm.get("name"), skill_id)))

    meta = json.load(io.open(meta_path, "r", encoding="utf-8"))
    results.append(check("metadata.name 与目录名一致", meta.get("name") == skill_id,
                         "name=%s 目录=%s" % (meta.get("name"), skill_id)))
    results.append(check("metadata.spec_sha256 已记录", bool(meta.get("spec_sha256"))))

    src_cfg = meta.get("source_file")
    src = os.path.join(skill_dir, src_cfg) if src_cfg else None
    if src and os.path.isfile(src):
        h = sha256_file(src)
        results.append(check("源文档哈希与 metadata 一致", h == meta.get("spec_sha256"),
                             "" if h == meta.get("spec_sha256") else "需运行 sync_spec.py"))
        results.append(check("源文档与 spec.md 内容一致", h == sha256_file(spec_md),
                             "" if h == sha256_file(spec_md) else "需运行 sync_spec.py"))
    else:
        results.append(check("源文档存在（source_file=%s）" % src_cfg, False))

    # SKILL.md 不应复制规范全文的显著片段（以首个二级标题为指纹）
    spec_text = io.open(spec_md, "r", encoding="utf-8").read()
    m = re.search(r"^## .+$", spec_text, re.M)
    if m:
        fingerprint = m.group(0)
        results.append(check("SKILL.md 未复制规范正文", fingerprint not in text,
                             "命中规范章节标题" if fingerprint in text else ""))
    return results


def main():
    if not os.path.isdir(SKILLS_DIR):
        print("未找到 skills/ 目录: " + SKILLS_DIR)
        return 2
    dirs = [os.path.join(SKILLS_DIR, d) for d in sorted(os.listdir(SKILLS_DIR))
            if os.path.isdir(os.path.join(SKILLS_DIR, d))]
    print("=== 仓库技能校验：共 %d 个 ===" % len(dirs))
    all_results = []
    for d in dirs:
        all_results.extend(validate_skill(d))
    passed = sum(all_results)
    print("\n=== 结果 ===\n%d/%d 通过" % (passed, len(all_results)))
    return 0 if all_results and all(all_results) else 1


if __name__ == "__main__":
    sys.exit(main())
