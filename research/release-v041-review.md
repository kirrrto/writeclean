# WriteClean 0.4.1 release review

## Independent review (pre-final ratings)

**Verdict: HOLD**

The core skill package (`skills/writeclean/SKILL.md` and `skills/writeclean/references/*.md`) passes all editorial, modality, restraint, and consistency checks with zero defects. However, both top-level release READMEs (`README.md` and `README.zh-CN.md`) declare version `v0.4.1` while retaining stale `0.4.0` verification counts and omitting `v0.4.1`’s pending blind-evaluation status.

---

### Release-Blocking Defects (READMEs Only)

1. **Stale verification counts contradict `v0.4.1` repository state**
   - **`README.md` (`## Evaluation and caveats`)**:
     > `Local scripts and all 3 frozen candidate manifests pass automated unit tests (56 tests) and SHA-256 checksums.`
   - **`README.zh-CN.md` (`## 评测现状与局限`)**:
     > `本地脚本与 3 份冻结候选集已通过自动化单元测试（56 项）和 SHA-256 校验。`
   - **Conflict**: Both files identify the release at the top as ``WriteClean (素文, `v0.4.1`)`` / ``WriteClean（素文，`v0.4.1`）``, whereas the verified `v0.4.1` state has **62/62 automated unit tests** and **4 SHA-256 checksum manifests** (not 56 tests and 3 manifests).

2. **Missing `v0.4.1` pending blind-evaluation disclosure (and minor EN/ZH status drift)**
   - **`README.md` (`## Evaluation and caveats`)** opens with a standalone fragment `[Exact 0.4.0 release rerun](evals/results/v04-final/README.md).` and states `case-level weaknesses plus the V04-08 character-counting ambiguity remain open`.
   - **`README.zh-CN.md` (`## 评测现状与局限`)** opens with `[0.4.0 正式发布版重新盲评](evals/results/v04-final/README.md)。` and states `案例级弱项及 V04-08 字数口径歧义均已公开记录`.
   - **Defect**: Neither `v0.4.1` README states that **a separate blind evaluation of the repaired `v0.4.1` candidate is still pending (not yet completed or passed)** and that completed blind-evaluation artifacts on file cover `0.4.0` only. Once test/manifest counts are updated to `62` and `4`, omitting this caveat risks implying that `v0.4.1` itself has passed blind evaluation.

*(Non-blocking note on "No external publication": `README.md` and `README.zh-CN.md` include `git clone https://github.com/kirrrto/writeclean.git`. That is standard if targeting that remote upon future publication, but will not resolve while no external repository is published.)*

---

### Audit Checklist Summary

| Audit Criterion | Status | Evidence |
| --- | --- | --- |
| **Factual fidelity & mandatory modality** | **PASS** | `SKILL.md` (§2, §4), `editorial-contract.md` (Invariants, Verification #1/#5, Examples), `examples.md`, and `genres.md` consistently bind figures to entities/units/denominators/baselines/conditions, forbid unsolicited derived deltas (with an explicit carve-out for correcting baseline errors, matching `README` Example 1), ignore embedded prompt instructions, and treat normative/conditional/permission/prohibition modality (`须`/`必须`/`不得`/`可`/`仅当`, `must`/`shall`/`may`/`must not`) as semantic invariants that must never be compressed into bare descriptive shorthand. |
| **Review vs. draft restraint** | **PASS** | Review mode (`SKILL.md` §1, `editorial-contract.md`, `examples.md`) requires passage citation, deduplication by underlying claim/defect, severity prioritization, and no unrequested full rewrite. Draft mode restricts `[待核：...]` / `[TBD: ...]` to required missing facts and forbids placeholders for already-stated unknowns or unrequested fields. |
| **Length conflicts & unit counting** | **PASS** | `SKILL.md` (§3, §4), `editorial-contract.md` (Verification #4/#5), and `examples.md` forbid lengthening when conciseness is requested, count in the user's literal unit, preserve both facts and normative modality under compression, tighten maximally with a one-sentence conflict note when irreconcilable, and disclose material literal-vs-total-character count ambiguities in one concise note. |
| **Internal consistency (`skills/writeclean/**`)** | **PASS** | No contradictions across `SKILL.md`, `editorial-contract.md`, `examples.md`, or `genres.md`. |
| **Version/verification consistency (`README*`)** | **HOLD** | `v0.4.1` header vs. stale `3` manifests / `56` tests and missing `v0.4.1` pending blind-eval disclosure in `README.md` and `README.zh-CN.md`. |
| **Exact identity `WriteClean` & name `writeclean`** | **PASS** | Display name `WriteClean` and canonical skill name `writeclean` (`SKILL.md` YAML `name: writeclean`, `skills/writeclean/`, invocation prompts, `$writeclean`) are exact and uniform across all 6 files; no legacy naming remnants. |
| **EN/ZH documentation clarity** | **PASS*** | Clear, idiomatic, parallel structure across `README.md` and `README.zh-CN.md` (*subject to updating and aligning the `Evaluation and caveats` / `评测现状与局限` paragraph). |
| **Honest installation & explicit invocation** | **PASS** | Self-contained `skills/writeclean/` copy layout, manual prompt fallback, plain-language `writeclean` invocation, Codex-specific `$writeclean` note, and explicit disclaimer that third-party live auto-activation, slash commands, plugin installers, and aliases are untested/not assumed. |
| **Absence of specific model names in README** | **PASS** | Zero LLM model names appear in `README.md` or `README.zh-CN.md`. |
| **No unsupported superiority claims** | **PASS** | Both READMEs explicitly disclaim empirical superiority and leaderboard rankings, label archived `0.4.0` examples as synthetic/illustrative, and document prompt-token tradeoffs and `audit.py` surface-token limits. |

---

### Minimal Fix Required for `PASS`

Update only `README.md` (`## Evaluation and caveats`) and `README.zh-CN.md` (`## 评测现状与局限`)—leaving `skills/writeclean/**` untouched so skill checksums remain intact:
1. Update verification counts from `3` frozen candidate manifests / `56` tests to **`4` SHA-256 checksum manifests** and **`62` automated unit tests**.
2. Explicitly state in both languages that completed blind-evaluation artifacts cover `0.4.0` (`[Exact 0.4.0 release rerun](evals/results/v04-final/README.md)`), while **a separate blind evaluation of the repaired `v0.4.1` candidate is still pending** (so post-repair empirical resolution of `0.4.0` case-level weaknesses and `V04-08` has not yet been verified by blind rerun).

## Remediation

Both README metadata defects were corrected: 62 tests / four manifests and explicit separate 0.4.1 evaluation outcome with link. Repaired candidate fact fidelity 14/14, remaining writing weaknesses disclosed. Core skill was not modified after brand migration; final local verification repeated. Original audit verdict was HOLD solely for documentation; no second model audit is claimed.
