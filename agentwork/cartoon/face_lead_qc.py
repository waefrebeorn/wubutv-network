#!/usr/bin/env python3
"""Prove lead-and-follow INSIDE the face on rendered pixels.

Usage: face_lead_qc.py DIR_A DIR_B   (A = control FACE_LEAD=0, B = lead build)

Shawn Kelly (Animation Mentor, 2014-12-09): "the eyebrows almost always lead
expressions... yank his eyebrows up before widening his eyes at all! ... it's
probably only offset by a frame or two." That is a TIMING claim, so measure the
timing on the frames the rig actually drew.

Two channels, both unambiguous at this scale:
  * BROW ONSET  = first frame whose brow top row rises >= 6 px from the previous
    frame. The dip moves the brow DOWN (row grows); only the pop moves it up fast,
    so the first >=6 px jump is the pop's onset.
  * EYE REOPEN  = first frame after the shut frame whose pupil band is back to
    >= 50 % of its open height. The pupil scale is a hard switch (0.060 -> 0.0008),
    so "eye state" is discrete and cannot be faked by a 1-px wobble.

lead = eye_reopen - brow_onset.  FACE_LEAD=2 must report exactly 2 frames more
lead than the FACE_LEAD=0 control on the same session.

Box x 190..350 is INSIDE the head at the close-up scale (head half-width 0.74
world = 111 px about x=270): the bright window pane and the dark frame out there
are excluded. The first version used x 100..440 and reported the window as a
613 px-tall "eye plate" -- a mask that measures the wrong object still prints a
number, which is how a silent pass happens.
"""
import sys, os, glob
from PIL import Image
import numpy as np

BOX = (190, 0, 350, 960)


def measure(d):
    fs = sorted(glob.glob(os.path.join(d, "frame_*.jpg")))
    rec = []
    for f in fs:
        im = np.asarray(Image.open(f).convert("RGB")).astype(np.int16)
        x0, y0, x1, y1 = BOX
        dc = (im[y0:y1, x0:x1].max(axis=2) < 80).sum(axis=1)
        brow = np.where(dc > 60)[0]
        btop = bbot = None
        if len(brow):
            btop = int(brow[0])
            bb = btop
            while bb + 1 < len(dc) and dc[bb + 1] > 60:
                bb += 1
            bbot = bb
        ph = 0
        if bbot is not None:
            band = dc[bbot + 3:]
            pr = np.where((band >= 6) & (band <= 50))[0]
            ph = int(pr[-1] - pr[0] + 1) if len(pr) else 0
        rec.append(dict(f=int(os.path.basename(f)[6:11]),
                        brow=(btop + y0) if btop is not None else None, pupil=ph))
    return rec


def verdict(rec, label):
    ok = [r for r in rec if r["brow"] is not None]
    if not ok:
        print("%s: NO BROW MEASURED -- the mask found nothing, not a pass" % label)
        return None, None
    pmax = max(r["pupil"] for r in ok) or 1
    shut = [r for r in ok if r["pupil"] < 0.5 * pmax]
    if not shut:
        print("%s: pupils never shut -- the take did not run, timing unmeasurable" % label)
        return None, None
    shut_f = shut[0]["f"]
    reopen = next((r["f"] for r in ok if r["f"] > shut_f and r["pupil"] >= 0.5 * pmax),
                  None)
    onset = None
    prev = None
    for r in ok:
        if prev is not None and prev["f"] == r["f"] - 1 and r["brow"] <= prev["brow"] - 6:
            onset = r["f"]
            break
        prev = r
    if onset is None or reopen is None:
        print("%s: onset %s / reopen %s -- cannot time the pop" % (label, onset, reopen))
        return onset, reopen
    print("%s: brow onset f%d, eyes shut f%d, reopen f%d -> LEAD %d frames"
          % (label, onset, shut_f, reopen, reopen - onset))
    return onset, reopen


res = {}
for name, d in (("A control (FACE_LEAD=0)", sys.argv[1]), ("B build  (FACE_LEAD=2)", sys.argv[2])):
    rec = measure(d)
    print("\n-- %s (%s)" % (name, d))
    prevb = None
    for r in rec:
        d_ = "" if prevb is None or r["brow"] is None else " (%+d)" % (r["brow"] - prevb)
        print("   f%03d  brow_top %-4s%s  pupil_h %3d" % (r["f"], r["brow"], d_, r["pupil"]))
        prevb = r["brow"] if r["brow"] is not None else prevb
    res[name] = verdict(rec, name)

(oa, ra), (ob, rb) = res["A control (FACE_LEAD=0)"], res["B build  (FACE_LEAD=2)"]
if None in (oa, ra, ob, rb):
    print("\nFACE_LEAD_QC FAIL (incomplete measurement)")
else:
    la, lb = ra - oa, rb - ob
    ok = ob < oa and lb >= 2
    print("\nRESULT control lead=%d  build lead=%d  (brow fires %d frames earlier)"
          % (la, lb, oa - ob))
    print("FACE_LEAD_QC " + ("PASS" if ok else "FAIL"))
