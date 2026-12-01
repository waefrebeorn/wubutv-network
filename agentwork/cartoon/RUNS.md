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
