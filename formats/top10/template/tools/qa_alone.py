# Transcrit chaque plan SEUL (exactement les bornes de plan.json, sans contexte) = ce que le spectateur entend. Option : ids à tester.
import json, subprocess, numpy as np, os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = B + 'raw/'
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); P = json.load(open(B + 'plan.json'))
for s in P:
    if sys.argv[1:] and s['id'] not in sys.argv[1:]: continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{s['src_in']:.3f}", '-t', f"{s['src_out'] - s['src_in']:.3f}", '-i', R + s['src'], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    a = np.concatenate([np.zeros(8000, np.float32), a, np.zeros(8000, np.float32)])   # 0,5 s de silence autour
    seg, _ = m.transcribe(a, language='fr', word_timestamps=True, condition_on_previous_text=False)
    W = [(w.word.strip(), round(w.start - .5, 2), round(w.end - .5, 2), round(w.probability, 2)) for x in seg for w in x.words]
    print(f"{s['id']:8s} | " + ' '.join(f"{w[0]}" + (f"(p{w[3]})" if w[3] < 0.6 else '') for w in W), flush=True)
