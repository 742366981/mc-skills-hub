# 架构：源 → 生成关系

## 一、一个技能的组成

以种子技能 `mc-session-sop` 为例：

```
skills/mc-session-sop/
├── SKILL.md                       # 技能骨架：何时用 / 事实来源 / 工作流 / 边界
├── references/
│   └── spec.md                    # 规范全文：会话蒸馏SOP规范（= 源文档的副本）
├── scripts/
│   └── verify_landing.py          # 交付门禁：校验 SOP 文档
├── source/
│   └── 会话蒸馏SOP规范.md         # 原始规范文档（唯一维护真源）
└── metadata.json                  # 元数据 + 源文档哈希
```

## 二、两层"事实源"不矛盾

规范文档自身声明 `references/spec.md` 是"唯一事实源"——这是**技能运行时**的视角：

- Agent 加载技能时只读 `references/spec.md`，不读 `source/`
- 这样技能包是自包含的，复制到任何地方都能独立工作（符合规范第五章"自包含"要求）

而仓库维护视角下，`source/XXX规范.md` 是**唯一维护真源**：

- 人要改规范，只改 `source/`
- `references/spec.md` 是 `sync_spec.py` 从 `source/` 逐字复制的生成物
- 两者内容一致由 `validate.py` 保证

> 一句话：**运行时读 spec.md，维护时改 source/。** 脚本负责让两者永远同步。

## 三、生成链路

```
source/会话蒸馏SOP规范.md  ──[ sync_spec.py 逐字复制 ]──>  references/spec.md
                                                            ↑
SKILL.md 骨架  ──[ 引用，不复制 ]──────────────────────────┘
scripts/verify_landing.py  ──[ 门禁，独立维护 ]─────────────> 校验产物 SOP
```

- **spec.md**：确定性复制，内容 = 源文档，无任何改写；`sync_spec.py` 会写入 `spec_sha256` 到 metadata
- **SKILL.md**：人工维护的骨架，只引用 `references/spec.md`，严禁复制规范正文（避免双写漂移）
- **scripts/**：技能专属工具，独立维护，不属于"生成"范畴

## 四、为什么这样设计

1. **自包含**：技能包内自带规范全文，Agent 加载时不依赖仓库其他文件
2. **单一真源**：人只编辑一处，生成物可随时重建
3. **可校验**：哈希 + 结构校验让"文档与技能不一致"在提交前就能被发现
4. **可迁移**：zip 一个技能目录即可分发，无需携带 source/
