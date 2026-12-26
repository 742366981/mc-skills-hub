# mc-skills-hub

> AI Agent 技能中心：一份原始规范文档（`.md`）→ 一个可加载的 Agent 技能包。

**仓库地址**：https://github.com/742366981/mc-skills-hub

## 这是什么

本仓库长期维护一批 Agent 技能。每个技能就是一份自包含的规范：

- **规范全文**：`source/XXX规范.md`，人类维护，也是 Agent 运行时直接读取的**唯一事实源**
- **技能骨架**：`SKILL.md`（工作流/边界，引用规范全文）+ `scripts/`（配套工具）

**核心原则**：规范只有一份，就在 `source/`，不多不少。没有副本、没有同步、没有漂移——改规范就是改这一份，Agent 读的也是这一份。

> 命名说明：`mc` 是仓库维护者的团队／个人标识，`skills-hub` 意为「AI Agent 技能中心」。

## 技能索引

<!-- INDEX:START -->
| 技能 | 名称 | 说明 | 源文档 |
| :--- | :--- | :--- | :--- |
| [mc-session-sop](skills/mc-session-sop/) | 会话蒸馏SOP | 会话蒸馏 SOP 元规范技能：把当前会话（聊天记录）蒸馏成一份自包含、可照着做、… | `会话蒸馏SOP规范.md` |
| [mc-zero-ai-trace](skills/mc-zero-ai-trace/) | 零AI痕迹规范 | 零 AI 痕迹规范技能：把项目文本产出（代码注释、README、文档、commi… | `零AI痕迹规范.md` |
<!-- INDEX:END -->

> 本表由 `scripts/build_index.py` 生成，请勿手工编辑。

## 仓库结构

```
mc-skills-hub/
├── README.md                  # 本文件（索引由脚本生成）
├── CONTRIBUTING.md            # 维护规范：新增/更新/校验流程
├── CHANGELOG.md               # 变更日志
├── LICENSE                    # MIT
├── _meta/                     # 模板与字段定义
│   ├── skill-spec-template.md # 原始规范文档模板
│   └── skill-frontmatter.yaml # SKILL.md frontmatter 字段定义
├── scripts/                   # 仓库维护脚本
│   ├── validate.py            # 结构/frontmatter/引用一致性校验
│   └── build_index.py         # 重建 README 技能索引
├── docs/
│   ├── architecture.md        # 单一事实源结构说明
│   ├── workflow.md            # 日常更新流程
│   └── workbuddy-project-instruction.md # WorkBuddy 平台项目指令的备份
└── skills/                    # 所有技能
    └── <skill-id>/
        ├── SKILL.md           # 技能骨架（人工维护，直接引用 source 规范）
        ├── scripts/           # 配套工具（如交付门禁）
        ├── source/            # 规范全文（唯一事实源，Agent 直接读取）
        │   └── XXX规范.md
        └── metadata.json      # 版本/标签/更新时间
```

## 快速开始

```bash
# 1. 校验所有技能
python3 scripts/validate.py

# 2. 重建 README 索引
python3 scripts/build_index.py
```

详细的维护流程见 [CONTRIBUTING.md](CONTRIBUTING.md)，设计说明见 [docs/architecture.md](docs/architecture.md)。
