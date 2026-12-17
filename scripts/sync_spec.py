#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把技能的原始规范文档逐字复制到 references/spec.md，并把源文档 SHA-256 写入 metadata.json。

用法：
    python3 scripts/sync_spec.py <skill-id>       # 同步单个技能，如 mc-session-sop
    python3 scripts/sync_spec.py skills/<id>      # 也接受路径写法
    python3 scripts/sync_spec.py --all            # 同步全部技能
    python3 scripts/sync_spec.py --all --check    # 只检查是否需同步，不写文件

退出码：0 全部成功；非 0 有失败或未同步项。
"""
import hashlib
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_source_file(skill_dir: str, metadata: dict):
    """优先用 metadata.json 的 source_file，否则取 source/ 下唯一的 .md。"""
    src_cfg = metadata.get("source_file")
    if src_cfg:
        p = os.path.join(skill_dir, src_cfg)
        if os.path.isfile(p):
            return p
    source_dir = os.path.join(skill_dir, "source")
    if os.path.isdir(source_dir):
        mds = [f for f in os.listdir(source_dir) if f.lower().endswith(".md")]
        if len(mds) == 1:
            return os.path.join(source_dir, mds[0])
        if len(mds) > 1:
            raise RuntimeError("source/ 下有多个 .md，请在 metadata.json 指定 source_file: " + ", ".join(mds))
    raise RuntimeError("未找到源规范文档（source/*.md）")


def sync_one(skill_dir: str, check_only: bool) -> bool:
    skill_id = os.path.basename(os.path.normpath(skill_dir))
    meta_path = os.path.join(skill_dir, "metadata.json")
    metadata = {}
    if os.path.isfile(meta_path):
        with io.open(meta_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)

    src = find_source_file(skill_dir, metadata)
    rel_src = os.path.relpath(src, skill_dir).replace(os.sep, "/")
    with io.open(src, "rb") as f:
        raw = f.read()
    digest = sha256_bytes(raw)

    target = os.path.join(skill_dir, "references", "spec.md")
    current = None
    if os.path.isfile(target):
        with io.open(target, "rb") as f:
            current = f.read()

    already = current == raw
    recorded = metadata.get("spec_sha256")
    meta_ok = recorded == digest

    if check_only:
        ok = already and meta_ok
        flag = "OK" if ok else "NEED-SYNC"
        print("  [%s] %-20s spec=%s meta=%s" % (
            flag, skill_id, "一致" if already else "不一致", "一致" if meta_ok else "不一致"))
        return ok

    changed = []
    if not already:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with io.open(target, "wb") as f:
            f.write(raw)
        changed.append("references/spec.md")

    if not meta_ok:
        metadata["spec_sha256"] = digest
        metadata["source_file"] = rel_src
        metadata["generated_file"] = "references/spec.md"
        with io.open(meta_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)
            f.write("\n")
        changed.append("metadata.json")

    print("  [OK] %-20s %s" % (skill_id, "(" + ", ".join(changed) + " 已更新)" if changed else "(无需变更)"))
    return True


def resolve_skill_dirs(args):
    if not args:
        return []
    if args[0] == "--all":
        if not os.path.isdir(SKILLS_DIR):
            return []
        return [os.path.join(SKILLS_DIR, d) for d in sorted(os.listdir(SKILLS_DIR))
                if os.path.isdir(os.path.join(SKILLS_DIR, d))]
    p = args[0]
    if os.path.isdir(p):
        return [p]
    return [os.path.join(SKILLS_DIR, p)]


def main():
    args = sys.argv[1:]
    check_only = "--check" in args
    args = [a for a in args if a != "--check"]
    skill_dirs = resolve_skill_dirs(args)
    if not skill_dirs:
        print("用法: python3 scripts/sync_spec.py <skill-id> | --all [--check]")
        return 2

    print("=== 同步规范全文%s ===" % ("（仅检查）" if check_only else ""))
    results = []
    for d in skill_dirs:
        if not os.path.isdir(d):
            print("  [FAIL] 技能目录不存在: " + d)
            results.append(False)
            continue
        try:
            results.append(sync_one(d, check_only))
        except Exception as e:
            print("  [FAIL] %s: %s" % (os.path.basename(d), e))
            results.append(False)

    print("%d/%d 成功" % (sum(results), len(results)))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
