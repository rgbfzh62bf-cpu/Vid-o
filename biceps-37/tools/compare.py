# Planche original | rendu aux mêmes instants (temps d'origine -> temps du film via build/warp.json).
#   python3 tools/compare.py renders/x.mp4 build/cmp.png 2 5 9 ...
import sys, json, subprocess, os
out, png, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
A = json.load(open("build/warp.json"))["anchors"]
def T(r):
    for (r0, f0), (r1, f1) in zip(A, A[1:]):
        if r <= r1: return f0 + (r - r0) * (f1 - f0) / (r1 - r0)
    return A[-1][1] + r - A[-1][0]
tmp = "build/cmpt"; os.makedirs(tmp, exist_ok=True); tiles = []
for i, r in enumerate(ts):
    o, m = f"{tmp}/o{i}.png", f"{tmp}/m{i}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(r), "-i", "../ref_dl/ref30.mp4", "-frames:v", "1", "-vf", "scale=222:-1", o])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{T(r):.3f}", "-i", out, "-frames:v", "1", "-vf", "crop=888:1920:96:0,scale=222:-1", m])
    tiles += [o, m]
args = sum([["-i", t] for t in tiles], [])
subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", f"hstack={len(tiles)}", png])
