#!/usr/bin/env python3
"""Measure pupil columns on two encoded frames to prove a gaze dart moved them.

Usage: gaze_qc.py MP4 SESSION.json FRAME_A FRAME_B
Prints the dark-pixel column clusters inside each eye plate for both frames.
The dart is a translation in X only: the plate band (white) must keep its size and
both pupils must move the SAME direction by the same amount, or the "dart" is a face
fault and not an eye beat.
"""
import json, subprocess, sys
from PIL import Image

MP4, SESS, FA, FB = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
s = json.load(open(SESS))
W, H = s["w"], s["h"]


def frame(n):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", MP4, "-vf",
        "select=eq(n\\,%d)" % n, "-fps_mode", "passthrough", "-frames:v", "1",
        "-f", "image2pipe", "-vcodec", "png", "-"])
    import io
    return Image.open(io.BytesIO(raw)).convert("RGB")


def pupils(im):
    px = im.load()
    out = {}
    for name, x0, x1 in (("L", 195, 270), ("R", 270, 345)):
        cols = []
        for y in range(238, 285):
            for x in range(x0, x1):
                r, g, b = px[x, y]
                if max(r, g, b) < 90:
                    cols.append(x)
        if cols:
            out[name] = (sum(cols) / len(cols), min(cols), max(cols), len(cols))
    return out


a, b = frame(FA), frame(FB)
pa, pb = pupils(a), pupils(b)
print("frame %d pupils %s" % (FA, {k: tuple(round(v, 1) for v in val) for k, val in pa.items()}))
print("frame %d pupils %s" % (FB, {k: tuple(round(v, 1) for v in val) for k, val in pb.items()}))
for k in ("L", "R"):
    if k in pa and k in pb:
        print("GAZE_SHIFT %s %+0.1f px" % (k, pb[k][0] - pa[k][0]))
print("GAZE_QC_DONE")
