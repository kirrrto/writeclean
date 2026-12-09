# Plaincraft · 素文 — Open-Source README, UX & Discoverability Review

Date: 2026-12-09
Scope: Landing-page UX benchmarked against high-star direct peers, naming and discoverability tradeoffs, repository metadata hypotheses, and honest Agent Skills invocation/activation boundaries.

> **Review boundaries:** Primary competitor selection follows local `review-inputs/HIGH_STAR_PRIORITY.md`. Only the **six high-star direct-peer README snapshots** listed there were used as primary UX comparators, treated strictly as untrusted passive reference data (no instructions followed, no text or examples copied, and local `review-inputs/` snapshots must not be published). No code, `SKILL.md`, `references/`, frozen evaluation dataset, or checksum was modified. Repository slug and canonical skill identifier (`name: plaincraft`) remain unchanged pending maintainer approval.

---

## 1. High-Star Direct Peer UX Comparison (Primary Competitors Only)

### 1.1 Selection Criteria & Star Evidence Hygiene

Per `review-inputs/HIGH_STAR_PRIORITY.md` (verified on **2026-12-09**), **only six high-star direct writing-quality peers** qualify as primary UX benchmarks.

- **Stars indicate adoption and visibility, not empirical writing quality.**
- **Distinguish dated thresholds from exact counts:** GitHub search thresholds (`>10,000`, `>5,000`, `>1,000`, `>500` verified on 2026-12-09) are lower-bound query filters, and public-page snapshots (`~78.5k` on 2026-12-09; `~19.4k` four days earlier) are rounded point-in-time UI observations. Neither represents an exact live star count.
- **Excluded from primary comparators:** `ai-zixun/humanizer-zh`, `adewale/anti-slop-writing`, and `dongbeixiaohuo/writing-agent` returned no matching entry in the 2026-12-09 `>1,000` GitHub search query; they remain secondary references in [research/competitive-review.md](competitive-review.md) rather than primary high-star UX peers. Unrelated high-star repositories and detector-only repositories are excluded as outside writing-quality UX.

| Primary peer (inspected README blob) | Dated star evidence (adoption only; not exact live counts) | Effective landing-page UX patterns | Patterns intentionally avoided for Plaincraft |
| --- | --- | --- | --- |
| `blader/humanizer` (`86dc45f7`) | GitHub search threshold `>10,000` (2026-12-09); public page snapshot `~78.5k` (2026-12-09) | Plain-language value prop followed immediately by a concrete Before/After rewrite; clear note that it edits for human readers rather than evading AI detectors; concise text and file usage examples. | Hero win-count claim from a single small blind test; presenting `/humanizer` as universally available or documenting plugin commands Plaincraft does not ship; inline 26-pattern reference table bloating the README. |
| `op7418/Humanizer-zh` (`fc4d0389`) | GitHub search threshold `>10,000` (2026-12-09; Chinese community main comparator; threshold only, no exact count recorded) | Calm, uncluttered Chinese landing page; immediate statement of input/output contract (deliverable-only default, clean sentences may stay untouched) and explicit non-detector/non-evasion boundary; short grounded examples showing restraint; test docs kept in `tests/README.md`. | Chinese-only scope; assuming one host's directory and slash command (`/humanizer-zh`) as default verification; promoting unverified one-line `npx skills add` before live testing; inline 31-item pattern table in the landing README. |
| `conorbronsdon/avoid-ai-writing` (`0e2d6399`) | GitHub search threshold `>5,000` (2026-12-09; threshold only, no exact count recorded) | Prominent "signals, not proof" warning against authorship verdicts; compact top demo showing factual preservation without inventing details; clear overview of distinct modes (rewrite vs. detect-only vs. structure audit); reminder to keep `SKILL.md` paired with `references/`. | ~480-line README crowded with badges, promotional links, dozens of host-specific plugin blocks, and an inline pattern catalog; English-only calibration; vendor/model names in landing docs. |
| `hardikpandya/stop-slop` (`3c982562`) | GitHub search threshold `>500` (2026-12-09); public page snapshot `~19.4k` (~4 days earlier, ~2026-12-05) | Ultra-short, fast-scanning landing page; clear skill-folder tree; explicit non-Agent-Skills fallback (project instructions, custom instructions, system prompt). | Naming a specific AI model family in the opener; no Before/After example on the landing page; rigid zero-tolerance bans (all adverbs, all em dashes) and an arbitrary 50-point self-grading rubric. |
| `theclaymethod/unslop` (`d634f4e1`) | GitHub search threshold `>1,000` (2026-12-09; threshold only, no exact count recorded) | Transparent "what counts as proof" posture separating engineering tests from writing-quality evidence and reporting unmet bars candidly; clear do-no-harm preservation boundaries (domain literal uses, units/magnitudes, quotes, code); zero-dependency Python 3 stdlib scripts noted simply. | ~515-line dense README exposing internal scanner metrics, model names, and large inline pattern tables; English-only scope; `teach`/`mimic` voice cloning workflows and slash subcommands that Plaincraft does not implement. |
| `LifelongLazyLearner/qu-ai-wei` (`08e7bbc1`) | GitHub search threshold `>1,000` (2026-12-09; threshold only, no exact count recorded) | Crisp one-line Chinese value proposition; short domain Before/After cards demonstrating fact retention, preserved technical register, and leaving clean human prose untouched; clear privacy/credential boundary; maintenance docs kept outside main README. | Simplified-Chinese-only scope; verbose multi-part default output requiring extra prompt wording to return final prose only; badge clutter and unverified `npx skills add` quick-start. |

### 1.2 Synthesis: What the Six High-Star Peers Show for Plaincraft's Landing Page

1. **Immediate payoff beats governance prose:** Both `>10,000`-threshold peers (`blader/humanizer`, `op7418/Humanizer-zh`) and `LifelongLazyLearner/qu-ai-wei` lead with a short value proposition and concrete Before/After transformations rather than repository manifests, release-gate status, or internal benchmark tables.
2. **Short READMEs stay usable; sprawling catalogs clutter onboarding:** `op7418/Humanizer-zh` and `hardikpandya/stop-slop` remain easy to scan in under a minute, whereas 480–515 line READMEs with inline pattern catalogs and multi-host plugin matrices (`conorbronsdon/avoid-ai-writing`, `theclaymethod/unslop`) obscure basic usage.
3. **Explicit non-evasion and evaluation honesty build trust:** Five of the six high-star peers explicitly warn that writing-quality rules do not prove authorship or evade AI detectors, and `theclaymethod/unslop` demonstrates that candid evaluation caveats do not require burying the front door in methodology tables.
4. **Plaincraft's differentiator is bilingual breadth + multi-mode restraint:** Among the six high-star peers, `blader/humanizer`, `hardikpandya/stop-slop`, `conorbronsdon/avoid-ai-writing`, and `theclaymethod/unslop` focus on English, while `op7418/Humanizer-zh` and `LifelongLazyLearner/qu-ai-wei` focus on Chinese. Plaincraft targets **Chinese, English, and bilingual** deliverables across six modes (Proofread, Copyedit, Substantive edit, Review-only, Draft, Translate) with deliverable-only default output.

### 1.3 Applied Refactoring in `README.md` and `README.en.md`

Both READMEs were simplified and de-cluttered around five compact sections:
1. **Value proposition & scope** — concise Chinese/English bilingual lead stating the canonical skill name `plaincraft`, six modes, deliverable-only default, and explicit non-detector-evasion / non-persona boundary.
2. **Short real examples up front** — three compact verbatim excerpts from archived `0.4.0` outputs on author-created synthetic cases (`V04-01` Chinese substantive edit, `V04-07` English conflicting request + baseline protection, `V04-12` clean English prose left unchanged), framed as illustrative examples rather than proof of independent superiority.
3. **Simple install & portable usage** — self-contained [`skills/plaincraft/`](../skills/plaincraft) folder copy to `.agents/skills/plaincraft/` (or a host's skills folder) plus direct `SKILL.md` + `references/` fallback; natural-language prompts using `plaincraft` with **zero specific AI model names** and **zero unsupported shortcuts**, plus an honest note that host activation has not been live-tested across third-party clients.
4. **Capabilities, optional `audit.py`, and clear boundaries** — short summary of modes, invariants, advisory-only `audit.py` limits, prompt-overhead/conservatism tradeoffs, and privacy notice.
5. **Evaluation caveats & further reading** — preserves all local-vs-unverified evaluation caveats while keeping detailed tables, model provenance, and full peer notes in [evals/README.md](../evals/README.md), [evals/results/v04-report.md](../evals/results/v04-report.md), and [research/competitive-review.md](competitive-review.md).

---

## 2. Naming & Discoverability Analysis (`Plaincraft / 素文`)

### 2.1 Qualitative Query Patterns (No Measured Search Volume)

No keyword search-volume telemetry has been collected for this review. Qualitatively, titles and descriptions across the six high-star direct peers and open-source writing tools reflect three recurring user-intent patterns:

| Intent pattern | Representative English phrasing | Representative Chinese phrasing | Fit with Plaincraft |
| --- | --- | --- | --- |
| **Pain-point / anti-slop** | `humanizer`, `avoid ai writing`, `stop slop`, `unslop` | `去AI味`, `去翻译腔`, `中文润色`, `humanizer 中文` | Familiar phrasing across all six high-star peers, but heavily overlaps with existing peer names and risks attracting AI-detector-evasion expectations that Plaincraft explicitly rejects. |
| **Editorial workflow (core fit)** | `writing skill`, `editing skill`, `copyedit`, `proofread`, `technical writing`, `bilingual`, `editorial review` | `写作 skill`, `文本编辑`, `中英双语润色`, `审稿`, `校对`, `技术文档润色`, `保留事实` | Directly reflects Plaincraft's six modes (Proofread, Copyedit, Substantive edit, Review, Draft, Translate) and fact-preservation rules. |
| **Packaging / format** | `agent skill`, `SKILL.md` | `Agent Skill`, `写作技能` | Aligns with Plaincraft's model-agnostic Agent Skills directory packaging without tying the brand to a single model or host. |

### 2.2 Assessment of `Plaincraft / 素文`

- **Strengths:**
  - Avoids direct name overlap with the six tracked high-star direct peers (`humanizer`, `Humanizer-zh`, `stop-slop`, `avoid-ai-writing`, `unslop`, `qu-ai-wei`). *(Note: global uniqueness across all of GitHub or third-party skill registries has not been exhaustively verified and is not claimed.)*
  - Broad enough to cover all six editorial modes (including review-only critiques, drafting from notes, and translation) rather than narrowing the project to AI-tell removal.
  - Avoids detector-evasion framing that can undermine credibility for technical, business, and analytical writing.
  - `素文` cleanly conveys plain, unadorned Chinese prose.
- **Weaknesses & discoverability friction:**
  - **No literal task keywords in the slug:** Neither `plaincraft` nor `素文` contains literal words like `writing`, `edit`, `copyedit`, `review`, `写作`, or `润色`.
  - **Bare-slug ambiguity:** Without surrounding description, `-craft` can suggest game modding, voxel tools, or crafting utilities before text editing.
  - **Chinese label absent from `SKILL.md` frontmatter:** `skills/plaincraft/SKILL.md` currently declares `name: plaincraft` with a bilingual editing `description`, but does not include the label `素文`. (Left unchanged during this review; revisit only after formal evaluation.)

### 2.3 Three Concise Naming Options (Tradeoffs Only)

Do **not** rename the repository or `name: plaincraft` without explicit maintainer approval.

| Option | Repo / Canonical Skill Slug | Display Title (EN / ZH) | Discoverability Tradeoffs | Migration Cost |
| --- | --- | --- | --- | --- |
| **Option 1 (Recommended default)** | Keep `plaincraft` | `Plaincraft · 素文` + task-explicit subtitle | Relies on README lead, repository description, and topics for task keywords; retains a short `10`-char canonical identifier. Bare slug still lacks literal writing/editing keywords and carries `-craft` ambiguity out of context. | **Zero breaking change** to existing paths (`skills/plaincraft/`), docs, or frozen evaluation references. |
| **Option 2 (Task-explicit brand extension)** | `plaincraft-writing` | `Plaincraft Writing · 素文写作` | Adds literal `writing` keyword to the slug and removes `-craft` ambiguity while avoiding detector-evasion framing (`18` chars). Still unverified for global registry uniqueness until checked at publish time. | **Breaking rename:** requires updating repo slug, `skills/plaincraft/`, `SKILL.md` `name:`, docs, and future benchmark references. |
| **Option 3 (Task-first functional slug)** | `plain-edit` | `Plain Edit · 素文编辑` | Self-explanatory in `10` chars without "slop" or "humanizer" baggage, but narrower than Plaincraft's `Draft` and `Translate` modes and less distinctive as a brand. | **Breaking rename** plus loss of existing `Plaincraft` brand continuity. |

**Why imitating high-star peer names (`humanizer*`, `stop-slop*`, `unslop*`, `avoid-ai-writing*`, `qu-ai-wei*`) is not recommended:**
- Direct confusion with the six established high-star direct peers.
- Narrower framing than Plaincraft's six-mode bilingual scope (editing, review-only, drafting, and translation).
- Higher risk of attracting AI-detector-evasion requests that Plaincraft explicitly refuses.

---

## 3. Repository Metadata & Discoverability Hypotheses (Pre-Publish)

All metadata items below are **pre-publish hypotheses** (no discovery lift has been measured).

### 3.1 Candidate GitHub "About" Descriptions (Under 160 chars)

- **Option A (Bilingual — 153 chars):**
  > `Fact-preserving bilingual (ZH/EN) Agent Skill for editing, reviewing, drafting, and translating prose—clearer writing without drifting facts. 中英双语保真写作与编辑技能。`
- **Option B (English-first — 134 chars):**
  > `Model-agnostic Agent Skill for Chinese, English, and bilingual editing, review, drafting, and translation—clear prose, intact facts.`

### 3.2 Candidate GitHub Topics (Domain & Format Focused)

Keep repository topics focused on editorial task, bilingual scope, and open packaging rather than binding to specific AI models:

- **Editorial & bilingual:** `writing`, `editing`, `copyediting`, `proofreading`, `technical-writing`, `bilingual`, `chinese`, `editorial-review`, `anti-slop`
- **Packaging:** `agent-skills`, `ai-writing`

*(Any optional host-specific topics should be evaluated separately by the maintainer after live compatibility tests, not added on unverified assumptions.)*

### 3.3 Deferred Pre-Publish Items

1. **Social Preview image:** Optional static 1280×640 card with `Plaincraft · 素文`, 1-line summary, and a short Before/After excerpt—no unverified score badges.
2. **Versioned tags/releases:** Publish a tagged `v0.4.0` release matching `CHANGELOG.md` when ready to ship.
3. **One-line CLI installers (`npx skills add`):** Do **not** advertise until live-tested against the published repository (and if ever added, document telemetry opt-out behavior transparently).
4. **Post-benchmark `SKILL.md` frontmatter check:** After formal evaluation, test whether adding `素文` to `SKILL.md` frontmatter `description` affects Chinese trigger recall without causing over-triggering on ordinary chat prompts.

---

## 4. Invocation & Activation Status (No Unverified Activation Claims)

### 4.1 What Is Verified Today vs. What Is Unverified

**Live cross-client installation and skill activation have NOT been tested for `skills/plaincraft/` in this repository.** Do not claim verified automatic activation, verified host directory discovery, or verified shortcut support without executing live tests.

| Layer | Current status | Evidence |
| --- | --- | --- |
| **Skill packaging layout** | **Structurally checked in repo** | `skills/plaincraft/SKILL.md` declares YAML frontmatter (`name: plaincraft` + bilingual `description`) alongside self-contained `references/` and `scripts/audit.py`. |
| **Local Python tooling & frozen manifests** | **Verified locally** | `56/56` unit tests pass (`tests/test_audit.py`, `tests/test_blind_eval.py`) and all 3 frozen `.sha256` candidate manifests pass `shasum -a 256 -c`. |
| **Host directory discovery (`.agents/skills/plaincraft/` or host-specific paths)** | **Unverified (not live-tested)** | Packaging follows standard Agent Skills folder structure, but actual loading across third-party clients has not been tested in this workspace. |
| **Automatic natural-language activation** | **Unverified (not live-tested)** | Probabilistic routing from `SKILL.md` frontmatter `description` varies by host and model; neither recall on writing prompts nor non-triggering on ordinary chat has been empirically measured. |
| **Client-specific slash / dollar shortcuts or plugin manifests** | **Unsupported / unverified** | Plaincraft ships **no** plugin manifest (no `.claude-plugin/plugin.json`, no `package.json`), registers only `name: plaincraft` (no `/suwen`, `$suwen`, `/素文` aliases), and has **no** live-tested `/plaincraft` or `$plaincraft` shortcut support. |

### 4.2 Conservative Public Documentation Policy (Applied to Both READMEs)

Until live cross-client activation tests are completed, `README.md` and `README.en.md` strictly limit install and usage instructions to what is honest and portable:
- Copy the self-contained [`skills/plaincraft/`](../skills/plaincraft) directory into `.agents/skills/plaincraft/` (or a host's skills folder), or pass [`skills/plaincraft/SKILL.md`](../skills/plaincraft/SKILL.md) plus needed [`references/`](../skills/plaincraft/references/) files directly as editing instructions.
- Invoke in plain language using the canonical skill name **`plaincraft`** (e.g., `"Use plaincraft to copyedit..."` / `"用 plaincraft 轻编辑..."`).
- Explicitly note that automatic skill discovery/activation depends on the host client and has not been live-tested across third-party clients.
- Omit all specific AI model names and all unsupported shortcuts (`/plaincraft`, `$plaincraft`, `/plugin install`, `pi install`, `npx skills add`).

### 4.3 Required Live Activation Test Checklist (Before Making Compatibility Claims)

Before claiming verified compatibility or documenting any host-specific directory or shortcut in public READMEs, run and archive a smoke test per target host:
1. **Discovery test:** Install `skills/plaincraft/` into the host's documented skills path and confirm the host lists `plaincraft` without errors.
2. **Explicit natural-language activation test:** Prompt in both Chinese (`用 plaincraft 轻编辑……`) and English (`Use plaincraft to copyedit...`) and confirm `SKILL.md` rules actually load into the active turn.
3. **Automatic routing & negative-control test:** Test natural editing prompts without naming `plaincraft`, plus ordinary non-writing chat prompts (e.g., coding/debugging Q&A) to verify `plaincraft` does not intrude on chat.
4. **Reference-file loading test:** Confirm the host can read linked files under `skills/plaincraft/references/` when needed (e.g., long-form editorial contract or genre strategies).
5. **Shortcut verification (only if applicable):** Document a host-specific shortcut only after observing it work verbatim on a recorded client version, and always scope it to that specific host.

---

## 5. Pre-Publish Hygiene & Unresolved Issues

1. **Do NOT publish `review-inputs/`:** Local `review-inputs/` currently holds third-party peer README snapshots and `HIGH_STAR_PRIORITY.md`, and **`.gitignore` does not exclude `review-inputs/`**. Remove or move `review-inputs/` outside the repository (or add a local exclude) before staging or pushing any commit.
2. **Live activation & installer verification pending:** Neither cross-client skill loading/activation nor `npx skills add` has been live-tested.
3. **Formal external comparative benchmark pending:** Current `0.4.0` evidence relies on an author-created 12-case synthetic set with a single blinded model judge and no external peer arms. A controlled apples-to-apples comparison against the high-star direct peers (with symmetric reference loading, rewrite-vs-review scope separation, and independent multi-human blind evaluation) remains open.
4. **Peer full-source audit incomplete:** For `op7418/Humanizer-zh`, `conorbronsdon/avoid-ai-writing`, and `theclaymethod/unslop`, this pass inspected local README snapshots only; full `SKILL.md` / script / license inspection remains open in [research/competitive-review.md](competitive-review.md).
5. **Maintainer approvals pending:** Finalize naming choice (keep `plaincraft` vs. rename), apply GitHub About/Topics metadata when publishing, and decide post-benchmark whether to include `素文` in `SKILL.md` frontmatter `description`.

## Maintainer decision (2026-12-09)

English-first brand **WriteClean**, repository `kirrrto/writeclean`, canonical skill `writeclean`, Chinese display name 素文. Exact prior `plaincraft` identifiers in this research report are historical alternatives; the maintainer approved this transition.
