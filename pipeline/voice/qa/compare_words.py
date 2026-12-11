"""Intelligibility + timing check: compare a voice's faster-whisper words (voice/qa/asr.py output) with the
caption words of the video. Prints how many caption words were heard, the timing offset and every difference.
Usage: python voice/qa/compare_words.py web/short02_words.js /tmp/asr.json
Pass bar (Short #2 final): all words matched except number/compound splits (11:59, streetlight), median offset < 0.06 s.
"""
import json, re, difflib, sys
import numpy as np
s = open(sys.argv[1]).read(); s = s[s.index('['):s.rindex(']') + 1].replace('null', 'None'); OW = eval(s)
A = json.load(open(sys.argv[2]))
n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
a = [n(w[0]) for w in A]; o = [n(w[1]) for w in OW]
sm = difflib.SequenceMatcher(None, o, a, autojunk=False)
d = np.array([A[b.b + k][1] - OW[b.a + k][0] for b in sm.get_matching_blocks() for k in range(b.size)])
print('matched', len(d), 'of', len(OW), '| offset median %.3f p90 |%.3f| max %.3f' % (np.median(d), np.percentile(abs(d), 90), abs(d).max()))
print('ASR differences:', [(o[i1:i2], a[j1:j2], round(OW[i1][0], 1) if i1 < len(OW) else None)
                           for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal'])
