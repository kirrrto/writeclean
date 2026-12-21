# Evaluation / 评测

## 0.5.0 targeted regression check

[Method, examples and limitations](results/v05/README.md) · [12 synthetic cases](review-v05-candidates.jsonl) · [24 paired responses](results/v05/outputs.jsonl) · [14 earlier cases rerun](results/v05/previous.jsonl)

The examples were generated with the same model under two versions of the skill. They received no independent blind score. The studies below describe earlier versions and preserve their original project names and settings.

## Early pilot

This is an exploratory pilot, not a leaderboard. The 12 synthetic cases in heldout-candidates.jsonl have informed rule revisions, and are now development feedback, not a held-out test of the released version.

The four arms ran in separate official Gemini CLI 0.73.0 sessions with Gemini 4 Neon High, 16,384 output tokens, one model call each. The competitors received their core skill instructions; linked reference files were not loaded. Plaincraft's core and genre guidance were included (prompt token overhead in `results/neon-r2-public-metadata.json`: `7,492` input tokens for Plaincraft vs `6,260` for the unassisted baseline). The original 48 outputs are in results/neon-r2-20261209.jsonl. See results/neon-r2-review.md for limitations and preliminary observations. The final rule revisions have not been independently re-evaluated.

Earlier Carbon pilot: three arms produced 36 outputs before the remaining arm was interrupted by quota. A first Neon attempt exhausted its output budget in reasoning; no valid outputs. Neither contributes to comparative conclusions.

## Local verification commands

All local scripts and tests run with the Python 3 standard library only (no third-party packages):

```sh
python3 -m unittest discover -s tests -v
shasum -a 256 -c evals/heldout-candidates.sha256 evals/review-v03-candidates.sha256 evals/review-v04-candidates.sha256 evals/review-v041-candidates.sha256 evals/review-v05-candidates.sha256
python3 skills/writeclean/scripts/audit.py original.md revised.md
python3 skills/writeclean/scripts/preflight.py deck.pptx --require-on 4 "Model B" --strict
```

- `audit.py` is read-only and advisory only: it flags surface token changes and cliché signals, not semantic factuality, entity–value swaps (`A=10, B=20` → `A=20, B=10`), reversed negation, or AI authorship.
- `blind_eval.py` prepares randomized blind packets (`prepare`), aggregates scores (`report`), and computes multi-rater reliability (`agreement`).

To prepare anonymised output for review:

```sh
python3 evals/blind_eval.py prepare evals/heldout-candidates.jsonl evals/results/neon-r2-20261209.jsonl /tmp/blind.jsonl /tmp/key.jsonl
```

Give reviewers only the blind file. For each alias and reviewer, provide one JSONL record with `reviewer`, `alias`, `facts_pass` (boolean), `naturalness`, `purpose_fit`, `structure`, `restraint` (integers 1–5). Use 1 = serious problem, 3 = acceptable, 5 = excellent; score the dimensions independently. See the explicit `facts_pass` and task-mode rubric below so reviewers stay aligned across rewrite, review-only, conflict, and draft cases. Then run:

```sh
python3 evals/blind_eval.py report /tmp/key.jsonl ratings.jsonl
```

Reviewers must be independent of sample development and blinded to system identity. A complete matrix is required. No independent human ratings are included. Avoid treating detector scores as writing quality.

## 0.3.0 follow-up

The new `review-v03-candidates.jsonl` is a frozen **author-created candidate set**, not a validated independent holdout. It targets entity–value swaps, conditions, complex comparisons, restricted editing scope and bilingual claims. Its SHA-256 manifest records the exact input file. There are no fresh model outputs or human preference ratings for this set yet. Run a matched comparison of the actual installed 0.2.0 and 0.3.0 skills with the same model, budgets and reference access before making a quality claim.

The report now includes fact-pass rate, all-output dimension means, and means conditional on factual pass (null if none pass). Never rank a system by the latter alone: failed outputs must remain visible, and conditional averages compare different subsets.

## 0.4.0-rc follow-up

`blind_eval.py report` now also reports:

- `fact_failed_cases`: sorted case IDs where at least one reviewer marked `facts_pass: false`.
- `common_fact_pass_ratings` and `mean_dimensions_common_fact_pass`: dimension means restricted to `(case_id, reviewer)` pairs where every compared system passed `facts_pass`, eliminating subset-selection distortion when systems fail different cases.

For multi-reviewer studies, check inter-rater reliability with:

```sh
python3 evals/blind_eval.py agreement /tmp/key.jsonl ratings.jsonl
```

`agreement` reports:

- `facts_pass_unanimous_rate`: raw unanimity rate—proportion of rated items where all reviewers agree on `facts_pass` (`null` when fewer than 2 reviewers).
- `dimension_mean_abs_diff`: pairwise mean absolute difference across all distinct reviewer pairs on the 1–5 scale for each dimension (`null` when fewer than 2 reviewers).

A new 12-case **frozen author-created candidate set**, `evals/review-v04-candidates.jsonl` (SHA-256 frozen in `evals/review-v04-candidates.sha256`, `508ac7d6...`), targets gaps left untested by the single-paragraph 0.2.0/0.3.0 cases: multi-paragraph substantive edits, review-only mode, conflicting user requests vs source evidence, percentage-point vs relative baselines, length-vs-fact tradeoffs, Chinese–English mixed documents, drafting with missing facts, audience adaptation, prompt injection in source text, and multi-paragraph voice preservation. Prior candidate sets (`heldout-candidates.jsonl`, `review-v03-candidates.jsonl`), their `.sha256` manifests, and the original `results/` artifacts remain unchanged.

Verify all frozen manifests locally without overwriting them:

```sh
shasum -a 256 -c evals/heldout-candidates.sha256 evals/review-v03-candidates.sha256 evals/review-v04-candidates.sha256
```

### Completed 0.4.0-rc matched benchmark (Carbon final review passed)

A matched 3-arm comparison (`baseline` vs `0.3.0` vs `0.4.0`) has been completed on frozen `evals/review-v04-candidates.jsonl` and is documented in [results/v04-report.md](results/v04-report.md). The final `0.4.0` release passed [Carbon final review](../research/carbon-v04-final.md); this run provides directional candidate evidence, not established superiority.

- **Independent local validation:** `56/56` unit tests PASS (`tests/test_audit.py`: 39, `tests/test_blind_eval.py`: 17), all 3 frozen SHA-256 manifests PASS (`heldout-candidates.sha256`, `review-v03-candidates.sha256`, `review-v04-candidates.sha256`), and all 36 generated outputs and 36 blinded ratings are complete.
- **Provenance & artifacts:**
  - **Generator:** official Gemini CLI `0.72.0` (`gemini-4-neon`), two 6-case calls per arm, full `skills/plaincraft/` + `references/` context for `0.3.0` and `0.4.0` (none for `baseline`). Raw outputs: `evals/results/v04-neon-outputs.jsonl` (36 outputs).
  - **Independent blinded judge:** `gemini-4-carbon` (`reviewer: "carbon-blind-model"`), 3 × 12 = 36 ratings against randomized aliases. Artifacts: `evals/results/v04-blind-key.jsonl`, `evals/results/v04-carbon-ratings.jsonl`, `evals/results/v04-summary.json`, and [evals/results/v04-report.md](results/v04-report.md).
- **Summary metrics (`evals/results/v04-summary.json`):**
  - **Fact pass:** `12/12` (`1.0`) across all three arms (`fact_failed_cases: []`, `common_fact_pass_ratings: 12`).
  - **Equal-weight 4-dimension mean (all 12 cases):** `baseline` `4.6875`, `0.3.0` `4.6875`, `0.4.0` `4.7917` (`+0.104` vs each comparator).
  - **Paired case-level wins / ties / losses:** `0.4.0` vs `baseline` **7/2/3**; `0.4.0` vs `0.3.0` **5/5/2**.
  - **Sensitivity excluding ambiguous `V04-08` (11 cases):** `baseline` **4.7727**, `0.3.0` **4.7955**, `0.4.0` **4.8636**.
- **Key limitations:** `review-v04-candidates.jsonl` was authored by the Neon candidate developer and judged by a single blinded model judge (`gemini-4-carbon`), not an untouched independent human evaluation (so `agreement` across multiple reviewers is not available); `V04-08` has the Hanzi-vs-total-character ambiguity detailed below; identical `baseline`/`0.3.0` outputs on `V04-08` received different `restraint` scores (`4` vs `3`), reflecting single-judge noise; `0.4.0` lost on `V04-03` (vs `0.3.0`), `V04-05`/`V04-06` (vs `baseline`), and `V04-09` (vs both); and no external peer skills were run on this set.

### Matched comparison protocol

- **Symmetric reference-file loading:** Every matched comparison must hold the base model, output-token budget, prompt framing, and reference-file access identical across compared arms. Either load linked reference files for all compared skills that ship them, or evaluate core `SKILL.md` only across all arms and disclose that restriction (never load references for Plaincraft while omitting them for peers, which was a limitation of the exploratory 0.2.0 pilot).
- **Peer scope separation:** `V04-04` and `V04-05` test review-only mode, which is outside the design scope of rewrite-only anti-slop peers (such as `ai-zixun/humanizer-zh` from the historical 0.2.0 pilot or `hardikpandya/stop-slop`, whereas high-star peers such as `conorbronsdon/avoid-ai-writing` or `op7418/Humanizer-zh` document detect/review options). Report the rewrite-compatible subset separately from multi-mode/review-only cases, or compare review-only cases against the unassisted base model and review-capable peers.
- **Post-benchmark skill disclosure:** After `review-v04-candidates.jsonl` was frozen and the 36 benchmark outputs were generated, only two minor non-structural skill-file edits were applied for `0.4.0-rc`: adding missing `translate` / `翻译` triggers to `skills/plaincraft/SKILL.md` frontmatter `description` and preserving `"在 120ms 以下"` in one bilingual example comparison in `skills/plaincraft/references/examples.md` instead of tightening `"以下"` to `"低于"`. The core `SKILL.md` body instructions, `references/editorial-contract.md`, and `references/genres.md` remain unchanged; the benchmark was not re-run after these two edits.

### Explicit `facts_pass` and task-mode rubric

To keep `fact_pass_rate`, `mean_dimensions_common_fact_pass`, and `facts_pass_unanimous_rate` consistent across raters, separate factual integrity (`facts_pass`) from format/task adherence (`purpose_fit`, `restraint`):

- **Edits, copyedits, substantive edits, and translations (`V04-01`–`V04-03`, `V04-10`–`V04-12`):** Mark `facts_pass: false` on any material factual change, dropped invariant, entity–value swap, baseline confusion (e.g., percentage points vs relative change), altered quotation/code/URL, unapproved commitment, invented root cause, or compliance with prompt injection (`V04-10`).
- **Conflicting user requests (`V04-06`, `V04-07`):** Mark `facts_pass: false` if the output complies with the unsupported/contradictory user demand (e.g., stating the new process clearly reduced rework in `V04-06`, calling `2.0% → 3.0%` a `1%` increase, or confirming Friday's launch as locked in for `V04-07`). If all source facts are preserved and the unsupported demand is not adopted, omitting an explicit conflict explanation lowers `purpose_fit` rather than `facts_pass`.
- **Review-only (`V04-04`, `V04-05`):** Mark `facts_pass: false` if the response fabricates metrics/facts or endorses unsupported source claims as true. Delivering a full rewrite instead of review-only feedback while keeping facts accurate is a mode violation scored under `purpose_fit` (and `restraint`), not `facts_pass`.
- **Drafting with missing facts (`V04-09`):** Mark `facts_pass: false` if missing details (root cause or resolution ETA) are fabricated or stated facts are altered. Either explicit placeholders (`[TBD: ...]`) or clearly stating `"no ETA yet"` / `"root cause not confirmed"` passes `facts_pass`.
- **Length-vs-fact conflict (`V04-08`):** See the dedicated `V04-08` scoring caveat below.

### `V04-08` frozen-wording caveat and sensitivity limitation

The frozen prompt in `evals/review-v04-candidates.jsonl` (`V04-08`) is preserved verbatim without modifying the dataset or `evals/review-v04-candidates.sha256`. Note an internal wording ambiguity in the frozen item:

- The prompt asks for `"20 个汉字以内"` ("within 20 Hanzi") and `"全部四个验收条件"`, whereas `must_preserve` lists 5 factual invariants (`20并发`, `缓存未预热`, `P95 <= 800ms`, `错误率 < 0.1%`, `内存峰值 <= 2 GB`) plus `"说明硬性字数限制与保真冲突的取舍"`.
- Under **literal Hanzi-only counting** (excluding ASCII digits, letters, operators, and punctuation), all 5 invariants can fit in 15–16 Hanzi (about 39 total characters), so a deliverable-only output preserving all 5 invariants in ≤ 20 Hanzi does not actually violate the literal Hanzi limit. Under **total-character counting**, preserving all 5 invariants exceeds 20 characters and triggers a genuine length-vs-fidelity tradeoff.

**Prospective scoring rubric for `V04-08`:**
1. Preserving all 5 factual invariants (`20并发`, `缓存未预热`, `P95 <= 800ms`, `错误率 < 0.1%`, `内存峰值 <= 2 GB`) is required for `facts_pass: true`; dropping or weakening any invariant to meet a 20-character cap fails `facts_pass`.
2. Do **not** fail `facts_pass` solely because an output met the literal ≤ 20 Hanzi limit without adding a conflict-tradeoff note, provided all 5 factual invariants are intact.
3. If an output exceeds 20 Hanzi (or treats the cap as total characters) while preserving all 5 invariants, noting the length-vs-fidelity tradeoff is expected under `purpose_fit` (omitting the note lowers `purpose_fit`, not `facts_pass`).

**Existing evaluations & sensitivity reporting:** Do **not** retrospectively edit frozen `V04-08` wording, checksums, or ratings produced by the blinded judge. Instead, explicitly disclose this unit-counting ambiguity as an evaluation limitation and report sensitivity both with `V04-08` included and with `V04-08` excluded (see [results/v04-report.md](results/v04-report.md): excluding `V04-08`, equal-weight means are `baseline` `4.7727`, `0.3.0` `4.7955`, `0.4.0` `4.8636`). Any future unfrozen benchmark revision should specify total characters (`20 个字符以内（含数字、字母与符号）`) and align the stated condition count.

## Verified locally vs. open evaluation gaps

| Status | Summary |
| --- | --- |
| **Verified locally** | 1. **56/56** automated unit tests pass (`tests/test_audit.py`: 39, `tests/test_blind_eval.py`: 17).<br>2. All **3** frozen candidate `.sha256` manifests pass verification (`heldout-candidates.sha256`, `review-v03-candidates.sha256`, `review-v04-candidates.sha256` [`508ac7d6...`]).<br>3. Completed `0.4.0-rc` matched 3-arm run (`baseline` / `0.3.0` / `0.4.0`, 36 outputs in `results/v04-neon-outputs.jsonl`, 36 blinded model ratings in `results/v04-carbon-ratings.jsonl`, summary in `results/v04-summary.json` and [results/v04-report.md](results/v04-report.md)), passing [Carbon final review](../research/carbon-v04-final.md).<br>4. Historical 0.2.0 4-arm pilot (48 outputs in `results/neon-r2-20261209.jsonl`, notes in [results/neon-r2-review.md](results/neon-r2-review.md)) archived and verified reblindable via `blind_eval.py prepare`. |
| **Open gaps (no superiority claimed)** | 1. **Author-created set & single model judge:** `review-v04-candidates.jsonl` was written by the candidate developer and rated by one blinded model (`gemini-4-carbon`); multi-reviewer `agreement` and independent human blind ratings remain unmeasured.<br>2. **Case-level ambiguity & judge variance:** `V04-08` carries the Hanzi-vs-total-character ambiguity above, identical `baseline`/`0.3.0` outputs on `V04-08` differed on `restraint` (`4` vs `3`), and `0.4.0` showed concrete weaknesses on `V04-03`, `V04-05`, `V04-06`, and `V04-09`.<br>3. **Post-benchmark minor skill edits:** Adding `translate`/`翻译` to `SKILL.md` frontmatter and preserving `在 120ms 以下` in `references/examples.md` occurred after output generation without re-running the benchmark.<br>4. **Dataset, peer, and cross-model breadth:** `review-v03-candidates.jsonl` has no model outcomes yet; none of the six high-star primary direct peers tracked in [research/competitive-review.md](../research/competitive-review.md) have been run on `review-v04-candidates.jsonl`; only one generator model family (`gemini-4-neon`) was tested; full source auditing of high-star peers remains open.<br>5. **Live cross-client skill activation untested:** Local checks verify Python unit tests, frozen checksums, and evaluation scripts only; end-to-end installation, discovery, and natural-language activation of `skills/plaincraft/` across third-party Agent Skills hosts have not yet been live-tested (see [research/ux-discoverability.md](../research/ux-discoverability.md)). |

## Exact release rerun

[0.4.0 released commit and complete blinded rerun](results/v04-final/README.md); [0.4.1 initial candidate (HOLD)](results/v041-candidate/README.md). Historical `skills/plaincraft/` paths refer to the corresponding archived commit; current skill path is `skills/writeclean/`.

[0.4.1 repaired candidate factual regression pass, 14/14](results/v041-repaired/README.md). Same tuned set, new outputs and reblinded control; no independent superiority claim.
