import json,re,sys
O=json.load(open(sys.argv[1]));O=O.get('content',O)   # original (A1:O60)
N=json.load(open(sys.argv[2]));N=N.get('content',N)   # new (B7:K110)
def uv(c):
  v=c.get('userEnteredValue',{}); return v.get('formulaValue', v.get('stringValue', v.get('numberValue')))
bad=0
for so,sn in zip(O['sheets'],N['sheets']):
  t=sn['properties']['title']
  og=[[uv(c) for c in r.get('values',[])]+[None]*16 for r in so['data'][0].get('rowData',[])]
  ng=[[None]+[uv(c) for c in r.get('values',[])]+[None]*16 for r in sn['data'][0].get('rowData',[])]  # col index: 0=A? B7 start -> shift
  # ng columns: index1=B ... ; rows start at 7
  ng=[None]*6+ng
  # expected sequence: expand original exercise rows
  exp=[];got=[]
  for r in og[8:]:
    C=r[2]
    if C and C!='EXERCICE' and r[3]!='Tonnage prévu':
      n=int(float(r[3])); exp+=[(C,r[4],r[9])]*n
    elif C: exp.append((C,r[3]))
  for r in ng[8:]:
    if r is None: continue
    C=r[2]
    if C and C!='EXERCICE' and r[3]!='Tonnage prévu':
      if r[3]!=1: bad+=1; print('D!=1',t,C,r[3])
      got.append((C,r[4],r[9]))
    elif C: got.append((C,r[3]))
  if exp!=got: bad+=1; print('MISMATCH',t,len(exp),len(got))
  # tonnage formula ranges consistent
  for i,r in enumerate(ng):
    if r and r[3]=='Tonnage prévu' and r[2]!='TOTAL SÉANCE':
      for col in (6,10):
        for a,b in re.findall(r'[DO](\d+):[DO](\d+)',str(r[col])):
          names={ng[k-1][2] for k in range(int(a),int(b)+1)}
          if len(names)!=1 or None in names: bad+=1; print('RANGE',t,i+1,r[2],a,b,names)
  print(t,'ok' if True else '', 'B7=',ng[6][1])
print('BAD',bad)
