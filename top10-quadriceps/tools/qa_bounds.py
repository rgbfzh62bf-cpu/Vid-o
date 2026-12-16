# Vérifie chaque borne de plan.json : transcription locale (whisper medium) autour de chaque plan -> mot coupé à l'entrée / la sortie ?
import json, subprocess, numpy as np, os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = B + 'raw/'
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); P = json.load(open(B + 'plan.json')); out = {}
only = sys.argv[1:]
for s in P:
    if only and s['id'] not in only: continue
    a0 = s['src_in'] - 1.5; d = s['src_out'] - s['src_in'] + 3
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a0:.2f}', '-t', f'{d:.2f}', '-i', R + s['src'], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    seg, _ = m.transcribe(a, language='fr', word_timestamps=True)
    W = [(w.word.strip(), round(w.start + a0, 2), round(w.end + a0, 2)) for x in seg for w in x.words]
    out[s['id']] = W
    cut_in = [w for w in W if w[1] < s['src_in'] - 0.02 and w[2] > s['src_in'] + 0.03]
    cut_out = [w for w in W if w[1] < s['src_out'] - 0.03 and w[2] > s['src_out'] + 0.02]
    inside = ' '.join(w[0] for w in W if (w[1] + w[2]) / 2 >= s['src_in'] and (w[1] + w[2]) / 2 < s['src_out'])
    flag = ('  !! ENTRÉE ' + str(cut_in) if cut_in else '') + ('  !! SORTIE ' + str(cut_out) if cut_out else '')
    print(f"{s['id']:8s} {s['src_in']:.2f}-{s['src_out']:.2f} | {inside}{flag}", flush=True)
json.dump(out, open(R + 'bounds.json', 'w'), ensure_ascii=False)
