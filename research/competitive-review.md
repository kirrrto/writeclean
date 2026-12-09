# Competitive review — research in progress

This is not a leaderboard. A repository's claims, stars or examples are not independent evidence of writing quality. The 40 entries supplied in four lists include duplicates and ambiguous names; resolve canonical URLs before counting coverage. Record license, inspected source, revision, mechanism, strengths, failures, and test eligibility separately. Never copy an unlicensed prompt.

| Project | Verified source | Observed approach | Review status / next question |
|---|---|---|---|
| humanizer | https://github.com/blader/humanizer | pattern taxonomy plus before/after examples | initial SKILL review; test overediting and factual shifts |
| Humanizer-zh | https://github.com/ai-zixun/humanizer-zh | Chinese adaptation | initial SKILL review; check localization and register |
| stop-slop | https://github.com/hardikpandya/stop-slop | concise direct prose and anti-patterns | initial SKILL review; test necessary repetition |
| stop-slop-zh | https://github.com/y10reo/stop-slop-zh | scenario selection, structure, claims and evidence boundaries | README/SKILL examined; distinguish variants by owner |
| shuorenhua | https://github.com/MrGeDiao/shuorenhua | Chinese-first editing across scenarios | repository and changelog located; inspect precision and scope |
| qu-ai-wei | https://github.com/LifelongLazyLearner/qu-ai-wei | Chinese rewrite retaining meaning, formality and source voice | README located; inspect operational rules |
| anti-slop-writing | https://github.com/adewale/anti-slop-writing | rhetorical structure, evidence, genre and useful exceptions | skill located; assess against legitimate rhetoric |
| writing-agent | https://github.com/dongbeixiaohuo/writing-agent | multi-stage long-form workflow | workflow-producer located; test overhead for short tasks |
| agent-style | https://github.com/yzhao062/agent-style | technical prose rules | identified; inspect source before judging |
| taste-skill | https://github.com/Leonxlnx/taste-skill | primarily UI design taste | identified; classify as adjacent, not direct text-editor benchmark |
| humanize-mba-text-skill | https://github.com/stephenlzc/humanize-mba-text-skill | sentence-location review and academic writing conventions | README located; assess legitimate hedging and citations |

Further names to resolve, not yet reviewed: ai-flavor-remover, nuwa-skill, writing-style-skill, ai-flavor-remover, chatgpt-comparison-detection, AIGC_text_detector, openai-detector, WRITING.md, De-AI-Prompt-Enhancer, humanize-text, oh-story-claudecode, AIWriteX.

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
