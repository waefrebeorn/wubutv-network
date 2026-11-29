# Weight shift and the standing stance (Garcia; Mendenhall) — 2026-11-29

Read in full this run:

1. Alejandro L. Garcia, *Physics of Balance & Weight Shift* (Animation Physics series,
   San Jose State, CC-BY-NC-SA), 24.5k chars, PDF extracted and read.
   <http://www.algarcia.org/AnimationPhysics/BalanceTutorial.pdf>
   Cross-check: animatorisland.com "Principles of Animation Physics Part 4" and the
   Animation Mentor *Tips & Tricks* vol.1 PDF, which make the same claim about
   contrapposto in a medium shot.
2. Brian Mendenhall (Tippett Studio animation supervisor / Animation Mentor),
   *7 Things All Animators Need to Start (or Stop) Doing Right Now*, Animation Mentor
   blog, 26 Apr 2017, read in full.
   <https://www.animationmentor.com/blog/7-things-all-animators-need-to-start-or-stop-doing-right-now/>

## What the sources actually say

- **Balance is not symmetry.** "Balance is not the same as symmetry and symmetry is not
  the same as balance." A dead-centred standing figure is symmetric, and symmetric is
  the shape of a mannequin.
- **CG over base of support.** Standing, the CG is near the navel (~55 % of height) and
  the base of support is the whole area toe-to-toe / heel-to-heel. A shift of the CG by
  "just 2 inches" puts roughly twice the weight on the near foot — a small translation
  buys a large read.
- **Contrapposto:** weight on one foot; "the weight-bearing side the hips go up on that
  side and the shoulders go down on that side. The side carrying less weight, the hip
  tends to go down and the shoulders tend to rise." Hips and shoulders tilt in
  OPPOSITION — that opposition is the whole pose.
- **It survives a medium shot.** "Weight shift in a contrapposto pose is evident even if
  only the upper body is visible… even if you are only drawing a character's upper body,
  be conscious of the entire body." So a talking-head rig does not need legs in frame to
  show stance — but it does need the torso and shoulders to hold an angle.
- **Counter-balance in the upper body.** "As you shift your lower torso to one side your
  upper torso tends to shift a bit to the other side so that your momentum doesn't cause
  you to tip too far sideways." Vilppu (quoted in the PDF): the shift "extends to the
  neck and head, going up, which tends to move in the opposite direction again." → the
  HEAD stays roughly level and roughly centred while the hips/torso move. That is the
  one property that makes a weight shift safe under a fixed face crop.
- **Mendenhall: everything changes on a pose change.** "Every time a character changes
  poses, everything on the character DOES change — even if it's subtle, even if you are
  just animating a weight shift. Move the feet, hips, spine, neck, shoulders, and arms on
  every pose change… if something is the exact same value on 2 poses then one of those
  poses is wrong." A weight shift is a KEY POSE, not a garnish.
- **Mendenhall: "avoid dead head."** The head is "the processing centre of the body" and
  should stay level and in control; overlap in chest and neck exists to cushion the head,
  so the head's path must be softer than the body's.
- **Mendenhall: the planted foot still moves.** "You could add a subtle roll to the foot
  as weight is shifting on and off of it." A truly frozen foot is the tell.

## What this box could and could not do with it

The clean rig (540x960, ortho 5.68) has: head group (bob/take), brows (lift/pop), pupils
(darts), jaw (envelope), and a body of static blocks — torso, hip band, two legs, two
feet, two arms with hands. Arms are law-bound to stay static while talking, and the face
gates measure a FIXED crop (200x110 at 170,275), so anything that moves the mouth
sideways further than ~4 px invalidates `qc_cartoon.py` / `verify_mouth.py`.

So the stance was built the way Garcia describes the upper-body read:

- ONE weight shift per clip = one new MAJOR pose (the thing Sintay's one-character-shot
  note asked for and the previous run deferred as a reframe).
- Applied to torso + arms + hands (1.0x), hip band (0.35x), legs and feet planted (0x).
- Torso and arms ROLL about Y (the camera axis = screen-plane lean) +2.2 deg; the hip
  band counter-rolls -1.2 deg so hips and shoulders oppose — contrapposto, not a slide.
- HEAD, brows and mouth counter-translate -0.28x of the body shift (Vilppu's "the head
  goes the opposite direction"), which keeps the head level and inside the crop.
- Timing: the shift is a key pose in a PAUSE (word gap whose band envelope is also
  quiet), 10 frames of 70 %-ease-out, held to the end of the clip. It never runs during
  the authored still or the button take, which own their frames.

## Measured on the shipped clip (CYCLE OF STINK, 33.29 s, 799 frames)

- Slice 43.60-76.90 s of the recovered 117.9 s stinky master (demuxed from
  `stinky_cartoon_v1.mp4`; the scratch wavs were pruned again). Words from `small.en`
  over the full track, 69 words in the cut, one word re-anchored at its end (0.94 s max).
- Stance: authored in the 0.92 s gap at 13.48 s (frames 326-336, 70 % ease-out), held to
  frame 798. Three larger gaps were refused: mouth mean 0.73 / 0.87 (instrumental fill
  keeps the jaw moving) and the 3.76 s gap that the still window + take own.
- Encoded pixels (`sway_qc.py`): body centroid **+8.7 px** (269.5 -> 278.2), head
  **-2.0 px**, mouth **-1.9 px** — head level, mouth still inside the 200x110 gate crop.
- Arm contact re-measured after the inward drift: one contiguous character run on every
  row 420-520 (before the fix: 2-3 px of background each side).
- Mouth gates: `verify_mouth` r 0.940, r excluding onsets 0.974, 0 closed-while-loud,
  0 open-in-silence, hold median 3, redraw 36 %. Encoded `qc_cartoon` e2e r 0.916,
  r_ex 0.957, 0 closed-while-loud, frozen-on-speech **[] at FROZEN_MIN=18** (song rule).
  At the speech threshold of 10 it flags one 0.42 s hold at frame 707 on a sustained
  syllable — stated, not hidden.
- Face gate: brows 195-344 (10-11 px tall), pupils 215-232 / 307-324 (symmetric about
  269.5), mouth 88 wide, 2-37 tall, h/w <= 0.42, nothing over the face.
- Still 652-665: beat_qc 0.005 vs 0.039 speech (13 %), face_hold 8.9 %, brow pop -9 px on
  the button, written pause 3.76 s. Gaze darts: L -7.5 px / R -7.0 px (same direction).
- ffprobe: video 33.29 / audio 33.30, h264+aac, full decode exit 0.

