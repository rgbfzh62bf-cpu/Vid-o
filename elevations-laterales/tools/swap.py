# colle le vrai visage du user (photos src) sur une image ou une vidéo. usage: swap.py out in(png|mp4) src1.jpg [src2.jpg ...]
import sys,cv2,numpy as np,insightface,subprocess,os
from insightface.app import FaceAnalysis
M=os.environ.get("INSWAPPER","/tmp/claude-0/s/389469474022/scratchpad/models/inswapper_128.onnx")
app=FaceAnalysis(name="buffalo_l",providers=["CPUExecutionProvider"]); app.prepare(ctx_id=-1,det_size=(640,640))
sw=insightface.model_zoo.get_model(M,providers=["CPUExecutionProvider"])
out,inp,srcs=sys.argv[1],sys.argv[2],sys.argv[3:]
fs=[max(app.get(cv2.imread(s)),key=lambda f:(f.bbox[2]-f.bbox[0])) for s in srcs]
src=fs[0]; e=np.mean([f.normed_embedding for f in fs],0); src.embedding=e/np.linalg.norm(e)*np.linalg.norm(src.embedding)
def do(img):
    fa=app.get(img)
    if not fa: return img
    t=max(fa,key=lambda f:(f.bbox[2]-f.bbox[0]))
    return sw.get(img,t,src,paste_back=True)
if inp.endswith(".png") or inp.endswith(".jpg"):
    cv2.imwrite(out,do(cv2.imread(inp)))
else:
    cap=cv2.VideoCapture(inp); fps=cap.get(5); w=int(cap.get(3)); h=int(cap.get(4))
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r",str(fps),"-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    while True:
        ok,f=cap.read()
        if not ok: break
        p.stdin.write(do(f).tobytes())
    p.stdin.close(); p.wait()
print("ok",out)
