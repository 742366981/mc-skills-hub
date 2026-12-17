# 日常更新流程

## 场景 A：改了某个技能的规范

```bash
# 1. 编辑规范全文（改完即生效，SKILL.md 直接读它）
vim skills/mc-session-sop/source/会话蒸馏SOP规范.md

# 2. bump 版本
#    编辑 skills/mc-session-sop/metadata.json 的 version 字段

# 3. 全量校验
python3 scripts/validate.py

# 4. 重建索引（若改了 display_name / description）
python3 scripts/build_index.py

# 5. 提交
git add -A && git commit -m "update(mc-session-sop): 调整某某判断规则"
```

规范只有一份，没有同步步骤——改完 `source/` 下的文件就直接生效。

## 场景 B：新增一个技能

见 [CONTRIBUTING.md 第二章](../CONTRIBUTING.md#二新增技能)。

## 场景 C：只改了 SKILL.md 骨架

例如调整工作流步骤或门禁调用方式：

```bash
python3 scripts/validate.py   # 确认 frontmatter 与目录名、规范引用仍一致
git add -A && git commit -m "update(<skill-id>): 调整技能工作流"
```

不需要动 `source/`，因为规范全文没变。

## 校验机制说明

`validate.py` 在提交前统一检查所有技能：

- 结构齐全（`SKILL.md` / `source/` / `metadata.json`）、id 以 `mc-` 开头
- frontmatter 与 metadata 的必填字段、`name` / `display_name` / `version` 交叉一致
- `source_file` 指向的规范文档存在且位于 `source/` 下
- `SKILL.md` 引用了 `source_file`、未引用已废弃的 `references/spec.md`、未复制规范正文

仓库里没有生成器、没有哈希同步——因为规范只有一份，无从漂移。

## 与资料库的关系

资料库「技能」文件夹存放原始规范文档与技能 zip 包，作为归档与分发来源。本仓库是长期维护的**源码仓库**：

- 新增技能时：从资料库下载 zip → 解压到 `skills/<skill-id>/` → 规范文档放入 `source/` → 跑校验
- 更新后如需回传资料库：把技能目录重新打包为 zip 上传即可
