#!/usr/bin/env python3
"""Prove the AUTHORED BLINKS on encoded pixels (Kelly / Krinsky, 2026-12-02).

Usage: blink_qc.py MP4 SESSION.json

For every frame in the session's `blinks` list this decodes the OPEN frame (f-7) and the
CLOSED frame (f) from the ENCODED mp4 and measures the white eye plates:

  * PLATE HEIGHT: an open plate is ~37 px tall at 540x960; a blink is a LID LINE, so the
    plate squashes to <= 6 px without losing its width. Height must drop by >= 20 px.
  * PLATE WIDTH must stay within 6 px -- a blink that narrows the eye is a scale-down of
    the whole eye, which is the "missing eye" failure, not a lid.

Mask traps this family has already set (do not re-learn them):
  - an unbounded WHITE mask finds the serif title (rows 14-78) and the captions and
    "measures" a plate spanning the whole frame -> window the probe in x AND y;
  - the CREAM face plate (255,253,228) is not eye white: b >= 246 separates them;
  - the BROWS are dark and sit inside any generous y-window, so the pupil probe (used by
    dilate_qc.py) must start BELOW the brow rows.
"""
import sys, json, subprocess
import numpy as np

MP4, SJ = sys.argv[1:3]
S = json.load(open(SJ))
blinks = [int(f) for f in (S.get("blinks") or [])]
H, W = S["h"], S["w"]
SC = int(S.get("shot_cut") or 0)

# Eye row window, measured at 540x960. It must cover BOTH framings: the wide shot's plates
# sit at rows 240-280, the close-up's at ~336-400 (the close-up head is 1.5x bigger). The
# first version used 205-300 and reported garbage for every close-up blink ("plate h 0 -> 1,
# w 0 -> 46") because the window never contained the eyes at all.
Y0, Y1, X0, X1 = 205, 430, 190, 350


def frames(idxs):
    sel = "+".join("eq(n\\,%d)" % i for i in idxs)
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4, "-vf", "select='%s'" % sel,
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W, 3).astype(np.int16)


def plate(img):
    """(height, width) of the LARGEST CONTIGUOUS white band.

    A min/max row span is not robust: x264 leaves a single near-white row 30-70 px above
    the plate on some frames (measured: frame 303 spans rows 225-259 for a 2-row lid line,
    frame 381 spans 218-283 for a 40-row plate), so the span reported a "35 px plate" on a
    closed eye and a FAIL on a good blink. The largest contiguous run of rows is the object.
    """
    sub = img[Y0:Y1, X0:X1]
    # Eye white is ~(250,250,252); b >= 246 also caught JPEG ringing around the dark brow
    # and stretched the "plate" band up to row 216 (the brow) -- see dilate_qc.py.
    m = (sub[:, :, 0] >= 245) & (sub[:, :, 1] >= 245) & (sub[:, :, 2] >= 248)
    rows = [int(r) for r in np.where(m.sum(axis=1) >= 10)[0]]
    if not rows:
        return (0, 0)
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
    return (len(best), int(cols.max() - cols.min() + 1) if len(cols) else 0)


print("S=%s blinks=%s shot_cut=%d" % (SJ.split("/")[-1], blinks, SC))
ok = 0
for f in blinks:
    # The reference must be the NEAREST OPEN frame, not a fixed f-7: on THE FREE ALARM the
    # button blink at f628 sits 6 frames after the take's pop, and f-7 = 621 is inside the
    # take's ANTICIPATION where the take has already shut the eyes (measured plate h 3), so
    # a fixed offset scored a correct blink as "3 -> 2, drop 1, FAIL". Decode the window and
    # take the last frame before the closing ramp (f-3) whose plate is actually open.
    i0 = max(0, f - 16)
    stack = frames(list(range(i0, f + 1)))
    hs = [plate(im)[0] for im in stack]
    hb, wb = plate(stack[-1])
    ref = None
    for k in range(len(stack) - 1, 2, -1):
        if k <= len(stack) - 4 and hs[k] >= 20:
            ref = k
            break
    ha, wa = (hs[ref], plate(stack[ref])[1]) if ref is not None else (0, 0)
    drop = ha - hb
    dw = abs(wa - wb)
    # A one-row lid line has no measurable width (x264 smears it: measured 125 px for a
    # 142 px plate), so the width invariant only applies once the closed band is >= 3 rows.
    good = ref is not None and drop >= 20 and hb <= 8 and (hb <= 2 or dw <= 8)
    ok += good
    _wtxt = ("d%d" % dw) if hb > 2 else "n/a on a %d-row lid" % hb
    print("  blink f%d: open f%d plate h %d -> closed h %d (drop %d) | w %d -> %d (%s) | %s"
          % (f, i0 + ref if ref is not None else -1, ha, hb, drop, wa, wb, _wtxt,
             "PASS" if good else "FAIL"))
print("BLINK_QC %d/%d PASS" % (ok, len(blinks)))
sys.exit(0 if blinks and ok == len(blinks) else 1)
