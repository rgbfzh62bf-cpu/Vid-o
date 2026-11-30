import json,sys,re
res=json.load(open(sys.argv[1]))
blocks={}
for title,R in res: blocks.setdefault(title.split(' ')[0],[]).append((title,R))
out=[]
for b,lst in blocks.items():
  t0,R0=lst[0]; sid0=R0[0]['insertDimension']['range']['sheetId']
  f0=[(x['updateCells']['start']['rowIndex'],x['updateCells']['start']['columnIndex'],x['updateCells']['rows'][0]['values'][0]['userEnteredValue']['formulaValue']) for x in R0 if 'updateCells' in x]
  batch=list(R0)
  for t,R in lst[1:]:
    sid=R[0]['insertDimension']['range']['sheetId']
    f=[(x['updateCells']['start']['rowIndex'],x['updateCells']['start']['columnIndex'],x['updateCells']['rows'][0]['values'][0]['userEnteredValue']['formulaValue']) for x in R if 'updateCells' in x]
    rest=[x for x in R if 'updateCells' not in x]
    if f==f0:
      rows=sorted({r for r,_,_ in f})
      # group contiguous rows
      grp=[];
      for r in rows:
        if grp and grp[-1][1]==r: grp[-1][1]=r+1
        else: grp.append([r,r+1])
      for a,c in grp:
        G=lambda s:{'sheetId':s,'startRowIndex':a,'endRowIndex':c,'startColumnIndex':6,'endColumnIndex':11}
        rest.append({'copyPaste':{'source':G(sid0),'destination':G(sid),'pasteType':'PASTE_FORMULA'}})
      batch+=rest
    else:
      print('diff',t); batch+=R
  s=json.dumps(batch,separators=(',',':'),ensure_ascii=False)
  open(f'{sys.argv[2]}_{b}.json','w').write(s); print(b,len(batch),len(s))
