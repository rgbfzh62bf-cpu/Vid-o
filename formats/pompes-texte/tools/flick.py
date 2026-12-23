# clignotement : ecart de l'image k a la moyenne de ses voisines recalees par flux optique, par zone
import cv2,numpy as np,sys
from multiprocessing import Pool
def f(p):
    cv2.setNumThreads(1);c=cv2.VideoCapture(p);V=[]
    while 1:
        ok,i=c.read()
        if not ok:break
        V.append(cv2.GaussianBlur((255*(i[930:1430]/255.)**.6).astype(np.uint8),(0,0),1.2))
    y,x=np.mgrid[0:500,0:1080].astype(np.float32);o=cv2.DISOpticalFlow_create(1);R=[]
    for k in range(1,len(V)-1):
        g=cv2.cvtColor(V[k],6);W=[]
        for j in(k-1,k+1):
            u=cv2.GaussianBlur(o.calc(g,cv2.cvtColor(V[j],6),None),(0,0),3);W.append(cv2.remap(V[j],x+u[...,0],y+u[...,1],1).astype(np.float32))
        d=np.minimum(np.abs(V[k]-W[0]).max(2),np.abs(V[k]-W[1]).max(2));d2=np.abs(V[k]-(W[0]+W[1])/2).max(2);R.append(((d2>14)&(np.abs(W[0]-W[1]).max(2)<12)))
    return np.array(R)
if __name__=='__main__':
    with Pool(2) as p:a,b=p.map(f,['old/v2_en.mp4','out/v2_en.mp4'])
    for n,r in(('avant',a),('apres',b)):
        t=r.sum((1,2));print(n,'pixels clignotants/image',t.mean().round(),'jambe',r[:,:,560:900].sum((1,2)).mean().round(),'buste/coude',r[:,:,230:520].sum((1,2)).mean().round(),'tete',r[:,:,100:230].sum((1,2)).mean().round(),'pires',[(int(i)+1,int(t[i])) for i in np.argsort(-t)[:10]])
    cv2.imwrite('heat.png',np.vstack([np.clip(r.mean(0)*2500,0,255).astype(np.uint8) for r in(a,b)]))
