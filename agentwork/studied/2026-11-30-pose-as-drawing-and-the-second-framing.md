# Pose as a drawing: the second MAJOR pose is a CUT — Anthony Wong, Animation Mentor (2026-11-30)

Source: *Tutorial: Building Appealing Character Poses for Animation*, Animation Mentor blog,
Anthony Wong (Simpsons layout, Disney *Hercules/Mulan/Tarzan*, Pixar *Inside Out 2*, *Ratatouille*,
*Toy Story 3*), published 2026-04-07. Read in full (19,752 chars; cached at
`/opt/data/cache/web/www.animationmentor.com-018918ec93.md`). Cross-read: storyboardart.org
*Character Acting in Animation* (same four-criteria framing), grasp.study *Dynamic Poses*.

## The doctrine

- **"When you animate, think energy; when you pose, think drawing."** A pose is judged as a
  drawing, not as a simulation. His Ratatouille example (Colette): a sharp move does not stop
  on a dime — the body settles with small back-and-forth motions and the hair simulates the
  last of the momentum. Energy is *used up*, it does not switch off.
- **Four criteria for a pose:** meaning, silhouette, line of action, contrapposto.
- **The named failure:** a pose where "all the acting is hidden inside the silhouette" plus a
  symmetrical body with no weight shift. His specific line for CG: because rigs align so
  perfectly, **straight verticals and horizontals parallel to the frame edges look dead** and
  are "very obvious". Introduce tilt and flow.
- **One clear line of action, not competing curves.** It can lean forward, back or sideways
  depending on attitude; it should run through the torso into the supporting leg.
- **Design for the destination camera** but do not cheat so hard for one view that the pose
  collapses off-axis.
- Test question: **"If I drew this, would I draw it this way?"**

## What this rig could actually take (measured, not assumed)

The two failures it names for my clip are both true of the clean rig: perfectly symmetric, and
every edge parallel to the frame. Contrapposto is already the sway channel (2026-11-29). The
remaining gap — the **second major pose** — had been logged twice as "a reframe this rig cannot
take", because a zoom collides with the overlays:

- title occupies rows 14-78 at 540x960, caption band starts at 715;
- a 7-8 % punch-in from the wide framing walks the head top (y≈90) into the title and the feet
  (y≈700) into the caption band. The zoom is not a matter of taste, it is geometrically blocked.

**So the second pose is a CUT, not a zoom.** A cut is one frame, no ramp, and it changes the
subject size and the whole composition instead of eating the overlay margins:

- wide: `CAM_ORTHO 5.68`, cam z 0.05 (full body, stage line, feet above the band);
- close: `SHOT_ORTHO_B 3.60`, cam z 0.86 → ears top y≈100 (22 px under the title), brows 295,
  mouth 389-512, face-plate bottom 559, chest to the caption band. Head + shoulders + hands.

First attempt used ortho 2.60 / cam z 1.18 and was **wrong on the picture**: the skull was
cropped at the top edge and the mouth sat low with a dead band of chin under it. The fix was
arithmetic, not taste — pick the two rows that matter (ears top 100, plate bottom 560) and solve
`px_per_world = 960/ortho` from the world gap between them (1.72 world → 267 px/world →
ortho 3.60, cam_z from `y = 480 - (z - cam_z)*P`).

## The gate lesson (the real cost)

A two-shot clip scored by a **fixed mouth crop** (200x110 at 170,275) does not measure the clip:
after the cut the mouth moved to rows 389-512 and left the box, so the sync gate would score the
wrong pixels and a good clip would read FAIL — the same "measurement of nothing" family as the
HUE_SHIFT lip-colour bug. Fix in `qc_cartoon.py`:

- `CROP=w:h:x:y` env override; lip-colour mask only (the mouth is the only lip-coloured geometry
  in the scene), so one box (200x260 at 170:265) covers both framings;
- **metrics per shot** (r, r_ex, closed-while-loud, frozen runs), gated on the weaker shot.
  `closed-while-loud` must use each shot's OWN `min(hs)`, or the wide shot's small mouth sets the
  threshold and the close-up can never register as closed;
- `face_qc.py` pops `shot_cut` from the QC session: a 6-frame sheet must render at one framing,
  or the absolute brow/pupil rows are meaningless.

## Anchor for the cut

Cut where the meaning flips. On this cut the music bed keeps the band envelope loud through every
word gap (measured mouth means 0.56-0.77 in all five gaps), so the driver authored **no** still
window and **no** take — the 2026-11-28 fallbacks did not fire. The cut is therefore anchored to
the last word-gap accent (the button line's first word), falling back to `take[0]` then
`still[1]`, and guarded so each shot keeps ≥35 % of the clip and ≥1.2 s.

Consequence worth recording: **a 35 s continuous vocal on a loud bed has no authored pause**, so
this clip has no freeze and no take. The button is carried by the cut plus the brow accent, and
the report must say so instead of implying the take landed.
