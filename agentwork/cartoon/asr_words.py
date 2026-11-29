#!/usr/bin/env python3
"""Transcribe a wav with faster-whisper word timestamps -> plain list json.

Usage: asr_words.py AUDIO.wav OUT.json [model]
Prints words as "start end word" so a slice can be picked by reading them.
"""
import json, sys
from faster_whisper import WhisperModel

AUD, OUT = sys.argv[1], sys.argv[2]
MODEL = sys.argv[3] if len(sys.argv) > 3 else "large-v3-turbo"

m = WhisperModel(MODEL, device="cpu", compute_type="int8")
segs, info = m.transcribe(AUD, word_timestamps=True, vad_filter=False, language="en")
words = []
for s in segs:
    for w in (s.words or []):
        t = w.word.strip()
        if t:
            words.append([t, round(w.start, 2), round(w.end, 2)])
json.dump(words, open(OUT, "w"), indent=1)
print("ASR_OK %d words -> %s" % (len(words), OUT))
for t, a, b in words:
    print("%7.2f %7.2f  %s" % (a, b, t))
