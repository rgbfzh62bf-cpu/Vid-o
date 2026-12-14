"""Écrit compositions/captions.html à partir de mots horodatés.
Usage : python3 tools/make_captions.py            -> temps estimés depuis le script (pré-montage)
        python3 tools/make_captions.py words.json  -> [{"text","start","end"}] issus de la transcription du montage final
"""
import json, re, sys, pathlib
P = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = [  # (début, fin, texte) — estimations avant tournage
 (0.2, 4.8, "Tu manges sûrement pas assez de protéines. Et je vais te donner le chiffre exact."),
 (5.0, 18.0, "Si tu fais du sport et que tu veux prendre du muscle, vise environ 1,6 gramme de protéines par kilo de poids de corps, par jour. Tu fais 70 kilos ? Ça fait à peu près 110 grammes."),
 (18.0, 25.6, "Quelqu'un qui ne fait pas de sport a besoin d'environ 0,8 gramme par kilo, juste pour entretenir son corps. Donc à 70 kilos, c'est à peu près 58 grammes. Toi qui t'entraînes, c'est presque le double."),
 (25.6, 40.0, "Concrètement, 110 grammes, c'est quoi ? Trois œufs le matin, un blanc de poulet le midi, un skyr au goûter et un pavé de poisson le soir. Et le plus simple : mets une source de protéines à chaque repas."),
 (40.0, 47.0, "Et non, la whey n'est pas obligatoire. C'est juste de la protéine en poudre, pratique quand tu manques de temps."),
 (47.0, 52.0, "Calcule ton chiffre en commentaire, et abonne-toi : demain, on parle entraînement."),
]
KEY = {"1,6","110","0,8","58","double","protéines","muscle","whey","obligatoire","œufs","poulet","skyr","poisson","repas","abonne-toi","commentaire","70"}
def est():
    out=[]
    for a,b,t in SECTIONS:
        ws=t.split(); w=[len(x)+2 for x in ws]; tot=sum(w); c=a
        for x,l in zip(ws,w):
            d=(b-a-0.2)*l/tot; out.append({"text":x,"start":round(c,3),"end":round(c+d*0.92,3)}); c+=d
    return out
words = json.load(open(sys.argv[1])) if len(sys.argv)>1 else est()
groups=[]; cur=[]
for i,w in enumerate(words):
    cur.append(i)
    nxt = words[i+1]["start"] if i+1<len(words) else 1e9
    if len(cur)>=3 or re.search(r"[.?!:,]$",w["text"]) or nxt-w["end"]>=0.15:
        groups.append(cur); cur=[]
if cur: groups.append(cur)
G=[]
for gi,g in enumerate(groups):
    ns = words[groups[gi+1][0]]["start"] if gi+1<len(groups) else 1e9
    G.append({"s":words[g[0]]["start"],"e":round(min(words[g[-1]]["end"]+0.4,ns-0.03),3),
              "w":[[re.sub(r"[.,:;]$","",words[i]["text"]).upper(),words[i]["start"],words[i]["end"],
                    int(any(re.sub(r"[^\w,'-]","",x).strip(",") in KEY for x in words[i]["text"].lower().split()))] for i in g]})
tpl=(P/"tools/captions.tpl.html").read_text()
(P/"compositions/captions.html").write_text(tpl.replace("/*GROUPS*/[]",json.dumps(G,ensure_ascii=False)))
print(len(words),"mots,",len(G),"groupes, fin",words[-1]["end"])
