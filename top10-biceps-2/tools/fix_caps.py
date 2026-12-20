# corrections sous-titres après timing.py (erreurs de transcription)
f='/home/user/Vid-o/top10-biceps-2/compositions/overlay.html'; s=open(f).read()
for a,b in [('"traitement des 10"','"classement des 10"'),('"Tes avants bras"','"Tes avant-bras"'),('"mets ton dos,"','"mais ton dos,"'),('["1.",','["Numéro 1.",'),('"sens-bra et"','"séance bras et"'),
            ('"3 exercices là,"','"trois exercices-là,"'),('"clairement sous"','"clairement"'),('["côté.",','["sous-coté.",'),('"Numéro 9 le"','"Numéro 9, le"')]:
    if a in s: s=s.replace(a,b)
    else: print('absent:',a)
open(f,'w').write(s)
