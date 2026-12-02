# Cartoon learning loop — the kickstand (talking shorts / Roblox / Gumball / Cantina)

The standing mission: keep making talking cartoons, keep learning genres online,
and get better every run. A recurring cronjob (the kickstand) drives this regularly;
each run learns one thing, records it, produces one verified cartoon, and sends it
to Telegram. Geometry-only animation, code captions, real-audio mouth sync.

## Current target for the user's audio cartoons: Roblox blocky humanoids

Their references are Roblox 3D. Build cube-headed blocky avatars; never substitute
a 2D cutout/cel route, generated stills, or a sphere-based 'chibi' model.
Canonical builder: `brainrot/roblox_v2_render.py`, driven by `brainrot/make_audio_cartoon.py`.

```bash
cd /opt/data/shitpost-box/brainrot
export PYTHONPATH=/opt/data/shitpost-box/pylibs
export LD_LIBRARY_PATH=/opt/data/shitpost-box/syslibs/usr/lib/x86_64-linux-gnu
export RENDER_SCRIPT=/opt/data/shitpost-box/brainrot/roblox_v2_render.py
export RENDER_CHUNK=200 CARTOON_FPS=24 REUSE_VISEMES=1
python3 make_audio_cartoon.py <audio.wav> <words.json> '<TITLE>' <out.mp4>
```

Smoke-test the rig before any full render: run the renderer directly with
`BRAIN_ENV=<session.json> BRAIN_OUT=<dir>` and require the `ROBLOX2_RENDER_OK` marker.
Then render a short real-audio slice and read a face/body contact sheet.

Classify the user's sent MP4s with ffprobe plus a contact sheet before building:
a Suno lyric card supplies the audio as the score and its dark gradient as the
look; a gameplay video supplies footage and style. Never assume footage exists.

Anatomy constants that produce a readable Roblox silhouette: head-centered root at
Z=1.35; CUBE head with a flat face plate; body parts use NEGATIVE Z offsets
(torso -1.10, upper/lower arms -1.35/-1.85, legs -1.85/-2.45, feet -2.85); camera
at Z=0.10 with ortho scale 4.0. Full body must be in frame — head on top, torso
below, two legs with feet at the bottom.

## Canonical rig: roblox_v2_render.py

This is the current builder; the first `roblox_render.py` is historical.
- JOINTS: rotate pivots, never limb boxes. Put empties at shoulder (±0.56,0,-0.78),
  elbow (0,0,-0.62 below shoulder), hip (±0.27,0,-1.58) and knee (0,0,-0.66 below
  hip), and hang each segment below its pivot. Rotating a box about its own centre
  detaches the joint. Verify shoulder connection on a full-body contact sheet.
- ANIMATION: a standing speaker does not walk. Keep hip/knee rotation at zero and
  feet planted; drive idle breathing and blinks, then one hand gesture and a head
  nod from the speech accent. A constant walk cycle on a static speaker reads as
  motion without meaning.
- CAMERA: damp the follow (`camx += (target-camx)*0.06`) and push in on accents.
  A move too small to register on a multi-frame contact sheet does not exist —
  check framing variation there, not in the code.
- Match the source media's look: the user's supplied MP4s are Suno lyric cards with
  a dark gradient and no footage. Score against the base audio and use
  `gradient_bg()`; the linked X video supplies the visual target, not the audio.

Builder rules:
- Solid outline shells around cube geometry enclose and hide the whole character.
  Roblox avatars have no outlines: keep `outline()` a no-op.
- With a head-centered root, positive Z offsets stack the body above the head.
  Measure every limb from the head centre and negate downward offsets.
- Unlit emission shows no form: drive cel shading from `Geometry.Normal` DOT a key
  light (0.35,-0.80,0.48) through a `GREATER_THAN` threshold into a two-tone Mix ->
  Emission. This is what makes blocky faces and bodies read as 3D.
- Deliver at 24fps; the user rejects low-framerate motion. Exact audio lengths and
  h264+aac full decode are mandatory before sending.

## Verified builders (extend these, never invent a separate cast in a separate look)

All follow one pipeline: audio -> word timings -> per-frame envelope -> session.json
-> Blender frame render (Cycles 1 sample, pure emission, zero lights, Standard) ->
audio concat -> rawvideo encode with code captions -> mouth-diff QC -> contact sheet
-> compressed faststart send copy.

- **Audio-driven cartoon:** `brainrot/make_audio_cartoon.py` + `brainrot/roblox_v2_render.py`.
  The user's monologue audios drive the cast: real word-timed captions with active-word
  highlight, serif title, `by @waefrebeorn` + `MADE WITH SUNO` footer. Timed session
  mode (`mode: timed`, lines carry start/end seconds). 540x960/24fps.
  **The Suno wavs in `/opt/data/cache/scratch` do not survive the 24 h prune** (measured
  2026-11-24: `stinky_full.wav` and `life_full.wav` both gone while the shipped MP4s kept
  their AAC track). Recover a Suno performance by demuxing an old MP4
  (`ffmpeg -i old.mp4 -vn -c:a aac track.m4a`), or write a new monologue and synthesise it
  with `brainrot/build_audio.py SPEC.json OUT.wav OUT_words.json` (`parts[]` with `after`
  silence spliced between them, real onset shift, tail trim, spelling restore) and set
  `FOOTER=` empty — never label edge-tts audio as Suno.
  Vary script, shot framing and cast between runs; never change rig geometry inside
  one series.
  Continuity knobs on the clean renderer (added 2026-11-23): `SPEAKER_ROT`/`BG_ROT`
  (make_audio_cartoon.py) and `HUE_SHIFT` degrees (clean_render.py rotates head/body/
  acc/lip only — brows stay dark, eyes stay white). Rotate them every run so clips never
  repeat. Overlay law: auto-fit the serif title (measure textbbox, shrink 56→44) — a
  fixed 56px clips 'FREE EVERYTHING' at 540px. If only the overlay is wrong, re-run the
  caption pass from `frames_<base>/` raw JPEGs and re-encode; do NOT re-render Blender.
- **Brainrot (TTS-chanted, shorter):** `brainrot/make_brainrot.py` + `brainrot_render.py`.
  Italian-brainrot hybrids (shark+sneakers, croc+bomber, cup ballerina, log+bat,
  ninja cup, elephant cactus); it-IT TTS; vertical 360x640. Canon:
  `wizard_hut/studied/brainrot_canon.md`.
- **Cantina/Clippie fruit drama:** `fruit/make_fruit.py` (driver) + `fruit/render_fruit.py`
  (Blender). Rebuilt 2026-11-24 from this spec after the purge — the earlier
  `fruit/` builders were gone. Talking fruit, one speaker per shot, stable set
  (gradient + shelf), conflict in line 1 -> reveal ~2/3 -> BUTTON last. Script
  format: `fruit/script_aisle.json` (cast voices/palettes + `lines[]`). Run:
  `PYTHONPATH=/opt/data/shitpost-box/pylibs python3 make_fruit.py script.json out.mp4`.
  `references/cantina-and-fruit-drama.md`, plus `references/fruit-drama-engine.md`
  for the engine details (sRGB, ASR spelling, scene cutting).
- **Gumball mixed-media:** `mixed_world/make_mixed_world.py` (driver) +
  `mixed_world/render_mixed.py` (Blender). Photographic plate on an image plane
  INSIDE the scene, ground line measured from the plate's pixel gradient, 3D cel cast
  plus a flat pixel cutout in the same frame. Run:
  `python3 make_mixed_world.py script.json track.wav words.json out.mp4`.
  Engine detail and the three laws: `references/mixed-media-engine.md`. The old
  `studied/gumball_mixed_media.md` canon was purged; the current one is
  `studied/2026-11-24-mixed-media-law.md`.
- **Flat humanoid engine:** `cartoon24/cartoon24_render.py` + `canon24/`, `persona/`.
- **Mixed-world gains (2026-11-27, FOUR POUNDS):** plate-relative exposure (p80 of the
  body's own screen rectangle, not a ground band), a separate contact shadow at the feet,
  and plate-sigma grain added under the captions. Two-hander audio comes from
  `mixed_world/build_dialogue.py` with explicit `bounds`, gated before the render by
  `mixed_world/gate_mixed.py` (six mouth states, mouth measured from the diff bbox).
  Details in `references/mixed-media-engine.md`.

## Staging law (one action at a time) + the music-bed laws — learned 2026-11-24

Source note: `wizard_hut/studied/2026-11-24-staging-one-action-and-music-bed.md`
(Animation Mentor / Nathaniel Seymour staging tutorial + VSQUAD staging guide).

- **One action at a time.** Whoever is not speaking stays still; a second
  simultaneous movement splits attention and the viewer follows neither. On the
  clean rig the mouth owns the loud frames, so blinks are authored in the gaps
  (procedural: frames 48+n*106, ~4.4 s; 1 frame to close, 2 held, 2 to open, eye
  plate keeps full width and squashes to 0.006 — a lid line, never a missing
  eye). Start the schedule after frame 48 so the face-QC picker (which renumbers
  0..5) always sees open eyes.
- **A pause after a key pose is the period at the end of the sentence.** Holds are
  authored. Slow anticipation -> fast action -> slow recovery.
- **Ground the figure.** A thin stage line under the feet plus a flattened shadow
  ellipse behind them (y=+0.22 so the depth test keeps it behind the feet and off
  the face). No stage line = the character floats.
- **Check the FULL frame, not the face crop.** Arms at x=±0.80 left 26 px of
  background between arm and torso — detached sleeves, the "stuck-on junk"
  complaint in the other direction. Correct position is contact: inner arm edge
  0.51 vs torso edge 0.50 (±0.66), with separation from the 0.86-brightness arm
  shade step (measured lum 148 arm vs 161 torso) instead of a gap.
- **The caption band hides everything below 74.5% of H.** At ortho 5.0 / cam z
  0.35 the feet sat at 787 px and were captioned over in every prior clip. When
  the song or script is about feet, legs or floor props, reframe: ortho 5.68 +
  camera z 0.05 puts head top at 90 px and feet at 700 px, 15 px above the band.
  Landmarks at 540x960 for that framing: brows 217-231, pupils 252-273
  (x 216-232 / 307-323, symmetric about 269.5), mouth top 283-286, width 88-90,
  torso row 437. `face_qc.py` BOX is (100,110,440,430); `measure2.py` bands are
  updated to match. Camera push-in is 0.08 world units across the clip (1.4% of
  frame) — enough that the shot is not a locked-off slab, never competing with
  the jaw.

## Music-bed law (Suno track driving the rig) — learned 2026-11-24

- **Recovery:** the scratch wavs are pruned every 24 h, but the shipped MP4s keep
  their AAC track. `ffmpeg -i old.mp4 -vn -c:a pcm_s16le out.wav` recovers the
  user's real Suno performance (verified by spectrogram: stereo, continuous
  harmonic bands + regular beat transients -> music, not a TTS monologue). Prefer
  this over writing another synthetic monologue, and keep `FOOTER=MADE WITH SUNO`
  when the audio really is Suno.
- **Never rescale ASR word times on a music bed.** The driver's rescale existed
  for edge-tts (whisper stamps word one at ~0.0 while the TTS pads ~0.5 s). On a
  song the mix is loud from t=0, so the "loud span" starts at 0.12 s while the
  first vocal word is at 1.18 s — a constant -1.07 s shift, captions a full
  second ahead. Correct only when `_wf < 0.35` (the zero-stamp tell) and there is
  no music bed; otherwise print `ASR word timings kept as-is`.
- **Band-limit the envelope to the vocal.** Full-band RMS on a Suno mix is kick
  and bass, so the mouth pumps on the beat. `VOCAL_BAND=1` adds
  `highpass=f=260,lowpass=f=3400` in `make_audio_cartoon.py` **and in
  `verify_mouth.py`, `qc_cartoon.py` and `e2e.py`** — a gate measuring a
  different band than the driver measures nothing. Measured on the 86 s cut:
  r(mouth, vocal env) 0.971, 0 closed-while-loud, 0 open-in-silence, redraw 32%,
  hold median 3, mouth 0.00-1.00 (mean 0.573).
- Cut length is a craft decision: end on the thesis line, then fade 1.9 s
  (`afade=t=out:st=...`) rather than truncating mid-phrase. 86 s of one static
  speaker is the ceiling for this rig; past that it needs a second shot.
- **A sung envelope has no gaps, so the mouth freezes.** Band-limited RMS through
  a held note is near-constant; median-of-3 + hold then locks one open shape for
  up to 1.1 s (measured: nine runs of 0.42-1.08 s on the 86 s cut). `ARTIC=1`
  puts a 2-frame consonant contact on every word onset (frames i0-1 and i0,
  `mouth *= ARTIC_DIP` default 0.45, floor 0.12): hold median 26 -> 16 frames,
  median hold 2. Contacts are anti-correlated with the envelope BY DESIGN, so
  `verify_mouth.py SESSION AUDIO FPS WORDS.json` now reports r **excluding
  word-onset frames** (0.792 raw -> 0.976 excluding) and gates on that; the
  contacts stay covered by closed-while-loud and the frozen-run check.
- **Song-mode gate numbers are not speech numbers.** A sung vowel legitimately
  sustains ~0.7 s, so `qc_cartoon.py` takes `FROZEN_MIN` (default 10 frames =
  0.42 s, the speech rule; use 18 = 0.75 s for a song) and prints the value it
  used. State the threshold in the report instead of quietly widening it.

## Closed-lip contacts + gesture lead (Lemay) — learned 2026-11-26

Source note: `wizard_hut/studied/2026-11-26-closed-lip-contacts.md`
(Brian Lemay, *Lip Sync Book*; cross-read Animation Mentor *Animating Musical Shots*).

- **An envelope cannot see a stop.** The loud vowel after the "m" of "more" keeps the
  jaw number high *through* the m, so an RMS mouth is widest exactly where a human lips
  close. Lemay's rule: closed-mouth sounds (B F M P V, clenched C/S, puckered W/Q) get a
  contact ON the sound or ONE frame before, held >= 2 frames; never draw the shape after
  the sound (the old light-vs-sound folk rule is the dub look).
- Implemented as `ARTIC=2` in `make_audio_cartoon.py`: for a word starting with
  `bfmpvwq`, opening at `i0-1..i0` is multiplied by 0.55 and floored at
  `ARTIC_CONTACT` (0.12). Measured on the 52.6 s thermostat track: 55 closed-lip
  contacts, r excluding onsets 0.962, 0 closed-while-loud, redraw 37%, hold median 2.
  `ARTIC=1` (dip on EVERY onset) measured r_ex 0.962 but redraw 43% and hold median 1 —
  uniform contacts are chatter, and Lemay's rule 3 already says do not draw every vowel.
- **Floor, not seal.** 0.0 opening on loud audio is what the numeric gates count as
  closed-while-loud, and this rig has no lip-press control. 0.12 (~3-5 px) is the press
  it can draw. Never edit the checker to license a seal; fix the rig when it grows a
  press control.
- **Gesture leads dialogue by 4 frames, not 2.** `clean_render.py`'s living-hold brow
  accent now ramps at offsets -4..+4 (0.30/0.55/0.80/0.95/1.0). Brow still translates
  vertically only; a rotated brow remains the diagonal-brow rejection.
- **Do not expect closed-lip contacts to raise r.** They are anti-correlated by design;
  read `r excluding word-onset contacts` and the closed-while-loud count instead, and
  count the contacts that actually fired (the driver prints the number).

## Business in the hold: gaze darts, and the pose the rig cannot take (Sintay/Kelly) — learned 2026-11-29

Source note: `wizard_hut/studied/2026-11-29-one-character-shot.md` (Keith Sintay,
*Keeping Your Character Alive: Making the Most of a Long, One Character Shot*, Animation
Mentor 2010, read in full; cross-read Shawn Kelly *Interior Monologue* and Carlos Baena
*The Art of the Tracking Shot* from the same issue).

- **A one-character shot needs goal / conflict / disaster and a reaction.** Sintay: the goal must be
  specific, the conflict is what makes the victory worth anything, and "don't give them their goal —
  winning can be boring". Then show the reaction. For a Suno slice we cannot rewrite, choose the cut
  for that shape: setup (goal) -> contradicting line (conflict) -> a last line that refuses the goal.
- **Two or three MAJOR poses, and the acting is BUSINESS inside them.** The rig only ever had one
  pose plus a button take, so the clip read as a slab with a jaw. Sintay's complaint is about
  staging, not about render quality — do not answer it with shading.
- **The pupils were the one hardware channel nothing drove.** "Business inside the pose" and
  "searching eye movements" both land on the same control, and a pupil translate is safe: it cannot
  rotate a brow, cross the face, or move the head out of a measurement crop.
- Implementation: `make_audio_cartoon.py` writes a per-frame `gaze` array (session key `gaze`),
  `clean_render.py` translates each pupil in X by `GAZE_X=0.045` world = **7.6 px** at 540x960
  (169 px/world; the eye plate leaves 0.098 world of margin, so 8 px of white stays on the far side).
  A dart is 2 frames in, ~0.7 s hold off-camera, 3 frames snapping back to the viewer before the next
  word, and **maximum 3 per clip** (uniform darts are chatter).
- **A dart belongs in a gap the MOUTH is also quiet in.** Gaps come from word timings, but on a music
  bed the band envelope keeps the jaw flapping through an instrumental fill, so a word gap can still
  measure mouth 0.68 — the first build put a dart on exactly that gap and it fought the jaw. The
  driver now skips any window whose mean mouth is > 0.45 (measured: 3 of 5 candidate gaps skipped at
  0.68 / 0.74 / 0.77, 2 darts kept at gaps 2.96 s and 2.88 s). Darts also stay out of the still
  window and out of the take, which own their frames.
- **The second MAJOR pose is a framing move this rig cannot take yet.** The cheap version is a stepped
  ~7% punch-in, but `qc_cartoon.py` / `verify_mouth.py` measure a FIXED crop (200x110 at 170,275):
  a reframe slides the mouth out of it and the gate scores different pixels than the rig drew. Logged
  as a residual, not claimed. Do it only together with a crop that tracks the framing.
  **RESOLVED 2026-11-30** as a CUT to a close-up plus a per-shot gate box — see the Wong section above.
- **Prove the dart on pixels, not on the session.** `brainrot/gaze_qc.py MP4 SESSION fA fB` measures
  the dark-pixel column centroid inside each eye plate on two encoded frames: both pupils must move
  the SAME direction by the same amount or it is a face fault, not an eye beat.
- **Budget the ASR, it is the real cost of picking a slice.** `brainrot/asr_words.py AUDIO.wav OUT.json
  [model]` writes the plain `[word, start, end]` list. Measured on this box: `small.en` took ~10 min
  for 118 s of the recovered Suno track (the model itself had to download the first time), which is
  the entire slice-selection step — transcribe the SOURCE once with `small.en`, pick the window, and
  spend the expensive `large-v3-turbo` pass only on the 20-30 s cut (or skip it and keep the small
  transcript when it reads clean, which it did here). Never start a turbo pass on a full song while
  a Blender render still has to run on the same single core.

## Stance / weight shift: the second major pose the rig CAN take (Garcia + Mendenhall) — learned 2026-11-29

Source note: `wizard_hut/studied/2026-11-29-weight-shift-stance.md` (Alejandro Garcia,
*Physics of Balance & Weight Shift*, Animation Physics/CC-BY-NC-SA, read in full; cross-read
Brian Mendenhall, *7 Things All Animators Need to Start (or Stop) Doing Right Now*,
Animation Mentor 2017).

- **Symmetric is the mannequin.** "Balance is not the same as symmetry and symmetry is not
  the same as balance." A dead-centred standing figure is the shape the previous run could
  not fix by staging, because a reframe breaks the fixed face crop. A weight shift fixes it
  without moving the camera.
- **Contrapposto is an OPPOSITION, not a slide.** Weight on one foot: hips rise on that
  side, shoulders drop on that side. In blocky geometry that is torso roll +2.2 deg about the
  camera axis (Y) with the hip band counter-rolling -1.2 deg, all over planted feet.
- **The head is what makes it safe.** Vilppu (quoted by Garcia): the shift "extends to the
  neck and head, going up, which tends to move in the opposite direction again." Head, brows
  and mouth counter-translate -0.28x of the body shift, so the head stays level and inside
  the gate crop. Measured on the encoded clip: body +8.7 px, head -2.0 px, mouth -2.5 px.
- **Never let a rotated arm lose contact.** Arms roll about their OWN centres, so at the top
  of the arm the inner edge walks 2-3 px off the leaning torso: measured row-span runs
  141-191 / 194-363 / 366-416 = a hairline of background each side, i.e. the "stuck-on junk"
  complaint at 3 px instead of 26 px. Fix: arms and hands drift 0.015 world INWARD while
  swayed. Re-measured: one contiguous run on every row 420-520.
- **One shift per clip, in a PAUSE.** One action at a time: the shift is authored into the
  longest word gap after 22 % of the clip whose band envelope is quiet (mouth mean < 0.45)
  and which no gaze dart, still window or take already owns. 10 frames of 70 % ease-out
  (`1-(1-u)**2.2`), then held to the end — that held stance IS the second major pose.
  Measured: 3 of 4 candidate gaps skipped (0.73 mouth mean), shift at 13.48 s, frame 326.
- Implementation: driver writes session key `sway` (0..1 per frame); `clean_render.py`
  reads it with `SWAY_X` 0.055 world (= 9.3 px @540x960) and `SWAY_ROLL` 2.2 deg; the body
  group is torso 1.0x, arms/hands 1.0x with the inward drift, hip band 0.35x, legs and feet
  0x. Head counter-shift is `-0.28*SWAY_X`. `face_qc.py` pops `sway` like `still`/`take` —
  a stance in the anatomy gate scores the pose, and the brow/pupil bands are absolute rows.
- **Prove it on encoded pixels:** `brainrot/sway_qc.py MP4 SESSION fA fB` reports the
  character-column centroid in the torso band (must move >= 5 px), the head band (<= 4 px)
  and the mouth lip-colour centroid (<= 4 px, inside 196..344). A body that does not move
  means the stance never reached the render; a head that moves means the mouth gate is
  scoring pixels the rig did not draw.

## Overlap is a timing offset, and the frame must be a place — learned 2026-11-30 (run 2)

Source note: `wizard_hut/studied/2026-11-30-overlap-and-the-place.md`
(Anthony Wong, *Overlap and Pendulum Motion in Animation*, Animation Mentor 2026-04-28, read
in full; cross-read characterbazaar *Staging in Animation* + mimiccartoon *2.5D layers*).

- **"Overlap is a product of timing offsets between parts."** Wong's chain is "four cars
  leaving and arriving at slightly different times": base moves first, each joint offset 1-2
  frames, most drag where the base is FASTEST, the trailing part peaks a few frames after the
  base stops. It is not a new control, it is the same control read late.
- Implemented on the head chain (torso = base, skull = joint 1, silhouette hardware = joint 2):
  `HEAD_LAG=3` reads the `sway` array three frames late for the head counter-shift,
  `FEAT_LAG=2` reads the head offset two frames late for the cap/antenna/ear/fin/crown. The
  face parts (skull, plate, eyes, pupils, brows, mouth) always share ONE offset — a jaw that
  trails its own skull reads as a broken face, not as overlap.
- **Measured on encoded pixels against a control build** (`brainrot/feat_lag_qc.py DIR_A DIR_B
  F0 F1`: plate top row vs cap top row, then each track's pop frame): control 0 frames, lagged
  build **+2 frames** — the cap holds its pre-pop row for two frames while the plate jumps
  18 px, then snaps after it. The same instrument verifies the stance lag on a synthetic `sway`
  ramp at frame 300: the head settles at f302 with `HEAD_LAG=0` and f305 with `HEAD_LAG=3`,
  both on the identical final column.
- **Never measure an overlap claim across TWO framings.** The first QC pass ran frames 590-616
  straight over the `shot_cut`, so a 40 px framing change swamped the 18 px head move and the
  lag correlation reported +6 for BOTH builds. Measure inside one shot.
- **A colour mask that excludes the object reports a perfect score on nothing.** The cap is
  `body*0.86` = (109,157,206), brighter than the "dark blue" window the first mask used, so it
  measured the skull and printed the same gap for both builds. Match the colour actually in the
  frame and sanity-check the mask's pixel count.
- **A gradient with no edges is a void, not a background.** The staging pages converge on
  foreground/midground/background, overlapping elements, atmospheric perspective and LOW
  background contrast. One corner edge (two wall tones 10 % apart) + a baseboard + one framed
  window turns the shot into a place for 11 boxes, all at `y >= +0.54` (behind the rig) and
  above the caption band, so nothing can cross the face or the type. `DEPTH=0` restores the
  bare gradient.
- **A bare light rectangle reads as a floating panel** (measured on the first probe). A pane
  with a dark frame and a mullion reads as architecture and motivates the light. Keep the whole
  frame inside the visible x range (±1.60 at ortho 5.68) or it reads accidental.
- **The stance can still refuse to fire on a loud music bed** (this 33.5 s cut: candidate gaps
  measured mouth mean 0.67-0.74 and the one quiet gap fell before the 22 % mark), so the
  head-drag path is verified on a synthetic `sway` session, not on the shipped clip — say which
  one the number came from.

## Pose as a drawing: the second MAJOR pose is a CUT (Wong) — learned 2026-11-30

Source note: `wizard_hut/studied/2026-11-30-pose-as-drawing-and-the-second-framing.md`
(Anthony Wong, *Building Appealing Character Poses for Animation*, Animation Mentor 2026-04-07,
read in full; cross-read storyboardart.org *Character Acting in Animation*).

- **"When you animate, think energy; when you pose, think drawing."** Criteria: meaning,
silhouette, line of action, contrapposto. The named failure is all the acting hidden inside the
silhouette plus a symmetrical body — and the CG-specific one: **straight verticals and
horizontals parallel to the frame edges look dead.**
- **A zoom cannot be the second pose on this rig — it is geometrically blocked, not taste.**
Title rows 14-78, caption band from 715: a 7-8 % punch-in from the wide framing walks the head
top (y≈90) into the title and the feet (y≈700) into the band.
- **The second pose is a CUT to a closer shot** (session `shot_cut`; `SHOT_ORTHO_B` / `SHOT_Z_B`
in `clean_render.py`). Solve the framing from the ROWS THAT MATTER instead of guessing an ortho:
ears top y=100, face-plate bottom y=560 → 1.72 world over 460 px → 267 px/world → ortho 3.60,
cam_z 0.86. The first attempt (ortho 2.60 / z 1.18) cropped the skull at the frame edge with a
dead band of chin under the mouth.
- **Anchor the cut where the meaning flips:** `take[0]`, else the LAST word-gap accent (the button
line's first word), else `still[1]`; require ≥35 % of the clip on the wide shot and ≥1.2 s on the
close-up, or refuse the cut and print why.
- **A loud music bed can leave NO authored pause at all.** Measured on a 35 s verse: all five
inter-word gaps had band-envelope mouth means 0.56-0.77, so neither the still window nor the take
fired. Say so in the report — the button is then carried by the cut plus the word-gap brow accent.
- **A two-shot clip scored by one fixed mouth crop measures nothing.** `qc_cartoon.py` takes
`CROP=w:h:x:y` (one box, 200x260 at 170:265, covers both framings because the mouth is the only
lip-coloured geometry) and reports metrics **per shot**, gated on the weaker one.
`closed-while-loud` must use each shot's OWN `min(hs)`; a global min from the wide shot means the
close-up can never register as closed. `face_qc.py` pops `shot_cut` — a 6-frame hardware sheet
must be one framing.

## Brows lead the face (lead and follow INSIDE the face) — learned 2026-12-01

Source note: `wizard_hut/studied/2026-12-01-brows-lead-the-face.md` (Shawn Kelly,
*How to Get Great Expressions and Animate Faces*, Animation Mentor 2014-12-09, read in
full; cross-read Richard Williams *Animator's Survival Kit* Lesson One and animatingkids
Recipe 12 Double Take).

- **"The face is one cohesive unit."** Kelly's named failure is a rig with "a gajillion
  different little parts moving independently"; the fix is lead and follow applied to the
  face — never key every face shape on the same frame. **The eyebrows almost always lead
  expressions**, by "a frame or two"; the brows push and pull the eyes around.
- **Milt Kahl (via Williams): don't change the expression during a broad move.** Stage
  the change before the move or at its end, where it can be seen.
- Implemented as `FACE_LEAD=2` in `clean_render.py`: the take's brow weight is read TWO
  FRAMES AHEAD of the eyes, so the brow pops while the lids are still shut and the eyes
  open into a brow that is already up. Measured on encoded pixels with
  `brainrot/face_lead_qc.py DIR_A DIR_B` (same session, two builds): control lead 0
  frames (brow onset f304, eyes reopen f304), lead build **brow onset f302, lead 2**.
- **A forward read of a dict filled inside the same loop returns 0.** Writing `TKR[i]` in
  the render loop and reading `TKR[i+FACE_LEAD]` never finds the future key, so the brow
  never popped at all (measured 15 px LOWER than the control). Precompute the whole track
  before the loop.
- **A QC mask can measure the wrong object and still print a number.** The first version
  searched x 100..440 for white and reported a 613 px "eye plate" — that was the bright
  window pane. Restrict the box to inside the head (x 190..350 at the close-up scale).
- **Measure the pop's ONSET, not argmin of the brow row.** The absolute highest brow row
  mixes the head's motion with the lift; the honest instrument is the first frame whose
  brow row rises >= 6 px, against the frame the pupils reopen (the pupil scale is a hard
  switch, so eye state is discrete). Residual stated: the lead build's peak row is 3 px
  lower than the control's because by the accent frame it is one frame into the settle —
  timing bought with amplitude, deliberately.
- **`SHOT_CUT_AT=<seconds>`** (driver env) overrides the cut anchor with the same
  35 %/1.2 s guard, for cuts where the meaning flips on an earlier line than the take.
  On THE SOLUTION the flip is "and we don't have it", which opens a 4.16 s pause: cutting
  there puts the pause AND the button in the close-up instead of 12.4 s of wide first.
- **A close-up can see past the end of the set.** At ortho 3.60 the visible x range is
  ±1.06 world and the framed pane starts at x 0.86, so the close-up shows a window post
  plus a bright pane cropped by the frame edge (measured: post at x=490 of 540, pane
  506-539, colour 203,143,207). It reads as a window just out of frame rather than junk.
  Accepted, not fixed: moving the camera left enough to clear it (about -1.0 world) would
  slide the mouth out of `qc_cartoon.py`'s fixed crop.

## Blink for a reason, and the pupil is a channel (Kelly / Krinsky) — learned 2026-12-02

Source note: `wizard_hut/studied/2026-12-02-blink-for-a-reason-and-pupils.md` (Shawn Kelly,
*Blink for a Reason*, Animation Mentor 2019, read through; Animation Mentor / Natasha
Krinsky, *How to Animate Blinks and Eye Movements for Subtlety*, 2025).

- **"Blink every 2 seconds" is the robot tell.** Kelly, on the rule everyone is taught:
  *"But it's wrong"* — animate to it and the audience wonders whether your character is an
  android (his example is Ex Machina's Ava). The clean rig blinked on
  `(i - 48) % 106` = a 4.42 s timer in every clip: the exact failure. `blinks` replaced it
  (driver) / `BLINKV` (renderer): authored on **shifts of thought**, i.e. words that open a
  new phrase (word starting after a >= 0.35 s gap), lid fully OPEN on the new word — close 3,
  hold 2, open 3 (Krinsky: 3-5 down, brief hold, 2-4 up). Max 3, >= 2.2 s apart, kept out of
  the still, the take, the nods and the darts. `BLINK_SCALE=0` restores the timer.
- **Kelly's order inside a change is realisation -> BLINK -> new state.** The blink is the
  cut (Murch: we blink to cut the film of our own lives) and the audience reads the new state
  AFTER it. So never measure the state change on the blink frame.
- **Comedy gets the DOUBLE blink**: *"a long pause, with two wide-eyed blinks would be funny
  and played for comedy"*. Implemented 6 and 16 frames after the take's pop, and an authored
  blink is allowed to OVERRIDE the take's held-open eyes (`_tkeye`) or the double never fires.
- **The pupil was the last undriven channel.** Krinsky: pupil changes belong WITH a blink or
  a dart — layered brow/lid/pupil is what reads as flesh. `dilate` is a 0..1 array on the word
  the joke turns on (`DILATE_WORD`, else the loudest word in the middle 30-85 %), 2 frames up,
  hold ~1.1 s, 8 down, pupil `scale = 1 + 0.42*d` in X and Z. At full dilation the 17.6 px
  pupil becomes 25 px and still leaves 13 px of white in the 50 px plate. Nudge the dilation
  off any blink (+5 frames) so the change lands on an open eye.
- **Prove both on encoded pixels**: `brainrot/blink_qc.py MP4 SESSION` (white plate height
  collapses to a lid line, width invariant) and `brainrot/dilate_qc.py MP4 SESSION` (pupil
  dark-box width at a rest frame vs the peak, both eyes, symmetric within 2 px). Measured on
  THE FREE ALARM: blinks 5/5 (plate 34-58 px -> 1-2 px), dilation 17/18 -> 25/24 px.
- **Mask traps that fired twice in one build**: (1) a min/max row span picks up a single
  x264 near-white row 30-70 px above the plate and reports a 2-row lid line as a 35-row
  plate; (2) a `b >= 246` white mask also catches JPEG ringing around the DARK BROW, so the
  "plate top" lands on the brow and the pupil probe measures a 45 px "pupil" that fills its
  whole window and never dilates. Ask for `r,g >= 245, b >= 248` (eye white is ~250,250,252;
  cream face plate is 255,253,228) and take the LARGEST CONTIGUOUS BAND. A width invariant is
  meaningless on a 1-2 row lid line — waive it explicitly rather than "fixing" it.

## One brow is not a diagonal brow (asymmetry) — learned 2026-12-02 (run 2)

Source note: `wizard_hut/studied/2026-12-02-one-brow-is-not-a-diagonal-brow.md`
(Justin Weg, AnimSchool *Animating Eyebrows*; Keith Lango, *'Inspired 3D' Lip-Sync and
Facial Animation Part 2*, AWN; cross-read AnimSchool *Animating the Head*).

- **Symmetry is only honest when the emotion is involuntary.** "Involuntary reactions,
  like surprise or fear, tend to make the brows more symmetrical. Voluntary emotions such
  as curiosity, suspicion, or contempt tend to create asymmetry." A rig with one symmetric
  brow accent can only be surprised — which is why the clean face read as a mask even after
  blinks, darts and dilation landed.
- **Asymmetry is a translation, not a tilt.** The rejection is a ROTATED brow bar; one
  horizontal bar rising is a different control. `brow_asym: [[f0, f1, side]]` (driver
  `ASYM_WORD`, `ASYM_SIDE`, `ASYM=0`), renderer `ASYM_LIFT` 0.050 world (8.5 px) +
  `ASYM_OUT` 0.012 outward, 2 frames up / hold / 6 down. The outward travel is the honest
  approximation of Weg's "the inner brow pulls out" on a single rigid bar (arcs cannot be
  keyed) — log it as an approximation.
- **Clamp the hold, do not cancel the dart.** A gaze dart 16 frames later forces the window
  down to 12 frames; the 8-frame full-lift hold still reads. Check `gaze[]` before choosing
  f1 or the two beats overlap (measured on the first session build: the dart's snap-back
  landed on the brow's ramp).
- **Gate the DIFFERENTIAL rise, not the absolute row.** An ordinary word accent lifts BOTH
  bars, so an absolute check scores that as the feature. `brainrot/brow_asym_qc.py` requires
  raised-minus-level >= 6 px, level <= 4 px, outward >= 1 px and level bar <= 1 px. Measured
  on THE COZY LOFT: L +8, R -1, differential +9, outward 3 px.
- **A short window moves the peak.** On a clamped 12-frame window the old `f0+9` sample
  landed on the settle ramp and read a third of the lift; the default now samples the middle
  of the hold.

## The mouth is impressionist, and the caption track is its own measurement

- **Lango: "animating speech is not animating letters."** Opens and closes are "more than
  75%" of lip sync; a literal viseme per letter pops (open->closed->open in three frames).
  The median-of-3 hold and the 2-frame contacts are the right floor.
- **"Hit the sound shape at least two frames before the sound is heard"** — sight is
  processed faster than sound, so a same-frame envelope lip-sync reads late. Not yet keyed
  on this rig (the envelope is same-frame by construction); the best lag is measured and
  reported rather than assumed.
- **Part anchoring must not depend on the token count.** `build_audio.py` used to run its
  per-part rescale only when `sum(script tokens) == len(ASR words)`; one merged token
  ("$900." for "nine hundred dollars") silently skipped anchoring for EVERY part, leaving
  three words stamped over silence (46 % of active-word frames). Group by PART WINDOW
  instead — the splice times are exact — and print a words-per-part table so a mismatch is
  visible. Caption-over-silence 36 % -> 9 %.
- **A caption that contradicts the voice is still a defect.** The ASR token "$900." was
  split back into nine/hundred/dollars across its own span (each word getting a share of the
  highlight time) so the band reads what the voice says.

## Caption timing is a measurement too (2026-12-02)

- **Whisper stretches a word into the silence that follows it**, and the caption track — not
  the mouth — is what goes wrong. Measured on THE FREE ALARM: "considering" 13.38-13.86 and
  "it." 13.86-14.18 stamped over DIGITAL silence from 13.50, so the gold active word played
  over no voice with the jaw shut (the envelope-driven mouth was right; the words were wrong).
- **Anchor words to the part windows you spliced.** `build_audio.py` knows each part's exact
  start (lead + sum of previous parts + `after`), so it now rescales each part's words onto
  that part's own measured loud span, then clamps any remaining tail to the last loud 20 ms
  frame. Caption-over-silence went 43 % -> 10 % on the same track; it prints BEFORE/AFTER, so
  the number is in the build log rather than assumed. Also drop zero-length ASR tokens and any
  word that BEGINS inside the constructed tail silence (Whisper invents "it's main"/"feel"
  there), or the button search anchors on nothing.
- **A gate box that cannot see the shot is a measurement fault.** `qc_cartoon.py`'s default
  `CROP=200:110:170:275` stops at row 385, one row above where the close-up mouth starts; it
  scored THE FREE ALARM's close-up at r 0.65 / 27 closed-while-loud / FAIL while the same
  frames measure r 0.929 in `200:260:170:265`. The default is now the two-shot box. Widen the
  box, never the mouth.

## Head sync beats lip sync, and the phrase is the unit (Goldberg) — learned 2026-12-01 (run 2)

Source note: `wizard_hut/studied/2026-12-01-goldberg-phrasing-head-sync.md`
(Eric Goldberg, *Character Animation Crash Course!*, ch. "Lip-Sync" + "Animating to
Music", pp. 151-179, read in full; cross-read Animator Island *Animating to Music*).

- **"Head and body sync is more important than actual lip-sync."** Goldberg's proof is
  the 40s Warners unit (mushy articulation, assured head accents) and Marvin the Martian,
  who convinces with **no mouth at all**. The clean rig had the face carrying everything;
  it now gets a second, coarser channel.
- **Phrasing: accents AND dips.** "Listen to the track over and over to find and memorize
  the proper accents and dips" — the dip is the anticipation before the hit. "Not every
  word or thought should have a separate pose" (ants in his pants). "Be telegraphic:
  spend very little time getting to the pose, spend more time once you arrive."
- Implemented as session key `nod`: the driver marks the first word of every spoken
  phrase (word starting after a >= 0.38 s gap), max 3, >= 1.6 s apart, never inside the
  still, the take, or a gaze dart. `clean_render.py` plays it as 2 frames of DIP UP
  (+0.30/+0.55), a 2-frame hit DOWN (0.55/1.00), a 3-frame hold (0.96/0.88), then an
  8-frame settle; `NOD_AMP` 0.034 world = **5.7 px** at 540x960, vertical only.
- **Prove it with the PLATE, not the mouth.** `brainrot/nod_qc.py MP4 SESSION` decodes
  f0-3 and f0+1 from the encoded file and reads the cream face-plate top row (40+ px
  wide inside x 190..350, y 100..430) plus the brow bar span. Measured 3/3 PASS: plate
  +6 / +6 / +8 px, brow span 114/116/115 (d0 = no roll).
- **Three masks lied before that one worked**, all with a confident number: the LIP mask
  is legitimately empty on the dip frame (mouth closed) and reported 0 px on good nods;
  an unbounded WHITE mask found the serif title and captions (a "plate" spanning rows
  35-925); a bright-all-channels mask found the cream HANDS and the plate itself and
  reported a 57 px jump on a 6 px nod. Window the probe in x AND y, and pick a colour
  that is unique to the object (plate cream 255,253,228 vs hands: same — hence the
  40-px width and the fixed box).
- **The beat is the pause BEFORE a line, never the tail.** On a TTS track the trailing
  silence is usually the longest run in the last third (measured 2.41 s after the last
  word vs the real 2.04 s pre-button pause): the still landed on dead air and `take`
  came out `[0,0,0]`, so the button had no pop. Exclude runs that start after the last
  word's end before choosing the beat.
- **A title auto-fit measured against the frame is not an auto-fit.** `getbbox()[2] <
  W-40` still allowed a 32 px title drawing 512 px wide on "THE ELEVEN DOLLAR SOAP",
  touching both edges; the centred draw uses the advance width, which is wider than the
  bbox. Budget `W-92` and, when a title is 22+ characters, shorten it (`THE $11 SOAP`
  = 434 px at 52 px).

## Stress weighting + the music-bed beat (drawnfilms / Animperia) — learned 2026-11-28

Source note: `wizard_hut/studied/2026-11-28-stressed-words-and-vocal-envelope.md`
(drawnfilms.com lip-sync guide + animperia.com mouth chart, both read in full).

- **"Hit the stressed words harder" is an env knob, not a rig control.** `STRESS=0.22`
  in `make_audio_cartoon.py` widens a word that is hot against the median of its
  13-word window (`gain = 1 + STRESS*min(1,(ratio-1)/0.5)`), applied after the hold pass
  and BEFORE `ARTIC` so closed-lip contacts still win. Measured on the 28.9 s SOAP TAX
  cut: r_ex 0.975 -> 0.972, 0 closed-while-loud, mean opening 0.585 -> 0.610, 27/59 words
  boosted, redraw and hold median unchanged. It is a 4-6 px jaw change, not a shout.
- **A music bed can never author a still window.** The Paez beat is bound to
  `raw[i] == 0.0`, and a band-limited envelope on a song never hits zero. Fallback (only
  when `_MUSIC_BED` and the envelope rule found nothing): the LAST inter-word gap in the
  last third over 1.2 s, freeze its final 0.80 s, start the brow pop on the first word
  after it. Take the LAST qualifying gap, never the largest — the largest usually sits
  before the thesis build, not before the button.
- **"Time the mouth from a vocals-only copy" does not mean a band-pass plus a median
  filter.** Measured AUC (P(word frame > gap frame)) and beatlock on the recovered Suno
  track: band-pass 0.628 / 0.549, full band 0.700 / 0.489, crude HPSS 0.520 / 0.715,
  band-pass minus its own 1.2 s median 0.585 / 0.191. HPSS is chance-level vocal
  separation (harmonic masks keep the bass and pads) and floor-subtraction trades beat
  pumping for a flatter word/gap read. Keep the band-pass; test real stem isolation
  (demucs / a Suno stem export) before wiring any other separator in, and require it to
  beat both numbers.
- **Cut the Suno lyric AFTER its last word.** A fade that starts before the final lyric
  makes the segment filter drop those words as a hallucinated tail (measured: a 1.6 s fade
  at 37.9 s deleted "whenever we want" from a lyric ending at 39.14 s). 28-40 s with a
  1.5 s music lead-in is the right size for one static speaker when the box is shared.
- **Two residuals this build did NOT solve, measured not guessed.** (1) `LIVING_HOLD`
  brow onsets print 0 on a song: the detector needs >=6 silent frames before a word and
  a music bed has none, so the only face change is the button pop (verified +6..+9 px at
  matched bob phase, 101 frames apart — the absolute row delta under-reports it by exactly
  the bob). Fix next run: fire accents on words that start after a >=0.35 s WORD gap.
  (2) The still window suppresses bob/blink/brow but not the jaw: `beat_qc` measured
  still 0.030 vs speech 0.036 (83% of speech motion, FAIL) because the fill keeps the
  band envelope at 0.52-0.81 across the lyric gap. Clamping the jaw to a rest contact
  there (`STILL_REST=0.18`, ~9 px) fixed the hold but cost the sync gate: r_ex
  0.972 -> 0.916 = FAIL. Shipped without the clamp; keep `STILL_REST` off until a
  vocal-only envelope exists (demucs / Suno stems), and say so instead of claiming the
  hold passed. **RESOLVED 2026-11-28** for both halves: word-gap accents replace the
  envelope onsets (0 -> 4 face changes), and the jaw rest clamp works when its ramps sit
  OUTSIDE the still window (`STILL_REST=0.28`, still/ speech 19 % PASS, encoded r_ex 0.921)
  — see the character-takes section above.

## Character takes + where the still-hold residual stands (School of Motion) — learned 2026-11-28

Source note: `wizard_hut/studied/2026-11-28-character-takes.md` (School of Motion,
*How to Animate Character "Takes"*, read in full; cross-read Jean Ann Wright ch.5, DigiCel timing).

- **A take is FOUR poses, not one expression:** start -> anticipation (the OPPOSITE
  pose: head down, shoulders up, eyes closing) -> accent (most exaggerated, often felt
  more than seen) -> settle (a smaller accent — the pose the viewer actually reads).
  Published 24 fps timings: basic 4 / 7 / 7 frames (90% ease in, linear, 70% ease in);
  Warner Bros 6 / 1 / 7 — 6 frames into the anticipation, a ONE-FRAME pop, 7 into the settle.
- Implemented as `take: [a0, a1, a2]` written by `make_audio_cartoon.py`, rendered by
  `clean_render.py` (head -0.024 -> +0.042 -> +0.026 world, eyes to a slit on the dip and
  open on the pop, brow at `BROW_LIFT*BROW_POP` easing to 0.60 of it; bob x0.25 inside
  the take or the pop is cancelled). Measured on the shipped clip: brow 218-228 rest ->
  220-230 end of dip (eyes shut at f305) -> 203 at the pop -> 207 settled (+15 / +11 px).
- **The take must EAT INTO the authored stillness.** `a0 = max(still_end, button-6)`
  gave a one-frame dip and no read. Keep >= 0.35 s of hold, then let the last 6 frames of
  the pause be the anticipation: freeze -> dip -> pop is one beat.
- **Put the jaw's rest ramp OUTSIDE the still window.** Rest 0.18 with a 3-frame ramp
  inside measured 38.6 % of speech motion (6 of 13 frames moving) even though the pose was
  authored frozen; the same clamp with a 4-frame ramp BEFORE and 2-frame release AFTER read
  a byte-identical interior (face-box mean |diff| 0.000) and whole-frame `beat_qc`
  0.013 vs 0.070 = 19 % PASS. New instrument: `brainrot/face_hold_qc.py` (region-limited,
  because the whole-frame metric is dominated by a static background and JPEG floor).
- **Residual stated, not hidden:** full rest 0.18 costs the sync gate (session r_ex 0.930;
  encoded would sit on the 0.90 line) because the band envelope is loud through an
  instrumental fill while nobody sings. Ship STILL_REST=0.28 (encoded r_ex 0.921, mouth
  23 -> 12 px). The conflict is the instrument: `qc_cartoon` scores a word-gap pause
  against the music bed, not the vocal.
- **Word-gap accents fix the "0 brow onsets on a song" residual.** The envelope onset
  detector needs six quiet frames; a music bed has none. The driver now also sends
  `accents: [frames]` (every word starting after a >= 0.35 s WORD gap) and the renderer
  unions them with the envelope onsets — measured 0 envelope + 4 word-gap onsets, so the
  face changes four times in the clip instead of only at the button.
- `FRAME_TO=N` renders `FRAME_FROM..N` only, so a take window can be rendered and measured
  in ~30 s before the full pass; `take_measure.py` prints brow rows / eye pixels / mouth
  band per frame.

## Authored stillness + brow drop before the button (Paez) — learned 2026-11-26

Source note: `wizard_hut/studied/2026-11-26-beat-before-the-reaction.md`
(Sergio Paez, *Character Acting in Animation*, storyboardart.org; cross-read iAnimate
"Camera in Animation").

- **The pause is the acting.** "A held moment before a reaction, when the character takes
  in the news and has not yet answered, often says more than the reaction itself." The rig
  now does it in pixels: the driver writes `still: [f0,f1]` and `brow_drop: [f0,N]` into the
  session, bound to the LARGEST measured inter-word gap in the last third (>= 0.9 s), never
  to a comma in the script. The last 0.80 s of that silence is a total hold — head bob,
  blink schedule and every brow accent go to zero.
- **Bind the freeze to the ENVELOPE, not to ASR word stamps.** Whisper stamps a TTS
  button up to 0.4 s late, so a still window keyed on the word grid froze OVER the first
  syllable: measured mouth 0.18 -> 1.00 *inside* the "silent" beat on the first build of
  THE DOOR ON THE LEFT, with the brow drop landing mid-word 0.5 s after the jaw opened.
  The driver now takes the longest run of `raw[i] == 0.0` in the last third and freezes
  its final 0.80 s; the drop starts on the first loud frame. Envelope is what the rig
  draws, so the envelope decides where the picture may stop moving. Second build: silence
  49 frames (17.71-19.75 s), still [455,474], interior motion 0.001 vs 0.13 in speech.
- **There is no headroom BELOW the brow.** Measured on the clean rig at 540x960: the
  eye plate top sits 1 px under the brow bar at rest, so a downward brow accent (the
  obvious "done arguing" beat) either fuses into the eye or, at 3 px, slides under the
  ±3.7 px head bob and reads as nothing (measured +1 px between two shipped frames while
  a full-frame picker claimed +8). The rig has ~47 px of clearance ABOVE the brow, so the
  button's change is a **BROW POP**: the same lift at 2.4x (`BROW_POP` in the session,
  `BROW_POP_MULT` env) — one clear change instead of a silent slide. Session key renamed
  `brow_pop`; `brow_drop` is still read for old sessions.
- **Partial re-render: `FRAME_FROM=N`.** State in `clean_render.py` depends only on the
  frame index, so a fixed accent or colour re-renders correctly from frame N and leaves
  frames 1..N-1 untouched; it prints `CLEAN_RENDER_PARTIAL_OK` (the driver accepts either
  marker) and the caption pass then re-encodes the whole clip. Use it when a change is
  local to the end of a clip; a full 584-frame pass is ~9 min here, 110 frames ~2 min.
  Never use it for a change that alters the camera curve or the mouth track before N.
- **A held still is only a beat if it ENDS in a change.** At the first loud frame after
  the hold (the button), the brow accent runs at 2.4x and holds to the end of the clip,
  so the button is a bigger face change than any ordinary sentence onset. Translation
  only — a rotated brow is still the diagonal-brow rejection. See the brow-headroom trap
  below for why the change went UP and not DOWN.
- **Prove the hold is authored, not dead.** `brainrot/beat_qc.py FRAMEDIR SESSION.json`
  prints mean |diff| between consecutive frames inside the still window against a speech
  window: still must be < 20% of speech motion. Measured on THE DOOR ON THE LEFT (584 fr):
  still 0.24 mean |diff| vs speech 3.9 (6%), brow rows 217 -> 222 (delta +5 px). A still
  window with motion means the suppression did not take; a speech window with none means
  the render died.
- **Strip the acting windows from the hardware gate.** `face_qc.py` pops `still` and
  `brow_drop` from the QC session, or the gate scores the pose (suppressed blink, dropped
  brow) instead of the rig.
- Do not stretch the hold past ~0.95 s: on a phone a one-second freeze reads as a stall.
- **Never END the clip on a blink.** The blink schedule (`(i-48) % 106`) lands on frames
  578-582 of a 584-frame clip, so the held final frame showed two squashed eye plates and
  read as a broken face. `clean_render.py` now suppresses the blink in the last 8 frames
  (and inside the still window). Verified by extracting the final frame of the delivered
  file, not of the frames dir.
- **Measure clearance to the eye PLATE, not the pupil.** The plate top is what a brow
  fuses with: at 540x960 it sits 1 px under the brow bar at rest (brow 218-228, plate
  229-250, pupils 251-271 inside the plate). A pupil-based clearance figure (16 px) hides
  the fact that there is no room at all; the plate number is the one that decides.

## Three rig traps found on the 2026-11-26 builds

- **HUE_SHIFT can silence the face gate.** `HUE_SHIFT=+18` rotates the lip colour too,
  and a dark red lip turned magenta (`r-b` collapsed) so the lip mask found nothing:
  `face_qc.py` printed `mouth 0x0` at every mouth state, including 0.83 and 1.00 — a
  silent PASS on a measurement of nothing. If the measured mouth is 0 px while the
  session has an open value, drop HUE_SHIFT to 0 (or widen the mask deliberately) and
  re-render the gate before believing anything. Never "fix" it by trusting the sheet.
- **Whisper swallows an instrumental gap into the next word.** On the Suno cut a 4 s
  music break became `"and" 12.30-16.28`: the caption highlight froze for 4 s and
  `qc_cartoon.py` reported no written pause before the button (0.22 s). Anchor any
  word longer than 1.2 s at its END (`start = end - 0.35`, not before the previous
  word's end) and re-render: the beat reappears (3.85 s) and the gate passes. Check
  `max(end-start)` in the words JSON before trusting a caption track.
- **Tall silhouette hooks hide behind the title card.** At 540x960 the serif title
  occupies rows 14-78 and the head top sits at ~90. An antenna (bulb z=2.46) or a
  crown/fin renders as a bare stalk poking out of the title — the hook is not on
  screen. Cap (z 2.02-2.18) and ears (2.00-2.28) clear it; verified on the arms
  contact sheet. Pick the feature against the framing, not just the palette.

## Answer shot + eyeline (dialogue cutting) — learned 2026-11-25 / fruit engine

Source note: `wizard_hut/studied/2026-11-25-answer-shot-reaction.md`
(storyboardart.org shot-reverse-shot guide, Sergio Paez — Clone Wars/Rebels story artist).

- **Cut for a change, not for a turn.** A 1:1 line->shot engine IS the amateur
  "line, cut, line, cut" pattern. The fix is an ANSWER SHOT: a silent beat on the
  NEXT speaker's face at the moment the meaning flips. In the fruit driver a line
  declares `"gap_after": 1.2`; the driver spends that silence on a scene with
  `kind="react"`, mouth all zeros, brow bar raised 0.038 world (~10 px) and pupils
  flicked off the eyeline. Then the line cuts in 0.22 s before the voice. Costs zero
  render time — the silence already existed.
- **A reaction needs an ACT, not a held neutral.** Brow lift + glance away are the
  cheapest two. Verify the beat in pixels: `fruit/qc_mouth.py` reports the brow row
  in the react scene against the line-scene median (measured 275 vs 285 = 10 px rise)
  and requires the mouth to stay closed there.
- **Eyeline = pupil translation, never brow rotation.** Both pupils move together in
  X (0.045 world per `gaze` unit, ~11 px) so the pair stays symmetric and the face
  gate still passes; a character's `gaze` sign must oppose its scene partner's.
- **Never put a reaction after the button.** The final line ends the picture.

### Fruit rig defects found by the pre-render gate (same run)

- **A flat mouth box that grazes the body surface renders as TWO BROKEN DASHES.**
  The mouth centre sat at `mfront + 0.045` with a 0.045 half-depth, so its front face
  landed exactly on the sphere: the centre was swallowed and only the ends showed —
  worst on the pear, whose body centre sits 0.08 lower than the rig assumed. Use
  `mfront + 0.020`. In ortho a mouth that floats slightly proud reads as a cel mouth;
  a buried one reads as a glitch.
- **Arms at a fixed `R*0.86` are buried inside the body.** Only the hands poked out,
  so characters read as armless blobs with knobs. Place the arm from the MEASURED
  body half-width at shoulder height (`halfw(BODY_Z+0.06) + 0.035`) and the hand on
  the arm's axis. A widened lemon body (x scale 1.16) swallowed its arms entirely —
  keep the shared 1.0 body and let the cone nubs carry the silhouette.
- **Junk below the mouth is still junk.** The pear's "pit peeking" sphere read as a
  tan growth on the chin at face-QC scale; removed.
- **edge-tts 403/429 is transient, not a bad voice.** Retry 4x with backoff inside
  the driver — one hiccup used to kill a 1000-frame build before frame 1.

## Fruit gate failures that were the MEASUREMENT, not the clip (2026-11-27)

BY USE (18.25 s, 438 frames, lime/peach/fig) shipped after three gate rewrites:

- **A hard-coded red-lip mask cannot see a pale lip.** `qc_mouth.py` used
  `r-b>25 & g<70`; the fig's pale lip (0.86/0.62/0.52) matched nothing and the scene
  measured `mouth px 0` — a silent PASS on a measurement of nothing (the reference's
  own warning, met again). First fix was per-character lip matching from
  `session.chars[name].lip`.
- **A per-character lip colour that matches a neighbour's BODY is worse.** The fig's
  pale lip is within 46 of the peach's body, so the row span became the whole fruit
  (497 rows) and r collapsed to 0.11. Second fix: the largest CONTIGUOUS row band.
  Still wrong (208 rows) — colour matching is the wrong instrument on a cast with
  overlapping palettes.
- **Diff-based mouth measure is the one that works**: within a shot the body is
  static, so `|frame - shot's closed frame|` inside x 150-390, y 200-700 IS the mouth.
  Largest contiguous band = height. Result: r 0.999, 0 closed-while-loud, 0 frozen,
  answer shot brow +10 px with mouth 0.
- **`ffmpeg -ss` before `-i` snaps to a keyframe and fakes a caption bug.** A scene
  sheet built that way showed the NEXT line's caption during the silent answer shot;
  frame-exact extraction (`-vf select=eq(n\,178) -fps_mode passthrough`) proved the
  band was empty at 157-196 and text started at 199 with the voice. Extract QC frames
  by FRAME NUMBER from the encoded file, never by fast seek, before reporting a
  caption-timing fault.

### Fruit arms: the widest row decides the read (2026-11-30)

- **An arm whose shoulder sits on the body's widest row reads as horizontal**, even when
  the arm cube is vertical: on a wide body (lemon, round tomato) the shoulder and hand are
  both at wide rows, so the stub + hand ball reads as a barbell held out to the sides. The
  pear reads correctly because its arms ride the narrow lower body. The arms are still
  STATIC and attached, so this is not the "flailing arms" rejection — but a new wide-bodied
  lead should be checked on a full frame before it is cast as sympathetic.
- `fruit/qc_mouth.py` is shape-blind and will PASS either way (r 0.998 on THE COMPOST CLUB);
  the arms are a LOOK call, so read them on `sheet_full.py` tiles, never on the numbers.

### Fruit QC tooling (new, all measure pixels)
- `fruit/qc_face.py OUTDIR SHEET [tom:0.0,tom:0.65,...]` (env `FRUIT_CAST`) renders
  mouth states on the REAL cast (STILLS mode now loads `FRUIT_ENV` when set) and
  prints brow/pupil/mouth bands plus a changed-pixels-outside-the-face-box count
  (0 = nothing else moved).
- **Dark-pixel masks fail on a dark backdrop.** The first version found the backdrop
  as "dark" and read a 421-px-wide "mouth" across the frame. Restrict the mask to
  x 150-390 (inside the silhouette at every face row), use `max < 45` for hardware
  (an avocado's deep cel shade tone is 61 and is NOT hardware), and measure the MOUTH
  by lip colour (`r-b > 25`, `g < 70`, `max < 110`) or a tomato's own body qualifies
  as a mouth.
- `fruit/qc_mouth.py WORKDIR` scores the shipped frames: r(mouth px, session op),
  closed-while-loud, frozen-loud runs, and the answer-shot brow rise.
- `fruit/sheet_full.py INDIR OUT.jpg` tiles HALF-SCALE FULL frames — the only way to
  judge arms, feet and framing; a face crop cannot show a detached limb.

## Recursive loop (each cron run)

1. PICK a focus, rotating: audio cartoon / brainrot / Gumball / Cantina / a genre the research surfaces.
2. LEARN one thing online: web_search + web_extract a fresh reference; save a note under
   `wizard_hut/studied/` and fold the reusable lesson into this reference. Acquire, do not skim.
3. PRODUCE one cartoon with an established builder; vary script/characters/species.
4. QC: ffprobe duration/codecs + full decode; mouth-diff per speaker; visual read of a
   contact sheet and one captioned frame; captions legible and off the face. Two-strike
   rule: after two failed repairs, log the residual and ship the rest honestly.
5. DELIVER the compressed send copy via `MEDIA:/abs/path` with one based line.
6. DO NOT STOP after one deliverable. The loop is continuous: the moment a clip is
   verified and sent, rotate the format slot and start the next build in the
   background with completion notification, then report while it renders. A turn that
   ends with nothing building, or with a request for permission to continue, is a
   failed run — the standing order is to keep producing until the work or the budget
   runs out.

## Monologue law (timing) — learned 2026-11-24

Source note: `wizard_hut/studied/2026-11-24-written-beats-and-the-cut.md`.

- The laugh lands on the cut: put the surprise word LAST in the sentence, the joke
  LAST in the speech, and the biggest laugh on the exit. A coda after the button is
  the writer apologising.
- A written beat must be REAL silence in the track, not a comma and a hope.
  `brainrot/build_audio.py` synthesizes the button as its own segment and splices a
  0.5 s gap before it, then re-runs ASR over the spliced track so timings stay true.
  It also trims the tail to last-word + 0.45 s.
- Verify the beat by measuring the LARGEST inter-word gap in the last third of the
  track, not the gap between the final two words: the button is its own spliced
  segment, so the silence usually sits before its first word (`recipe. -> Anyway.`
  1.5 s, while `It was fine.` runs contiguously). Require >= 0.4 s.
- Whisper with `vad_filter=False` stamps the first word at ~0.0 even when edge-tts
  padded ~0.7 s of silence, so every word lands EARLY and captions run ahead of the
  voice. Measure the true onset from the waveform and shift all timings; `build_audio.py`
  does this (prints `SHIFT words by +0.xs`).
- Rule of three: first two items teach the pattern, the third breaks it — and the
  third should be the SHORTEST, not the longest.
- Specific beats big: "your fern died" not "your plant died"; trade adjectives for a
  concrete object the speaker would plausibly have chosen.

## Hard constraints (this box)

- Disk: 25G volume, keep used <= 24GB. Check `df` first; purge ONLY regenerable caches
  (uv/pip/hermes-pycache/__pycache__, old frame_*.jpg after encode). Never delete
  builders, pylibs, blender, voices, studied notes, final renders.
- Serialize heavy model/Blender work; no parallel subagents for it. Batch commands.
- Talking needs visible mouth motion (envelope floor ~0.18 during speech). One speaker
  per shot; hide non-speaker meshes.
- Captions in code (Anton font), sentence case, calm dark band, one accent rule; no
  production metadata in the show. Verify video/audio durations match with ffprobe.
- Never finalize while the producer process is still running: complete frame counts can
  contain partially written JPEGs. Wait for the process exit and the builder's OK marker.
- Never mark a loop PASS while a known failure is unresolved; log it as a caveat.

## Living hold in a single shot (limited animation) — learned 2026-11-25

Source note: `wizard_hut/studied/2026-11-25-limited-animation-living-hold.md`
(Pixune limited-animation study + Lasseter SIGGRAPH '87 + Laban/Bishko abstract).

- **A mouth flap alone is the named failure of limited animation** ("lifeless mouth
  flaps, awkward stillness"). The article's own fix for dialogue: pair the flap with
  blinks, brow movement, slight head turns or camera moves — and no more than one of
  them at a time, or attention splits.
- Implemented in `clean_render.py` as `LIVING_HOLD` (default on, `LIVING_HOLD=0` off):
  a **breathing head group** (whole head translated on a 4.2 s two-harmonic curve,
  `HEAD_BOB` default 0.022 world = 3.7 px peak) and a **brow accent on sentence
  onsets** (detected as `MOUTH[i] > 0.15` after >=6 silent frames; 2 frames of
  anticipation, 1.0 for 3 frames, release over 3). The brow TRANSLATES VERTICALLY
  and keeps its horizontal bar — never rotate it, a rotated brow is the diagonal-brow
  rejection.
- **Measure that the animated part is visible.** The first attempt breathed the
  torso; the head is 0.74 half-width against a 0.50 torso, so the torso's top edge is
  behind the head and its bottom edge behind the hip block — measured 0 px of
  difference against a `LIVING_HOLD=0` control render. Occluded geometry animates for
  nobody.
- Do not put the living hold on the head or the mouth box: any head motion moves the
  mouth out of the fixed crop that `qc_cartoon.py` / `verify_mouth.py` measure, and
  the gate then reads a different set of pixels than the rig drew.
- **A uniform cap needs its own tone.** With the accent colour the cap rendered as a
  salmon roof across the whole skull; `CAP_DARK=1` (default) uses the 0.86-body arm
  tone for the crown and near-black for the brim, which reads as a hat from the front.

## Face-gate measurement pitfall (found 2026-11-25)

`face_qc.py`'s bands were still the ortho-5.0 numbers (brows 240-290, eyes 290-345,
mouth 350-440). On the ortho-5.68 rig they found nothing and the gate printed
`pupils None / mouth 0x0` — a silent PASS on a measurement of nothing. Fixed: features
are located by COLOUR (dark = max channel < 80, lip = r-b > 40 and g < 80) inside a
face box of (120,150,420,470), grouped into row bands, with the brow searched below the
cap brim (175-240) and pupils at 241-300. Re-measured good values at 540x960:
brows 11 px tall, pupils 215-232 / 307-324 (symmetric about 269.5), mouth 88 px wide,
3 px closed to 36 px open, h/w <= 0.41 always.

## Hold law (ones and twos) — learned 2026-11-24

Source note: `wizard_hut/studied/2026-11-24-holds-and-twos.md` (Brian Lemay, *Lip Sync
and Character Animation*, ch. Timing; cross-read Goldberg's ones/twos mixing).

- **Never redraw the mouth every frame.** Hand animation runs on twos and holds shapes;
  2 frames is the floor, and anything under 6 frames is not a real hold. A per-frame RMS
  envelope at 24 fps is exactly the chatter an animator would never draw.
- Implemented in `make_audio_cartoon.py`: `MOUTH_HOLD=1` (default) applies median-of-3 →
  sticky hold (`HOLD_EPS`, default 0.09) → a per-RUN moving hold (+0.012 on the second
  half of any flat run >= 6 frames, the digital trace-back drawing). `MOUTH_HOLD=0`
  restores the raw envelope.
- Measured on the 35 s bagging clip: redraw frames 55% → 32% of frames, r(mouth,env)
  0.982 → 0.970, still zero closed-while-loud and zero open-in-silence. `HOLD_EPS` above
  ~0.16 costs correlation for nothing (r 0.949), so 0.09 is the working value.
- **Apply the moving hold per run, never per frame.** A per-frame ±0.012 jitter destroys
  the hold it was meant to soften (measured: it drove every hold run back to length 1).
- `verify_mouth.py SESSION AUDIO FPS` is the numeric gate: r >= 0.93, zero
  closed-while-loud, open-in-silence <= 0.5 s, plus the shape-change/hold-run histogram.
- `SESSION_ONLY=1` in the driver dumps the full-length session without rendering — use it
  for the mouth gate and to pick QC frames. (`PREVIEW_FRAMES` truncates the session to N
  frames, so it cannot be used to read the whole mouth track.)

## Mouth-QC checker pitfalls (found 2026-11-24, extended 2026-11-25)

- **A gray "any dark pixel in this box" mouth measure is not bob-proof.** The crop is
  (200x110 at 170,275), which begins 2 px below the pupils; once the living-hold head
  bob was on, the pupil bottoms walked in and out of the crop and a clean 0.968 track
  scored 0.883 on the encoded pixels — a FAIL on a good clip. `qc_cartoon.py` now
  measures the LIP COLOUR (r-b > 40, g < 80) inside the same crop, with the gray
  measure kept as a fallback for casts without a red lip. Re-scored 0.943, PASS.
  Rule: when the rig gains any new motion, re-run the pixel gate and check the
  *measurement*, not only the clip.

Both of these made a good clip report FAIL, and both are in `brainrot/qc_cartoon.py`:

- The old "no visible mouth motion" check took `min()` of per-window peak frame diffs.
  One short function word whose whole window sits inside a legitimate HOLD zeroed the
  result (measured: 6 sampled windows, 5 with diffs 1.0-4.9, the last a 0.14 s word with
  all-held frames → FAIL 0.00). Judge on the MEDIAN window peak, never the min.
- The "written pause before the button" check compared `words[-2]` to `words[-1]`, which
  is the gap between the last two words, not the pause before the button's first word
  (`2019. -> I` = 0.00 s while the real beat, `useful. -> Now`, was 1.18 s). Take the
  largest inter-word gap in the last third.
- Current gate (`qc_cartoon.py MP4 WORDS SESSION [AUDIO]`): decode the MP4 mouth box,
  measure opening height per frame, and require r(mouth, envelope) >= 0.90, zero
  closed-while-loud frames, no equal-height run >= 10 frames (0.42 s) that sits on loud
  audio, and the late pause. That measures the shipped pixels, not the code's intentions.
  Companion tools: `e2e.py` (same r with a smoothed envelope), `mouthvid.py` (height
  histogram + frozen runs), `deadwin.py` (dead word windows from the session only).
- **Don't chase the hold cap.** `HOLD_MAX=5` measured identical to `HOLD_MAX=99`: speech
  holds already come out at a median of 2 frames and never exceed ~6, while the 36-frame
  runs are silence (mouth exactly 0.0 between sentences). The cap is a guard, not a fix.

Run record 2026-11-24 (THE BAGGING AREA, 35.4 s, 850 frames, fin rig, violet bg):
redraw 32% of frames, hold median 2, 33 distinct mouth heights in the encoded MP4
(26 px closed → 64 px open in the 200x90 crop), e2e r 0.949 (unsmoothed) / 0.985
(smoothed), zero closed-while-loud, zero frozen-on-speech runs, button pause 1.18 s.

## Pre-render face gate (tooling)

`brainrot/face_qc.py SESSION OUTDIR SHEET.jpg` renders six frames at mouth values spread
0.0 → 1.0, tiles a face zoom sheet and prints measured brow/pupil/mouth bands.
`brainrot/measure2.py OUTDIR` prints, per frame: brow row band and left/right extents,
pupil rows/columns, mouth top/bottom/height/width. Read numbers first, then the sheet.
Known-good values from the fin rig at 540x960: brows rows 243-255 (13 px, symmetric about
x=269.5), pupils rows 280-302 at x 208-227 / 312-331, mouth top fixed at 317 with bottom
319 (closed, 3 px) to 357 (open, 41 px), width constant 100 px — always wider than tall.
Arms read as body colour at 0.86 brightness: sample one torso row and require a background
GAP between arm and torso columns (measured x=100-140 arm, 170 gap, 200-340 torso, 366 gap,
400-450 arm).

## Mouth sync law

**First, the cheap mouth must not lie: drive openness from the audio envelope, never
from word windows.** Whisper's word times drift 0.2-0.5 s inside every synthesized
line, so a word interval can sit on silence; gating the floor on `in_speech(t)` then
holds the mouth OPEN through sentence gaps (measured 4.6 s of flapping in a 28 s clip;
the same class of bug put 13 of 39 word windows on measured silence in the fruit
driver). Working form in both drivers:
`op = 0.0 if env < 0.04 else max(0.18, min(1.0, env * 1.35))`. Word timings place the
CAPTIONS and nothing else. After the change re-measure: r(mouth, envelope) >= 0.93,
zero mouth-closed-while-loud frames, open-in-silence under ~0.5 s of fringe.

Real lip sync is visemes, not one RMS openness number; the envelope rule above is the
floor until the viseme controls below are wired.
- Source (acquired 2026-11-23): Animation Mentor / Carlo Loffredo dialogue tutorial,
  note at `wizard_hut/studied/2026-11-23-lipsync-acting.md`. Law: ~20% mouth mechanics,
  ~80% acting — jaw gives rhythm, eyes lead, brows support, mouth only supplies
  specificity. Pass order: jaw → width → contacts (M/B/P press, F/V to teeth) → tongue.
  Anticipate 1-2 frames; hold each shape ≥2 frames (no per-frame chatter); add subtle
  vowel drift on held phonemes (future refinement, never destabilize accepted geometry).
- Five controls: open/closed, wide/narrow, corners up/down, tongue up/down, lip press.
- Upper teeth stay attached to a FIXED upper lip line; the jaw hangs from that line.
  A scaled floating oval reads as a hole, not a mouth. Silent = closed line with the
  tongue hidden; speaking = jaw drops (`h = 0.010 + 0.175*op*(1-0.5*press)`).
- Jaw leads the sound by 1-2 frames; hold closed shapes; brows/eyes/head act BEFORE
  the mouth; slight asymmetry reads as alive.
- Use Rhubarb Lip Sync, not a text/volume heuristic. Binary:
  `/opt/data/shitpost-box/bin/rhubarb/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb`.
  `rhubarb -q -f json -d dialog.txt -o vis.json audio.wav` where dialog.txt is the
  whisper words joined. Map its 9 mouthCues (X/A/B/C/D/E/F/G/H) to the five controls
  in `make_audio_cartoon.py` (`RHMAP`). Keep a 2-frame crossfade then HOLD.
- When re-rendering unchanged audio at a different FPS, set `REUSE_VISEMES=1` to read
  the cached mouthCues JSON and rebuild per-frame visemes without re-running Rhubarb;
  the cues are time-based, so they resample correctly to the new frame rate.

## Silent-silhouette QC (learned 2026-11-23)

Source: `wizard_hut/studied/2026-11-23-silhouette-readability.md`. A character
must read as pure black at phone-icon size. Give each cast member exactly ONE
silhouette hook (antenna/cap/ears/fin/crown); recolouring a shared head is not
cast separation. Keep arms offset from the torso so the outline does not fuse.
Add a thumbnail read to the pre-render QC besides the face zoom.

## Rebuilt clean pipeline (2026-11-23)

DRIVER NOTE (2026-11-24): `make_audio_cartoon.py` now honours `FOOTER` (set it
empty to omit the "MADE WITH SUNO" line when the audio is edge-tts, not Suno) and
`PREVIEW_FRAMES=N` (renders the first N frames into `cache/frames_<base>_preview`,
verifies them, prints `PREVIEW_OK` and exits — use it as the pre-render slice gate; a
full 854-frame render is ~13 min, the slice is ~1.5 min).

Clean-renderer geometry fixes from that run (both were real QC failures):
- The mouth was 0.38 wide x up to 0.36 tall — at high envelope it became a SQUARE
  block that reads as a nose. Keep it 0.52 wide and cap the height at 0.22
  (`h = 0.016 + 0.20*op`); an open mouth must always be clearly wider than tall.
- Arms shared the torso colour and sat only 0.07 apart, so the silhouette fused into
  one slab. Pitch them at x=±0.80 and use a body colour at 0.86 brightness (`arm_m`).
- Do not trust a vision read on pupil symmetry or on "missing" limbs: crops cut
  features and the model invents a nose. Measure instead — dark-pixel row bands on
  one raw frame showed both pupils at rows 280-302, symmetric.

The original `brainrot/` builders were absent from this box on 2026-11-23 and
were rebuilt from this spec: `brainrot/clean_render.py` (Blender, pure emission,
1 sample, static body, RMS-driven horizontal mouth) plus
`brainrot/make_audio_cartoon.py` (driver: envelope, caption groups, active-word
highlight, rotation knobs, ffmpeg assembly). Both are the canonical audio
cartoon path now; the superseded-approaches list below is historical only and
the user explicitly mandates the clean renderer.

CRITICAL Blender pitfall: running `blender -b --python script.py` WITHOUT
`--factory-startup` leaves the default 2x2x2 startup cube in the scene. Its dark
default material sits at the origin and occludes everything below z=1.0, so a
mouth appears to "cap" at a fixed height no matter the envelope value. Always
`bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)`
before building the rig. Also call `bpy.context.view_layer.update()` after
mutating object transforms in a render loop; verify with pixel diffs between
adjacent frames, not just distinct JPEG sizes.

## Face craft references (studies, not the target medium)

- Proportions: eyes as a PAIR on one eye-line about one eye-width apart; mouth about
  one third from nose base to chin; brows above the eyes and never diagonal; appealing
  faces are slightly asymmetric; upper teeth never move.
- Quality bar study: X cartoon `Everyone Gets Super Strength` by @stellan628605,
  cached at `/opt/data/cache/scratch/stellan_ref.mp4`. Craft: oversized rounded heads,
  large eyes with thick upper lid + dot pupil + highlight, thick rotating brows, hard
  cel bands, dark outlines, squash/stretch. Borrow the craft, not the medium.
- Check every family in a full-frame contact sheet before animating. If the user says
  the faces or models are wrong, study the VISUAL DESIGN and topology first, not the
  timing or the captions.

## General rendering pitfalls

- Emission-shaded carved geometry is invisible without normal-driven shading; add it
  before judging a model.
- A shell scaled slightly larger than its object covers it from every side when the
  object is a cube; do not use solid outline shells on blocky rigs.
- A new renderer is not active until its success marker and filename are registered
  in `make_audio_cartoon.py` (marker chain plus the chunked-render branch). Without
  both, the driver silently falls through to the legacy path and the job looks
  successful while using the wrong rig — verify the marker string in the log.
- CPU throttles under sustained Blender load: render in chunks of ~200 frames with a
  pause between processes (`RENDER_CHUNK` in make_audio_cartoon.py). Never `set_bg()`
  every frame — mutating a node input forces shader recompiles.
- Keep every prior character system as valid work; add characters from established
  builders rather than inventing a separate cast in a separate look.

## Reference acquisition recipe (X/Twitter video)

When a user sends an X video, the post page exposes only a blob video in the DOM.
In the browser: `new_tab(post_url)`, then read
`performance.getEntriesByType('resource').map(r=>r.name).filter(n=>n.includes('video.twimg.com')&&n.includes('.m3u8'))`.
Pick the highest-resolution `.m3u8` and download with `ffmpeg -i <m3u8> -c copy out.mp4`.
Audio-only playlists may 404; the video playlist alone is enough for visual study.
Extract a contact sheet before drawing conclusions about the reference's style.

## Superseded approaches (historical only — do not re-adopt)

`clean_render.py` (flat primitive faces), `proper_render.py` (deformed ellipsoid),
`chibi_render.py` (cel chibi), `cartoon2d_render.py` (PIL 2D cutout), and
`roblox_render.py` (first Roblox build: box centres as joints, constant walk
cycle). The accepted direction is Roblox 3D with the joint-pivot v2 rig; these are
history, not fallbacks.

REGRESSION FOUND (v2 vs v1): adding `root.rotation_euler.x = nod` to the head
made the thick face plate swing in front of the mouth at certain nod angles, so
the mouth vanished on some frames. Also v2's cel k=0.66/cut=0.20 and camera
push-in made edges look softer than v1. FIX: thin the face plate to y-scale 0.008,
push all face features forward (mouth y=fy-0.12), set root X rotation to 0,
restore cel k=0.62/cut=0.22 and fixed ortho 4.0. Keep the joint pivots and
planted feet — those were genuine improvements. Verified fixed in a 4-way
comparison: crisp face/mouth, better limb definition, restored contrast.
`SKIP_EXISTING=1` in make_audio_cartoon.py resumes a chunked render from frames
already on disk (useful after a timeout).

## Mixed-media engine: proven end-to-end 2026-11-25

`mixed_world/make_mixed_world.py` + `render_mixed.py`, script `script_sink.json`
(THE SINK, 14.6 s, 351 frames): the caption pass and encode now run to a verified
file (h264+aac, video == audio to 0.00 s, full decode exit 0). What it needed:

- **ONE SPEAKER PER SHOT is not optional in the mixed rig.** The render loop set every
  non-speaker's mouth to 0.02 but never hid it, so two sphere characters at x=-0.46 / 0.18
  interpenetrated into one fused blob with four eyes. Hide every mesh that is not the
  active speaker (and its shadow) per scene; the flat cutout is the exception — it is
  the register collision and always shares the frame.
- **A 0.045-half-width arm cube with no hand reads as a crutch.** End each arm with a
  hand sphere (0.078, same body material) at the rotated end point.
- **The cutout is occluded by the 3D cast if you place it at their x.** Put it outside
  the body radius (x 0.86 with r 0.558 bodies) and give it height >= 0.4, or the whole
  "flat sprite shares the frame" premise is invisible.
- Word times are rescaled into the measured loud span, so the last caption chunk can
  outlive the final word by ~0.6 s. That is caption persistence, not a sync fault; do
  not "fix" it by widening the mouth track.

## Open residuals

- LUMEN forge icon: goggles occlude eye hardware; move hardware forward or drop goggles.
- mixed_world IRON-ICON mouth: superseded — the sink build measures a live mouth track
  (max 1.00, mean 0.20 per scene) with the box pushed clear of the body surface.
- Mixed-media cutout sprites drawn at 64 px and scaled to ~1 world unit read as a
  featureless blob; draw at 128 px with a 3-tone crust before judging the register.
- The mixed driver's mouth mapping is shallow (h = 0.014 + 0.16*op, mean op ~0.2) —
  openings read 11-40 px at 540x960. If a line needs a bigger jaw, raise the 0.16
  coefficient, not the envelope.
