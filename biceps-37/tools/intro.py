# Intro réelle (gros plan qui recule) depuis le 2e enregistrement d'écran (start30.mp4, images 149-184).
# Zoom mesuré image par image (ECC) par rapport à l'image REF (plan large) ; bandes cachées par l'UI IG
# remplies avec cette 1re image zoomée pareil.  -> build/intro.mp4 (1080x1920, 30 fps)
import cv2, numpy as np, subprocess, sys
src, d, f0, f1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
subprocess.run(["python3", "-I", f"{d}/../tools/clean.py", src, d, f"{d}/intro_clean.mp4", str(f0), str(f1)], check=True)
ci = cv2.VideoCapture(f"{d}/intro_clean.mp4"); S = []
while True:
    ok, f = ci.read()
    if not ok: break
    S.append(f)
REF = 40                                     # image plan large (zoom fini) servant de référence
B = S[REF]
P = cv2.imread(f"{d}/plate1080.png")
Bn = B.copy(); Bn[540:980, 840:] = P[540:980, 840:]   # sans la carte BICEPS (pas encore apparue)
cs = cv2.VideoCapture(src); cs.set(cv2.CAP_PROP_POS_FRAMES, f0); RAW = [cs.read()[1] for _ in S]
g = lambda im: cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 0).astype(np.float32)
mask = np.zeros((1920, 1080), np.uint8); mask[380:1400, 110:820] = 255   # zone non couverte par l'UI
Bg = g(B); W = np.eye(2, 3, dtype=np.float32); Ms = [None] * len(S)
for k in range(REF, -1, -1):                 # de la réf. (identité) vers le début (gros plan)
    try:
        _, W = cv2.findTransformECC(Bg, g(S[k]), W.copy(), cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), mask, 5)
    except cv2.error: pass
    Ms[k] = W.copy()
    print(k, np.round(W, 3).tolist())
# modèle lissé : zoom uniforme (échelle x mesurée, plus fiable), centre fixe (498, 190)
Ms = Ms[:REF + 1]
sx = np.array([m[0, 0] for m in Ms]); sx[0] = sx[1]
sx[sx < 1.004] = 1.0
sx = np.array([np.median(sx[max(0, i - 1):i + 2]) for i in range(len(sx))])
CX, CY = 498.0, 190.0
Ms = [np.float32([[v, 0, CX * (1 - v)], [0, v, CY * (1 - v)]]) for v in sx]
print("échelles", np.round(sx, 3).tolist())
band = np.zeros((1920, 1080, 1), np.float32); band[352:1420, 96:984] = 1
band = cv2.GaussianBlur(band, (1, 31), 0)[..., None]
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
                       "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", f"{d}/intro.mp4"], stdin=subprocess.PIPE)
for k, f in enumerate(S):
    if k >= len(Ms) or Ms[k][0, 0] == 1.0:
        ff.stdin.write(f.tobytes()); continue
    Z = cv2.warpAffine(B if k >= 13 else Bn, Ms[k], (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    o = f.astype(np.float32) * band + Z.astype(np.float32) * (1 - band)
    ff.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
