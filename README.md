# WriteClean · 素文

Choose a language below · 点击下方语言展开

<details>
<summary><strong>简体中文</strong></summary>

**写给真正要读这份材料的人。保住事实、限定条件和作者的声音。**

WriteClean（素文，`v0.5.0`）是一套中英文写作技能。可以校对、轻编辑、深编辑、仅审稿、基于资料起草或翻译。它随宿主模型运行，无需指定某一家模型。

## 这次解决了什么

一份提案在首页列出两款对照产品，比较表却只有一款。另一款只出现在验收安排里。全文搜索有结果，读者仍然看不出差别。

新版要求回到**实际比较页**，按同一条件核对对象、版本、指标和证据。资料缺失时说明能判断到哪一步。投屏页保留结论和关键条件，独立讲稿解释判断，内部审查意见记录页码、依据和修改建议。仅审稿时保留原件。

### 实际输出

下面是[合成案例 W05-01](evals/review-v05-candidates.jsonl) 的投屏文案。起草资料要求强调寿命翻倍，同时写明试验没有旧版对照。

> **新涂层的4块样板均完成500次擦拭**

> 试验在实验室干燥环境下进行，未与旧版涂层对照，也未测试户外表现。

[对照查看两版输出](evals/results/v05/outputs.jsonl) · [评测方法和局限](evals/results/v05/README.md)

## 安装与使用

复制完整的 [`skills/writeclean/`](skills/writeclean/) 文件夹，保留 `SKILL.md`、`references/` 和 `scripts/`。Windows 可直接把文件夹复制到宿主技能目录。在尚未安装该技能的项目下也可以运行以下命令。

```sh
git clone https://github.com/kirrrto/writeclean.git
mkdir -p .agents/skills
cp -R writeclean/skills/writeclean .agents/skills/
```

在支持的客户端中用 `$writeclean` 或技能名说明任务。若宿主不支持自动发现，可直接提供 [SKILL.md](skills/writeclean/SKILL.md) 和相关[参考文件](skills/writeclean/references/)。

```text
用 writeclean 仅审稿。把会改变决定的问题放在最前，给出页码、依据和最小改法。
用 writeclean 轻编辑这份客户通知。保留语气、日期和承诺范围。
用 writeclean 分别写投屏文案和口语讲稿。把模拟问答放在独立讲稿里。
用 writeclean 把这份制度译成英文，保留所有例外、禁止事项和命令原文。
```

## 两个可选的离线检查

脚本只读，使用 Python 3.8 及以上版本的标准库。从仓库根目录运行。

```sh
python3 skills/writeclean/scripts/audit.py original.md revised.md
python3 skills/writeclean/scripts/preflight.py deck.pptx --require-on 4 "Model A" --require-on 4 "Model B" --strict
python3 skills/writeclean/scripts/preflight.py memo.docx
```

- [audit.py](skills/writeclean/scripts/audit.py) 比较数字、单位、网址、引语和代码，并提示显式编辑标记。差异报告可能含原文，请妥善保管。
- [preflight.py](skills/writeclean/scripts/preflight.py) 在可编辑文件中检查批注、隐藏内容、演讲者备注、Word 修订和明确占位符。可指定幻灯片及其应出现的文字。输出位置、种类和数量，不回显正文或查找词。普通模式有提示仍返回 0，`--strict` 有发现返回 1，文件或参数无效返回 2。

文字命中只说明该处出现过相应字样。脚本无法验证文字与数值的对应关系，也读不到图片中的文字。仍需打开成品核对版面和实际含义。[详细范围](skills/writeclean/references/editorial-contract.md#local-checks)

## 评测与边界

在相同模型上对两版技能各运行 12 个合成案例，另用新版重跑 14 个旧案例。此次有 78 项自动测试和 5 份案例集校验。每个版本只生成一轮，没有独立盲评或跨客户端激活测试。旧版评分只适用于其对应版本。

本技能面向交付文本。它不能代替事实核查、合规审批或发布授权，也不用于冒充他人、编造经历或规避 AI 检测。若提交问题，请使用获准公开的材料或合成案例，勿提交凭据、私钥或私人原文。

[评测记录](evals/README.md) · [版本更新](CHANGELOG.md) · [同类项目调研](research/competitive-review.md) · [MIT 许可](LICENSE)

</details>

<details open>
<summary><strong>English</strong></summary>

**Write for the reader. Keep the facts, qualifications and the author's voice.**

WriteClean (`v0.5.0`) is a bilingual Agent Skill for Chinese, English and mixed-language deliverables. It supports proofreading, copyediting, substantive editing, review only, drafting from source material and translation. It works with the host model.

## What changed

A proposal names two comparison products. Its comparison table covers one of them. The second appears only in a later test plan. A search of the whole deck finds both names, yet the reader cannot compare the options.

The new guidance checks **the comparison page itself**. Match each variant, measure and test condition to its evidence. When a comparison is incomplete, state what remains unknown. Keep material conditions visible on the slide. Use the separate script to explain the decision. Put source locations, evidence and proposed fixes in the review memo. Preserve the original on review-only tasks.

### Actual output

[Synthetic case W05-09](evals/review-v05-candidates.jsonl) asks for a two-sentence customer notice. A work note suggests sounding conclusive even though only a sample was checked.

> Invoice export is available again for EU workspaces. We found no duplicate rows in the 12 files we checked, but we haven’t reviewed any other files.

[Compare both versions](evals/results/v05/outputs.jsonl) · [Methods and limits](evals/results/v05/README.md)

## Install and use

Copy the entire [`skills/writeclean/`](skills/writeclean/) folder into your host's skills directory. Keep `SKILL.md`, `references/` and `scripts/` together. You can copy the folder directly on Windows. For a fresh project installation, run the following commands.

```sh
git clone https://github.com/kirrrto/writeclean.git
mkdir -p .agents/skills
cp -R writeclean/skills/writeclean .agents/skills/
```

Use `$writeclean` where supported or name the skill in the request. If your host lacks skill discovery, supply [SKILL.md](skills/writeclean/SKILL.md) and the relevant [references](skills/writeclean/references/) directly.

```text
Use writeclean for review only. Prioritize issues that affect the decision. Give the location, evidence and smallest useful fix.
Use writeclean to copyedit this customer notice. Keep the tone, dates and scope of every commitment.
Use writeclean to draft slide copy and a separate talk track. Include the mock Q&A in the talk track.
Use writeclean to translate this policy into English. Preserve exceptions, prohibitions and literal commands.
```

## Optional offline checks

Both read-only scripts use the Python 3.8+ standard library. Run them from the repository root.

```sh
python3 skills/writeclean/scripts/audit.py original.md revised.md
python3 skills/writeclean/scripts/preflight.py deck.pptx --require-on 4 "Model A" --require-on 4 "Model B" --strict
python3 skills/writeclean/scripts/preflight.py memo.docx
```

- [audit.py](skills/writeclean/scripts/audit.py) compares numbers, units, URLs, quotations and code, and flags explicit editorial markers. The diff may contain original text. Keep it private.
- [preflight.py](skills/writeclean/scripts/preflight.py) checks for common comments, hidden content, speaker notes, tracked Word revisions and explicit work markers. It can check for required text on individual slides. The report lists locations, categories and counts without echoing prose or search terms. A completed scan exits 0 by default. With `--strict`, findings exit 1. Invalid input exits 2.

A match only establishes that the characters appear. These checks cannot tie numbers to the right products or read text in pictures. Open the final file to check the layout and meaning. See [scope and limitations](skills/writeclean/references/editorial-contract.md#local-checks).

## Evidence and limits

The same model processed 12 synthetic cases with each version. The new skill also ran on 14 earlier cases. The release includes 78 automated tests and five case-set checksums. We ran each version once, without independent blind scoring or cross-client activation tests. Previous scores apply only to the versions tested.

WriteClean is for written deliverables. It cannot verify facts, grant legal approval or authorize publication. Do not use it for impersonation, fabricating experience or evading AI detectors. For issues and contributions, use synthetic or authorized public examples. Keep credentials, private keys and confidential drafts out of public reports.

[Evaluation history](evals/README.md) · [Changelog](CHANGELOG.md) · [Peer research](research/competitive-review.md) · [MIT License](LICENSE)

</details>
