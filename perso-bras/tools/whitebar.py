# repeint la barre de traction de vid/pull_up.mp4 en blanc + contour noir (comme la réf), pleine largeur ; mains gardées devant
import subprocess,numpy as np,sys
src,dst=sys.argv[1],sys.argv[2]; W,H=720,1280
Y0,Y1=532,560; LW=4   # bande barre (coord vidéo) = barre du dessin fixe après calage
r=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
n=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); g=f.mean(2)
    y0,y1=Y0,Y1
    band=g[y0:y1+1]
    isbar=(band<60).mean(0)>0.6
    up=(g[y0-10:y0-2]<190).mean(0)>0.5; dn=(g[y1+3:y1+11]<190).mean(0)>0.5
    hand=(~isbar)&(up|dn)          # une main déborde au-dessus/au-dessous de la barre ; un bout de barre non
    m=~hand
    m=~(np.convolve((~m).astype(float),np.ones(3),'same')>0)   # marge autour des mains
    bar=np.full((y1-y0+1,W,3),255,np.uint8); bar[:LW]=20; bar[-LW:]=20
    f[y0:y1+1,m]=bar[:,m]
    w.stdin.write(f.tobytes()); n+=1
w.stdin.close(); w.wait(); print('frames',n)
