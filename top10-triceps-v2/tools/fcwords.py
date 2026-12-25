# mots de la face cam finale -> raw/fcwords.json [[mot, début, fin], ...] : chaque plan transcrit seul (horodatage fiable), temps / SPEED
import json, subprocess, numpy as np, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = B + 'raw/'; SPEED = 1.15
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); P = json.load(open(B + 'plan.json')); out = []
import math
T = 0
for s in P:
    d = math.ceil((s['src_out'] - s['src_in']) * 30 - 1e-6) / 30
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{s['src_in']:.3f}", '-t', f"{d:.3f}", '-i', R + s['src'], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    a = np.concatenate([np.zeros(8000, np.float32), a, np.zeros(8000, np.float32)])
    seg, _ = m.transcribe(a, language='fr', word_timestamps=True, condition_on_previous_text=False)
    for x in seg:
        for w in x.words:
            st = max(0, w.start - .5); en = min(d, w.end - .5)
            out.append([w.word.strip(), round((T + st) / SPEED, 3), round((T + en) / SPEED, 3), s['id']])
    T += d
json.dump(out, open(R + 'fcwords.json', 'w'), ensure_ascii=False)
print(len(out), 'mots', round(T / SPEED, 2), 's')
