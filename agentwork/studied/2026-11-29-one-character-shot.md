# The long one-character shot: goal, conflict, disaster, and business in the hold

Source read in full 2026-11-29: Keith Sintay, *"Keeping Your Character Alive: Making the Most of a
Long, One Character Shot"*, Animation Mentor newsletter, April 2010
(https://newsletters.animationmentor.com/newsletter/0410/feature_tipsandtricks.html).
Cross-read from the same issue: Shawn Kelly, *"What is Interior Monologue?"* (excerpt in
Animation Mentor *Tips & Tricks* Vol. 2 PDF) and Carlos Baena, *"The Art of the Tracking Shot"*.

Why this one: every cartoon this box ships is one geometry-rendered speaker in one static shot.
The recurring failure is not the jaw — the jaw is measured and gated — it is that the shot has no
second idea in it. This is the article about exactly that problem.

## What it actually says

- **A shot has three parts: goal, conflict, disaster.** Goal = what the character wants at the top,
  specific and definable (a character who wants something is interesting; a character who reaches
  it without conflict is boring). Conflict = the series of obstacles ("the struggle can be in the
  dialogue, or in other characters interrupting, or even in a secondary action"). Disaster = the
  failure to reach the goal: "if the story allows it, don't give them their goal — winning can be
  boring."
- **Then a reaction.** "After you create your goal, conflict and disaster, you have to follow through
  to a reaction… show them hurting, or in a dilemma." A dilemma is a situation with no good options.
- **Two to three MAJOR poses, act within them.** "Generally when we animate, we try to keep the
  animation within two to three MAJOR poses and act within those poses." The worked example is a
  seated stressed character: sits (pose 1), plays with objects on the table, rubs hands, looks
  around, stands because he cannot sit (pose 2), crosses arms, shifts weight, drops a match, hears
  the phone, leans to answer and leaves (pose 3). The acting lives INSIDE those poses as **business**:
  "you are creating interesting, real moments of business, acting within two to three poses."
- **Ask the purpose first.** "What is the purpose of this shot? What do I want to convey? … are
  there props they can use? Are there elements of the scenery that can be exploited?"
- **Block the strongest, clearest KEY poses, then breakdowns, then timing.** "You just take a deep
  breath and look for the entertaining bits and capitalize on those."
- **Interior monologue (Kelly, same issue).** Subtext is what the character means, not what they say;
  interior monologue is the silent thought process — "the thought process that we don't let past our
  lips". You time blinks, head shakes and **searching eye movements** off that imaginary line. A
  character whose eyes never leave camera has no interior life.
- **Camera (Baena).** "The camera should never call attention to itself… don't move the camera
  exactly at the same time the character starts to move; usually follows afterwards. Don't move the
  camera just to move it. Keep it still if you are unsure."

## What it means for the clean rig (implemented this run)

1. **The eyes are the only legal channel for "business" on this rig.** Arms are static by law, the
   mouth is owned by the envelope, brows translate only, the head group carries bob and the take.
   Pupils were the one piece of hardware nothing drove: they only ever sat centred. Sintay's
   "business inside the pose" and Kelly's "searching eye movements" both land on the same control,
   and a pupil translate is safe — it cannot cross the face, cannot detach, and cannot rotate.
2. **One action at a time means the darts belong in the GAPS.** The mouth owns the loud frames
   (staging law), so a gaze dart fired *under* a sung vowel splits attention. Darts fire on word-gap
   accents (>= 0.35 s of vocal silence) and hold through the gap, exactly like the brow accent
   schedule already does.
3. **A dart is authored, not random.** Amplitude 0.045 world = 7.6 px at 540x960 (px/world 169 with
   ortho 5.68 on the 960 axis); the plate gives 0.098 world of margin, so the pupil keeps 8 px of
   white on the far side. Off-camera (side) is the "thinking" pose, camera-centre is the "saying it"
   pose — the button snaps the eyes back to the viewer, which is the reaction Sintay asks for.
4. **A second MAJOR pose is a framing decision, and this rig cannot take one yet.** The cheapest
   legible second pose would be a stepped camera reframe (~7% punch-in over 4 frames), but
   `qc_cartoon.py` / `verify_mouth.py` measure a FIXED crop (200x110 at 170,275); a reframe slides
   the mouth out of that crop and the gate would score a different set of pixels than the rig drew —
   the exact class of silent-PASS-on-nothing this skill keeps finding. Deferred deliberately, logged
   as a residual, not claimed as done.
5. **The script has to carry goal/conflict/disaster when the audio is a song.** We cannot rewrite the
   lyric, so the slice is chosen for structure: setup line (goal), a contradicting line (conflict),
   and a last line that refuses the goal (disaster) — and the cut ends on that refusal, per the
   monologue law.

## Numbers from this build (THE INFINITE SOUL, 29.5 s, 708 frames, 540x960/24)

- 5 word gaps >= 0.55 s were candidates; **3 were skipped because the mouth measured loud in
  them** (mean 0.68 / 0.74 / 0.77 — an instrumental fill keeps the band envelope up while nobody
  sings), so the clip shipped **2 darts**: gaps 2.96 s (18.58-21.54) and 2.88 s (24.20-27.08).
- Measured on the encoded MP4 (`gaze_qc.py`): rest pupils at x 215-232 / 307-324; inside the first
  dart **L +7.5 px, R +8.0 px** (same direction, same magnitude, both still on the plate); inside
  the second dart both sit **-8 px** of rest. A dart that moves one pupil further than the other is a
  face fault, not an eye beat, which is why the tool reports both.
- Mouth gate: r 0.925, r excluding authored contacts 0.955, 0 closed-while-loud, no frozen speech
  runs, 2.96 s written pause before the button.
- Authored still (631-644) measured 3.3% of speech motion (`face_hold_qc`) and 0.003 vs 0.069 mean
  |diff| (`beat_qc`); the button's brow pop measured -11 rows (217 -> 206).
- Deferred: the second MAJOR pose (a stepped camera reframe) — see point 4 above.
