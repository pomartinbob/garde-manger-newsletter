# Structure Notion

Tout est créé sous la page que l'utilisateur donne au setup. Fetcher cette page d'abord (accès, ID).

## 1. Page « <Nom> - Charte et réglages »
Page enfant de la page donnée, icône 📜. Contenu : `references/charte-type.md` rempli avec les réponses du setup. C'est la mémoire éditoriale : le mode Édition la relit à chaque numéro.

## 2. Base « <Nom> - Archives »
Base pleine page, enfant de la page donnée, icône 🧺, description : « Une fiche par numéro de la newsletter : PDF, résumé et métadonnées pour retrouver un produit, une famille, une cuisine, une technique ou une adresse. »

Colonnes, et seulement elles (ne jamais en ajouter d'autres) :

| Colonne | Type | Options initiales |
|---|---|---|
| Titre | title | |
| N° | number | |
| Rubrique | select | une option par rubrique active, au format « <Jour> · <Thème court> » (défaut : Lundi · Produit, Mardi · Fabrication, Mercredi · Monde, Jeudi · Technique, Vendredi · Comparatif, Samedi · Dégustation, Dimanche · Récap) |
| Sujet | rich text | |
| Produits | multi_select | vide |
| Famille | multi_select | Épices et aromates, Fromages, Charcuterie, Viandes, Produits de la mer, Fruits et légumes, Huiles et condiments, Cacao et chocolat, Fruits secs, Épicerie du monde, Technique |
| Pays | multi_select | France |
| Région | multi_select | vide |
| Notions clés | multi_select | Quiz |
| Adresses | rich text | |
| PDF | files | |

Si l'outil de création de base accepte du DDL SQL, l'équivalent est :
`"Titre" TITLE, "N°" NUMBER, "Rubrique" SELECT(...), "Sujet" RICH_TEXT, "Produits" MULTI_SELECT(), "Famille" MULTI_SELECT(...), "Pays" MULTI_SELECT('France':blue), "Région" MULTI_SELECT(), "Notions clés" MULTI_SELECT('Quiz':gray), "Adresses" RICH_TEXT, "PDF" FILES`

Couleurs suggérées pour Rubrique : Lundi orange, Mardi brown, Mercredi purple, Jeudi blue, Vendredi green, Samedi red, Dimanche gray.

Mise en page des fiches (si l'outil le permet) : Rubrique et Produits épinglés sous le titre, autres propriétés en barre latérale, pleine largeur.

Vues à créer :
1. **Galerie** : cartes avec aperçu du contenu de la page (le PDF), tri par N° décroissant.
2. **Par rubrique** : tableau groupé par Rubrique, tri par N° décroissant.
3. **Tableau complet** : toutes les colonnes, tri par N° décroissant.

Après création, fetcher la base pour récupérer l'URL `collection://...` de la data source et l'écrire dans les Réglages de la charte.

## 3. Fiche d'un numéro (mode Édition, après l'envoi)

1. **Options** : fetcher la data source. Si une valeur de Produits, Famille, Pays, Région ou Notions clés n'existe pas, l'ajouter par mise à jour du schéma (`ALTER COLUMN "<colonne>" SET MULTI_SELECT(...)`) en relistant TOUTES les options existantes avec leurs couleurs, plus la nouvelle : les options omises seraient supprimées.
2. **PDF** : `notion-create-file-upload` avec filename = nom du PDF, puis en shell :
   `curl -s -X POST "<upload_url>" -H "authorization: <upload_headers.authorization>" -F "file=@<chemin du PDF>;type=application/pdf"` ; vérifier `"status":"uploaded"`. Créer la fiche dans l'heure.
3. **Fiche** : création de page avec parent = data source de la base, icône 🧺, création synchrone. Propriétés :
   - Titre : « N°<xx> · <Thème court> : <sujet> » (ex. « N°01 · Produit : le safran, l'or rouge qui se mérite »).
   - N° (nombre), Rubrique (option exacte).
   - Sujet : une ligne de mots-clés du contenu.
   - Produits, Famille, Pays, Région, Notions clés : tableaux JSON. 3 à 6 notions. Le récap : ajouter « Quiz » et reprendre produits et familles de la semaine.
   - Adresses : adresses et site en ligne cités dans « Où l'acheter », sur une ligne.
   - PDF : `[{"type":"file_upload","file_upload":{"id":"<file_upload_id>"}}]`.
   Contenu de la page :
   ```
   <pdf source="file-upload://<file_upload_id>" />

   > <chapô>

   ## À retenir
   - <mêmes puces que l'email>

   ## Où l'acheter
   <callout icon="🧺">
   <prix juste>
   **<Adresse 1>** : <adresse, horaires, ce qu'on y trouve>
   **<Adresse 2>** : ...
   **En ligne** : ...
   </callout>
   ```
4. Mettre à jour la réserve de sujets de la charte (retirer le sujet traité ; noter la suite d'une série).
