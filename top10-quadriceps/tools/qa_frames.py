# Contrôle des saccades : images figées (doublons) et sauts brusques dans une vidéo rendue. Usage : qa_frames.py video.mp4 [plan.json SPEED]
import subprocess, sys, numpy as np, json
v = sys.argv[1]; W, H = 108, 192
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
cuts = []
if len(sys.argv) > 2:
    sp = float(sys.argv[3]) if len(sys.argv) > 3 else 1
    import math; T = 0; cuts = []
    for q in json.load(open(sys.argv[2])):
        cuts.append(T / sp); T += math.ceil((q['src_out'] - q['src_in']) * 30 - 1e-6) / 30   # = durée réelle des segments
    cuts = cuts[1:]
med = np.median(d)
frozen = [i for i in range(1, len(d)) if d[i] < 0.05 and d[i - 1] >= 0.05]
jumps = [i for i in range(len(d)) if d[i] > max(8, 6 * med) and not any(abs((i + 1) / 30 - c) < 0.07 for c in cuts)]
print('images', len(f), '| diff médiane %.2f' % med)
print('figées (début de série):', len(frozen), [round(i / 30, 2) for i in frozen][:40])
print('sauts hors raccords:', len(jumps), [(round((i + 1) / 30, 2), round(d[i], 1)) for i in jumps][:40])
