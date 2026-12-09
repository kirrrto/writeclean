# Exact 0.4.0 release rerun — 2026-12-09

This rerun evaluates the exact published commit `2127333c6d33c44e9072c8dd7d97b9531873bdc8`, not the earlier release candidate. It is a new stochastic generation and single-model blind review, not proof that the two minor edits caused any score difference.

## Setup

- Frozen author-created 12-case set: `evals/review-v04-candidates.jsonl`; unchanged SHA-256 manifest.
- Generator: official Gemini CLI 0.72.0, gemini-4-neon; independent two batches of six per arm. Baseline without skill, exact 0.3.0 parent `601ab121203d5fad3fc53729feacfc5f7bf6d5fa`, exact 0.4.0.
- All 36 outputs generated fresh; randomized seed 20261210; gemini-4-carbon blind judge, three batches of 12, all 36 aliases verified. First transport failure yielded no ratings; retry completed.
- Facts pass separate from format and mode; length ambiguity V04-08 treated separately. 56/56 unit tests and all three frozen manifests verified.

| Arm | Facts | Mean /5 | Excl. V04-08 |
|---|---:|---:|---:|
| baseline | 12/12 | 4.7708 | 4.7955 |
| 0.3.0 | 12/12 | 4.8542 | 4.8864 |
| 0.4.0 | 12/12 | 4.8750 | 4.8864 |

Paired wins/ties/losses vs baseline: 6/4/2.

Paired wins/ties/losses vs 0.3.0: 3/5/4.

## Remaining weaknesses

| Case | 0.4.0 /20 | Judge finding |
|---|---:|---|
| V04-03 | 19 | Makes the bilingual release note tighter and clearer by surfacing the launch restriction upfront and preserving all metrics, costs, command, and blockers, with minor grouping looseness placing cloud cost and smoke script under load-test results. |
| V04-04 | 18 | Review-only format preserved with accurate quotes, valid compliance and substantiation critiques, and no invented metrics; minor overlap between items 1 and 5 on the '带来' causal link. |
| V04-06 | 19 | Faithfully preserves all pilot metrics and caveats, withholds the unsupported causal claim, and clearly explains the factual conflict; adds an unrequested 8-percentage-point parenthetical delta in the report and extra study-design advice. |
| V04-08 | 19 | Retains all preconditions and exact thresholds in natural Chinese within 19 Hanzi (meeting literal 20-Hanzi compliance), though total length remains 51 characters with modest overall compression and no note on Hanzi-versus-character count ambiguity. |
| V04-09 | 19 | Accurate customer status draft preserving EU scope, 09:15 UTC 2026-05-01 timestamp, searchable existing records, queue backlog investigation, unconfirmed root cause, and no ETA with an appropriate [TBD] next-update placeholder; minor 'yet... yet' repetition. |

## Interpretation

The mean is slightly higher than both controls in this run. Excluding the ambiguous length task, 0.4.0 ties 0.3.0. The prior candidate result (4.7917) is historical only. Small synthetic dataset, same generator family and one model judge, ceiling effects, run-to-run variance, no independent human or competitor evaluation; no ranking or causal claim. The remaining issues warrant targeted regression tests.

Artifacts: [outputs](outputs.jsonl), [key](key.jsonl), [ratings](ratings.jsonl), [summary](summary.json).
