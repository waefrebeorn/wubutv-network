#!/usr/bin/env python3
"""Build a spliced monologue track (body + written silence + button) and its
word timings, so the pause before the button is real audio, not a comma.

Usage: build_audio.py SPEC.json OUT.wav OUT_words.json
SPEC.json: {"voice": "...", "rate": "-6%", "pitch": "-1Hz",
            "lead_in": 0.55, "parts": [{"text": "...", "after": 0.5}, ...]}
`after` is the silence spliced AFTER that part (seconds).
"""
import sys, json, os, subprocess

SPEC = json.load(open(sys.argv[1]))
OUT, WJ = sys.argv[2], sys.argv[3]
WORK = os.path.dirname(os.path.abspath(OUT))
os.makedirs(WORK, exist_ok=True)

segs = []
for i, part in enumerate(SPEC["parts"]):
    mp3 = OUT + ".p%d.mp3" % i
    wav = OUT + ".p%d.wav" % i
    if not os.path.exists(wav):
        code = (
            "import asyncio, edge_tts\n"
            "async def go():\n"
            "    c = edge_tts.Communicate(%r, %r, rate=%r, pitch=%r)\n"
            "    await c.save(%r)\n"
            "asyncio.run(go())\n" % (part["text"],
                                     part.get("voice", SPEC["voice"]),
                                     part.get("rate", SPEC.get("rate", "+0%")),
                                     part.get("pitch", SPEC.get("pitch", "+0Hz")), mp3))
        subprocess.run([sys.executable, "-c", code], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ar", "44100",
                        "-ac", "1", wav], check=True)
    segs.append((wav, part.get("after", 0.0)))

lead = SPEC.get("lead_in", 0.55)
tail = SPEC.get("tail", 0.35)
pieces, t = [], lead
sil = os.path.join(WORK, "_sil.wav")
if not os.path.exists(sil):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=44100:cl=mono", "-t", "2.0", sil], check=True)
cmd = ["ffmpeg", "-y", "-v", "error", "-i", sil]
order = [("sil", lead)]
k = 1
for wav, after in segs:
    cmd += ["-i", wav]
    order.append((k, None))
    if after:
        cmd += ["-i", sil]
        order.append((k + 1, after))
        k += 2
    else:
        k += 1
if tail:
    cmd += ["-i", sil]
    order.append((k, tail))
    k += 1

n = k
chain = []
for i, (_idx, sec) in enumerate(order):
    if sec is None:
        chain.append("[%d:a]anull[a%d]" % (i, i))
    else:
        chain.append("[%d:a]atrim=0:%.3f,asetpts=N/SR/TB[a%d]" % (i, sec, i))
stream = "".join("[a%d]" % i for i in range(n))
filt = ";".join(chain) + ";" + stream + "concat=n=%d:v=0:a=1[out]" % n

cmd += ["-filter_complex", filt, "-map", "[out]", "-ar", "44100", "-ac", "1", OUT]
subprocess.run(cmd, check=True)

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                     "format=duration", "-of", "default=nw=1:nk=1",
                                     OUT]).decode().strip())
print("DUR %.2f" % dur)

full_text = " ".join(p["text"] for p in SPEC["parts"])
if not os.path.exists(WJ):
    code = (
        "import json\n"
        "from faster_whisper import WhisperModel\n"
        "m = WhisperModel('mobiuslabsgmbh/faster-whisper-large-v3-turbo', device='cpu',\n"
        "                 compute_type='int8',\n"
        "                 download_root='/opt/data/shitpost-box/pylibs/faster_whisper_models')\n"
        "segs, _ = m.transcribe(%r, word_timestamps=True, beam_size=1, vad_filter=False)\n"
        "out = []\n"
        "for s in segs:\n"
        "    for w in (s.words or []):\n"
        "        out.append([w.word.strip(), float(w.start), float(w.end)])\n"
        "json.dump(out, open(%r, 'w'))\n" % (OUT, WJ))
    subprocess.run([sys.executable, "-c", code], check=True)

words = [w for w in json.load(open(WJ)) if w[0].strip()]

# Whisper with vad_filter=False hallucinates words on the trailing silence: measured
# on THE FREE ALARM, "I'll sack too." at 30.72-30.76 — three zero-length "words" on
# 1.3 s of dead air after the last line. A zero-duration token is an artifact, not
# speech, and it anchors the button search and the tail trim on nothing. Drop them
# BEFORE the onset shift so every downstream timing is honest, and rewrite the store
# so a re-run of this script does not resurrect them from the JSON.
_art = [w for w in words if w[2] - w[1] < 0.03]
if _art:
    words = [w for w in words if w[2] - w[1] >= 0.03]
    json.dump(words, open(WJ, "w"))
    print("ASR art %d zero-length word(s) dropped: %s"
          % (len(_art), [w[0] for w in _art]))

# --- alignment correction -------------------------------------------------
# Whisper with vad_filter=False stamps the first word at ~0.0 even when the
# track opens with silence (edge-tts pads ~0.7 s), so every word lands early and
# the caption highlight runs ahead of the voice. Measure the true onset and shift.
def onset_seconds(path):
    import array, math
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "1",
                                   "-ar", "16000", "-f", "s16le", "-"])
    a = array.array("h"); a.frombytes(raw)
    sr = 16000
    for ms in range(0, 3000, 20):
        s, e = int(ms / 1000 * sr), int((ms / 1000 + 0.02) * sr)
        seg = a[s:e]
        if seg and math.sqrt(sum((v / 32768.0) ** 2 for v in seg) / len(seg)) > 0.01:
            return ms / 1000.0
    return 0.0

onset = onset_seconds(OUT)
off = onset - words[0][1]
if abs(off) > 0.08:
    for w in words:
        w[1] = round(w[1] + off, 3)
        w[2] = round(w[2] + off, 3)
    json.dump(words, open(WJ, "w"))
    print("SHIFT words by %+.2fs (onset %.2f)" % (off, onset))

# Second artifact class, found on the same track: Whisper also reads a SHORT word
# out of the constructed tail silence ("feel", 0.22 s, starting past the end of the
# file). The last `tail` seconds are silence BY CONSTRUCTION (build_audio spliced
# them), so any word that BEGINS inside that window is not speech. Drop before the
# tail trim, or the trim keyed on it leaves the dead air in.
_endart = [w for w in words if w[1] > dur - max(0.45, tail + 0.05)]
if _endart:
    words = [w for w in words if not (w[1] > dur - max(0.45, tail + 0.05))]
    json.dump(words, open(WJ, "w"))
    print("ASR art %d word(s) inside the tail silence dropped: %s"
          % (len(_endart), [(w[0], w[1]) for w in _endart]))

# --- clamp every word to the MEASURED speech ------------------------------
# Whisper stretches a word into the silence that follows it, and a caption track that is
# late is worse than a mouth that is: measured on THE FREE ALARM, "considering" was
# stamped 13.38-13.86 and "it." 13.86-14.18 while the waveform is DIGITAL silence from
# 13.50 — the caption highlighted two words over no voice and the jaw sat shut under the
# highlight (the mouth is driven by the envelope, so the picture was right and the words
# were wrong). Clamp each word to the last 20 ms frame that is actually loud inside its
# own span, with a 0.10 s floor so a caption cannot flash. Audio is the source of truth;
# word times only place captions.
import array as _array
import math as _math

_raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", OUT, "-ac", "1",
                                "-ar", "16000", "-f", "s16le", "-"])
_a = _array.array("h")
_a.frombytes(_raw)
_F = 320                                   # 20 ms at 16 kHz
_loud = []
for _k in range(len(_a) // _F):
    _seg = _a[_k * _F:(_k + 1) * _F]
    _loud.append(_math.sqrt(sum((v / 32768.0) ** 2 for v in _seg) / float(_F)) > 0.008)
print("WORD ALIGN loud %.2fs of %.2fs" % (sum(_loud) * 0.02, len(_loud) * 0.02))


def _first_loud(t0, t1):
    for k in range(max(0, int(t0 / 0.02)), min(int(t1 / 0.02) + 1, len(_loud))):
        if _loud[k]:
            return k * 0.02
    return None


def _last_loud(t0, t1):
    for k in range(min(int(t1 / 0.02), len(_loud) - 1), max(0, int(t0 / 0.02)) - 1, -1):
        if _loud[k]:
            return (k + 1) * 0.02
    return None


def _silent_frac(words):
    tot = sil = 0
    for w in words:
        for k in range(max(0, int(w[1] / 0.02)), min(int(w[2] / 0.02) + 1, len(_loud))):
            tot += 1
            sil += 0 if _loud[k] else 1
    return (sil / float(max(1, tot)))


print("CAPTION over silence BEFORE %.0f%%" % (100 * _silent_frac(words)))

# PART ANCHORS: each part was synthesised separately and spliced at a known time, so the
# words of part i must live inside part i's own window. That is exact by construction and
# it is what stops Whisper drifting across a spliced silence.
_pw = []
_t = lead
for _wav, _after in segs:
    _dw = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                         "format=duration", "-of",
                                         "default=nw=1:nk=1", _wav]).decode().strip())
    _pw.append((_t, _t + _dw))
    _t += _dw + _after
_toks_by_part = [len(p["text"].split()) for p in SPEC["parts"]]
# Group by PART WINDOW, never by token count. The old version ran only when
# sum(script tokens) == len(ASR words) and otherwise skipped ALL anchoring SILENTLY --
# measured on THE COZY LOFT: Whisper heard "$900." for "nine hundred dollars" (54 vs 56),
# so no part was rescaled and "used to it." stayed stamped 15.40-16.00 while its part's
# loud span ends at 15.35. Result: 46 % of active-word frames highlighted over silence.
# Each part's window is exact (we spliced it), so nearest-window grouping cannot drift.
_groups = [[] for _ in _pw]
for _w in words:
    _bi, _bd = 0, 1e9
    for _pi, (_a0, _b0) in enumerate(_pw):
        _d = 0.0 if _a0 <= _w[1] <= _b0 else min(abs(_w[1] - _a0), abs(_w[1] - _b0))
        if _d < _bd:
            _bd, _bi = _d, _pi
    _groups[_bi].append(_w)
print("PART ANCHORS words/part %s (script tokens %s)"
      % ([len(g) for g in _groups], _toks_by_part))
_moved = 0
for _pi, _grp in enumerate(_groups):
    _n = len(_grp)
    _a0, _b0 = _pw[_pi]
    _ls = _first_loud(_a0, _b0)
    _le = _last_loud(_a0, _b0)
    if not _grp or _ls is None or _le is None or _le - _ls < 0.2:
        continue
    _s0, _e0 = _grp[0][1], _grp[-1][2]
    if _e0 - _s0 < 0.15:
        # ASR collapsed the phrase: lay it evenly across the part's real speech
        _span = (_le - _ls) / float(_n)
        for _k, _w in enumerate(_grp):
            _w[1] = round(_ls + _k * _span, 3)
            _w[2] = round(_ls + (_k + 1) * _span, 3)
        _moved += _n
        continue
    _sc = (_le - _ls) / (_e0 - _s0)
    if abs(_sc - 1.0) > 0.02:
        for _w in _grp:
            _w[1] = round(_ls + (_w[1] - _s0) * _sc, 3)
            _w[2] = round(_ls + (_w[2] - _s0) * _sc, 3)
        _moved += _n
print("PART ANCHORS rescale %d words across %d parts" % (_moved, len(_pw)))

# Per-word polish: no word may keep a tail that sits after the voice has stopped.
_cl = 0
_worst = 0.0
for _k, _w in enumerate(words):
    _e = _last_loud(_w[1], _w[2])
    if _e is not None and _e < _w[2] - 0.04:
        _worst = max(_worst, _w[2] - _e)
        _w[2] = round(max(_w[1] + 0.10, _e + 0.02), 3)
        _cl += 1
    if _k + 1 < len(words):
        _w[2] = round(min(_w[2], words[_k + 1][1]), 3)
        _w[2] = max(_w[2], _w[1] + 0.08)
json.dump(words, open(WJ, "w"))
print("WORD CLAMP %d tails shortened (worst %.2fs); over silence AFTER %.0f%%"
      % (_cl, _worst, 100 * _silent_frac(words)))

# cut the tail on the button: no lingering dead air after the last word
want = words[-1][2] + 0.45
if dur > want + 0.10:
    tmp = OUT + ".trim.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT, "-t", "%.2f" % want,
                    tmp], check=True)
    os.replace(tmp, OUT)
    dur = want
    print("TAIL trimmed to %.2f (button end %.2f)" % (dur, words[-1][2]))

toks = full_text.split()
if len(words) == len(toks):
    for i in range(len(words)):
        words[i][0] = toks[i]
    json.dump(words, open(WJ, "w"))
    print("SPELLING restored (%d tokens)" % len(toks))
else:
    print("SPELLING not restored: asr %d vs script %d" % (len(words), len(toks)))
print("WORDS", len(words), words[0], words[-1])
