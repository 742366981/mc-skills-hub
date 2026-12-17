# 零AI痕迹规范

> **正名**：本规范约束**一切会被人读到的项目文本产出**，代码注释只是其中一类。任何项目、任何技术栈、任何载体直接取用；接入时仅需把「记录的归宿」一节映射到本项目的文档结构。

项目的一切文本产出中只允许**当前状态描述**：写「代码此刻是什么、规则此刻是什么」，写「是什么」与「怎么做」，写「为什么（此刻成立的因果）」。记录「AI 做过什么笔记、经历过什么过程」的写法均属痕迹，全场景永久铁律。

## 0. 唯一判断标准

对任何一句候选文本，只问一句：

> **删掉它，读者对「代码 / 系统此刻的行为与规则」的理解是否受损？**

- **受损 → 写**。它承载当前事实。
- **不受损 → 删**。它记录的是过程、来处、证据或情绪——属于痕迹。

这一条覆盖所有取舍，后续章节是它的分类展开。判断时把两样东西分开：

| 写（当前状态） | 不写（痕迹） |
|:---|:---|
| 规则本身：此刻生效的行为、约束、因果机制 | 规则的来处：谁在何时定夺、何时做过验证 |
| 结论：缺任一项即被网关拒绝 | 证据本体：采集时刻、原始数据、场景名称 |

"为什么"写的是**此刻成立的因果机制**（随机化会破坏会话一致性），不是**时间戳与决策记录**。因果机制是当前规则；时间戳是来处。

## 1. 适用范围（全场景，无豁免）

下表按载体列出**常见举例，不是穷举清单**；某一类文本是否入表，不影响它是否被覆盖——判定只看"是否会被人读到"。

| 载体 | 典型举例（不限于此） |
|:---|:---|
| 代码文本 | 行注释、块注释、docstring、TODO/NOTE 标记、类型注解描述等 |
| 面向读者的代码产出 | 错误消息、日志文案、README、CLI 帮助文本、示例配置注释等 |
| 项目文档 | 需求文档、设计文档、细节记录、README、方案文档、模块内 `*.md` 等 |
| 版本协作文本 | commit message、PR / MR 标题与正文、分支描述等 |

判定原则：凡是会被人读到的项目产出文本一律适用，不以载体列举为准——列举有遗漏，场景无边界。

**不可触碰边界（硬性铁律）**：本规范只作用于文字本身，绝不改动代码逻辑、配置项的值、数据结构、字符串常量、标识符及任何影响程序或系统行为的产物。判定准绳：一次改写前后，除被改的文字外，文件对程序或系统的行为必须完全一致。注释归注释，值归值——命中痕迹若落在配置值、标识符、字符串常量等功能载体上，只报告位置、交人按语义判定，绝不自动改写，也不得据此调整任何功能配置。此边界只限定改写动作的对象，不豁免任何文本的检查——所有文本仍按第 1 节全覆盖。

**纯文档的适用说明**：README、设计文档、模块内 `*.md`、细节记录等本身不含程序功能的文档，其正文文字是本规范的主要改写对象，可依第 0 节判断标准与第 2、3 节写法直接全文改写——本铁律中「命中功能载体只报告、不自动改写」的约束只针对代码与配置等功能载体，不施加于纯文档。纯文档同样全程接受检测、同样遵守只写当前状态的标准；这里改变的是文字质量，不存在被影响的功能行为。

**命中后的载体识别（执行步骤）**：字面串命中只是候选，改写前必须先判断命中位置落在哪类载体上，再决定动作：

| 命中位置 | 性质 | 动作 |
|:---|:---|:---|
| 纯文档正文（README、设计文档、模块内 `*.md` 等） | 无程序功能 | 全文改写 |
| 代码/配置中的注释（`#` / `//` / `/* */` / `<!-- -->` 等注释符标示的文字） | 给人读的文本 | 改写 |
| 错误消息、日志文案、CLI 帮助文本 | 给人读的字符串 | 改写 |
| 配置值（`key = value` 的值、环境变量值等） | 影响程序行为 | 只报告位置，不改写 |
| 标识符、变量名、函数名、字段名、协议字段 | 影响程序行为 | 只报告位置，不改写 |
| 其他字符串常量 | 可能影响程序行为 | 只报告位置，不改写 |

识别次序：先看文件性质（纯文档 / 代码或配置），再看命中行所处的语法位置（注释区 / 赋值或调用等功能区）。给人读的按文本改写，给机器读的按功能载体保护。拿不准时按功能载体处理——只报告、不改写，交人判定。

<!-- AI-TRACE-EXEMPT:START -->

**载体识别对照**——同一个痕迹串落在何处，决定改写还是只报告：

| 载体 | ✗ 命中例 | 动作 | ✓ 结果 |
|:---|:---|:---|:---|
| 代码注释 | `# 按用户要求保留兼容分支` | 改写 | `# 兼容分支覆盖旧客户端的 v1 请求路径` |
| 纯文档正文 | `## 以下是本次改动的要点` | 改写 | `## 改动要点` |
| 配置值 | `KEEP_LEGACY = "按用户要求"` | 只报告，不改写 | 值保持不变，交人判定 |
| 字符串常量 | `msg = "已按要求处理完成"` | 只报告，不改写 | 值保持不变，交人判定 |

判别要点：注释与文档给人读，改写不触碰程序行为；配置值与字符串常量会被程序读取、其值参与运行，命中时只标注位置。上表 ✗ 例中的字面串仅为演示识别规则而列，不参与检测。

<!-- AI-TRACE-EXEMPT:END -->

终验脚本按文件内容识别文本，不依赖扩展名：`.ini`、`.conf`、`.env`、`Dockerfile` 以及任意后缀或无后缀的纯文本均在扫描范围；含 NUL 字节或非 UTF-8 编码的二进制文件自动跳过。目录扫描设单文件 10 MB 上限（工程保护，避免超大文件拖慢扫描），超限文件跳过并在报告中提示数量；直接指定该单文件则仍会检查。版本协作文本（commit / PR 正文）在提交环节按同一词表人工复核。

## 2. 判定标准（七类）

<!-- AI-TRACE-EXEMPT:START -->

| 类别 | 判定特征（引号内为被禁止的字面串） | 当前状态写法 |
|:---|:---|:---|
| ① 溯源 / 拍板 | 「用户决策 20XX-XX-XX」「用户明确」「用户指定」「拍板」「对齐参考项目 xxx」「根据用户要求」「经确认」「按指示」 | 直接陈述当前行为与依据 |
| ② 历史演进词 | 「旧实现」「原先」「原来的」「已删除」「已废弃」「已下线」「已移除」「已迁移」「已过时」「废止」「BREAKING」「变化：删除…」 | 只写当前生效状态；变更过程归版本历史。「取代」「不再」属语境边界词，归 REVIEW，见下方两级判定 |
| ③ 证据日期锚定 | 代码注释中的「实测 20XX-XX-XX」「自 20XX-XX 起」「生产事故 · 20XX-XX-XX」等一切日期锚定的证据句 | 结论写进注释；证据本体（采集时刻、数据、场景）落专门文档 |
| ④ 引用与元话语 | 「详见」「参见」「参考 xxx」「按规范」「见上文」「如前所述」「如上所述」「综上所述」「值得注意的是」「需要指出的是」「总而言之」「以下是」「本节介绍」「本文将」 | 把当前生效的标准本身写进注释；文档正文直接展开内容 |
| ⑤ 对话腔 | 「好的」「明白了」「我来」「为您」「帮您」「已按要求」「抱歉」 | 陈述事实与行为，删除对话过程 |
| ⑥ 含糊与修饰腔 | 结论悬置：「应该可以」「大概」「没准」「试试看」「待确认再定」；修饰腔：「强大」「完美」「优雅地」「极致」「非常」 | 结论写确定行为与条件；修饰词删除，名词与动词本身已足够 |
| ⑦ 残缺标点 | 批量替换留下的 `（）` `（，` `（。` `）,）` `> ****` 等破损 | 终验时一并清理 |

<!-- AI-TRACE-EXEMPT:END -->

<!-- AI-TRACE-EXEMPT:START -->

引号内的字面串即被禁止的目标串，供终验直接取用；引号外的描述文字本身不含禁词。

**两级判定**：确定性痕迹（溯源、历史演进、元话语结构自指、对话腔、含糊修饰、残缺标点）列为 BLOCK，命中即改；语境相关词（"详见/参见/参考/按规范/我来/不再/取代"）列为 REVIEW——它们在"讨论规范、引用术语、描述当前否定状态"时是正常用词，只提示、由人按语义判定，不判失败；证据日期锚定（第③类）同列 REVIEW——日期可能指向合法的版本历史，需人工判定是痕迹还是正当记录。终验脚本对 REVIEW 逐条列出，对 BLOCK 计失败。

"可能 / 也许"的边界：开放条件陈述（连接池耗尽时可能触发超时）描述风险空间，通过；结论的不确定表述属结论悬置，禁止（示例见上表⑥类）。

<!-- AI-TRACE-EXEMPT:END -->

## 3. 写法对照

<!-- AI-TRACE-EXEMPT:START -->

**① 溯源 / 拍板**——注释是给所有读代码的人看的，读者需要的是规则本身：

- ✗ `# 用户拍板：这里必须用固定 UA`（记录了决策过程，读代码的人不知道规则内容）
- ✓ `# 此处 UA 固定为启动配置值，随机化会破坏会话一致性`（规则 + 事实依据）

**② 历史演进词**——变更过程只存在于版本历史中，工作区里只有当前形态：

- ✗ `# 不再自研单元注册表，改用连接池模块`（两个时态：过去 + 现在）
- ✓ `# 单元资源注册表在连接池模块，本模块直接消费`（单一时态）

**③ 证据日期锚定**——证据是验证记录，不是代码的一部分：

- ✗ `# 线上压测实测 20XX-XX-XX：缺任一项即被网关拒绝`
- ✓ `# 缺任一项即被网关拒绝`（结论）；证据本体落项目的细节记录文档

**④ 引用与元话语**——被引用的对象会移动、改名；元话语是文章结构的自我介绍，读者要的是内容：

- ✗ `# 参数填充详见认证模块文档 §3`（读者被迫跳出代码找答案）
- ✓ `# token 为空时先拉取 token，会话缺失时抛 PoolEmptyError`（标准内联）
- ✗ `## 以下是本次改动的要点说明`（结构自指）
- ✓ `## 改动要点`（直接命名内容）

**⑤ 对话腔**——对话过程属于会话，不属于产出物：

- ✗ `# 好的，明白了，这里我来处理超时兜底`
- ✓ `# 超时兜底：重试两次后抛 RequestFailedError`

**⑥ 含糊与修饰腔**——悬置的结论传递不了信息，修饰词堆不出质量：

- ✗ `# 这样改应该可以了，非常优雅地解决了竞态问题`
- ✓ `# 竞态消除：句柄获取与释放均在同一协程内完成`

**⑦ 残缺标点**——批量清理操作留下的机械痕迹：

- ✗ `# 超时兜底（，重试两次` / `## 说明 （）`
- ✓ 清理后通读一遍，破损即删

**"为什么"的粒度**——写因果，不写来处：

- ✗ `# 按用户要求保留兼容分支`（决策来处）
- ✓ `# 兼容分支覆盖旧客户端的 v1 请求路径`（当前因果与适用范围）

<!-- AI-TRACE-EXEMPT:END -->

## 4. 记录的归宿

决策、证据、过程、沟通四类记录各有归宿，以当前状态为职能的产出只保留结论本身：

| 记录类型 | 归宿 |
|:---|:---|
| 决策背景（约束来源、取舍依据） | 项目的细节记录文档（长期价值类） |
| 事实证据（实测数据、抓包记录、生产事故） | 项目的细节记录文档（长期价值类） |
| 变更过程（何时改、为什么改、改了什么） | commit message + 版本历史 |
| 零长期价值的过程性沟通 | 不落盘 |

**称谓说明**：表中「项目的细节记录文档」是占位称谓，指接入项目自行指定的、承载长期价值记录的文档（如设计决策记录、实测记录）；本规范不绑定具体路径，接入时映射到本项目实际文件。

**归宿地的判定豁免**：上表列出的归宿地（细节记录文档、commit message、版本历史与 CHANGELOG）是历史信息的合法承载处。决策背景、证据本体、变更过程外迁至此后，按其「记录来龙去脉」的职能对待，不套用第 0 节「删掉它是否损害当前理解」的判断——在这些载体里，它们服务的正是理解来处。痕迹判定只针对以当前状态为职能的产出：代码注释、README、主文档正文、错误消息、日志文案、CLI 帮助文本。历史职能载体同样不得混入对话腔、修饰腔、残缺标点等与信息无关的文字。

## 5. 边界判定

<!-- AI-TRACE-EXEMPT:START -->

四类容易误伤的场景，按「字面串指向什么」判定：

| 场景 | 示例 | 判定 |
|:---|:---|:---|
| 当前行为的否定陈述 | 「共享实例时状态不串」「该参数不接受 0」 | ✅ 通过——描述当前规则 |
| 第三方世界的客观状态 | 「该版本属低权重代际」「该框架属遗留技术栈」 | ✅ 通过——描述外部事实，与本项目变更过程无关 |
| 指向本项目变更过程的对比 | 「改用 X 后不再崩溃」「响应快了一个量级（原来是 Y）」 | ✗ 痕迹——两个时态 |
| 结论的证据来处 | 「实测 20XX-XX-XX 确认该分支已关闭」 | ✗ 痕迹——时间戳属来处 |

<!-- AI-TRACE-EXEMPT:END -->

## 6. 终验流程

批量清理后运行终验脚本，命中归零才算完成。中文禁词在部分 shell 的 grep 下存在编码误报，统一用 Python 按字符匹配。脚本按内容识别任意文本文件（含无后缀的配置与脚本），并把「检测禁词的代码自身」「词表类元规范」列入显式豁免。

把下面的脚本保存为 `scripts/zero_ai_trace_check.py`：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零 AI 痕迹终验：扫描项目文本产出，报告痕迹字面串命中。

本脚本只读：逐行读取、报告命中，不写入文件、不改动配置值或任何功能产物。
命中若落在配置/标识符等功能载体上，仅作提示，由人按语义判定。

用法：
    python3 zero_ai_trace_check.py <目录或文件>
    python3 zero_ai_trace_check.py <目录> --review   # 只列出需人工复核项

退出码：0=归零；1=有 BLOCK 命中；2=用法错误。
"""
import argparse
import codecs
import pathlib
import re
import sys

EXEMPT_START = "AI-TRACE-EXEMPT:START"
EXEMPT_END = "AI-TRACE-EXEMPT:END"

BLOCK_WORDS = {
    # AI-TRACE-EXEMPT:START
    "① 溯源/拍板": ["用户决策", "用户明确", "用户指定", "拍板", "对齐参考项目", "根据用户要求", "经确认", "按指示"],
    "② 历史演进": ["旧实现", "原先", "原来的", "已删除", "已废弃", "已下线", "已移除", "已迁移", "已过时", "废止", "BREAKING", "变化：删除"],
    "④ 元话语（确定性）": ["见上文", "如前所述", "如上所述", "综上所述", "值得注意的是", "需要指出的是", "总而言之", "以下是", "本节介绍", "本文将"],
    "⑤ 对话腔": ["好的", "明白了", "为您", "帮您", "已按要求", "抱歉"],
    "⑥ 含糊与修饰": ["应该可以", "大概", "没准", "试试看", "待确认再定", "强大", "完美", "优雅地", "极致", "非常"],
    "⑦ 残缺标点": ["（）", "（，", "（。", "）,）", "> ****"],
    # AI-TRACE-EXEMPT:END
}

REVIEW_WORDS = {
    # AI-TRACE-EXEMPT:START
    # 高误报词：在"讨论规范/术语"语境中是正常用词，只提示、不判失败。
    # 典型误报：命令参考、参考实现、详见某规范、按规范执行、我来负责。
    "② 历史演进（边界词）": ["不再", "取代"],
    "④ 引用（语境相关）": ["详见", "参见", "参考", "按规范"],
    "⑤ 对话腔（语境相关）": ["我来"],
    # AI-TRACE-EXEMPT:END
}

# 白名单：命中词作为这些复合词的一部分时视为正常术语，跳过。
WHITELIST = [
    # AI-TRACE-EXEMPT:START
    "命令参考", "参考实现", "参考文档", "参考文献", "参考链接", "参考项目",
    "详见某链接", "按规范产出", "按规范执行",
    # AI-TRACE-EXEMPT:END
]

DATE_PATTERNS = [
    # AI-TRACE-EXEMPT:START
    re.compile(r"(实测|压测|测试|事故)\s*20\d{2}[-年./ ]\d{0,2}"),
    re.compile(r"自\s*20\d{2}[-年./ ]\d{1,2}\s*起"),
    re.compile(r"生产事故\s*[·:：]?\s*20\d{2}"),
    # AI-TRACE-EXEMPT:END
]

def is_text_file(path):
    """按内容判定文本，不依赖后缀：含 NUL 字节或无法按 UTF-8 解码即视为二进制。"""
    try:
        with path.open("rb") as f:
            chunk = f.read(8192)
    except OSError:
        return False
    if b"\x00" in chunk:
        return False
    try:
        # 增量解码(final=False)容忍采样末尾被截断的多字节字符；
        # 只有确属非 UTF-8 的字节序列才判为二进制。
        codecs.getincrementaldecoder("utf-8")("strict").decode(chunk, final=False)
    except UnicodeDecodeError:
        return False
    return True


SKIP_DIRS = {
    ".git", ".svn", ".hg", "node_modules", "venv", ".venv", "__pycache__",
    "site-packages", "dist", "build", "coverage", ".idea", ".vscode",
    ".pytest_cache", ".mypy_cache", ".tox",
}
MAX_BYTES = 10 * 1024 * 1024


def exempt_kind(line):
    """整行恰为豁免标记时返回 start/end，否则 None。
    允许裸标记与 <!-- -->、#、// 注释包裹，标记必须独占该行；
    仅在文字中提到标记字面串不算，避免误开豁免吞掉后续命中。"""
    s = line.strip()
    if s.startswith("<!--") and s.endswith("-->"):
        s = s[4:-3].strip()
    elif s.startswith("#"):
        s = s[1:].strip()
    elif s.startswith("//"):
        s = s[2:].strip()
    if s == EXEMPT_START:
        return "start"
    if s == EXEMPT_END:
        return "end"
    return None


def scan_text(lines, block_words, review_words, date_patterns, whitelist):
    exempt = False
    out = []
    for no, line in enumerate(lines, 1):
        kind = exempt_kind(line)
        if kind == "start":
            exempt = True
            continue
        if kind == "end":
            exempt = False
            continue
        if exempt:
            continue
        # 白名单只对 REVIEW 生效：移除复合词，避免其中的语境词被误报。
        # BLOCK 用原始行检测——白名单词可能是某个 BLOCK 词的子串，
        # 若对遮蔽行检测 BLOCK，此类痕迹会被吃掉造成漏报。
        masked = line
        for w in whitelist:
            masked = masked.replace(w, "")
        for cat, words in block_words.items():
            for w in words:
                if w in line:
                    out.append(("BLOCK", cat, w, no, line.strip()[:100]))
        for cat, words in review_words.items():
            for w in words:
                if w in masked:
                    out.append(("REVIEW", cat, w, no, line.strip()[:100]))
        for pat in date_patterns:
            m = pat.search(masked)
            if m:
                out.append(("REVIEW", "③ 证据日期锚定", m.group(0), no, line.strip()[:100]))
    return out


def main():
    ap = argparse.ArgumentParser(description="零 AI 痕迹终验")
    ap.add_argument("target", nargs="?", help="待扫描的目录或单个文件")
    ap.add_argument("--review", action="store_true", help="仅列出需人工复核项")
    args = ap.parse_args()

    if not args.target:
        ap.print_help()
        return 2
    target = pathlib.Path(args.target)
    skipped_large = 0
    if target.is_file():
        files = [target] if is_text_file(target) else []
    elif target.is_dir():
        candidates = [
            p for p in target.rglob("*")
            if p.is_file()
            and is_text_file(p)
            and not set(p.relative_to(target).parts) & SKIP_DIRS
        ]
        files = [p for p in candidates if p.stat().st_size <= MAX_BYTES]
        skipped_large = len(candidates) - len(files)
    else:
        print("路径不存在: %s" % target, file=sys.stderr)
        return 2

    hits = []
    for p in sorted(files):
        try:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as e:
            print("跳过 %s: %s" % (p, e), file=sys.stderr)
            continue
        for h in scan_text(lines, BLOCK_WORDS, REVIEW_WORDS, DATE_PATTERNS, WHITELIST):
            hits.append((str(p),) + h)

    blocks = [h for h in hits if h[1] == "BLOCK"]
    reviews = [h for h in hits if h[1] == "REVIEW"]

    print("=== 零 AI 痕迹终验 ===")
    print("扫描文件: %d 个" % len(files))
    if skipped_large:
        print("提示：%d 个文本文件超过 %d 字节上限被跳过（单文件直传仍会检查）"
              % (skipped_large, MAX_BYTES))
    for label, group in (("BLOCK 确定痕迹", blocks), ("REVIEW 需人工复核", reviews)):
        if args.review and label.startswith("BLOCK"):
            continue
        print("\n[%s] %d 处" % (label, len(group)))
        for path, _, cat, word, no, snippet in group:
            print("  %s:%d [%s] %s" % (path, no, word, snippet))

    print("\n=== 结果 ===")
    print("BLOCK %d / REVIEW %d" % (len(blocks), len(reviews)))
    print("归零标准：BLOCK 零命中；REVIEW 逐条复核后归零")
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main())
```

运行：

```bash
python3 scripts/zero_ai_trace_check.py <目录>          # 全量报告
python3 scripts/zero_ai_trace_check.py <目录> --review # 仅看需人工复核项
```

**归零标准**：BLOCK 零命中（硬性）；REVIEW 逐条人工复核——确为痕迹的改写或外迁，确为当前状态描述（如"命令参考""按规范执行"）的无需处理，仍属误报的可在命中行加 `AI-TRACE-EXEMPT` 标记。REVIEW 不强制归零，但每条都要看过。

<!-- AI-TRACE-EXEMPT:START -->

**已知跨界假阳性**：双字禁词可能命中正常词的相邻两字，如「提取代理」含「取代」；检测禁词的代码行自身会命中禁词。这两类属 REVIEW，按语义复核后加行级豁免，不从词表删除禁词。

<!-- AI-TRACE-EXEMPT:END -->

## 7. 自洽声明

本文自身列出全部禁词，却不违反自身——靠五处显式豁免：

| 豁免区 | 内容 | 理由 |
|:---|:---|:---|
| 第 1 节载体识别对照 | ✗ 命中例中的禁词 | 反例本体，用于演示同一串在不同载体的两种动作 |
| 第 2 节判定标准表与两级判定说明 | 七类禁词字面串、语境词举例 | 词表与判定规则本体，属"关于规范的内容" |
| 第 3 节写法对照 | ✗ 示例中的禁词 | 反例本体，用于教学 |
| 第 5 节边界判定表 | 误伤示例中的边界词 | 判定示例本体 |
| 第 6 节脚本词表、白名单与假阳性说明 | 禁词常量与误报举例 | 检测逻辑本体 |

豁免机制形如 `AI-TRACE-EXEMPT:START` / `AI-TRACE-EXEMPT:END` 成对标记，标记之间的行不参与检测。它显式、可审计、有边界——只授予"讨论规范本身"的文本，不授予普通项目产出。正文（判断标准、原则、边界、流程说明）全程参与检测，确保这些地方真的干净。

本文档自身已通过终验：对它运行脚本，输出 `BLOCK 0 / REVIEW 0`。
