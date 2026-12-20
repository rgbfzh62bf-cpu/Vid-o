# raw/gaze_plan.npy + plan.json -> passages hors caméra par plan (début, milieu, fin)
import numpy as np, json
g=np.load('/home/user/Vid-o/top10-biceps-2/raw/gaze_plan.npy'); P=json.load(open('/home/user/Vid-o/top10-biceps-2/plan.json'))
def off(r): return r[4]<0.45 and (r[1]>0.18 or r[3]>0.5 or abs(r[5]-0.512)>0.05 or abs(r[6]-0.426)>0.1)
def frames(p):
    t=np.arange(p['frames'])/30+p['src_in']; return [(x, off(g[np.argmin(np.abs(g[:,0]-x))])) for x in t]
if __name__=='__main__':
    for p in P:
        f=frames(p); o=[v for _,v in f]; runs=[];j=0
        while j<len(o):
            if o[j]:
                k=j
                while k<len(o) and o[k]: k+=1
                if k-j>=3 or j==0 or k==len(o): runs.append((j,k))
                j=k
            else: j+=1
        if runs: print(p['id'],p['frames'],runs)
