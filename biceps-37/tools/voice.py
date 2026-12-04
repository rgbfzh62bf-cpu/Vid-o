# Recale le montage sur la voix de l'utilisateur.
#   python3 tools/voice.py <voix.(m4a|wav|mp3|mov)>
# -> assets/voice.m4a (-14 LUFS), build/voice_words.json, build/warp.json, assets/base_voice.mp4
# puis : python3 tools/build.py voice
import sys, json, subprocess, difflib, os, wave
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC0, REC_END, LAST_REF = -0.1333, 77.73, 76.54
src = sys.argv[1]
B = f"{ROOT}/build"
run = lambda *a: subprocess.run(a, check=True)
# 1. voix nettoyée : début de parole à 0.12 s, loudness -14 LUFS
run("ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "48000",
    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
    f"{B}/voice.wav")
run("ffmpeg", "-v", "error", "-y", "-i", f"{B}/voice.wav", "-c:a", "aac", "-b:a", "192k", f"{ROOT}/assets/voice.m4a")
run("ffmpeg", "-v", "error", "-y", "-i", f"{B}/voice.wav", "-ac", "1", "-ar", "16000", f"{B}/voice16.wav")
# 2. mots (whisper)
from faster_whisper import WhisperModel
wf = wave.open(f"{B}/voice16.wav"); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
import os.path
if os.environ.get("REUSE") and os.path.exists(f"{B}/voice_words.json"): VW = json.load(open(f"{B}/voice_words.json"))
else:
  segs, _ = WhisperModel("medium", compute_type="int8").transcribe(a, language="fr", word_timestamps=True,
    condition_on_previous_text=False, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=200))
  VW = [dict(w=w.word, s=w.start, e=w.end) for s in segs for w in s.words]
json.dump(VW, open(f"{B}/voice_words.json", "w"), ensure_ascii=False)
# 3. ancres : débuts de phrase de la voix d'origine <-> même mot dans ta voix
from build_norm import norm_tokens
RW = json.load(open(f"{ROOT}/../ref_dl/f/words.json"))
def sub(W):
    a, idx = [], []
    for j, x in enumerate(W):
        for t in norm_tokens(x["w"]): a.append(t); idx.append(j)
    return a, idx
ra, ri = sub(RW); va, vi = sub(VW)
pairs = {}
for b in difflib.SequenceMatcher(a=ra, b=va, autojunk=False).get_matching_blocks():
    for k in range(b.size): pairs.setdefault(ri[b.a + k], vi[b.b + k])
anch = []
for j, x in enumerate(RW):
    starts_phrase = j == 0 or x["s"] - RW[j - 1]["e"] > 0.22
    if starts_phrase and j in pairs:
        r, f = x["s"], VW[pairs[j]]["s"]
        if not anch or (r - anch[-1][0] > 0.9 and f - anch[-1][1] > 0.5): anch.append([r, f])
end_v = VW[-1]["e"]
anch.append([REC_END, end_v + (REC_END - LAST_REF)])
# extrapole l'ancre de départ (REC0) depuis la 1re
anch.insert(0, [REC0, 0.0])          # 1er frame du réel = début de la voix
anch = [a for k, a in enumerate(anch) if k == 0 or a[0] > anch[k - 1][0] + 0.3]
# fin : vitesse <= 1.12 (le CTA ne doit pas paraître accéléré)
r_p, f_p = anch[-2]; anch[-1][1] = max(anch[-1][1], f_p + (REC_END - r_p) / 1.12)
# lissage : retire l'ancre intérieure qui crée la vitesse la plus extrême tant qu'une vitesse sort de [0.82, 1.22]
spd = lambda a, b: (b[0] - a[0]) / (b[1] - a[1])
while True:
    sp = [spd(a, b) for a, b in zip(anch, anch[1:])]
    bad = [k for k, v in enumerate(sp) if not 0.82 <= v <= 1.22]
    if not bad or len(anch) <= 2: break
    k = max(bad, key=lambda k: abs(np.log(sp[k])))
    cand = [j for j in (k, k + 1) if 0 < j < len(anch) - 1]
    if not cand: break
    j = min(cand, key=lambda j: max(abs(np.log(x)) for x in [spd(a, b) for a, b in zip(anch[:j] + anch[j + 1:], (anch[:j] + anch[j + 1:])[1:])]))
    del anch[j]
json.dump({"anchors": anch}, open(f"{B}/warp.json", "w"), indent=0)
print(len(anch), "ancres ; vitesses min/max",
      min((r1 - r0) / (f1 - f0) for (r0, f0), (r1, f1) in zip(anch, anch[1:])),
      max((r1 - r0) / (f1 - f0) for (r0, f0), (r1, f1) in zip(anch, anch[1:])))
# 4. base vidéo recalée (segments accélérés / ralentis entre ancres)
parts = []
for k, ((r0, f0), (r1, f1)) in enumerate(zip(anch, anch[1:])):
    p = f"{B}/seg{k:03d}.mp4"; fac = (f1 - f0) / (r1 - r0)
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{r0 - REC0:.4f}", "-t", f"{r1 - r0:.4f}", "-i", f"{ROOT}/assets/base_full.mp4",
        "-vf", f"setpts={fac:.5f}*(PTS-STARTPTS),fps=30", "-an", "-c:v", "libx264", "-crf", "15", "-preset", "fast", p)
    parts.append(p)
open(f"{B}/segs.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/segs.txt", "-c", "copy", f"{ROOT}/assets/base_voice.mp4")
print("ok : lance python3 tools/build.py voice")
