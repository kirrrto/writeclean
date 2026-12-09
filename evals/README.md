# Evaluation / 评测

This is an exploratory pilot, not a leaderboard. The 12 synthetic cases in heldout-candidates.jsonl have informed rule revisions, and are now development feedback, not a held-out test of the released version.

The four arms ran in separate official Gemini CLI 0.73.0 sessions with Gemini 4 Neon High, 16,384 output tokens, one model call each. The competitors received their core skill instructions; linked reference files were not loaded. Plaincraft's core and genre guidance were included. The original 48 outputs are in results/neon-r2-20261209.jsonl. See results/neon-r2-review.md for limitations and preliminary observations. The final rule revisions have not been independently re-evaluated.

Earlier Carbon pilot: three arms produced 36 outputs before the remaining arm was interrupted by quota. A first Neon attempt exhausted its output budget in reasoning; no valid outputs. Neither contributes to comparative conclusions.

To prepare anonymised output for review:

```sh
python3 evals/blind_eval.py prepare evals/heldout-candidates.jsonl evals/results/neon-r2-20261209.jsonl /tmp/blind.jsonl /tmp/key.jsonl
```

Give reviewers only the blind file. For each alias and reviewer, provide one JSONL record with reviewer, alias, facts_pass (boolean), naturalness, purpose_fit, structure, restraint (integers 1–5). A false facts_pass means a material factual change. Use 1 = serious problem, 3 = acceptable, 5 = excellent; score the dimensions independently. Then run:

```sh
python3 evals/blind_eval.py report /tmp/key.jsonl ratings.jsonl
```

Reviewers must be independent of sample development and blinded to system identity. A complete matrix is required. No independent human ratings are included. Avoid treating detector scores as writing quality.

## 0.3.0 follow-up

The new `review-v03-candidates.jsonl` is a frozen **author-created candidate set**, not a validated independent holdout. It targets entity–value swaps, conditions, complex comparisons, restricted editing scope and bilingual claims. Its SHA-256 manifest records the exact input file. There are no fresh model outputs or human preference ratings for this set yet. Run a matched comparison of the actual installed 0.2.0 and 0.3.0 skills with the same model, budgets and reference access before making a quality claim.

The report now includes fact-pass rate, all-output dimension means, and means conditional on factual pass (null if none pass). Never rank a system by the latter alone: failed outputs must remain visible, and conditional averages compare different subsets.
