# Affine plan.json : (1) pauses entre mots >0.2 s réduites à 0.12 s ; (2) bords de prise rognés si regard hors caméra (gaze_src) avant 1er / après dernier mot ; durées en images entières
import json, numpy as np
B='/home/user/Vid-o/top10-triceps/'
P=json.load(open(B+'raw/plan_v3.json')); FW=json.load(open(B+'raw/fwords.json')); g=np.load(B+'raw/gaze_src.npy')
def f2s(t):  # temps facecam -> (index plan, temps source)
    for i,p in enumerate(P):
        if p['start']-1e-6<=t<p['end']: return i,p['src_in']+t-p['start']
    return None,None
cuts=[]  # intervalles source à retirer
edge=[]  # pause à cheval sur une coupe : rogner fin du plan ia et début du plan ib
for i in range(len(FW)-1):
    a,b=FW[i],FW[i+1]
    if a[3]==b[3] and b[0]-a[1]>0.2:
        ia,sa=f2s(a[1]+0.06); ib,sb=f2s(b[0]-0.06)
        if ia is not None and ia==ib: cuts.append((sa,sb))
        elif ia is not None and ib is not None: edge.append((ia,sa,ib,sb))
s=np.maximum.reduce([np.abs(g[:,5]-0.503)/0.045, np.abs(g[:,6]-0.434)/0.09, g[:,1]/0.25, g[:,3]/0.5, np.abs(g[:,7]+1.9)/9, np.abs(g[:,8]-5.5)/9, g[:,4]/0.45])
off=lambda t: s[np.argmin(np.abs(g[:,0]-t))]>1.4
first={};last={}
for w in FW: first.setdefault(w[3],w[0]); last[w[3]]=w[1]
for ia,sa,ib,sb in edge:
    P[ia]['src_out']=min(P[ia]['src_out'],sa); P[ib]['src_in']=max(P[ib]['src_in'],sb)
segs=[]
for p in P:
    a,b=p['src_in'],p['src_out']; parts=[(a,b)]
    for ca,cb in cuts:
        np_=[]
        for x,y in parts:
            if ca>x and cb<y: np_+=[(x,ca),(cb,y)]
            else: np_.append((x,y))
        parts=np_
    for x,y in parts: segs.append([p['take'],x,y])
# rognage regard aux bords de prise
takes=[]
for sgm in segs:
    if not takes or takes[-1][0]!=sgm[0]: takes.append([sgm[0],[]])
    takes[-1][1].append(sgm)
out=[];T=0;trim=0
for k,L in takes:
    fs=[p for p in P if p['take']==k][0]; fw=fs['src_in']+(first[k]-fs['start']); lp=[p for p in P if p['take']==k][-1]; lw=lp['src_in']+(last[k]-lp['start'])
    x=L[0][1]
    while x<fw-0.03 and off(x): x+=1/30; trim+=1
    L[0][1]=x
    y=L[-1][2]
    while y>lw+0.03 and off(y-1/30): y-=1/30; trim+=1
    L[-1][2]=y
    for m,(kk,a,b) in enumerate(L):
        a=round(a,3); n=round((b-a)*30)
        if n<=0: continue
        b=a+n/30
        out.append({'id':f'{k}_{m}','take':k,'src':'IMG_1629.MOV','src_in':a,'src_out':round(b,4),'frames':n,'start':round(T,4)}); T+=n/30; out[-1]['end']=round(T,4)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('pauses réduites',len(cuts)+len(edge),'| images rognées (regard)',trim,'| plans',len(out),'| total',round(T,2))
