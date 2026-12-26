# 变更日志

按版本记录每个技能的变更。格式：`日期 — 技能 — 变更摘要`。

## 2026-12-06

- `session-sop` — 初始入库：从资料库「技能」文件夹导入会话蒸馏SOP规范与 `session-sop` 技能包，建立源→生成的仓库骨架。
- `仓库基建` — 曾添加 `.github/workflows/validate.yml` 做提交前门禁自动化，经评估单人维护阶段不需要，已移除，门禁继续靠本地脚本手动执行。
- `仓库基建` — 强化 `validate.py`：新增 metadata 必填字段、`version` 语义化格式、`generated_file` 固定值校验，以及 SKILL.md 与 metadata 的 `name`/`display_name`/`version` 交叉一致性校验（校验项 13 → 26）。
- `文档` — 补全 README 中 `mc` 命名说明，仓库结构树补入 `CHANGELOG.md`；更新 CONTRIBUTING 门禁章节。

## 2026-12-17

- `仓库基建` — 新增 `scripts/frontmatter.py` 零依赖解析器，支持 YAML 多行块、注释、值内冒号；`validate.py` 与 `build_index.py` 改用共享解析器，修复多行 description 被误读为 `>-` 的问题。
- `仓库基建` — 模板通用化：`_meta/skill-spec-template.md` 内嵌的会话蒸馏专用内容抽为占位符，供新增技能复用。
- `zero-ai-trace` — 新增技能：把项目文本中的 AI 过程痕迹改写为当前状态描述，并以 `scripts/zero_ai_trace_check.py` 终验至 BLOCK 归零；源文档逐字生成 `references/spec.md`。
- `文档` — CHANGELOG 修正：移除已撤销的 CI 工作流记录，保留实际落地的校验增强记录。
- `文档` — README 优化：补入仓库地址、统一「技能中心」用词、移除已删除的 CI 结构树条目；CONTRIBUTING 修正误导性的 CI 自动校验说明，改为本地手动门禁。
- `仓库基建` — 技能 id 统一加 `mc-` 前缀：`session-sop` → `mc-session-sop`、`zero-ai-trace` → `mc-zero-ai-trace`；CONTRIBUTING 命名约定与 docs/模板/脚本示例同步更新；`validate.py` 新增前缀强制校验（校验项 52 → 54）。
- `mc-zero-ai-trace` — 规范标题改为「零AI痕迹规范」，与文件名及 display_name 一致；删除正名段中针对旧标题的历史注解。
- `mc-zero-ai-trace` — 终验脚本移除文件后缀白名单，改为按内容识别文本：含 NUL 或非 UTF-8 字节的文件判为二进制跳过，`.ini`/`Dockerfile`/`.env`/无后缀文本均纳入扫描；UTF-8 判定改用增量解码，修复长中文文件因采样截断被误判为二进制而漏扫的问题。源文档内嵌脚本、SKILL.md 说明同步更新，门禁 54/54、自洽 BLOCK 0/REVIEW 0。
- `mc-zero-ai-trace` — 规范新增「不可触碰边界（硬性铁律）」：只改文字，绝不改代码逻辑/配置值/标识符/任何功能产物，改写前后系统行为必须完全一致；命中落在功能载体上只报告、交人判定，不自动改写。同步写入 SKILL.md 边界节与脚本 docstring，明确终验脚本只读、不写文件。
- `mc-zero-ai-trace` — 补充「纯文档的适用说明」：README/设计文档/模块内 md 等不含程序功能的文本是主要改写对象，可全文改写；功能载体保护只针对代码与配置，避免铁律误伤纯文档导致规范自我限制。
- `mc-zero-ai-trace` — 新增「命中后的载体识别」执行步骤：命中后先判位置再决定动作——纯文档/注释/人读文案改写，配置值/标识符/字符串常量只报告不改写，拿不准按功能载体处理；SKILL.md 工作流插入为第 3 步（终验顺延至第 5 步），让铁律可执行、不靠临场判断。
- `mc-zero-ai-trace` — 第 1 节补「载体识别对照」✗/✓ 正反例（注释/文档/配置值/字符串常量四类），把识别边界用实例钉死；整块纳入显式豁免，自洽声明豁免区由四处增为五处。门禁 54/54、自洽 BLOCK 0/REVIEW 0。
- `仓库基建` — 架构简化为**单一事实源**：取消 `source → references/spec.md` 的生成机制，两个技能都改为 SKILL.md 直接引用 `source/XXX规范.md`；删除两份 `references/spec.md`、`scripts/sync_spec.py` 及 metadata 中的 `generated_file`/`spec_sha256` 字段。`validate.py` 去掉哈希/双模式分支，改为校验 source 存在、SKILL.md 引用 source 路径且不复制正文；CONTRIBUTING/README/docs 全部改为单一结构口径。门禁 48/48。
- `mc-zero-ai-trace` — 第 4 节「记录的归宿」补两处：引言「三类」改「四类」（决策/证据/过程/沟通）、窄口径「核心代码注释」改「以当前状态为职能的产出」；表格后新增「称谓说明」（细节记录文档为占位称谓，接入时映射）与「归宿地的判定豁免」（历史职能载体即细节文档/commit/版本历史/CHANGELOG 里的内容按记录职能对待，不套用第 0 节判断，堵住与全场景无豁免的逻辑冲突）。新增文字经终验 BLOCK 0/REVIEW 0，不自相矛盾。
- `mc-zero-ai-trace` — 终验脚本修漏报 bug：白名单复合词是某些 BLOCK 词的子串时，原逻辑对遮蔽行检测 BLOCK 导致漏报（如白名单「参考项目」吃掉 BLOCK 词「对齐参考项目」）。改为 BLOCK 用原始行、REVIEW 与日期用遮蔽行；源文档内嵌脚本同步，逐字一致。版本 1.0.0 → 1.0.1；SKILL.md 补「归宿地豁免」边界（commit/PR/CHANGELOG 里的变更记录不改写，只处理对话腔/修饰腔），消解 description 的定位张力。穷举验证 1 个受影响 BLOCK 词已修复、REVIEW 误报保护不变。
- `mc-zero-ai-trace` — 全面体检修三处：① 终验脚本豁免标记由子串匹配改为整行严格匹配（新增 `exempt_kind`），修复「行内提到 `AI-TRACE-EXEMPT:START` 字面串即误开豁免、吞掉其后所有命中」的漏报 bug，真标记支持裸写/`<!-- -->`/`#`/`//` 四种形态；② 规范第 2 节「取代/不再」归级统一为 REVIEW（原表格列 BLOCK、脚本与两级判定列 REVIEW，自相矛盾），第③类证据日期锚定在两级判定中补明归 REVIEW；③ 第 1 节补 1 MB 单文件大小上限披露，目录扫描超限时报告跳过数量。版本 1.0.1 → 1.0.2；内嵌脚本逐字一致、自洽 BLOCK 0/REVIEW 0、门禁 48/48，历史修复全回归通过。
- `mc-zero-ai-trace` — 目录扫描单文件大小上限由 1 MB 提到 10 MB（几 MB 的需求文档属规范核心扫描对象，1 MB 偏低）；超限跳过提示与单文件直传不受限的机制不变。版本 1.0.2 → 1.0.3。
- `mc-zero-ai-trace` — 第 1 节适用范围把载体列举显式标为开放举例：增补「需求文档」（此前列举漏列，与 10 MB 上限为需求文档放宽的取向不一致），表头改「典型举例（不限于此）」、各行加「等」、补一句「不以列举为准」的前导说明，消除封闭清单观感、坐实全场景无豁免；SKILL.md 边界节同步补「需求文档」。纯文字改动、未动脚本，内嵌逐字一致；版本 1.0.3 → 1.0.4。
- `mc-zero-ai-trace` — 删去「项目文档」举例中的「方案文档」：与设计文档高度重叠，举例只需保留一个代表，避免近义词并列引人追问区别；全场景判定靠兜底原则、不靠举例，删之无影响。版本 1.0.4 → 1.0.5。
- `文档` — 新增 `docs/workbuddy-project-instruction.md`：逐字备份 WorkBuddy 平台侧项目指令，防平台侧丢失，标注「平台侧为准、本文件为归档副本」，不参与技能加载、不受单一事实源条款约束；README 仓库结构树补入该行。纯文档改动，未动技能，版本号不变。
