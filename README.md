# mc-skills-hub

> 技能仓库：一份原始规范文档（`.md`）→ 一个可加载的 Agent 技能包。

## 这是什么

本仓库长期维护一批 Agent 技能。每个技能由两部分构成：

- **原始规范文档**：人类维护的 `.md` 文件，是**唯一的维护真源**
- **技能包**：可被 Agent 加载的技能目录（`SKILL.md` + `references/` + `scripts/`）

**核心原则**：只改原始文档，技能包里的规范全文由脚本同步生成。杜绝"文档说一套、技能跑另一套"的漂移。

> 命名说明：`mc` 是仓库维护者的团队／个人标识，`skills-hub` 意为「AI Agent 技能中枢」。本仓库集中维护一批可加载的 Agent 技能包。

## 技能索引

<!-- INDEX:START -->
| 技能 | 名称 | 说明 | 源文档 |
| :--- | :--- | :--- | :--- |
| [session-sop](skills/session-sop/) | 会话蒸馏SOP | 会话蒸馏 SOP 元规范技能：把当前会话（聊天记录）蒸馏成一份自包含、可照着做、… | `会话蒸馏SOP规范.md` |
| [zero-ai-trace](skills/zero-ai-trace/) | 零AI痕迹规范 | 零 AI 痕迹规范技能：把项目文本产出（代码注释、README、文档、commi… | `零AI痕迹规范.md` |
<!-- INDEX:END -->

> 本表由 `scripts/build_index.py` 生成，请勿手工编辑。

## 仓库结构

```
mc-skills-hub/
├── README.md                  # 本文件（索引由脚本生成）
├── CONTRIBUTING.md            # 维护规范：新增/更新/校验流程
├── CHANGELOG.md               # 变更日志
├── LICENSE                    # MIT
├── .github/workflows/
│   └── validate.yml           # CI：push/PR 自动跑门禁校验
├── _meta/                     # 模板与字段定义
│   ├── skill-spec-template.md # 原始规范文档模板
│   └── skill-frontmatter.yaml # SKILL.md frontmatter 字段定义
├── scripts/                   # 仓库维护脚本
│   ├── sync_spec.py           # 原始文档 → references/spec.md
│   ├── validate.py            # 结构/frontmatter/一致性校验
│   └── build_index.py         # 重建 README 技能索引
├── docs/
│   ├── architecture.md        # 源→生成关系与两层事实源
│   └── workflow.md            # 日常更新流程
└── skills/                    # 所有技能
    └── <skill-id>/
        ├── SKILL.md           # 技能骨架（人工维护，引用 spec.md）
        ├── references/
        │   └── spec.md        # 规范全文（由源文档同步生成）
        ├── scripts/           # 配套工具（如交付门禁）
        ├── source/            # 原始规范文档（唯一真源）
        │   └── XXX规范.md
        └── metadata.json      # 版本/标签/更新时间/生成记录
```

## 快速开始

```bash
# 1. 改了某个技能的原始文档后，同步到技能包
python3 scripts/sync_spec.py skills/<skill-id>

# 2. 校验所有技能
python3 scripts/validate.py

# 3. 重建 README 索引
python3 scripts/build_index.py
```

详细的维护流程见 [CONTRIBUTING.md](CONTRIBUTING.md)，设计说明见 [docs/architecture.md](docs/architecture.md)。
