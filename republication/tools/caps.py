import os
D='/home/user/Vid-o/republication/legendes/'; os.makedirs(D,exist_ok=True)
C={
'01-regime':("Commente « LUNDI » si tu as déjà recommencé un régime un lundi.","Régime : tenir compte plus que la perfection.","Partage à un pote qui craque toujours le week-end.","#regime #pertedegras #seche #musculation #fitness",""),
'02-abdos-insta':("Commente « MOTIVE » ou « DÉMORALISE » : les abdos sur Insta, ça te fait quoi ?","Physique : les réseaux cachent la vraie moyenne.","Partage à un pote qui se compare trop sur Insta.","#physique #confianceensoi #transformationphysique #musculation #fitness","Sources : Fontbonne 2023 (J Clin Med, PMID 36769573)"),
'03-glucides':("Commente « GLUCIDES » avec le féculent que tu évites.","Glucides : le vrai problème, c'est lesquels.","Partage à quelqu'un qui a supprimé les féculents.","#glucides #pertedepoids #nutritionsportive #musculation #fitness","Sources : Holt 1995 (Eur J Clin Nutr, PMID 7498104), Naude 2022 (Cochrane, PMID 35088407), Fernández-Elías 2015 (Eur J Appl Physiol, PMID 25911631), Kreitzman 1992 (Am J Clin Nutr, PMID 1615908)"),
'04-5-choses':("Commente « MUSCLE » avec l'erreur que tu fais encore.","Muscle : les erreurs qui bloquent ta progression.","Enregistre la vidéo avant ta prochaine séance.","#muscle #prisedemuscle #hypertrophie #musculation #fitness",""),
'05-abdos':("Commente « ABDOS » avec le numéro que tu ajoutes.","Abdos : 5 exercices pour 5 résultats.","Enregistre la vidéo pour ta prochaine séance.","#abdos #exercicesabdos #gainage #musculation #fitness",""),
'06-tractions':("Commente « TRACTIONS » avec le numéro que tu fais.","Tractions : 5 variantes pour 5 résultats.","Partage à un pote qui n'en passe pas une.","#tractions #exercicesdos #streetworkout #musculation #fitness",""),
'07-pompes':("Commente « POMPES » avec le numéro que tu fais.","Pompes : 5 variantes pour 5 résultats.","Enregistre la vidéo pour ta séance maison.","#pompes #exercicespectoraux #entrainementmaison #musculation #fitness",""),
'08-squats':("Commente « SQUAT » avec le numéro que tu fais.","Squat : 5 variantes pour 5 résultats.","Enregistre la vidéo pour ta séance jambes.","#squat #exercicesjambes #seancejambes #musculation #fitness",""),
'09-perte-de-poids':("Commente « CHANGEMENT » si ta balance ne bouge plus.","Perte de poids : 3 erreurs qui bloquent.","Abonne-toi pour la suite.","#pertedepoids #pertedegras #deficitcalorique #musculation #fitness",""),
}
for k,(a,b,c,h,s) in C.items():
    open(D+k+'.txt','w').write('\n\n'.join(x for x in (a,b,c,s,h) if x)+'\n')
