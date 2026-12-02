# One brow is not a diagonal brow: asymmetry, brow arcs, and the impressionist mouth

Studied 2026-12-02 for the clean-renderer cartoon lane.
Sources read in full or near-full:

- Justin Weg (AnimSchool, *Animating Eyebrows*, 2025-03) —
  https://blog.animschool.edu/2025/03/21/animating-eyebrows/
- AnimSchool *Animating the Head* (Ricky Renna, 2025-03-14) and *Storytelling in
  Staging* (Tyler Phillips, 2025-03-07), same month index —
  https://blog.animschool.edu/2025/03/
- Keith Lango, *'Inspired 3D': Lip-Sync and Facial Animation, Part 2* (AWN, from
  *Inspired 3D: 3D Character Animation*, Clark) —
  https://www.awn.com/vfxworld/inspired-3d-lip-sync-and-facial-animation-part-2
- Cross-read (search results, not full text): animseeds *Facial Expressions in
  Animation*, module-7 acting notes, RMCAD *Lip Sync Like a Pro*.

## The lesson that changes the rig

**Symmetry is honest only when the emotion is involuntary.** Weg: *"Involuntary
reactions, like surprise or fear, tend to make the brows more symmetrical. Voluntary
emotions such as curiosity, suspicion, or contempt tend to create asymmetry."* A
question raises both brows evenly; **doubt raises one more than the other**. The
AnimSchool head lecture says the same thing from the other end: a small head tilt
re-frames how a line reads, and a steady head keeps attention on the eyes.

The clean rig had exactly two brow states: rest and both-bars-accent. Every expression
it could make was symmetrical, i.e. involuntary. That is why the face read as a mask
even after blinks, darts and dilation landed: the *voluntary* channel was missing.

### Why this is not the diagonal-brow rejection

The user rejected **rotated** brows (a bar tilted off horizontal reads as a broken
face). Asymmetry is a different control: one horizontal bar **translates** up 0.050
world (8.5 px at 540x960) and outward 0.012 world (2 px), the other holds at rest.
Nothing rotates; both bars stay horizontal; the silhouette feature and the eye plates
never move. Implemented as session `brow_asym: [[f0, f1, side]]`, renderer keys
`ASYM_LIFT` / `ASYM_OUT`, driver env `ASYM_WORD` (the word the doubt lands on),
`ASYM_SIDE` (-1 = screen-left bar), `ASYM=0` to disable.

Profile: 2 frames up, hold ~1.15 s, 6 frames down — the same slow-in/slow-out the
other accents use, and one action only, so it never competes with the jaw.

Weg's arc note ("when raising the brows, start with the outer brow and let the inner
brow follow, creating a wave-like effect") cannot be keyed on a single rigid bar. The
2 px outward travel is the honest approximation of "the inner brow pulls out": the bar
moves away from the face centre as it rises. Logged as an approximation, not as arcs.

### The measurement, not the intention

`brainrot/brow_asym_qc.py MP4 SESSION [fA fB]` decodes a baseline and a peak frame
from the **encoded** file and reads each bar's top row and outer edge. It gates on the
**differential** rise (raised bar minus level bar >= 6 px), because an ordinary word
accent legitimately lifts both bars — an absolute rise check would score that as the
feature. Same trap family as the blink/dilate masks: take the largest contiguous dark
band, never a min/max row span.

## Second lesson: the mouth is impressionist, not phonetic

Lango's case study ("you hafta get" -> **Ooo–aaFF–Eh**) is the strongest statement of
a rule this lane already half-follows: *"animating speech is not animating letters,
it's animating the flow of shapes."* Opens and closes alone are "more than 75%" of
good lip sync; the specific viseme detail is texture on top. Two operational corollaries:

- **"Hit the sound shape at least two frames before the sound is heard."** Humans
  process sight faster than sound, so a shape that lands exactly on the sample reads
  late. Our envelope-driven mouth is same-frame by construction; measured best lag on
  the shipped clip is reported with the run rather than assumed.
- **"Don't hold a mouth shape static — an Ah should shift into a slightly different
  Ah."** That is the moving-hold already implemented (per-run +0.012 on the second
  half of flat runs), so this is confirmation rather than new work.
- **Never open->closed->open in three frames.** The `MOUTH_HOLD` median-of-3 plus the
  2-frame contact rule already prevents it; Lango's number is the reason to keep it.

## What the head lecture adds (not yet implemented)

Colette in *Ratatouille* holds her head steady while her face changes: head
stabilisation is what keeps the audience on the eyes, and eye-trace keeps the point of
interest across a cut. Our `HEAD_BOB` is 3.7 px and the stance counter-shifts the head
-0.28x on purpose, so the stabilisation law is already satisfied by keeping head motion
smaller than face motion. Do not add head acting to compensate for a flat face — that
would be the "head moves too dramatically" failure the lecture names.
