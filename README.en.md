# Plaincraft · 素文

English · [简体中文](README.md)

**Make writing clear, trustworthy, and distinctive.**

Current version: 0.3.0. Stronger semantic preservation, scoped editing, local audits and evaluation integrity.

Plaincraft is an open-source Agent Skill for writing and editing Chinese, English, and bilingual documents: articles, reports, business correspondence, product copy, and technical explanations. It is not a conversational persona or a model-specific service.

## Why Plaincraft?

Mechanical prose is a symptom. Losing facts, commitments, causal limitations, or the author's perspective is a more serious editing failure. Plaincraft prioritizes those invariants over superficial style changes, and allows good sentences to remain untouched.

| Capability | Approach |
| --- | --- |
| Fact preservation | Protect figures, units, dates, quotations, code, scope, negation, causality, and commitments |
| Proportionate editing | Distinguish copyediting, substantive editing, review, and drafting; preserve what works |
| Genre awareness | Adapt structure, rhythm, and register to audience and purpose |
| Final review | Compare source and revision, with an optional local audit script |
| Reproducible evaluation | Publish actual model outputs and limitations, not authorship-detector scores |

## Installation

Download or clone the repository. Copy the entire [skills/plaincraft](skills/plaincraft) folder into the skill directory of a client supporting Agent Skills, preserving its internal layout. For Codex, for example, this may be a project's `.agents/skills/plaincraft` directory or the client's skill installation feature.

```sh
git clone https://github.com/kirrrto/plaincraft.git
mkdir -p .agents/skills
cp -R plaincraft/skills/plaincraft .agents/skills/
```

Run these commands from your target project's root. Windows users can copy the folder in File Explorer. If your client does not support Agent Skills, provide [SKILL.md](skills/plaincraft/SKILL.md) and relevant reference files as editing context. The optional audit script requires Python 3 and no third-party packages.

## Usage

- Use plaincraft to lightly edit this email, preserving deadlines, conditions, and commitments.
- Use plaincraft to edit this market report substantially, keeping all data, evidence, and uncertainty while improving paragraph flow.
- Review this product copy with plaincraft. Flag unsupported performance claims; do not invent data.

### Example

Source: The prototype ran for 45 minutes at 25°C on medium power. Low-temperature runtime has not yet been tested.

Overstatement: Up to 45 minutes of runtime in any weather.

Plaincraft revision: At 25°C and medium power, the prototype ran for 45 minutes. Low-temperature runtime remains untested.

Additional Chinese examples are in [references/examples.md](skills/plaincraft/references/examples.md).

## Testing and evaluation

```sh
python3 -m unittest discover -s tests -v
python3 skills/plaincraft/scripts/audit.py original.md revised.md
```

The audit script flags text changes for review; it is not a fact verifier or AI authorship detector. The 0.2.0 rules were informed by a real 12-case, four-arm pilot with 48 outputs (Gemini 4 Neon High), comparing core prompts for Plaincraft, Humanizer-zh, Stop Slop, and an unassisted baseline under the same model and tasks. This small pilot has no independent human blind ratings and does not establish superiority. Read the [evaluation report](evals/results/neon-r2-review.md) and [raw outputs](evals/results/neon-r2-20261209.jsonl).

Version 0.3.0 adds 12 targeted evaluation candidates (not yet run with models) and 28 automated code tests. Matching numbers alone cannot establish that values are attached to the correct entities.

## Layout

- `skills/plaincraft/SKILL.md`: core skill
- `skills/plaincraft/references/`: genre guidance and examples
- `skills/plaincraft/scripts/audit.py`: local difference audit
- `tests/`: automated code tests
- `evals/`: pilot inputs, outputs, and blinded evaluation helper
- `research/`: public project research notes

## Contributions and license

Issues with anonymized editing failures, expected behavior and actual output are welcome. Do not submit credentials or private text without authorization. Plaincraft is not intended to evade AI detection, misrepresent authorship, or fabricate personal experiences.

Acknowledgments: public research into [Humanizer](https://github.com/blader/humanizer), [Humanizer-zh](https://github.com/ai-zixun/humanizer-zh), [Stop Slop](https://github.com/hardikpandya/stop-slop) and other projects informed the independently written skill, examples, and code.

[MIT License](LICENSE) · [Changelog](CHANGELOG.md)
