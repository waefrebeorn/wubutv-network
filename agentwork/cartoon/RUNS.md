# Audio-cartoon run ledger (clean renderer lane)

Format: one row per shipped clip. Numbers are measured on the ENCODED file, never on the
session. Keep the known-flaw list first so the next pass starts where the last one stopped.

## Known flaws / residuals (open)

- **A 7 s setup shot can score under the sync bar purely on mouth RESOLUTION.** On THE
  SOLUTION (2026-12-01) the wide shot's encoded mouth is 14-37 px tall; its measured
  r_ex is **0.898 against a 0.90 bar** while the close-up of the same clip reads
  0.956 and both shots reproduce the authored track at **r 0.999**. Same envelope, same
  transforms: at that pixel height the row-span quantises in 2 px steps. Not fixed —
  the fix is a marginally closer wide framing, and the framing is pinned by the caption
  band (feet at 700 px only at ortho 5.68). Recorded rather than papered.
- **Stance (weight shift) still refuses to fire on a loud music bed.** It needs an inter-word
  gap >0.70 s after 22 % of the clip whose band-envelope mouth mean is <0.45. On the 2026-11-30
  and 2026-12-01 cuts every candidate measured 0.54-0.74. Consequence: `HEAD_LAG` is
  implemented and verified on a SYNTHETIC sway session, not exercised in a shipped clip.
- **The band envelope keeps the jaw flapping through instrumental phrase breaks.** True vocal
  silences (1.68 s at 17.18 s on AN ENDLESS CYCLE) measure mouth 0.74 because the band-passed
  mix is loud there. No gate counts this (open-in-silence only counts raw==0), but it is visible.
  Needs a vocal-only stem (demucs / Suno stems) before it can be fixed honestly.
- **In the close-up the window frame at x≈1.5 is cropped by the frame edge** and reads as a wall
  edge rather than a window. Accepted this run: the wide shot shows the window whole.
- **FRAME_FROM partial renders do not carry the overlap lag across the boundary** (the first
  `FEAT_LAG` frames of a resumed pass use the current offset). Harmless for a lag of 2, but do
  not resume a pass exactly on a take if the drag has to be judged frame by frame.

## Shipped

| date | title | audio | dur | shots | gates |
|---|---|---|---|---|---|
| 2026-11-30 | AN ENDLESS CYCLE | Suno master 62.90-96.40 s | 33.50 s / 804 fr | wide → cut at 24.83 s to head+shoulders | r 0.918 wide / 0.912 close, r_ex 0.950/0.949, 0 closed-while-loud, 0 frozen, still 17.3 % of speech, pause 2.12 s before button |
| 2026-12-01 | THE SOLUTION | Suno master 96.40-114.20 s | 17.79 s / 427 fr | wide → cut at 7.08 s (the contradicting line) to head+shoulders | close r 0.950 / r_ex 0.956, wide r 0.877 / **r_ex 0.898 (under the 0.90 bar, see residual)**, 4 closed-while-loud total, 0 frozen, pause 4.16 s, encoded-vs-session r 0.999 per shot |
| 2026-12-01 b | THE $11 SOAP | edge-tts monologue `eleven.wav` (21.84 s), `build_audio.py` splice | 21.83 s / 524 fr | wide → cut at 17.00 s (the take) to head+shoulders | wide r 0.934 / r_ex 0.948, close r 0.950 / r_ex 0.965, 0 closed-while-loud, 0 frozen, pause 2.04 s, **nod 3/3 PASS on encoded pixels** (plate +6/+6/+8 px, brow span d0) |

THE $11 SOAP details: `brainrot/eleven_v1.mp4` (+ `eleven_send.mp4`), cast EARS
(SPEAKER_ROT=2) on the teal set (BG_ROT=2), `ARTIC=2 STRESS=0.18 FACE_LEAD=2 FOOTER=`.
Script (5 parts, written this run): "I bought the eleven dollar soap. / It smells like
a hotel lobby. / Now I smell like a hotel lobby with feet. / Housekeeping has been very
polite about it. / Gas station soap has never lied to me."
**Why a new monologue instead of the Suno master:** the named wavs (`stinky_full.wav`,
`life_full.wav`) are pruned, the recovered `stinky_master.wav` is fully covered by three
shipped clips (soap_v3 0-86.4, AN ENDLESS CYCLE 62.9-96.4, THE SOLUTION 96.4-114.2),
and the alternate performance recovered from `soul_v1.mp4` is the same song's other take
whose whole 35 s already shipped as SOUL. FOOTER is empty because this audio is edge-tts,
never Suno.

Craft added this run (Goldberg, `wizard_hut/studied/2026-12-01-goldberg-phrasing-head-sync.md`):
`nod` — a telegraphic head hit on each spoken phrase (2-frame dip up, 2-frame hit down,
3-frame hold, 8-frame settle, 0.034 world = 5.7 px), max 3, kept out of the still, the
take and every gaze dart. Verified `brainrot/nod_qc.py` 3/3 on the encoded MP4.

Two instrument/rig fixes found on this build:
- **The beat is the pause BEFORE a line, never the tail.** On a TTS track the trailing
  silence was the longest run in the last third (2.41 s vs the real 2.04 s pre-button
  pause), so the still landed on dead air after the last word and `TAKE` came out
  `[0,0,0]` — the button had no pop at all. Runs starting after the last word are now
  excluded from the beat search.
- **Title auto-fit budget was the frame, not the plate.** `getbbox()[2] < W-40` allowed
  a 32 px title that still drew 512 px wide, touching both edges. A 22-character title
  cannot fit; the fix is a shorter title (`THE $11 SOAP`, 434 px at 52 px) plus a
  92 px budget in `title_font`.

AN ENDLESS CYCLE details: `brainrot/cycle2_v1.mp4`, cast cap (SPEAKER_ROT=1) on the warm-brown
set (BG_ROT=3), `VOCAL_BAND=1 ARTIC=2 STRESS=0.18`. Cutter `cut_suno.py` from
`/opt/data/cache/scratch/stinky_master.wav` (the 117.9 s recovered Suno master, still present).
Lyric: "And then you start stinking again … this is an endless cycle that is hurting us / we need
to invent the endless soul … like a body spray or a pellet / or maybe a pill that you eat / like
sauce with you." Intake 0.945 / r_ex 0.974, hold median 3, redraw 33 %.

THE SOLUTION details: `brainrot/solved_v1.mp4` (+ `solved_send.mp4`), cast EARS
(SPEAKER_ROT=2) on the violet set (BG_ROT=1), `VOCAL_BAND=1 ARTIC=2 STRESS=0.18
FACE_LEAD=2 SHOT_CUT_AT=7.08`. Window 96.40-114.20 s of the same recovered master — the
last stretch no clip had used, cut 17.8 s so the button lands 2.3 s before the fade.
Lyric: "We have all the smell problems solved / And we don't have it / I don't like it
when I have it." Structure is goal (1.54) -> 2.88 s real gap -> conflict (7.08) -> 4.16 s
real gap -> refusal (12.64-15.20), so the two authored pauses are in the track, not
invented. `FACE_LEAD=2` verified A/B on encoded pixels (`face_lead_qc.py`): brow onset
f302 vs control f304, eyes reopen f304 in both = 2 frames of lead. Session gate r 0.950 /
r_ex 0.960, 0 closed-while-loud, 0 open-in-silence, hold median 3, redraw 34 %. Caption
pass re-run once with CAPTIONS_ONLY after the widow fix ("I don't like it when I have /
it" -> "when I / have it").

| 2026-12-02 | THE FREE ALARM | edge-tts monologue `free.wav` (28.47 s), `build_audio.py` splice | 28.47 s / 683 fr | wide -> cut at 25.62 s (the take) to head+shoulders | wide r 0.946 / r_ex 0.947, close r 0.928 / r_ex 0.929, 0 closed-while-loud, 0 frozen, pause 2.84 s, **blink 5/5 on encoded pixels**, **dilate PASS 17/18 -> 25/24 px** |

THE FREE ALARM details: `brainrot/free_v1.mp4` (+ `free_send.mp4`, 334 KB), cast CROWN
(SPEAKER_ROT=4, lavender/gold) on the blue set (BG_ROT=0), `ARTIC=2 STRESS=0.18 FACE_LEAD=2
SHOT_Z_B=0.92 DILATE_WORD=considering FOOTER=`. Script (8 parts, written this run):
"I don't own an alarm clock. / I have a dog next door. / He starts at three fifty. / Not
barking. / Just considering it. / By four he's fully committed. / And it costs nothing.
Best clock I ever had. / I have never once hit snooze on a dog." The laugh is last; FOOTER
is empty because the audio is edge-tts, never Suno.

Craft added this run (Kelly / Krinsky, `wizard_hut/studied/2026-12-02-blink-for-a-reason-and-pupils.md`):
- **`blinks`**: the 4.42 s metronome (`(i-48)%106`) is gone — Kelly's article is literally
  "blink every 2 s is wrong, you get a robot". Blinks are authored on words that OPEN a new
  phrase, lid fully open on the new word (close 3 / hold 2 / open 3), max 3, >= 2.2 s apart,
  kept out of the still, the take, the nods and the darts; plus Kelly's comedy **double
  blink** 6 and 16 frames after the take's pop. 5 blinks fired. `BLINK_SCALE=0` restores the timer.
- **`dilate`**: pupils had never been driven (size only moved as a blink by-product). Now a
  0..1 array on the word the joke turns on (`DILATE_WORD`, else the loudest word mid-clip),
  2 frames up / hold 1.1 s / 8 down, pupil scale `1 + 0.42*d`. It is nudged off any blink so
  the change lands while the eye is OPEN (Kelly's order: realisation -> blink -> new state).

Three defects found and fixed on the way (all instruments, none cosmetic):
- **The mouth gate's default CROP could not see the close-up.** `qc_cartoon.py` defaulted to
  a 110-row box ending at row 385; the close-up mouth starts at ~389, so shot B scored
  mouth 0-6 px / r 0.65 / FAIL on a clip that measures r 0.929 in a 260-row box. Default is
  now 200:260:170:265 (the two-shot box). Widen the box, never the mouth.
- **Whisper stamped captions into silence.** "considering" 13.38-13.86 and "it." 13.86-14.18
  while the waveform is digital silence from 13.50: the gold highlight played over no voice
  with the jaw shut. `build_audio.py` now drops zero-length and tail-silence artifacts, then
  **anchors each part's words to that part's own spliced window** and rescales them onto its
  measured loud span (caption-over-silence 43 % -> 10 %), with a per-word tail clamp after.
- **A mask min/max span is not an object.** x264 leaves a single near-white row above the eye
  plate; `blink_qc` read a 2-row lid line as a 35 px plate (FAIL on a good blink) and
  `dilate_qc` started its "plate" on the brow and measured a 45 px pupil that never changed.
  Both now take the LARGEST CONTIGUOUS BAND, and a width invariant is waived on a <= 2-row
  lid line (a 1-px line has no measurable width).

Residuals, stated: the close-up crown clears the title card by 13 px (was 3 px before
SHOT_Z_B 0.86 -> 0.92) — visible, but it is the tightest hook in the set, so a taller
feature would need a lower close-up framing. Nod accents all land in the first 7 s (3 max,
earliest-first); the back half is carried by the take and the word-gap brow accents. The
active-word highlight can trail the voice by one word at a boundary (measured on
"Just considering": the gold sat on "Just" for ~1 frame of "considering").

| 2026-12-02 b | THE BAD APPLE (fruit) | 5 edge-tts lines spliced, one voice per fruit (`fruit/script_badapple.json`) | 24.71 s / 593 fr | one shot per line, long-take; grape answer shot at 16.4 s | mouth r 0.999, 0 closed-while-loud, 0 frozen, answer-shot brow rise 10 px with mouth 0, FACE_GATE PASS (static arms: 0 px change outside the face box) |

THE BAD APPLE details: `fruit/badapple_v1.mp4` (+ `badapple_send.mp4`, 341 KB). Cast apple
(round + stem, red, Guy), pear (pear shape + leafcap, yellow, Sonia) and grape (round + nubs,
purple, Aria) on a dark market shelf. Conflict on line 1, the pear's non-denial is the
reveal, and the grape — who has said nothing for 16 s — delivers the button: "It is the
pear. It is always the pear. He has been ripe since Tuesday." The answer shot rises the brow
10 px with the mouth at 0 px so the silence is visible; that is the beat the line depends on.

| 2026-12-02 c | THE COZY LOFT | edge-tts monologue `cozy2.wav` (32.61 s), `build_audio.py` splice, 9 parts | 32.61 s / 783 fr | wide -> cut at 21.00 s to head+shoulders | wide r 0.950 / r_ex 0.960, close r 0.952 / r_ex 0.957, 0 closed-while-loud, 0 frozen, pause 2.70 s, **brow asym PASS (L +8 / R -1, diff +9 px, outward 3 px)**, blink 5/5, dilate 28/28 -> 40/40 px, nod 3/3, sway body +8.7 / head -0.2 px, gaze L +8.0 / R +7.5 px |

THE COZY LOFT details: `brainrot/cozy_v1.mp4` (+ `cozy_send.mp4`, 398 KB), cast CAP
(SPEAKER_ROT=1, blue) on the warm set (BG_ROT=3), `ARTIC=2 STRESS=0.16 FACE_LEAD=2
ASYM_WORD=used DILATE_WORD=view SHOT_CUT_AT=21.0 SHOT_Z_B=0.92 FOOTER=`. Script (9 parts,
written this run): "My landlord calls this apartment cozy. / There is one window. / It looks
at a brick wall. / I asked about the light. / He said, you get used to it. / I have lived
here two years. / I am not used to it. / The rent is nine hundred dollars. / So I have a
view. It is just very close."

Craft added this run (AnimSchool / Justin Weg eyebrows + Lango AWN, note
`wizard_hut/studied/2026-12-02-one-brow-is-not-a-diagonal-brow.md`):
- **`brow_asym`**: symmetry is honest only for INVOLUNTARY expressions. Doubt, contempt
  and suspicion raise one brow more than the other, so a face with only a symmetric
  accent is a face that can only be surprised. One bar translates up 0.050 world (8.5 px)
  and 0.012 outward for 2-up/hold/6-down; the other holds. No rotation, so the
  diagonal-brow rejection is untouched. `brow_asym_qc.py` gates the DIFFERENTIAL rise
  (raised minus level >= 6 px) because a word accent lifts both bars legitimately.

Three instrument defects found and fixed (all measurement, all with a confident number):
- **`build_audio.py` skipped ALL part anchoring when one token merged.** The guard was
  `sum(script tokens) == len(asr words)`; Whisper heard "$900." for "nine hundred dollars"
  (54 vs 56), so no part was rescaled and "used to it." stayed stamped 15.40-16.00 over a
  loud span ending 15.35 — 46 % of active-word frames highlighted over silence. Grouping
  is now by PART WINDOW (nearest exact spliced window), never by count: over-silence
  36 % -> 9 %. The "$900." token was then split back into nine/hundred/dollars on its own
  span so the caption matches the voice.
- **`dilate_qc.py` excluded every frame after the take** (`i >= TK[0]`), so on a clip whose
  dilation lands after the button it printed "no clean rest frame" and then FAILed on a
  28 px "plate" (it was still searching the wide-shot box in the close-up). Rest windows are
  now the take + its settle, and the eye pair is located generically (widest white band that
  splits into two clusters) — 28/28 -> 40/40 px, plate width unchanged.
- **`sway_qc.py`'s lip mask matched the warm background.** BG_ROT=3's BG2 (117,71,36)
  satisfies `r-b>40 & g<80`, so the "mouth" centroid sat at x 447 and moved +22.7 px on a
  correct stance. Bound it dark (`max<110`) inside the face window; and a stance authored
  into silence legitimately has no lip pixels at both samples, so the tool now says "n/a"
  instead of quietly passing or failing.

Residuals, stated: the one-brow window is clamped to 12 frames (0.5 s) because a gaze dart
starts 16 frames later — full lift holds only 8 frames; the nod accents again all land in
the first 8 s (frames 17/109/175); the close-up shows the set's window post at the left frame
edge, accepted as "a window just out of frame" (moving the camera would slide the mouth out
of the gate crop).

| 2026-12-02 d | THE SEASONED PLUM (fruit) | 5 edge-tts lines spliced, one voice per fruit (`fruit/script_plum.json`) | 15.52 s / 373 fr | one shot per line + 1.62 s plum answer shot | mouth r 0.999, 0 closed-while-loud, 0 frozen, answer-shot brow rise 10 px with mouth 0, FACE_GATE PASS (0 px change outside the face box) |

THE SEASONED PLUM details: `fruit/plum_v1.mp4` (+ `plum_send.mp4`, 207 KB). Cast plum
(round + stem, purple, Eric) and a red pear-bodied tomato (leafcap, Ryan) on the dark shelf.
The first cast used the LEMON shape as the partner and the full-frame read killed it: the
cone ends plus arms on the widest row read as wings, exactly the wide-body trap in
`fruit-drama-engine` — re-cast as a pear body in one render rather than shipping it.
Script: "The label says prune. / You are a dried plum. / I am a plum that has been through
something. / You are wrinkly, Gary. / I prefer seasoned."
