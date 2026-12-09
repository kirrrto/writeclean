# 0.3.0 code and editorial review

Reviewed public baseline `7760f33ba3bf0673d8a33b90bb7b3f4b4f9d5aaf` and the existing 48-output pilot. The pilot is development feedback, not a new test of this release.

| Finding | Evidence / risk | Change |
| --- | --- | --- |
| Technical unit changes were missed | 12V→12A; 3.5 kWh→3.5 kW | Extend unit matching and longest-first matching |
| Quoting and Markdown coverage incomplete | ASCII double quotes and tilde fences missed | Recognize both; isolate fenced/inline code from prose signals |
| URL punctuation produced false positives | Trailing prose punctuation and balanced parentheses | Conservative trimming; ambiguity still needs review |
| Numeric counts were not semantic preservation | A=10/B=20 vs A=20/B=10 | Explicit entity/value invariant and contextual review |
| Scope and English activation underspecified | English users might miss activation or request light editing | Bilingual description and explicit editorial contract |
| Reviewer key silently collapsed repeated aliases | Duplicate aliases overwritten in dict | Reject duplicate or incomplete case/system matrices |
| Aggregate style scores could conceal factual failures | All-output scores alone are inadequate | Report fact-pass rate and conditional means alongside all-output means |
| Old pilot used a small development set | No untouched independent benchmark | Freeze 12 new candidate cases; do not claim model performance |

Validation: 28 unit tests, official skill-format validation, and successful re-preparation of the original 48 pilot outputs. The scripts are advisory; semantic fidelity requires review by a model or human. The new candidate set has not been evaluated, and no claim of a 100× quality gain is justified.
