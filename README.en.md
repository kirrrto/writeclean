# WriteClean · 素文

[简体中文](README.zh-CN.md) · English

**Write for the reader. Keep the facts, qualifications and the author's voice.**

WriteClean (`v0.5.0`) is a bilingual Agent Skill for Chinese, English and mixed-language deliverables. It supports proofreading, copyediting, substantive editing, review only, drafting from source material and translation. It works with the host model.

## What changed

A proposal names two comparison products. Its comparison table covers one of them. The second appears only in a later test plan. A search of the whole deck finds both names, yet the reader cannot compare the options.

The new guidance checks **the comparison page itself**. Match each variant, measure and test condition to its evidence. When a comparison is incomplete, state what remains unknown. Keep material conditions visible on the slide. Use the separate script to explain the decision. Put source locations, evidence and proposed fixes in the review memo. Preserve the original on review-only tasks.

### Actual output

[Synthetic case W05-09](evals/review-v05-candidates.jsonl) asks for a two-sentence customer notice. A work note suggests sounding conclusive even though only a sample was checked.

> Invoice export is available again for EU workspaces. We found no duplicate rows in the 12 files we checked, but we haven’t reviewed any other files.

[Compare both versions](evals/results/v05/outputs.jsonl) · [Methods and limits](evals/results/v05/README.md)

## Install and use

Copy the entire [`skills/writeclean/`](skills/writeclean/) folder into your host's skills directory. Keep `SKILL.md`, `references/` and `scripts/` together. You can copy the folder directly on Windows. For a fresh project installation, run the following commands.

```sh
git clone https://github.com/kirrrto/writeclean.git
mkdir -p .agents/skills
cp -R writeclean/skills/writeclean .agents/skills/
```

Use `$writeclean` where supported or name the skill in the request. If your host lacks skill discovery, supply [SKILL.md](skills/writeclean/SKILL.md) and the relevant [references](skills/writeclean/references/) directly.

```text
Use writeclean for review only. Prioritize issues that affect the decision. Give the location, evidence and smallest useful fix.
Use writeclean to copyedit this customer notice. Keep the tone, dates and scope of every commitment.
Use writeclean to draft slide copy and a separate talk track. Include the mock Q&A in the talk track.
Use writeclean to translate this policy into English. Preserve exceptions, prohibitions and literal commands.
```

## Optional offline checks

Both read-only scripts use the Python 3.8+ standard library. Run them from the repository root.

```sh
python3 skills/writeclean/scripts/audit.py original.md revised.md
python3 skills/writeclean/scripts/preflight.py deck.pptx --require-on 4 "Model A" --require-on 4 "Model B" --strict
python3 skills/writeclean/scripts/preflight.py memo.docx
```

- [audit.py](skills/writeclean/scripts/audit.py) compares numbers, units, URLs, quotations and code, and flags explicit editorial markers. The diff may contain original text. Keep it private.
- [preflight.py](skills/writeclean/scripts/preflight.py) checks for common comments, hidden content, speaker notes, tracked Word revisions and explicit work markers. It can check for required text on individual slides. The report lists locations, categories and counts without echoing prose or search terms. A completed scan exits 0 by default. With `--strict`, findings exit 1. Invalid input exits 2.

A match only establishes that the characters appear. These checks cannot tie numbers to the right products or read text in pictures. Open the final file to check the layout and meaning. See [scope and limitations](skills/writeclean/references/editorial-contract.md#local-checks).

## Evidence and limits

The same model processed 12 synthetic cases with each version. The new skill also ran on 14 earlier cases. The release includes 78 automated tests and five case-set checksums. We ran each version once, without independent blind scoring or cross-client activation tests. Previous scores apply only to the versions tested.

WriteClean is for written deliverables. It cannot verify facts, grant legal approval or authorize publication. Do not use it for impersonation, fabricating experience or evading AI detectors. For issues and contributions, use synthetic or authorized public examples. Keep credentials, private keys and confidential drafts out of public reports.

[Evaluation history](evals/README.md) · [Changelog](CHANGELOG.md) · [Peer research](research/competitive-review.md) · [MIT License](LICENSE)
