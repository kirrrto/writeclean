# Competitive review — research in progress

This is not a leaderboard. A repository's claims, stars or examples are not independent evidence of writing quality. The 40 entries supplied in four lists include duplicates and ambiguous names; resolve canonical URLs before counting coverage. Record license, inspected source, revision, mechanism, strengths, failures, and test eligibility separately. Never copy an unlicensed prompt.

| Project | Verified source | Observed approach | Review status / next question |
|---|---|---|---|
| humanizer | https://github.com/blader/humanizer | pattern taxonomy plus before/after examples | high-star primary peer (`>10,000` GitHub threshold on 2026-12-09; public page snapshot `~78.5k` on 2026-12-09); initial `SKILL.md` + README (`86dc45f7`) review; test overediting and factual shifts |
| Humanizer-zh (op7418) | https://github.com/op7418/Humanizer-zh | Chinese editing skill with 31-checkpoint taxonomy, deliverable-only default, and fact/voice boundaries | high-star primary peer (`>10,000` GitHub threshold on 2026-12-09; Chinese community main comparator); README snapshot (`fc4d0389`) reviewed; full `SKILL.md` inspection pending |
| avoid-ai-writing | https://github.com/conorbronsdon/avoid-ai-writing | English multi-mode pattern audit/rewrite skill with bundled detector and voice profiles | high-star primary peer (`>5,000` GitHub threshold on 2026-12-09); README snapshot (`0e2d6399`) reviewed; full `SKILL.md` / script / license inspection pending |
| stop-slop | https://github.com/hardikpandya/stop-slop | concise direct prose and anti-patterns | high-star primary peer (`>500` GitHub threshold on 2026-12-09; public page snapshot `~19.4k` ~4 days prior); initial `SKILL.md` + README (`3c982562`) review (core-prompt arm in 0.2.0 pilot); test necessary repetition |
| unslop | https://github.com/theclaymethod/unslop | English editing skill with three Python stdlib scanners, preservation gates, and voice teach/mimic modes | high-star primary peer (`>1,000` GitHub threshold on 2026-12-09); README snapshot (`d634f4e1`) reviewed; full `SKILL.md` / script / license inspection pending |
| qu-ai-wei | https://github.com/LifelongLazyLearner/qu-ai-wei | Simplified-Chinese rewrite with explicit scope, claim logic, and quote-binding rules | high-star primary peer (`>1,000` GitHub threshold on 2026-12-09); `SKILL.md` blob `2ae34cb2dcf6c9bc39c44634c32181389b75684a` + README (`08e7bbc1`) inspected; assess short-text explanation overhead |
| Humanizer-zh (ai-zixun, secondary) | https://github.com/ai-zixun/humanizer-zh | Chinese adaptation | secondary reference (not in 2026-12-09 `>1,000` high-star query); initial `SKILL.md` review (core-prompt arm in historical 0.2.0 pilot); distinguish from `op7418/Humanizer-zh` |
| stop-slop-zh | https://github.com/y10reo/stop-slop-zh | reported scenario selection, structure, claims and evidence boundaries (search summary only, unverified) | incomplete: `SKILL.md` returned 404 on source connector (no pinned full source inspection); distinguish variants by owner |
| shuorenhua | https://github.com/MrGeDiao/shuorenhua | Chinese-first editing across scenarios (repository/changelog located only) | incomplete: `SKILL.md` returned 404 on source connector; full source inspection pending |
| anti-slop-writing | https://github.com/adewale/anti-slop-writing | paragraph relations, rhetorical structure, and meaningful vs. decorative emphasis | secondary reference (not in 2026-12-09 `>1,000` high-star query); `SKILL.md` blob `7bd4d9cb25c6ec1ac37ba0dbebab77d84a65e40d` inspected; test on formal prose and authentic rhetoric |
| writing-agent | https://github.com/dongbeixiaohuo/writing-agent | multi-stage long-form workflow (research, drafting, review, reader testing, fact check) | secondary reference (not in 2026-12-09 `>1,000` high-star query); `workflow-producer` entry inspected; test overhead for short tasks |
| agent-style | https://github.com/yzhao062/agent-style | technical prose rules | identified; full source inspection pending |
| taste-skill | https://github.com/Leonxlnx/taste-skill | primarily UI design taste | identified; adjacent/out-of-scope (not a direct text-editor benchmark) |
| humanize-mba-text-skill | https://github.com/stephenlzc/humanize-mba-text-skill | sentence-location review and academic writing conventions | README located; assess legitimate hedging and citations |
| writing-style-skill | ambiguous: `lout33/writing-style-skill`, `jzOcb/writing-style-skill`, `lovstudio/writing-style-skill` | author-authorized personal style profiles / corpus audit | ambiguous name across three repos; adjacent/out-of-scope for universal rewriting |
| nuwa-skill | https://github.com/alchaincyf/nuwa-skill | persona / mental-model profile generation | canonical source located; adjacent/out-of-scope (no third-party identity imitation) |
| De-AI-Prompt-Enhancer | https://github.com/OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL | detector-oriented prompt enhancement | located; adjacent/out-of-scope (detector gaming excluded from quality target) |
| AIGC_text_detector | https://github.com/yuchuantian/aigc_text_detector | AI text detection research | located; adjacent/out-of-scope (detector, not editor) |
| openai-detector | candidate https://github.com/promptslab/openai-detector (ambiguous name) | detector / classifier | candidate located; adjacent/out-of-scope (detector, not direct comparator) |
| AIWriteX | candidate https://github.com/iniwap/AIWriteX | content creation, formatting, and distribution ecosystem | candidate located; full source review pending |
| oh-story-claudecode | candidate https://github.com/qin1473692580-ux/oh-story-claudecode | genre-specific fiction workflow | candidate located; full source review pending |

Further unresolved names, not yet located or reviewed: ai-flavor-remover, chatgpt-comparison-detection, WRITING.md, humanize-text.

## Release gate
- No claim of superior quality without controlled apples-to-apples test; use same base model, source text, requested register and budget.
- Deduplicate repositories; distinguish editing skills from detectors, persona generators, and visual design tools. Assess writing quality, not ability to evade authorship detectors.
- Test unchanged clean text, factual and numerical invariants, uncertainty, quoted text, instructions embedded in source, ambiguity, legitimate parallelism, formal voice, English and Chinese, long and short artifacts. Record non-overediting, claim preservation, naturalness and usability separately.
- Blind randomize competing outputs; human review preferred. Model-only judgments provisional. Separate test cases from cases used to develop the skill and publish failures with results.
- Public release only after the comparative review and test report are complete; do not publish the prototype as final.

## Second source pass
- qu-ai-wei: inspected SKILL.md blob 2ae34cb2dcf6c9bc39c44634c32181389b75684a; strong explicit scope, claim logic and quote-binding rules. Default explanation can add overhead for short text. Incorporate the general principle of preserving semantic obligations, not its prompt verbatim.
- anti-slop-writing: inspected SKILL.md blob 7bd4d9cb25c6ec1ac37ba0dbebab77d84a65e40d; paragraph relations and meaningful vs decorative emphasis are useful. Test on formal prose and authentic rhetoric.
- writing-agent: inspected workflow-producer entry; separates research, drafting, editorial review, reader testing, fact verification; high workflow cost may be justified for long-form, not one-line edits.
- writing-style-skill: ambiguous names: https://github.com/lout33/writing-style-skill (personal profile), https://github.com/jzOcb/writing-style-skill (feedback-based personal profile), https://github.com/lovstudio/writing-style-skill (author corpus + local audit). Treat as optional author-authorized personalization, not universal rewriting.
- De-AI-Prompt-Enhancer: located https://github.com/OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL; issue history demonstrates detector-specific complaints, which are not a measure of writing quality and are excluded from our quality target.
- AIGC_text_detector: located https://github.com/yuchuantian/aigc_text_detector; detection research only, not directly comparable to an editor.
- Source connector returned 404 for y10reo/stop-slop-zh and MrGeDiao/shuorenhua SKILL.md; public search results are not a pinned full source inspection, so keep those rows incomplete.
- Further work: resolve all remaining canonical repositories and inspect license/source before any copying. No comparative output run yet.
- nuwa-skill: canonical source located https://github.com/alchaincyf/nuwa-skill ; persona/mental-model profile generation, not general text editing. No third-party identity imitation in Plaincraft.
- openai-detector: candidate https://github.com/promptslab/openai-detector ; detector/classifier, not direct comparator. Name ambiguous.
- AIWriteX: candidate https://github.com/iniwap/AIWriteX ; content creation, formatting, distribution ecosystem; source review pending.
- oh-story-claudecode: candidate https://github.com/qin1473692580-ux/oh-story-claudecode ; genre-specific fiction workflow; source review pending.

## Positioning summary vs. Plaincraft

Grouped design differences from verified public snapshots (not a quality ranking; stars indicate adoption, not empirical writing quality). Primary comparators follow the six high-star direct peers verified via GitHub search thresholds on 2026-12-09 (see [ux-discoverability.md](ux-discoverability.md)); dated search thresholds (`>10,000`, `>5,000`, `>1,000`, `>500`) and rounded page snapshots (`~78.5k`, `~19.4k`) are not exact live counts.

| Comparator tier / direction | Verified examples (snapshot status) | Observed focus | How Plaincraft differs |
| --- | --- | --- | --- |
| **Primary high-star English peers** | `blader/humanizer` (`>10,000` threshold / `~78.5k` snapshot 2026-12-09), `conorbronsdon/avoid-ai-writing` (`>5,000`), `hardikpandya/stop-slop` (`>500` threshold / `~19.4k` ~4 days prior), `theclaymethod/unslop` (`>1,000`) | English anti-slop pattern catalogs, concise prose rules, bundled detectors/scanners, or voice `teach`/`mimic` profiles | Covers Chinese, English, and bilingual deliverables across six scoped modes (including review-only, draft, and translate), keeps a compact model-agnostic skill without voice-cloning or heavy detector dependencies, and pairs with read-only `audit.py` |
| **Primary high-star Chinese peers** | `op7418/Humanizer-zh` (`>10,000` threshold 2026-12-09; main Chinese comparator), `LifelongLazyLearner/qu-ai-wei` (`>1,000` threshold 2026-12-09) | Chinese-only editing with fact/voice boundaries (`op7418/Humanizer-zh` defaults to final prose; `qu-ai-wei` adds structured scope/claim/quote checks with multi-part default reports) | Supports Chinese, English, and bilingual writing + translation + review-only + drafting in one concise skill, returns deliverable-only output by default, and includes local bilingual diff/blinding scripts |
| **Secondary / lower-star references** *(not in 2026-12-09 `>1,000` query)* | `ai-zixun/humanizer-zh` (historical 0.2.0 pilot arm), `adewale/anti-slop-writing` (`SKILL.md` blob `7bd4d9cb`), `dongbeixiaohuo/writing-agent` (`workflow-producer` inspected), `stephenlzc/humanize-mba-text-skill` (README located) | Chinese adaptation, paragraph-rhetoric guidance, multi-stage long-form research/publishing pipelines, or academic sentence review | Kept as secondary design references rather than primary high-star benchmarks; Plaincraft stays lightweight and single-pass rather than replacing multi-stage research/publishing workflows |
| **Adjacent / out-of-scope categories** | Personal style profiles (`writing-style-skill`: `lout33` / `jzOcb` / `lovstudio`), persona tools (`alchaincyf/nuwa-skill`), UI taste (`Leonxlnx/taste-skill`), detectors/evasion (`De-AI-Prompt-Enhancer`, `aigc_text_detector`, `openai-detector`) | Author-authorized voice profiles, mental-model personas, visual design, or detector gaming | Different goal; Plaincraft does not imitate third-party identities or optimize for AI-detector evasion |

Key practical tradeoffs relative to peers and unassisted base models:
- **Prompt budget vs. strong base models:** Loading `SKILL.md` and references adds input tokens (`7,492` vs. `6,260` baseline tokens in the 0.2.0 pilot); strong base models already set a high bar on simple one-sentence rewrites.
- **Restraint vs. stylistic boldness:** Strict fact, condition, and voice preservation can produce conservative edits and must guard against redundant disclaimers or unrequested notes (observed in pilot H04/H08 and `0.4.0-rc` `V04-06`/`V04-09`).
- **Single-pass skill vs. multi-stage pipelines:** Lower friction for everyday edits than multi-stage tools like `writing-agent`, with no built-in web research, external fact verification, or publishing automation.
- **Advisory script limits:** `skills/plaincraft/scripts/audit.py` is fast, local, read-only, and zero-dependency, but inspects surface tokens only (cannot detect entity–value swaps, reversed negation, paraphrased overclaims, or non-ISO dates).
