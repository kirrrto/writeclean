# 0.4.0-rc code, editorial, and evaluation review

Status: **0.4.0 — Carbon final release review passed.**

Reviewed the committed 0.3.0 implementation, all 28 prior unit tests, bilingual documentation, candidate sets (`development-cases.jsonl`, `heldout-candidates.jsonl`, `review-v03-candidates.jsonl`), the original 48-output Gemini 4 Neon High pilot (`evals/results/neon-r2-20261209.jsonl`, `evals/results/neon-r2-review.md`), Carbon's read-only release-candidate audit (`research/carbon-v04-review.md`), and the completed `0.4.0-rc` matched benchmark artifacts (`evals/results/v04-neon-outputs.jsonl`, `evals/results/v04-blind-key.jsonl`, `evals/results/v04-carbon-ratings.jsonl`, `evals/results/v04-summary.json`, `evals/results/v04-report.md`). All frozen datasets, checksums, and evaluation records remain unchanged.

## High-impact findings and changes

| Area | Reproducible evidence / risk | Change |
| --- | --- | --- |
| `audit.py` units, currencies, dates, operators | Missed `800ms`→`800s` (present in `V03-12`), `45 minutes`→`45 seconds` (`README.en.md`), `$50`→`¥50`, `2026-01-05`→`2026-05-01`, `P95<=800ms`→`P95>=800ms`, `±5%`→`5%`, `!= 0`→`= 0`, percentage-point units, and compact unit hyphen ranges (`2.0%-3.0%`, `30分钟-45分钟`, `10℃-40℃`, flagged in `RB-3`) | Added English time/scale/rate/currency units and codes, percentage-point units, ISO date tokens, `±`/`~`/`!=`/`≠`, adjacent operators, `->` arrow safety, and compact range lookbehind guards |
| `audit.py` Markdown, quotes, URLs, signals | Bullet `- 20 并发` parsed as `-20` (`V03-12` checklist); `UTF-8` parsed as `-8`; leading inline ```` ```foo``` ```` swallowed the rest of the file as an unclosed fence; CRLF broke closing fences; `‘don’t go’` truncated at apostrophe; URLs absorbed `」`/`]`/nested `).`; pre-blanking URLs/inline code corrupted or hid quote diffs (`RB-5`); quotes leaked into Chinese-only signals | Restricted unary signs, fixed CommonMark backtick fence rule and CRLF normalization, allowed contractions inside `‘...’`, looped `trim_url` over brackets/punctuation, extracted quotes non-destructively, excluded quotes from signals, and made all 4 signals bilingual |
| `blind_eval.py` methodology and validation | `mean_dimensions_fact_pass_only` compared different subsets when systems failed different cases; no inter-rater agreement metric; missing keys/non-dicts raised `KeyError`/`AttributeError`; padded IDs accepted; identical `blind`/`key` or input-overwriting output paths could clobber data | Added `fact_failed_cases` and matched `common_fact_pass_ratings` / `mean_dimensions_common_fact_pass` to `report`, added `agreement` function and CLI subcommand, standardized `ValueError` validation, sorted cases in `prepare`, blocked identical `blind`/`key` and input-overwrite paths, and added UTF-8 BOM tolerance (`utf-8-sig`) and `p.error(...)` handling |
| Evaluation case coverage & rubric | 36/36 existing cases across all three JSONL files were single-paragraph micro-snippets; zero multi-paragraph edits, review-only tasks, conflicting requests, mixed Chinese–English docs, or drafting with missing facts; `RB-1`/`RB-2` noted frozen-status sync, `facts_pass` rubric gaps, and `V04-08` unit-counting ambiguity | Added 12-case `evals/review-v04-candidates.jsonl` frozen in `evals/review-v04-candidates.sha256` without modifying prior datasets or hashes; added mode-aware `facts_pass` rubric, symmetric reference-loading rule, and `V04-08` sensitivity disclosure in `evals/README.md` |
| Core skill and pilot regressions | `genres.md` (“用户能想象场景和价值”) nudged empty marketing filler in pilot H05 (“满足不同场景的用光需求”); pilot H04 produced tautological prose; H11/H12 showed gratuitous edits and lengthening; `SKILL.md` frontmatter omitted `translate`/`翻译` (`RB-4`); `examples.md` tightened `120ms 以下` to `低于 120ms` | Updated `SKILL.md`, `genres.md`, `editorial-contract.md`, and `examples.md` concisely; aligned all 6 modes and added concrete ordinary-writing rules and bilingual examples; post-benchmark fixes added `translate`/`翻译` to frontmatter and preserved `在 120ms 以下` in one example comparison |
| Bilingual docs & competitive audit sync | `README.md` flagship example silently added “连续” absent from source; `examples.md` dropped “连续”; `README.en.md` still described `examples.md` as Chinese-only; `competitive-review.md` table conflicted with its second source pass (`RB-6`) | Fixed both examples, reconciled `research/competitive-review.md`, and synchronized `README.md`, `README.en.md`, `evals/README.md`, `CHANGELOG.md`, and `evals/results/v04-report.md` |

## Independent local validation status

Verified locally against the repository root:
- **Unit tests:** **56/56 PASS** (`tests/test_audit.py`: 39, `tests/test_blind_eval.py`: 17) via `python3 -m unittest discover -s tests -v`.
- **Frozen candidate checksum manifests:** **3/3 PASS** (`evals/heldout-candidates.sha256`, `evals/review-v03-candidates.sha256`, `evals/review-v04-candidates.sha256` [`508ac7d60676fc2f4719cd537bb2b503a48755eef82e9d6bc547df7ef7fcada7`]).
- **Evaluation artifact completeness:** all **36** generated `0.4.0-rc` outputs (`evals/results/v04-neon-outputs.jsonl`) and **36** blinded judge ratings (`evals/results/v04-carbon-ratings.jsonl`) are complete and mapped via `evals/results/v04-blind-key.jsonl` to `evals/results/v04-summary.json`.
- **Pilot reblinding:** all **48** rows in `evals/results/neon-r2-20261209.jsonl` reblinded successfully with `evals/blind_eval.py prepare`.

Re-run locally at any time:

```sh
python3 -m unittest discover -s tests -v
python3 -c 'import json, pathlib; [json.loads(l) for p in pathlib.Path("evals").glob("*.jsonl") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]'
shasum -a 256 -c evals/heldout-candidates.sha256 evals/review-v03-candidates.sha256 evals/review-v04-candidates.sha256
python3 evals/blind_eval.py report evals/results/v04-blind-key.jsonl evals/results/v04-carbon-ratings.jsonl
```

## Matched 0.4.0-rc benchmark summary (`evals/results/v04-report.md`)

- **Setup:** Official Gemini CLI `0.72.0` (`gemini-4-neon`), two 6-case calls per arm (`baseline`, `0.3.0`, `0.4.0`), full `skills/plaincraft/` + `references/` context for `0.3.0` and `0.4.0` (none for `baseline`). Independent blinded judge: `gemini-4-carbon`, 3 × 12 = 36 ratings.
- **Aggregate metrics (`evals/results/v04-summary.json`):**
  - `facts_pass`: `12/12` (`1.0`) for all three arms (`fact_failed_cases: []`, `common_fact_pass_ratings: 12`).
  - Per-dimension means (12 cases): `baseline` (`4.833 / 4.583 / 4.750 / 4.583`, equal-weight `4.6875`), `0.3.0` (`4.833 / 4.667 / 4.667 / 4.583`, equal-weight `4.6875`), `0.4.0` (`5.000 / 4.667 / 4.833 / 4.667`, equal-weight `4.7917`).
  - Equal-weight average difference: **`+0.104`** for `0.4.0` vs each comparator (`baseline` and `0.3.0`).
  - Paired case-level wins / ties / losses: **`7/2/3`** vs `baseline` and **`5/5/2`** vs `0.3.0`.
  - Sensitivity excluding ambiguous `V04-08` (11 cases): `baseline` **`4.7727`**, `0.3.0` **`4.7955`**, `0.4.0` **`4.8636`**.
- **Observed `0.4.0` weaknesses (detailed in `evals/results/v04-report.md`):**
  - `V04-03` (`V04-03-2`, lost to `0.3.0` 18/20 vs 20/20): kept metrics, cloud cost, and verification command in prose rather than scannable release-note bullets.
  - `V04-05` (`V04-05-2`, lost to `baseline` 18/20 vs 20/20): treated opt-out as Medium process vagueness instead of calling out its direct logical contradiction with unconditional auto-migration.
  - `V04-06` (`V04-06-1`, lost to `baseline` 19/20 vs 20/20): conflict note repeated source details and added unsolicited re-testing advice.
  - `V04-09` (`V04-09-2`, lost to both `baseline` and `0.3.0` 19/20 vs 20/20): appended an unrequested `Next update: [TBD: ...]` line after already stating there was no ETA yet.
  - `V04-08` (`V04-08-2`, 16/20; all arms `purpose_fit: 3`): omitted the length-vs-fidelity tradeoff note under the ambiguous `20 个汉字以内` prompt.

## Limitations and release posture

- **Release review passed:** See [Carbon final review](carbon-v04-final.md); do not claim empirical writing superiority.
- **Author-created dataset & single model judge:** `review-v04-candidates.jsonl` was authored by the Neon candidate developer and evaluated by a single blinded model judge (`gemini-4-carbon`), not an untouched independent human panel. Multi-reviewer `agreement` has not been measured, margins are narrow near the 5.0 ceiling, and identical `baseline`/`0.3.0` outputs on `V04-08` scored `4` vs `3` on `restraint`, demonstrating single-judge noise.
- **`V04-08` wording ambiguity & post-benchmark edits:** Frozen `V04-08` carries a Hanzi-vs-total-character ambiguity (sensitivity reported above and in `evals/results/v04-report.md`). Two minor post-benchmark skill edits—adding `translate`/`翻译` to `SKILL.md` frontmatter and preserving `在 120ms 以下` in one `references/examples.md` comparison—were applied after output generation without re-running the benchmark.
- **Remaining evaluation & competitive gaps:** `review-v03-candidates.jsonl` has no completed model results yet; no external peer skills were run on `review-v04-candidates.jsonl`; only one generator model family (`gemini-4-neon`) was tested; and `research/competitive-review.md` still has incomplete peer source coverage (`y10reo/stop-slop-zh`, `MrGeDiao/shuorenhua` `SKILL.md` 404s; `yzhao062/agent-style`, `AIWriteX`, `oh-story-claudecode`, and unresolved names).
- **Advisory script scope:** `audit.py` remains a surface-level text-diff aid; entity–value swaps, semantic negation, paraphrased claims, and non-ISO dates still require model or human review in context.
