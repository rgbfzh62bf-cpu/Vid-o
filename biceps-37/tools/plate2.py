# Final 1080x1920 background plate from median plate: rebuilt top band, smooth floor below 1440, darkened mirrored sides.
import cv2, numpy as np, sys
d = sys.argv[1]
P = cv2.imread(d + "/plate.png").astype(np.float32)
T = 340; B = 1440
# top band: copy wall rows from below (brick period ~ 50px -> shift 400), darker towards top
src = P[T:T + T].copy()
for y in range(T):
    sy = 2 * T - y
    a = min(1, (T - y) / 40)                     # feather into real rows near T
    row = P[sy] * (0.75 + 0.25 * y / T)
    P[y] = row * a + P[y] * (1 - a) if y > T - 40 else row
# floor: hold mean colour of rows 1380-1435 per column, fade darker
fl = cv2.blur(P[1380:1436].mean(0)[None], (81, 1))[0]
for k, y in enumerate(range(B - 20, 1920)):
    f = max(0.45, 1 - max(0, k - 20) / 500)
    a = min(1, k / 20)
    P[y] = fl * f * a + P[y] * (1 - a)
P = P.astype(np.uint8)
cv2.imwrite(d + "/plate888.png", P)
L = P[:, 1:97][:, ::-1].astype(np.float32); R = P[:, -97:-1][:, ::-1].astype(np.float32)
g = np.linspace(0.45, 0.95, 96)[None, :, None]
out = np.concatenate([(L * g).astype(np.uint8), P, (R * g[:, ::-1]).astype(np.uint8)], 1)
cv2.imwrite(d + "/plate1080.png", out); print(out.shape)
