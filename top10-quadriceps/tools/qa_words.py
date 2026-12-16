# whisper (medium) sur assets/facecam.mp4 -> raw/fcwords.json + comparaison mot à mot avec le rush (mots manquants / coupés).
import json, subprocess, numpy as np, difflib, re, os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = B + 'raw/'
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', B + 'assets/facecam.mp4', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
m = WhisperModel('medium', compute_type='int8')
seg, _ = m.transcribe(a, language='fr', word_timestamps=True, vad_filter=False)
W = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in seg for w in s.words]
json.dump(W, open(R + 'fcwords.json', 'w'), ensure_ascii=False)
n = lambda x: re.sub(r"[^\wà-ÿ]", '', x.lower())
P = json.load(open(B + 'plan.json')); rw = json.load(open(R + 'rushwords.json'))
exp = [n(x[0]) for s in P for x in rw if s['src_in'] <= (x[1] + x[2]) / 2 < s['src_out']]
got = [n(x[0]) for x in W]
exp = [x for x in exp if x]; got = [x for x in got if x]
print('mots attendus', len(exp), '| entendus', len(got))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, exp, got, autojunk=False).get_opcodes():
    if op != 'equal':
        t = W[min(j1, len(W) - 1)][1] if W else 0
        print(f'{op:8s} @{t:6.2f}s  rush: {" ".join(exp[i1:i2])!r:40s} montage: {" ".join(got[j1:j2])!r}')
