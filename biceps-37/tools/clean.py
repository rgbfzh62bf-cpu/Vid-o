# Clean every frame of the screen recording: remove IG UI + burned captions, pad to 1080x1920.
import cv2, numpy as np, sys, subprocess
src, d, out, f0, f1 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
P = cv2.imread(d + "/plate1080.png"); U = cv2.imread(d + "/uimask.png", 0)
ry0, ry1, rx0 = 820, 1480, 730
U = U | np.roll(U, -3, axis=0)   # 2e enregistrement : icônes ~2 px plus haut
Ur = U[ry0:ry1, rx0:]
a = np.zeros((1920, 1, 1), np.float32)
a[:328] = 1; a[328:352, 0, 0] = np.linspace(1, 0, 24)
a[1420:1450, 0, 0] = np.linspace(0, 1, 30); a[1450:] = 1
Pc = P[:, 96:984].astype(np.float32)
ref = Pc[345:385, 100:780].mean(2) + 4
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
                       "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
cap = cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
O = P.copy()
vt = np.linspace(0.45, 1, 345)[:, None, None]; vb = np.linspace(1, 0.55, 500)[:, None, None]
sg = np.linspace(0.7, 1, 96)
for i in range(f0, f1):
    ok, f = cap.read()
    if not ok: break
    if i < f0 + 90:   # barre verticale blanche IG (début)
        f[460:880, 0:44] = cv2.inpaint(f[460:880, 0:44], ((f[460:880, 0:44].min(2) > 150) * 255).astype(np.uint8), 5, cv2.INPAINT_TELEA)
    f[ry0:ry1, rx0:] = cv2.inpaint(f[ry0:ry1, rx0:], Ur, 6, cv2.INPAINT_TELEA)
    k = float(np.clip(np.median((f[345:385, 100:780].mean(2) + 4) / ref), 0.1, 1.05))   # scene dimming
    w = float(np.clip((0.85 - k) / 0.25, 0, 1))          # 1 = plain dark backdrop scene (no bricks)
    D = np.empty((1920, 1080, 3), np.float32)               # dark backdrop synthesized from the frame itself
    tb = cv2.blur(f[345:385].astype(np.float32).mean(0, keepdims=True), (151, 1))[0]
    bb = cv2.blur(f[1395:1420].astype(np.float32).mean(0, keepdims=True), (151, 1))[0]
    D[:, 96:984] = 0
    D[:345, 96:984] = tb[None] * vt
    D[345:1420, 96:984] = f[345:1420].astype(np.float32)
    D[1420:, 96:984] = bb[None] * vb
    D[:, :96] = D[:, 96:97] * sg[None, :, None]; D[:, 984:] = D[:, 983:984] * sg[None, ::-1, None]
    F = P.astype(np.float32) * k * (1 - w) + D * w
    g = f.astype(np.float32) * (1 - a) + F[:, 96:984] * a
    if i < f0 + 180:   # barre de défilement IG (gauche, début) -> fond
        g[480:870, 0:36] = F[480:870, 96:132]
    if int(62.7 * 30) <= i <= int(71.2 * 30):   # label « SÉRIE 3 / 8 » abîmé par l'icône IG : refait en HTML
        g[1356:1408, 640:820] = F[1356:1408, 96 + 640:96 + 820]
    O[:] = F.astype(np.uint8)
    O[:, 96:984] = g.astype(np.uint8)
    ff.stdin.write(O.tobytes())
ff.stdin.close(); ff.wait()
