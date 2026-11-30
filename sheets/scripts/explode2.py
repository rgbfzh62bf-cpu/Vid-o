import json,re,sys
T='/root/.claude/projects/-home-user-Vid-o/ce4ed56a-b66d-5931-9568-35ae16ad83be/tool-results/'
def uv(c):
  v=c.get('userEnteredValue',{}); return v.get('formulaValue', v.get('stringValue', v.get('numberValue')))
def plan(fname,out):
  d=json.load(open(T+fname));d=d.get('content',d)
  res=[]
  for s in d['sheets']:
    sid=s['properties']['sheetId']; title=s['properties']['title']
    grid=[[uv(c) for c in r.get('values',[])]+[None]*16 for r in s['data'][0].get('rowData',[])]
    # day blocks: list of exercise rows following a header row
    days=[];cur=None
    for i,r in enumerate(grid,1):
      if r[2]=='EXERCICE': cur=[];days.append(cur);continue
      if cur is not None and r[2] and r[3]!='Tonnage prévu':
        cur.append((i,int(float(r[3]))))
      elif cur is not None and r[3]=='Tonnage prévu': cur=None
    shift=0;mp={};ns={i:n for day in days for i,n in day}
    for i in range(1,len(grid)+1):
      n=ns.get(i,1); mp[i]=(i+shift,i+shift+n-1); shift+=n-1
    R=[];G=lambda a,b,c0,c1:{'sheetId':sid,'startRowIndex':a,'endRowIndex':b,'startColumnIndex':c0,'endColumnIndex':c1}
    for day in reversed(days):
      last=day[-1][0]; extra=sum(n-1 for _,n in day)
      if extra==0: continue
      # local positions (before shifts from lower days; we go bottom-up so lower days already done, positions of this day unchanged)
      base=day[0][0]; pos=base; loc=[]
      for i,n in day: loc.append((i,pos,n)); pos+=n
      R.append({'insertDimension':{'range':{'sheetId':sid,'dimension':'ROWS','startIndex':last,'endIndex':last+extra},'inheritFromBefore':True}})
      for i,p,n in reversed(loc):
        if p==i and n==1: continue
        R.append({'copyPaste':{'source':G(i-1,i,1,15),'destination':G(p-1,p-1+n,1,15)}})
      R.append({'repeatCell':{'range':G(base-1,pos-1,3,4),'cell':{'userEnteredValue':{'numberValue':1}},'fields':'userEnteredValue'}})
      R.append({'updateDimensionProperties':{'range':{'sheetId':sid,'dimension':'ROWS','startIndex':base-1,'endIndex':pos-1},'properties':{'pixelSize':46},'fields':'pixelSize'}})
    rg=lambda c,a,b:f'{c}{a}:{c}{b}'
    for i,r in enumerate(grid,1):
      if r[3]!='Tonnage prévu': continue
      for col in (6,10):
        f=r[col]
        if not (isinstance(f,str) and f.startswith('=')): continue
        g=re.sub(r'IF\(ISNUMBER\(G(\d+)\);D\1\*E\1\*G\1;0\)',lambda m:'SUMPRODUCT(%s;%s;%s)'%tuple(rg(c,*mp[int(m.group(1))]) for c in 'DEG'),f)
        g=re.sub(r'IF\(ISNUMBER\(K(\d+)\);O\1\*K\1;0\)',lambda m:'SUMPRODUCT(%s;%s)'%tuple(rg(c,*mp[int(m.group(1))]) for c in 'OK'),g)
        if 'ISNUMBER' in g: print('UNHANDLED',title,i,f)
        if g!=f: R.append({'updateCells':{'start':{'sheetId':sid,'rowIndex':mp[i][0]-1,'columnIndex':col},'rows':[{'values':[{'userEnteredValue':{'formulaValue':g}}]}],'fields':'userEnteredValue'}})
    res.append((title,R))
    print(title,len(R),len(json.dumps(R,separators=(',',':'),ensure_ascii=False)))
  json.dump(res,open(out,'w'),ensure_ascii=False,separators=(',',':'))
plan(sys.argv[1],sys.argv[2])
