# Plaincraft · 素文

[English](README.en.md) · 简体中文

**让文字清楚、可信、有声音。**

当前状态：**0.4.0（Carbon 终审通过）**。面向中文、英文及中英混合写作与编辑的开源 Agent Skill，涵盖文章、工作报告、商务邮件、产品文案、技术文档与翻译交付。不绑定特定模型或专用服务，也不是聊天人设。

0.4.0 在 0.3.0 基础上补强日常写作规则（受众适配、比较基准、仅审稿引用、请求冲突与字数取舍），扩展中英文 `audit.py` 边界，在 `blind_eval.py` 中新增公共通过子集与多评委一致性统计，并冻结了新的 12 题多段/审稿/双语候选集。该候选集已完成 `baseline` / `0.3.0` / `0.4.0` 三组模型对照评测与单模型盲评（见 [v04-report.md](evals/results/v04-report.md)），题集由候选版开发者编写且尚未经独立人工盲评；虽已通过 [Carbon 发版复核](research/carbon-v04-final.md)，但不对写作效果作无实证的领先声明。

## 交付内容

| 路径 | 内容与用途 |
| --- | --- |
| [skills/plaincraft/SKILL.md](skills/plaincraft/SKILL.md) | 核心技能：6 种编辑模式、事实与口径保真、结构与清晰度、冲突/篇幅取舍、终审流程 |
| [skills/plaincraft/references/](skills/plaincraft/references/) | [editorial-contract.md](skills/plaincraft/references/editorial-contract.md)（长文/重要稿件契约）、[genres.md](skills/plaincraft/references/genres.md)（8 类文体策略与声音校准）、[examples.md](skills/plaincraft/references/examples.md)（中英文及双语合成示例） |
| [skills/plaincraft/scripts/audit.py](skills/plaincraft/scripts/audit.py) | 零依赖 Python 3 只读差异提示脚本：比对数字/单位（含百分点与紧凑区间）/币种/ISO 日期/运算符、URL、引语、代码块及中英文套话信号 |
| [evals/](evals/) | [blind_eval.py](evals/blind_eval.py)（盲评准备与防覆盖保护、公共通过子集汇总、评委一致性）、4 组用例与 3 份冻结 `.sha256` 清单、0.2.0 试验与 0.4.0-rc 对照评测原始记录及报告（[v04-report.md](evals/results/v04-report.md)） |
| [tests/](tests/) | 56 项本地脚本单元测试（`test_audit.py` 39 项、`test_blind_eval.py` 17 项，独立本地验证 56/56 通过） |
| [research/](research/) | [competitive-review.md](research/competitive-review.md)（同类开源项目调研，进行中）、[review-v0.3.0.md](research/review-v0.3.0.md)、[review-v0.4.0.md](research/review-v0.4.0.md)、[carbon-v04-review.md](research/carbon-v04-review.md) |

## 适用与不适用场景

**适用场景**
- 中文、英文及中英混合交付文本：邮件、汇报、商业分析、技术说明/故障复盘、产品文案、评论随笔、制度说明与翻译。
- 按需选择最小有效干预的 6 种模式：校对（Proofread）、轻编辑（Copyedit）、深编辑（Substantive edit）、仅审稿（Review，引用原文按重要性指错而不擅自整篇重写）、基于资料起草（Draft，缺事实标 `[待核：...]` / `[TBD: ...]`）、翻译（Translate）。
- 需要严格保护实体与数值绑定、单位与比较基准（如百分点与相对增幅）、引语、代码、链接、承诺状态及不确定性的编辑任务。

**不适用场景**
- 规避 AI 作者检测器或追求检测分数。
- 伪造作者身份、模仿第三方个人声音，或虚构个人经历、数据与实测结论。
- 调整普通聊天对话人设（仅用于写作交付物）。
- 替代自动化事实核查、外部资料检索或法务合规审批（`audit.py` 仅做表层文本差异提示）。
- 需要端到端联网调研、多阶段自动排版分发的内容流水线，或类型小说创作、UI 视觉品味指南。
- 将凭据、私钥或未经授权的私人/敏感文本提交至外部评测流程。

## 安装

下载或克隆仓库，将整个 [skills/plaincraft](skills/plaincraft) 目录复制到支持 Agent Skills 的客户端技能目录，保留内部目录结构。例如 Codex 用户可放入项目 `.agents/skills/plaincraft` 目录，或使用客户端自带技能安装功能：

```sh
git clone https://github.com/kirrrto/plaincraft.git
mkdir -p .agents/skills
cp -R plaincraft/skills/plaincraft .agents/skills/
```

以上命令在目标项目根目录执行；Windows 可直接用文件管理器复制。若客户端不支持 Agent Skills，可将 [SKILL.md](skills/plaincraft/SKILL.md) 及所需 `references/` 文件直接作为编辑上下文。可选审计与盲评脚本仅需 Python 3 标准库，无第三方依赖。

## 用法与输入输出示例

常见调用方式：
- 使用 plaincraft 轻编辑这封邮件，保留所有行动期限、条件和承诺状态。
- 使用 plaincraft 深度编辑这篇市场报告，保留全部数据、口径差异和不确定性，改善段落推进。
- 使用 plaincraft 仅审稿这份产品文案，指出未经实测的主张；不要整篇改写或编造数据。

以下为用于说明规则行为的**合成示例**（非模型评测结果）：

**示例 1：轻编辑（保留测试条件与未测边界）**
- 输入：`轻编辑，不新增未经证实的主张。原文：样机在 25℃、中档下运行 45 分钟，尚未验证低温续航。`
- 素文风格输出：`样机在 25℃、中档下运行 45 分钟。低温续航仍待测试。`
- 应避免的过度改写：`续航长达 45 分钟，适合任何天气。`

**示例 2：仅审稿（引用原文指出风险，不擅自重写全文）**
- 输入：`仅审稿，指出未经证实的主张，不要整篇改写。原文：新固件把蓝牙配对耗时从 4 秒降到 2 秒，带来行业领先的稳定连接，彻底告别断连。`
- 素文风格输出：
  1. `[高]`“行业领先”缺少竞品对比数据与测试条件；若无第三方或可复现对比，应删除。
  2. `[高]`“彻底告别断连”属于绝对化保证，缺少长期稳定性测试依据，建议改为可验证指标或删去。
  3. `[中]`“从 4 秒降到 2 秒”若有测试样本与设备型号，建议注明口径；无样本则标 `[待核]`。

更多中英文及双语示例见 [references/examples.md](skills/plaincraft/references/examples.md)；0.2.0 试验中的真实模型输出见 [neon-r2-20261209.jsonl](evals/results/neon-r2-20261209.jsonl)。

## 同类方案定位与现实取舍

下表基于 [research/competitive-review.md](research/competitive-review.md) 中**已核查的公开快照**概括设计差异，不构成效果排名：

| 同类方向 | 已核查代表项目（快照状态） | 观察到的重点 | 与素文的定位差异 |
| --- | --- | --- | --- |
| 表达清单与简洁去套话 | [humanizer](https://github.com/blader/humanizer)、[Humanizer-zh](https://github.com/ai-zixun/humanizer-zh)、[stop-slop](https://github.com/hardikpandya/stop-slop)（初审 `SKILL.md`；后两者进入 0.2.0 核心提示词试验） | 模式分类、改写前后对照或极简直白表达 | 素文将事实/口径/承诺约束、6 种模式边界及请求冲突处理置于风格清单之前，允许保留已写好的句子 |
| 语义约束与修辞结构 | [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei)（核查 `SKILL.md` `2ae34cb2`）、[anti-slop-writing](https://github.com/adewale/anti-slop-writing)（核查 `SKILL.md` `7bd4d9cb`） | 显式范围/主张/引语绑定；或段落关系与修辞区分（`qu-ai-wei` 默认解释对短文本可能增加开销） | 素文借鉴语义义务与段落逻辑原则，在单份精简技能内覆盖中英双语、默认只交成稿，并配套本地差异与盲评脚本 |
| 多阶段长文与垂直场景 | [writing-agent](https://github.com/dongbeixiaohuo/writing-agent)（核查 `workflow-producer`）、[humanize-mba-text-skill](https://github.com/stephenlzc/humanize-mba-text-skill)（已定位 README） | 调研/起草/审稿/核查多阶段长文流水线；或学术逐句定位评审 | 素文保持单轮轻量交互，适合日常编辑与审稿，不替代重型多阶段长文生产流水线 |
| 相邻/非直接可比类别 | 个人风格档案（同名歧义 `writing-style-skill`：`lout33` / `jzOcb` / `lovstudio`）、人设生成（[nuwa-skill](https://github.com/alchaincyf/nuwa-skill)）、UI 品味（[taste-skill](https://github.com/Leonxlnx/taste-skill)）、检测/规避工具（`De-AI-Prompt-Enhancer`、`aigc_text_detector`、`openai-detector`） | 作者授权风格画像、人物心智模型、视觉设计或检测器对抗 | 目标不同；素文不模仿第三方身份，也不将检测器绕过作为质量指标 |

**调研覆盖说明（诚实披露缺口）：** [competitive-review.md](research/competitive-review.md) 收录的 4 份清单共 40 条原始条目存在重复与重名，源码核查尚未完成。[stop-slop-zh](https://github.com/y10reo/stop-slop-zh) 与 [shuorenhua](https://github.com/MrGeDiao/shuorenhua) 在源连接器读取 `SKILL.md` 时返回 404（仅保留未完成记录）；[agent-style](https://github.com/yzhao062/agent-style)、[AIWriteX](https://github.com/iniwap/AIWriteX)、[oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) 及若干未消歧名称仍待完整审阅；目前尚无覆盖多项目的独立人工盲评结论。

**现实取舍**
- **上下文开销 vs. 裸模型基线：** 注入技能与参考文件会增加输入 token（0.2.0 Neon 试验中素文输入 7,492 tokens，裸模型基线 6,260 tokens）；对简单单句润色，强基础模型本身已是高基线。
- **克制保真 vs. 大幅润色：** 严守条件、不确定性与作者节奏可能使改稿偏保守，若把握不当还可能引入多余免责说明或冗余提示（0.2.0 试验 H04/H08 曾暴露该问题；0.4.0-rc 评测的 `V04-06` 与 `V04-09` 仍出现少量额外建议或未请求的 `[TBD]` 行，见 [v04-report.md](evals/results/v04-report.md)）。
- **轻量单轮 vs. 多阶段流水线：** 相比 `writing-agent` 等多阶段流程启动成本低，但不包含联网调研、外部事实核验或自动分发能力。
- **本地脚本边界：** `audit.py` 速度快、零依赖且只读，但只看表层 token；相同数字集合无法识别对象互换（如 `A=10, B=20` 误改为 `A=20, B=10`）、否定反转、意译夸大或非 ISO 日期。

## 已验证能力与未验证目标

| 类别 | 当前状态 |
| --- | --- |
| **已本地验证** | 1. 独立本地验证通过全部 **56/56** 项自动化脚本单元测试（`test_audit.py` 39 项、`test_blind_eval.py` 17 项）。<br>2. 全部 **3 份冻结数据集 SHA-256 清单**（`evals/heldout-candidates.sha256`、`evals/review-v03-candidates.sha256`、`evals/review-v04-candidates.sha256` [`508ac7d6...`]）均校验通过，原始冻结数据与评测记录保持原样。<br>3. 已在冻结的 `evals/review-v04-candidates.jsonl` 完成 `baseline` / `0.3.0` / `0.4.0` 三组对照评测：官方 Gemini CLI `0.72.0`（`gemini-4-neon`）每组两次 6 题调用生成全部 **36 条输出**（`0.3.0` 与 `0.4.0` 均加载完整技能与 `references/`，`baseline` 无技能上下文，`evals/results/v04-neon-outputs.jsonl`），由独立盲评模型 `gemini-4-carbon` 完成 3×12 共 **36 条评分**（`evals/results/v04-carbon-ratings.jsonl`、`v04-blind-key.jsonl`、`v04-summary.json`、[v04-report.md](evals/results/v04-report.md)）。三组事实通过率均为 `12/12`；四维等权均值 `0.4.0`（`4.7917`）较 `baseline`（`4.6875`）与 `0.3.0`（`4.6875`）各高 `+0.104`，逐题胜/平/负为对 `baseline` **7/2/3**、对 `0.3.0` **5/5/2**；剔除存在计字歧义的 `V04-08` 后均值为 `baseline` `4.7727`、`0.3.0` `4.7955`、`0.4.0` `4.8636`。<br>4. 0.2.0 试验全部 **48 条输出**（`evals/results/neon-r2-20261209.jsonl`）已归档并验证可用 `evals/blind_eval.py prepare` 重盲化。 |
| **尚未验证（目标与缺口）** | 1. **评测边界：** 0.4.0 已通过 [Carbon 发版复核](research/carbon-v04-final.md)；当前小样本结果仅为方向性证据，不构成写作效果领先声明。<br>2. **自建题集与单模型盲评限制（非独立未接触人工测试）：** `review-v04-candidates.jsonl` 由 Neon 候选版开发者编写，且 36 条评分仅来自单一模型评委（`gemini-4-carbon`），缺乏多位独立人工盲评及评委一致性（`agreement`）实测；`V04-08` 存在汉字/总字符歧义，且 `baseline` 与 `0.3.0` 在 `V04-08` 的完全相同文本上出现 `restraint` 4 分 vs 3 分的单评委波动；`0.4.0` 在 `V04-03`、`V04-05`、`V04-06`、`V04-09` 上亦存在明确弱项（见 [v04-report.md](evals/results/v04-report.md)）。<br>3. **评测后两处微小改动未重跑：** 36 条输出生成后，仅对 `SKILL.md` frontmatter（补齐 `translate`/`翻译`）与 `references/examples.md` 一处示例比较（保留 `在 120ms 以下`）作了非结构性修改，未重跑基准。<br>4. **待覆盖数据集、外部竞品与多模型：** `review-v03-candidates.jsonl`（12 题冻结）尚无模型评测结果；`review-v04-candidates.jsonl` 未跑外部同类技能对比；目前仅在单一生成模型家族运行，跨模型验证与完整竞品源码核查仍在进行中。 |

## 本地检查与评测

```sh
python3 -m unittest discover -s tests -v
shasum -a 256 -c evals/heldout-candidates.sha256 evals/review-v03-candidates.sha256 evals/review-v04-candidates.sha256
python3 skills/plaincraft/scripts/audit.py original.md revised.md
```

准备匿名盲评与统计评分（标准库运行，详见 [evals/README.md](evals/README.md) 中的分模式 `facts_pass` 评分细则、对称参考文件加载要求与 `V04-08` 计字口径说明）：

```sh
python3 evals/blind_eval.py prepare evals/heldout-candidates.jsonl evals/results/neon-r2-20261209.jsonl /tmp/blind.jsonl /tmp/key.jsonl
python3 evals/blind_eval.py report evals/results/v04-blind-key.jsonl evals/results/v04-carbon-ratings.jsonl
python3 evals/blind_eval.py agreement /tmp/key.jsonl ratings.jsonl
```

`audit.py` 仅提示文本变化与可疑表达，不是事实验证器，也不是 AI 作者检测器；相同的数字集合不代表数据与对象对应正确。`blind_eval.py report` 同时输出事实通过率、失败题号、全量均值与公共事实通过子集均值（`mean_dimensions_common_fact_pass`），避免因各系统失败题目不同造成筛选偏差。评测生成后，技能文本仅作了 2 处非结构性补正（在 `SKILL.md` frontmatter 补齐 `translate`/`翻译` 触发词，以及在 `examples.md` 一处示例比较中保留“在 120ms 以下”避免收紧比较边界），核心写作指令未改动。评测与审校记录见 [0.4.0-rc 评测报告](evals/results/v04-report.md)、[0.4.0-rc 汇总数据](evals/results/v04-summary.json)、[0.2.0 试验报告](evals/results/neon-r2-review.md)、[0.2.0 原始输出](evals/results/neon-r2-20261209.jsonl)、[0.4.0 审校报告](research/review-v0.4.0.md) 及 [0.4.0 候选版审计报告](research/carbon-v04-review.md)。

## 贡献与许可证

欢迎在 Issues 提交脱敏的改写失败案例、预期行为与实际输出。请勿提交凭据或未经授权的私人文本。本项目不用于规避 AI 检测、伪造作者身份或虚构经历。

致谢：对 [Humanizer](https://github.com/blader/humanizer)、[Humanizer-zh](https://github.com/ai-zixun/humanizer-zh)、[Stop Slop](https://github.com/hardikpandya/stop-slop) 等公开项目的调研（见 [research/competitive-review.md](research/competitive-review.md)）启发了设计边界；素文的技能文本、示例与代码均为独立编写。

[MIT License](LICENSE) · [更新记录](CHANGELOG.md)
