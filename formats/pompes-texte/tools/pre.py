from comp2 import *
from multiprocessing import Pool
R=lambda k:cv2.imread(D+f'mt/m{k:03d}.png',0).astype(np.float32)/255
def one(k):
    a,b,c=R(max(k-1,0)),R(k),R(min(k+1,179));q=np.median([a,b,c],0);m=np.where(np.abs(b-q)>.5,q,b).astype(np.float32)
    c=clean(desofa(cv2.imread(D+f'mt/f{k:03d}.png'),m));return (c*255).astype(np.uint8),lower(c)
if __name__=='__main__':
    with Pool(4) as p:r=p.map(one,range(180))
    C=np.array([x[0] for x in r]);yo=np.array([x[1] for x in r],np.float32);yn=stabil(yo)
    print('ecart max',np.abs(yo-yn).max(0)[::40].round(),'moyen',np.abs(yo-yn).mean().round(2),'tremblement avant/apres',np.abs(np.diff(yo,2,0)).mean().round(2),np.abs(np.diff(yn,2,0)).mean().round(2))
    np.savez(D+'pre.npz',c=C,yo=yo,yn=yn)
