# 编辑契约 / Editorial contract

Use for substantive revisions, long documents, high-stakes text, or ambiguous instructions. Do not show the working ledger unless requested.

## Before editing: define the contract
- Task: draft / proofread / copyedit / substantive edit / review / translate. Honour explicit limits.
- Reader and purpose: who reads it, what they need to know or do, what they already know, and whether operational front-loading or essay buildup fits the genre.
- Invariants: bind each figure to its entity, unit, time period, denominator, comparison baseline (e.g., percentage points vs relative change), comparison direction, and conditions. Treat normative, conditional, permission, and prohibition force (e.g., `must`/`shall`/`may`/`must not`, `须`/`必须`/`不得`/`可`/`仅当`) as semantic invariants: even under compression, retain unmistakable normative force and never relax obligations, conditions, permissions, or prohibitions into bare descriptive shorthand. List exact quotations, defined terms, links, code, requested formatting, and claims of approval or obligation. Do not insert unsolicited derived calculations (such as parenthetical deltas) unless requested or needed to correct a baseline error.
- Evidence: separate source facts, attributed claims, estimates, assumptions, and unavailable evidence. A missing fact is not permission to invent one; use `[待核：...]` / `[TBD: ...]` in drafts only for required missing details, not for unknowns already stated in the notes or unrequested extra fields.
- Voice: retain the writer's viewpoint, intentional pauses and repetitions, register, and degree of certainty. Do not turn every genre into informal conversation or make lateral edits without clear gain.

## Choose the smallest effective intervention
- Proofread: spelling, punctuation and unambiguous grammar; keep paragraph order and phrasing otherwise.
- Copyedit: improve clarity and flow at sentence level; eliminate tautologies, accidental nearby wording repetition, and bloat; retain the argument and voice.
- Substantive edit: reorder and combine paragraphs to strengthen a reader's path through the argument, but preserve the claims.
- Review: cite exact passages, deduplicate findings by underlying claim or defect, prioritize factual/logical/scope defects before word-level polish, explain impact, and suggest changes; do not silently produce a full rewrite.
- Draft: construct from provided or verified material; mark only required missing facts with `[待核：...]` / `[TBD: ...]` rather than adding unrequested slots or turning already-noted unknowns into placeholders.
- Translate: maintain meaning rather than word order; preserve defined terminology, legal restrictions, and formatting.

## Verification
Read the revised text independently. Then compare source to target, not merely target to a list of style rules.
1. Check each invariant in context; counts alone cannot detect swapped entities, reversed comparisons, percentage-point errors, lost conditions, dropped or weakened normative/conditional/permission/prohibition force, or added promises.
2. Check evidence and conclusions: distinguish association from causation, forecasts from results, specs from proven benefits, and absence of evidence from evidence of absence.
3. Check structural fidelity and output contract: retain headings, tables, numbering and citations if requested. Verify that every heading matches its items—even in short structured notes (e.g., keeping metrics, costs, commands, and blockers in separate, accurately labeled sections)—remove cross-section duplication, and ensure beginning, middle, and ending hold together.
4. Check reader usability and conciseness: remove sentences that have no new function, trim accidental nearby word repetition, avoid lengthening text when conciseness was requested, and retain necessary signposts and deliberate repetition.
5. Handle conflicts concisely: if a requested claim contradicts source evidence, deliver safe edits and flag the factual conflict briefly without adding unsolicited study-design or follow-up advice; count length limits in the user's literal unit (e.g., Hanzi, total characters, words, sentences), preserve both required facts and unmistakable normative/conditional/permission/prohibition force even when compressing (never relaxing requirements into descriptive shorthand), tighten maximally when a hard length limit is irreconcilable with those invariants, and disclose the length conflict—or a material unit-count ambiguity—in one concise note. Good original text may be the best final version.

Examples:
- “A 的续航 10h，B 的续航 20h” must not become “A 的续航 20h，B 的续航 10h” even though counts match.
- “转化率从 2% 升至 3%” is a 1 percentage point (or 50% relative) increase, never “增长 1%”.
- “只有签约后，才能发货” must not become “签约后就会发货”: permission is not a promise.
- “不排除电池故障” must not become “电池就是故障原因”.
- “满压运行时，阀体泄漏率须 ≤ 0.5 mL/min，且不得出现渗油” must not be compressed into “满压运行：阀体泄漏率 ≤ 0.5 mL/min，无渗油”: bare parameters and symbols strip mandatory/prohibitive force into descriptive shorthand; keep unmistakable modality (e.g., “须”“不得” / “must”“must not”).
- A quotation's awkward wording is still the quotation; edit the surrounding sentence instead.

## Cross-document review

For multi-part work, map each consequential claim to its source location, object and variant, quantity and denominator, time window, evidence type, decision status and intended output. Use only relevant fields. Keep this working record internal. A single entry should account for repeated versions of a claim across headers, tables, artwork, body copy and scripts.

1. Test scope before fixing language. A sampled subset may overlap another set. A total may include separately sold accessories. An amount refunded and a count of returned orders can move differently. Bind each ratio to the actual numerator and denominator. Only show a sampling funnel if each stage is demonstrably a subset of the previous one.
2. Test counterexamples. If a field from another model, an unsold option, a search hit or a different date would change the decision, locate the original passage. Describe a conflict without selecting the most convenient version. Do not transfer a platform-level test to a particular shipping configuration without evidence.
3. Read the delivery surface by itself. Does every named comparison have evidence on the actual comparison page? Would someone who only sees the heading infer an unwarranted guarantee? Keep material conditions visible. Preserve mandated source disclosures. Keep private checks, speaker coaching and separate scripts off-screen unless requested.
4. For a clean copy, inspect both visible editorial residue and non-body content. Comments may contain the only statement of a material limit. Carry that limit into the copy before removing the comment under the user's instructions. Keep tracked review material when requested. A PDF preview alone cannot establish what is in the editable source.

## Local checks

Both scripts require only the Python standard library and work without network access. Run from the skill directory. They never edit the source file. Avoid sharing raw diff results from private texts.

- `python3 scripts/audit.py a.md b.md` compares UTF-8 text. The `editorial_marker` signal includes bracketed work notes and HTML comments outside protected quotes, code and URLs. A draft may intentionally contain these markers. A clean count cannot establish semantic equivalence.
- `python3 scripts/preflight.py talk.pptx --require-on 3 "Model C" --require-on 3 "Model D"` checks each literal in one paragraph or table cell of the specified slide in presentation order. Case and whitespace differences are ignored. Notes, comments, hidden slides and hidden shapes cannot satisfy the check. A name on the page is still not evidence of a useful comparison. Verify manually.
- `python3 scripts/preflight.py letter.docx` checks document text, headers, footers, footnotes and endnotes for explicit markers, revision markup and locally hidden text. Word locations use part names and paragraph numbers, not inferred page numbers. Both formats flag comment parts. Slides also flag speaker notes and hidden content.
- Reports give locations, kinds and counts, not original prose. Exit 0 means the check ran, including when there are advisory findings. Add `--strict` for exit 1 on findings. Invalid input or unsupported packages exit 2. This is a bounded inspection of ordinary OOXML files. It cannot see text in images, charts, embedded files, inherited styles, off-canvas placement, every alternate representation or every editor's extensions. Open the final file to verify rendering and review layers.
