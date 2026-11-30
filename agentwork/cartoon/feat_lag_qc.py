#!/usr/bin/env python3
"""Measure overlap: does the head hardware trail its skull?

Usage: feat_lag_qc.py DIR_A DIR_B F0 F1 [LABEL_A LABEL_B]

Wong (Animation Mentor, 2026-11-30): "overlap is a product of timing offsets between
parts" — the trailing part peaks 1-2 frames after the base. The claim under test here is
that with FEAT_LAG > 0 the cap's track is the skull's track delayed by N frames.

Measured per frame, on the encoded pixels (never on the session):
  plate_top = topmost row of the cream face plate  (rigid with the skull)
  cap_top   = topmost row of blue geometry         (the cap sits above the skull)
Then it prints, for each build, the frame at which each track makes its largest
downward jump (the take's pop). A cap that pops N frames after the plate is the drag.

Masks are picked from the delivered pixels: the plate is the brightest cream, the cap
the blue with B > R+40 and B > 120. A prior version used a fixed dark-blue window and
measured the skull's own blue instead of the cap — it reported the same +6 "lag" for a
lagged build and its control, i.e. a PASS on a measurement of nothing.
"""
import sys, os
import numpy as np
from PIL import Image

A, B, F0, F1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
LA = sys.argv[5] if len(sys.argv) > 5 else "A"
LB = sys.argv[6] if len(sys.argv) > 6 else "B"


def tracks(d, f0, f1):
    out = []
    for f in range(f0, f1 + 1):
        p = os.path.join(d, "frame_%05d.jpg" % f)
        if not os.path.exists(p):
            continue
        im = np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
        R, G, Bc = im[:, :, 0], im[:, :, 1], im[:, :, 2]
        plate = (R > 235) & (G > 225) & (Bc > 195)
        blue = (Bc > R + 40) & (Bc > 120) & (Bc > G + 20)
        pr = np.where(plate.any(axis=1))[0]
        br = np.where(blue.any(axis=1))[0]
        out.append(dict(f=f,
                        plate=int(pr[0]) if len(pr) else -1,
                        cap=int(br[0]) if len(br) else -1,
                        plate_px=int(plate.sum()), cap_px=int(blue.sum())))
    return out


def pop_frame(t, key):
    """Frame of the largest downward-then-up jump (the take's pop) for one track."""
    best, bi = 0, None
    for k in range(1, len(t)):
        if t[k][key] < 0 or t[k - 1][key] < 0:
            continue
        d = t[k - 1][key] - t[k][key]          # rows go DOWN the image: a pop moves up
        if d > best:
            best, bi = d, t[k]["f"]
    return bi, best


def report(t, label):
    print("\n== %s (%d frames)" % (label, len(t)))
    print(" frame  plate  cap   (rows; a pop moves both UP)")
    for r in t:
        print(" %5d  %5d %4d   plate_px %6d  cap_px %5d" % (
            r["f"], r["plate"], r["cap"], r["plate_px"], r["cap_px"]))
    pp, pj = pop_frame(t, "plate")
    cp, cj = pop_frame(t, "cap")
    print("%s: plate pops at f%s (%+d px), cap pops at f%s (%+d px) -> lag %s frames" % (
        label, pp, -pj, cp, -cj, (cp - pp) if (pp and cp) else "?"))
    return pp, cp


ta = tracks(A, F0, F1)
tb = tracks(B, F0, F1)
pa = report(ta, LA)
pb = report(tb, LB)

print("\n== VERDICT")
if all(x is not None for x in pa + pb):
    la, lb = pa[1] - pa[0], pb[1] - pb[0]
    print("%s lag %+d frames, %s lag %+d frames" % (LA, la, LB, lb))
    if la > 0 and lb <= 0:
        print("PASS: the cap trails its skull only in the lagged build")
    else:
        print("FAIL: no measurable trail attributable to FEAT_LAG")
else:
    print("INCONCLUSIVE: a track was not found on every frame")
