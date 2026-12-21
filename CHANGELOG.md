# Changelog

## 0.5.0 — 2026-12-21

- Separate slide copy, speaker scripts and review findings. Check named comparisons where the decision is made. Keep denominators, variants, test conditions and approval status attached to claims.
- Add an optional read-only PPTX and DOCX preflight with repeatable slide requirements, location-only findings and strict exit codes. Extend the text audit with explicit editorial markers and Chinese count units.
- Publish [paired responses and limitations](evals/results/v05/README.md) for 12 synthetic writing tasks, plus a new run of the 14 earlier tasks. Keep earlier results intact.
- Add 16 tests for a total of 78 and update the Chinese and English guides.

## 0.4.1 — 2026-12-10

- Renamed Plaincraft to WriteClean (`writeclean`) with English-first and Chinese documentation; reinstall using `skills/writeclean/` and replace old skill identifier.
- Targeted grouping, review deduplication, draft restraint, length-unit and normative modality safeguards; 62 tests, four frozen manifests. Initial candidate held for modality regressions; repaired candidate fact-pass 14/14 on the same tuned set. See [repaired evaluation](evals/results/v041-repaired/README.md) for remaining limitations.

## 0.4.0 — 2026-12-09

- Refined `SKILL.md` and references for ordinary writing quality: aligned all six editing modes, improved English discovery, removed the marketing scenario-filler trigger observed in pilot case H05, addressed tautology and gratuitous churn (H04, H11, H12), and added guidance on comparison baselines (percentage points vs relative change), reader-knowledge calibration, long-form coherence, review-only citations, and conflict/length-tradeoff handling.
- Fixed `audit.py` blind spots and false positives: added English time/scale/rate units (`ms`, `s`, `h`, `minutes`, `million`, `Mbps`, etc.), percentage-point units (`个百分点`, `百分点`, `pp`, `percentage point(s)`), currency prefixes/codes, ISO dates, `±`/`~`/`!=` and adjacent operators, arrow safety (`->`), compact numeric/unit hyphen ranges (e.g., `2.0%-3.0%`, `30分钟-45分钟`, `10℃-40℃`), Markdown bullet (`- 20`) and CommonMark inline triple-backtick/CRLF fence handling, smart-quote contractions, nested URL bracket/punctuation trimming, non-destructive quote extraction preserving URL punctuation and inline code, quoted-text exclusion from prose signals, and bilingual signals.
- Hardened `blind_eval.py` input validation, made `prepare` order-independent, rejected identical `blind`/`key` paths and output paths that would overwrite `cases`/`outputs` inputs, added UTF-8 BOM tolerance (`utf-8-sig`) and CLI error reporting via `p.error(...)`, added `fact_failed_cases` and matched `mean_dimensions_common_fact_pass` to `report`, and added `agreement` for multi-reviewer reliability.
- Added a frozen 12-case multi-paragraph/review/conflict/bilingual candidate set (`evals/review-v04-candidates.jsonl`, frozen in `evals/review-v04-candidates.sha256`), review reports (`research/review-v0.4.0.md`, `research/carbon-v04-review.md`), and fixed the fabricated “连续” in `README.md` alongside bilingual doc sync.
- Addressed Carbon release-candidate blockers (`RB-1`–`RB-6`): synchronized release-candidate and frozen-manifest status with non-destructive `shasum -a 256 -c` verification in `evals/README.md`; preserved frozen `V04-08` wording/checksum while adding an explicit mode-aware `facts_pass` rubric, `V04-08` Hanzi-vs-total-character caveat and sensitivity note, symmetric reference-file loading requirement, and `agreement` output documentation; reconciled `research/competitive-review.md` with its second source pass and both READMEs; and added 11 follow-up regression tests (56 total: 39 in `tests/test_audit.py`, 17 in `tests/test_blind_eval.py`).
- **Independent local validation & matched `0.4.0-rc` benchmark:** Local validation passed **56/56** unit tests and all **3** frozen candidate `.sha256` manifests; all **36** generated outputs (`evals/results/v04-neon-outputs.jsonl`, official Gemini CLI `0.72.0`, `gemini-4-neon`, two 6-case calls per arm, full skills/reference context for `0.3.0` and `0.4.0`, none for `baseline`) and **36** independent blinded model ratings (`evals/results/v04-carbon-ratings.jsonl`, `gemini-4-carbon`, 3 × 12 against `evals/results/v04-blind-key.jsonl`) are complete and summarized in `evals/results/v04-summary.json` and `evals/results/v04-report.md`. All arms achieved `12/12` `facts_pass`; equal-weight 4-dimension average for `0.4.0` was `+0.104` vs each comparator (`baseline` `4.6875`, `0.3.0` `4.6875`, `0.4.0` `4.7917`), with paired wins/ties/losses of `7/2/3` vs `baseline` and `5/5/2` vs `0.3.0`, and excluding ambiguous `V04-08` means of `baseline` `4.7727`, `0.3.0` `4.7955`, `0.4.0` `4.8636`. Recorded limitations: set authored by Neon candidate developer, single model judge (not an untouched independent human evaluation), `V04-08` wording ambiguity, single-judge variance on identical `V04-08` outputs, and concrete `0.4.0` weaknesses on `V04-03`, `V04-05`, `V04-06`, and `V04-09`. No empirical superiority is claimed.
- **Post-benchmark skill disclosure & release gate:** After freezing `evals/review-v04-candidates.jsonl` and generating the 36 benchmark outputs, only `skills/plaincraft/SKILL.md` frontmatter `description` (adding missing `translate` / `翻译` discovery triggers) and one example comparison in `skills/plaincraft/references/examples.md` (`低于 120ms` → `在 120ms 以下` to preserve the comparison boundary) were edited; core `SKILL.md` writing instructions, `references/editorial-contract.md`, and `references/genres.md` remain unchanged. All prior frozen datasets, checksums, and evaluation records remain untouched; final `0.4.0` release passed Carbon review.

- Carbon independent final review: **PASS**, all six prior blockers closed; [final review](research/carbon-v04-final.md).

## 0.3.0 — 2026-12-09

- Editorial contract for stronger semantic preservation and proportional editing.
- English discovery and bilingual examples; targeted long-form guidance.
- Audit now covers common technical units, English quotes, Markdown code fences and URL punctuation; explicitly documents semantic limitations.
- Evaluation validates duplicate/incomplete keys and separates fact-pass rates from style ratings.
- Added 15 regression tests (28 total) and a frozen 12-case follow-up candidate set. No new model superiority claim.

## 0.2.0 — 2026-12-09

Initial public preview.

- Fact-preserving and genre-aware editing workflow; explicit scope for written artifacts.
- Chinese and English documentation, original examples, local audit, and reproducible reviewer workflow.
- Strengthened preservation of implicit commitments and causality, unsupported marketing assertions, and intentional author rhythm.
- A 12-case, four-arm Gemini 4 Neon High pilot informed subsequent rule revisions. No independent superiority result is claimed.
