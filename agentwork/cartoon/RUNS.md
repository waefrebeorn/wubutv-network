# Audio-cartoon run ledger (clean renderer lane)

Format: one row per shipped clip. Numbers are measured on the ENCODED file, never on the
session. Keep the known-flaw list first so the next pass starts where the last one stopped.

## Known flaws / residuals (open)

- **Stance (weight shift) still refuses to fire on a loud music bed.** It needs an inter-word
  gap >0.70 s after 22 % of the clip whose band-envelope mouth mean is <0.45. On the 2026-11-30
  cuts every candidate measured 0.67-0.74 and the one quiet gap (4.90-8.66 s) fell before the
  22 % mark. Consequence: `HEAD_LAG` is implemented and verified on a SYNTHETIC sway session,
  not exercised in a shipped clip.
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

AN ENDLESS CYCLE details: `brainrot/cycle2_v1.mp4`, cast cap (SPEAKER_ROT=1) on the warm-brown
set (BG_ROT=3), `VOCAL_BAND=1 ARTIC=2 STRESS=0.18`. Cutter `cut_suno.py` from
`/opt/data/cache/scratch/stinky_master.wav` (the 117.9 s recovered Suno master, still present).
Lyric: "And then you start stinking again … this is an endless cycle that is hurting us / we need
to invent the endless soul … like a body spray or a pellet / or maybe a pill that you eat / like
sauce with you." Intake 0.945 / r_ex 0.974, hold median 3, redraw 33 %.
