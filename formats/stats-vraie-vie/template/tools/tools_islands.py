import numpy as np,soundfile as sf,json,sys
a,sr=sf.read("a.wav",dtype="float32")
hop=int(sr*0.01); n=len(a)//hop
rms=np.sqrt(np.convolve(a**2,np.ones(hop*3)/(hop*3),'same')[::hop][:n]+1e-12)
db=20*np.log10(rms)
W=[(5.0,9.5),(9.6,12.1),(17.3,19.2),(82.7,86.2),(90.3,94.4),(103.5,106.0),(118.7,121.5),(128.7,131.5),(147.3,153.6),(169.9,172.9),(174.6,175.8)]
floor=np.percentile(db,10); print("floor",round(floor,1))
TH=floor+14
out=[]
for i,(x,y) in enumerate(W):
    seg=db[int(x*100):int(y*100)]; on=seg>TH
    isl=[];k=0
    while k<len(on):
        if on[k]:
            j=k
            while j<len(on) and on[j]: j+=1
            isl.append([x+k/100,x+j/100]); k=j
        else: k+=1
    isl=[s for s in isl if s[1]-s[0]>0.05]
    m=[isl[0]]
    for s in isl[1:]:
        if s[0]-m[-1][1]<=0.22: m[-1][1]=s[1]
        else: m.append(s)
    print(i,[(round(p,2),round(q,2)) for p,q in m])
    out.append(m)
json.dump(out,open("islands.json","w"))
