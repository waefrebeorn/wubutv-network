# Brows lead the face, and the change must be staged where it can be seen

Read 2026-12-01. Sources, both read in full:

1. **Shawn Kelly (ILM, Animation Mentor co-founder), "How to Get Great Expressions and
   Animate Faces", Animation Mentor blog, 2014-12-09.**
   https://www.animationmentor.com/blog/how-to-get-great-expressions-and-animate-faces/
2. **Richard Williams, *The Animator's Survival Kit*, "Lesson One — Flexibility in the
   Face"** (archive.org scan), cross-read with animatingkids.com *Red Hat* Recipe 12
   (Double Take) and Animation Mentor's *Facial Animation 101* order-of-operations post.

## What Kelly actually says

- **"The face is one cohesive unit."** A facial rig has fifteen to "a gajillion"
  controls and the named failure is a performance that "feels more like a gajillion
  different little parts moving independently of each other than a single face acting
  and reacting to the world around it." The metaphor: all those controllers should
  create the illusion of ONE controller — the brain.
- **Do not key every face shape on the same frame.** "You'll want to keep track of
  overlap. Remember the principle of lead and follow, and apply it to the face."
- **The eyebrows almost always lead expressions.** Sad -> angry reads best when "you
  start the actual physical transformation in the brows"; surprised reads best when
  you "yank his eyebrows up before widening his eyes at all." His own estimate of the
  offset: **"probably only offset by a frame or two."**
- **"The brows push and pull the eyes around."** A rule of thumb for most scenes.
- Order of operations (Facial Animation 101): the EYES are the first part of the face
  to give away that "the wheels are turning", then the change radiates outward.

## What Williams/Kahl add

- A take is built out of an **opposite** pose: "it's always a good idea to try to get a
  clear opposite from what we're going to change to."
- **Milt Kahl's law: "don't change the expression during a broad move."** Williams'
  worked example: "We don't want to change his expression during the move where we
  can't see it, so we insert a position where we see the change before the move" — or
  change it at the END of the move where it is visible. "Put the change where you can
  see it."
- Double take (animatingkids Recipe 12): eyes slide away, come back to centre, then
  slide away AGAIN and hold — the second look is the joke. The pause between them is
  what tells the audience the character was not paying attention the first time.

## Why this matters on the clean rig

The rig already had a four-pose take (anticipation -> pop -> settle) with the eyes
going to a slit on the dip and opening on the pop. But the **brow and the eyes changed
on the same frame** — which is exactly Kelly's "gajillion parts moving independently"
problem in miniature: a rigid mask snapping, not a face reacting. There is no second
brow control to invent, so the fix is timing, not geometry.

`clean_render.py`: `FACE_LEAD=2` reads the take's brow track TWO FRAMES AHEAD of the
eyes. The brow pops while the eyes are still shut (the lid is the follow), then the
eyes open into a brow that is already up.

## Traps found while implementing it (both cost a build)

- **A forward read of a dict filled inside the same loop silently returns 0.** The
  first version wrote `TKR[i]` in the render loop and read `TKR[i + FACE_LEAD]`. The
  future key does not exist yet, `.get(..., 0.0)` returned 0, and the brow simply never
  popped — the build measured 15 px LOWER than the control at the accent frame, i.e.
  the "improvement" deleted the pop. Precompute the track for the whole clip
  (`{j: _take_rel(j) for j in range(N)}`) before the loop.
- **A 613 px "eye plate" was the window.** The first QC mask searched x 100..440 for
  white and found the bright window pane, not the lid. A mask that measures the wrong
  object still prints a number. Restrict the box to inside the head (x 190..350 at the
  close-up scale) and sanity-check the pixel count.
- **The global minimum row is not the pop.** The brow's absolute highest row depends on
  where the head is at that instant (the dip lowers it, the pop raises the head too), so
  argmin mixes two motions. The honest measurement is the **onset** of the pop — the
  first frame whose brow row rises >= 6 px from the previous frame — against the frame
  the pupils reopen (the pupil scale is a hard switch, so eye state is discrete).

## Measured

Same session, two builds, frames 296..315, encoded pixels:

| build | brow onset | eyes shut | eyes reopen | lead |
|---|---|---|---|---|
| `FACE_LEAD=0` (control) | f304 | f303 | f304 | 0 frames |
| `FACE_LEAD=2` | **f302** | f303 | f304 | **2 frames** |

Brow row per frame around the accent, control: 292 (f302) -> 293 (f303, dip bottom)
-> 261 (f304, pop). Build: 290 (f301) -> **278 (f302, already popping)** -> 281 (f303,
head still descending) -> 264 (f304). Instrument: `brainrot/face_lead_qc.py DIR_A DIR_B`
prints `FACE_LEAD_QC PASS|FAIL`.

## Residual / not claimed

- The brow's peak in the lead build is 3 px LOWER (264 vs 261) than the control's,
  because by f304 the lead build is already one frame into the settle curve. The pop is
  two frames earlier and slightly smaller at its measurable maximum — a deliberate
  exchange (timing over amplitude), not an accident, but it is not "bigger".
- FACE_LEAD is only exercised on a take. There is no second expression change in a
  one-character Suno cut to test it against.
