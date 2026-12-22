# AGENTS.md — mp3telegrambot engineering contract

## ENGINEERING FIRST — общий принцип работы (25.11.2026)

**Меньше координационной суеты — больше реальной инженерной работы за одну волну.** Общий регламент всех проектов: [AuditRepo Operating Model — ENGINEERING FIRST](https://github.com/FedorMilovanov/AuditRepo/blob/main/AUDITREPO_OPERATING_MODEL.md) ([policy PR #590](https://github.com/FedorMilovanov/AuditRepo/pull/590)). Прямая директива владельца действует немедленно.

По умолчанию агент самостоятельно закрывает порученный scope от диагностики до проверенного результата, включая связанные мелочи; «Продолжай» — следующий полезный блок в текущем сеансе. MAX — только явно назначенная или уже действующая роль в конкретном направлении, не обязательный режим: наличие runbook не активирует его и не расширяет полномочия. При действующем MAX он сам закрывает доступные исправления и интеграцию, делегирует только целостные пакеты, когда полезны параллельность, специализация или независимая приёмка. Один содержательный handoff по готовому пакету либо немедленная эскалация реального блокера. Без микропоручений, повторных неизменных статусов, искусственных квот и новых уровней управления. При HOLD — независимая разрешённая работа. Сохранять единственного writer, обязательные проверки, независимую приёмку, безопасность, права, ресурсные и релизные ограничения.


Scope: the whole repository. This file is for AI/code agents and human maintainers. Follow it before changing production code.


## Local execution and Remote Commander economy

Follow the shared [local execution resource protocol](https://github.com/FedorMilovanov/AuditRepo/blob/main/LOCAL_EXECUTION_RESOURCE_PROTOCOL.md). These execution limits apply independently of link availability and do not weaken existing evidence, publication, media or security gates.

- QUALITY FIRST, RESOURCE SMART: select the most effective authorized execution surface by total time, tokens, RDC credits, CI queue, local load and evidence fidelity. GitHub/API normally suits simple repository reads/status; hosted CI normally suits full matrices. RDC is welcome for efficient local batches, worktree edits, local file analysis and short verification when it materially improves speed, quality or cost. LIGHT (short reads/commands/edits) and genuinely bounded MEDIUM (incremental build/file transform/isolated short probe) are autonomous, with proportionate MEDIUM risk checks and owned cleanup; no per-call approval, proof of failed alternatives, fixed call cap or heavy slot. Sustained/uncertain pressure, full builds, persistent browsers/servers and bulk media/ASR are HEAVY. Never relabel to evade admission. Batch related work, retain one process/call ID, compact logs, reconcile uncertain outcomes before retrying; no redundant polls/downloads, repeated inference for identical evidence, or account switching to evade limits.
- For heavy owner-PC jobs, require fresh Commit/RAM/disk counters and common machine-wide admission. Warn at 75% Commit, deny new heavy work at 80%, diagnose at 90%; deny if free RAM < 6 GiB, target disk free < 15 GiB or coordination unknown. Until verified controller rollout, maximum one heavy job across the workstation with positive coordination; otherwise use hosted execution or HOLD. After verified rollout, use its actual enforced slots (initially one; maximum two only after measured acceptance). No parallel browser engines in a slot.
- Local Windows WebKit and CUDA are off by default; only explicitly approved bounded exceptions. Browser probe 10 min, heavy build/QA 20 min; long media/ASR jobs require a separately justified deadline, disk reserve and cancel path. Close owned resources in finally and use an external watchdog; terminate only verified owned job trees, never owner tabs, unrelated agents or dirty checkouts.
- Report meaningful phase outcomes, actual RDC call count where useful, evidence, cleanup and HOLD; no per-call ceremony. No claim of installed controller until verified; no change to evidence, rights, release or provider-write authority.

Preserve the selected CPU INT8 Large-v3 ASR and media QC contract. Prefer existing verified subtitles and exact media hashes when the task permits; never silently downgrade an explicitly selected ASR model or skip final listening/frame QA. Provider actions remain with VIDEO MANAGER.

## Vertical speaker framing — operator override (2026-11-14)

- **Single visible speaker/sermon/lecture = edge-to-edge 9:16 FULL-BLEED crop by default across 100% of every clip.** Actual source pixels must fill all 720×1280/1080×1920 frames: no blurred duplicate background, letterbox, small centered 16:9 insert, or static poster. This default applies regardless of multiple **camera angles**; one preacher shown from the front, at a podium, or in a wide auditorium shot is still **one speaker**, not Q&A.
- **Solo sermon default: STATIC crop for the WHOLE camera shot, then an immediate hard switch at the source camera edit.** Choose a good fixed horizontal 9:16 crop separately for the front, side, and auditorium shots, but never smoothly pan/zoom with every head motion inside that shot. Do NOT use a per-frame face-tracking path, AI auto-follow, keyframe interpolation, or a virtual camera that chases gestures unless the owner explicitly requests that different aesthetic. Detect actual original camera edits (not every person movement), snap to the next shot's fixed crop on the exact cut frame, and leave it stable until the next edit. This replaces the former smooth-in-shot tracking default. A static narrow crop sometimes clips a moving profile: select the best compromise position for that whole shot and disclose any remaining severe loss, rather than silently adding jitter or BLUR. Never stretch the source aspect ratio, invent image detail, or trim speech.
- **Two or more simultaneously relevant faces, interviews, Q&A, diagrams** may need a full widescreen insert with a synchronously moving blurred duplicate background or a split/recomposed layout, only when preserving multiple subjects is necessary. The Q&A-specific example in docs/agent_direct_dubbing/CLIPS_SHORTS_AND_HANDOFF.md must **not** be applied to a solo sermon.
- **Crucial mode-name trap:** visual_mode=full_frame_vertical in services.shorts_video is **NOT full-bleed**: it renders the complete wide frame over blur. crop_zoom is full-bleed but **center-locked** and may cut a solo speaker in multi-camera footage. Never select either solely by its name. For solo sources use a verified shot-aware full-bleed workflow. A 720×1280 ffprobe result is not visual evidence of screen fill.
- **Mandatory QA:** inspect beginning/middle/end of EVERY camera shot and frames immediately before and after each original camera edit in the final encoded 1× and VK derivatives; verify the crop remains exactly fixed between edits, with zero virtual camera motion or BLUR. If movement inside a take causes essential facial loss, flag the tradeoff rather than re-enable auto-follow. Confirm source speech boundaries and listen to final audio before editorial approval.
- **MacArthur SHORTOREZ correction:** the six real 5nKCs4bkoxE pilot cuts were originally misrendered with blur because agent instructions generalized Q&A layout and the legacy exporter hardcoded full_frame_vertical. Correct the operator outputs; keep source master, runtime, parallel worktrees and publishers untouched. Scope-specific protections are explained in docs/shorts_factory_max.md.

## Selected Manrope 01 subtitle profile and CPU transcription

For all new Russian vertical SHORTOREZ Shorts where the owner selected **Manrope 01**, read [docs/agent_direct_dubbing/SHORTS_MANROPE01_LARGEV3_CPU.md](docs/agent_direct_dubbing/SHORTS_MANROPE01_LARGEV3_CPU.md) before any ASR, crop, burn-in or delivery. On this Windows workstation use exactly **faster-whisper large-v3 / CPU / int8 / word timestamps**, never probe or fall back to CUDA or Small. Preserve Manrope ExtraBold 800, amber active word, pale inactive words, muted red reviewed theological accents, 2-line safe area, source-identifying header, and independently verified nonoverlap, crop and valid MP4. Distinguish technical/render success from human listening, rights and publication approval. Do not change existing 16:9 long masters or their subtitle behavior without an explicit request.

## Direct AI-agent video dubbing (documentation only)

For work requested **in the chat through an authorized user computer** (Yandex translated video, manual editorial repair, VoxCPM2 speaker patches, 10–180 second Shorts, 7–15 minute excerpts, full masters, YouTube Studio handoff), read **[docs/agent_direct_dubbing/README.md](docs/agent_direct_dubbing/README.md)** and all linked files **before any media actions**.

This is a **human/agent instruction section, not a new MP3Bot mode**. Do not change bot code, restart its runtime, add dependencies or create worker/API endpoints merely to carry out a direct video-translation request. Keep media outside Git; do not interfere with other agents, production workers or user assets. A technically valid FFmpeg output does **not** prove bilingual meaning, natural Russian speech, rights clearance or publication readiness.

**Direct dubbing: multi-speaker montage release gate (2026-11-08).** For every speaker verify genuine source footage, the actual talk title and the EN→RU postmix time mapping; never accept equal EN/RU cutpoints as proof. Inspect and **listen to the final encoded MP4**, especially every join and the last 8–12 seconds. ASR punctuation, full FFmpeg decode, fade/padding and a technically clean container do **not** prove the last Russian word was heard intact. A user-reported cutoff sets editorial audio QA to FAIL until a genuinely checked fix or an operator-owned manual edit; do not claim release readiness. No unrequested AI cutaways. See [multi-sermon montage QA](docs/agent_direct_dubbing/CLIPS_SHORTS_AND_HANDOFF.md#4б-монтаж-нескольких-проповедников-слуховая-приёмка-итогового-mp4-инцидент-08112026).

**Direct dubbing: approval lock and no scope drift (APJ №1159 postmortem).** Before any GPT Image or FFmpeg job, record the latest operator-approved exact titles, images (source vs approved version and hash), output count, excludes, target layout, caption mode **per output**, optional waveform and already-mixed audio status. An explicit accepted cover must not be regenerated; a changed main-video subtitle policy must not rebuild Shorts. A canceled HIGHLIGHTS must not be reintroduced. If the user requests GPT Image, do not silently substitute PIL or unrelated graphic tools. Use the current authorized desktop connection where available; verify access before claiming it is unavailable. Do not call video technically/visually/audio-editorially/publication-ready on the strength of one check. See [APJ1159 editorial lock case](docs/agent_direct_dubbing/APJ1159_2026-11-08_EDITORIAL_LOCK_CASE.md).

**Direct dubbing: Arena.ai Agent Mode cloud workflow and reference catalog (2026-12-22).** For cloud sessions using Arena.ai Agent Mode (`add_voice`/`generate_speech`, `generate_image` with `offer_options` / proportional FACE FETCH inlay, Google Drive delivery, cross-repo research PRs, dual-voice historical audiobooks), read the single unified guide [docs/agent_direct_dubbing/ARENA_VIDEO_EDITORIAL_WORKFLOW.md](docs/agent_direct_dubbing/ARENA_VIDEO_EDITORIAL_WORKFLOW.md), plus [docs/agent_direct_dubbing/SCRIPTURE_AND_RUSSIAN_EDITORIAL_GUIDE.md](docs/agent_direct_dubbing/SCRIPTURE_AND_RUSSIAN_EDITORIAL_GUIDE.md), [docs/agent_direct_dubbing/profiles/README.md](docs/agent_direct_dubbing/profiles/README.md), and [docs/agent_direct_dubbing/REFERENCE_CATALOG_AND_SEARCH.md](docs/agent_direct_dubbing/REFERENCE_CATALOG_AND_SEARCH.md). Keep Arena cloud TTS distinct from local `VoxCPM2`: in Arena plain-text mode (30-clip `voice-44` matrix, 2026-12-21), `U+0301` after the vowel actively overrides stress (audit every mark), never use `+` prefix, raw digits/Scripture refs, mixed Latin/Cyrillic, or dense `… — ! ? ;` stacks in short lines, avoid `use_case="entertainment"` for sermons/lectures, separate `display_text`/`source_text`/`tts_text`, and prefer lossless `.flac`/`.wav` intermediates. Keep session-scoped `voice_id` values documented by role/register rather than assuming cross-session reuse, never claim human listening QA or visual approval without explicit user sign-off, never finalize research-backed deliverables while parallel PRs are open, and keep all media/reference files out of Git.

## YouTube metadata exception for direct agent dubbing (operator-confirmed, 2026-11-08)

For chapter/timecode authoring and any owner-requested official YouTube API handoff, follow [the semantic chapter and provider boundary](docs/agent_direct_dubbing/YOUTUBE_PRESENTATION_BY_SURFACE.md#5-неочевидные-технические-ограничения-youtube). Do not equate fixed-grid ASR anchors, structural QA, or a self-hash with editorial approval. Reuse the current canonical VIDEO MANAGER writer and quota/reconciliation contract; do not create an MP3Bot provider writer or fallback path.

The **bot-generated Russian material titles** keep the existing Title Case rule below.
For **YouTube video titles/descriptions prepared directly by an agent** in
`docs/agent_direct_dubbing/`, first verify the **target channel's editorial
style**, not just the bot formatter. For «Господь Бог — Сила Моя» in the
Piper/MacArthur 2007 case, the operator and live published-title audit
(2026-11-08) confirmed **Russian headline-style Title Case for VIDEO TITLES**:
capitalize significant words, keep short prepositions/conjunctions/particles
lowercase; preserve «Джон МакАртур». For **this channel's YouTube titles**,
separate the topic and speaker name using exactly ` - ` (U+0020 SPACE,
U+002D ASCII HYPHEN-MINUS, U+0020 SPACE), e.g.
«Как не Зависеть от Похвалы и Критики? - Джон Пайпер».
Do NOT substitute an em dash `—`, an en dash `–`, or a hyphen without
spaces. This applies specifically to this channel's YouTube title
separator, not normal punctuation in descriptions, file names or other
channels. **VIDEO DESCRIPTIONS** retain normal Russian sentence capitalization. This reverses our earlier mistaken
sentence-case instruction for the six YouTube Shorts: the titles were
corrected and confirmed saved in YouTube Studio on 2026-11-08. Do not infer
identical styling for other channels. In public YouTube descriptions, prioritize
the actual talk and verified event: do NOT automatically inject "this is not
original Russian speech", Yandex/VoxCPM2 credits, QA status or voice-processing
boilerplate. Preserve model/repair provenance internally. For a full interview
or long excerpt, verify event, participants, moderator, event date and location
from primary sources (do not infer them from upload date). Comply separately
with YouTube Studio's current AI-use disclosure controls, especially when
realistically cloning someone else's voice; never falsely present the audio as
an original Russian-language recording. Check speaker attribution, translation,
saved draft status and links before declaring metadata complete.

**Pinned-comment factuality gate:** a YouTube pinned comment for translated
talks must add verified, video-relevant **historical, biographical, conference,
Scripture, or doctrinal facts** with inspectable references; never generic
AI-sounding inspiration, promotional calls-to-action, claims without primary
evidence or invented quotes. Cross-check claims against the source recording,
official archive and independent primary scholarship when applicable; label
personal reminiscences as a speaker's recollection, not objective history.
If evidence is weak, omit the claim or leave the video **without a pin**.
Drafting/pinning/updating an existing comment are separate from editing titles
and descriptions; never publish/replace/pin without the user's authorization.
See [pinned-comment evidence and editorial QA](docs/agent_direct_dubbing/CLIPS_SHORTS_AND_HANDOFF.md).

See
[YouTube naming, descriptions and Studio QA](docs/agent_direct_dubbing/CLIPS_SHORTS_AND_HANDOFF.md#5а-youtube-редактура-названий-описаний-и-черновиков).

## Mission

This bot is used continuously to generate, inspect, repair, and archive theological conspects and related Telegram outputs. The goal is not to hide bad outputs by default; the goal is to detect defects, log them, repair pages automatically when possible, and improve generators so future conspects are good enough to review and publish.

## Non-negotiable quality policy

1. **Repair/log/history first.** Do not make “do not publish bad conspect” the default behavior. Keep outputs available for review, record quality status, and improve generation/repair.
2. **Blocking publication is opt-in only.** Do not introduce default blocking unless explicitly gated by these flags:
   - `CONTENT_AUDIT_BLOCK_PUBLICATION=1`
   - `PAGE_AUDIT_BLOCK_PUBLICATION=1`
   - `AUDIT_BLOCK_PUBLICATION=1` for global page-audit blocking
3. **Telegraph token means programmatic repair.** If a Telegraph token is configured, repairs should be performed by code/tools, not by a manual-operator workflow.
4. **Gemini quality over fallback noise.** Keep strict root-analysis behavior by default. Do not silently downgrade theological/AI pages to weak fallback content when Gemini root analysis fails.
5. **No secret leakage.** Never commit or print live tokens, `.env`, `.git/credentials`, `.netrc`, database dumps, or logs with secrets.
6. **Every discovered quality issue gets history.** Append concise entries to `docs/quality_audit_history.md` for production-relevant audit/fix decisions.

## Required verification before handoff

Install the exact CI-locked dependencies if needed (the floor files alone do not
reproduce the verifier's cross-platform metadata environment):

```bash
python -m pip install -r requirements-lock.txt
```

Run the repository verifier:

```bash
python tools/verify_repo.py
```

This must pass before commit/push unless the user explicitly asks for a partial patch. The verifier runs compileall, pytest, ruff, and `git diff --check`.

## Regression-test discipline

- Add or update regression tests for every bug fix, quality guard, parser rule, prompt-health rule, source-card rule, Telegraph repair behavior, or Telegram formatting fix.
- Prefer deterministic tests over live network/API tests.
- If adding regex/postprocess logic, add a focused regression test.
- Keep tests free of real secrets and runtime artifacts.

## Prompt and theological-output rules

- Do not add literal “bad examples” to production prompts if the model may copy them. Use pattern-level wording instead.
- Keep `/prompthealth` clean: known leaky literals in live prompts should remain zero.
- Avoid weak wrappers such as “author shows/explains” patterns in generated editorial language.
- Do not recommend Tim Keller; keep the denylist/source-card drop behavior silent.
- Source cards must be conservative: preserve known official Russian titles, avoid inventing Russian titles, and silently drop disallowed authors.

## Telegraph pages and archive rules

- New Telegraph pages should be audited and auto-repaired after publish when configured.
- Do not ignore chained/multipart Telegraph pages; expand chains and repair all parts when tooling supports it.
- Keep raw markdown artifacts, split-hyphen artifacts, broken navigation, and source-card problems covered by deterministic tests.
- Persist repair/audit metadata in the generated-pages archive when runtime workflow touches published pages.

## Telegram output safety

- Any user/archive-derived text sent with `parse_mode="HTML"` must be escaped before insertion into tags.
- Do not truncate already-escaped HTML or already-built HTML in a way that can cut tags/entities. Use helper functions that trim plain text first, then escape.
- Respect Telegram limits for captions, messages, poll questions/options, and quiz explanations.

## Quiz/test quality

- Quiz polls should be real comprehension tests, not obvious guessing games.
- Require four meaningful options; reject placeholders, all/none patterns, trivial yes/no, and category-mismatched distractors.
- Wrong answers should be plausible near-alternatives that are wrong specifically by the material.
- Keep send-time sanitization as a final guard even when parser validation exists.

## Git hygiene

- Keep runtime DB/log/download artifacts out of git.
- Before committing, check:

```bash
git status --short
git diff --check
```

- Commit focused changes with tests. Push after meaningful commits when credentials are available.

## Title casing rule (operator-confirmed, 2026-07-05)

Russian material titles use **Title Case**: every significant word is
capitalized; prepositions/conjunctions/particles stay lowercase
(«Трус и Лжец», «Вопросы и Ответы о Спасении»). Sentence-case for titles
is a known past regression — do not reintroduce it. Implemented via
`title_case_fragment` → `sentence_case_russian_title(aggressive_title_case=True)`.
Also: if the audio analysis invents a title with ~zero overlap with its own
timestamps (`title_topic_low_overlap`), the invented `real_title` is dropped
and the real YouTube title is used everywhere (caption, Telegraph, search).

## Timestamp & card-visual rules (operator-confirmed, 2026-07-05)

1. Inline ⏱ timestamps ALWAYS stand BEFORE the sentence period, including in
   headings/sub-headers: «…Духа ⏱ 11:29.» — never «…Духа. ⏱ 11:29» and never
   «…Духа. ⏱ 11:29.» (double period). Deterministic fixer
   `_fix_ts_period_order` in md_telegraph runs on the MARKDOWN stage BEFORE
   timestamp linkification (after it the ⏱ is split into an <a> node and
   string rules can't see it) plus again node-side; do not remove either.
2. Cards with a bold header («**Термин** — описание», «**От…к….** Текст»)
   are rendered WITHOUT the leading • bullet (the bold anchors the card).
   Short list items, scripture blocks («• **Мф 7:21:** *«…»*») and source
   cards («• **Название**, Автор») keep the bullet. Enforced BOTH ways
   (R12, 2026-07-06): render-side `_strip_card_bullets` in md_telegraph
   (content path AND blocks path) + prompt templates no longer prescribe
   «• » before bold card headers — do not reintroduce either.
3. Timestamp-coverage repair must preserve the topic style of the original
   list (one **bold key phrase** per topic) — repaired lists must not strip
   caption bold.

## No default-vocabulary injection rule (operator-confirmed, 2026-07-06)

**Root cause discovered in R13:** a prompt that repeats the SAME concrete
worked example (term, phrase, connector word, scripture ref) across many
rule sections trains the model to reproduce that exact example regardless
of whether the actual source material calls for it — few-shot anchoring.
Live evidence: `STUDY_ANALYSIS_PROMPT` used «Спасение господством»
(Lordship Salvation) / «Лёгкое верие» (Easy Believism) as THE calque-format
example 9 times across the file; 7/13 and 9/13 Study Analysis pages from one
playlist run (sermons on prayer, on the fear of God, on the vision of Christ
in Revelation — none of which substantively debate those two doctrines)
contained them anyway, because the model was pattern-matching the prompt's
own illustration instead of extracting terms from the specific sermon.

**Rule for all future prompt edits:**
1. Never introduce a new worked example (theological term, connector word,
   phrase, scripture reference) and then reuse the EXACT SAME example across
   more than 2-3 rule sections in the same prompt. If a format rule needs
   illustrating in multiple places, rotate through different concrete
   examples each time — the format is what's being taught, not the specific
   term.
2. Any illustrative example that names a real doctrine/term must be
   explicitly marked as a format sample, not a content requirement (e.g.
   "это образец формата, не чек-лист обязательных терминов").
3. When a fix targets one specific over-anchored pair (like R13), also grep
   the rest of `core/prompts.py` for OTHER terms/phrases repeated ≥4 times
   as worked examples — the same mechanism silently creates the next
   instance of this bug. `Total Depravity` / `Age of Accountability` were
   checked in R13 (repeated 4-5x each) and found low-risk empirically (0
   occurrences across 13 real dumps) — re-check if they start appearing in
   unrelated material.
4. `STUDY_ANALYSIS_PROMPT` has a hard diet ceiling (<60000 chars, see
   `test_v3_patch9.py`/`test_v3_minor_debt6.py`) — anti-anchoring fixes must
   stay concise (a short "СТОП" block + a self-check line), not verbose
   essays, or they will blow the budget and Gemini 3.x follows the prompt
   worse overall.

## Synopsis fidelity and multipart rule (operator-confirmed, 2026-07-23)

- `SYNOPSIS_PROMPT_V2` is a transcript product, not an analytical summary.
  Preserve the speaker's wording, order, examples, stories, transitions,
  rhetorical force, and scriptural exposition as fully as the source permits.
- Do not “improve”, shorten, summarize, editorialize, or optimize this prompt
  while fixing Study Analysis. A concise paraphrase is a regression.
- Telegraph may split one long transcript into 2, 3, 4, or more linked parts.
  Multipart output is acceptable and preferable to losing verbatim content.
  Never introduce an arbitrary maximum-parts cap for Synopsis.
- Fix only real defects in Synopsis: missing material, invented wording,
  malformed Markdown, broken navigation, incorrect/out-of-order timestamps,
  duplicate/lost parts, and Telegraph rendering defects.

## Study Analysis depth rule (operator-confirmed, 2026-07-23)

- Study Analysis is the research layer, not a second Synopsis and not a list of
  generic definitions. Prefer 2–5 material-specific, deeply distinguished
  concepts over 5–10 interchangeable dictionary cards.
- Every concept must be anchored in the actual sermon/lecture by a precise
  argument, scripture reference, quotation, or timestamp. A block that could be
  pasted unchanged into another sermon is filler and must be omitted.
- Original-language study is verse-first, never Greek/Hebrew for display.
  Require the exact verse, Russian phrase, word form in that verse, lemma,
  readable Russian pronunciation, basic meaning, contextual meaning, role in
  the material, limit of the lexical claim, source, and timestamp. Zero word
  studies is a valid result; an incomplete decorative lexicon card is dropped.
- Keep dictionary meaning, contextual exegesis, the preacher's use, and pastoral
  application as separate logical levels. Never present an application as if it
  were the lexical meaning of one word.

## Study orthodoxy pair-card rule (operator-confirmed, 2026-07-23)

- The Study-only section title is exactly **«Заблуждения и ответ ортодоксии»**.
  Do not rename it to a neutral editorial heading.
- Use the section only when the source materially raises a concrete error,
  heresy, or doctrinal substitution; do not manufacture controversy.
- Every item is an inseparable pair of two separate paragraphs:
  1. `**Название проблемы** ❌ **Подмена: название заблуждения.** ...`
  2. `✅ **Ответ ортодоксальной церкви.** ...`
- Preserve both markers, the fixed answer label, paragraph separation, concrete
  Scripture/confession/council support, and timestamp when present.
- This ❌/✅ pair format belongs to Study Analysis only. Reflection must not copy
  it, and Reflection cleanup must never remove it from Study Analysis.

## Teacherly Study prose rule (operator-confirmed, 2026-07-23)

- The public Study page is a coherent teaching chapter, not the visible answer to
  an internal checklist. Hidden schema fields may protect accuracy, but labels
  such as “Basic meaning”, “In this verse”, “Role in the argument”, “Limit of the
  claim”, and “Source” must be woven into natural Russian prose, never printed as
  a questionnaire or field list.
- Let the material choose its architecture. Use material-specific headings and
  connected paragraphs; do not force the old section taxonomy or a fixed number
  of definition cards. Lists are exceptional and only justified by a real finite
  distinction or sequence in the source.
- Definitions and original-language observations belong inside the argument.
  They must advance the reader from thesis to basis, distinction, and consequence.
  Greek/Hebrew must not be decorative, must not be explained by root-splitting
  alone, and one word must never be made to prove a whole doctrine.
- Use semantic **bold anchors** inside paragraphs for real theses, contrasts, and
  turning points. Do not bold every noun and do not publish long unaccented walls.
- Begin directly with the truth or problem. Ban meta-introductions such as “this
  material discusses” and ban descriptions of the generation process.
- A beautiful synthesis is allowed only when the transcript supports it. For
  heterogeneous Q&A, cluster related answers without inventing a false single
  system. Attribute disputed confessional claims to the speaker or tradition.
- `services.study_synthesis_runtime` is the final effective Study prompt layer.
  Do not remove it by restoring the legacy rubric prompt unless the operator
  explicitly reverses this decision.
