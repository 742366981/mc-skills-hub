# 维护规范

本文件规定如何在 `mc-skills-hub` 中新增与更新技能。所有操作遵循一条铁律：

> **每个技能只有一份规范：`source/XXX规范.md`，它是唯一事实源；`SKILL.md` 直接引用它，不生成、也不维护任何规范副本。**

## 一、技能命名

- 技能目录用 kebab-case，且**统一以 `mc-` 前缀开头**：`mc-session-sop`、`mc-pdf-summarizer`
- `mc-` 是仓库标识前缀，用于区分本中心的技能与其他来源；由 `validate.py` 强制校验
- 目录名必须与 `SKILL.md` frontmatter 及 `metadata.json` 的 `name` 字段三者完全一致
- 原始规范文档以 `规范.md` 结尾（元规范惯例），产物 SOP 以 `从零通用SOP.md` 结尾——两者角色不同，不可混用

## 二、新增技能

1. 建目录：`skills/<skill-id>/`，含 `source/`、`scripts/`
2. 按 [`_meta/skill-spec-template.md`](_meta/skill-spec-template.md) 编写 `source/XXX规范.md`——这就是规范全文，运行时直接读它
3. 按 [`_meta/skill-frontmatter.yaml`](_meta/skill-frontmatter.yaml) 编写 `SKILL.md` 骨架：
   - frontmatter 填全必填字段
   - 正文写明"何时用 / 事实来源 / 工作流 / 边界"
   - 在工作流里**直接引用 `source/XXX规范.md`**，不复制规范正文
4. 建 `metadata.json`（见下方字段），`source_file` 指向刚写的规范文档
5. 校验并重建索引：
   ```bash
   python3 scripts/validate.py
   python3 scripts/build_index.py
   ```
6. 提交，在 `CHANGELOG.md`（如启用）记录变更

## 三、更新技能

**只改那一份规范**：

1. 编辑 `skills/<skill-id>/source/XXX规范.md`——改完即生效，`SKILL.md` 加载时直接读它
2. bump `metadata.json` 中的 `version`
3. 校验、重建索引（命令同上）
4. 若 `SKILL.md` 骨架的工作流/门禁也变了，一并修改骨架后重新校验

## 四、metadata.json 字段

| 字段 | 说明 |
| :--- | :--- |
| `name` | 技能 id，与目录名、`SKILL.md` 的 `name` 一致 |
| `display_name` | 中文显示名 |
| `version` | 语义化版本 `MAJOR.MINOR.PATCH` |
| `tags` | 标签数组 |
| `source_file` | 规范文档相对路径，如 `source/会话蒸馏SOP规范.md`；`validate.py` 校验它存在且位于 `source/` 下 |
| `updated_at` | 最近更新日期 |

> 没有 `generated_file`、没有哈希字段——规范只有一份，不存在"副本同步"或"漂移检测"的需要。

## 五、提交前门禁

```bash
python3 scripts/validate.py                # 必须通过（退出码 0）
python3 scripts/build_index.py             # 索引与技能目录一致
```

提交前务必在本地手动跑完上面两条门禁，全部通过再提交。仓库当前未配置 CI 自动校验，门禁靠维护者自觉执行。

`validate.py` 会检查：

- 目录结构完整：`SKILL.md`、`source/`、`metadata.json` 齐全
- `SKILL.md` frontmatter 必填字段（`name`、`description`）齐全，`name` 与目录名一致
- 技能 id 以 `mc-` 开头
- `metadata.json` 必填字段齐全、可解析、`version` 符合 `MAJOR.MINOR.PATCH`
- **交叉一致性**：`SKILL.md` 与 `metadata.json` 的 `name` / `display_name` / `version` 一致（防止两处手工字段各自漂移）
- `source_file` 指向的规范文档存在且位于 `source/` 下
- `SKILL.md` 引用了 `source_file` 路径，且未引用已废弃的 `references/spec.md`
- `SKILL.md` 未复制规范正文（规范章节标题指纹检测）
