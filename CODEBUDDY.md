# CODEBUDDY.md

本文件是新对话自动加载的项目背景。AI 在处理本仓库任务前先读此文件，据此理解项目定位、机制与约定。

## 项目定位

AI Agent 技能中心（skills hub）。把一份人类维护的规范文档，转成一个可被 Agent 加载的技能包。当前收录两个技能：`session-sop`、`zero-ai-trace`。

`mc` 为维护者的团队／个人标识；`skills-hub` 意为 Agent 技能中枢。

## 核心机制：单一真源

每个技能由两部分组成，职责严格分离：

- **维护期真源**：`skills/<skill-id>/source/XXX规范.md`，人类只改这里。
- **运行期事实源**：`skills/<skill-id>/references/spec.md`，由 `sync_spec.py` 从源文档逐字复制生成，哈希写入 `metadata.json`。

关键约定：

- Agent 运行时只读 `references/spec.md`，不读 `source/`。技能包自包含，单独拷走即可独立工作。
- 改规范只动 `source/`，再跑同步脚本生成 `spec.md`；直接改 `spec.md` 会在下次同步时被覆盖。
- `SKILL.md` 只写骨架（何时用／事实来源／工作流／边界），规范全文放 `spec.md`，不在骨架里复制正文。
- `validate.py` 比对源与产物的哈希及交叉字段，确保文档与技能一致。

## 当前技能

| 技能 id | 名称 | 用途 |
| :--- | :--- | :--- |
| `session-sop` | 会话蒸馏SOP | 把会话（聊天记录）蒸馏成自包含、可从零复刻的 Markdown SOP 文档 |
| `zero-ai-trace` | 零AI痕迹规范 | 把文本里的 AI 过程痕迹改写为当前状态描述，用终验脚本扫到 BLOCK 归零 |

## 维护工作流

改动规范或新增技能，按此顺序操作：

```bash
# 1. 改源文档后，同步生成 spec.md 并写入哈希
python3 scripts/sync_spec.py skills/<skill-id>

# 2. 全量校验（结构/frontmatter/交叉字段/哈希一致性）
python3 scripts/validate.py

# 3. 重建 README 技能索引
python3 scripts/build_index.py
```

提交前门禁：三条命令全部通过（当前基线 52/52 校验、2/2 同步一致）。推送若遇 502，用 `git -c http.version=HTTP/2 push origin master`。

## 新增技能

走 `CONTRIBUTING.md` 的完整流程：以 `_meta/skill-spec-template.md` 为规范模板、`_meta/skill-frontmatter.yaml` 为字段定义，建好 `source/` → 跑同步 → 校验 → 重建索引 → 记入 `CHANGELOG.md`。

## 详细文档

- [README.md](README.md) — 项目入口与技能索引
- [CONTRIBUTING.md](CONTRIBUTING.md) — 新增／更新／校验流程
- [docs/architecture.md](docs/architecture.md) — 源→生成关系与两层事实源
- [docs/workflow.md](docs/workflow.md) — 日常更新流程
- [CHANGELOG.md](CHANGELOG.md) — 变更日志
