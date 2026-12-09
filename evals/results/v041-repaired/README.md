# 0.4.1 repaired candidate — 2026-12-10

**Factual regression gate PASS (14/14).** This is a targeted repair rerun on the same author-created regression set, not an independent holdout or competitor ranking.

- Exact 0.4.0 control uses prior outputs from commit `2127333c6d33c44e9072c8dd7d97b9531873bdc8`; repaired 0.4.1 generated all 14 outputs fresh, official Gemini CLI gemini-4-neon. Reused control outputs, reblinded all 28 with seed 20261212; three anonymous sessions gemini-4-carbon, no arms disclosed.
- Frozen test set unchanged. After generation, only mechanical brand/name/path changes were applied to skill content; benchmark was performed under its former name. Current test count 62 and four frozen SHA-256 manifests verified.

| Arm | Facts | Mean /5 |
|---|---:|---:|
| 0.4.0 | 13/14 | 4.4821 |
| Repaired 0.4.1 | 14/14 | 4.8214 |

Paired wins/ties/losses: 7/6/1. Both modality regressions V041-10 and V041-11 pass; V041-06 passes.

## Remaining quality limitations

- V041-03 (17/20): Consolidates the spec-extrapolation and superlative taste defect cleanly in item 1 and covers the scope and durability claims well without inventing facts, but over-intervenes in item 4 by flagging the objective specs ('双芯结构与 800G 额定通量') and requesting test water pressure, temperature, and standard disclosures in a one-line marketing blurb.
- V041-09 (13/20): Preserves all source facts accurately and uses a placeholder for the missing end time without inventing an ETA, but places all integrity and non-migration points under impact scope and adds an unnecessary `[待核：客户注意事项]` placeholder instead of limiting `[待核：...]` to the missing end time.

Only one model judge, tuned synthetic cases, stochastic outputs, no independent human or cross-peer quality benchmark; no general superiority claim. Earlier candidate [HOLD](../v041-candidate/README.md) remains archived.

Artifacts: [outputs](combined.jsonl), [key](key.jsonl), [ratings](ratings.jsonl), [summary](summary.json).
