# Production du PDF

## Gabarit
Partir de `assets/gabarit.html` (numéro « Mercredi · Monde » validé, 4 pages, photos remplacées par des emplacements) : reprendre ses classes CSS (`.page`, `.masthead`, `.day`, `.chapo`, `.box olive|terra|saf|cream`, `.cols`, `.photo`, `.credit`, `.quote`, `.grid3`, `.card`, `table.cmp`, `.quiz`, `.src`, `.footer`) et la structure de la page 1. Remplacer « Le Garde-manger » et la devise par le nom et la devise des réglages. Le gabarit montre la rubrique « Monde » (fiches produits en grille, tableau des saveurs) : pour les autres rubriques, garder la charte graphique mais changer la structure (carte d'identité et monographie pour « Produit », étapes numérotées pour « Fabrication », tableau comparatif pour « Comparatif », grille de notation pour « Dégustation »...), pour que les rubriques ne se ressemblent pas.

Chaque page est une `section.page` de 210 x 297 mm (`@page { size: A4; margin: 0 }`), pied de page en position absolue.

Polices : vérifier `fc-list | grep -iE "lora|inter"`. Si absentes, ajouter dans le `<head>` :
`<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">` et attendre le chargement avant l'export ; à défaut, Georgia et Arial.

## Photos (2 ou 3)
1. WebFetch sur `https://unsplash.com/s/photos/<mot-clé-en-anglais>` en demandant les URL `images.unsplash.com/photo-...`, les auteurs et la description. Ignorer `plus.unsplash.com` (payant). Essayer plusieurs mots-clés si la page revient vide.
2. Télécharger : `curl -s -o x.jpg "https://images.unsplash.com/photo-<id>?w=900&q=75&fm=jpg"`.
3. Faire une planche contact (Pillow) et la regarder avec Read : garder seulement les photos qui montrent vraiment le produit ou le plat.
4. Recadrer au ratio voulu (Pillow), encoder en base64, intégrer en `data:image/jpeg;base64,...`.
5. Crédit sous chaque photo : « <légende>. Photo : <auteur>, licence Unsplash. »
Wikimedia est souvent bloqué depuis le cloud : ne pas insister. Sans photo pertinente, remplacer par des schémas.

## Schémas SVG (au moins 2)
SVG inline faits main, `viewBox` + `width="100%"`, `font-family="Inter"`, couleurs de la palette : process étape par étape, roue aromatique, carte d'origine, échelle de prix, carte de découpe, tableau comparatif visuel. Vérifier qu'aucun texte n'est coupé ni ne chevauche une forme.

## Export et contrôle
`scripts/build_pdf.py <html> <pdf> "<titre>"` :
- exporte avec Playwright (Chromium, `print_background`, A4, marges 0) ;
- affiche pour chaque page l'espace libre au-dessus du pied de page (en px ; négatif ou proche de 0 = débordement) ;
- fixe `/Title` et `DisplayDocTitle=true` avec pikepdf.

Puis `pdftoppm -r 80 -png <pdf> pg` et regarder chaque page avec Read. Corriger débordements, chevauchements, textes coupés dans les SVG, et pages à moitié vides (plus de ~40 mm libres en bas : agrandir une photo ou ajouter un encadré utile, jamais du remplissage creux). Refaire l'export jusqu'à un rendu propre. Vérifier qu'aucun tiret cadratin ne traîne : `grep -c "$(printf '\u2014')" fichier.html` (caractère U+2014) doit renvoyer 0.

## Nom du fichier
« <Nom>_<Jour>_<Thème court>_N<xx>.pdf » : le même texte dans `<title>`, dans `/Title`, et comme nom de la pièce jointe.
