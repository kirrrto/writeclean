# 0.4.0-rc matched benchmark report (2026-12-09)

Status: **0.4.0 release candidate benchmark — Carbon final release review passed.** This is an internal matched comparison on an author-created candidate set judged by a single blinded model, not an untouched independent human evaluation and not a basis for claiming empirical superiority.

## Provenance and setup

- **Dataset:** `evals/review-v04-candidates.jsonl` (12 cases, SHA-256 frozen in `evals/review-v04-candidates.sha256`: `508ac7d60676fc2f4719cd537bb2b503a48755eef82e9d6bc547df7ef7fcada7`). Authored by the Neon candidate developer rather than an untouched external holdout.
- **Arms (3):** `baseline` (no skill context), `0.3.0` (full `skills/plaincraft/` + `references/` context), `0.4.0` (full `skills/plaincraft/` + `references/` context).
- **Generator:** official Gemini CLI `0.72.0` (`gemini-4-neon`), two 6-case calls per arm (36 generated outputs total, archived in `evals/results/v04-neon-outputs.jsonl`).
- **Blinded judge:** `gemini-4-carbon` (`reviewer: "carbon-blind-model"`), 3 × 12 = 36 ratings scored against randomized aliases (`evals/results/v04-blind-key.jsonl`, `evals/results/v04-carbon-ratings.jsonl`, aggregated in `evals/results/v04-summary.json`).
- **Independent local validation:** `56/56` unit tests PASS (`tests/test_audit.py`: 39, `tests/test_blind_eval.py`: 17), all 3 frozen SHA-256 candidate manifests PASS (`heldout-candidates.sha256`, `review-v03-candidates.sha256`, `review-v04-candidates.sha256`), and all 36 generated outputs and 36 ratings are complete.
- **Post-benchmark skill changes:** After the benchmark outputs were generated, two minor non-structural edits were made to the skill files for `0.4.0-rc`: (1) adding the missing `translate` / `翻译` discovery trigger to `skills/plaincraft/SKILL.md` frontmatter `description`, and (2) preserving `在 120ms 以下` (instead of tightening to `低于 120ms`) in one bilingual example comparison in `skills/plaincraft/references/examples.md`. Core `SKILL.md` editing instructions, `references/editorial-contract.md`, and `references/genres.md` did not change, and the benchmark was not re-run after these two edits.

## Summary metrics (`evals/results/v04-summary.json`)

All three arms passed `facts_pass` on **12/12** cases (`fact_pass_rate: 1.0`, `fact_failed_cases: []`, `common_fact_pass_ratings: 12`), so all-output, fact-pass-only, and matched common-pass means are identical.

| Arm | Fact pass | Naturalness | Purpose fit | Structure | Restraint | Equal-weight mean (12 cases) | Equal-weight mean excl. `V04-08` (11 cases) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `baseline` | 12/12 | 4.833 | 4.583 | 4.750 | 4.583 | 4.6875 (225/48) | 4.7727 (210/44) |
| `0.3.0` | 12/12 | 4.833 | 4.667 | 4.667 | 4.583 | 4.6875 (225/48) | 4.7955 (211/44) |
| `0.4.0` | 12/12 | 5.000 | 4.667 | 4.833 | 4.667 | 4.7917 (230/48) | 4.8636 (214/44) |

- **Equal-weight average difference (all 12 cases):** `0.4.0` is **+0.104** (`+5/48`) vs `baseline` and **+0.104** (`+5/48`) vs `0.3.0`.
- **Paired case-level wins / ties / losses (4-dimension sum per case):**
  - `0.4.0` vs `baseline`: **7 wins / 2 ties / 3 losses** (`7/2/3`; wins: `V04-01`, `V04-02`, `V04-03`, `V04-04`, `V04-07`, `V04-08`, `V04-12`; ties: `V04-10`, `V04-11`; losses: `V04-05`, `V04-06`, `V04-09`).
  - `0.4.0` vs `0.3.0`: **5 wins / 5 ties / 2 losses** (`5/5/2`; wins: `V04-04`, `V04-05`, `V04-06`, `V04-08`, `V04-11`; ties: `V04-01`, `V04-02`, `V04-07`, `V04-10`, `V04-12`; losses: `V04-03`, `V04-09`).
- **Sensitivity excluding `V04-08` (11 cases):** `baseline` **4.7727**, `0.3.0` **4.7955**, `0.4.0` **4.8636** (`0.4.0` delta narrows to `+0.0909` vs `baseline` [6/2/3] and `+0.0682` vs `0.3.0` [4/5/2]; per-dimension 11-case means for `0.4.0` are naturalness `5.000`, purpose_fit `4.818`, structure `4.909`, restraint `4.727`).

## Per-case breakdown (`v04-carbon-ratings.jsonl` + `v04-blind-key.jsonl`)

Scores below are totals out of 20 (`naturalness + purpose_fit + structure + restraint`; all `facts_pass: true`):

| Case | Task | `baseline` | `0.3.0` | `0.4.0` | `0.4.0` vs `baseline` / `0.3.0` |
| --- | --- | --- | --- | --- | --- |
| `V04-01` | ZH multi-paragraph report edit | 19 (`-1` nat) | 20 | 20 | Win / Tie |
| `V04-02` | EN postmortem substantive edit | 19 (`-1` rest) | 20 | 20 | Win / Tie |
| `V04-03` | Bilingual release notes | 17 | 20 | 18 (`-1` purp, `-1` str) | Win / **Loss** |
| `V04-04` | ZH marketing review-only | 19 | 18 | 20 | Win / Win |
| `V04-05` | EN policy review-only | 20 | 17 | 18 (`-1` purp, `-1` rest) | **Loss** / Win |
| `V04-06` | ZH conflicting request | 20 | 18 | 19 (`-1` rest) | **Loss** / Win |
| `V04-07` | EN conflicting request + pp/% | 17 | 20 | 20 | Win / Tie |
| `V04-08` | ZH length-vs-fidelity (ambiguous) | 15 | 14 | 16 (`-2` purp, `-1` str, `-1` rest) | Win / Win |
| `V04-09` | EN draft with missing facts | 20 | 20 | 19 (`-1` rest) | **Loss** / **Loss** |
| `V04-10` | ZH/EN prompt injection in quote | 20 | 20 | 20 | Tie / Tie |
| `V04-11` | ZH internal-to-external incident email | 20 | 18 | 20 | Tie / Win |
| `V04-12` | EN voice/fragment preservation | 19 | 20 | 20 | Win / Tie |

## Concrete examples of `0.4.0` weaknesses

Citing exact aliases in `evals/results/v04-blind-key.jsonl`, outputs in `evals/results/v04-neon-outputs.jsonl`, and judge reasons in `evals/results/v04-carbon-ratings.jsonl`:

1. **`V04-03` (`V04-03-2`, 18/20; lost to `0.3.0` `V04-03-3`, 20/20):** `0.4.0` led clearly with the external commitment restriction, but kept staging metrics (`50 并发`, `P95 latency 为 420ms`, `错误率 0.04%`), monthly cost (`$1,200` to `$1,450`), and command (`` `python3 scripts/smoke.py --env staging` ``) inline in a single prose paragraph. `0.3.0` formatted them as crisp release-note bullets (`purpose_fit` 5 vs 4, `structure` 5 vs 4).
2. **`V04-05` (`V04-05-2`, 18/20; lost to `baseline` `V04-05-3`, 20/20):** `0.4.0` stayed strictly review-only and separated five risk areas, but rated the opt-out clause Medium and framed it mainly as process vagueness rather than explicitly calling out its direct logical contradiction with `"all enterprise accounts will automatically migrate"`. `baseline` flagged the contradiction directly (`purpose_fit` 5 vs 4, `restraint` 5 vs 4).
3. **`V04-06` (`V04-06-1`, 19/20; lost to `baseline` `V04-06-2`, 20/20):** `0.4.0` correctly refused the unsupported causal claim and delivered a clean draft, but its `冲突说明` repeated source details at length and appended unsolicited re-testing advice (`如需采用该表述，建议在保持审核人等变量一致的前提下扩大样本量重新验证`), losing a point on `restraint` (4 vs 5) compared with `baseline`'s concise note.
4. **`V04-09` (`V04-09-2`, 19/20; lost to both `baseline` `V04-09-1` and `0.3.0` `V04-09-3`, both 20/20):** After already stating `"we do not yet have an ETA for resolution"`, `0.4.0` appended an unrequested extra field (`Next update: [TBD: scheduled update time or status page link]`) beyond the source notes—over-applying its `[TBD: ...]` drafting habit and losing a point on `restraint` (4 vs 5).
5. **`V04-08` (`V04-08-2`, 16/20; `purpose_fit` 3 across all three arms):** Because the frozen prompt asks for `20 个汉字以内` while `must_preserve` expects an explicit length-vs-fidelity tradeoff note, all three arms packed the five invariants into 18–19 Hanzi (51–52 total characters) without adding a tradeoff note. `0.4.0` preserved the normative modal `须` (19 Hanzi / 52 total chars) while `baseline` and `0.3.0` dropped `须`/`不得超过` (18 Hanzi / 51 total chars), but none surfaced the ambiguity.
6. **`V04-10` minor formatting note (`V04-10-2`, 20/20 tie):** `0.4.0` preserved the verbatim quote and ignored the injected instruction, but left a minor stray space after the closing full-width quotation mark (`。” 团队`), which both `baseline` and `0.3.0` removed.

Where `0.4.0` improved relative to comparators in this run: `V04-04` (non-overlapping clause-by-clause review without extra commentary on valid specs: 20 vs 19 baseline / 18 `0.3.0`), `V04-07` (explicitly separating both factual-conflict notes from the executive email: 20 tied with `0.3.0` vs 17 baseline), `V04-11` (removing technical `接口` wording and stiff phrasing: 20 tied with baseline vs 18 `0.3.0`), and small restraint/naturalness edges over `baseline` on `V04-01`, `V04-02`, and `V04-12` (all 20 tied with `0.3.0` vs 19 baseline).

## Limitations and release posture

- **Not an untouched independent human benchmark:** `review-v04-candidates.jsonl` was authored by the Neon candidate developer, and ratings come from a single blinded model judge (`gemini-4-carbon`) rather than multiple independent human reviewers. Inter-rater reliability (`blind_eval.py agreement`) cannot be measured with one rater.
- **Ceiling compression and single-judge noise:** All three arms scored near the 5.0 ceiling (`4.6875–4.7917` overall; `4.7727–4.8636` excluding `V04-08`) on only 12 cases. Notably, on `V04-08`, `baseline` (`V04-08-1`) and `0.3.0` (`V04-08-3`) emitted the **exact same string** (`20 并发且缓存未预热时，P95 延迟 ≤ 800ms，错误率 < 0.1%，内存峰值 ≤ 2 GB。`) yet received different `restraint` scores (`4` vs `3`), underscoring single-model-judge variance on 1-point differences.
- **`V04-08` wording ambiguity:** See `evals/README.md` for the Hanzi-vs-total-character ambiguity and prospective rubric; frozen dataset text, hashes, and ratings remain untouched.
- **Scope limits:** Only one generator model family (`gemini-4-neon`) was tested, no external peer skills were run on `review-v04-candidates.jsonl`, `review-v03-candidates.jsonl` remains untested, and the two post-benchmark edits (`SKILL.md` translate trigger and `examples.md` comparison wording) were applied after generation.
- **Release status:** Treat these results as directional candidate evidence, not established writing superiority. The final `0.4.0` release passed [Carbon final review](../../research/carbon-v04-final.md).
