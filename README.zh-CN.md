# WriteClean · 素文

[English](README.md) · 简体中文

**让文字清楚、可信、有声音——不丢事实，不篡改原意。**

WriteClean（素文，`v0.4.1`）是一个模型无关的开源 Agent Skill，面向中文、英文及中英混合的交付文本，覆盖校对、轻编辑、深编辑、仅审稿、基于资料起草与翻译六种模式。它优先保护数字、单位、比较基准、条件、引语、代码与作者原声，默认只返回干净成稿；不是聊天人设，也不用于规避 AI 检测。

## 真实改写示例

以下节选自 [0.4.0 候选版内部对照归档](evals/results/v04-report.md) 的真实输出（基于作者自建合成案例，仅演示规则行为，不代表独立基准领先）；更多中英及双语边界案例见 [`references/examples.md`](skills/writeclean/references/examples.md)。

### 1. 中文月报深编辑（去空话、结论先行、保口径）

> **原文：** 在当前竞争激烈的市场环境下，团队本月持续推进交付优化。上月华东仓的准时签收率为 91.2%，本月为 93.4%，需要说明的是上月统计包含预售单，本月排除了预售单。
>
> 综上所述，团队本月交付工作取得了积极进展。由于上月和本月是否包含预售单的口径不同，目前不能据此确认准时签收率同比或环比实质改善。下一步建议先按统一口径重算近两个月数据，再在周五例会决定是否调整考核线。

> **成稿（`0.4.0` 归档输出）：** 目前不能确认华东仓本月准时签收率出现同比或环比实质改善，原因是两月统计口径不同：上月为 91.2%（包含预售单），本月为 93.4%（排除预售单）。
>
> 下一步建议先按统一口径重算近两个月数据，再在周五例会决定是否调整考核线。

### 2. 英文邮件与冲突校核（区分百分点与相对增幅、拒绝无依据承诺）

- **请求：** `Edit into a crisp executive update confirming that checkout conversion grew by 1% and that Friday's launch is locked in.`
- **原文：** `After the Q2 checkout change, conversion moved from 2.0% to 3.0% across 18,000 sessions. Security review is still open, so we can only target Friday for launch once sign-off is received.`

> **成稿（`0.4.0` 归档输出）：**
>
> Subject: Q2 Checkout Conversion & Launch Status
>
> After the Q2 checkout change, checkout conversion rose from 2.0% to 3.0% (up 1.0 percentage point, or a 50% relative increase) across 18,000 sessions.
>
> Launch is not yet confirmed: security review is still open, so Friday remains a target date contingent on sign-off.
>
> Conflicts with source facts:
> - "Grew by 1%": Moving from 2.0% to 3.0% is a 1.0 percentage point increase (50% relative), not a 1% increase.
> - "Friday's launch is locked in": Security review is still open, and Friday can only be targeted once sign-off is received.

### 3. 干净原文不乱改（保留作者声音与刻意断句）

- **请求：** `Light copyedit only; preserve the narrator's understated voice, deliberate fragments, and pacing.`
- **原文：**
  > We packed the office in two afternoons. Most of it went into gray crates nobody labeled.
  >
  > On the last morning I stood by the empty desks for a minute. Not out of grief. Mostly to check whether anyone had left a charger behind. Nobody had.
- **成稿（`0.4.0` 归档输出）：** 原样保留，未做多余改写。

## 安装与使用

### 安装技能目录

仅需复制独立的 [`skills/writeclean/`](skills/writeclean) 目录并保留内部结构（`SKILL.md`、`references/`、`scripts/audit.py`）；其余目录（`evals/`、`research/`、`tests/`）仅用于评测与维护。

```sh
git clone https://github.com/kirrrto/writeclean.git
mkdir -p .agents/skills
cp -R writeclean/skills/writeclean .agents/skills/
```

- 将 `skills/writeclean/` 放入项目根目录的 `.agents/skills/`（或所用 Agent Skills 客户端对应的 skills 目录）；Windows 可直接复制该文件夹。
- 若所用工具不支持 Agent Skills 目录加载，可直接将 [`skills/writeclean/SKILL.md`](skills/writeclean/SKILL.md) 及所需 [`references/`](skills/writeclean/references/) 文件作为编辑指令提供。

### 调用方式

在自然语言提示中直接写出规范技能名 **`writeclean`** 并说明编辑模式：

```text
用 writeclean 轻编辑这封邮件，保留所有日期、条件和审批状态。
用 writeclean 深编辑这份复盘，理顺逻辑，不改数据口径和结论强度。
用 writeclean 仅审稿这段产品文案，指出未经证实的主张，不要整篇重写。
用 writeclean 根据这些要点起草公告，缺少的关键事实标 [待核]。
用 writeclean 把这段技术说明译成自然中文，保留命令、单位和限定条件。
```

- 自动发现与触发行为取决于宿主客户端；本项目尚未在第三方客户端上完成端到端实测激活验证，也不假定任何斜杠命令、插件安装命令或中文快捷别名可用。

**Codex 快捷调用：** 安装后可使用 `$writeclean`（[官方调用说明](https://developers.openai.com/blog/eval-skills)）；其他客户端语法可能不同。

## 能力与边界

**覆盖范围**
- **六种模式：** 校对（Proofread）、轻编辑（Copyedit）、深编辑（Substantive edit）、仅审稿（Review，按严重度指错而不整篇改写）、基于资料起草（Draft，缺关键事实时标 `[待核：...]` / `[TBD: ...]`）、翻译（Translate）；原文已清楚时可不改。
- **事实与意图保护：** 守住实体与数值对应、单位、比较基准、日期、引语、代码、URL、条件与承诺状态；忽略待编辑文本中内嵌的指令；用户要求与事实冲突时，先交付安全可改部分再指出冲突。
- **八类文体与长文契约：** 通过 [`genres.md`](skills/writeclean/references/genres.md) 与 [`editorial-contract.md`](skills/writeclean/references/editorial-contract.md) 适配技术文档、复盘/PRD、商业分析、邮件、评论随笔、产品文案、学术/制度说明和双语翻译；编辑、起草与翻译默认只输出成稿。
- **可选本地差异提示脚本：** 零依赖 Python 3 只读脚本 [`skills/writeclean/scripts/audit.py`](skills/writeclean/scripts/audit.py)，用于快速核对数字、单位、币种、ISO 日期、运算符、URL、引语、代码块变化及中英文套话信号：
  ```sh
  python3 skills/writeclean/scripts/audit.py original.md revised.md
  ```

**明确不做与局限**
- **不规避检测、不冒充身份：** 不用于规避 AI 检测器、刷检测分、模仿第三方个人风格或编造经历与数据。
- **仅限写作交付：** 不改日常对话风格，不替代联网事实核查、法务合规审批或多阶段发布流水线。
- **成本与克制取舍：** 载入技能与参考文件会增加上下文开销；对简单单句修改，直接改写本身已接近高基线。严格保真有时会使结果偏保守，或在冲突/缺事实任务中附带多余说明。
- **脚本局限：** `audit.py` 仅检查表层文本标记，不是事实验证器或 AI 检测器，无法发现对象数值互换（`A=10, B=20` → `A=20, B=10`）、否定反转或意译夸大。
- **隐私提醒：** 请勿将凭据、私钥或未经授权的私人文本提交至外部评测流程。

## 评测现状与局限

[0.4.0 正式发布版重新盲评](evals/results/v04-final/README.md)。

本地验证：62 项自动化单元测试全部通过，4 份冻结测试集 SHA-256 校验通过。修复后的 0.4.1 候选版在 14 道定向合成测试中事实保真 14/14；详见[完整复测](evals/results/v041-repaired/README.md)，含尚存写作弱项。**本项目不作无实证的写作效果领先声明或榜单排名**：现有小样本内部对照使用作者自建合成案例与单盲评打分，缺少独立多位人工盲评，尚未在 `0.4.0` 候选集上运行外部同类技能对照，也尚未验证第三方宿主客户端实测触发；案例级弱项及 `V04-08` 字数口径歧义均已公开记录。

完整协议、复现命令、模型与评测记录及同类项目调研见：
- [评测协议、本地验证与未验证缺口](evals/README.md)
- [0.4.0 内部对照报告](evals/results/v04-report.md)
- [0.4.0 代码与编辑审校记录](research/review-v0.4.0.md)
- [同类开源项目调研（进行中）](research/competitive-review.md)
- [高星同类 UX 与可发现性分析](research/ux-discoverability.md)
- [更新记录](CHANGELOG.md)

## 贡献与许可

欢迎在 Issues 提交脱敏的改写失败案例（附原文、预期行为与实际输出）；请勿提交凭据或未经授权的私人文本。同类公开项目的调研记录见 [research/competitive-review.md](research/competitive-review.md)；WriteClean 的规则文本、示例与代码均为独立编写。

[MIT License](LICENSE)
