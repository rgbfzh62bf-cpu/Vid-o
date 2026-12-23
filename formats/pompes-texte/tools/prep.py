import cv2,numpy as np
D='/tmp/claude-0/s/299421924040/scratchpad/rush/'
P=cv2.resize(cv2.imread(D+'c0.1.png'),(1080,576)).astype(np.float32)
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def lift(f):return (255*np.interp(f/255,[0,.06,.2,.6,1],[0,.2,.45,.8,1])).astype(np.float32)
def bgprob(f):
    f=f.astype(np.float32);g=np.median(f[:60,700:]/P[:60,700:].clip(1),(0,1));p=P*g
    F,B=bl(f,2.5),bl(p,2.5)
    gc=lambda a:(a[...,1]-a[...,0])/(a.sum(2)+12)      # vert - bleu
    green=np.clip((gc(F)-.035)/.03,0,1)*np.clip((gc(B)-.03)/.02,0,1)
    d=np.abs(np.log((F+5)/(B+5))).max(2);same=np.clip((.22-d)/.1,0,1)
    return green,same,d
def prep(f):
    gr,sa,_=bgprob(f);w=np.maximum(gr,sa*(f.max(2)>70))[...,None]
    return lift(f)*(1-w)+225*w
