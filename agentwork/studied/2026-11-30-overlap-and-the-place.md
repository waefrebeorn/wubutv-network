# Overlap as a timing offset + the frame as a place — learned 2026-11-30 (run 2)

Sources read in full this run (web_extract, 2026-11-30):
1. Anthony Wong, *Tutorial: Overlap and Pendulum Motion in Animation*, Animation Mentor,
   Apr 28 2026 (Simpsons layout -> Disney -> Pixar: Inside Out 2, Ratatouille, Toy Story 3).
2. *Staging in Animation — Behind the Scenes of Animation*, characterbazaar.com,
   cross-read against animotionsstudio.com "Complete Guide to Staging" and
   mimiccartoon.com "2.5D Animation: Layers & Parallax" (layer roles and speed table).

## Wong: overlap is nothing but a timing offset

- "Overlap is a product of timing offsets between parts." A four-joint chain is "four
  cars leaving and arriving at slightly different times." He offsets joints **one or two
  frames each**; heavier chains use larger offsets.
- Two named halves: **drag** = the base moves and the joints are forced to follow,
  lagging; **follow through** = the base slows or stops and the chain keeps going on its
  own momentum. There is always a transition where the base decelerates and the joints
  catch up.
- **The most drag occurs where the base moves fastest**, and the joint's peak lands a few
  frames AFTER the base stops or reverses. Joints never swing past the base line on a
  plain physical model: they stay on one side.
- Pendulum timing is even: each swing takes the same time regardless of arc size
  (grandfather clocks, swinging doors, suspensions). So a small accent gets the SAME
  offset as a big one, only a smaller value.
- Priority order: animate the BASE well first. "If the base path is choppy or too slow,
  building good overlap on top of it will be very difficult."

Applied to `clean_render.py` (this rig's head is the chain):
- The torso is the base, the skull is joint 1, the silhouette hardware (cap/brim,
  antenna bulb, ears, fin, crown) is joint 2.
- Head counter-shift samples the sway **3 frames late** (`HEAD_LAG`), so during the
  weight shift the torso leans first and the head drags into place — measured, that is a
  ~3 px catch-up on a 9.3 px shift, which is the scale he describes.
- The hardware trails the skull by **2 frames** (`FEAT_LAG`) in z and x. It reads hardest
  on the take, where the head jumps 0.066 world in one frame: the cap/brim stays behind
  for two frames and then snaps after it.

## Staging: the character must be somewhere

- The liftable rules from all three pages: **foreground / midground / background** as
  distinct planes, **overlapping elements**, **size variation**, **atmospheric
  perspective** ("objects in the distance hazier"), **leading lines**, and **background at
  low contrast** — the background's job is ambient life, not detail.
- The 2.5D parallax table gives the numbers: background 0.1-0.3x speed, low contrast,
  desaturated; midground 0.5-0.7x (the subject); foreground 1.0-1.5x, sharp subject,
  FG props blurred as they cross.
- A gradient with no edges is not a background, it is a void: nothing in the frame tells
  the eye how far away anything is. One vertical **corner edge** (two wall tones, 8-10 %
  apart) plus a baseboard band gives the frame a place and a leading line without putting
  a single object over the face.

Applied to `clean_render.py` (`DEPTH=1`, default on):
- `wall_a` (rear, from the corner to frame right) = bg2 lifted 10 %, `wall_b` (near wall,
  left of the corner) = bg2 at 74 % (nearer = darker/less hazy in this flat palette);
  corner edge at x = -0.98, which is inside the frame but clear of the ±0.78 head.
- A baseboard band from z -1.33 to -1.06 in bg2 at 1.25, so the wall meets a floor.
- Everything sits at y >= +0.55, i.e. behind the character, and above z = -1.33, i.e.
  above the caption band that starts at row 715. Nothing can cross the face or the type.

## What is NOT the lesson

Neither article is a licence to add detail. Wong's own closing line is that the base has
to be good before the chain is layered on, and the staging pages put the background at
the LOWEST contrast in the frame. A busy set would be reading them backwards.
