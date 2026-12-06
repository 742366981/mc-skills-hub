# 变更日志

按版本记录每个技能的变更。格式：`日期 — 技能 — 变更摘要`。

## 2026-12-06

- `session-sop` — 初始入库：从资料库「技能」文件夹导入会话蒸馏SOP规范与 `session-sop` 技能包，建立源→生成的仓库骨架。
- `仓库基建` — 提交前门禁自动化：新增 `.github/workflows/validate.yml`，push/PR 自动跑同步检查、结构校验与索引一致性检查。
- `仓库基建` — 强化 `validate.py`：新增 metadata 必填字段、`version` 语义化格式、`generated_file` 固定值校验，以及 SKILL.md 与 metadata 的 `name`/`display_name`/`version` 交叉一致性校验（校验项 13 → 26）。
- `文档` — 补全 README 中 `mc` 命名说明，仓库结构树补入 `CHANGELOG.md` 与 CI 工作流；更新 CONTRIBUTING 门禁章节。
