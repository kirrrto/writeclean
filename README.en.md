# Plaincraft · 素文

English · [简体中文](README.md)

**Make writing clear, trustworthy, and distinctive.**

Status: **0.4.0 (Carbon release review passed)**. An open-source Agent Skill for editing, reviewing, drafting, and translating Chinese, English, and bilingual written deliverables—articles, reports, business emails, product copy, and technical docs. It is model-agnostic, not a conversational persona or a hosted service.

Compared with 0.3.0, 0.4.0 sharpens everyday writing rules (reader fit, comparison baselines, review-only citations, request conflicts, and length tradeoffs), extends bilingual `audit.py` coverage, adds matched common-pass and inter-rater agreement reporting to `blind_eval.py`, and freezes a new 12-case multi-paragraph/review/bilingual candidate set. A matched `baseline` / `0.3.0` / `0.4.0` run with a single blinded model judge is archived in [v04-report.md](evals/results/v04-report.md), but the set was authored by the candidate developer and has no independent human blind ratings; the [Carbon release review](research/carbon-v04-final.md) passed, but no empirical superiority is claimed.

## Concrete deliverables

| Path | What it delivers |
| --- | --- |
| [skills/plaincraft/SKILL.md](skills/plaincraft/SKILL.md) | Core skill: six editing modes, fact/baseline preservation, structure and clarity, conflict/length tradeoffs, and final review |
| [skills/plaincraft/references/](skills/plaincraft/references/) | [editorial-contract.md](skills/plaincraft/references/editorial-contract.md) (substantive/long-form checklist), [genres.md](skills/plaincraft/references/genres.md) (8 genres + voice calibration), [examples.md](skills/plaincraft/references/examples.md) (Chinese, English, and bilingual synthetic examples) |
| [skills/plaincraft/scripts/audit.py](skills/plaincraft/scripts/audit.py) | Zero-dependency Python 3 read-only diff aid checking numbers/units (including percentage points and compact ranges)/currencies/ISO dates/operators, URLs, quotes, code blocks, and bilingual cliché signals |
| [evals/](evals/) | [blind_eval.py](evals/blind_eval.py) (blinding with input-overwrite guards, matched common-pass report, rater agreement), 4 case sets with 3 frozen `.sha256` manifests, archived 0.2.0 pilot outputs, and 0.4.0-rc matched benchmark records ([v04-report.md](evals/results/v04-report.md)) |
| [tests/](tests/) | 56 local unit tests (`test_audit.py`: 39, `test_blind_eval.py`: 17; verified 56/56 PASS locally) |
| [research/](research/) | [competitive-review.md](research/competitive-review.md) (open-source peer review, in progress), [review-v0.3.0.md](research/review-v0.3.0.md), [review-v0.4.0.md](research/review-v0.4.0.md), [carbon-v04-review.md](research/carbon-v04-review.md) |

## Use cases and when not to use

**Good fit**
- Chinese, English, and mixed Chinese–English deliverables: business emails, reports, market analysis, technical specs/postmortems/docs, product copy, essays, policy notes, and translations.
- Choosing the smallest effective intervention across six modes: Proofread, Copyedit, Substantive edit, Review (cite exact passages and prioritize factual/logical/scope defects without rewriting the whole piece), Draft from notes (flag missing critical facts with `[TBD: ...]` / `[待核：...]`), and Translate.
- Tasks where entity–value bindings, units, comparison baselines (percentage points vs. relative change), quotations, code, URLs, commitments, and uncertainty must survive editing.

**When not to use**
- Evading AI authorship detectors or optimizing detector scores.
- Misrepresenting authorship, imitating a third party's personal voice, or fabricating experiences, data, or test results.
- Changing ordinary conversational chat style (written deliverables only).
- Automated fact-checking, web verification, or legal/compliance sign-off (`audit.py` only flags surface text changes).
- End-to-end research, publishing, and distribution pipelines, genre-fiction generation workflows, or UI visual-taste guides.
- Submitting credentials, private keys, or unauthorized private text into external evaluation workflows.

## Installation

Download or clone the repository and copy the entire [skills/plaincraft](skills/plaincraft) folder into your Agent Skills client directory while keeping its internal layout. For Codex, for example, place it under `.agents/skills/plaincraft` in your project or use the client's skill installation flow:

```sh
git clone https://github.com/kirrrto/plaincraft.git
mkdir -p .agents/skills
cp -R plaincraft/skills/plaincraft .agents/skills/
```

Run these commands from your target project's root; Windows users can copy the folder in File Explorer. If your client does not support Agent Skills, supply [SKILL.md](skills/plaincraft/SKILL.md) and the needed files under `references/` as editing context. Optional audit and evaluation scripts require only Python 3 standard library modules.

## Usage and sample input/output

Typical prompts:
- Use plaincraft to lightly edit this email, preserving deadlines, conditions, and commitments.
- Use plaincraft to substantially edit this market report, keeping all data, baseline differences, and uncertainty while tightening paragraph flow.
- Use plaincraft to review this product copy only: flag unsupported claims and do not rewrite the full text or invent data.

The examples below are **synthetic illustrative examples** of the intended rules (not benchmark results):

**Example 1: Copyedit (preserving test conditions and untested scope)**
- Input: `Copyedit without adding unsupported claims. Source: The prototype ran for 45 minutes at 25°C on medium power. Low-temperature runtime has not yet been tested.`
- Plaincraft-style output: `At 25°C and medium power, the prototype ran for 45 minutes. Low-temperature runtime remains untested.`
- Overstatement to avoid: `Up to 45 minutes of runtime in any weather.`

**Example 2: Review-only (citing defects without rewriting)**
- Input: `Review only; flag unsupported claims and do not rewrite the whole text. Source: New firmware cuts Bluetooth pairing from 4s to 2s, delivering industry-leading stability with zero dropouts.`
- Plaincraft-style output:
  1. `[High]` "industry-leading" lacks competitor comparison data and test conditions; remove unless backed by reproducible or third-party evidence.
  2. `[High]` "zero dropouts" is an absolute guarantee unsupported by long-term reliability data; replace with verifiable metrics or drop.
  3. `[Medium]` "from 4s to 2s" should state test sample and device conditions if available, or be marked `[TBD]` if unverified.

More Chinese, English, and bilingual examples are in [references/examples.md](skills/plaincraft/references/examples.md); actual model outputs from the 0.2.0 pilot are archived in [neon-r2-20261209.jsonl](evals/results/neon-r2-20261209.jsonl).

## Competitive positioning and practical tradeoffs

The table below summarizes design differences from **verified public snapshots** recorded in [research/competitive-review.md](research/competitive-review.md); it is not a quality ranking:

| Peer approach | Verified examples (snapshot status) | Observed focus | How Plaincraft differs |
| --- | --- | --- | --- |
| Pattern taxonomies & concise anti-slop | [humanizer](https://github.com/blader/humanizer), [Humanizer-zh](https://github.com/ai-zixun/humanizer-zh), [stop-slop](https://github.com/hardikpandya/stop-slop) (initial `SKILL.md` review; latter two ran as core-prompt arms in 0.2.0 pilot) | Style anti-pattern catalogs, before/after examples, or concise direct prose | Plaincraft places factual/baseline/commitment invariants, six scoped modes, and conflict handling ahead of style checklists, and allows clean prose to stay untouched |
| Semantic-obligation & rhetoric rules | [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) (`SKILL.md` blob `2ae34cb2`), [anti-slop-writing](https://github.com/adewale/anti-slop-writing) (`SKILL.md` blob `7bd4d9cb`) | Explicit scope/claim/quote binding; or paragraph logic and meaningful vs. decorative emphasis (`qu-ai-wei` default explanations can add short-text overhead) | Plaincraft adopts the general semantic-obligation and paragraph-logic principles in one concise bilingual skill, returns deliverable-only output by default, and pairs it with local diff/blinding scripts |
| Multi-stage long-form & domain tools | [writing-agent](https://github.com/dongbeixiaohuo/writing-agent) (`workflow-producer` inspected), [humanize-mba-text-skill](https://github.com/stephenlzc/humanize-mba-text-skill) (README located) | Multi-stage research/drafting/review/verification pipelines; or academic sentence-level review | Plaincraft remains single-pass and lightweight for everyday editing/review rather than a heavy multi-stage production pipeline |
| Adjacent / out-of-scope categories | Personal profiles (ambiguous `writing-style-skill`: `lout33` / `jzOcb` / `lovstudio`), persona tools ([nuwa-skill](https://github.com/alchaincyf/nuwa-skill)), UI taste ([taste-skill](https://github.com/Leonxlnx/taste-skill)), detectors/evasion (`De-AI-Prompt-Enhancer`, `aigc_text_detector`, `openai-detector`) | Author-authorized voice profiles, mental-model personas, visual design, or detector gaming | Different purpose; Plaincraft does not imitate third-party identities or optimize for detector evasion |

**Incomplete research coverage:** [competitive-review.md](research/competitive-review.md) tracks 40 raw entries across four lists with duplicates and ambiguous names, and full source inspection is still incomplete. [stop-slop-zh](https://github.com/y10reo/stop-slop-zh) and [shuorenhua](https://github.com/MrGeDiao/shuorenhua) returned 404 for `SKILL.md` on the source connector (kept incomplete); [agent-style](https://github.com/yzhao062/agent-style), [AIWriteX](https://github.com/iniwap/AIWriteX), [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode), and several unresolved names still await full source review. No multi-peer blinded human comparison has been completed yet.

**Practical tradeoffs**
- **Prompt budget vs. strong base models:** Loading `SKILL.md` and references uses extra input tokens (7,492 vs. 6,260 prompt tokens for baseline in the 0.2.0 Neon pilot). A strong base model alone is already competitive on simple one-sentence rewrites.
- **Restraint vs. stylistic boldness:** Strict fact, condition, and voice preservation can produce conservative edits and must guard against redundant disclaimers or unrequested notes (seen in pilot H04/H08; in the 0.4.0-rc benchmark, `V04-06` and `V04-09` still showed mild extra advice or an unrequested `[TBD]` line—see [v04-report.md](evals/results/v04-report.md)).
- **Single-pass skill vs. multi-stage pipelines:** Lower friction for everyday edits than multi-stage workflows like `writing-agent`, at the cost of no built-in web research, external fact verification, or publishing automation.
- **Advisory script limits:** `audit.py` is fast, local, read-only, and dependency-free, but inspects surface tokens only. Matching numbers cannot catch swapped entity–value pairs (`A=10, B=20` → `A=20, B=10`), inverted negation, paraphrased overclaims, or non-ISO dates.

## Verified capabilities vs. untested aspirations

| Category | Current status |
| --- | --- |
| **Verified locally** | 1. Independent local validation passed **56/56** automated unit tests (`test_audit.py`: 39, `test_blind_eval.py`: 17).<br>2. All **3 frozen SHA-256 candidate manifests** (`evals/heldout-candidates.sha256`, `evals/review-v03-candidates.sha256`, `evals/review-v04-candidates.sha256` [`508ac7d6...`]) passed verification; original frozen datasets and evaluation records remain untouched.<br>3. Completed a matched 3-arm `0.4.0-rc` benchmark (`baseline` vs. `0.3.0` vs. `0.4.0`) on frozen `evals/review-v04-candidates.jsonl`: official Gemini CLI `0.72.0` (`gemini-4-neon`), two 6-case calls per arm, full skills/reference context for `0.3.0` and `0.4.0` (none for `baseline`), generating all **36 outputs** (`evals/results/v04-neon-outputs.jsonl`), scored blind by `gemini-4-carbon` across **3 × 12 = 36 ratings** (`evals/results/v04-carbon-ratings.jsonl`, `v04-blind-key.jsonl`, `v04-summary.json`, [v04-report.md](evals/results/v04-report.md)). All three arms passed `12/12` on `facts_pass`; equal-weight 4-dimension means were `baseline` `4.6875`, `0.3.0` `4.6875`, `0.4.0` `4.7917` (`+0.104` vs. each comparator), paired case wins/ties/losses were **7/2/3** vs. `baseline` and **5/5/2** vs. `0.3.0`, and excluding ambiguous `V04-08` means were `baseline` `4.7727`, `0.3.0` `4.7955`, `0.4.0` `4.8636`.<br>4. Historical 0.2.0 12-case, four-arm, 48-output Gemini 4 Neon High pilot (`evals/results/neon-r2-20261209.jsonl`) archived and verified reblindable with `evals/blind_eval.py prepare`. |
| **Untested aspirations & gaps** | 1. **Evaluation boundaries:** 0.4.0 passed [Carbon release review](research/carbon-v04-final.md); these single-judge results are directional evidence, not established superiority.<br>2. **Author-created set & single model judge (not an untouched independent human test):** `review-v04-candidates.jsonl` was authored by the Neon candidate developer and judged by a single blinded model (`gemini-4-carbon`), so independent human ratings and multi-rater `agreement` remain unmeasured; `V04-08` has a Hanzi-vs-total-character ambiguity, identical `baseline`/`0.3.0` outputs on `V04-08` differed on `restraint` (`4` vs. `3`), and `0.4.0` showed concrete weaknesses on `V04-03`, `V04-05`, `V04-06`, and `V04-09` (see [v04-report.md](evals/results/v04-report.md)).<br>3. **Post-benchmark minor skill edits not re-run:** After generating the 36 outputs, only `SKILL.md` frontmatter (`translate`/`翻译`) and one example comparison in `references/examples.md` (`在 120ms 以下`) were edited; the benchmark was not re-run afterward.<br>4. **Dataset, peer, and cross-model breadth:** `review-v03-candidates.jsonl` (12 frozen cases) still has no model outcomes; no external peer skills were run on `review-v04-candidates.jsonl`; only one generator model family (`gemini-4-neon`) was tested; complete peer source auditing remains open. |

## Testing and evaluation

```sh
python3 -m unittest discover -s tests -v
shasum -a 256 -c evals/heldout-candidates.sha256 evals/review-v03-candidates.sha256 evals/review-v04-candidates.sha256
python3 skills/plaincraft/scripts/audit.py original.md revised.md
```

Prepare blinded files and summarize ratings (standard library only; see [evals/README.md](evals/README.md) for the mode-aware `facts_pass` rubric, symmetric reference-file loading rule, and `V04-08` scoring caveat):

```sh
python3 evals/blind_eval.py prepare evals/heldout-candidates.jsonl evals/results/neon-r2-20261209.jsonl /tmp/blind.jsonl /tmp/key.jsonl
python3 evals/blind_eval.py report evals/results/v04-blind-key.jsonl evals/results/v04-carbon-ratings.jsonl
python3 evals/blind_eval.py agreement /tmp/key.jsonl ratings.jsonl
```

`audit.py` flags text differences and candidate prose signals for review; it is not a fact verifier or AI authorship detector, and matching numbers alone cannot confirm entity–value binding. `blind_eval.py report` outputs fact-pass rates, failed case IDs, all-output means, and matched common fact-pass means (`mean_dimensions_common_fact_pass`) so subset differences do not distort comparisons. Post-benchmark skill disclosure: after freezing `review-v04-candidates.jsonl` and generating the 36 benchmark outputs, only `SKILL.md` frontmatter `description` (adding `translate`/`翻译`) and one example comparison in `examples.md` (`在 120ms 以下` preserving the comparison boundary) changed; core writing instructions remain unchanged. See the [0.4.0-rc benchmark report](evals/results/v04-report.md), [0.4.0-rc summary JSON](evals/results/v04-summary.json), [0.2.0 pilot report](evals/results/neon-r2-review.md), [0.2.0 raw outputs](evals/results/neon-r2-20261209.jsonl), [0.4.0 review report](research/review-v0.4.0.md), and [0.4.0-rc audit report](research/carbon-v04-review.md).

## Contributions and license

Issues with anonymized editing failures, expected behavior, and actual output are welcome. Do not submit credentials or private text without authorization. Plaincraft is not intended to evade AI detection, misrepresent authorship, or fabricate personal experiences.

Acknowledgments: public research into [Humanizer](https://github.com/blader/humanizer), [Humanizer-zh](https://github.com/ai-zixun/humanizer-zh), [Stop Slop](https://github.com/hardikpandya/stop-slop), and other open-source projects tracked in [research/competitive-review.md](research/competitive-review.md) informed design boundaries; Plaincraft's skill, examples, and code are independently written.

[MIT License](LICENSE) · [Changelog](CHANGELOG.md)
