#!/usr/bin/env python3
"""Audio-driven blocky cartoon driver.
Usage: make_audio_cartoon.py AUDIO.wav WORDS.json 'TITLE' OUT.mp4
Env: RENDER_SCRIPT (default clean_render.py), SPEAKER_ROT, BG_ROT, HUE_SHIFT,
     CARTOON_FPS, SKIP_EXISTING=1.
"""
import os, sys, json, math, array, subprocess, colorsys, shutil

AUDIO, WORDS, TITLE, OUT = sys.argv[1:5]
BASE = os.path.splitext(os.path.basename(AUDIO))[0]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RENDER = os.environ.get("RENDER_SCRIPT", os.path.join(HERE, "clean_render.py"))
FPS = int(os.environ.get("CARTOON_FPS", "24"))
W, H = 540, 960
PY = sys.executable

FOOTER = os.environ.get("FOOTER", "MADE WITH SUNO")

anton = "/opt/data/shitpost-box/fonts/Anton-Regular.ttf"
serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def probe_dur(p):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", p]).decode().strip())

DUR = probe_dur(AUDIO)
N = int(round(DUR * FPS))
words = json.load(open(WORDS))
# normalize possible dict shape
if isinstance(words, dict):
    words = words.get("words", words.get("segments", []))
    words = [[w.get("word", w.get("text", "")), w["start"], w["end"]] for w in words]

# ---------- RMS envelope ----------
# VOCAL_BAND=1 restricts the envelope to the voice range. On a Suno track the
# full-band RMS is dominated by drums/bass, so the mouth pumps on every beat
# instead of following the vocal. Gates must measure the same band.
VBAND = ["-af", "highpass=f=260,lowpass=f=3400"] if os.environ.get("VOCAL_BAND") else []


def rms_env():
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", AUDIO, "-ac", "1", "-ar", "16000"] + VBAND + [
        "-f", "s16le", "-"])
    a = array.array("h"); a.frombytes(raw)
    sr = 16000; spf = sr // FPS
    out = []
    for i in range(N):
        s = i * spf; e = min(len(a), s + spf)
        if e <= s:
            out.append(0.0); continue
        acc = 0
        # stride for speed
        step = max(1, (e - s) // 400)
        c = 0
        for j in range(s, e, step):
            v = a[j] / 32768.0
            acc += v * v; c += 1
        out.append(math.sqrt(acc / max(1, c)))
    return out

rms = rms_env()
# normalize to 0..1 using 95th percentile-ish
srt = sorted(rms); p95 = srt[int(len(srt) * 0.95)] if srt else 1.0
p95 = max(p95, 1e-4)
rms = [min(1.0, r / p95) for r in rms]

# smooth envelope
sm = []
for i in range(N):
    lo = rms[max(0, i - 1)]; hi = rms[min(N - 1, i + 1)]
    sm.append(0.25 * lo + 0.5 * rms[i] + 0.25 * hi)

# Rescale word times onto the MEASURED speech span. edge-tts pads ~0.5 s at the
# head and tail of every segment, and whisper stamps the first word near 0.0, so
# raw word times sit early and stretch past the real audio.
#
# BUT this correction only applies to a TTS track, which starts with silence.
# A Suno track has a music bed from t=0, so the whole file reads as "loud" and
# the rescale became a constant -1.07 s shift that ran every caption ahead of
# the vocal (measured 2026-11-25). Detect the music bed and leave the ASR
# timings alone.
_loud_i = [i for i, v in enumerate(sm) if v > 0.25]
_head_loud = sum(1 for v in sm[:max(2, int(0.25 * FPS))] if v > 0.25)
_MUSIC_BED = _head_loud >= max(2, int(0.25 * FPS)) * 0.8
_wf = min(w[1] for w in words) if words else None
if _loud_i and words and not _MUSIC_BED and _wf is not None and _wf < 0.35:
    # whisper's zero-stamp (first word at ~0.0) is the actual tell that the
    # timings need correcting. Real ASR on a track with an intro starts the
    # first word where it is (1.18 s here), and rescaling that drags every
    # caption late by the lead-in length.
    _lo, _hi = _loud_i[0] / FPS, (_loud_i[-1] + 1) / FPS
    _wl = max(w[2] for w in words)
    if _wl - _wf > 0.2 and _hi - _lo > 0.2:
        _k = (_hi - _lo) / (_wl - _wf)
        for _w in words:
            _w[1] = _lo + (_w[1] - _wf) * _k
            _w[2] = _lo + (_w[2] - _wf) * _k
        print("RESCALED words into speech span %.2f-%.2f" % (_lo, _hi), flush=True)
elif _MUSIC_BED:
    print("MUSIC BED detected: ASR word timings kept as-is", flush=True)
else:
    print("ASR word timings kept as-is (first word at %.2fs)" % (_wf or 0.0), flush=True)


def in_speech(t):
    for w in words:
        if w[1] - 0.05 <= t <= w[2] + 0.08:
            return True
    return False

# The mouth is the ENVELOPE, not a word lookup. Gating on whisper word windows
# put the mouth open across sentence gaps whenever the timings drifted (measured:
# 111 frames / 4.6 s of flapping in silence). Silence (<0.04) closes it; any
# audible frame gets a 0.18 floor so quiet phonemes still read as speech.
#
# HOLD law (2026-11-24, Lemay timing notes): a hand animator never redraws the
# mouth on every frame — shapes are held, 2 frames minimum, and long holds are
# "moving holds" with a trace-back drawing so they don't freeze. Per-frame RMS at
# 24 fps is chatter, so median-of-3 + a sticky hold reproduces "on twos" while
# keeping the envelope correlation. MOUTH_HOLD=0 restores the raw envelope.
def med3(v):
    o = []
    for i in range(len(v)):
        w = v[max(0, i - 1):min(len(v), i + 2)]
        o.append(sorted(w)[len(w) // 2])
    return o

raw = []
for i in range(N):
    e0 = sm[i]
    raw.append(0.0 if e0 < 0.04 else max(0.18, min(1.0, e0 * 1.35)))

mouth = list(raw)
if int(os.environ.get("MOUTH_HOLD", "1")):
    m3 = med3(raw)
    eps = float(os.environ.get("HOLD_EPS", "0.09"))
    hmax = int(os.environ.get("HOLD_MAX", "5"))
    held = []
    run = 0
    for i, v in enumerate(m3):
        # hold while the change is below the threshold AND the hold is short.
        # Without the run cap a slow drift (0.02/frame) freezes the mouth for the
        # whole ramp — measured 36-frame holds and a dead mouth on 24% of words.
        if held and run < hmax and abs(v - held[-1]) < eps:
            held.append(held[-1]); run += 1
        else:
            held.append(v); run = 0
    # silence stays shut: a median window must never invent openness in a gap
    for i in range(N):
        if raw[i] == 0.0:
            held[i] = 0.0
    # moving hold: split a long flat run into [hold | trace-back], the way an
    # animator shoots a trace-back drawing back and forth. Applied per RUN, never
    # per frame — a per-frame jitter destroys the hold it was meant to soften.
    out = list(held)
    i = 0
    while i < N:
        j = i
        while j + 1 < N and held[j + 1] == held[i]:
            j += 1
        L = j - i + 1
        if L >= 6 and held[i] > 0:
            for m in range(i + L // 2, j + 1):
                out[m] = min(1.0, max(0.0, held[m] + 0.012))
        i = j + 1
    mouth = out

# ---------- stress weighting (2026-11-28) ----------
# Source: drawnfilms.com lip-sync guide + animperia.com chart, both read this run.
# "Hit the stressed words harder. Open wider on the word that matters and let the
# small words stay small." An RMS envelope gives a whole sung line ONE loudness curve,
# so every syllable opens by the same authority and the line reads as a flat flap.
# Measure each word's own vocal energy against the median of the words around it and
# widen only the words that are actually hot.
#   STRESS=0.12 -> a word 50% hotter than its neighbourhood opens 12% wider, capped.
STRESS = float(os.environ.get("STRESS", "0") or 0)
if STRESS > 0 and words:
    _we = []
    for _w in words:
        _a = int(_w[1] * FPS); _b = max(_a + 1, int(_w[2] * FPS))
        _seg = sm[_a:min(N, _b)]
        _we.append(sorted(_seg)[int(len(_seg) * 0.75)] if _seg else 0.0)
    _boosted = 0
    for _k, _w in enumerate(words):
        _loc = _we[max(0, _k - 6):_k + 7]
        _med = sorted(_loc)[len(_loc) // 2]
        if _med <= 1e-4 or _we[_k] <= _med:
            continue
        _g = 1.0 + STRESS * min(1.0, (_we[_k] / _med - 1.0) / 0.5)
        if _g <= 1.001:
            continue
        _a = int(_w[1] * FPS); _b = max(_a + 1, int(_w[2] * FPS))
        for _j in range(_a, min(N, _b)):
            if mouth[_j] > 0.15:
                mouth[_j] = min(1.0, mouth[_j] * _g)
        _boosted += 1
    print("STRESS x%.2f on %d words (window 13)" % (STRESS, _boosted), flush=True)

# ---------- articulation (speech + song tracks) ----------
# A sung mix has no gaps: the band-limited envelope holds a near-constant value
# through a held note, and median-of-3 + hold then freezes the mouth at one open
# shape for up to 1.1 s (measured: 9 frozen runs 0.42-1.08 s in the 86 s cut).
# A singer articulates: put a 2-frame consonant contact on each word onset — jaw
# leads by one frame, then the vowel opens again.
#
# CLOSED-ONSET law (Brian Lemay, Lip Sync Book, learned 2026-11-26): a sound that
# is made with the lips closed must be drawn ON the sound or one frame BEFORE it,
# and held >= 2 frames or nobody sees it. The envelope cannot see a stop: the jaw
# number stays high through the "m" of "more" because the vowel after it is loud.
# So the words that begin with a bilabial/labiodental (B F M P V) or a puckered
# W/Q get their own contact at i0-1..i0, capped at CONTACT (0.12 world = 3-5 px)
# rather than a full seal: this rig has no lip-press control, and a 0.0 opening
# would read as "closed while loud" to the numeric gate. A press it can draw.
_CLOSED_ONSET = set("bfmpvwq")
_ARTIC = int(os.environ.get("ARTIC", "0"))
if _ARTIC and words:
    _dip = float(os.environ.get("ARTIC_DIP", "0.45"))
    _contact = float(os.environ.get("ARTIC_CONTACT", "0.12"))
    _sealed = 0
    for _w in words:
        _i0 = int(round(_w[1] * FPS))
        _first = (_w[0].strip().lstrip("\"'(")[:1] or "").lower()
        if _first in _CLOSED_ONSET:
            for _j in (_i0 - 1, _i0):
                if 0 <= _j < N and mouth[_j] > _contact:
                    mouth[_j] = max(_contact, mouth[_j] * 0.55)
                    _sealed += 1
            continue
        # ARTIC=2 keeps ONLY the closed-lip contacts: Lemay's rule 3 says do not
        # draw every vowel, and a dip on every onset measurably costs holds
        # (redraw 32% -> 43% on the 52 s thermostat track) for nothing.
        if _ARTIC == 1:
            for _j in (_i0 - 1, _i0):
                if 0 <= _j < N and mouth[_j] > 0.10:
                    mouth[_j] = max(_contact, mouth[_j] * _dip)
    print("ARTIC contacts on %d word onsets (mode %d, dip %.2f, %d closed-lip)" % (
        len(words), _ARTIC, _dip, _sealed), flush=True)

# ---------- caption groups ----------
# maxw 7 (3 rendered lines fit the band) + a fold pass: a card of one or two
# words reads as a stutter, so it joins its neighbour unless that pushes the
# card past 9 words. Measured on the Suno lyric: maxw 6 split phrases mid-clause
# ("in the | morning", "deal with | it.") and left "it." alone on screen.
def make_groups(words, maxw=7, gap=0.75):
    gs = []; cur = []
    for w in words:
        if not w[0].strip():
            continue
        if cur and (w[1] - cur[-1][2] > gap or len(cur) >= maxw or
                    cur[-1][0].rstrip().endswith((".", "?", "!"))):
            gs.append(cur); cur = []
        cur.append(w)
    if cur:
        gs.append(cur)
    out = []
    for g in gs:
        if out and len(g) < 3 and len(out[-1]) + len(g) <= 9:
            out[-1] = out[-1] + g
        elif out and len(out[-1]) < 3 and len(out[-1]) + len(g) <= 9:
            out[-1] = out[-1] + g
        else:
            out.append(list(g))
    return out

groups = make_groups(words)
if not groups:
    groups = [[["", 0.0, DUR]]]

# ---------- authored stillness + brow drop (Paez, 2026-11-26) ----------
# "Some of the strongest acting happens in a pause: a held moment before a reaction."
# The window must be bound to the MEASURED SILENCE IN THE ENVELOPE, not to ASR word
# stamps: whisper stamps a TTS word up to 0.4 s late, and a still window keyed on the
# word grid froze OVER the first syllable of the button (measured: mouth 0.18-1.00
# inside the "silent" beat on THE DOOR ON THE LEFT). The envelope is what the rig
# draws, so the envelope decides where the picture is allowed to stop moving.
_still = [0, 0]
_drop = [0, 0]
if words and N > 0:
    _lim = int(DUR * 0.66 * FPS)
    # The beat is a pause BEFORE a line, never the tail after the last word. On a TTS
    # track the trailing silence is usually the longest run in the clip, and choosing it
    # puts the freeze and the take on dead air after the button instead of on the beat
    # that leads into it (measured on THE ELEVEN DOLLAR SOAP: tail 2.41 s beat the real
    # 2.04 s pre-button pause, so TAKE came out [0,0,0] and the button had no pop).
    _lastw = int(round(max(w[2] for w in words) * FPS))
    _runs, _s = [], None
    for _i in range(_lim, N):
        if raw[_i] == 0.0:
            if _s is None:
                _s = _i
        elif _s is not None:
            if _s < _lastw:
                _runs.append((_i - _s, _s, _i))
            _s = None
    if _s is not None and _s < _lastw:
        _runs.append((N - _s, _s, N))
    if _runs:
        _L, _a, _b = max(_runs)
        if _L >= int(round(0.9 * FPS)):
            _e = _b                      # first loud frame after the pause
            _s2 = max(_a, _e - int(round(0.80 * FPS)))
            _still = [_s2, _e]
            _drop = [_e, N]
        print("BEAT envelope silence %d frames at %.2f-%.2f -> still %s drop %s" % (
            _L, _a / FPS, _b / FPS, _still, _drop), flush=True)
    # On a MUSIC BED the band-limited envelope never reaches zero (the instruments
    # keep the band alive), so the envelope-silence rule above can never fire: the
    # 2026-11-28 cut found its only "silence" in the last 0.3 s. Fall back to the
    # largest inter-word gap in the last third — a sung phrase break IS silence in the
    # vocal — and freeze only its FINAL 0.80 s, so ASR lateness cannot slide the still
    # over the next syllable. The brow pop still starts on the first word after it.
    if _still == [0, 0] and _MUSIC_BED:
        _gaps = []
        _sw = sorted(words, key=lambda w: w[1])
        for _p, _q in zip(_sw[:-1], _sw[1:]):
            if _q[1] > DUR * 0.66 and _q[1] - _p[2] > 1.2:
                _gaps.append((_q[1] - _p[2], _p[2], _q[1]))
        if _gaps:
            # the LAST qualifying gap is the one before the button, which is the beat
            # that matters; the largest gap usually sits before the thesis build.
            _L2, _ga, _gb = _gaps[-1]
            _e = int(round(_gb * FPS))
            _s2 = max(int(round(_ga * FPS)), _e - int(round(0.80 * FPS)))
            _still = [_s2, _e]
            _drop = [_e, N]
            print("BEAT word gap %.2fs at %.2f-%.2f (music bed) -> still %s drop %s" % (
                _L2, _ga, _gb, _still, _drop), flush=True)

# ---------- word-gap brow accents (2026-11-28, song fix) ----------
# LIVING_HOLD's accent detector wants >=6 silent envelope frames before a word, and a
# music bed never leaves six quiet frames: measured 0 brow onsets on the last two Suno
# cuts, so the only face change in the whole clip was the button pop. A sung phrase
# break IS silence in the vocal even when the band stays loud (this cut has 2.5 s with
# no words before the button), so fire the accent on every word that starts after a
# >= 0.35 s WORD gap. Envelope onsets and word-gap onsets are unioned in the renderer.
_acc = []
_sw = sorted(words, key=lambda w: w[1])
for _k, _q in enumerate(_sw):
    _f = int(round(_q[1] * FPS))
    if _still[0] <= _f < _still[1]:
        continue
    if _k == 0:
        if _q[1] >= 0.60:
            _acc.append(_f)
        continue
    if _q[1] - _sw[_k - 1][2] >= 0.35:
        _acc.append(_f)
print("WORD-GAP accents %d at frames %s" % (len(_acc), _acc[:14]), flush=True)

# ---------- character take on the button (School of Motion, 2026-11-28) ----------
# A "take" is four poses: start -> ANTICIPATION (the opposite of the pose to come:
# head down, eyes closing) -> a 1-frame POP to the accent (head up, eyes open, brow
# pop) -> SETTLE (a smaller version of the accent, which is the pose the viewer
# actually reads). Timing from the article's Warner Bros formula: ~90% ease into the
# anticipation over 6 frames, a 1-frame pop, then a ~70% ease into the settle over 7
# frames. Bound to the first loud frame after the authored still, so the freeze, the
# dip and the pop all land on the button instead of scattering across the last line.
TAKE = [0, 0, 0]
if _drop[1] > _drop[0]:
    _btn = int(round(_drop[0]))
    # The anticipation is the movement OUT of the authored stillness, so it must be
    # allowed to eat into the freeze: a take whose anticipation starts ON the button
    # frame has one frame of dip and no read. Keep >= 0.35 s of real hold, then hand
    # the last 6 frames of the pause to the dip.
    _a0 = max(_still[0] + int(round(0.35 * FPS)), _btn - 6)
    if N - _a0 >= 14:
        TAKE = [_a0, min(_btn + 1, N - 8), min(_btn + 8, N - 1)]
        if _still[1] > _a0:
            _still[1] = _a0
        print("TAKE frames %s (anticipation %d-%d, pop %d, settle %d-%d) still %s" % (
            TAKE, TAKE[0], TAKE[1] - 1, TAKE[1], TAKE[1] + 1, TAKE[2], _still), flush=True)

# ---------- rest clamp inside the authored still window (2026-11-28) ----------
# On a song the band-limited envelope stays loud through an instrumental fill (measured
# env 0.52-0.81 inside a 1.5 s word gap on this cut), so the jaw keeps flapping through
# the phrase break and the freeze reads as a stuck head with a talking mouth: beat_qc
# measured still 0.030 vs speech 0.036 = 83% of speech motion, FAIL. The gap was chosen
# from WORD timings — nobody is singing there — so the jaw belongs near rest for the
# hold. Ramp to a rest contact and back, not a seal: 0.18 = ~9 px, above the gate's
# "closed" band, so authored stillness never scores as closed-while-loud.
if _still[1] - _still[0] >= 6 and float(os.environ.get("STILL_REST", "0") or 0) > 0:
    _sa, _sb = _still
    _rest = float(os.environ.get("STILL_REST", "0"))
    # The jaw settles BEFORE the hold and releases AFTER it: a ramp that runs inside
    # the window makes the "still" measure as motion (face_hold_qc read 38.6% of
    # speech, mostly the two 3-frame eases). Ramp in over 4 frames ahead of the hold
    # and out over 2, so the authored window is flat.
    _rin, _rout = 4, 2
    _j0 = max(0, _sa - _rin + 1)
    for _j in range(_j0, min(N, _sb + _rout)):
        if _j < _sa:
            _ww = min(1.0, (_j - _j0 + 1) / float(_rin))
        elif _j < _sb:
            _ww = 1.0
        else:
            _ww = max(0.0, 1.0 - (_j - _sb + 1) / float(_rout))
        mouth[_j] = mouth[_j] * (1 - _ww) + _rest * _ww
        if _sa <= _j < _sb and _j >= (_sa + _sb) // 2:   # moving hold, never frozen-run
            mouth[_j] = min(1.0, mouth[_j] + 0.01)
    print("STILL REST clamp %d-%d (ramp in from %d, out to %d) to %.2f" % (
        _sa, _sb, _j0, min(N, _sb + _rout), _rest), flush=True)

# ---------- gaze darts: interior monologue (Sintay + Kelly, 2026-11-29) ----------
# The rig could hold a pose and flap a jaw, but the pupils never left centre, so the
# character had no thought process on screen. Kelly: subtext drives "searching eye
# movements"; Sintay: the acting lives in the BUSINESS inside a major pose. A dart is
# authored in a vocal gap (one action at a time — the mouth owns the loud frames),
# translated in X only, and snapped back before the next word so the eyes are on the
# viewer when the line lands. Three darts maximum: uniform darts are chatter.
gaze = [0.0] * N
_ws = sorted(words, key=lambda w: w[1])
_gaps = []
for _p, _q in zip(_ws[:-1], _ws[1:]):
    _gl = _q[1] - _p[2]
    if _gl >= 0.55:
        _gaps.append((_gl, _p[2], _q[1]))
_gaps.sort(reverse=True)
_nd = 0
for _gl, _ga, _gb in _gaps[:5]:
    _f0 = int(round((_ga + 0.08) * FPS))
    _f1 = int(round((_gb - 0.10) * FPS))
    if _f1 - _f0 < 5:
        continue
    _mid = (_f0 + _f1) // 2
    if (_still[1] > _still[0] and _still[0] - 2 <= _mid < _still[1]) or (TAKE[1] > TAKE[0] and _mid >= TAKE[0]):
        continue          # the freeze and the take own their frames
    # One action at a time: a dart under a loud band envelope (an instrumental fill
    # keeps the jaw flapping with nobody singing) competes with the mouth. Measured
    # mean opening in the window decides; > 0.45 is a talking frame, not a thinking one.
    _mm = sum(mouth[_f0:_f1 + 1]) / float(max(1, _f1 - _f0 + 1))
    if _mm > 0.45:
        print("GAZE skip gap %.2fs at %.2f (mouth mean %.2f)" % (_gl, _ga, _mm), flush=True)
        continue
    _d = 1.0 if _nd % 2 == 0 else -1.0
    _h1 = min(_f1, _f0 + 2 + int(round(min(_gl - 0.30, 0.70) * FPS)))
    for _j in range(_f0, _f1):
        if _j < _f0 + 2:                      # 2-frame lead into the dart
            gaze[_j] = _d * 0.55 * (_j - _f0 + 1) / 2.0
        elif _j < _h1:                        # hold off-camera (the thinking pose)
            gaze[_j] = _d
        else:                                 # 3-frame snap back to the viewer
            gaze[_j] = _d * max(0.0, 1.0 - (_j - _h1 + 1) / 3.0)
    _nd += 1
    if _nd >= 3:
        break
print("GAZE darts %d at gaps %s (frames %s)" % (
    _nd, [round(g[0], 2) for g in _gaps[:3]],
    [i for i, v in enumerate(gaze) if abs(v) > 0.9][:6]), flush=True)

# ---------- stance / weight shift (Garcia, 2026-11-29) ----------
# A symmetric, dead-centred standing figure reads as a mannequin. Garcia: the CG over
# one foot shifts weight, hips rise on that side and shoulders drop (contrapposto), and
# the upper torso counter-shifts so the body does not tip — Vilppu: the shift "extends
# to the neck and head, going up, which tends to move in the opposite direction again".
# Mendenhall: a weight shift is a KEY POSE, "even if you are just animating a weight
# shift" every part of the body changes.
#
# This rig cannot reframe (the face gates measure a fixed crop), but it does not need
# to: the head stays level and inside the crop while the body moves under it. One
# shift per clip, authored in a PAUSE whose band envelope is quiet (one action at a
# time), 10 frames of 70% ease-out, then held — that is the second major pose.
sway = [0.0] * N
_sw_gap = None
for _p, _q in zip(_ws[:-1], _ws[1:]):
    _gl = _q[1] - _p[2]
    if _gl < 0.70 or _p[2] < 0.22 * DUR:
        continue
    _f0 = int(round((_p[2] + 0.10) * FPS))
    _f1 = int(round((_q[1] - 0.15) * FPS))
    if _f1 - _f0 < 4:
        continue
    if _still[1] > _still[0] and _f0 < _still[1] + 6 and _f1 > _still[0] - 6:
        continue                                  # the freeze owns its frames
    if TAKE[1] > TAKE[0] and _f1 >= TAKE[0] - 4:
        continue                                  # the take owns the button
    _mm = sum(mouth[_f0:_f1 + 1]) / float(max(1, _f1 - _f0 + 1))
    if _mm > 0.45:
        print("SWAY skip gap %.2fs at %.2f (mouth mean %.2f)" % (_gl, _p[2], _mm), flush=True)
        continue
    if any(abs(_j - (_f0 + _f1) // 2) < 26 for _j, v in enumerate(gaze) if v):
        continue                                  # a dart and a stance both own a pause
    if _sw_gap is None or _gl > _sw_gap[0]:
        _sw_gap = (_gl, _p[2], _f0, _f1)
if _sw_gap is not None:
    _gl, _ga, _f0, _f1 = _sw_gap
    _ramp = 10
    _s0 = max(_f0, 2)
    for _j in range(_s0, N):
        _u = min(1.0, (_j - _s0 + 1) / float(_ramp))
        sway[_j] = 1.0 - (1.0 - _u) ** 2.2        # 70% ease-out: settle, do not snap
    print("SWAY %.2fs gap at %.2f -> frames %d..%d ramp, held to end %d"
          % (_gl, _ga, _s0, _s0 + _ramp, N), flush=True)
else:
    print("SWAY no quiet pause found: stance held at rest", flush=True)

# ---------- phrase head accent (Goldberg phrasing, 2026-12-01) ----------
# "Head and body sync is more important than actual lip-sync" (Goldberg, 40s Warners:
# the articulation can be mushy, the head accents convince anyway; Marvin the Martian
# has no mouth at all). And "be telegraphic with your posing: spend very little time
# getting to the pose, spend more time once you arrive."
#
# One head HIT per spoken phrase: the first word that starts after a >= 0.38 s gap. Max
# 3, >= 1.6 s apart, never inside the still, the take, or a gaze dart (one action at a
# time -- the mouth owns the loud frames, the head owns the phrase boundary). The dip
# before the hit is authored in the renderer, so the accent has an anticipation.
nod = []
_nprot = [f for f, v in enumerate(gaze) if abs(v) > 0.01]
for _k, _q in enumerate(_ws):
    _f = int(round(_q[1] * FPS))
    if _f < 10 or _f >= N - 12:
        continue
    if _k and _q[1] - _ws[_k - 1][2] < 0.38:
        continue
    if _still[1] > _still[0] and _still[0] - 6 <= _f < _still[1] + 4:
        continue
    if TAKE[1] > TAKE[0] and _f >= TAKE[0] - 16:
        continue                       # the take owns the button
    if any(abs(_f - _p) < 8 for _p in _nprot):
        continue                       # a dart and a nod both own the eyes
    if any(abs(_f - _p) < int(1.6 * FPS) for _p in nod):
        continue
    nod.append(_f)
    if len(nod) >= 3:
        break
print("NOD phrase hits %d at frames %s (%s s)" % (
    len(nod), nod, [round(f / FPS, 2) for f in nod]), flush=True)

# ---------- blinks: for a reason, never on a metronome (Shawn Kelly, 2026-12-02) ----------
# clean_render.py blinked on `(i - 48) % 106` — a 4.42 s metronome in every clip. Kelly
# (ILM, Animation Mentor): the "blink every 2 seconds" rule is "wrong", and a character
# built on it reads as a robot (his example is literally Ex Machina's android). The
# useful blinks land on a SHIFT OF THOUGHT — Walter Murch's "we blink to cut the film of
# our own lives" — so the rig now blinks on words that OPEN a new phrase (word starting
# after a >= 0.35 s word gap, the same evidence the word-gap accents use), placed so the
# lid is fully OPEN on that word: close 3, hold 2, open 3. Kelly's order is
# realization -> blink -> new state, so the blink is the cut and the change is read after.
# The button gets the comedy version: "a long pause, with two wide-eyed blinks would be
# funny" — a DOUBLE blink after the take's pop. BLINK_SCALE=0 restores the metronome.
blinks = []
_bl_prot = [f for f, v in enumerate(gaze) if abs(v) > 0.01] + list(nod)
if float(os.environ.get("BLINK_SCALE", "1") or 1) >= 1:
    _cand = []
    for _k, _q in enumerate(_ws):
        _f = int(round(_q[1] * FPS))
        if _f < 36 or _f >= N - 24:
            continue
        if _k == 0 or _q[1] - _ws[_k - 1][2] < 0.35:
            continue
        if _still[1] > _still[0] and _still[0] - 12 <= _f < _still[1] + 6:
            continue                              # the freeze owns its frames
        if TAKE[1] > TAKE[0] and _f >= TAKE[0] - 20:
            continue                              # the take owns the button
        if any(abs(_f - _p) < 12 for _p in _bl_prot):
            continue                              # a nod / dart owns those eyes
        _cand.append(_f)
    for _f in _cand:                              # >= 2.2 s apart, 3 maximum
        if any(abs(_f - _p) < int(2.2 * FPS) for _p in blinks):
            continue
        blinks.append(_f)
        if len(blinks) >= 3:
            break
if TAKE[1] > TAKE[0]:                             # double blink on the button (comedy)
    _b0 = TAKE[1] + 6
    for _d in (0, 10):
        _f = _b0 + _d
        if _f < N - 14 and not any(abs(_f - _p) < 8 for _p in blinks):
            blinks.append(_f)
blinks.sort()
print("BLINK for a reason %d at frames %s (%s s)" % (
    len(blinks), blinks, [round(f / FPS, 2) for f in blinks]), flush=True)

# ---------- pupil dilation on the word the joke turns on (Krinsky, 2026-12-02) ----------
# Nothing had ever dilated a pupil: pupil size only moved as a by-product of a blink, so
# the one piece of eye hardware that carries "interest / realisation" was dead. Krinsky
# (Animation Mentor): pupil changes belong WITH a blink or a dart — layering brow, lid and
# pupil is what reads as flesh instead of a mask sliding. Kelly: the state change is read
# AFTER the blink, so a dilation that collides with a blink is nudged to the open frames.
# The word is the loudest one in the middle of the clip unless DILATE_WORD names it; a
# per-frame array, so the renderer applies it as a scale and nothing else.
dilate = [0.0] * N
_dw = os.environ.get("DILATE_WORD", "").strip().lower().strip(".,!?")
_pick = None
if _dw:
    for _q in _ws:
        if _q[0].lower().strip(".,!?") == _dw:
            _pick = _q
            break
if _pick is None:
    _best = -1.0
    for _q in _ws:
        if not (0.30 * DUR <= _q[1] <= 0.85 * DUR):
            continue
        _a, _b = int(round(_q[1] * FPS)), int(round(_q[2] * FPS))
        _pk = max(mouth[_a:_b + 1] or [0.0])
        if _pk > _best:
            _best, _pick = _pk, _q
if _pick is not None and float(os.environ.get("DILATE", "1") or 1) > 0:
    _f0 = int(round(_pick[1] * FPS))
    for _p in blinks:                             # never under a closed lid
        if abs(_f0 - _p) <= 6:
            _f0 = _p + 5
    _f1 = _f0 + int(round(1.10 * FPS))
    for _j in range(N):
        if _f0 <= _j < _f1:
            dilate[_j] = min(1.0, (_j - _f0 + 1) / 2.0)      # 2 frames up, then held
        elif _f1 <= _j < _f1 + 8:
            dilate[_j] = max(0.0, 1.0 - (_j - _f1 + 1) / 8.0)  # 8 frames back down
    print("DILATE %r at %.2fs -> frames %d..%d (pupils x%.2f)"
          % (_pick[0], _pick[1], _f0, _f1 + 8,
             1 + float(os.environ.get("DIL_AMT", "0.42"))), flush=True)

# ---------- asymmetric brow: voluntary doubt (AnimSchool / Justin Weg, 2026-12-02) ----------
# "A character questioning something will raise both brows evenly, while a character
# expressing doubt or confusion might raise one brow more than the other." Involuntary
# reactions stay symmetrical; voluntary ones break symmetry. One bar rises 8.5 px and pulls
# outward 2 px for ~1.2 s, the other holds -- a translation, never a rotation (the
# diagonal-brow rejection stands). ASYM_WORD names the word the doubt lands on.
brow_asym = []
_aw = os.environ.get("ASYM_WORD", "").strip().lower().strip(".,!?'\"")
_pick_a = None
if _aw:
    for _q in _ws:
        if _q[0].lower().strip(".,!?'\"") == _aw:
            _pick_a = _q
            break
if _pick_a is None:
    # Fallback: the word that opens the longest mid-clip pause -- the beat where a character
    # takes a line in and has not answered it yet (Paez's pause, reused as a doubt beat).
    _bestg = 0.0
    for _k in range(1, len(_ws)):
        _gap = _ws[_k][1] - _ws[_k - 1][2]
        if not (0.22 * DUR <= _ws[_k][1] <= 0.70 * DUR):
            continue
        if _gap > _bestg + 0.02:
            _bestg, _pick_a = _gap, _ws[_k]
if _pick_a is not None and float(os.environ.get("ASYM", "1") or 1) > 0:
    _fa = int(round(_pick_a[1] * FPS))
    if _still[1] > _still[0] and _still[0] - 10 <= _fa < _still[1] + 4:
        _fa = _still[1] + 4                    # the freeze owns its frames
    _fb = min(N - 4, _fa + 2 + int(round(1.15 * FPS)) + 6)
    # One action at a time: the authors' gaze dart owns the pupils, so a brow that rose
    # through it would be two competing face actions (and, measured on the first session
    # build, the dart's snap-back landed on the brow's ramp). Clamp the hold to stop one
    # frame before the next dart rather than cancelling either beat.
    _gz = [j for j in range(_fa, _fb) if abs(gaze[j]) > 0.01]
    if _gz:
        _fb = max(_fa + 10, min(_fb, _gz[0] - 1))
        print("BROW ASYM clamped to frame %d by the gaze dart at %d" % (_fb, _gz[0]),
              flush=True)
    _aside = int(os.environ.get("ASYM_SIDE", "-1"))   # -1 = screen-left brow, +1 right
    brow_asym = [[_fa, _fb, _aside]]
    print("BROW ASYM %r at %.2fs -> frames %d..%d side %+d"
          % (_pick_a[0], _pick_a[1], _fa, _fb, _aside), flush=True)

def caption_at(t):
    gi = 0
    for k, g in enumerate(groups):
        if g[0][1] <= t + 0.05:
            gi = k
        else:
            break
    g = groups[gi]
    active = None
    for w in g:
        if w[1] - 0.03 <= t <= w[2] + 0.05:
            active = w[0]
            break
    return g, active

# ---------- rotation knobs ----------
srot = int(os.environ.get("SPEAKER_ROT", "0"))
brot = int(os.environ.get("BG_ROT", "0"))
hue = float(os.environ.get("HUE_SHIFT", "0"))

def shift(rgb, deg):
    if not deg:
        return list(rgb)
    h, l, s = colorsys.rgb_to_hls(*rgb)
    h = (h + deg / 360.0) % 1.0
    return list(colorsys.hls_to_rgb(h, l, s))

CAST = [
    dict(head=[0.36, 0.72, 0.40], body=[0.20, 0.45, 0.30], accent=[0.95, 0.78, 0.16],
         face=[0.90, 0.76, 0.56], lip=[0.30, 0.06, 0.08], feature="antenna"),
    dict(head=[0.32, 0.62, 0.90], body=[0.18, 0.36, 0.62], accent=[0.96, 0.42, 0.32],
         face=[0.94, 0.80, 0.62], lip=[0.32, 0.07, 0.10], feature="cap"),
    dict(head=[0.92, 0.52, 0.72], body=[0.68, 0.30, 0.52], accent=[0.98, 0.86, 0.30],
         face=[0.96, 0.82, 0.66], lip=[0.36, 0.08, 0.14], feature="ears"),
    dict(head=[0.96, 0.76, 0.28], body=[0.70, 0.48, 0.16], accent=[0.30, 0.82, 0.86],
         face=[0.92, 0.78, 0.58], lip=[0.34, 0.07, 0.09], feature="fin"),
    dict(head=[0.62, 0.46, 0.88], body=[0.38, 0.26, 0.60], accent=[0.98, 0.84, 0.36],
         face=[0.94, 0.80, 0.64], lip=[0.32, 0.06, 0.12], feature="crown"),
]
ch = dict(CAST[srot % len(CAST)])
for k in ("head", "body", "accent", "face", "lip"):
    ch[k] = shift(ch[k], hue)

BGS = [
    ([0.10, 0.16, 0.28], [0.22, 0.30, 0.48]),
    ([0.16, 0.10, 0.26], [0.40, 0.20, 0.42]),
    ([0.06, 0.20, 0.20], [0.14, 0.40, 0.36]),
    ([0.22, 0.14, 0.08], [0.46, 0.28, 0.14]),
    ([0.10, 0.12, 0.24], [0.26, 0.22, 0.46]),
]
bg, bg2 = BGS[brot % len(BGS)]
bg = shift(bg, hue * 0.4); bg2 = shift(bg2, hue * 0.4)

# ---------- second framing: cut to a head-and-shoulders close-up ----------
# The rig's full-body framing has no room for a zoom (title rows 14-78, caption band
# from 715), so the second MAJOR pose is a CUT: the freeze plays wide, the button
# plays on the face. Cut on the take's anticipation so the dip/pop/settle read in the
# close-up. Guarded so each shot owns at least a third / 1.2 s of the clip.
_shot_cut = 0
if TAKE[1] > TAKE[0]:
    _shot_cut = int(TAKE[0])
elif _acc:
    # No authored freeze on this cut (the music bed keeps the band envelope loud
    # through every gap), so the close-up opens on the BUTTON LINE: the last word-gap
    # accent, i.e. the line that starts after the written pause and ends the picture.
    _shot_cut = int(_acc[-1])
elif _still[1] > _still[0]:
    _shot_cut = int(_still[1])
# Director override: anchor the cut where the MEANING flips, not only on the take.
# On THE SOLUTION the flip is the contradicting line ("and we don't have it") which
# starts a 4.16 s pause; cutting there puts the whole pause and the button in the
# close-up instead of 12.4 s of full-body wide before anything happens. Same guard.
_sca = os.environ.get("SHOT_CUT_AT")
if _sca:
    _shot_cut = int(round(float(_sca) * FPS))
    print("SHOT cut override SHOT_CUT_AT=%.2fs -> frame %d" % (float(_sca), _shot_cut),
          flush=True)
if _shot_cut < int(0.35 * N) or _shot_cut > N - int(1.2 * FPS):
    if _shot_cut:
        print("SHOT cut refused (%d frames): each shot needs >=35%% / 1.2 s" % _shot_cut,
              flush=True)
    _shot_cut = 0
else:
    print("SHOT cut at frame %d (%.2fs) -> close-up ortho %s"
          % (_shot_cut, _shot_cut / FPS, os.environ.get("SHOT_ORTHO_B", "3.60")),
          flush=True)

session = dict(w=W, h=H, fps=FPS, nframes=N, mouth=mouth, char=ch, bg=bg, bg2=bg2,
               still=_still, brow_pop=_drop, accents=_acc, take=TAKE, gaze=gaze,
               sway=sway, nod=nod, blinks=blinks, dilate=dilate, shot_cut=_shot_cut,
               brow_asym=brow_asym)
sd = os.path.join(ROOT, "cache", "session_%s.json" % BASE)
os.makedirs(os.path.dirname(sd), exist_ok=True)
json.dump(session, open(sd, "w"))

# ---------- render frames ----------
# SESSION_ONLY=1 dumps the session (full-length mouth track) and exits: used to
# verify the mouth against the envelope and to pick QC frames before rendering.
if os.environ.get("SESSION_ONLY"):
    print("SESSION_ONLY", sd, "frames", N, flush=True)
    raise SystemExit(0)

PREVIEW = int(os.environ.get("PREVIEW_FRAMES", "0") or 0)
if PREVIEW:
    N = min(N, PREVIEW)
    session["nframes"] = N
    session["mouth"] = mouth[:N]
    json.dump(session, open(sd, "w"))
fdir = os.path.join(ROOT, "cache", "frames_%s%s" % (BASE, "_preview" if PREVIEW else ""))
os.makedirs(fdir, exist_ok=True)
env = os.environ.copy()
env["BRAIN_ENV"] = sd
env["BRAIN_OUT"] = fdir
env["LD_LIBRARY_PATH"] = "/opt/data/shitpost-box/syslibs/usr/lib/x86_64-linux-gnu:" + env.get("LD_LIBRARY_PATH", "")
print("RENDER start N=%d fps=%d speaker=%d bg=%d hue=%d" % (N, FPS, srot, brot, hue), flush=True)
# CAPTIONS_ONLY=1 reuses the frames already on disk and re-runs only the overlay
# and the encode. Use it when the rig is right and only the captions are wrong —
# a 2000-frame Blender pass must never be repeated to fix a text card.
if int(os.environ.get("CAPTIONS_ONLY", "0")):
    have = len([f for f in os.listdir(fdir) if f.startswith("frame_") and f.endswith(".jpg")])
    if have < N:
        raise SystemExit("CAPTIONS_ONLY: only %d/%d frames in %s" % (have, N, fdir))
    print("CAPTIONS_ONLY: reusing", fdir, flush=True)
    r = None
else:
    r = subprocess.run([os.environ.get("BLENDER_BIN", "/opt/data/shitpost-box/blender/blender"),
                        "-b", "--python", RENDER], env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    tail = "\n".join(r.stdout.splitlines()[-25:])
    print(tail, flush=True)
    if "CLEAN_RENDER_OK" not in r.stdout and "CLEAN_RENDER_PARTIAL_OK" not in r.stdout:
        raise SystemExit("RENDER FAILED (no OK marker)\n" + tail)

# ---------- verify frames ----------
from PIL import Image, ImageDraw, ImageFont
missing = []
for i in range(N):
    p = os.path.join(fdir, "frame_%05d.jpg" % i)
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        missing.append(i); continue
    try:
        Image.open(p).verify()
    except Exception:
        missing.append(i)
if missing:
    raise SystemExit("FRAME VERIFY FAILED: %d bad frames, first=%s" % (len(missing), missing[:5]))
print("FRAMES OK", N, flush=True)
if PREVIEW:
    print("PREVIEW_OK", N, "frames in", fdir, flush=True)
    raise SystemExit(0)

# ---------- caption overlay ----------
capdir = os.path.join(ROOT, "cache", "caption_%s" % BASE)
os.makedirs(capdir, exist_ok=True)
font_cap = ImageFont.truetype(anton, 46)
font_hi = ImageFont.truetype(anton, 50)
font_sm = ImageFont.truetype(anton, 24)
font_title = ImageFont.truetype(serif, 56)

def title_font(text):
    f = 56
    # Auto-fit to the PLATE, not to the frame: the centred draw uses the advance width,
    # which runs a few px wider than getbbox()[2], so a 500 px budget produced a title
    # touching both edges on 'THE ELEVEN DOLLAR SOAP' (measured x 14..526 of 540).
    while f > 32:
        ff = ImageFont.truetype(serif, f)
        if ff.getbbox(text)[2] < W - 92:
            return ff
        f -= 2
    return ImageFont.truetype(serif, f)

tf = title_font(TITLE.upper())

def text_width(draw, text, font):
    b = draw.textbbox((0, 0), text, font=font)
    return b[2] - b[0]

def wrap_words(g, draw, font, maxw):
    lines = [[]]
    for w in g:
        cand = " ".join(lines[-1] + [w[0]])
        if lines[-1] and text_width(draw, cand, font) > maxw:
            lines.append([w[0]])
        else:
            lines[-1].append(w[0])
    # Widow fix: greedy fill leaves a one-word last line ("... when I have" / "it"),
    # which reads as bad wrapping at phone size. Pull one word back from the previous
    # line when the result still fits maxw -- this only rebalances, it never grows the
    # block or adds a line, so the 3-line band budget is untouched.
    if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-2]) > 2:
        moved = [[l for l in lines[-2][:-1]], [lines[-2][-1]] + lines[-1]]
        if text_width(draw, " ".join(moved[1]), font) <= maxw:
            lines[-2], lines[-1] = moved
    return lines

for i in range(N):
    p = os.path.join(fdir, "frame_%05d.jpg" % i)
    im = Image.open(p).convert("RGB")
    d = ImageDraw.Draw(im)
    t = i / FPS
    # title
    d.rounded_rectangle((16, 14, W - 16, 78), radius=8, fill=(8, 8, 14))
    d.text((W // 2, 46), TITLE.upper(), font=tf, fill=(248, 244, 232), anchor="mm")
    # caption band
    g, active = caption_at(t)
    band_y = int(H * 0.745)
    d.rectangle((0, band_y, W, H), fill=(8, 8, 14))
    d.rectangle((0, band_y, W, band_y + 4), fill=(236, 190, 60))
    draw = ImageDraw.Draw(im)
    lines = wrap_words(g, draw, font_cap, W - 48)
    li = len(lines) - 1
    y = band_y + 26
    # simple active-word tracking across lines
    flat = [w for ln in lines for w in ln]
    wi = 0
    for ln in lines:
        txt = " ".join(ln)
        total = text_width(draw, txt, font_cap)
        x = (W - total) // 2
        for wd in ln:
            is_active = (wd == active and wi == next((k for k, w in enumerate(flat) if w == active), -1))
            fnt = font_hi if is_active else font_cap
            col = (250, 214, 72) if is_active else (244, 244, 240)
            draw.text((x, y), wd, font=fnt, fill=col)
            x += text_width(draw, wd, fnt) + text_width(draw, " ", fnt)
            wi += 1
        y += 52
    if FOOTER:
        d.text((W // 2, H - 46), "by @waefrebeorn", font=font_sm, fill=(196, 196, 206), anchor="mm")
        d.text((W // 2, H - 20), FOOTER, font=font_sm, fill=(150, 150, 162), anchor="mm")
    else:
        d.text((W // 2, H - 30), "by @waefrebeorn", font=font_sm, fill=(196, 196, 206), anchor="mm")
    im.save(os.path.join(capdir, "frame_%05d.jpg" % i), quality=92)

# ---------- assemble ----------
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                "-i", os.path.join(capdir, "frame_%05d.jpg"),
                "-i", AUDIO, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
print("OK", OUT, "dur", probe_dur(OUT), "audio", DUR, flush=True)
