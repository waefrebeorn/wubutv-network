#!/usr/bin/env python3
"""Prove the ASYMMETRIC BROW on encoded pixels (AnimSchool / Justin Weg, 2026-12-02).

Usage: brow_asym_qc.py MP4 SESSION.json [fA fB]

A voluntary expression (doubt, contempt, "one brow up") breaks facial symmetry; an
involuntary one (surprise, fear) does not. The rig can only translate a brow, so the
feature is authored as: ONE bar up 8.5 px + 2 px outward, the other staying put.

The instrument decodes a BASELINE frame (before the ramp) and a PEAK frame (inside the
hold) from the ENCODED mp4 and reads each brow bar's top row and outer edge:

  * RAISED SIDE: differential rise (its own rise minus the other bar's rise) >= 6 px.
    Measuring the differential, not the absolute row, is the point: an ordinary word
    accent legitimately lifts BOTH bars, and an absolute check would score that as the
    feature. Only one bar moving is the feature.
  * LEVEL SIDE: its own rise <= 4 px.
  * OUTWARD: the raised bar's outer edge travels >= 1 px away from the face centre,
    while the level bar's stays within 1 px. (Weg: the raised brow pulls out.)

Mask note: the brows are pure dark on a cream plate, so the mask is 'max channel < 90'
inside a narrow x window per side, and the top row is taken from the LARGEST CONTIGUOUS
run of rows that hold >= 8 dark pixels -- a min/max span picks up x264 ringing 20-40 px
above the bar (the trap that broke blink_qc and dilate_qc twice).
"""
import sys, json, subprocess
import numpy as np

MP4, SJ = sys.argv[1:3]
S = json.load(open(SJ))
H, W = S["h"], S["w"]
asym = S.get("brow_asym") or []
SC = int(S.get("shot_cut") or 0)
if not asym:
    print("BROW_ASYM_QC no brow_asym in session -- nothing authored")
    sys.exit(2)

f0, f1, side = int(asym[0][0]), int(asym[0][1]), int(asym[0][2])
fA = int(sys.argv[3]) if len(sys.argv) > 3 else max(0, f0 - 8)
# Peak must be inside the HOLD, not the 6-frame settle: on a window clamped short by a
# gaze dart (12-16 frames total) the old f0+9 default landed on the down-ramp and measured
# a third of the lift. The hold starts at f0+2 and ends 6 frames before f1.
fB = int(sys.argv[4]) if len(sys.argv) > 4 else min(S["nframes"] - 1,
                                                   max(f0 + 4, (f0 + 2 + f1 - 6) // 2))

# Wide-framing windows at 540x960 (ortho 5.68, cam z 0.05). The brow bars are at x
# 196..253 (screen-left) and 287..344 (screen-right), rows ~221..232. Each window keeps
# 12 px of margin so a raised bar cannot walk out of its own box.
WIN = {"L": (185, 262), "R": (278, 355)}
Y0, Y1 = 185, 258


def frames(idxs):
    sel = "+".join("eq(n\\,%d)" % i for i in idxs)
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel,
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)


def bar(img, x0, x1):
    """(top_row, bottom_row, outer_col) of the largest contiguous dark band."""
    sub = img[Y0:Y1, x0:x1]
    m = sub.max(axis=2) < 90
    rows = [int(r) for r in np.where(m.sum(axis=1) >= 8)[0]]
    if not rows:
        return None
    bands, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 2:
            cur.append(r)
        else:
            bands.append(cur); cur = [r]
    bands.append(cur)
    best = max(bands, key=len)
    band = m[best[0]:best[-1] + 1]
    cols = np.where(band.any(axis=0))[0]
    top = Y0 + best[0]
    bottom = Y0 + best[-1]
    # outer edge = away from face centre (x 270)
    if x1 <= 270:
        outer = x0 + int(cols.min())
    else:
        outer = x0 + int(cols.max())
    return (top, bottom, outer)


if SC and fB >= SC:
    print("BROW_ASYM_QC: peak frame %d is past shot_cut %d -- this tool is wide-shot only"
          % (fB, SC))
    sys.exit(2)

va, vb = frames([fA, fB])
out = {}
for k, (x0, x1) in WIN.items():
    out[k] = (bar(va, x0, x1), bar(vb, x0, x1))

print("BROW_ASYM_QC %s  window f%d..%d side %+d  (frames %d -> %d)"
      % (SJ.split("/")[-1], f0, f1, side, fA, fB))
ok = True
for k in ("L", "R"):
    a, b = out[k]
    if a is None or b is None:
        print("  %s: brow not found (%s -> %s)" % (k, a, b))
        ok = False
        continue
    dtop = a[0] - b[0]        # positive = bar rose
    dx = b[2] - a[2]          # positive = outer edge moved right
    print("  %s brow: top %d -> %d (rise %+d) | outer x %d -> %d (d%+d) | h %d"
          % (k, a[0], b[0], dtop, a[2], b[2], dx, b[1] - b[0] + 1))
    out[k] = (dtop, dx)

if all(isinstance(v, tuple) and len(v) == 2 for v in out.values()):
    raised = "L" if side < 0 else "R"
    level = "R" if raised == "L" else "L"
    d_raised, x_raised = out[raised]
    d_level, x_level = out[level]
    diff = d_raised - d_level
    out_sign = -x_raised if raised == "L" else x_raised   # positive = away from centre
    good = diff >= 6 and d_level <= 4 and out_sign >= 1 and abs(x_level) <= 1
    ok = ok and good
    print("  differential rise %+d px (raised %+d, level %+d) | outward travel %+d px"
          " | %s" % (diff, d_raised, d_level, out_sign, "PASS" if good else "FAIL"))
print("BROW_ASYM_QC %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
