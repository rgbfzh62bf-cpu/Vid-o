import json,sys,copy
T='/root/.claude/projects/-home-user-Vid-o/ce4ed56a-b66d-5931-9568-35ae16ad83be/tool-results/'
def load(f):
  d=json.load(open(T+f));return d.get('content',d)
V=load('mcp-Google_Sheets-get_spreadsheet-1796017867781-qgoncx.txt')
VF=load('mcp-Google_Sheets-get_spreadsheet-1796017904632-1bw937.txt')['sheets'][0]['data'][0]['rowData']
cell=lambda r,c: VF[r]['values'][c].get('userEnteredFormat')
fmtB=cell(9,1); fmtD2=cell(1,3); fmtD3=cell(2,3)
cfs=[x for x in V['sheets'] if x['properties']['sheetId']==20000][0]['conditionalFormats']
def adapt(f):
  f=f.replace('\"BENCH\"','\"BENCH|DÉVELOPPÉ COUCHÉ\"').replace('\"DEADLIFT\"','\"DEADLIFT|SOULEVÉ DE TERRE\"')
  return f
out={}
for fid,f in [('1asLSPusmlUe-kSLbifOTyEoNqGRvt38thjciWOrOkKE','mcp-Google_Sheets-get_spreadsheet-1796017866604-p52je8.txt'),('1E0UkcjXFiR4KBE55Hm_lQpc2iQAFIuLuRmTiAITR1_M','mcp-Google_Sheets-get_spreadsheet-1796017868070-fi9wen.txt')]:
  reqs=[]
  for s in load(f)['sheets']:
    p=s['properties']; sid=p['sheetId']
    if not p['title'].startswith('B'): continue
    if p['title']=='BILAN': continue
    G=lambda r0,r1,c0,c1: dict(sheetId=sid,startRowIndex=r0,endRowIndex=r1,startColumnIndex=c0,endColumnIndex=c1)
    reqs.append({'updateSheetProperties':{'properties':{'sheetId':sid,'gridProperties':{'frozenColumnCount':0}},'fields':'gridProperties.frozenColumnCount'}})
    for c0,c1,px in [(2,3,150),(3,6,48)]:
      reqs.append({'updateDimensionProperties':{'range':{'sheetId':sid,'dimension':'COLUMNS','startIndex':c0,'endIndex':c1},'properties':{'pixelSize':px},'fields':'pixelSize'}})
    last=0
    for m in s.get('merges',[]):
      last=max(last,m['endRowIndex'])
      if m['startColumnIndex']==1 and m['endColumnIndex']==2 and m['startRowIndex']>=8:
        reqs.append({'unmergeCells':{'range':m}})
        reqs.append({'repeatCell':{'range':m,'cell':{'userEnteredFormat':fmtB},'fields':'userEnteredFormat'}})
      if m['startColumnIndex']==3 and m['startRowIndex'] in (1,2):
        reqs.append({'unmergeCells':{'range':m}})
    reqs.append({'mergeCells':{'range':G(1,2,3,9),'mergeType':'MERGE_ALL'}})
    reqs.append({'mergeCells':{'range':G(2,3,3,9),'mergeType':'MERGE_ALL'}})
    reqs.append({'repeatCell':{'range':G(1,2,3,9),'cell':{'userEnteredFormat':fmtD2},'fields':'userEnteredFormat'}})
    reqs.append({'repeatCell':{'range':G(2,3,3,9),'cell':{'userEnteredFormat':fmtD3},'fields':'userEnteredFormat'}})
    reqs.append({'repeatCell':{'range':G(8,last,2,13),'cell':{'userEnteredFormat':{'horizontalAlignment':'CENTER','verticalAlignment':'MIDDLE','wrapStrategy':'WRAP'}},'fields':'userEnteredFormat.horizontalAlignment,userEnteredFormat.verticalAlignment,userEnteredFormat.wrapStrategy'}})
    for i in range(len(s.get('conditionalFormats',[]))-1,-1,-1):
      reqs.append({'deleteConditionalFormatRule':{'sheetId':sid,'index':i}})
    for i,r in enumerate(cfs):
      r=copy.deepcopy(r)
      for g in r['ranges']: g['sheetId']=sid
      v=r['booleanRule']['condition']['values'][0]; v['userEnteredValue']=adapt(v['userEnteredValue'])
      reqs.append({'addConditionalFormatRule':{'rule':r,'index':i}})
  out[fid]=reqs
  json.dump(reqs,open(f'{sys.argv[1]}/{fid}.json','w'),ensure_ascii=False)
  print(fid,len(reqs))
print(json.dumps(fmtB)[:300])
print([c['booleanRule']['condition']['values'][0]['userEnteredValue'] for c in cfs][:3])
