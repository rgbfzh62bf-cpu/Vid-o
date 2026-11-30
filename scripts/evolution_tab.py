import json,sys
SID=77770; NB=60; LAST=2+NB  # cols C.. (index 2..61)
NAVY={"red":0.039,"green":0.086,"blue":0.157}; BLUE={"red":0.18039216,"green":0.43529412,"blue":0.8352941}
AMB={"red":0.9607843,"green":0.7254902,"blue":0.25490198}; LIGHT={"red":0.957,"green":0.969,"blue":0.988}; GREY={"red":0.45,"green":0.5,"blue":0.58}
W={"red":1,"green":1,"blue":1}
def rng(r0,r1,c0,c1): return {"sheetId":SID,"startRowIndex":r0,"endRowIndex":r1,"startColumnIndex":c0,"endColumnIndex":c1}
def dim(d,a,b,px): return {"updateDimensionProperties":{"range":{"sheetId":SID,"dimension":d,"startIndex":a,"endIndex":b},"properties":{"pixelSize":px},"fields":"pixelSize"}}
def fmt(r,f,fields): return {"repeatCell":{"range":r,"cell":{"userEnteredFormat":f},"fields":fields}}
def tf(**k):
    d={"fontFamily":"Manrope","foregroundColorStyle":{"rgbColor":k.pop("color",NAVY)}}; d.update(k); return d
def s(v): return {"userEnteredValue":{"stringValue":v}}
def f(v): return {"userEnteredValue":{"formulaValue":v}}
R=[]
R.append({"addSheet":{"properties":{"sheetId":SID,"title":"ÉVOLUTION","gridProperties":{"rowCount":30,"columnCount":LAST,"frozenColumnCount":2,"hideGridlines":True},"tabColorStyle":{"rgbColor":NAVY}}}})
R+= [dim("COLUMNS",0,1,13),dim("COLUMNS",1,2,180),dim("COLUMNS",2,LAST,120),
     dim("ROWS",0,1,13),dim("ROWS",1,2,40),dim("ROWS",2,3,24),dim("ROWS",3,4,14),dim("ROWS",4,5,34),dim("ROWS",5,6,230),dim("ROWS",6,10,30)]
R.append(fmt(rng(0,30,0,LAST),{"textFormat":tf(fontSize=10),"verticalAlignment":"MIDDLE","backgroundColorStyle":{"rgbColor":W}},"userEnteredFormat.textFormat,userEnteredFormat.verticalAlignment,userEnteredFormat.backgroundColorStyle"))
# labels
leg="■ Prévu\n■ Réalisé"
R.append({"updateCells":{"start":{"sheetId":SID,"rowIndex":1,"columnIndex":1},"fields":"userEnteredValue,userEnteredFormat,textFormatRuns","rows":[
 {"values":[{**s("ÉVOLUTION PAR BLOC"),"userEnteredFormat":{"textFormat":tf(bold=True,fontSize=18),"verticalAlignment":"MIDDLE","wrapStrategy":"OVERFLOW_CELL"}}]},
 {"values":[{**s("Se remplit tout seul · fais défiler vers la droite →"),"userEnteredFormat":{"textFormat":tf(fontSize=10,italic=True,color=GREY),"verticalAlignment":"MIDDLE","wrapStrategy":"OVERFLOW_CELL"}}]},
 {"values":[{}]},
 {"values":[{**s("BLOC"),"userEnteredFormat":{"backgroundColorStyle":{"rgbColor":NAVY},"textFormat":tf(bold=True,color=W),"verticalAlignment":"MIDDLE","horizontalAlignment":"LEFT"}}]},
 {"values":[{**s(leg),"userEnteredFormat":{"backgroundColorStyle":{"rgbColor":LIGHT},"textFormat":tf(bold=True,fontSize=11),"verticalAlignment":"BOTTOM","wrapStrategy":"WRAP"},
   "textFormatRuns":[{"startIndex":0,"format":{"foregroundColorStyle":{"rgbColor":BLUE}}},{"startIndex":1,"format":{"foregroundColorStyle":{"rgbColor":NAVY}}},{"startIndex":8,"format":{"foregroundColorStyle":{"rgbColor":AMB}}},{"startIndex":9,"format":{"foregroundColorStyle":{"rgbColor":NAVY}}}]}]},
]+[{"values":[{**s(t),"userEnteredFormat":{"backgroundColorStyle":{"rgbColor":LIGHT},"textFormat":tf(bold=True),"verticalAlignment":"MIDDLE"}}]} for t in ["Tonnage prévu","Tonnage réalisé","% du programme fait","Volume vs bloc d'avant"]]}})
# sparkline options (hidden rows 20-25)
opts=[("charttype","column"),("ymin",0),("ymax","=MAX(BILAN!P7:Q200)*1,05"),("color","#2E6FD5"),("firstcolor","#2E6FD5"),("lastcolor","#F5B941")]
rows=[]
for k,v in opts:
    cv=f(v) if isinstance(v,str) and v.startswith("=") else ({"userEnteredValue":{"numberValue":v}} if isinstance(v,(int,float)) else s(v))
    rows.append({"values":[s(k),cv]})
R.append({"updateCells":{"start":{"sheetId":SID,"rowIndex":19,"columnIndex":1},"fields":"userEnteredValue","rows":rows}})
R.append({"updateDimensionProperties":{"range":{"sheetId":SID,"dimension":"ROWS","startIndex":19,"endIndex":25},"properties":{"hiddenByUser":True},"fields":"hiddenByUser"}})
n="COLUMN()-2"
col=[ f(f'=IFERROR(INDEX(BILAN!$O$7:$O$200;{n})&"";"")'),
      f(f'=IF(C$5="";"";SPARKLINE(INDEX(BILAN!$P$7:$Q$200;{n};0);$B$20:$C$25))'),
      f(f'=IF(C$5="";"";INDEX(BILAN!$P$7:$P$200;{n}))'),
      f(f'=IF(C$5="";"";INDEX(BILAN!$Q$7:$Q$200;{n}))'),
      f('=IF(OR(C$5="";N(C7)=0);"";C8/C7)'),
      f('=IF(OR(C$5="";COLUMN()=3);"";IFERROR(C7/B7-1;""))')]
R.append({"updateCells":{"start":{"sheetId":SID,"rowIndex":4,"columnIndex":2},"fields":"userEnteredValue","rows":[{"values":[c]} for c in col]}})
R.append(fmt(rng(4,10,2,LAST),{"horizontalAlignment":"CENTER","verticalAlignment":"MIDDLE","textFormat":tf(fontSize=10)},"userEnteredFormat.horizontalAlignment,userEnteredFormat.verticalAlignment,userEnteredFormat.textFormat"))
R.append(fmt(rng(4,5,2,LAST),{"textFormat":tf(bold=True,fontSize=10),"wrapStrategy":"CLIP"},"userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"))
R.append(fmt(rng(6,8,2,LAST),{"numberFormat":{"type":"NUMBER","pattern":'#,##0" kg";-#,##0" kg";"—"'}},"userEnteredFormat.numberFormat"))
R.append(fmt(rng(8,9,2,LAST),{"numberFormat":{"type":"PERCENT","pattern":'0%;-0%;"—"'}},"userEnteredFormat.numberFormat"))
R.append(fmt(rng(9,10,2,LAST),{"numberFormat":{"type":"PERCENT","pattern":'+0%;-0%;0%'}},"userEnteredFormat.numberFormat"))
R.append({"copyPaste":{"source":rng(4,10,2,3),"destination":rng(4,10,3,LAST),"pasteType":"PASTE_NORMAL"}})
cf=lambda r,formula,fm:{"addConditionalFormatRule":{"index":0,"rule":{"ranges":[r],"booleanRule":{"condition":{"type":"CUSTOM_FORMULA","values":[{"userEnteredValue":formula}]},"format":fm}}}}
R.append(cf(rng(5,10,2,LAST),'=C$5<>""',{"backgroundColorStyle":{"rgbColor":LIGHT}}))
R.append(cf(rng(4,5,2,LAST),'=C$5<>""',{"backgroundColorStyle":{"rgbColor":NAVY},"textFormat":{"bold":True,"foregroundColorStyle":{"rgbColor":W}}}))
R.append(cf(rng(9,10,2,LAST),'=AND(C$5<>"";N(C10)>0)',{"textFormat":{"foregroundColorStyle":{"rgbColor":{"red":0.13,"green":0.55,"blue":0.3}}}}))
R.append(cf(rng(9,10,2,LAST),'=AND(C$5<>"";N(C10)<0)',{"textFormat":{"foregroundColorStyle":{"rgbColor":{"red":0.8,"green":0.2,"blue":0.2}}}}))
# white separators between block columns
R.append({"updateBorders":{"range":rng(4,10,2,LAST),"innerVertical":{"style":"SOLID","width":3,"colorStyle":{"rgbColor":W}}}})
R.append({"updateBorders":{"range":rng(4,10,1,2),"right":{"style":"SOLID","width":3,"colorStyle":{"rgbColor":W}},"innerHorizontal":{"style":"SOLID","width":1,"colorStyle":{"rgbColor":W}}}})
json.dump(R,open('evo.json','w'),ensure_ascii=False)
print(len(json.dumps(R)))
