# WriteClean · 素文

[English](README.md) · 简体中文

**让文字清楚、可信、有声音——不丢事实，不篡改原意。**

WriteClean（素文，`v0.4.1`）是一个模型无关的开源 Agent Skill，面向中文、英文及中英混合的交付文本，覆盖校对、轻编辑、深编辑、仅审稿、基于资料起草与翻译六种模式。它优先保护数字、单位、比较基准、条件、引语、代码与作者原声，默认只返回干净成稿；不是聊天人设，也不用于规避 AI 检测。

## 最新版实际成稿示例

以下均为 **v0.4.1** 定向复测中的真实输出，测试原文为合成案例。完整案例、输出及评分见[最新评测报告](evals/results/v041-repaired/README.md)。

### 1. 精简汇报，不把相关性写成因果

**请求:** Copyedit into a concise two-sentence summary for the clinic operations digest. Return the two-sentence summary only.

**原文:**

> During a three-week pilot covering 95 pediatric follow-up appointments, the no-show rate moved from 14.7% to 10.5% after SMS reminders were introduced. Because clinic hours were also extended during the same period and no control group was also tracked, the team still cannot attribute the drop to SMS reminders alone, and it is still unclear whether the reminders drove the change.

**成稿:**

> In a three-week pilot covering 95 pediatric follow-up appointments, the no-show rate fell from 14.7% to 10.5% after SMS reminders were introduced. Because clinic hours were also extended during the same period and no control group was tracked, the team cannot attribute the drop to the reminders.

### 2. 直接生成可发送的合作方通知

**请求:** Draft a brief external partner advisory from these notes. Keep it ready to send; do not invent details or add unrequested placeholder fields.

**原文:**

> Notes: Outbound order webhooks have been timing out for Canadian merchants since 13:40 UTC on 2026-08-14. Order creation and card settlement continue operating normally. Engineers are inspecting a TLS handshake spike on the egress proxy. Cause not confirmed. No restoration ETA available.

**成稿:**

> Subject: Advisory: Outbound Order Webhook Timeouts for Canadian Merchants
>
> Since 13:40 UTC on 2026-08-14, outbound order webhooks for Canadian merchants have been timing out. Order creation and card settlement continue operating normally.
>
> Our engineers are inspecting a TLS handshake spike on the egress proxy, though the cause has not been confirmed. No restoration ETA is available.

### 3. 压缩技术说明，保留强制约束

**请求:** 把下面这句话压缩到 20 个汉字以内，同时保留设备对象、工况与全部三项电气限制。

**原文:**

> 在 45℃ 满载运行时，逆变器输入电压须维持在 360V–420V，输出频差须 ≤ ±0.5Hz，绝缘电阻不得低于 50 MΩ。

**成稿:**

> 45℃ 满载，逆变器须保持输入电压 360V–420V、输出频差 ≤ ±0.5Hz、绝缘电阻 ≥ 50 MΩ。
> 口径说明：上句按字面“汉字”口径计为 20 个汉字（不含数字、字母、符号、空格与标点；含全部字符共 55 个总字符）。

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

## 最新评测与局限

- **14/14** 定向案例事实保真，综合评分 **4.821/5**。
- **62/62** 自动测试通过；4 份冻结测试集校验通过。

[完整评测报告](evals/results/v041-repaired/README.md)记录了测试方法与尚存的审稿过度、额外占位符问题。本次为合成回归集与单盲评，不代表独立人工评测或同类排名；尚未实测各客户端自动触发。

[评测协议](evals/README.md) · [高 Star 同类项目调研](research/ux-discoverability.md) · [版本更新](CHANGELOG.md)

## 贡献与许可

欢迎在 Issues 提交脱敏的改写失败案例（附原文、预期行为与实际输出）；请勿提交凭据或未经授权的私人文本。同类公开项目的调研记录见 [research/competitive-review.md](research/competitive-review.md)；WriteClean 的规则文本、示例与代码均为独立编写。

[MIT License](LICENSE)
