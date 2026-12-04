# Resserre la voix brute : retire les prises ratées (CUTS) et ramène chaque blanc à GAP s.
#   python3 tools/tighten.py raw/voix_brute.m4a raw/brute_words_m.json raw/voix_montee.wav  (mots whisper medium)
import sys, json, subprocess, numpy as np
src, words_f, out = sys.argv[1:4]
CUTS = [(44.70, 48.45),   # « Tu en as fait 3, » (prise ratée, on garde « tu en fais 3 »)
        (34.15, 36.05)]   # lapsus « contre vingt » (on garde « contre cinq virgule cinq », qui démarre ~36.25)
SIL = 0.14                # tout blanc plus long est raccourci : 0.26 s fin de phrase, 0.16 s virgule, 0.08 s sinon
sr = 48000
DENOISE = "highpass=f=80,afftdn=nr=18:nf=-40:tn=1"   # réduit le souffle / bruit de fond
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(sr), "-af", DENOISE, "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
hop = int(0.01 * sr)
e = np.array([np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(0, len(a) - hop, hop)])
thr = max(0.006, np.percentile(e, 20) * 3.5)
speech = np.convolve(e > thr, np.ones(5), "same") > 0          # parole (10 ms), lissée
speech[3605:3630] = True   # attaque douce de « contre »
for c0, c1 in CUTS: speech[int(c0 * 100):int(c1 * 100)] = False
# segments de parole avec marges ; blancs > SIL raccourcis à GAP
idx = np.flatnonzero(np.diff(np.r_[0, speech.astype(int), 0]))
segs = [(s / 100, t / 100) for s, t in zip(idx[::2], idx[1::2])]
m = []
for s, t in segs:
    s, t = max(0, s - 0.13), t + 0.08
    if any(c0 - 0.05 <= s < c1 for c0, c1 in CUTS): s = max(s, next(c1 for c0, c1 in CUTS if c0 - 0.05 <= s < c1))
    if m and s - m[-1][1] < SIL: m[-1] = (m[-1][0], max(m[-1][1], t))
    else: m.append((s, t))
W = json.load(open(words_f))
def gap_after(t):
    w = min(W, key=lambda w: abs(w["e"] - t + 0.08))
    x = w["w"].strip()
    return 0.26 if x[-1:] in ".?!" else 0.16 if x[-1:] in ",;:" else 0.08
fade = int(0.03 * sr); parts = []
# fond sonore : le passage le plus calme de 0.5 s (hors coupes), bouclé pour remplir les pauses
q = [(np.sqrt((a[i:i + sr // 2] ** 2).mean()), i) for i in range(0, len(a) - sr // 2, sr // 10)]
tone = a[min(q)[1]:min(q)[1] + sr // 2]
def room(n):
    r = np.resize(tone, n).copy(); return r
for k, (s, t) in enumerate(m):
    seg = a[int(s * sr):int(t * sr)].copy()
    if k:   # fondu enchaîné fond -> parole (pas de trou)
        g = room(int(gap_after(m[k - 1][1]) * sr) + fade); g[-fade:] *= np.linspace(1, 0, fade); seg[:fade] = seg[:fade] * np.linspace(0, 1, fade) + g[-fade:]
        parts.append(g[:-fade])
    seg[-fade:] = seg[-fade:] * np.linspace(1, 0, fade) + np.resize(tone, fade) * np.linspace(0, 1, fade)
    parts.append(seg)
y = np.concatenate([room(int(0.1 * sr))] + parts)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", out], input=y.tobytes(), check=True)
json.dump(m, open(out + ".keep.json", "w"))
print("morceaux", len(m), "durée", round(len(y) / sr, 2), "seuil", round(float(thr), 4))
