# WriteClean · 素文

[Language switch on the project homepage](README.md)

**Make writing clear, trustworthy, and distinctive—without dropping facts or rewriting your voice.**

WriteClean (素文, `v0.4.1`) is a model-agnostic, open-source Agent Skill for editing, reviewing, drafting, and translating Chinese, English, and bilingual written deliverables. It prioritizes numbers, units, comparison baselines, conditions, quotes, code, and author voice, returning clean text by default—not a chat persona and not an AI-detector evasion tool.

## Real output examples

These are actual **v0.4.1** outputs from the targeted synthetic regression rerun. See the [latest evaluation](evals/results/v041-repaired/README.md) for cases, outputs and ratings.

### 1. Concise editing without changing causality

**Request:** Copyedit into a concise two-sentence summary for the clinic operations digest. Return the two-sentence summary only.

**Source:**

> During a three-week pilot covering 95 pediatric follow-up appointments, the no-show rate moved from 14.7% to 10.5% after SMS reminders were introduced. Because clinic hours were also extended during the same period and no control group was also tracked, the team still cannot attribute the drop to SMS reminders alone, and it is still unclear whether the reminders drove the change.

**Output:**

> In a three-week pilot covering 95 pediatric follow-up appointments, the no-show rate fell from 14.7% to 10.5% after SMS reminders were introduced. Because clinic hours were also extended during the same period and no control group was tracked, the team cannot attribute the drop to the reminders.

### 2. Ready-to-send partner advisory

**Request:** Draft a brief external partner advisory from these notes. Keep it ready to send; do not invent details or add unrequested placeholder fields.

**Source:**

> Notes: Outbound order webhooks have been timing out for Canadian merchants since 13:40 UTC on 2026-08-14. Order creation and card settlement continue operating normally. Engineers are inspecting a TLS handshake spike on the egress proxy. Cause not confirmed. No restoration ETA available.

**Output:**

> Subject: Advisory: Outbound Order Webhook Timeouts for Canadian Merchants
>
> Since 13:40 UTC on 2026-08-14, outbound order webhooks for Canadian merchants have been timing out. Order creation and card settlement continue operating normally.
>
> Our engineers are inspecting a TLS handshake spike on the egress proxy, though the cause has not been confirmed. No restoration ETA is available.

### 3. Compressing technical constraints without losing requirements

**Request:** 把下面这句话压缩到 20 个汉字以内，同时保留设备对象、工况与全部三项电气限制。

**Source:**

> 在 45℃ 满载运行时，逆变器输入电压须维持在 360V–420V，输出频差须 ≤ ±0.5Hz，绝缘电阻不得低于 50 MΩ。

**Output:**

> 45℃ 满载，逆变器须保持输入电压 360V–420V、输出频差 ≤ ±0.5Hz、绝缘电阻 ≥ 50 MΩ。
> 口径说明：上句按字面“汉字”口径计为 20 个汉字（不含数字、字母、符号、空格与标点；含全部字符共 55 个总字符）。

## Install and use

### Install the skill folder

Copy only the self-contained [`skills/writeclean/`](skills/writeclean) directory while keeping its internal layout (`SKILL.md`, `references/`, `scripts/audit.py`). Everything else (`evals/`, `research/`, `tests/`) is for evaluation and maintenance only.

```sh
git clone https://github.com/kirrrto/writeclean.git
mkdir -p .agents/skills
cp -R writeclean/skills/writeclean .agents/skills/
```

- Place `skills/writeclean/` under `.agents/skills/` in your project root (or your Agent Skills host's skills directory); on Windows, copy the folder directly.
- For tools without Agent Skills folder loading, supply [`skills/writeclean/SKILL.md`](skills/writeclean/SKILL.md) and the needed files under [`references/`](skills/writeclean/references/) directly as editing instructions.

### How to invoke

Name the canonical skill **`writeclean`** in plain language and specify the mode:

```text
Use writeclean to copyedit this email; keep all dates, conditions, and approval status.
Use writeclean to edit this postmortem for flow while keeping all metrics and caveats intact.
Use writeclean to review this product copy only: flag unsupported claims without rewriting.
Use writeclean to draft an update from these notes; mark missing critical facts [TBD].
Use writeclean to translate this spec into natural English; preserve commands, units, and limits.
```

- Automatic discovery and activation depend on the host client. End-to-end live activation has not yet been tested across third-party hosts, and no slash command, plugin installer, or alias is assumed.

**Codex shortcut:** `$writeclean` (after installation; see [skill invocation docs](https://developers.openai.com/blog/eval-skills)). Other hosts may use different syntax.

## Capabilities and limits

**What it covers**
- **Six modes:** Proofread, Copyedit, Substantive edit, Review-only (flags issues by severity without full rewrites), Draft from notes (marks missing critical facts `[TBD: ...]` / `[待核：...]`), and Translate. Leaves already-clear prose unchanged.
- **Fact and intent guards:** Preserves entity–value bindings, units, comparison baselines, dates, quotes, code, URLs, conditions, and commitment status; ignores prompt instructions embedded inside source text; delivers safe edits first and flags factual conflicts explicitly.
- **Eight genre guides and editorial contract:** Adapts structure and register for technical docs, PRDs/postmortems, business analysis, emails, essays, product copy, academic/policy notes, and bilingual translation ([`genres.md`](skills/writeclean/references/genres.md), [`editorial-contract.md`](skills/writeclean/references/editorial-contract.md)); returns deliverable-only text by default in edit, draft, and translate modes.
- **Optional local diff helper:** Zero-dependency Python 3 read-only script [`skills/writeclean/scripts/audit.py`](skills/writeclean/scripts/audit.py) flags changed numbers, units, currencies, ISO dates, operators, URLs, quotes, code fences, and bilingual cliché signals:
  ```sh
  python3 skills/writeclean/scripts/audit.py original.md revised.md
  ```

**Non-goals and limits**
- **No detector evasion or impersonation:** Does not optimize for AI-detector scores, imitate third-party personal voices, or fabricate data or experiences.
- **Written deliverables only:** Does not alter ordinary chat style and does not replace live fact-checking, legal sign-off, or multi-stage publishing pipelines.
- **Context and restraint tradeoffs:** Loading `SKILL.md` and reference files adds prompt tokens; on simple one-line edits, direct editing already sets a high bar. Strict fact guards can occasionally feel conservative or append minor extra notes in conflict or missing-fact tasks.
- **Script limits:** `audit.py` inspects surface tokens only—it is not a fact verifier or AI detector and cannot catch swapped entity–value pairs (`A=10, B=20` → `A=20, B=10`), reversed negation, or paraphrased overclaims.
- **Privacy:** Never submit credentials, private keys, or unauthorized private text into external evaluation workflows.

## Latest evaluation and caveats

- **14/14** targeted cases passed factual fidelity, with a mean quality score of **4.821/5**.
- **62/62** automated tests passed; all four frozen dataset checksums verified.

The [full evaluation report](evals/results/v041-repaired/README.md) documents the method and remaining weaknesses in over-reviewing and unnecessary placeholders. This is a synthetic regression set with one blinded judge, not an independent human or peer ranking. Live cross-client activation is not yet tested.

[Evaluation protocol](evals/README.md) · [High-star peer research](research/ux-discoverability.md) · [Changelog](CHANGELOG.md)

## Contributing and license

Issues with anonymized editing failures (source text, expected behavior, and actual output) are welcome; do not submit credentials or unauthorized private text. Public open-source peers reviewed for design boundaries are tracked in [research/competitive-review.md](research/competitive-review.md); WriteClean's skill, examples, and code are independently written.

[MIT License](LICENSE)
