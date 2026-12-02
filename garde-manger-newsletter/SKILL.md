---
name: garde-manger-newsletter
description: Newsletter gastronomie quotidienne (type « Le Garde-manger ») envoyée par Gmail avec un PDF illustré de 3 à 4 pages, et archivée dans une base Notion. Deux modes. « Setup » (première utilisation, ou quand l'utilisateur dit « installe / configure ma newsletter gastronomie ») : questions de réglage, création de la page de charte et de la base d'archives Notion, numéro test, proposition de tâche planifiée. « Édition du jour » (chaque matin, ou « envoie le numéro du jour ») : rédige, met en page, envoie et archive le numéro selon la charte Notion.
---

# Newsletter gastronomie : setup et édition quotidienne

Ce skill reproduit une newsletter gastronomie quotidienne : une rubrique par jour de la semaine, un PDF A4 soigné (photos, schémas SVG), un email court, et une fiche d'archive par numéro dans Notion. Toute la mémoire (réglages, charte, historique) vit dans Notion : rien n'est stocké ailleurs.

Règle typographique absolue, partout (PDF, email, Notion) : jamais de tiret cadratin. Utiliser « - » ou « : ».

## Choisir le mode

- Aucune page « Charte et réglages » de cette newsletter n'existe encore dans Notion, ou l'utilisateur demande d'installer, configurer ou reconfigurer : **mode Setup**.
- Sinon, ou si le prompt dit « Édition du jour » : **mode Édition du jour**. Le prompt de la tâche planifiée donne l'URL de la page « Charte et réglages » ; à défaut, la chercher dans Notion par son titre.

## Prérequis à vérifier d'abord (les deux modes)

1. Connecteur **Gmail** avec l'envoi de message (outil du type `send_message`) et la recherche (`search_threads`).
2. Connecteur **Notion** : fetch, création de base, création de pages, mise à jour de data source, création de vue, upload de fichier (`notion-create-file-upload`).
3. Recherche web (WebSearch, WebFetch) et un shell avec Python, Playwright/Chromium, `pdftoppm`, `pikepdf`, `Pillow` (installer ce qui manque avec pip).

Charger les outils différés avec ToolSearch. S'il manque Gmail ou Notion, le dire clairement et indiquer quel connecteur ajouter ; ne pas improviser une autre voie d'envoi.

---

## Mode Setup

### 1. Questions de réglage

Poser les questions avec l'outil de questions si disponible (sinon en texte), une ou deux à la fois, toujours avec une valeur recommandée :

1. **Page Notion** : le lien de la page sous laquelle tout sera créé (ex. « Cuisine »). La fetcher pour vérifier l'accès.
2. **Email destinataire** de la newsletter.
3. **Nom de la newsletter** : « Le Garde-manger » par défaut (devise : « Connaître, choisir, goûter »), ou un nom à lui.
4. **Rubriques, jour par jour** : présenter la grille par défaut de `references/charte-type.md` (Lundi Produit, Mardi Fabrication, Mercredi Monde, Jeudi Technique, Vendredi Comparatif, Samedi Dégustation, Dimanche Récap). Pour chaque jour : garder, renommer, remplacer par une autre rubrique (la décrire en une phrase avec sa structure) ou supprimer (pas d'envoi ce jour-là). Vérifier que deux rubriques gardées n'ont pas la même structure.
5. **Ville** des adresses « Où l'acheter » (Paris par défaut).
6. **Heure d'envoi** et fuseau (7h30, Europe/Paris par défaut).
7. **Niveau du lecteur** : curieux, amateur éclairé (défaut), visant le niveau expert.
8. **Accords vin** : génériques (défaut), ou reliés à sa propre newsletter vin (demander alors le lien de sa base Notion d'archives vin ou du document qui liste les vins étudiés).

### 2. Créer la structure Notion

Suivre `references/notion-structure.md` :
1. Sous la page donnée, créer la page **« <Nom> - Charte et réglages »** remplie à partir de `references/charte-type.md` et des réponses (réglages, grille retenue, encadrés, règles, format, réserve de sujets par rubrique). Elle prime sur ce skill en cas d'écart : l'utilisateur pourra la modifier à la main.
2. Créer la base **« <Nom> - Archives »** avec exactement le schéma décrit (les options de Rubrique = ses rubriques), puis les vues Galerie, Par rubrique, Tableau complet.
3. Noter les URL de la page de charte et de la data source de la base dans la section « Réglages » de la charte.

### 3. Numéro test

Exécuter le **mode Édition du jour** pour la rubrique du jour (si le jour est supprimé, prendre la prochaine rubrique active et le signaler). Il est numéroté N°01. Cela valide recherche, PDF, Gmail et Notion.

### 4. Proposer la tâche planifiée

Proposer (ne pas créer d'office) une tâche planifiée quotidienne à l'heure choisie, avec ce prompt autonome :

> Utilise le skill garde-manger-newsletter en mode « Édition du jour ». Page « Charte et réglages » : <URL>. Travaille sans poser de question : personne n'est là pour répondre. Envoie le numéro, archive-le dans Notion, et préviens-moi seulement en cas d'échec.

Si l'utilisateur accepte, la créer avec l'outil de tâches planifiées de la session (minute décalée de l'heure pile pour éviter la congestion, fuseau explicite).

---

## Mode Édition du jour

### 1. Contexte
- Date et jour de la semaine dans le fuseau des réglages (`TZ=<fuseau> date`).
- Fetcher la page « Charte et réglages » : réglages, grille, encadrés, format, réserve de sujets. Si le jour n'a pas de rubrique : ne rien envoyer, terminer par « Pas d'envoi aujourd'hui ».
- Interroger la base d'archives : dernier N° (faire +1 ; N°01 si vide), sujets, produits, notions et adresses déjà traités (ne rien répéter), séries en cours (1/3, 2/3, 3/3).
- **Garde-fou** : si une fiche a déjà été créée aujourd'hui dans la base, ou si Gmail montre un numéro de cette newsletter envoyé aujourd'hui (`subject:"<Nom>" newer_than:1d`), ne rien envoyer.
- Si les accords vin sont reliés à une newsletter vin, lire la liste des vins déjà étudiés.

### 2. Choisir le sujet
Puiser dans la réserve de la rubrique ou choisir librement un sujet pertinent : saison (le lundi), équilibre géographique (environ 50 % France, 25 % Europe, 25 % monde sur la durée), pas de doublon. Un sujet trop vaste devient une série dans la même rubrique sur des semaines consécutives. Retirer le sujet choisi de la réserve dans la charte une fois l'envoi réussi.

### 3. Rechercher et vérifier
Chiffres, dates, prix, réglementations, adresses (encore ouvertes ? horaires ?) vérifiés par recherche web. 3 à 5 sources sérieuses, citées entre crochets. En cas de doute : formuler prudemment (« ordre de grandeur », « en projet ») ou ne pas citer. Aucun fait inventé.

### 4. Rédiger et produire le PDF
Suivre la charte (structure de la rubrique, encadrés fixes) et `references/production-pdf.md` (gabarit `assets/gabarit.html`, photos Unsplash, schémas SVG, contrôle visuel, script `scripts/build_pdf.py`). Lundi à samedi : 3 à 4 pages, 700 à 900 mots. Dimanche (récap) : 4 à 6 pages.

### 5. Envoyer l'email
- Objet : « <Nom> · <Jour> · <Sujet> (N°<xx>) ».
- htmlBody autonome, styles inline (Georgia titres, Arial texte, max-width 600px) : petite ligne « <Nom> · N°xx · <Rubrique> », titre, chapô, encadré vert « À retenir » (4 à 6 points fidèles au contenu, ils servent au récap du dimanche), encadré jaune « Le produit et la bonne adresse », « Le numéro complet est en pièce jointe (PDF) », « Demain : ... ». Plus un `body` texte brut équivalent.
- Pièce jointe : référence de fichier `sha256:<hash minuscule>:<chemin absolu du PDF>`, filename = nom du PDF, mimeType `application/pdf`.
- Si l'envoi avec pièce jointe échoue : renvoyer sans pièce jointe avec l'intégralité du texte dans le htmlBody, et le signaler.

### 6. Archiver dans Notion (après l'envoi réussi)
Suivre la section « Fiche d'un numéro » de `references/notion-structure.md` : options manquantes ajoutées sans supprimer les existantes, upload du PDF, fiche avec propriétés et contenu. Si l'archivage échoue, ne pas renvoyer l'email : le signaler.

### 7. Fin
Résumé d'une ou deux lignes : numéro, rubrique, sujet, statut de l'envoi, statut de l'archivage. En exécution planifiée, notifier l'utilisateur seulement en cas d'échec ou de blocage.
