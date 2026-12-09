# Plaincraft · 素文

[English](README.en.md) · 简体中文

**让文字清楚、可信、有声音。**

当前版本：0.3.0。完善事实对应与编辑范围约束，增强本地审计与评测完整性。

素文是面向写作与文本编辑的开源 Agent Skill，适合中文、英文及中英混合的文章、工作报告、商务邮件、产品文案和技术说明。它不是聊天人设，也不依赖某个模型或专用服务。

## 为什么做素文

机械表达只是表象。更严重的问题是润色时改错数据、承诺、因果或作者立场。素文把这些不可变约束放在自然度之前，并允许保留已经写好的句子。

| 能力 | 做法 |
| --- | --- |
| 事实保真 | 保护数字、单位、时间、引用、代码、范围、否定、因果及承诺状态 |
| 有限修改 | 区分轻编辑、深编辑、审稿和起草；该保留就保留 |
| 文体适配 | 根据受众和交付场景调整结构、节奏、专业程度 |
| 终审 | 检查原文与成稿，提供可选的本地差异提示脚本 |
| 可复核 | 公布真实模型对照输出及评测局限，不以检测器分数衡量写作水平 |

## 安装

下载或克隆仓库，把 [skills/plaincraft](skills/plaincraft) 整个文件夹复制到支持 Agent Skills 的客户端技能目录，保留其内部目录结构。例如，Codex 用户可以将其放到项目的 `.agents/skills/plaincraft` 目录，或使用客户端的技能安装功能。

```sh
git clone https://github.com/kirrrto/plaincraft.git
mkdir -p .agents/skills
cp -R plaincraft/skills/plaincraft .agents/skills/
```

以上命令在你要使用技能的项目根目录执行；Windows 可以用文件管理器复制。若客户端不支持 Agent Skills，也可以直接将 [SKILL.md](skills/plaincraft/SKILL.md) 和需要的 references 文件作为编辑上下文。无需安装额外 Python 依赖；可选审计脚本需要 Python 3。

## 用法

- 使用 plaincraft 轻编辑这封邮件，保留所有行动期限、条件和承诺状态。
- 使用 plaincraft 深度编辑这篇市场报告，保留全部数据、证据和不确定性，改善段落推进。
- 审稿这份产品文案，指出未经实测的宣传主张；不要编造数据。

### 示例

原文：样机在 25℃、中档下运行 45 分钟，尚未验证低温续航。

不恰当的改写：续航长达 45 分钟，适合任何天气。

素文建议：样机在 25℃、中档下连续运行 45 分钟。低温续航仍待测试。

更多示例见 [references/examples.md](skills/plaincraft/references/examples.md)。

## 检查与评测

```sh
python3 -m unittest discover -s tests -v
python3 skills/plaincraft/scripts/audit.py original.md revised.md
```

审计脚本仅报告文本变化和需要检查的表达，不是事实验证器，也不是 AI 作者检测器。此前 0.2.0 的规则基于真实的 12 题、4 组、48 份输出试验（Gemini 4 Neon High）。与无 Skill、Humanizer-zh、Stop Slop 在同模型同任务条件下进行核心提示词对照。该小样本试验未经独立人工盲评，不能证明素文领先；结果见 [评测报告](evals/results/neon-r2-review.md) 及 [原始输出](evals/results/neon-r2-20261209.jsonl)。

0.3.0 新增 12 条针对性评测候选（尚未运行模型对照），以及 28 项自动化代码测试。特别注意：相同的数字集合不代表数据与对象的对应关系正确。

## 项目结构

- `skills/plaincraft/SKILL.md`：主技能
- `skills/plaincraft/references/`：文体与示例
- `skills/plaincraft/scripts/audit.py`：本地差异审计
- `tests/`：自动化代码测试
- `evals/`：试验数据、对照记录、盲评工具
- `research/`：公开项目研究记录

## 贡献与许可证

欢迎在 Issues 提供脱敏的改写失败案例、预期内容以及实际结果。请不要提交凭据或未经授权的私人文本。本项目不用于规避 AI 检测、伪造身份或虚构经验。

感谢 [Humanizer](https://github.com/blader/humanizer)、[Humanizer-zh](https://github.com/ai-zixun/humanizer-zh)、[Stop Slop](https://github.com/hardikpandya/stop-slop) 等项目提供的公开研究参考。素文的技能文本、示例与代码为独立实现。

[MIT License](LICENSE) · [更新记录](CHANGELOG.md)
