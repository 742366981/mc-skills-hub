# 维护规范

本文件规定如何在 `mc-skills-hub` 中新增与更新技能。所有操作遵循一条铁律：

> **原始规范文档是唯一维护真源；技能包里的 `references/spec.md` 是生成产物，永不手改。**

## 一、技能命名

- 技能目录用 kebab-case，且**统一以 `mc-` 前缀开头**：`mc-session-sop`、`mc-pdf-summarizer`
- `mc-` 是仓库标识前缀，用于区分本中心的技能与其他来源；由 `validate.py` 强制校验
- 目录名必须与 `SKILL.md` frontmatter 及 `metadata.json` 的 `name` 字段三者完全一致
- 原始规范文档以 `规范.md` 结尾（元规范惯例），产物 SOP 以 `从零通用SOP.md` 结尾——两者角色不同，不可混用

## 二、新增技能

1. 建目录：`skills/<skill-id>/`，含 `references/`、`scripts/`、`source/`
2. 按 [`_meta/skill-spec-template.md`](_meta/skill-spec-template.md) 编写 `source/XXX规范.md`
3. 按 [`_meta/skill-frontmatter.yaml`](_meta/skill-frontmatter.yaml) 编写 `SKILL.md` 骨架：
   - frontmatter 填全必填字段
   - 正文写明"何时用 / 事实来源 / 工作流 / 边界"
   - 规范全文**不写进 SKILL.md**，改为引用 `references/spec.md`
4. 建 `metadata.json`（见下方字段）
5. 同步生成规范全文：
   ```bash
   python3 scripts/sync_spec.py skills/<skill-id>
   ```
6. 校验并重建索引：
   ```bash
   python3 scripts/validate.py
   python3 scripts/build_index.py
   ```
7. 提交，在 `CHANGELOG.md`（如启用）记录变更

## 三、更新技能

**永远从源文档出发**：

1. 编辑 `skills/<skill-id>/source/XXX规范.md`
2. bump `metadata.json` 中的 `version`
3. 重新同步、校验、重建索引（命令同上）
4. 若 `SKILL.md` 骨架的工作流/门禁也变了，一并修改骨架后重新校验

禁止直接编辑 `references/spec.md`——下次同步会被覆盖。

## 四、metadata.json 字段

| 字段 | 说明 |
| :--- | :--- |
| `name` | 技能 id，与目录名、`SKILL.md` 的 `name` 一致 |
| `display_name` | 中文显示名 |
| `version` | 语义化版本 `MAJOR.MINOR.PATCH` |
| `tags` | 标签数组 |
| `source_file` | 原始规范文档相对路径，如 `source/会话蒸馏SOP规范.md` |
| `generated_file` | 生成产物路径，固定 `references/spec.md` |
| `spec_sha256` | 源文档的内容哈希，由 `sync_spec.py` 自动写入，用于判断是否需重新同步 |
| `updated_at` | 最近更新日期 |

## 五、提交前门禁

```bash
python3 scripts/sync_spec.py --all --check  # 源文档与技能包同步
python3 scripts/validate.py                # 必须通过（退出码 0）
python3 scripts/build_index.py             # 索引与技能目录一致
```

提交前务必在本地手动跑完上面三条门禁，全部通过再提交。仓库当前未配置 CI 自动校验，门禁靠维护者自觉执行。

`validate.py` 会检查：

- 目录结构完整：`SKILL.md`、`references/spec.md`、`source/`、`metadata.json` 齐全
- `SKILL.md` frontmatter 必填字段（`name`、`description`）齐全，`name` 与目录名一致
- `metadata.json` 必填字段齐全、可解析、`version` 符合 `MAJOR.MINOR.PATCH`、`generated_file` 固定为 `references/spec.md`
- **交叉一致性**：`SKILL.md` 与 `metadata.json` 的 `name` / `display_name` / `version` 一致（防止两处手工字段各自漂移）
- 源文档哈希与 `metadata.spec_sha256` 一致、`source/` 与 `references/spec.md` 内容一致
- `SKILL.md` 未复制规范正文（规范章节标题指纹检测）
