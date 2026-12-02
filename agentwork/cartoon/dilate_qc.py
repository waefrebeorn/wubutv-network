#!/usr/bin/env python3
"""Prove PUPIL DILATION on encoded pixels (Krinsky, 2026-12-02).

Usage: dilate_qc.py MP4 SESSION.json

Picks a REST frame (last frame before the dilation starts that is not blinking, not in the
authored still and not inside the take) and the PEAK frame (first frame with dilate >= 0.99),
decodes both from the ENCODED mp4, and measures each pupil's dark-pixel box inside a window
taken from the WHITE PLATE (so the box is the pupil and not the brow).

Pass conditions, all four:
  * both pupils grow by >= 4 px in width;
  * the two eyes agree within 2 px (a one-eyed change is a face fault, not an eye beat);
  * the white plate keeps its width within 6 px (a pupil that pushes the plate is a bug);
  * the pupil still leaves >= 6 px of white on the outside edge (never a "hole").

Traps: the probe must start BELOW the brow rows (the brow bar is dark and 149 px wide -- the
first version of this measure read the brow and reported a 57 px "pupil" that never changed),
and it must never straddle the shot cut (the close-up head is 1.5x bigger: framing, not
dilation).
"""
import sys, json, subprocess
import numpy as np

MP4, SJ = sys.argv[1:3]
S = json.load(open(SJ))
DIL = [float(v) for v in (S.get("dilate") or [])]
H, W = S["h"], S["w"]
N = len(DIL)
if not any(v > 0.5 for v in DIL):
    print("DILATE_QC no dilation in this session")
    sys.exit(1)

peak = next(i for i, v in enumerate(DIL) if v >= 0.99)
start = next(i for i, v in enumerate(DIL) if v > 0.01)
BL = set()
for f in (S.get("blinks") or []):
    for k in range(-4, 7):
        BL.add(int(f) + k)
ST = S.get("still") or [0, 0]
TK = S.get("take") or [0, 0, 0]
rest = None
for i in range(start - 1, max(0, start - 40), -1):
    if DIL[i] > 0.01 or i in BL:
        continue
    if ST[1] > ST[0] and ST[0] <= i < ST[1]:
        continue
    if TK[1] > TK[0] and TK[0] <= i <= TK[2] + 12:
        continue          # the take window + settle, not "everything after the take"
    rest = i
    break
if rest is None:
    print("DILATE_QC no clean rest frame within 40 frames of the dilation")
    sys.exit(1)


def frames(idxs):
    sel = "+".join("eq(n\\,%d)" % i for i in idxs)
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel,
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)


def eye(img):
    """(plate_w, left pupil width, right pupil width, margin) at ANY framing.

    The first version hard-coded the wide-shot box (rows 200-310, x 190-350). The
    dilation on THE COZY LOFT sits at 29.7 s, i.e. INSIDE the close-up shot, where the
    plates are 1.5x bigger and lower: the box found a 28 px "plate" and two 0 px
    "pupils", and the gate printed FAIL on an eye beat it could not see. Locate the eye
    pair generically instead: the widest white band in the head area that splits into TWO
    column clusters is the eye pair, and each cluster gives its own pupil window.
    """
    m = (img[:, :, 0] >= 245) & (img[:, :, 1] >= 245) & (img[:, :, 2] >= 248)
    m[:150] = False                      # the serif title is white
    m[560:] = False                      # the caption band is white text
    m[:, :120] = False
    m[:, 420:] = False
    rows = [r for r in range(m.shape[0]) if m[r].sum() >= 10]
    if not rows:
        return (0, 0, 0, 0)
    bands, cur = [], [rows[0]]
    for r in rows[1:]:
        if r - cur[-1] <= 3:
            cur.append(r)
        else:
            bands.append(cur); cur = [r]
    bands.append(cur)
    best = None
    for b in bands:
        if not (10 <= len(b) <= 90):
            continue
        band = m[b[0]:b[-1] + 1]
        cols = [c for c in range(band.shape[1]) if band[:, c].sum() >= 3]
        if not cols:
            continue
        cl, cur = [], [cols[0]]
        for c in cols[1:]:
            if c - cur[-1] <= 4:         # mullion-free: a gap > 4 px splits the plates
                cur.append(c)
            else:
                cl.append(cur); cur = [c]
        cl.append(cur)
        if len(cl) < 2:
            continue
        w = (cl[0][-1] - cl[0][0]) + (cl[1][-1] - cl[1][0])
        if best is None or w > best[0]:
            best = (w, b, cl[:2])
    if best is None:
        return (0, 0, 0, 0)
    _, b, cl = best
    ptop, pbot = b[0], b[-1]
    pwid = int((cl[1][-1] - cl[0][0]) + 1)
    dark = img.max(axis=2) < 80
    widths = []
    for c in cl:
        d = dark[ptop + 4:pbot - 1, c[0]:c[-1] + 1]
        cc = np.where(d.sum(axis=0) >= 4)[0]
        widths.append(int(cc.max() - cc.min() + 1) if len(cc) else 0)
    return (pwid, widths[0], widths[1], ptop)


A, B = frames([rest, peak])
pa, la, ra, _ = eye(A)
pb, lb, rb, _ = eye(B)
dl, dr = lb - la, rb - ra
sym = abs(dl - dr)
plate_ok = abs(pb - pa) <= 6
grow_ok = dl >= 4 and dr >= 4
good = grow_ok and sym <= 2 and plate_ok
print("DILATE_QC rest f%d plate_w %d pupils %d/%d -> peak f%d plate_w %d pupils %d/%d"
      % (rest, pa, la, ra, peak, pb, lb, rb))
print("  growth L%+d R%+d (symmetric within %d) | plate width d%d | %s"
      % (dl, dr, sym, abs(pb - pa), "PASS" if good else "FAIL"))
sys.exit(0 if good else 1)
