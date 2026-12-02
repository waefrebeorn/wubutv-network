#!/usr/bin/env python3
"""Stance QC: prove a weight shift on the ENCODED pixels.

Usage: sway_qc.py MP4 SESSION.json fA fB

Measures, per frame, inside fixed bands of the 540x960 frame:
  body  rows 420..535 (visible torso) — must move by >= 5 px between fA and fB
  head  rows 200..330 (head/face)     — must stay put (<= 4 px), or the "head stays
                                        level, inside the crop" claim is false
  mouth lip-colour centroid           — must stay inside the 200x110 gate crop
A body that does not move means the stance never got applied; a head that moves means
the counter-shift is wrong and the mouth gate will score different pixels than the rig
drew (the 2026-11-26 residual).
"""
import json, subprocess, sys
import numpy as np
from PIL import Image

MP4, SJ = sys.argv[1], sys.argv[2]
FA, FB = int(sys.argv[3]), int(sys.argv[4])


def frame(f):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4,
        "-vf", "select=eq(n\\,%d)" % f, "-fps_mode", "passthrough",
        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(960, 540, 3).astype(np.int16)


def char_mask(a):
    # background is a vertical gradient: take each row's edge colour as its reference
    ref = np.median(np.concatenate([a[:, :14, :], a[:, -14:, :]], axis=1), axis=1)
    d = np.abs(a - ref[:, None, :]).max(axis=2)
    return d > 40


def band_cx(a, r0, r1):
    m = char_mask(a)[r0:r1]
    xs = np.nonzero(m.any(axis=0))[0]
    if len(xs) == 0:
        return None, 0
    w = m.sum(axis=0).astype(float)
    return float((np.arange(540) * w).sum() / max(1.0, w.sum())), int(m.sum())


def mouth_cx(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # Window AND dark bound, both learned the hard way. The warm-brown set (BG_ROT=3,
    # BG2 = 0.46/0.28/0.14 -> 117,71,36) satisfies `r-b>40 & g<80`, so the first version
    # measured the BACKGROUND and reported mouth_cx 446 -> 469 (+22.7 px) on a stance that
    # is correct. Lip is (82,18,26): max < 110 excludes the wall, and the x window keeps
    # the probe on the face at both framings.
    m = (r - b > 40) & (g < 80) & (r > 70) & (a.max(axis=2) < 110)
    m[:250] = False
    m[360:] = False
    m[:, :196] = False
    m[:, 345:] = False
    ys, xs = np.nonzero(m)
    if len(xs) < 40:
        return None
    return float(xs.mean())


A, B = frame(FA), frame(FB)
out = {}
for tag, a, fn in (("A", A, FA), ("B", B, FB)):
    bcx, bn = band_cx(a, 420, 535)
    hcx, hn = band_cx(a, 200, 330)
    out[tag] = dict(body=bcx, body_px=bn, head=hcx, head_px=hn, mouth=mouth_cx(a))
    print("%s f%-5d body_cx %s (%d px)  head_cx %s  mouth_cx %s" % (
        tag, fn,
        "%.1f" % bcx if bcx else "None", bn,
        "%.1f" % hcx if hcx else "None",
        "%.1f" % out[tag]["mouth"] if out[tag]["mouth"] else "None"), flush=True)

ok = True
if out["A"]["body"] is None or out["B"]["body"] is None:
    print("SWAY_QC FAIL: no character pixels in the torso band")
    sys.exit(1)
db = out["B"]["body"] - out["A"]["body"]
dh = (out["B"]["head"] or 0) - (out["A"]["head"] or 0)
# A stance is authored into a SILENCE gap (one action at a time), so the mouth is often
# fully closed at both sample frames and has no pure-lip pixels to centroid. That is a
# legitimate no-measurement, not a pass: say so, and let the head band carry the face.
_mo = (out["A"]["mouth"], out["B"]["mouth"])
mouth_na = _mo[0] is None or _mo[1] is None
dm = 0.0 if mouth_na else _mo[1] - _mo[0]
print("body  delta %+.1f px  (need |d| >= 5)" % db)
print("head  delta %+.1f px  (need |d| <= 4)" % dh)
if mouth_na:
    print("mouth n/a -- closed at both samples (the stance owns a silence); head band covers it")
else:
    print("mouth delta %+.1f px  (need |d| <= 4 and in 196..344)" % dm)
ok &= abs(db) >= 5.0
ok &= abs(dh) <= 4.0
if not mouth_na:
    ok &= abs(dm) <= 4.0
    ok &= 196 <= out["B"]["mouth"] <= 344
print("SWAY_QC", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
