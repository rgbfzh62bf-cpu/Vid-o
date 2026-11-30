# Rush 2 (IMG_1488) : plans = îlots de parole vérifiés (regard caméra, sans répétitions) -> plan.json
import json
SRC='IMG_1488.MOV'; P0,P1=0.04,0.07   # marges avant/après : enchaînement sec
S=[('a1',17.79,19.76),('a2',25.33,26.78),('b1',28.94,30.61),('b2',33.03,34.80),
   ('c1',36.95,38.54),('c2',40.32,41.94),('d1',44.33,46.00),('d2',47.29,48.90),
   ('e1',54.45,57.74),('e2',65.18,67.08),('f1',73.23,76.84),('f2',78.84,80.32),('cta',86.20,91.23)]
out=[];T=0
for sid,a,b in S:
    a0,a1=a-P0,b+P1; out.append({'id':sid,'src':SRC,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open('plan.json','w'),indent=1); print('total',round(T,2))
