# calage rep par rep : mêmes hauteurs de bras que la réf (montée, sommet, plateau, descente) → même vitesse + même amplitude.
# v3 (sans fondu au sommet) : montée = descente du clip rejouée à l'envers, puis descente réelle ; repos = KB = pose des écorchés → amplitude réf, aucune image sautée.
# usage: rep_keys2.py ref.json clip.json out.json KA KB u_per_s lv1,lv2,lv3 pic_min
# clip mesuré sur le clip HD (temps t → frame u = t*u_per_s). Si la réf monte moins haut que le clip : frames du sommet sautées (fondu par flux optique a→b).
import json,numpy as np,sys
EPS=0.04
def load(f,k=1.0):
    d=[(t,h) for t,h in json.load(open(f)) if h is not None]; t=np.array([x[0] for x in d])*k; h=np.array([x[1] for x in d])
    g=np.exp(-np.arange(-2,3)**2/2); g/=g.sum(); return t,np.convolve(np.pad(h,2,mode='edge'),g,'valid')
KA,KB,UPS=float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); LV=[float(x) for x in sys.argv[7].split(',')]; PMIN=float(sys.argv[8])
rt,rh=load(sys.argv[1]); cu,ch=load(sys.argv[2],UPS)
m=(cu>=KA)&(cu<=KB); cu,ch=cu[m],ch[m]; pc=int(np.argmax(ch)); cpk=ch[pc]
ru,rv=cu[:pc+1],np.maximum.accumulate(ch[:pc+1]); du,dv=cu[pc:][::-1],np.maximum.accumulate(ch[pc:][::-1])
def r(h): return float(np.interp(h,rv+np.arange(len(rv))*1e-6,ru))
def d(h): return float(np.interp(h,dv+np.arange(len(dv))*1e-6,du))
def cross(t,h,i,lv,side):
    while 0<i<len(t)-1 and h[i]>lv: i+=side
    j=i-side; return float(t[i]+(lv-h[i])/(h[j]-h[i])*(t[j]-t[i]))
pks=[i for i in range(2,len(rt)-2) if rh[i]>PMIN and rh[i]==rh[i-2:i+3].max() and 0.9<rt[i]<11.6]
out=[]
for i in pks:
    hp=rh[i]; hl=min(hp,cpk)-EPS; a,b=r(hl),d(hl)
    R=[cross(rt,rh,i,l,-1) for l in LV]+[cross(rt,rh,i,hl,-1),cross(rt,rh,i,hl,1)]+[cross(rt,rh,i,l,1) for l in LV[::-1]]
    hc=min(hp,cpk); tpk=float(rt[i])
    R=R[:4]+[tpk]+R[4:]
    C=[d(l) for l in LV]+[b,d(hc) if hp<cpk else float(cu[pc]),b]+[d(l) for l in LV[::-1]]
    out.append({'ref':R,'clip':C,'hp':float(hp)})
    print(f"rep {tpk:.2f} pic réf {hp:+.2f} clip {cpk:+.2f}",[round(x,2) for x in R],[round(x,1) for x in C])
json.dump(out,open(sys.argv[3],'w'))
