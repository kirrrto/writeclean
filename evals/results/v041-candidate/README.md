# 0.4.1 targeted candidate evaluation — 2026-12-10

**HOLD — factual fidelity gate not passed.** 14 fresh author-created synthetic regression cases, two arms with 28 outputs total, official Gemini CLI gemini-4-neon, blind seed 20261211 and gemini-4-carbon model judge. Same method as the exact 0.4.0 rerun. The 0.4.0 control uses published commit 2127333c6d33c44e9072c8dd7d97b9531873bdc8; the tested candidate instructions have the hashes in `candidate-skill.sha256`.

| Arm | Fact pass | Mean /5 |
|---|---:|---:|
| 0.4.0 | 13/14 | 4.5357 |
| 0.4.1 candidate | 12/14 | 4.7857 |

Candidate improves grouping, deduplication, restraint, and draft placeholders. Both fail V041-10: stripping mandatory modality during compression. Candidate also regresses V041-11 by dropping mandatory modality. V041-06 minor confounder qualifier concern; V041-03 minor unsolicited suggestion. No release claim: a single model judge, author-created cases and stochastic outputs cannot establish independent superiority. Refer to [outputs](combined.jsonl), [key](key.jsonl), [ratings](ratings.jsonl), [summary](summary.json).
