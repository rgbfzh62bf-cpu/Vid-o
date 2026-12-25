# plan.json + raw/<rush> -> raw/track.json : position du visage (x,y,largeur, échelle 1080x1920) toutes les 0,1 s dans chaque plan, lissée.
# Sert à render_cam_top10.py : le cadrage suit la tête en douceur, il ne part jamais décentré.
import json, subprocess, os, sys, numpy as np, cv2
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = B + 'raw/'
P = json.load(open(B + 'plan.json'))
M = os.path.dirname(os.path.abspath(__file__)) + '/models/yunet.onnx'   # YuNet (OpenCV zoo) : bien plus fiable que haar
FPS = 10; W, H = 540, 960
det = cv2.FaceDetectorYN.create(M, '', (W, H), 0.7)
out = {}
def smooth(v, k=3):   # léger (0,3 s) : suit les mouvements rapides sans retard, évite le tremblement
    v = np.array(v, float); p = k // 2; v2 = np.pad(v, p, mode='edge')
    med = np.array([np.median(v2[i:i + k]) for i in range(len(v))])   # médiane : vire les détections aberrantes
    m2 = np.pad(med, p, mode='edge'); return np.convolve(m2, np.ones(k) / k, 'valid')
for s in P:
    d = s['src_out'] - s['src_in']
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s['src_in']), '-t', f'{d:.3f}', '-i', R + s['src'],
                          '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); pts = []
    for i, g in enumerate(fr):
        _, f = det.detect(g)
        if f is not None and len(f):
            x, y, w, h = max(f, key=lambda r: r[2])[:4]; pts.append((i / FPS, (x + w / 2) * 2, (y + h / 2) * 2, w * 2))
    if not pts: print('!! aucun visage', s['id']); continue
    t = [p[0] for p in pts]; xs, ys, ws = (smooth([p[k] for p in pts]) for k in (1, 2, 3))
    out[s['id']] = [[round(a, 2), round(b, 1), round(c, 1), round(e, 1)] for a, b, c, e in zip(t, xs, ys, ws)]
    print(s['id'], len(pts), '/', len(fr), 'x %.0f-%.0f' % (min(xs), max(xs)))
json.dump(out, open(R + 'track.json', 'w'))
