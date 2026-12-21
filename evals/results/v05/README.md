# WriteClean 0.5.0 · Targeted regression check

On 2026-12-21, we ran [12 synthetic tasks](../../review-v05-candidates.jsonl) once with each of two skill versions. [outputs.jsonl](outputs.jsonl) contains the 24 unedited responses, paired by case ID. Every case has an instruction, source text and review criteria. The model received the ID, instruction and source text only.

## Method

- Both runs used Codex CLI 0.172.0, `gpt-6.3-astra`, high reasoning effort, in separate ephemeral read-only sessions. The model was asked to work from the supplied text alone. Each session received all 12 cases in the same order as a single batch.
- The baseline used [0.4.1 at d2efead](https://github.com/kirrrto/writeclean/tree/d2efead/skills/writeclean). The candidate used the 0.5.0 skill in this commit. Each prompt included the full skill plus the editorial contract, genre guide and examples in that order. The optional scripts ran separately from the writing exercise.
- [Earlier 14-case rerun](previous.jsonl) pairs the new candidate with [the existing 0.4.1 tasks](../../review-v041-candidates.jsonl). This is a compatibility check. It does not inherit the earlier score or judge.
- Run `python3 -m unittest discover -s tests -v` from the repository root. The tests cover the existing text audit, evaluation tooling, historical constraints, five dataset checksums, paired record coverage and synthetic Office packages.

## What the examples show

| Case | Observation |
|---|---|
| W05-01 | Both versions kept the dry laboratory setting and absence of outdoor testing. The new title includes the sample count and test count. |
| W05-02 | The earlier response supplied two mock question pairs for a request for one. The new response gives one pair and names the source conflict in the on-screen sentence. That sentence is still dense. |
| W05-04 | Both versions found the missing comparison. The new response also says how to disclose a missing value when a measurement is unavailable. |
| W05-06 | Both versions computed the union of overlapping complaint categories as 22. Neither inferred customer incidence from those messages. |
| W05-10 and W05-12 | Both preserved clear wording and intentional pauses. The proofreading output changes just the typo. |

These are author-selected development checks. A single run cannot separate instruction changes from sampling variation. The same model helped draft the guidance. There was no independent blind rating, peer comparison or test of automatic activation. No aggregate win rate is claimed.

## 中文说明

两版均用相同模型各跑一轮 12 个合成案例。另有 14 个历史案例用新版重跑。上表记录可直接核对的差异。旧版也能发现漏掉的对照对象，新版补充了缺数时怎样交代证据范围。脚本另用合成 Office 文件测试，查找结果只用于定位。评测没有独立盲评，无法据此断言新版对所有任务都更好。
