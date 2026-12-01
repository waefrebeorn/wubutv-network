#!/usr/bin/env python3
"""Prove the PHRASE HEAD ACCENT on encoded pixels.

Usage: nod_qc.py MP4 SESSION.json

For each `nod` frame in the session this decodes the frame BEFORE the hit (f0-3, still
in the dip) and the frame just after it (f0+1, arrived) from the ENCODED mp4:

  * FACE PLATE top row (the cream plate, 40+ px wide inside x 190..350) -- the head
    group moves as one, so the plate is the honest head-offset probe. The hit must move
    it DOWN by >= 3 px.
  * BROW bar row band + span -- a head that also ROLLS turns the horizontal brow into
    the diagonal-brow rejection, which shows up as a span that grows or shrinks. It must
    stay within 4 px between the two frames.

Mask traps met while building this (all three reported a number on the wrong object):
  - the MOUTH (lip colour) is legitimately CLOSED on the dip frame, so the probe read
    0 px on a good nod;
  - an unbounded WHITE mask found the serif title (rows 14-78) and the captions and
    "measured" a plate spanning rows 35-925;
  - a bright-all-channels mask found the cream HANDS and the face plate itself, so the
    "plate top" jumped 57 px on a 6 px nod.
The plate is cream (255,253,228); the eye plates are near-white and the hands are the
same cream as the face, hence the x/y window and the 40-px width requirement.
"""
import sys, json, subprocess
import numpy as np

MP4, SJ = sys.argv[1:3]
S = json.load(open(SJ))
nod = [int(f) for f in (S.get("nod") or [])]
H, W = S["h"], S["w"]


def frames(idxs):
    """Decode exactly these frame numbers (never -ss: fast seek snaps to keyframes)."""
    sel = "+".join("eq(n\\,%d)" % i for i in idxs)
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel,
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
    a = np.frombuffer(raw, dtype=np.uint8)
    return a.reshape(-1, H, W, 3).astype(np.int16)


def plate(img, y0=100, y1=430, x0=190, x1=350):
    sub = img[y0:y1, x0:x1]
    m = ((sub[:, :, 0] > 245) & (sub[:, :, 1] > 240) &
         (sub[:, :, 2] > 200) & (sub[:, :, 2] < 245))
    rows = np.where(m.sum(axis=1) >= 40)[0]
    return (int(rows.min()) + y0, int(rows.max()) + y0) if len(rows) else (None, None)


def brow(img, ptop, x0=170, x1=370):
    """Brow BAR only: dark rows with an 80+ px run (the pupils are ~12 px wide)."""
    y0, y1 = ptop + 30, ptop + 80
    sub = img[y0:y1, x0:x1]
    m = sub.max(axis=2) < 80
    spans = m.sum(axis=1)
    rows = np.where(spans >= 80)[0]
    if not len(rows):
        return (None, None, 0)
    return (int(rows.min()) + y0, int(rows.max()) + y0, int(spans.max()))


print("S=%s nod=%s" % (SJ.split("/")[-1], nod))
ok = 0
for f0 in nod:
    fa, fb = f0 - 3, f0 + 1
    A, B = frames([fa, fb])
    pa, pb = plate(A), plate(B)
    d = (pb[0] - pa[0]) if (pa[0] is not None and pb[0] is not None) else 0
    ya = brow(A, pa[0]) if pa[0] is not None else (None, None, 0)
    yb = brow(B, pb[0]) if pb[0] is not None else (None, None, 0)
    dw = abs(yb[2] - ya[2])
    good = d >= 3 and dw <= 4
    ok += good
    print("  nod f%d: plate top %s -> %s = %+d px | brow rows %s-%s -> %s-%s "
          "span %s/%s (d%d) | %s" % (f0, pa[0], pb[0], d,
                                     ya[0], ya[1], yb[0], yb[1], ya[2], yb[2], dw,
                                     "PASS" if good else "FAIL"))
print("NOD_QC %d/%d PASS" % (ok, len(nod)))
sys.exit(0 if ok == len(nod) and nod else 1)
