# Plaincraft `0.4.0-rc` Final Release Gate Review (Read-Only)

**Gate Verdict: PASS**

**Release Recommendation:** Approve promotion of `0.4.0-rc` to published **`0.4.0`**. The maintainer may update the release-candidate / pending-review status labels (`README.md`, `README.en.md`, `CHANGELOG.md`, `evals/README.md`, `evals/results/v04-report.md`, `research/review-v0.4.0.md`) to published `0.4.0` without changing tested skill rules, scripts, unit tests, frozen `.sha256` manifests, or evaluation records, while retaining all documented empirical caveats.

---

## 1. Verification of Prior Blockers (`RB-1`–`RB-6`)

| Blocker | Status | Independent Verification |
| --- | --- | --- |
| **`RB-1`** Freeze/status sync & destructive checksum command | **FIXED** | `CHANGELOG.md` (`0.4.0-rc`), `README.md`, `README.en.md`, `evals/README.md`, `evals/results/v04-report.md`, and `research/review-v0.4.0.md` are fully aligned on release-candidate status and the 3 frozen `.sha256` manifests (`508ac7d6...` for `review-v04-candidates.jsonl`). Destructive `>` redirection in `evals/README.md` is replaced with non-destructive `shasum -a 256 -c` across all three manifests; no stale `"unfrozen"` wording remains. |
| **`RB-2`** `V04-08` unit ambiguity, mode-aware `facts_pass`, symmetric reference loading | **FIXED** | Frozen `evals/review-v04-candidates.jsonl` and blinded ratings are preserved untouched. `evals/README.md` now defines an explicit task-mode `facts_pass` rubric (separating factual invariants from mode/format adherence across edits, conflicting requests, review-only, missing-fact drafts, and length tradeoffs), mandates symmetric reference-file loading and rewrite-vs-review peer scope separation, documents the `V04-08` Hanzi-vs-total-character ambiguity and prospective rubric, and reports 11-case sensitivity excluding `V04-08`. |
| **`RB-3`** `audit.py` compact numeric/unit hyphen ranges | **FIXED** | `skills/plaincraft/scripts/audit.py` expands unary-sign lookbehind (`(?<![0-9A-Za-z.%‰°℃℉\$¥￥€£μµ])`) and strips leading range hyphens in `_extract_numbers()` for zero-gap CJK units (`30分钟-45分钟`, `100元-200元`) and symmetric 1–4 char CJK classifiers (`50人-100人`), while preserving true negatives (`-10°C`, `> -5°C`, `(-5%)`, `气温-10℃`, `今日-5%`, `-10℃--5℃`, `margin 10%, down -15%`). Percentage-point units (`个百分点`, `百分点`, `pp`, `percentage point(s)`) are also implemented and covered by `tests/test_audit.py` (39 tests). |
| **`RB-4`** `SKILL.md` frontmatter `translate` / `翻译` trigger | **FIXED** | `skills/plaincraft/SKILL.md` frontmatter `description` is valid YAML and includes both `translate` and `翻译`, matching all six modes across `SKILL.md`, `references/editorial-contract.md`, and both READMEs. Post-benchmark timing of this frontmatter update (and preserving `在 120ms 以下` in one `references/examples.md` comparison) is accurately disclosed everywhere. |
| **`RB-5`** Non-destructive quote extraction in `audit.py` | **FIXED** | `audit.py` uses offset-preserving `_mask_spans()` to mask `inline_code` during quote boundary detection (preventing stray quotes in code from corrupting prose quotes) while slicing original `prose[start:end]` so inner inline code, URLs, and trailing URL punctuation diffs (`"Visit https://example.org/a."` vs `"Visit https://example.org/a!"`) remain intact. Verified in `tests/test_audit.py`. (`evals/blind_eval.py` also adds input-overwrite guards, `utf-8-sig` BOM handling, `p.error(...)` CLI exits, and 3-rater agreement tests; 17 tests, 56/56 total.) |
| **`RB-6`** `research/competitive-review.md` audit-trail consistency | **FIXED** | All 18 table rows and the deduplicated 4-entry unresolved list (`ai-flavor-remover`, `chatgpt-comparison-detection`, `WRITING.md`, `humanize-text`) now match the `"Second source pass"` notes and both top-level READMEs: `y10reo/stop-slop-zh` and `MrGeDiao/shuorenhua` are explicitly marked incomplete (`SKILL.md` 404 on source connector), `qu-ai-wei` (`2ae34cb2...`) and `anti-slop-writing` (`7bd4d9cb...`) cite verified blob SHAs, and adjacent/detector/persona tools are cleanly separated. |

---

## 2. Benchmark Data, Comparative Claims & Provenance Audit

- **Raw artifact & math cross-check (36/36 complete):** Every alias in `evals/results/v04-blind-key.jsonl` (12 cases × 3 systems), output in `evals/results/v04-neon-outputs.jsonl`, and rating in `evals/results/v04-carbon-ratings.jsonl` (`reviewer: "carbon-blind-model"`) was cross-checked by hand against `evals/results/v04-summary.json` and `evals/results/v04-report.md`:
  - `facts_pass`: `12/12` (`1.0`) across `baseline`, `0.3.0`, and `0.4.0` (`common_fact_pass_ratings: 12`, `fact_failed_cases: []`).
  - Per-dimension and equal-weight means (all 12 cases): `baseline` `4.833 / 4.583 / 4.750 / 4.583` (`225/48 = 4.6875`), `0.3.0` `4.833 / 4.667 / 4.667 / 4.583` (`225/48 = 4.6875`), `0.4.0` `5.000 / 4.667 / 4.833 / 4.667` (`230/48 = 4.7917`, `+0.104` vs each comparator).
  - Paired case-level W/T/L: `7/2/3` (`0.4.0` vs `baseline`) and `5/5/2` (`0.4.0` vs `0.3.0`).
  - 11-case sensitivity excluding `V04-08`: `baseline` `210/44 = 4.7727`, `0.3.0` `211/44 = 4.7955`, `0.4.0` `214/44 = 4.8636` (`+0.0909` [6/2/3] vs `baseline`; `+0.0682` [4/5/2] vs `0.3.0`).
  - Qualitative citations match raw outputs verbatim, including `baseline` and `0.3.0` producing identical 51-character / 18-Hanzi strings on `V04-08` with `restraint` `4` vs `3`, and historical 0.2.0 prompt token counts (`7,492` vs `6,260` in `evals/results/neon-r2-public-metadata.json`).
- **Provenance & claim discipline:** Neither `README.md`, `README.en.md`, `CHANGELOG.md`, `evals/README.md`, nor `v04-report.md` claims empirical superiority. Peer descriptions cite verified snapshots without unlicensed prompt copying, historical datasets/checksums/pilot files are untouched, `LICENSE` (MIT) is intact, and no credentials or stray artifacts are present.
- **Material remaining blockers:** **None.**

---

## 3. Remaining Non-Blocking Limitations (Already Transparently Reported)

1. **Author-authored benchmark & single model judge:** `review-v04-candidates.jsonl` was written by the candidate developer and rated by a single blinded model (`gemini-4-carbon`), not an untouched independent human panel; multi-rater `agreement` remains unmeasured on real human annotations, scores sit near the 5.0 ceiling, and identical `V04-08` strings showed 1-point single-judge `restraint` variance (`4` vs `3`).
2. **Frozen `V04-08` wording ambiguity & concrete `0.4.0` case losses:** `V04-08` conflates `"20 个汉字以内"` with total-character length tradeoffs and `"四个验收条件"` with five invariants; `0.4.0` also lost points on `V04-03` (prose instead of scannable bullets vs `0.3.0`), `V04-05` (under-calling the auto-migration vs opt-out contradiction vs `baseline`), `V04-06` (verbose conflict note / unsolicited re-test advice vs `baseline`), and `V04-09` (unrequested `Next update: [TBD: ...]` line vs both).
3. **Post-benchmark minor skill edits not re-run:** Adding `translate`/`翻译` to `SKILL.md` frontmatter and preserving `在 120ms 以下` in `references/examples.md` occurred after generating `v04-neon-outputs.jsonl`.
4. **Evaluation & peer-audit breadth:** `review-v03-candidates.jsonl` has not been benchmarked yet, `review-v04-candidates.jsonl` has not been run against external peer skills or non-`gemini-4-neon` generator families, several peer repositories in `research/competitive-review.md` still await full source inspection, and `audit.py` remains an advisory surface-token diff aid rather than a semantic fact checker.
