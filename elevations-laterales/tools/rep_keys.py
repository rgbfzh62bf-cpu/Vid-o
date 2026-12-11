# points de passage (hauteur du bras) par rep : réf vs clip → calage exact des phases. usage: rep_keys.py ref.json clip.json out.json lv1,lv2,lv3 pic_min
import json,numpy as np,sys
def load(f):
    d=[(t,h) for t,h in json.load(open(f)) if h is not None]; t=np.array([x[0] for x in d]); h=np.array([x[1] for x in d])
    g=np.exp(-np.arange(-2,3)**2/2); g/=g.sum(); return t,np.convolve(np.pad(h,2,mode='edge'),g,'valid')
LV=[float(x) for x in sys.argv[4].split(',')]; PMIN=float(sys.argv[5])
def keys(t,h,pk):
    def cross(lv,side):
        i=pk
        if side<0:
            while i>0 and h[i]>lv: i-=1
            return t[i]+(lv-h[i])/(h[i+1]-h[i])*(t[i+1]-t[i])
        while i<len(t)-1 and h[i]>lv: i+=1
        return t[i-1]+(h[i-1]-lv)/(h[i-1]-h[i])*(t[i]-t[i-1])
    return [cross(l,-1) for l in LV]+[t[pk]]+[cross(l,1) for l in LV[::-1]]
rt,rh=load(sys.argv[1]); ct,ch=load(sys.argv[2]); ck=np.arange(len(ch)).astype(float)
pks=[i for i in range(2,len(rt)-2) if rh[i]>PMIN and rh[i]==rh[i-2:i+3].max() and 0.9<rt[i]<11.6]
R=[[float(x) for x in keys(rt,rh,i)] for i in pks]; C=[float(x) for x in keys(ck,ch,int(np.argmax(ch)))]
json.dump({'ref':R,'clip':C},open(sys.argv[3],'w')); print('reps réf',[[round(x,2) for x in r] for r in R]); print('clip',[round(x,1) for x in C])
