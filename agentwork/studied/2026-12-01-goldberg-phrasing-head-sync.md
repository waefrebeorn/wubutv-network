# Head sync beats lip sync, and the phrase is the unit

Read 2026-12-01. Source read in full:

**Eric Goldberg (Disney), *Character Animation Crash Course!*, ch. "Lip-Sync" and
"Animating to Music" (pp. 151-179).**
https://anyflip.com/ewfxf/fogb/basic/151-200 (the flip-book's own extracted text; the
same passage is mirrored on scribd as *19 — Animating With Music*). Cross-read
Animator Island, *Animation Secret: Animating to Music*
(https://www.animatorisland.com/animating-to-music/) and highonfilms, *Lip Sync
Animation Techniques* (https://www.highonfilms.com/lip-sync-animation-techniques-every-character-animator-should-know/).

## What Goldberg actually says

- **"Head and body sync is more important than actual lip-sync."** His proof is the
  1940s Warners unit: the articulation is often "a little mushy", but the head and body
  accents are "so assured" that the scene convinces anyway. His extreme case is
  **Marvin the Martian, who "certainly convinces us that he is speaking, with nuance
  yet, but has no actual mouth!"**
- **Phrasing.** "When you start animating some dialogue, first listen to the track over
  and over, to find and memorize the proper **accents and dips**. (Dips are just as
  important, because the corresponding animation can reflect an **anticipation** prior
  to hitting a hard accent.)"
- **Not every word gets a pose.** The named failure is "ants in his pants": every
  syllable its own pose. His contrast sheet is "DO—you—really—think—so?" (one pose per
  word, ants) against the same line posed as MUSICAL PHRASING.
- **Telegraphic posing.** "Be telegraphic with your posing and **spend very little time
  getting to your pose — spend more time once you arrive**." One basic pose per phrase,
  quick transitions, then hold.
- **Hit accents hard, and never late.** On twos, keys fall "a frame or two ahead of the
  beats"; Animator Island states the visual hit should land **2-4 frames early, never a
  frame later** because vision reads a hit on the same frame as late.
- **The head is a body channel, not a face channel.** "Let your characters' movements be
  the musical accents, instead of relying on scene cuts" and "one frame ahead won't hurt
  the sync if the beat falls between the twos".
- Face craft from the same book (pp. 146-149): the face is sculpted 3D form; eyebrows,
  mouths, jowls, cheeks are the flexible parts; ears, nose, cranium are not; expressions
  are stronger with head furniture ("push the hat down on the brow") *and* a body
  attitude that supports them.

## What I changed on the clean rig because of it

**PHRASE HEAD ACCENT (`nod`).** The rig's face was carrying the whole performance: a jaw
plus a brow accent plus a take. Goldberg says the head hit is the thing an audience
actually reads, so the driver now writes `nod` — the frame of the first word of each
spoken phrase (a word starting after a >= 0.38 s word gap), max 3 per clip, >= 1.6 s
apart, never inside the authored still, the take, or a gaze dart.

`clean_render.py` turns each into a telegraphic head hit, 0.034 world = **5.7 px** at
540x960:

| offset | weight | what it is |
|---|---|---|
| -2, -1 | +0.30, +0.55 | anticipation UP (the "dip" before the accent) |
| 0, 1 | -0.55, -1.00 | the hit DOWN, 2 frames |
| 2, 3 | -0.96, -0.88 | the hold after arrival |
| 4..10 | -0.70 .. -0.02 | an 8-frame settle |

That is Goldberg's timing shape in one control: little time getting there, most of the
time spent arrived, and the dip authored rather than hoped for. The jaw still owns the
syllables; the head owns the phrase boundary.

## The instrument that lies

A head hit is a *vertical offset of the whole head group*, so the honest measure is the
mouth's top row moving down on the hit frame, not a diff of the whole frame (the jaw is
also moving). `brainrot/nod_qc.py` measures the lip-colour top row on the wide shot and
reports the drop between `f0-3` and `f0+1`; it also reports the brow bar's ROW WIDTH at
both frames, because a head that also rolls would turn the horizontal brow into the
diagonal-brow rejection the user has already refused.

## Not adopted

- **Push the hat down on the brow.** Goldberg's expression strengthener works on a
  drawn wolf; on this rig the eye plate sits 1 px under the brow bar, so a cap that
  drops onto the brow fuses into the face hardware. The cap keeps its FEAT_LAG drag and
  never crosses the face.
- **Animate every vowel / every word as a pose.** That is the ants-in-the-pants failure
  the rig already fixed with short holds + ARTIC contacts; Goldberg's page is the reason
  not to regress it.
