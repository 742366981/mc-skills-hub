# 日常更新流程

## 场景 A：改了某个技能的规范

```bash
# 1. 编辑源文档
vim skills/mc-session-sop/source/会话蒸馏SOP规范.md

# 2. bump 版本
#    编辑 skills/mc-session-sop/metadata.json 的 version 字段

# 3. 同步生成 spec.md（会写入新的 spec_sha256）
python3 scripts/sync_spec.py skills/mc-session-sop

# 4. 全量校验
python3 scripts/validate.py

# 5. 重建索引（若改了 display_name / description）
python3 scripts/build_index.py

# 6. 提交
git add -A && git commit -m "update(mc-session-sop): 调整某某判断规则"
```

## 场景 B：新增一个技能

见 [CONTRIBUTING.md 第二章](../CONTRIBUTING.md#二新增技能)。

## 场景 C：只改了 SKILL.md 骨架

例如调整工作流步骤或门禁调用方式：

```bash
python3 scripts/validate.py   # 确认 frontmatter 与目录名仍一致
git add -A && git commit -m "update(<skill-id>): 调整技能工作流"
```

不需要跑 `sync_spec.py`，因为规范全文没变。

## 同步机制说明

`sync_spec.py` 逐字复制源文档到 `references/spec.md`，并把源文档的 SHA-256 写入 `metadata.json` 的 `spec_sha256` 字段。

`validate.py` 会比对当前源文档哈希与 `spec_sha256`：

- 哈希一致 → 跳过，说明已同步
- 哈希不一致 → 报 FAIL，提示需要重新运行 `sync_spec.py`

这样能防止"改了源文档却忘了同步"的情况。

## 与资料库的关系

资料库「技能」文件夹存放原始规范文档与技能 zip 包，作为归档与分发来源。本仓库是长期维护的**源码仓库**：

- 新增技能时：从资料库下载 zip → 解压到 `skills/<skill-id>/` → 把规范文档放入 `source/` → 跑同步与校验
- 更新后如需回传资料库：把技能目录重新打包为 zip 上传即可
