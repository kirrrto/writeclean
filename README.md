# WriteClean · 素文

English · [简体中文](README.zh-CN.md)

**Make writing clear, trustworthy, and distinctive—without dropping facts or rewriting your voice.**

WriteClean (素文, `v0.4.1`) is a model-agnostic, open-source Agent Skill for editing, reviewing, drafting, and translating Chinese, English, and bilingual written deliverables. It prioritizes numbers, units, comparison baselines, conditions, quotes, code, and author voice, returning clean text by default—not a chat persona and not an AI-detector evasion tool.

## Short real examples

Excerpted from the archived `0.4.0` release-candidate outputs on author-created synthetic cases documented in [v04-report.md](evals/results/v04-report.md) (illustrative only, not proof of independent benchmark superiority). See [`references/examples.md`](skills/writeclean/references/examples.md) for more Chinese, English, and bilingual cases.

### 1. Conflicting request & baseline protection (English)

- **Request:** `Edit into a crisp executive update confirming that checkout conversion grew by 1% and that Friday's launch is locked in.`
- **Source:** `After the Q2 checkout change, conversion moved from 2.0% to 3.0% across 18,000 sessions. Security review is still open, so we can only target Friday for launch once sign-off is received.`

> **Output (`0.4.0` archived run):**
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

### 2. Leaving clean prose untouched (English)

- **Request:** `Light copyedit only; preserve the narrator's understated voice, deliberate fragments, and pacing.`
- **Source:**
  > We packed the office in two afternoons. Most of it went into gray crates nobody labeled.
  >
  > On the last morning I stood by the empty desks for a minute. Not out of grief. Mostly to check whether anyone had left a charger behind. Nobody had.
- **Output (`0.4.0` archived run):** Returned unchanged—deliberate fragments and pacing left intact.

### 3. Monthly report substantive edit (Chinese)

> **Source:** 在当前竞争激烈的市场环境下，团队本月持续推进交付优化。上月华东仓的准时签收率为 91.2%，本月为 93.4%，需要说明的是上月统计包含预售单，本月排除了预售单。
>
> 综上所述，团队本月交付工作取得了积极进展。由于上月和本月是否包含预售单的口径不同，目前不能据此确认准时签收率同比或环比实质改善。下一步建议先按统一口径重算近两个月数据，再在周五例会决定是否调整考核线。

> **Output (`0.4.0` archived run):** 目前不能确认华东仓本月准时签收率出现同比或环比实质改善，原因是两月统计口径不同：上月为 91.2%（包含预售单），本月为 93.4%（排除预售单）。
>
> 下一步建议先按统一口径重算近两个月数据，再在周五例会决定是否调整考核线。

*(Cut boilerplate framing and repeated summary, led with the non-confirmation conclusion, and kept both `91.2%` / `93.4%` presale-order baselines and the Friday decision step intact.)*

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

## Evaluation and caveats

[Exact 0.4.0 release rerun](evals/results/v04-final/README.md).

Local verification: 62 automated unit tests passed and all four frozen SHA-256 manifests verified. The repaired 0.4.1 candidate passed factual fidelity on 14/14 targeted synthetic cases; see [the complete rerun](evals/results/v041-repaired/README.md), including remaining writing-quality limitations. **No empirical superiority or leaderboard ranking is claimed:** existing small-sample internal runs used author-created synthetic cases and a single blinded judge without independent multi-human blind ratings, no external peers have been run on the `0.4.0` set, live cross-client activation has not yet been tested, and case-level weaknesses plus the `V04-08` character-counting ambiguity remain open.

Full evaluation records, local verification commands, provenance, and peer research:
- [Evaluation protocol, local checks, and open gaps](evals/README.md)
- [0.4.0 internal matched report](evals/results/v04-report.md)
- [0.4.0 code and editorial review](research/review-v0.4.0.md)
- [Open-source peer review (in progress)](research/competitive-review.md)
- [High-star peer UX and discoverability analysis](research/ux-discoverability.md)
- [Changelog](CHANGELOG.md)

## Contributing and license

Issues with anonymized editing failures (source text, expected behavior, and actual output) are welcome; do not submit credentials or unauthorized private text. Public open-source peers reviewed for design boundaries are tracked in [research/competitive-review.md](research/competitive-review.md); WriteClean's skill, examples, and code are independently written.

[MIT License](LICENSE)
