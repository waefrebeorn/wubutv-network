# Blink for a reason: the metronome blink is the robot tell, and the pupil is a throttle

Date: 2026-12-02 (run: THE FREE ALARM)
Sources read in full this run:
- Shawn Kelly (ILM lead animator, Animation Mentor co-founder), *Blink for a Reason:
  Acting Advice from ILM Lead Animator Shawn Kelly*, Animation Mentor blog, 2019-07-23
  (24.5k chars, read through the middle section that the extract truncated).
- Animation Mentor, *Tutorial: How to Animate Blinks and Eye Movements for Subtlety*
  (Natasha Krinsky, instructor on Life is Strange / Madden / Clockwork Revolution,
  2025-09-22).
Cross-read: Bloop Animation *Eye Movement and Blinking Animation Tutorial*;
Heba Elmawazini, *Animating Eyes* (Don Bluth-style lecture notes, "Ten Things to Think
About #9 Eyes") — pupil dilation semantics.

## The claim

Kelly, on the rule every beginner is taught (blink at least once every two seconds):
*"But it's wrong."* Animate every character on that rule and *"they'll be wondering if
your characters are meant to be robots."* (His example image is Ex Machina's Ava, an
actual robot.) The physical "keep the eyeballs wet" blink is explicitly the least useful
blink to an animator.

He names the three that matter:
1. **We blink in the middle of a fast head turn** — too much visual information; drop it
   near the middle or end of the turn.
2. **We blink when we shift our thought process** — the big one: *"A way to reach out to
   them, and whisper, 'Hey, check it out! He's thinking right now! Ooh! And now he's made
   up his mind!'"* Built on Walter Murch's *In the Blink of an Eye*: we blink to cut the
   film of our own lives, so a blink is a scene change.
3. **We blink to show or hide emotion** — the *absence* of blinks sells fear/intensity
   (his basement/shovel example: no blinks while desperate, ONE blink at the moment the
   idea flips from "I'm dead" to "I have a shovel"), and the timing/count of blinks
   defines the mood: *"A long pause, with two wide-eyed blinks would be funny and played
   for comedy, whereas a quick blink and dash for the shovel will keep it in the 'scary'
   realm."*

Krinsky adds the mechanism and the second channel: most blinks are **3-5 frames down, a
brief hold, 2-4 frames to open**; the upper lid does most of the work; and **pupil
dilation belongs with a blink or a dart** — eye motion, lid motion and pupil size layered
together is what reads as "fleshy" instead of a mask sliding.

## The order of operations inside a change of thought

Kelly's shovel beat is the sequence, and it is not the order a naive rig does it:

    realization (eyes widen) -> BLINK -> new state (eyes narrower, darts stop)

The blink is the cut, and the new state is what the audience reads after it. So the blink
must land ON the change, not before the setup and not randomly after it, and the state
change (pupil/eyelid) is measured from the frame after the blink.

## What this rig was doing wrong

`clean_render.py` blinked on `bf = (i - 48) % 106` — a hard 4.42 s metronome, every clip,
regardless of the words. That is precisely the rule Kelly calls the robot tell, and it is
the same failure the notes already record for uniform gaze darts ("uniform darts are
chatter") and uniform brow contacts. Nothing in the rig had ever dilated a pupil: pupil
size only moved as a by-product of the blink.

## Implemented this run (v1: authored blinks + pupil dilation)

Driver (`make_audio_cartoon.py`) writes two new session keys:

- `blinks`: frames where the eyelid closes. Chosen from **thought shifts**, i.e. a word
  that starts after a >= 0.35 s word gap (the same evidence the word-gap brow accents
  use). Placed so the lid is fully OPEN on the new word: close 3 frames, hold 2, open 3,
  ending at the onset. Max 3, >= 2.2 s apart, and never inside the authored still, the
  take, or within 12 frames of a nod / 10 of a gaze dart (one action at a time).
- The **button** gets Kelly's comedy version: not one blink but a **double blink** after
  the take's pop (two 8-frame blinks 4 frames apart), which is his "long pause, with two
  wide-eyed blinks" played for comedy.
- `dilate`: 0..1 per frame on the stressed word the joke turns on (`DILATE_WORD` env
  override, else the loudest word in the middle of the clip): 2 frames up, hold ~1.1 s,
  8 frames down. Purely a pupil scale, so it cannot rotate a brow or move a head.

Renderer (`clean_render.py`): `BLINKV` curve overrides the metronome (metronome kept as
the fallback when a session has no `blinks`), and pupils get
`scale = 1 + DIL_AMT * dilate` in X and Z (`DIL_AMT` 0.42 = 17.6 px -> 25 px pupil,
still inside the 50 px white plate with 13 px of white to spare).

## Instrument notes (the traps this family has already set twice)

- Prove it on ENCODED pixels, not the session: `brainrot/blink_qc.py` reads the white
  eye-plate row span (a blink is a lid line, so the plate squashes to a line but keeps its
  width) and `brainrot/dilate_qc.py` reads the dark pupil width inside each plate window.
- Both probes must be windowed in **x and y** inside the head. An unbounded white mask
  found the serif title on this rig once already and "measured" a plate spanning rows
  35-925.
- A pupil-width probe must not run on a blinking frame (no pupil to measure) and must not
  run across the `shot_cut` (the close-up is 1.5x bigger; that is a framing change, not a
  dilation).

## Residuals / not implemented

- **Lower lid catch-up** (Krinsky: upper lid 75%, lower 25%) needs a second lid plate per
  eye. The rig has one plate. Noted, not claimed.
- **Blink on a fast head turn**: this rig has no head yaw, only a nod, so there is nothing
  for that blink to cover. N/A rather than skipped.
- Half-blinks (the "casual character" lid) need a 0.055 lid value that the face gate reads
  as neither open nor closed; the gate's closed band is a hard switch, so a half blink
  currently scores as "open". Not attempted until the gate has a mid band.
