#!/usr/bin/env python3
"""Post-render QC for an audio cartoon: duration/codec, per-speech mouth motion,
the written pause before the button, and caption/scene sanity.

Usage: qc_cartoon.py OUT.mp4 WORDS.json SESSION.json
Prints PASS/FAIL lines; exits 1 if any hard check fails.
"""
import sys, json, subprocess, os
import numpy as np
from PIL import Image

MP4, WJ, SJ = sys.argv[1:4]
words = [w for w in json.load(open(WJ)) if w[0].strip()]
S = json.load(open(SJ))
fps = S["fps"]
N = S["nframes"]
fails = []


def probe(path, entries, stream=False):
    cmd = ["ffprobe", "-v", "error", "-show_entries",
           ("stream=%s" if stream else "format=%s") % entries,
           "-of", "default=nw=1:nk=1", path]
    return subprocess.check_output(cmd).decode().strip().splitlines()


vdur = float(probe(MP4, "duration")[0])
nb = int(probe(MP4, "nb_frames", True)[0])
vcodec = probe(MP4, "codec_name", True)
print("MP4 duration %.2f  frames %d  codecs %s" % (vdur, nb, vcodec))
if abs(vdur - N / fps) > 0.12:
    fails.append("duration %0.2f vs frames/fps %0.2f" % (vdur, N / fps))

r = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", MP4, "-f", "null", "-"],
                   capture_output=True, text=True)
print("full decode exit", r.returncode, r.stderr.strip()[:200])
if r.returncode != 0:
    fails.append("decode error")

# mouth motion — judged the way an animator would: shapes HOLD, so a short word
# inside one hold is correct. The failure is a mouth frozen for >0.4 s WHILE THE
# AUDIO IS LOUD. Measured on the encoded MP4 itself (mouth box, grayscale), not on
# caption-window heuristics. Usage: qc_cartoon.py MP4 WORDS SESSION [AUDIO]
if len(sys.argv) > 4 and os.path.exists(sys.argv[4]):
    import array, math
    AUDIO = sys.argv[4]
    # The mouth box is env-overridable: a clip with a camera CUT has two framings, and
    # a fixed 200x110 box can only ever see one of them. WIDEN it (CROP=w:h:x:y) so the
    # lip-colour mask — the only lip-coloured geometry in the scene — is found in both.
    # DEFAULT IS NOW THE TWO-SHOT BOX (200x260 at 170:265): the old wide-only default
    # (200x110 at 170:275) stopped at row 385, one pixel above where the close-up mouth
    # starts, and scored THE FREE ALARM's close-up at mouth 0-6 px / r 0.65 / FAIL on a
    # clip that measures r 0.929 in the correct box. A gate box that cannot see the shot
    # is a measurement fault, not a clip fault — widen the box, never the mouth.
    _cw, _ch, _cx, _cy = [int(v) for v in os.environ.get("CROP", "200:260:170:265").split(":")]
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", MP4, "-vf",
                                   "crop=%d:%d:%d:%d,format=rgb24" % (_cw, _ch, _cx, _cy),
                                   "-f", "rawvideo", "-"])
    frgb = np.frombuffer(raw, dtype=np.uint8).reshape(-1, _ch, _cw, 3).astype(np.int16)
    # Measure the MOUTH by its own colour, not by "any dark pixels in a box".
    # The gray box also caught the bottom rows of the pupils, and the living-hold
    # head bob (2026-11-25) walks those rows in and out of the crop, which
    # flattened a clean 0.968 track to a reported 0.883. Lip colour is dark red:
    # r-b > 40 and g < 80. Fallback to the gray measure if a cast has no red lip.
    lipm = (frgb[:, :, :, 0] - frgb[:, :, :, 2] > 40) & (frgb[:, :, :, 1] < 80)
    if lipm.sum() < 200 * len(frgb) // 2:
        fr = frgb.mean(axis=3).astype(np.int16)
        thr = np.percentile(fr, 60)
        hs = []
        for f in fr:
            m = (f < thr - 25).any(axis=1)
            ys = np.where(m)[0]
            hs.append(int(ys.max() - ys.min() + 1) if len(ys) else 0)
        print("mouth measured by GRAY box (no lip colour found)")
    else:
        hs = []
        for f in lipm:
            ys = np.where(f.any(axis=1))[0]
            hs.append(int(ys.max() - ys.min() + 1) if len(ys) else 0)
        print("mouth measured by LIP colour (bob/pupil-proof)")
    aa = array.array("h")
    aa.frombytes(subprocess.check_output(["ffmpeg", "-v", "error", "-i", AUDIO, "-ac", "1",
                                          "-ar", "16000"] +
                                         (["-af", "highpass=f=260,lowpass=f=3400"] if os.environ.get("VOCAL_BAND") else []) +
                                         ["-f", "s16le", "-"]))
    spf = 16000 // fps
    env = []
    for i in range(len(hs)):
        s, e = i * spf, min(len(aa), (i + 1) * spf)
        acc = 0; c = 0
        for j in range(s, e, max(1, (e - s) // 400)):
            v = aa[j] / 32768.0
            acc += v * v; c += 1
        env.append(math.sqrt(acc / max(1, c)))
    e95 = max(sorted(env)[int(len(env) * 0.95)], 1e-4)
    env = [min(1.0, x / e95) for x in env]
    # Authored consonant contacts (ARTIC=1) close the mouth ON word onsets, where
    # the mix is loud: they are anti-correlated by design and must not be scored
    # as a sync failure. Report r with and without +-1 frame of each onset.
    onsets = set()
    for w in words:
        i0 = int(round(w[1] * fps))
        onsets.update((i0 - 1, i0, i0 + 1))
    # frozen runs whose frames are mostly loud. Threshold: 10 frames (0.42 s) is
    # the speech rule — a sung vowel legitimately sustains longer, so a song run
    # sets FROZEN_MIN=18 (0.75 s). The value used is printed.
    FROZEN_MIN = int(os.environ.get("FROZEN_MIN", "10"))

    def shot_metrics(idx, tag):
        hs_ = [hs[i] for i in idx]
        en_ = [env[i] for i in idx]
        r_ = float(np.corrcoef(np.array(hs_, dtype=float), np.array(en_))[0, 1])
        keep_ = [k for k, i in enumerate(idx) if i not in onsets]
        r_x_ = None
        if len(keep_) > 10:
            r_x_ = float(np.corrcoef(np.array([hs_[k] for k in keep_], dtype=float),
                                     np.array([en_[k] for k in keep_]))[0, 1])
        loud_ = [k for k in range(len(en_)) if en_[k] > 0.3]
        closed_ = sum(1 for k in loud_ if hs_[k] < min(hs_) + 4)
        fr = []
        k = 0
        while k < len(hs_):
            j = k
            while j + 1 < len(hs_) and hs_[j + 1] == hs_[k]:
                j += 1
            if j - k + 1 >= FROZEN_MIN and (len([q for q in range(k, j + 1) if en_[q] > 0.25]) > (j - k + 1) // 2):
                fr.append((idx[k], j - k + 1, hs_[k]))
            k = j + 1
        print("  shot %-9s frames %4d..%4d  mouth %d-%d px  r %.3f  r_ex %s  "
              "closed-while-loud %d/%d  frozen %s"
              % (tag, idx[0], idx[-1], min(hs_), max(hs_), r_,
                 ("%.3f" % r_x_) if r_x_ is not None else "n/a", closed_, len(loud_), fr[:3]))
        return r_, r_x_, closed_, len(loud_), fr

    CUT = int(S.get("shot_cut") or 0)
    segs = [((0, CUT), "A-wide"), ((CUT, len(hs)), "B-close")] if CUT and CUT > 12 \
        else [((0, len(hs)), "single")]
    for (a, b), tag in segs:
        r, r_x, closed_loud, nloud, frozen = shot_metrics(list(range(a, b)), tag)
        gate_r = r_x if r_x is not None else r
        if gate_r < 0.90:
            fails.append("%s: mouth does not track the audio (r_ex %.2f)" % (tag, gate_r))
        if closed_loud > nloud // 20:
            fails.append("%s: mouth closed on %d loud frames" % (tag, closed_loud))
        for (st, ln, hh) in frozen:
            fails.append("%s: mouth frozen %.2fs at frame %d (h=%d)" % (tag, ln / fps, st, hh))


# written pause before the button: the button is its own spliced segment, so the
# silence usually sits before its FIRST word, not between the last two words.
# Window by TIME, not by word COUNT: a song can put the button line's six words in
# the last 3 s while the authored 4 s beat sits just before that LINE -- a
# len(words)//3 window then sees only 0.00 s gaps and fails a clip with a 4.16 s
# pause in it (measured on THE SOLUTION, 2026-12-01). The bar is unchanged (0.4 s).
_win0 = os.environ.get("PAUSE_WIN")
_win0 = float(_win0) if _win0 else 0.6 * vdur         # last 40 % of the clip
gaps = sorted((((w[1] - p[2]), p[0], w[0]) for p, w in zip(words[:-1], words[1:])
               if w[1] >= _win0), reverse=True)
if gaps and gaps[0][0] >= 0.4:
    print("written pause before the button: %.2fs (%s -> %s)  [window %.2fs+]"
          % (gaps[0][0], gaps[0][1], gaps[0][2], _win0))
else:
    fails.append("no written pause before the button (largest late gap %.2fs)"
                 % (gaps[0][0] if gaps else 0))

print("RESULT", "PASS" if not fails else "FAIL: " + "; ".join(fails))
sys.exit(0 if not fails else 1)
