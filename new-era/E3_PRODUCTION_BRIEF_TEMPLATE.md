<!-- PROMPT CONSTRUCTION (2026-12-23, superseded-by-SAUCE-02 where it
conflicts): every vehicle is built in this order — binds (one job each:
face / pose / costume+light / composition-ignore-text; real-person
identity in images only, never described) -> set + named light source ->
plain-verb action, one visible event -> mouth state -> camera -> ban list
last. Speaking beat: line quoted TWICE + articulation clause (clear open
mouth shapes every syllable, visible jaw drop, lips close when the line
ends), non-speakers "mouth remains closed", never whisper/mumble/hushed/
softly (this supersedes any whisper delivery note/tag below). Action beat:
stick-figure plate (no likeness) + binds, mouth closed, end facing camera;
speaking/action never mixed. Real-camera 7 in every vehicle: named light
source, focal length, camera position, real human detail/no plastic skin,
physical movement, camera move with a reason, one grade, never "8K".
Ban list adds: no watermark, no extra limbs, face unchanged from
reference; crash-out guest-only, only when it lands. 10s unit = container,
event inside ~8s + end-state hold. Per-show PRODUCTION_CARD.md carries the
paste-ready block. -->
<!-- TEMPLATE ALIGNMENT (2026-12-23, SAUCE/19): this template is the show
brief form; where it conflicts with newer doctrine, newer wins:
brainrot register (WUBUMV/WUBU3D_BRAINROT_SLATE.md) governs writing;
Mouth Test at script lock; dialogue ~30-45 words/10s unit (v9) supersedes
F-25 script cap; fail-once-then-ship (1+1 refire/unit); prompt path
SAUCE/02+15, QC numbers SAUCE/17, model/machine routing SAUCE/18,
distribution SAUCE/07; live slate CURRENT_SLATE.md + per-show
new-era/<show>/PRODUCTION_CARD.md. Real-person likeness = image only
(SAUCE/02); invented cast = canon text + refs. -->

# E3 PRODUCTION BRIEF TEMPLATE — v6 (2026-11-19, writing rework landed; v7 authorship rebuild 2026-11-25)

**AUTHORSHIP — HARD RULE (user msg 748, 2026-11-20, STANDING —
NO PROGRAMMATIC WRITING; MUSE WRITES):** The parent Muse
writes every episode script personally, by hand, in the
episode's SCRIPT file, BEFORE any brief exists. This template
is NOT a script form and must never be used to generate, fill,
template, or complete dialogue or script text — by a pipeline,
a form-filler, or a delegated worker. Its only job is
post-script: it is the parent's production record and private
checklist for a script the parent has already written and
locked — the fields carry the finished script's facts into
video prompts, generation, and QC. Every gate, test, and
sign-off named in this template is the parent's own checklist:
the parent runs it, reads it, and judges; no check authors
text, and no check verdict locks, blocks, or ships an episode
by itself. Cold readers named in any field are advisory inputs
to the parent's judgment, never co-authors and never a veto.

**Status:** THE working brief skeleton for every E3 episode.
Supersedes
the de facto E1/E2 pattern (per-episode SCRIPT + VEHICLES +
REFERENCE_STACK + work/GATE_LOG assembled ad hoc per episode, governed
by prose in the guides). An E3 episode brief is the parent's
production record for one episode, living in the episode
directory as `BRIEF.md`, written by the parent from the locked
SCRIPT, with its QC record in `work/GATE_LOG.md` using the
§5–§7 sections verbatim.

**Provenance:** Pass 1 — the devil's-advocate audit of 2026-11-18
(`research/devils-advocate-audit-20261118/AUDIT.md` §5, the Revised
Reference + Prompt Design Protocol A–F) + TASTE_GUIDE §8 (E3 law,
F-13…F-28). Pass 2 — the recursive improvement pass of 2026-11-18
(`research/recursive-improvement-20261118-pass2/REPORT.md`): three
online-research angles attacked the Pass 1 protocol, and a grep
verification proved the Pass 1 adoption had landed in **0 of 10**
fields in any working artifact — guide-only, exactly the failure
Pass 1 diagnosed in E2. This template is the fix: every adopted
rule below is a **fill-in field**, not a paragraph.

**v3 delta (2026-11-18, evening):** the user ruled that the way all
dialogue is being made is wrong and none of it makes sense. The
diagnosis (`research_notes/dialogue-method-rebuild-20261118/DIAGNOSIS.md`):
dialogue was written to be scored by the gates, and the gates read
it back in the same vocabulary and certified it. v3 lands the
rebuild (`DIALOGUE_METHOD.md`, same directory): voice rules before
lines (`SPEECH_RULE`), banter-first drafting (`BANTER_DRAFT`), a
move/target label on every spoken line (`line_move` /
`line_target`), want carriage replacing want announcement, and a
new ship-blocking gate — the **Stranger Test** — at script lock
and again on the master's transcript. Conflicts with E2 law /
TASTE items are named in
`research/TASTE_GUIDE_DIALOGUE_ADDENDUM_2026-11-18.md`.

**v4 delta (2026-11-18, late evening):** the user ordered the
banked case studies of the other channels mined for their
writings and themes (Telegram msg 677, 2026-11-18 ~20:55 EST) so
our writing is based on the field's evidence. The mining
(`research_notes/case-study-writing-themes-20261118/WRITINGS.md`
+ `THEMES.md`) produced thirteen amendments (`AMENDMENTS.md`
A-1…A-13), landed here and in `DIALOGUE_METHOD.md`: genre-move
tags on every line (A-1), the proof-object rule (A-2), line
shape at harvest (A-3), scripted REACTION beats (A-4), the
audience secret planted by U1 (A-5), hanger interest in the
sign-off (A-7), a length trait on every SPEECH_RULE (A-9), the
banter draft defined as a transcript (A-10), the POSTER_FRAME
check beside Gate (f) (A-11), and the CAPTION_RULE delivery step
(A-12). A-13 lands as a **flagged application change to F-26**:
the 8–14-word line band is a ceiling range, not a target band —
recorded in the TASTE dialogue addendum; F-25 caps untouched.
A-6 (a running brief per series) is a series-level artifact
beside the show bible and lands in `DIALOGUE_METHOD.md` Pass
3.4, not in this per-episode template. The checked-and-held set
(Stranger Test, Camp B, Container Law, ear-test, Gate (f),
end-state pin, want-announcement ban) was tested against the
same evidence and stands unedited.

**v5 delta (2026-11-18, night):** the user ordered online
research into how others write the prompts and write the lines
(Telegram msg 681, 2026-11-18 ~21:44 EST). The research
(`research_notes/online-writing-research-20261118/REPORT.md` +
`SOURCES.md` — 40 sources, evidence-graded) produced thirteen
amendments (`AMENDMENTS_2.md` B-1…B-13), landed here and in
`DIALOGUE_METHOD.md`: one delivery tag per line in the vehicle
(B-1), the listener's mouth state as a required field (B-2),
one verb per character per beat (B-3), name hygiene inside
prompts (B-4), specimen lines on every cast card (B-5),
one-take performance on the TTS route (B-6), the withheld line
in every unit brief (B-7), a draft-double / cut-half harvest
ratio (B-8), per-model dialogue-form evidence under
`MODEL_SYNTAX` — Veo ≠ Sora (B-9), the hanger swap test
(B-11), and two **flagged ratifications**: B-12 splits ceiling
from budget (loaded units budgeted at ~13–15 words; the F-25
caps are unchanged) and B-13 splits the identity rule by route
(identity-bound routes bind by reference and never redescribe
the face; description-bound routes — ours — keep
`LOOK_BLOCK_VERBATIM` in full). B-10 is a CONFIRMS filing
(route-first, verbatim blocks, one-speaker reliability,
reaction closes), recorded in the TASTE dialogue addendum —
no change here. The checked-and-held set from wave 1 was
tested against the online evidence and stands again; the
online record also holds the want-announcement ban, the
script-layer colon form, the Stranger Test, and fact spend /
proof objects / payload-last. Not imported: human micro-drama
word budgets (a human-actor number), and no universal dialogue
syntax — the evidence actively forbids one.

## How the field-presence checklist works

- Every field label in this template (the `SCREAMING_SNAKE` labels
  and the headed blocks) is an item on the parent's completeness
  checklist. Before firing, the parent searches the brief for the
  labels and confirms none is blank, `TBD`, or copied placeholder
  text — a blank field means a fact from the parent's finished
  script was not carried into the production record.
- **A unit whose mandatory fields are blank is not ready to
  fire** — the parent completes the record from the locked
  script first. This is a checklist the parent runs on the
  parent's own paperwork, not an automated gate and not a
  judgement on the script: the script was already written and
  judged by the parent before this brief existed. The checklist
  exists so the law stays checkable in the artifact and cannot
  decay into ritual the way E1's paperwork did.
- Vocabulary rule (Pass 2, Angle 1): nothing in a brief may claim
  a voice or a face is "locked" by text. The permitted words are
  **bound** (an asset is attached: reference file, element ID,
  voice ID, audio clip) or **carried** (text only). A brief that
  writes "locked" about a carried element fails review on the
  word alone — that vocabulary is how E2 documented text-carried
  voices as if they were locked.

**v5.1 delta (2026-11-18, late night):** the China tactics
study (Director Zhe's AI commercial-film process, via
@miles_mazy — Telegram msg 688) mapped 19 tactics against
this system: 0 contradictions, 6 liftables. Four land here
as fields: `AUDIENCE_KNOWLEDGE` in §2 (Z-4/Z-5 — what a
cold viewer knows walking into this part, declared before
dialogue), `INTENDED_ACTION` in §5.5 (Z-5/Z-12 — the
viewer's declared next step per delivery), `HOOK_TYPE` on
U1 in §4.4 (Z-13 — the opening's named move: CURIOSITY /
PAIN / CONTRAST / RESULT-FIRST), and the ZHE CHECKS block
in §5.4 (Z-19 — surface accuracy + next-step legibility at
the master gate; the muted test tightened to sound off AND
subtitles off). Two land elsewhere: the EXTREME DEMO /
COMPARISON scene devices in `DIALOGUE_METHOD.md` Pass 3.1
(Z-14, drafting devices), and the personification pass
(Z-10/Z-11 — a show bible names its invisible system's
embodiment; first candidate THE ALGO as a CURSOR-class
presence, effects only, lore-law safe) recorded as a
standing direction for the bibles' next storyline pass.
Full mapping: `research_notes/lilypads/miles-mazy-china-tactics-20261118/report.md`.

**v6 delta (2026-11-19):** the user ruled the writing has
"no taste no meme no drip no cuh no riss no giga" (Telegram
msg 704) — the fidelity gates measure correctness, never
flavor. The complete writing rework
(`research_notes/writing-rework-20261119/` — `TASTE_DIAGNOSIS.md`
T-0…T-7, `THE_NEW_STANDARD.md`, `PROOF_REWRITE.md`) lands
here: cast cards carry a **RIZZ CARD** (`CARRIER_WORDS` /
`CATCHPHRASE` / `BRAG` / `AUDIBLE_TELL` / `SPECIMEN_LINES` /
`REGISTER_DEVIATION`, `length_trait` kept) replacing the
`SPEECH_RULE` + `length_trait` + `specimen_lines` block, plus
the episode `SHOW_OFF` (§1) and the show `REGISTER` (§0);
storyline gains `PETTY_WANT` / `STATUS_CHANGE` /
`FACE_AT_RISK`; every spoken line gains `line_flavor_tag`;
every unit gains a `BIT`; the harvest is recorded
(`KEEP_LIST` / `cut_record`) under the keep-list harvest,
which supersedes B-8's draft-double/cut-half; the Stranger
Test is **demoted to a floor check** (`FLOOR_CHECK
(STRANGER)` — signature exemption, one-round repair cap) and
the headline gate is the **QUOTE-BACK TEST** (`TASTE_TEST`
at script stage, `TASTE TEST (MASTER)` at the master gate).
Conflicts are named in
`research/TASTE_GUIDE_TASTE_ADDENDUM_2026-11-19.md`. The
thecontentlab01 study (msg 706) folds in at §2 (the
COLLISION test beside `PETTY_WANT`) and §5.5 (empty caption
over descriptive).

**v7 delta (2026-11-25 — the authorship rebuild, user msg 748,
2026-11-20, STANDING):** the user ruled that episode scripts
are written by the parent Muse personally — no
template-filled, gate-generated, or worker-authored scripts;
tools serve writing (video prompts from finished scripts,
research, generation); gates are the parent's private
checklist, never author or judge. This template is rebuilt
under that rule: the AUTHORSHIP hard rule stands at the top;
the brief is re-scoped as the parent's post-script production
record (the SCRIPT is authored first, by hand, elsewhere);
every "gate," "ship blocker," and sign-off in §§2–§6 is
re-described as an item on the parent's checklist whose
verdict the parent weighs and decides; cold readers are
advisory inputs, never co-authors or vetoes; master-stage
check failures are recorded and disclosed under
fail-once-then-ship instead of "never disclosure-shipped."
No production law changes: the F-25 spoken-load caps, the
Container Law, Camp B, the ear test, and the fail-once cap
all stand exactly as written. `DIALOGUE_METHOD.md` and the
episode-dialogue-production skill carry the same rebuild.

## §0 — Episode header (once per brief)

```
SHOW: ____            EPISODE / PART: ____
TITLE (funnel grammar): ____
  (NEW-SLATE SHOWS — title ruling, writing loop fold 2026-11-27:
   TITLE = the question the episode answers; the post CAPTION =
   the episode SENTENCE (recorded verbatim in §2 LEGIBILITY).
   Funnel-grammar titles are retired for new-slate shows.)
REGISTER (v6 — show-level, declared in the show bible: the
  vernacular this show's dialogue lives in — vernacular
  name ____ · show-level carrier words ____ · temperature
  ____ (e.g. dry municipal deadpan; fruit-soap gloss over
  street slang; mock-formal minutes-speak); every §1 card
  states its REGISTER_DEVIATION against this declaration):
CONTINUITY_OWNER: the parent Muse (msg 748 — continuity is
  the parent's own job, never delegated; this field records the
  series RUNNING_BRIEF the episode was checked against): ____
GENERATOR: model ____  version ____  mode ____
MODEL_SYNTAX: veo-colon-noquotes / seedance-quotes / kling-quotes / other: ____
  (the speech-syntax rule in §4.9 follows THIS field; it is a model
   property, not a universal law — Pass 2, Angle 2)
  (B-9: this entry carries per-model DIALOGUE-FORM EVIDENCE, dated
   — the dialogue form the model is documented or tested to take.
   Veo ≠ Sora: on Veo 3 a pasted two-speaker script block is a
   TESTED FAILURE — use scene-flow prose, or one speaker per
   segment; on Sora 2 the Dialogue block is OpenAI's PUBLISHED
   form. An entry with no cited guide or tested source is UNKNOWN
   and the unit defaults to Camp B single-speaker segments.
   B-4 name hygiene: a character's name appears in a prompt only
   inside the spoken line's wrapper or as a bound reference label
   (@Image / @Name) — free-prose names render as on-screen text
   or get spoken.)
VOICE_ROUTE (per show, mandatory, one of):
  PINNED_TTS / AUDIO_REFERENCE / NATIVE_TEXT_ONLY
  NATIVE_TEXT_ONLY is invalid for a recurring speaking character
  unless this line carries a waiver: WAIVER: ____
  (B-6 performance granularity — on the PINNED_TTS route this
   declaration states granularity: the scene is performed WHOLE
   as one continuous multi-voice take and cut at REACTION
   entries, never generated line-by-line and concatenated; the
   ear-test record notes whole vs assembled.)
  (B-13 identity mode — declared per character on the §1 card as
   IDENTITY_MODE; the route split lives in §4.2 REFERENCE
   PRIORITY.)
CAST_LOG (reproducibility record, completed at delivery):
  model+version ____ · reference/element IDs bound ____ ·
  voice route + IDs ____ · settings ____ · seed (if exposed) ____
```

---

## §1 — Cast cards (per character; built at bible stage, versioned in the repo)

*Copy this block per character. The character is the asset;
episodes are performances of it. Cards are debugged before takes
are (F-27). Backstory lives in the series bible; only the active
fact enters the brief.*

```
EPISODE CAST HEADER (once per episode):
  SHOW_OFF: ____  (v6 — the episode's one designated
  show-off: licensed to play to the room — brag, strut,
  DELIGHT lines unrationed; default: the invader. Every
  other character keeps the one licensed grievance beat.)

CHARACTER: ____            CARD_VERSION: ____
OFF_SCREEN: Y / N          (discussed but never shown)
CAST_CLASS (learn-deeply 2026-11-27): principal / non-principal.
  Principals are referenced (LOOK_PACK below). NON-PRINCIPALS
  ARE NOT REFERENCED: their identity is one permanent
  COSTUME_TOKEN — a garment or mark, named verbatim in every
  prompt they appear in — and they are prompted per shot.
  COSTUME_TOKEN: ____

LOOK (bound, not described):
  LOOK_PACK: front_neutral ____ · three_quarter ____ · profile ____
             full_body ____ · close_up ____ · back_or_silhouette ____
             expression_set[3–5 named]: ____
             (no slot may be empty for a character entering production)
  CANONICAL_FACE_REF: file ____  sha256 ____
  REANCHOR_RULE: never chain a drifted frame; re-anchor to CANONICAL_FACE_REF
  LOOK_BLOCK_VERBATIM: "____"
             (pasted byte-identically into every unit prompt; appearance
              adjectives outside this block are forbidden)
  IDENTITY_MODE (B-13): description-bound / identity-bound
             (description-bound: LOOK_BLOCK_VERBATIM applies in
              full — our current production route. identity-bound
              — Soul ID / Kling Elements / Sora characters: the
              identity is bound by reference and the face is NEVER
              redescribed in the vehicle; the prompt is spent on
              wardrobe, action, location, camera, lighting and
              continuity constraints instead)
  WARDROBE_STATES (named, series-level; units cite a state ID, never
  free-text clothing): STATE ____ = ref still ____ · STATE ____ = ____

VOICE (route per §0):
  If PINNED_TTS:  VOICE_ID ____ · TTS_MODEL_ID ____ ·
                  VOICE_SETTINGS{stability __, similarity __, style __, speed __} ·
                  ENROLLMENT_FILE ____ (path, duration __s, sha256 ____) ·
                  NATIVE_AUDIO: STRIP
  TTS_SHEET (brainrot-prompting 2026-11-27 — ElevenLabs docs
                  via Ekly; AI Prompt Geneer; MasterAI. Banked
                  for the next narrator moment; the tiny-voca
                  ON HOLD law, msg 730, is unchanged): the
                  script text IS the performance score —
                  ellipses = pause + weight · ONE CAPS word =
                  emphasis · a dash = cut-off. Square-bracket
                  delivery tags ([whispers], [sarcastic])
                  1–2 per line, only where the feeling CHANGES
                  (ElevenLabs v3/v4; [pause] is their break —
                  SSML <break> belongs to older models only).
                  Stability ~0.25 for character voices. Tags
                  AMPLIFY a voice, never transform it: pick a
                  voice that already contains the delivery.
                  Numbers and symbols are spelled out; names
                  are respelled phonetically with the stressed
                  syllable in CAPS.
  If AUDIO_REFERENCE: VOICE_REF_CLIP ____ (5–30s, clean, single-speaker,
                  neutral; attached per speaking unit, §4.2) ·
                  BOUND_TONE_RULE: do not re-describe tone in the prompt
                  when a voice is bound
  VOICE_SPEC_TEXT (fallback / drift-reducer only — NOT a lock):
    age ____ · gender ____ · timbre ____ · pace ____ · accent ____ ·
    trait ____ · breaks ____
    (fixed order; placed BEFORE the dialogue in every unit prompt, verbatim)
  VOICE_ENROL: file ____ · seconds ____   (the §5.4 embedding anchor)

PERSONA (behaviour, not adjectives):
  TRAIT → OBSERVABLE_BEHAVIOUR: ____ → ____
  TRAIT → OBSERVABLE_BEHAVIOUR: ____ → ____
  EXAMPLE_LINE (a line only this character would say): "____"
  RIZZ CARD (v6 — how this character SOUNDS; replaces the
  SPEECH_RULE-as-prose block, retired 2026-11-19: tactics are
  not sound — TASTE_DIAGNOSIS T-3. All six fields written
  BEFORE any dialogue is drafted; a character without a card
  does not speak in the episode):
    CARRIER_WORDS (1–3 words or phrases only this character
    says — an address habit, a verbal tic, a pet word; a
    carrier word appears in the character's lines at least
    once per episode they speak in): ____
    CATCHPHRASE (one repeatable line or line-shape designed
    to be quoted — a verdict formula, a sworn stamp, a
    counting ritual, a greeting; declared before the episode,
    and the episode gives it one clean instance): "____"
    BRAG (what this character thinks is cool about
    themselves, statable in one line in their own voice):
    "____"
    AUDIBLE_TELL (how they SOUND when they lie, boast, panic
    or lose — a behaviour of the voice, not the plot; must be
    audible in a transcript with the names removed): ____
    length_trait (A-9, kept — the character's habitual line
    length as a trait, e.g. "one-word bursts when cornered" /
    "runs long and volunteers dates when lying"; the two
    designed speakers' traits MUST differ): ____
    SPECIMEN_LINES (≥3 — short lines in THIS character's
    voice, written at card stage from the persona layer;
    BLOCKING: a card without them is a defect that blocks the
    room. The grain the banter draft is harvested against — a
    harvested line matching neither the AUDIBLE_TELL nor the
    specimens' grain is re-bantered in the speaker's mouth,
    not polished in place):
    "____" · "____" · "____"
    REGISTER_DEVIATION (how this character leans on the
    show's REGISTER (§0) or against it; two designed speakers
    must differ in at least three of the six RIZZ CARD fields,
    audibly): ____
  NEVER_DOES: ____ · ____        (≥2)
  NEVER_SAYS: ____ · ____        (≥2 — the anti-convergence check)
  SECRET: ____
  RENT: force ____ / block ____ / price ____
        (a character with no rent does not speak — F-19)
  BACKSTORY_ACTIVE_FACT (the one fact THIS episode uses): ____

PERFORMANCE:
  MOTION_SIGNATURE (3–5 observable entries, verbatim across units):
    gait/posture lead ____ · gesture habit ____ ·
    stillness behaviour ____ · tempo ____ · ____

STATE (per episode):
  STATE_OPEN:  wardrobe_state_id ____ · condition ____ ·
               props_held ____ · knowledge ____ · emotion ____ ·
               relationship_delta ____
  STATE_CLOSE: (same fields) ____
  (STATE_CLOSE of Ep N = STATE_OPEN of Ep N+1, or a STATE_CHANGE_NOTE
   says when/why the change begins on screen: ____)
```

---

## §2 — Parent's pre-production checklist (recorded from the locked script, before any vehicle is written)

*Every block in this section is the parent's own checklist,
filled in by the parent from the script the parent wrote and
locked. The cold reads (hear-before-it-moves, floor check,
taste test) are checks the parent runs or commissions as
inputs to the parent's judgment — their verdicts are recorded
here as evidence, and the parent decides what they mean. No
block in this section authors, completes, or approves script
text.*

**ANNEX CONSUMPTION STEP (added 2026-11-27, DA4 F1 — runs BEFORE
drafting, not after lock):** before the parent drafts the script,
extract the show's annex items from `new-era/NEW_SLATE_PACKET_2026-11-25.md`
(Parts A–H) into the episode folder as `ANNEX_EXTRACT.md` — the
per-show reading copies under `new-era/annex-by-show/` are the
starting point; refresh them if a fold landed after the extract
was made. (Standing rule, 2026-11-27: if the packet's annex has
parts beyond the letter named here, the packet wins — update this
line in the same pass as any future fold.) Script lock then requires the script header to cite
the annex items consumed, using the packet's CONSUMPTION
CHECKLIST line for the show (items used / items rejected). A
script whose header cites no annex items has not consumed the
packet and does not lock.

```
STORYLINE DECLARATIONS (written at storyline pass, before dialogue):
  PETTY_WANT (v6 — one sentence: a PERSON who wants something
    PETTY from another person — money, a name on a board,
    revenge for a slight, a seat, a meal, to be believed, to
    not be laughed at. Procedures — claims, counts, dockets,
    tests — may carry the plot's mechanics but may never BE
    the want; if the sentence names a process instead of a
    desire, the episode is not ready to break down): ____
    COLLISION TEST (fold-in — thecontentlab01 study, msg
    706): the sentence must also read as a COLLISION a
    stranger can picture — character + situation + twist
    ("Pepe the frog builds something inside Tung Tung
    sahur's body") — never a plot summary: PASS / FAIL
  STATUS_CHANGE (v6 — the value-change pair as a change in
    STANDING between people, from the standard's table:
    Humiliated → Striking back · Suspected → Trusted ·
    Trusting → Betrayed · Winning → Losing on a new
    condition · Unaware → Holding a secret. A record
    correction — claim denied → claim granted — is NOT a
    status change): ____ → ____
  FACE_AT_RISK (v6 — who can lose face in this episode;
    someone must be able to, named at storyline stage): ____
  AUDIENCE_SECRET (A-5): secret ____ · holder: audience / ____
  AUDIENCE_KNOWLEDGE (Z-4/Z-5): a cold viewer walking into
     this part knows ____ · has never seen ____ ·
     expects/fears ____ (declared before dialogue; Gate E
     checks the script reads on the declared knowledge alone)
    (the one secret the audience holds that the characters don't,
    or the reverse) · planted_in_unit: U_ (no later than U1's
    close; planted as a SHOWN beat, never an explanatory line)
  QUOTABLE (v6 — the line designed to be repeated: the
    catchphrase instance, the verdict with its twist word,
    or a ladder rung; declared at fact-spend time —
    DIALOGUE_METHOD Pass 3.4): "____"
  STANDALONE_BEAT (v6 — the frame + line that could be
    posted alone as a reaction, the torn-line test):
    frame ____ · line "____"
  HANGER_PAID (A-7): previous hanger ____ · this episode's beat
    one pays it (at least partly, within the first ~5s, before a
    larger debt opens): ____
    (a hanger may roll over only by paying interest in the same
    episode; an episode with no payment beat and no interest
    payment does not lock — DIALOGUE_METHOD.md Pass 3.4, HANGERS)
LEGIBILITY (synthesis §3 as fields — added 2026-11-27, writing
  loop fold, GAPS G2/G8/G9. The standard was guide-only: a script
  could pass Stranger + Taste and still ship an absence for a
  proof. These fields make §3 checkable in the brief; they are
  recorded from the locked script like every §2 block):
  SENTENCE (synthesis §3 item 0 — the episode as one published
    sentence, verbatim; it ships as the post CAPTION, and every
    beat in the episode is one of its clauses executed on
    screen): "____"
  FRAME_1_TABLEAU (§3 item 1 — protagonist / instrument of the
    want / stakes object, composed in one frame, motion inside
    the first second): ____
  PROOF_PICTURE (§3 item 5 — the object held up or the bodily
    event at the turn; an absence, a deduction, or a line of
    text is NOT READY): ____
  LOSS_PICTURE (§3 item 7 — the visible THING the loser loses,
    shown in the same unit as the loser's face; a status in a
    record is NOT READY): ____
  RE-SPEND COUNT (§3 item 6 — units where the episode's one
    mechanism is physically on screen and advancing): _ / 6
    (≥4 required; no two merely-referring units adjacent)
  PANTOMIME RETELL (§3 item 9b — the six unit tableaux retold
    cold, frames only: who / want / obstacle / turn / payoff /
    loser's face): PASS / FAIL
  JOINTS (§3 item 6b — per seam, the joint between units:
    U1→U2 ____ · U2→U3 ____ · U3→U4 ____ · U4→U5 ____ ·
    U5→U6 ____ — each therefore / but; an AND-THEN seam is cut
    or rebuilt before lock)
  VERDICT_LEDGER read for this show's last verdict before
    drafting (new-era/VERDICT_LEDGER.md): Y / N
PASS 3.5 — HEAR-BEFORE-IT-MOVES (F-26; parent's checklist):
  reader (did not write the script): ____
  read_aloud_cold_in_order: Y / N     date: ____
  stumbles logged: ____  (each stumble returns to Pass 3 — list line IDs)
  (v3 definition: a stumble is a MEANING failure — the listener
   cannot say what was meant or who it was meant for. Parse texture
   is NOT a stumble: contractions are the default surface and are
   never "repaired" into expanded forms — FORMAL REPAIR is a named
   failure class, DIALOGUE_METHOD.md §2.)
  banter draft exists (conversation-heavy episodes, F-27): Y / N / NA
  SIGNED: ____
PASS 3.6 — DIALOGUE BUILD RECORD (v3 — DIALOGUE_METHOD.md;
  the parent's record of the parent's own drafting — the banter
  draft and harvest are the parent's handwriting process, never
  a step any tool or worker performs):
  BANTER_DRAFT: file ____  (A-10: one continuous two-voice
  TRANSCRIPT of the scene played in order — interruptions, wrong
  answers, overlaps in place — NOT a pool of candidate lines; each
  harvested line's transcript line number is recorded in the move
  ledger; a locked line with no banter origin is presumed a
  ledger line until defended)
  WANT_CARRIAGE (per designed speaker — the want enters as a MOVE:
  offer / demand / refusal / complaint / bargain; "I want X" in
  dialogue is banned except one logged plea exception):
    ____ → move: ____      ____ → move: ____
FLOOR_CHECK (STRANGER) — SCRIPT STAGE (v3 check, DEMOTED to
  a floor check 2026-11-19, v6 — it certifies plausibility,
  never quality, and may not be cited as evidence the writing
  is good; the headline check is TASTE_TEST below. Runs after
  Pass 3.5, BEFORE script lock; input is the dialogue ONLY
  in colon form — annotations, pictures, premise stripped;
  reader did not write the dialogue; the verdict is the
  parent's checklist evidence, and the parent judges):
  reader: ____   date: ____
  Q1 want-recovery per speaker (ANNOUNCED = fail): ____
  Q2 exchange scoring (FILED ITS OWN STATEMENT on both lines of an
     exchange = fail): ____
  stage_lines: ____  (count + line IDs; ≥2 in the episode = fail;
     the reader's ≤6-word reasons are quoted in the GATE_LOG verbatim)
  Q4 gossip retell (contradicts the locked story, or needs ≥2 facts
     absent from the dialogue = fail): ____
  stranger_verdict: PASS / FAIL
  repair_rounds: _ / 1  (v6 REPAIR CAP — one repair round at
     script stage; a repair may not remove a keep-list line,
     a catchphrase instance, or a tell without a written
     showrunner ruling in the GATE_LOG naming what the
     removal buys; further flags are adjudicated in writing,
     not by another re-banter)
  signature_exemptions: ____  (v6 SIGNATURE EXEMPTION — line
     IDs marked SIGNATURE: a declared CATCHPHRASE / carrier
     construction arriving after its earning event is
     SIGNATURE, not STAGE; a world-rule maxim stated before
     its teaching event remains STAGE)
  (The parent weighs stranger_verdict before locking: a FAIL
   sends the exchange back to the parent's banter draft —
   never to line-polish — unless the parent rules otherwise in
   writing in the GATE_LOG. The check informs the lock; the
   parent locks.)
TASTE_TEST — THE QUOTE-BACK TEST, SCRIPT STAGE (v6 — THE
  HEADLINE CHECK on the parent's checklist; DIALOGUE_METHOD
  §3A. The reader
  did not write the dialogue, has not read this brief, and
  gets the dialogue only, in order, read aloud once; then,
  WITHOUT LOOKING BACK):
  reader: ____   date: ____
  quote_back_line (one line quoted verbatim or near-verbatim
    from memory — no line quotable = FAIL): "____"
  show_off_named (the character the reader would follow into
    another episode, + their verbal signature — catchphrase /
    carrier word / tell — in the reader's own words; cannot
    name one = FAIL): ____
  gossip_attitude (the scene retold as gossip in two
    sentences, + the JUDGMENT word the retell carried —
    petty / shameless / obsessed / due; a neutral summary =
    FAIL): ____
  taste_verdict: PASS / FAIL
  (PASS requires all three. A FAIL is the parent's signal to
   repair at the level that failed — quotable → the QUOTABLE /
   the bits; show-off → the RIZZ CARDs and the license;
   attitude → the story input (PETTY_WANT / STATUS_CHANGE /
   FACE_AT_RISK) — never by polishing the lines that were
   read. The verdict is checklist evidence; the parent judges
   and decides.)

PASS 4 — SPOKEN-LOAD AUDIT: every unit's §4.1 block signed before
  the first video call. SIGNED: ____
```

---

## §3 — Panel, Sequence and Animatic gates (before the first video call)

*Panel rules (Pass 1 §B, unchanged): CHAR sheets generated at
master aspect; one PEAK panel per unit as the unit's contract
still; every panel read back before use and logged with md5 +
status; a panel depicting a unit's END state is labelled
DESTINATION and may never be image 1; story-state errors in a
panel are regenerated, not noted; still-layer rerolls uncapped.*

*COMPOSITION IS WRITTEN INTO THE STILL PROMPT (brainrot-
prompting 2026-11-27 — InVideo micro-drama; FLUX.2 docs;
VIREL): placement, thirds, and shot size are stated in the
panel prompt itself — never left to the aspect parameter,
which sets the canvas, not the composition. Vertical: face in
the top third, eyeline on the top-third line, bottom third
kept quiet for captions, ONE subject per frame, alternating
singles for dialogue. 16:9 confrontation: two-shot / OTS with
named front and back roles and an explicit who-stays-sharp
line. Still-prompt word order is priority order — subject
first; 30–80 words is the working band (FLUX.2). Record per
panel: composition_line (the placement/thirds/shot-size
sentence as fired): ____*

```
SEQUENCE GATE (Pass 1 §B.5 + Pass 2 animatic-era fields):
  contact sheet (all CHAR sheets + all six PEAKs): file ____
  seq_sheet_blind_first_look_done: Y / N   (unlabelled tiles first)
  seq_odd_one_out: ____ (panel ID or none) + class
                   IDENTITY / WARDROBE / PROP / MOTION / LIGHT
  seq_anchor_panel: ____
  seq_priority_fix_order_followed: Y / N  (identity → wardrobe → prop → environment)
  seq_reads_silent: Y / N
  seq_story_in_one_sentence: "____"  (reviewer writes the story from
                   the sheet alone; if it isn't the episode's story, FAIL)
  seq_verb_count_check: PASS / FAIL  (B-3 — speaking is the action:
                   in every speaking beat the speaker carries no
                   second simultaneous action verb, and every other
                   framed character carries at most one verb, in its
                   own sentence; a failing beat is split at vehicle
                   build — the action moves to the REACTION entry or
                   the next unit — never deleted from the story)
  reviewer (not the panel maker): ____
  SIGNED: ____

ANIMATIC GATE (Pass 2, Angle 3 — NEW; both panel checks are on
the parent's checklist before any video generation call —
the parent reviews the reads and decides):
  animatic_file: ____  (PEAK panels at script durations + scratch
                   dialogue timing track)
  animatic_watched_at_speed_uninterrupted: Y / N
  animatic_reviewer (not the panel maker): ____
  animatic_reads_audio_only: Y / N
  animatic_first_confusion_at: ____ (panel/time or none)
  animatic_spoken_load_check: PASS / FAIL
    (every line fits its panel's duration at natural performed rate;
     any §4.1 overflow = FAIL — fix the script or the durations here,
     never at the take)
  animatic_panels_reordered_or_cut: ____ (IDs or none)
  SIGNED: ____
```

```
STORYBOARD / CONTINUITY BLOCK (brainrot-prompting 2026-11-27
— Astorie; Made; Prompt Architects; InVideo):
  continuity_rules_block: ____ (the episode's continuity
                   rules — cast, wardrobe states, set, light —
                   written ONCE, carried VERBATIM, and kept
                   structurally separate from the per-frame
                   instructions; per-frame text never restates
                   or paraphrases it)
  grid_then_split: Y / N  (the sheet is generated as one grid
                   under the instruction "six equal frames
                   only, no captions/text/logos", then split
                   into panels — frames are never generated
                   one-by-one when a grid can carry them)
  carry_forward: panel ____ from the previous sheet is handed
                   to the next run, WITH a restated
                   what-stays-the-same line: "____"
  high_stakes_lock: ____ (compositions whose failure costs a
                   unit are locked as a SINGLE STILL before any
                   video spend on them — panel ID or none)
  coverage_plan (cine-styles 2026-11-27 — master-frame-first):
                   ____ (for dialogue units: the master two-shot
                   is generated FIRST and the over-the-shoulder
                   reverses are derived from it — never fired as
                   independent text-to-video shots; screen sides,
                   eyelines and light direction lock to the
                   master)
  axis_line (cine-styles 2026-11-27 — the 180° line written
                   in words, restated in every dialogue vehicle):
                   camera stays on the ____ side of ____;
                   ____ looks screen-____, ____ looks
                   screen-____; cuts change angle by ≥30° and
                   land on action
  SIGNED: ____
```

---

## §4 — Per-unit vehicle skeleton (repeat ×6, once per unit)

*Prompt assembly order is fixed (Pass 1 §E): GLOBAL SETTINGS
header (§4.0) → duration+aspect → previous END STATE quote →
REFERENCE PRIORITY → LOOK/VOICE blocks verbatim → persona
instance + acting fields → action sentences → SPEECH BLOCK last
and isolated. Nothing speakable appears anywhere outside the
speech block.*

**Amendment (2026-11-27, writing loop fold — GAPS G7): for
new-slate shows, the unit shape is the EXCHANGE (synthesis §3
item 4): two speakers may share a unit inside the F-25 caps;
Camp B is a generation fallback for a failed take, not the
script's unit grammar; §4.1 audits the exchange's TOTAL load,
not a per-speaker load. "SPLIT TO CAMP B" is retired as a
script-stage verdict (see §7 row 57) — it survives only at take
stage, as a generation fallback for a take that failed as an
exchange.**

### 4.0 Global settings header (learn-deeply 2026-11-27)

*Every vehicle OPENS with this header — the locks live where
models read first, bookending the vehicle's closing locks (the
§4.4 TEXT RULE and prohibition lines) where they read last. The
music negative is never written alone: it is paired with the
named ambient bed that replaces the music, or the model fills
the vacuum with an invented score. (Evidence: the Flick corpus's
GLOBAL SETTINGS discipline — 69 of 69 prompts in one film carry
the header, music negative + named ambient bed in every one.)*

```
GLOBAL SETTINGS:
  duration ____ · aspect ____
  music: NONE — ambient bed instead: ____ (named per unit:
         room tone / street air / rain on the roof — a positive
         presence, not a vacuum)
  audio_layers (brainrot-prompting 2026-11-27 — VIDEO AI ME,
         Easton, Powtoon): the sound is specified in FOUR
         layers, in mix-priority order — (1) DIALOGUE (§4.4
         speech block); (2) SFX: ____ (discrete sounds only,
         each tied to a visible action in this unit); (3)
         AMBIENT BED: the named bed above, written with
         concrete source nouns (a kettle, gulls, a fridge
         hum — never a bare place label like "cafe
         background"); (4) MUSIC: none. The header closes
         with the published closer line, verbatim class:
         "- No music, No logo, no text on screen."
  house exclusions (constant, never improvised per unit):
         no on-screen text · no subtitles · no morphing ·
         no duplicate characters · no camera shake
  arc / world: ____ · palette (hex, where the world carries
         one): ____
  grade_block (cine-styles 2026-11-27 — the world's ONE locked
         grade sentence, written once here and carried VERBATIM
         at the head of every vehicle for this world; composed
         as temperature + palette (2 dominant + 1 accent) +
         black/highlight behaviour + film stock/grain where the
         world carries one — never the bare word "cinematic"):
         ____
```

### 4.1 Spoken-load audit (Pass 2 replaces the F-25 cap — see §8)

```
SPOKEN-LOAD AUDIT — U_
  camp: A (native multi) / B (1 speaker per clip) / C (silent+TTS+lip-sync)
        / D (audio-first / prelay)
        DEFAULT IS CAMP B. Camp A is a noted exception (director note
        required). 3+ speakers in one beat: Camp B or D only.
  director note (Camp A only): ____
  speakers: _  [names ____]
  words_total: _   words_by_speaker: ____   chars_total: _
  CAP CHECK: 1 speaker — target 14–17 words, HARD CAP 20.
             2 speakers (Camp A exception) — target 14–16 TOTAL,
             HARD CAP 18 TOTAL, ≤9 words/turn, ≤2 turns, 1 turn change.
             Adding a speaker REDUCES the budget; it never leaves it unchanged.
  CEILING vs BUDGET (B-12, FLAGGED — ratified as a budgeting rule;
             the caps above are UNCHANGED): a unit carrying a
             REACTION entry or a second voice is BUDGETED at
             ~13–15 words, not written to the ceiling; the ceiling
             is headroom for the plainness pass only. A loaded unit
             written to the ceiling must be defended in the brief
             like a NONE genre move (A-1).
  hard_words: none / ____ (names, numbers, long words — phonetic
             respelling noted where used)
  language_accent (per speaker, explicit — never implicit): ____
  measured_sec: _  (timed scratch read / scratch TTS at PERFORMANCE
             pace — the authority; a silent read is not a measurement,
             performed runs ~+30% over silent)
  silence_budget: lead _s (0.3–0.5) + internal_pause _s (0.45–0.55)
             + turn_gap _s (≥0.5, if 2 speakers) + tail _s (0.5–1.0)
             = _s total
  speech_window: generation_sec − silence_total = _s
  implied_rate: words_total / speech_window = _ wps
             [PASS ≤2.0 target · FAIL >2.5 — verdict is REWRITE
              (shorten) or MOVE TO CAMP C/D. (SPLIT TO CAMP B
              retired as a script-stage verdict 2026-11-27 —
              take stage only; see the §4 preamble amendment.)
              "Compress / faster / squeeze" are banned delivery
              directions for an over-long line.]
  generation_sec: _   span_cost_sec: _  (the same number — CONTAINER
             LAW: a generation is a fixed-duration container the model
             fills; composites are budgeted in generation SECONDS,
             not words, and carry ≤1 spoken half — F-25 round-6
             corollary, unchanged)
  time_slots (Camp A/D only): 0.0–_s: ____ / _–10.0s: ____
  non_speaker: mouth-closed line present? Y/N · moving-hold line present? Y/N
  audio_layers: dialogue + ____ = _  [spoken unit ≤3; no music under dialogue]
  framing_check: speaker medium close-up / facing / mouth unobstructed? Y/N
  verdict: PASS / REWRITE / MOVE TO CAMP C-D
    (SPLIT TO CAMP B is a take-stage fallback only from
     2026-11-27 — never a script-stage verdict; §7 row 57)
  SIGNED (Pass 4): ____
```

### 4.2 References and state

```
PREV END STATE (quoted verbatim from U_-1's §4.4; U1: the
opening-state block): "____"
REFERENCE PRIORITY:
  IDENTITY: ____ (panel) · GEOMETRY: ____ (panel) · WARDROBE: ____ (panel)
  known-defect overrides (POSITIVE statements only — bare negations
  are not a permitted override form): ____
  IDENTITY-MODE SPLIT (B-13): for an identity-bound character
  (§1 IDENTITY_MODE), IDENTITY above is the bound reference /
  element ID and NO face description is carried in the vehicle;
  for a description-bound character, IDENTITY is the panel and
  LOOK_BLOCK_VERBATIM is pasted in full. The mode is per
  character; the two modes are never mixed for one character in
  one unit. Identity-bound vehicles are linted for face
  redescription the way description-bound vehicles are linted
  for paraphrase.
REFS_BOUND: ____ (which LOOK_PACK slots / element IDs are attached
  to THIS generation; an unbound unit is text-only and gets the
  stricter gate)
  CURRENT STATE PER REFERENCE LINE (learn-deeply 2026-11-27 —
  every reference line in this block also states the element's
  CURRENT STATE: wardrobe state ID · body-ledger state · prop
  in hand · condition. This is the prompt-text twin of
  last-frame chaining: the chain is image-level, the state line
  is word-level, and the words survive a chain break that loses
  the frame.)
PRIMARY_BOUND_CHARACTER (two-character units): ____
  (the other character is declared prompt-carried)
VOICE_REF_CLIP attached (AUDIO_REFERENCE route): ____ / NA
STATE_ASSERT: at unit start, ____ is in wardrobe state ____,
  holding ____, condition ____.
LISTENER_STATE (B-2 — mandatory when two characters are framed:
  the non-speaker's state named explicitly for every beat in
  which they do not speak — "listens silently, mouth closed"
  plus one micro-action: blink / exhale / eyes tighten; an
  unnamed listener mouths the speaker's line): ____
PROOF_OBJECT (A-2 — the named physical object carrying this
  unit's driving claim: shown in the scene AND named in the
  dialogue; conflict is never reported secondhand; if the unit's
  conflict is fully understandable with the object removed, the
  unit goes back to banter): ____
  (or: NONE — this unit carries no driving claim)
BIT (v6 — the named repeatable comic/dramatic mechanism this
  unit runs, with a setup and a payoff INSIDE the scene; from
  THE_NEW_STANDARD §2.4 menu — THE COUNT / THE SWORN STACK /
  THE TOO-SPECIFIC DENIAL / THE ENTRANCE RE-PRICE / THE
  LADDER / THE KEY WORD LOUDER / STEAL THE INSULT / THE
  CONFESSION / THE VERSUS — or a room-added bit with a
  specimen. A unit with no bit is a procedure: pictured, not
  spoken — its dialogue budget moves to the bit-carrying
  units): ____
CHAIN: outgoing last frame (harvested after conform) = image 1 ·
  gated PEAK = image 2. Snapshot/resume chaining is NOT a
  continuity mechanism until the video-api lab's specified test is
  run and recorded (Pass 1 F7).
COMPOSITION_REF (learn-deeply 2026-11-27 — sketch-first class;
  SAUCE/02: stick-figure plate is the DEFAULT for action beats,
  escalation-only for speaking beats): a drawn/blocked composition image whose only
  job is framing: ____ / NONE. It carries composition and NO
  identity — nothing in it can drift a face. Used for shots that
  keep failing on staging, never as a default; a unit that needed
  one logs it here, so the staging-failure class stays visible.
```

### 4.3 Persona and acting (per speaking character)

```
PERSONA_INJECTION: PER_UNIT — behaviour entries restated here, at
  the head or tail of this unit's block, never only at episode head:
  ____
REGISTER_CITATION (learn-deeply 2026-11-27): the show REGISTER
  (§0) and this unit's speakers' CARRIER_WORDS (§1 RIZZ CARD)
  are cited here by name, the way a reference is cited:
  register ____ · carrier words in play this unit: ____
  (audio cohesion is series identity — the audience hears the
  register the way it sees a face; the platforms now bind voice
  to the character asset itself, and we cite it in text.)
PERSONA_TRANSLATION (1 line — persona as renderable this unit:
  posture / gesture habit / gaze / tempo / line-reading): ____
  (if empty, the gate log declares the persona leg decorative for
  this unit)
OBJECTIVE: ____ (a verb aimed at the partner)
OBSTACLE: ____
TACTICS: ____ → ____  (must change at least once mid-scene)
WITHHELD (B-7 — per speaker per unit: the sentence this character
  will NOT say in this unit; their lines are written and prompted
  around it. A unit where nobody is avoiding anything is
  re-bantered — flat exchanges are diagnosed at input, not at the
  Stranger Test): ____
EYE TASK (every close take): ____ (what the eyes do, at what, how long)
  (dead eyes on a close take = reject at QC, not a note — F-23)
PERFORMANCE_SOURCE: DRIVING_CLIP ____ / MOTION_REF ____ / TEXT_ONLY
  (TEXT_ONLY units inherit the stricter gate)
RENT restated here if this is the unit where it is paid or refused: ____
Emotion adjectives as acting direction are a located objection at
vehicle review (F-23).
```

### 4.4 End state, speech, text

```
END STATE (the pin — four sub-fields, no free-text-only end states):
  end_state.identity: who, screen position, facing ____
  end_state.wardrobe: garments + colours ____
  end_state.prop: prop, which hand / surface, state (full/empty/open/closed) ____
  end_state.light: direction + colour temperature in words ____
  (learn-deeply 2026-11-27 — the pin is also spoken in the text:
   the ACTION / SCENE SENTENCES below CLOSE by restating this
   end state in prose. A shot whose text carries no end state
   tends to drift or cut early; the field alone does not reach
   the model — the sentence does.)
ACTION / SCENE SENTENCES: renderable content only — no staging
  vocabulary, no gate language, no in-world text words; silence and
  non-speech described positively. State changes happen ACROSS the
  cut, never as a generated morph, unless the morph is this unit's
  named event (F-24). Named event (if any): ____
  HOOK_TYPE (Z-13 — U1 only; the named event's move,
  declared: CURIOSITY / PAIN / CONTRAST / RESULT-FIRST): ____
  (B-3 construction note — speaking is the action: in a speaking
  beat the speaker carries no second simultaneous action verb, and
  every other framed character carries at most one verb, in its
  own sentence. A speaking beat with a second action on the
  speaker is split — the action moves to the REACTION entry or
  the next unit — never deleted from the story.)
DELIVERY_NOTE per line (how THIS line is played — pause / overlap;
  NEVER whisper/mumble/hushed/softly per SAUCE/02 — lives here, not
  in the voice spec): ____
LINE LEDGER (v3 — per spoken line, beside the SPEECH BLOCK):
  line_move (accuse / deny / dodge / plead / offer / refuse /
  demand / expose / decide / react): ____
  line_target (the person in the scene the line is aimed at;
  v6 — a line may carry the target class DELIGHT, aimed at
  the audience's delight: licensed unrationed for the
  episode's SHOW_OFF, and for any other character as the
  episode's one logged grievance beat. The old audience-
  target cut rule is retired (DIALOGUE_METHOD Pass 3.2);
  a line addressed to the GATE is still a LEDGER LINE and
  is cut): ____
  line_genre_move (A-1 — the genre function the audience receives:
  ACCUSE-WITH-PROOF / DENY / ENTER-CONTRADICT /
  REVEAL-BY-AUTHORITY / NONE; a NONE line is presumed an orphan
  until defended at the Stranger Test; the tags are checked in the
  GATE_LOG after the test, against its Q2 scores): ____
  line_delivery_tag (B-1 — exactly ONE short delivery tag, 1–5
  words, attached to the line in the model's own syntax at vehicle
  build: Kling tone parenthesis / Seedance delivery phrase before
  the braces / bracket tag where the route reads one; copied from
  the line's DELIVERY_NOTE, or the character's RIZZ CARD default (the
  AUDIBLE_TELL / specimen grain)
  where the script carries no delivery intent — the absence is
  noted in the GATE_LOG; never invented at prompt time, never
  free-styled per take): ____
  line_flavor_tag (v6 — the flavor carrier this line
  performs: CATCHPHRASE / TELL / BRAG / LADDER / INSULT /
  CARRIER / NONE; a line is presumed an orphan only if
  line_genre_move AND line_flavor_tag are both NONE,
  undefended; an episode whose harvested lines carry no
  CATCHPHRASE, TELL or BRAG tag at all is flavor-empty by
  construction and returns to banter before any gate runs):
  ____
HARVEST RECORD (v6 — the keep-list harvest, DIALOGUE_METHOD
  Pass 3.5; B-8's draft-double/cut-half is superseded):
  KEEP_LIST (the banter line IDs protected BEFORE compression
  — catchphrase candidates, the tell in action, the brag, the
  insult, carrier-word lines, the ladder's rungs; harvested
  first, never cut for length): ____
  cut_record (what compression removed — line IDs + class;
  must NOT list a KEEP_LIST ID: a keep-list line removed in
  compression is the HARVEST CUT failure class and needs a
  written showrunner ruling naming what the removal buys):
  ____
SPEECH BLOCK (last, isolated; one speaker per entry; SAUCE/02:
  line quoted TWICE + articulation clause — clear open mouth shapes
  every syllable, visible jaw drop, lips close when the line ends;
  non-speakers: "mouth remains closed"):
  Rendered per MODEL_SYNTAX (§0). For veo-colon-noquotes:
    NAME (visible trait, delivery): the line
  — no quotation marks anywhere in the prompt; no unison entries
  (two speakers = two entries or a script change).
  For quote-models (seedance-quotes / kling-quotes): the same block
  rendered quoted, name + line + delivery still adjacent, delivery
  still outside the quoted line.
  ____
  REACTION entry (A-4 — a scripted silence beat: gasp / pause /
  silent close-up, written as a script line with a named carrier;
  zero words against the unit cap; counts as a beat in the move
  ledger as a `react` move):
    REACTION: carrier (face / object / room) ____ · duration ____ ·
    follows_line ____
  (the three standing digestion gaps are written as REACTION
  entries with carriers, so the gap exists in the locked script
  the gates read — not only in the assembly plan)
TEXT RULE: this vehicle contains no words of any in-world text.
  Declared-blank surfaces (signs, tags, boards, documents) are
  described as blank/illegible texture: ____
  PIL plates are the DEFAULT carrier for in-world text, composited
  at assembly — never a fallback for a failed generation. A take
  with legible invented text on a declared-blank surface is a
  reject class, not a nit (Pass 1 F10).
  IN-WORLD TEXT TECHNIQUE (brainrot-prompting 2026-11-27 —
  Ideogram docs; FLUX.2 docs; Memons — applies ONLY where a
  unit's text is deliberately carried in the generation, e.g.
  a painted count or a worn number, never as an exception to
  the blank-surface rule above): the exact words in DOUBLE
  quotes (single quotes fail on Midjourney-class models),
  placed EARLY in the prompt, 1–4 words per block; lettering
  described by TRAITS (hand-painted, uneven, chalk) + colour
  (FLUX.2 takes a hex), never by font name; every text block
  gets its own words / style / place, listed in reading
  order. Ideogram is the strongest published text renderer;
  Magic Prompt stays OFF for text work. Record per block:
  text_block ____ = "____" · traits ____ · colour ____ ·
  surface ____. Caveat: no published guide addresses worn
  forehead numbers specifically — this is extrapolation from
  text-on-object documentation, and the first production use
  is a measurement, not a confirmation.
DURATION + ASPECT line: ____
```

---

## §5 — GATE_LOG sections (per episode, in `work/GATE_LOG.md`)

*The GATE_LOG is the parent's QC record for the finished
script's production: per-take checks, voice and joint checks,
and the master checks. Nothing in this section writes or
judges script text — the script was locked by the parent
before production; these records measure the takes and the
master against it, and every verdict is the parent's to weigh
under the fail-once cap.*

### 5.1 Per-take QC (one block per take)

```
TAKE: ____  UNIT: U_  file: ____  md5: ____
qc_frames_checked: first / mid / last   (all three — single-frame
  QC is not a completed check)
DRIFT ROWS (each PASS / NIT / FAIL + first_fix required if not PASS):
  qc.identity: ____  first_fix: ____
  qc.wardrobe: ____  first_fix: ____
  qc.prop:      ____  first_fix: ____
  qc.motion:    ____  first_fix: ____
    motion_at_cut_in: Y / N  (take already moving at its in-point —
    the halted-photo start is a QC fail, standing law)
  Kill rule ◊: any FAIL blocks the take; two NITs in the same class
  across an episode = that class is FAIL for the episode until repaired.
  (Drift classes are Clippie's four, adopted Pass 1 F11 — every QC
  note carries its class AND the class's first fix; an unclassed
  drift note is incomplete.)
MACHINE FLAGS (triage only — never auto-pass, never auto-fail):
  flag_arcface_anchor_sim_mean: _ / NO_FACE · flag_arcface_min: _ ·
  flag_face_detectable_fraction: _
    ◊ flag for eye review if mean <0.55 or min <0.40 or
    detectable_fraction <0.5 (photoreal regime)
  flag_arcface_regime: photo / stylised / off   (per character)
  flag_dino_subject_sim: _  — valid ONLY alongside
  flag_dynamic_degree: _
    ◊ DINO high + dynamic degree below the episode motion floor =
    the frozen-photo signature — a flag AGAINST the take, never a pass.
    (Consistency metrics preferred a frozen photo to a real clip
    25/25 in a Nov 2026 replication — Pass 2, Angle 3. Never gate
    on a consistency score alone.)
  flag_vpdq_joint_match: Y / N / NA — vPDQ/TMK/SSCD are copy-detection
    tools; permitted ONLY where raster identity is claimed (chained
    frames, loops, reused segments). Never in a drift column.
ASR-VS-SCRIPT DIFF (this take): missing ____ · extra ____ ·
  garbled ____
ATTEMPT LOG (speech evidence — feeds the order-effect dataset):
  speaker_order: ____ · turns_completed: _ ·
  dropped_speaker: ____ (name or none) · invented_words: Y/N ____ ·
  span_sec: _ (first-to-last speech + hold, measured)
TAIL-DRIFT CHECK: last frame vs drift rows above — may this take
  anchor the next unit? Y / N. If N: the next unit re-anchors from
  CANONICAL_FACE_REF / the gated stack, and the break is logged as
  a designed re-anchor (Pass 1 F4). A drifted tail is never quoted
  as a state source.
```

### 5.2 Voice check (three instruments, three fields — per speaker per episode)

*One blended "voice: PASS" is not a permitted record (Pass 2,
Angle 3): diarization alone cannot carry this gate — published DER
runs 11–47% depending on domain; assume 20–45% on generated voices
over music until our own correction counts say otherwise.*

```
diar_pipeline: pyannote community-1, min_speakers _ max_speakers _
diar_human_corrections: _  (turns relabelled by a human — this count
  IS our on-domain DER proxy; ◊ if corrections >20% of turns,
  diarization is advisory-only this episode and every turn needs
  ear confirmation)
voice_ecapa_sim_per_speaker: ____ : mean _ / min _
  (ECAPA-TDNN embedding vs §1 VOICE_ENROL; ◊ flag if mean <0.45
  or min <0.35 — calibrate per character)
SPEAKER_EMBED_SCORE (per speaking unit, vs enrollment): ____
voice_check_outcome (per speaker — ONLY these values):
  PASS-MACHINE+EAR / PASS-EAR-ONLY (too short/noisy for embedding) /
  FAIL-VOICE-MISMATCH / FAIL-UNINTELLIGIBLE
  ("PASS" bare and "not assessed" are both forbidden values.)
EAR_TEST (per unit): PASS / FAIL
  A unit may not ship on embedding score alone, nor on ASR
  transcript alone.
```

### 5.3 Per-joint log (one block per joint J1…J5)

```
JOINT J_: U_ → U_
joint_end_state_quoted: ____ (copied from the brief, pre-generation)
joint_actual_last_frame: ____ (file)
joint_next_first_frame: ____ (file)
joint_eye_verdict: MATCH / REPAIR / RE-FIRE
joint_mismatch_class: IDENTITY / WARDROBE / PROP / MOTION / LIGHT / none
joint_seam_mae: _  (calibration only — may not be cited as the
  verdict reason; near-zero MAE with an incohesive world is a known
  E1 failure shape)
joint_repair_action: ____ (a REPAIR/RE-FIRE verdict with no action
  logged = gate incomplete)
```

### 5.4 Master gates (after assembly, before delivery)

```
MASTER TRANSCRIPTION PROTOCOL (settings logged verbatim):
  asr_pass1: whisperx / faster-whisper, model ____, vad_filter=True,
    condition_on_previous_text=False, word_timestamps=True,
    hallucination_silence_threshold ____
  asr_pass2: parakeet-tdt-0.6b-v3 (or another NON-Whisper
    architecture) — a second Whisper pass no longer satisfies
    pass 2: two passes of one architecture test self-agreement,
    not truth (Pass 2, Angle 3)
  transcript sidecar (per-segment no_speech_prob, avg_logprob,
    compression_ratio retained): file ____
MECHANICAL DIFF (automated, before any human sign-off):
  diff_script_lines_total: _
  diff_lines_missing_in_asr: ____ (line IDs)
  diff_lines_extra_in_asr: ____ (spans)
  diff_words_in_vad_silence: _ + spans ____
    (any word timestamped inside a >2s VAD-silent span, or past
    the speech-active end of file, is an automatic flag; ◊ count
    >0 = the ear test cannot PASS until each span is
    human-adjudicated — this check mechanically catches the
    hallucinated past-EOF tail class)
  diff_disagreement_spans (Whisper vs Parakeet): ____
  diff_per_line_wps_outliers: ____ (line IDs)
  span check: any take span exceeding its §4.1 span_cost_sec, or
    any invented word at master level = automatic REWRITE verdict
    (Container Law signatures — Pass 2, Angle 2)
EAR TEST SIGN-OFF (F-13; the finished master's own transcript read
  cold — per-take ASR never clears a master):
  ear_flagged_spans_listened: _ / _ (must be equal)
  ear_full_master_listened_at_speed: Y / N
  ear_reviewer (not the take maker): ____
  ear_verdict: PASS / FAIL · ear_fail_lines: ____ (IDs + heard-as text)
GATE (f) — THE COLD RUN (Pass 2, Angle 3 — NEW; the parent's
  final master check; runs
  after the ear test, on the artefact the viewer actually receives.
  A REPAIR-AND-RERUN verdict is the parent's strongest checklist
  signal; under fail-once-then-ship it spends the unit's one
  refire, and past the cap the result is disclosed, not hidden):
  cold_reviewer (did not make this episode): ____
  cold_pass1_at_speed_no_pause: Y / N
  cold_understood: Y / N
  cold_story_in_one_sentence: "____" (reviewer's own words)
  cold_first_confusion_at: ____ (timestamp or none)
  cold_lines_heard: _ / _ (reviewer tally from Pass 1)
  cold_diff_adjudication: per §5.4 diff line —
    HEARD-CORRECT / HEARD-WRONG / NOT-HEARD / EXTRA-CONFIRMED: ____
  cold_verdict: SHIP / REPAIR-AND-RERUN
    (any NOT-HEARD, HEARD-WRONG or EXTRA-CONFIRMED = REPAIR-AND-
    RERUN, and the re-run is on the REPAIRED master, full section
    re-logged as cold_run_2)
ZHE CHECKS (Z-19 — beside Gate (f); two questions from the
  China tactics study's nine-question review):
  zhe_surface_accuracy: are the world's working surfaces
    RIGHT? (boards, counts, tallies, props — checked against
    the locked script's facts): Y / N · misses: ____
  zhe_next_step_legible: is the viewer's next step legible
    from the artefact itself (the part's open question /
    vote / count-along reads without the caption)?: Y / N
  zhe_muted_test: the cold run's muted pass is run sound
    OFF and subtitles OFF (tightened form): Y / N
POSTER_FRAME (A-11 — the EMPTY CAPTION test; beside Gate (f); the
  show's CAPTION_MODE — SERIAL or POSTER — is declared in its
  bible, with the show's rigid title pattern):
  frame_one_still: ____ (file)
  poster_pitch_read (cold reviewer sees frame one with captions
  removed: does frame one pitch the episode alone?): ____
  poster_frame_verdict: PASS / FAIL
FLOOR CHECK (STRANGER) — MASTER (v3 gate, DEMOTED to a floor
  check 2026-11-19, v6 — plausibility only; never citable as
  evidence of quality; the headline gate at master stage is
  TASTE TEST (MASTER) below. Runs beside Gate (f) on the
  finished master's OWN transcript, dialogue only; Gate (f)
  owns comprehension, this check owns plausibility — would a
  person say that line, to that person, there?):
  stranger_master_reader (did not write the dialogue): ____
  Q1 want-recovery per speaker (ANNOUNCED = fail): ____
  Q2 exchange scoring (FILED ITS OWN STATEMENT ×2 = fail): ____
  stage_lines: ____  (≥2 = fail; reasons quoted verbatim)
  Q4 gossip retell vs locked story: ____
  stranger_master_verdict: PASS / FAIL
    (FAIL is recorded in full and disclosed at delivery; under
    fail-once-then-ship the best take ships past the cap with
    the flaw disclosed, and any repair the parent orders
    returns to the parent's banter draft — the parent decides,
    the check does not)
TASTE TEST (MASTER) — THE QUOTE-BACK TEST (v6 — THE HEADLINE
  CHECK at master stage, on the parent's checklist;
  DIALOGUE_METHOD §3A;
  runs beside Gate (f) on the finished master's OWN
  transcript, dialogue only. The reader did not write the
  dialogue and has not read the brief; the dialogue is read
  aloud once, then, WITHOUT LOOKING BACK):
  taste_master_reader: ____   date: ____
  quote_back_line (one line quoted verbatim or near-verbatim
    from memory — no line quotable = FAIL): "____"
  show_off_named (the character the reader would follow into
    another episode, + their verbal signature in the reader's
    own words; cannot name one = FAIL): ____
  gossip_attitude (the episode retold as gossip in two
    sentences, + the JUDGMENT word the retell carried; a
    neutral summary = FAIL): ____
  taste_master_verdict: PASS / FAIL
    (PASS requires all three. FAIL = taste failure on the
    parent's checklist: repaired at the level that failed —
    quotable / show-off / story input — never by polishing
    lines; past the fail-once cap the master ships with the
    failure disclosed plainly in the delivery. The parent
    judges; the check never ships or blocks by itself.)
CALIBRATION LEDGER (cumulative, series-level file): every machine
  flag above is logged with the human verdict it triaged to —
  flag_outcome: true-drift / false-alarm / missed-by-flag-caught-by-eye.
  Thresholds (◊) are reviewed after episodes 5 and 10 and hardened
  only from THIS table; each GATE_LOG records thresholds_version: _.
  A flag that never catches anything gets deleted, not kept as theatre.
REJECT_BANK (series-level, growing; LEAD-grade — pilot on one show
  before it hardens into law): stills/clips of known drift modes
  per character: ____
```

### 5.5 Delivery — social caption step (A-12)

```
CAPTION_RULE (one-line platform captions on our own posts REACT;
  they never describe, summarize, or hashtag-explain the episode —
  pick exactly one form):
  form: REACTION (laugh / gasp / point) / TORN_FRAGMENT (a torn
  mid-scene line fragment, never a title) / CHEAP_QUESTION (an
  open question engineered for a cheap self-revealing reply)
  caption: "____"
  (a caption containing a plot summary or the words "in this
  episode" is rewritten before posting; the caption points at the
  episode's closing open question — it does not repeat it)
  (v6 — the caption's source line is the episode's QUOTABLE
  (§2): A-12's reaction is written FROM the quotable, never
  from a description. Fold-in — thecontentlab01 study (msg
  706) + clipcraft7's EMPTY CAPTION convergence: if no
  quotable carries the caption, the caption is EMPTY rather
  than descriptive; the frame and the premise carry it, or
  the post does not run.)
  INTENDED_ACTION (Z-5/Z-12): the viewer's next step this
  post asks for: ____ (watch Part N+1 / vote in the
  comments / count along / follow the vault) — declared per
  delivery; a post with no declared next step is a brand
  beat only
```

---

## §6 — Field-presence checklist (the parent's grep checklist)

Before firing, the parent confirms every label below is present
and non-blank in the brief. This list IS the parent's completeness
check — a missing label means a fact from the finished script was
not carried into the production record; it is a reminder to the
parent, never an automated veto and never a judgement on the
script. If a future amendment adds a rule, it adds a label here
in the same commit, or the rule does not exist.

- Brief header: `VOICE_ROUTE` · `MODEL_SYNTAX` · `CONTINUITY_OWNER` ·
  `REGISTER` · `SHOW_OFF`
- Per character: `CANONICAL_FACE_REF` · `LOOK_BLOCK_VERBATIM` ·
  `VOICE_SPEC_TEXT` (or route fields `VOICE_ID` / `VOICE_REF_CLIP`) ·
  `NEVER_DOES` · `NEVER_SAYS` · `CARRIER_WORDS` · `CATCHPHRASE` ·
  `BRAG` · `AUDIBLE_TELL` · `SPECIMEN_LINES` ·
  `REGISTER_DEVIATION` · `length_trait` · `IDENTITY_MODE` ·
  `RENT` · `MOTION_SIGNATURE` · `STATE_OPEN` · `STATE_CLOSE`
- Room: `AUDIENCE_SECRET` · `AUDIENCE_KNOWLEDGE` · `HANGER_PAID` · Pass 3.5 sign-off
  (reader named) · `BANTER_DRAFT` ·
  `WANT_CARRIAGE` · `PETTY_WANT` · `STATUS_CHANGE` ·
  `FACE_AT_RISK` · `QUOTABLE` · `STANDALONE_BEAT` ·
  `FLOOR_CHECK (STRANGER)` (`stranger_verdict`) · `TASTE_TEST` ·
  Pass 4 sign-off
- Legibility (§2, synthesis §3 as fields): `SENTENCE` ·
  `FRAME_1_TABLEAU` · `PROOF_PICTURE` · `LOSS_PICTURE` ·
  `RE-SPEND COUNT` · `PANTOMIME RETELL` · `JOINTS` ·
  `VERDICT_LEDGER` read line
- Panels: `SEQUENCE GATE` signed · `ANIMATIC GATE` signed
- Per unit: `SPOKEN-LOAD AUDIT` (incl. `measured_sec`,
  `implied_rate`, `span_cost_sec`) · `PREV END STATE` ·
  `REFERENCE PRIORITY` · `REFS_BOUND` · `STATE_ASSERT` ·
  `LISTENER_STATE` ·
  `PROOF_OBJECT` · `BIT` · `PERSONA_TRANSLATION` · `OBJECTIVE` ·
  `OBSTACLE` · `TACTICS` · `WITHHELD` ·
  `EYE TASK` (close takes) · `END STATE` (four sub-fields) ·
  `SPEECH BLOCK` · `line_move` · `line_target` · `line_genre_move` ·
  `line_delivery_tag` · `line_flavor_tag` · `KEEP_LIST` ·
  `cut_record` · `REACTION` · `HOOK_TYPE` (U1)
- Per take: four drift rows with classes · `motion_at_cut_in` ·
  attempt log (`speaker_order`, `dropped_speaker`,
  `invented_words`, `span_sec`) · tail-drift verdict
- Per speaker: `voice_check_outcome` (permitted values only)
- Per joint: `joint_eye_verdict` + `joint_mismatch_class`
- Master: transcription settings block · mechanical diff fields ·
  ear test sign-off · `cold_verdict` · `poster_frame_verdict` ·
  `stranger_master_verdict` · `taste_master_verdict` ·
  `ZHE CHECKS` (signed block)
- Delivery: `CAPTION_RULE` · `INTENDED_ACTION`

---

## §7 — What Pass 2 changed vs the Pass 1 protocol (amendment register)

| # | Change | Why (source) |
|---|--------|--------------|
| 1 | F-25 cap tightened: ~30 words → 1 spk target 14–17 / hard 20; 2 spk target 14–16 total / hard 18; adding a speaker reduces the budget | Independent published budgets converge at 16–20 words per 10s for one speaker; 30 words = 180 wpm with zero silence architecture (Angle 2) |
| 2 | "Span law" renamed CONTAINER LAW; composites budgeted in generation seconds | A generation is a fixed-duration container the model fills — by slow delivery, silence padding, and (Kling 4.0 docs) invented words; explains round 6's 18.7s (Angle 2) |
| 3 | Camp system (A/B/C/D) added; Camp B (one speaker per clip) is the default; Camp A a noted exception | The episodic field's centre of gravity is one-speaker-per-clip cut together; native multi-speaker is the exception (Angle 2) |
| 4 | Speech syntax moved under `MODEL_SYNTAX`; colon/no-quotes kept for our generator, quoted rendering specified for quote-models | Google's current guidance supports colon/no-quotes AND Seedance/Kling require quotes — the rule is model-specific, not universal (Angle 2) |
| 5 | `measured_sec` (timed performed read) replaces word count as the load authority; silence budget + implied-rate check added | Performed dialogue runs ~+30% over silent reading; prelay/audio-first pipelines cut attempts 9 → 2 in a published case (Angle 2) |
| 6 | `VOICE_ROUTE` declaration mandatory; spec text demoted to fallback; enrollment becomes a per-unit input on the AUDIO_REFERENCE route | Only three voice architectures exist; on the native route the spec is never heard and the "pinned engine" pins the wrong engine (Angle 1) |
| 7 | Two legs added to the character stack: STATE (named wardrobe states, per-episode open/close) and PERFORMANCE (motion signature, performance source) | Every episodic guide found separates immutable identity from versioned state; face-only identity ignores body/gait (Angle 1) |
| 8 | Persona reshaped: trait → observable behaviour + example line + NEVER_DOES/NEVER_SAYS; per-unit injection + `PERSONA_TRANSLATION` | Structured traits beat unstructured, but persona instructions drift within ~8 rounds and adjectives often don't change behaviour (Angle 1) |
| 9 | MEASUREMENT added as a gate leg — as TRIAGE flags only, with a calibration ledger | Even SOTA between-clip face similarity is ~0.54–0.59 (ConsisID/FCB); consistency metrics preferred a frozen photo 25/25 — scores flag for eyes, they never verdict (Angles 1+3) |
| 10 | ANIMATIC GATE added beside the Sequence Gate | Panels at real durations against dialogue timing is the only pre-generation pass that catches spoken-load/pacing failures (Angle 3) |
| 11 | Ear test rebuilt: VAD-before-decode, `condition_on_previous_text=False`, pass 2 = a different ASR architecture, words-in-VAD-silence mechanical check | Two Whisper passes test self-agreement, not truth; hallucination is systematic over silence/music (Careless Whisper, FAccT 2024) (Angle 3) |
| 12 | Voice check split into three instruments with an honest outcome vocabulary (`PASS-EAR-ONLY`, no bare PASS) | Diarization DER is 11–47% by domain and cannot carry the gate alone (Angle 3) |
| 13 | GATE (f) THE COLD RUN added as the final ship blocker | The only check on the artefact the viewer actually receives; subsumes every historical escapee class (Angle 3) |
| 14 | pHash/vPDQ/SSCD confined to raster-identity verification | They are copy-detection tools ("same 2D source" by definition) — they cannot score drift (Angle 3) |
| 15 | Vocabulary: "locked" → bound / carried | Text "locks" were how E2 documented carried voices as locked (Angle 1) |
| 16 | **v3:** `SPEECH_RULE` added to the §1 cast card (voice rule written before any dialogue) | The working forms write a speech rule per character before lines; a line anyone could say has failed before it is recorded (dialogue-method rebuild, Phase 2) |
| 17 | **v3:** Pass 3.6 DIALOGUE BUILD (`BANTER_DRAFT`, `WANT_CARRIAGE`) + Pass 3.7 STRANGER TEST at script stage; `line_move` / `line_target` per spoken line in §4.4; STRANGER TEST (MASTER) in §5.4 | User ruling 2026-11-18 ~19:28 EST: the dialogue construction method itself is wrong. Gates verified legibility/completeness/audibility; nothing tested whether a line is something a person would say to another person in that moment. Diagnosis + method: `research_notes/dialogue-method-rebuild-20261118/` |
| 18 | **v3:** F-26 stumble redefined — a stumble is a MEANING failure; contractions are the default surface and FORMAL REPAIR is a named failure class | The old repair gradient edited spokenness out (ONE SHORT E3: the contraction "Thirty's" was formalized to "Thirty is" as a gate repair) |
| 19 | **v3:** "I want X" want-announcement banned as a construction form (one logged plea exception); F-3's legibility goal retained, its mechanism replaced by want carriage + Stranger Test Q1 | F-3 complied with literally produced want-declarations addressed to the gate, not to the counterparty (DIAGNOSIS.md D-2) |
| 20 | **v4 (A-1):** `line_genre_move` per spoken line in §4.4 + §6 — the field's four line-types (ACCUSE-WITH-PROOF / DENY / ENTER-CONTRADICT / REVEAL-BY-AUTHORITY) cross-check the ten-move ledger; NONE = presumed orphan | The genre runs on four line-types only; the method's ten-move vocabulary never reconciled with them (case-study mining, msg 677) |
| 21 | **v4 (A-2):** `PROOF_OBJECT` per unit in §4.2 + §6 — a driving claim is carried by a named object shown and named, never reported secondhand | The direct counter-mechanism to ledger lines (DIAGNOSIS D-1): a claim addressed to the record cannot survive being forced onto an object in the room |
| 22 | **v4 (A-4):** `REACTION` entry type in the §4.4 SPEECH BLOCK + §6 — scripted silence beats with a named carrier; the three digestion gaps are written as REACTION entries | Silence is written in as a line in the working forms; an unscripted gap exists only in the assembly plan, where no gate reads it |
| 23 | **v4 (A-5):** `AUDIENCE_SECRET` in §2 storyline declarations + §6 — the audience's secret planted by U1's close, shown not said | Dramatic irony is the reference forms' retention engine; in lore terms the audience already knows the invaders are winning — each episode plants its local version |
| 24 | **v4 (A-7):** `HANGER_PAID` in §2 sign-off + §6 — beat one pays the previous hanger at least partly in ~5s; rollover only with interest paid in-episode | The founding saga's unpaid hanger is the field's own cautionary tale; the hanger is where episodes touch, so the rule belongs in the method |
| 25 | **v4 (A-9):** `length_trait` clause on the §1 `SPEECH_RULE` + §6 — habitual line length as a gate-visible character trait; the two speakers' traits must differ | Cantina's editor makes response length a per-character setting; Poptoy's specimens imply it — the field makes it a field |
| 26 | **v4 (A-10):** `BANTER_DRAFT` redefined in §2 — one continuous two-voice transcript played in order, never a pool of candidate lines; transcript line numbers recorded in the move ledger | Contact cannot be retrofitted onto pooled lines (DIAGNOSIS D-6); a transcript is the only draft form in which a line's dependence on the previous line can exist |
| 27 | **v4 (A-11):** `POSTER_FRAME` check in §5.4 beside Gate (f) + `poster_frame_verdict` in §6 — the EMPTY CAPTION test: frame one, captions removed, must pitch the episode alone; CAPTION_MODE (SERIAL / POSTER) declared per show in its bible | The corpus's two caption poles are both evidenced and were previously unreconciled per-episode; the choice is now declared per show and gated at the master |
| 28 | **v4 (A-12):** `CAPTION_RULE` delivery step added as §5.5 + §6 — social copy reacts (reaction / torn fragment / cheap question), never describes | The roach network's common recipe: own posts never describe, they react — the payload pitches alone |
| 29 | **v4 (A-13, FLAGGED):** F-26's 8–14-word line band applied as a ceiling range, not a target band — wording in `DIALOGUE_METHOD.md` Pass 3.6; F-25 caps untouched | The field's specimen lines run 1–5 words; the band describes the container (per-clip target), not the line. Landed as a flagged application change, recorded in the TASTE dialogue addendum |
| 30 | **v5 (B-1):** `line_delivery_tag` per spoken line in §4.4 + §6 — exactly one 1–5-word delivery tag in the model's own syntax, copied from the script's delivery intent, never invented at prompt time; method §4 note | Three independent surfaces converge: Kling's tone parenthesis, Clippie's performed-not-read bracket tags, Paintbrush's one-tag rule (online research, msg 681) |
| 31 | **v5 (B-2):** `LISTENER_STATE` per unit in §4.2 + §6 — the non-speaker's mouth state named explicitly ("listens silently, mouth closed" + one micro-action), mandatory when two characters are framed; method §4 note | Three independent sources prescribe the same sentence to stop both faces mouthing one line (online research, msg 681) |
| 32 | **v5 (B-3):** verb-count check in the §3 Sequence Gate + construction note in §4.4 — speaking is the action: a speaker carries no second simultaneous action verb; every other framed character at most one verb, in its own sentence | Shared-action failure is the named multi-character bug across four sources (online research, msg 681) |
| 33 | **v5 (B-4):** name hygiene — a character's name appears in a prompt only inside the spoken line's wrapper or as a bound reference label; a prompt lint joins the vehicle checks; method §4 + §0 MODEL_SYNTAX note | Seedance renders free-prose names as on-screen text; Veo troubleshooting removes names from prompt prose (online research, msg 681) |
| 34 | **v5 (B-5):** `specimen_lines` on the §1 cast card under `SPEECH_RULE` + §6 — 2–3 lines in the character's voice as the harvest grain; method Pass 3.0 sentence | "Show the voice, don't describe it" — adjective lists produce generic characters; example phrases produce distinctive ones (online research, msg 681) |
| 35 | **v5 (B-6):** `VOICE_ROUTE` performance-granularity clause in §0 + method §4 note — on the TTS route the scene is performed as ONE continuous take and cut at REACTION entries, never line-by-line concatenated | Line-by-line generation is the named cause of robotic dialogue on the TTS route (online research, msg 681) |
| 36 | **v5 (B-7):** `WITHHELD` per speaker per unit in §4.3 + §6 — the sentence each character is avoiding saying; banter input is proof object + want + withheld line; method Pass 3.1 paragraph | Naturalness is briefed as intention + the withheld line, never requested as a quality; "information without intention" is robotic dialogue's root cause (online research, msg 681) |
| 37 | **v5 (B-8):** draft double, cut half — the banter harvest targets ~half the drafted lines surviving; drafted vs kept counts recorded in the move ledger (method Pass 3.1; no new template field — the ledger already exists) | "Write 20, then cut 10" — Gigi M. Green's rule via OpenMicroDrama (online research, msg 681) |
| 38 | **v5 (B-9):** `MODEL_SYNTAX` entries carry per-model dialogue-form evidence, dated — Veo ≠ Sora: a pasted two-speaker script block is a tested failure on Veo 3 and OpenAI's published form on Sora 2; an uncited entry is unknown and the unit defaults to Camp B single-speaker segments | Both forms are primary for their own model; neither generalizes — no universal dialogue syntax exists (online research, msg 681) |
| 39 | **v5 (B-10, CONFIRMS):** no change — route-first, verbatim identity blocks, one-speaker reliability and reaction closes are independently confirmed online; recorded in the TASTE dialogue addendum's checked-and-held list | The online record confirms all four standing positions; future challenges must argue against banked AND online evidence (online research, msg 681) |
| 40 | **v5 (B-11):** the hanger swap test at script lock (method Pass 3.4 HANGERS) — a hanger that could be pasted onto another episode without rewriting this episode's middle is decoration and fails; the GATE_LOG's hanger entry records the test | drama.so's swap test; exactly one reversal / one complication per 60-s episode (online research, msg 681) |
| 41 | **v5 (B-12, FLAGGED):** ceiling-vs-budget split in §4.1 + method §4 — a unit carrying a REACTION entry or a second voice is BUDGETED at ~13–15 words; the F-25 caps are unchanged and the ceiling is headroom for the plainness pass only; a loaded unit written to the ceiling must be defended like a NONE genre move | Tested field budgets sit at 60–75% of our ceiling on loaded units (Ambience AI's Seedance tests; Dreamdrive's Veo budgets). Ratified as a budgeting rule on single-tester-plus-guide evidence, in the A-13 pattern (online research, msg 681) |
| 42 | **v5 (B-13, FLAGGED):** identity-mode route split — `IDENTITY_MODE` declared per character (§0 note, §1 card) + the §4.2 REFERENCE PRIORITY split + §6: identity-bound routes bind by reference and never redescribe the face; description-bound routes keep `LOOK_BLOCK_VERBATIM` in full | Trained-identity routes (Soul ID / Kling Elements / Sora characters) name verbatim redescription as the mistake; the opposite rule is equally documented on plain routes (online research, msg 681) |
| 43 | **v5.1 (Z-4/Z-5):** `AUDIENCE_KNOWLEDGE` in §2 storyline declarations + §6 — what a cold viewer knows / has never seen / expects, declared before dialogue; Gate E reads against the declaration | Our cold gates test whether a script reads cold; nothing declared what the viewer already knows walking into a serial part (China tactics study, msg 688) |
| 44 | **v5.1 (Z-5/Z-12):** `INTENDED_ACTION` in §5.5 + §6 — every delivery declares the viewer's next step (watch Part N+1 / vote / count along / follow the vault) | AIDA's tail: his shorts land Desire → Action; our captions closed on the wordmark with no declared next step (China tactics study, msg 688) |
| 45 | **v5.1 (Z-13):** `HOOK_TYPE` on U1 in §4.4 + §6 — the opening's named move (CURIOSITY / PAIN / CONTRAST / RESULT-FIRST) declared beside the named event | The BLAM gate measures THAT the opening hits, not WHICH move it makes; RESULT-FIRST (cold-open the outcome, rewind) is a structure U1 design did not choose among (China tactics study, msg 688) |
| 46 | **v5.1 (Z-19):** ZHE CHECKS block in §5.4 + §6 — surface accuracy (boards/counts/props right against the locked facts) + next-step legibility at the master gate; the muted pass tightened to sound off AND subtitles off | His nine-question review is stricter than our muted test (subtitles off too) and asks the interface-accuracy question our gates asked only via proof objects (China tactics study, msg 688) |
| 47 | **v5.1 (Z-10/Z-11, direction recorded):** the personification pass — a show bible names its invisible system's embodiment (CHARACTER / CURSOR / AMBIENT SIGNAL) and writes the operations→interactions mapping once, as a story generator; lands in `new-era/morph/MORPH_SHOW-*.md` at their next storyline pass; first candidate THE ALGO as CURSOR-class presence (effects only — a showing device, lore-law safe). Companion device note (Z-14: EXTREME DEMO / COMPARISON) landed in `DIALOGUE_METHOD.md` Pass 3.1 | We have no named step that translates a system's operations into social interactions; THE ALGO has no sanctioned visual embodiment and is currently shown only by its effects (China tactics study, msg 688) |

| 48 | **v6:** RIZZ CARD on the §1 cast card (`CARRIER_WORDS` / `CATCHPHRASE` / `BRAG` / `AUDIBLE_TELL` / `SPECIMEN_LINES` ≥3, blocking / `REGISTER_DEVIATION`; `length_trait` kept) replacing the `SPEECH_RULE` + `length_trait` + `specimen_lines` block; episode `SHOW_OFF` in §1; show `REGISTER` in §0 | The cards described tactics, never sound — the v6 cards carried no carrier word, no catchphrase, no specimens (TASTE_DIAGNOSIS T-3; writing rework, msg 704) |
| 49 | **v6:** storyline fields `PETTY_WANT` / `STATUS_CHANGE` / `FACE_AT_RISK` in §2, + the COLLISION test beside `PETTY_WANT` (fold-in) | The story was a procedure, not a petty want, and nobody could lose face (T-5); the premise must be a collision a stranger can picture, not a plot summary (thecontentlab01 study, msg 706) |
| 50 | **v6:** `line_flavor_tag` per spoken line in §4.4 + §6; the orphan rule widened — presumed orphan only if genre move AND flavor tag are both NONE | The quotable beat is almost always a repetition, a one-word answer, or a verdict line — shapes the four genre moves do not name (T-2 / T-7) |
| 51 | **v6:** per-unit `BIT` in §4.2 + §6; per-episode `QUOTABLE` + `STANDALONE_BEAT` in §2 — a unit with no bit is pictured, not spoken, and its dialogue budget moves to bit-carrying units | Scenes were built from procedures; nothing in the episode was built to be repeated (T-5 / T-7) |
| 52 | **v6:** the keep-list harvest — `KEEP_LIST` / `cut_record` harvest record in §4.4 + §6; B-8's draft-double/cut-half superseded as the harvest law (row 37 stands as the historical record of B-8) | The ratio was executed against the flavor carriers, which are surplus by definition — compression removed the tell and kept the claim (T-1) |
| 53 | **v6:** the Stranger Test demoted to `FLOOR_CHECK (STRANGER)` (§2 + §5.4) with the SIGNATURE EXEMPTION and the one-round REPAIR CAP; the headline gate is the QUOTE-BACK TEST — `TASTE_TEST` in §2, `TASTE TEST (MASTER)` in §5.4 | Q3 cannot distinguish a dead maxim from a live signature and executed both; iterated cold-reader repair is a one-way gradient that only subtracts (T-0 / T-2) |
| 54 | **v6:** the DELIGHT target class — the audience-target cut rule retired (§4.4 `line_target`); the episode's SHOW-OFF carries DELIGHT unrationed, every other character via the one grievance beat | The move ledger banned charisma by construction: a line aimed at the audience's delight was cut by rule (T-4) |
| 55 | **v6:** §5.5 caption feedstock — the caption is written from the episode's `QUOTABLE`; if no quotable carries it, the caption is EMPTY rather than descriptive (fold-in) | A-12 named the reaction but not its feedstock; thecontentlab01's premise-captions and clipcraft7's EMPTY CAPTION converge on text-refusal as the mature form (msg 706 study; clipcraft7 study) |
| 56 | **v7 (2026-11-25):** AUTHORSHIP hard rule at the head of the template; the brief re-scoped as the parent's post-script production record and private checklist; all "gate / ship blocker / sign-off" language in §§2–§6 re-described as parent's-checklist items the parent weighs and decides; master-stage check failures disclosed under fail-once-then-ship instead of "never disclosure-shipped"; `CONTINUITY_OWNER` fixed as the parent. No field, cap, or production rule changed | User msg 748 (2026-11-20, STANDING): scripts are written by the parent personally — no template-filled, gate-generated, or worker-authored scripts; gates are the parent's checklist, never author or judge. The v6 form's fill-in contract and multi-reader sign-off chain let the paperwork read as a script-producing pipeline; the rebuild keeps every field as a record of the finished script and removes the pipeline reading |
| 57 | **v8 (2026-11-27, writing loop fold):** §2 LEGIBILITY block added (`SENTENCE` / `FRAME_1_TABLEAU` / `PROOF_PICTURE` / `LOSS_PICTURE` / `RE-SPEND COUNT` / `PANTOMIME RETELL` / `JOINTS` / `VERDICT_LEDGER` read line) + §6 labels; ANNEX CONSUMPTION STEP corrected to Parts A–H with the standing packet-wins rule; §4 preamble amendment — the EXCHANGE is the new-slate unit shape, Camp B demoted to a generation fallback, §4.1 audits the exchange's total load; `SPLIT TO CAMP B` retired as a script-stage verdict (§4.1, take stage only); §0 title ruling for new-slate shows (TITLE = the question the episode answers; CAPTION = the episode SENTENCE; funnel-grammar titles retired for the new slate) | Writing loop GAPS G2/G3/G7/G9/G12.3 (user msg 1253): the legibility synthesis §3 was guide-only in this artifact — no field asked for the sentence, the proof picture, or the loss picture; the annex step still named Parts A–E in an A–H world; the Exchange Rule and Camp B stood unreconciled as rival unit grammars; no step required reading the user's verdicts before drafting. Synthesis §3 gained item 6b (the joint test) in the same fold |
| 58 | **v9 (2026-11-27, HOW THEY TALK fold):** the F-25 spoken-load cap (row 1: 1 spk target 14–17 / hard 20) is SUPERSEDED as a script-stage budget — dialogue units are now budgeted ~30–45 words per 10s unit, narration up to ~45, a second speaker no longer reduces the budget, and the increase is packaging-only (address, repetition, reaction, confession, self-talk) with the plot ration per unit unchanged; F-25 survives only as a take-stage carriage note (if a take garbles at density, split the beat across shots — never re-compress the script). The 12 desk habits of HOW_THEY_TALK.md §7 are folded into the episode_dialogue_production skill as the Mouth Test's listening criteria | User msgs 1294 + 1296 (2026-11-27, STANDING): the delivered slate "speaks like not human" because the gates selected for proverbs and summaries; mining the studied creators' actual scripts (HOW_THEY_TALK.md, measured across five full transcripts) shows factory dialogue runs ~200 wpm and narration 268–280 wpm with 30–50% of words spent on human packaging, while our cap (≤120 wpm, delivered 50–90) forced the summary register mechanically. ESL plainness was never the constraint — the factories are dense AND plain |

*Full evidence, grades and sources: `research/recursive-improvement-20261118-pass2/REPORT.md` + the three ANGLE files it synthesizes. v3 rows: `research_notes/dialogue-method-rebuild-20261118/DIAGNOSIS.md` + `THE_STANDARD.md` + `DIALOGUE_METHOD.md`. v4 rows: `research_notes/case-study-writing-themes-20261118/AMENDMENTS.md` + `WRITINGS.md` + `THEMES.md`. v5 rows: `research_notes/online-writing-research-20261118/REPORT.md` + `SOURCES.md` + `AMENDMENTS_2.md`.*

— End of template v6 (authorship rebuild v7, 2026-11-25;
writing-loop fold v8, 2026-11-27 — see §7 row 57). Amend
by dated addendum; never edit a field
out silently — a removed field is a removed checklist item.
