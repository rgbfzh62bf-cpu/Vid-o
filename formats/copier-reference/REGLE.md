# Règle « Copier une vidéo de référence » (user, 05/12/2026)
Déclencheur : user dépose une vidéo de réf dans le Drive et demande de « reprendre les critères de viralité ».

1. Télécharger la réf (Drive) → `raw/` (ignoré git). Planches 1 i/s + transcription mots (faster-whisper) + détection des coupes.
2. Relever À L'IDENTIQUE : titre (texte, police, place), sous-titres (style, nb de mots/écran, position), images/illustrations (type, place, animation), format (ratio, cadrage, fond, tenue, gestuelle), rythme des rushs (coupe tous les combien), structure (hook, ordre, CTA milieu/fin).
3. Écrire `formats/<format>/DA.md` (DA figée, réutilisable).
4. Réadapter le script À LA MANIÈRE DU USER (coach force athlé, tutoiement, @alexisblq_coaching) : même structure, même nb de mots par phrase, JAMAIS une phrase copiée. Ajouter un guide de tournage (cadrage, fond, tenue, pauses 2 s, regard caméra).
5. Au retour du rush : monter avec la même DA, puis rendu CÔTE À CÔTE réf | version user (`formats/top-10/side_by_side.sh`) pour comparer, corriger les écarts, livrer la meilleure version.
6. Règles montage : voir CLAUDE.md § Règles montage (zéro blanc > 0,12 s, zéro regard hors caméra via mesure du regard + L/J-cuts, jamais de mot coupé ni d image figée).

## Méthode de tournage (user, 05/12) — à rappeler avec chaque script
- Lire la phrase → regarder la caméra → attendre 1 s → dire la phrase → rester 1 s les yeux dans la caméra → seulement ensuite relire.
- 3 s minimum entre les phrases. Phrase ratée : la redire en entier.
