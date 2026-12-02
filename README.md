# Le Garde-manger : newsletter gastronomie quotidienne pour Claude

Un skill Claude qui écrit chaque matin une newsletter gastronomie, l'envoie par email avec un PDF illustré de 3 à 4 pages, et l'archive dans une base Notion.

- **Une rubrique par jour** (modifiables au setup) : Lundi produit à la loupe, Mardi fabrication, Mercredi garde-manger du monde, Jeudi technique, Vendredi comparatif, Samedi atelier dégustation, Dimanche récap avec quiz.
- **Un PDF soigné** : photos libres de droits créditées, schémas faits main, encadrés « Reconnaître la qualité », « Accords », « Où l'acheter » avec adresses vérifiées dans votre ville, vrai/faux.
- **Des faits vérifiés** : chiffres, prix et adresses recherchés sur le web, 3 à 5 sources citées.
- **Une mémoire dans Notion** : une page « Charte et réglages » que vous pouvez modifier, et une base d'archives (une fiche par numéro avec le PDF) qui évite toute répétition.

## Prérequis

Dans Claude (claude.ai ou l'app), connectés à votre compte :
1. Le connecteur **Gmail** (envoi d'emails).
2. Le connecteur **Notion** (accès à la page où ranger la newsletter).
3. La recherche web activée.

## Installation

1. Téléchargez `garde-manger-newsletter.skill` depuis ce dépôt (bouton « Download raw file »).
2. Dans Claude, ajoutez-le comme skill (Réglages > Capacités > Skills, si votre organisation le permet), ou glissez le fichier dans une conversation.
3. Créez dans Notion une page vide (par exemple « Cuisine ») et copiez son lien.

## Premier lancement

Dans une nouvelle conversation, écrivez : **« Installe ma newsletter gastronomie »**.

Claude vous demande :
- le lien de votre page Notion ;
- l'adresse email qui recevra la newsletter ;
- le nom de la newsletter (« Le Garde-manger » par défaut) ;
- les rubriques jour par jour (garder, renommer, remplacer ou supprimer chacune) ;
- votre ville pour les adresses, l'heure d'envoi, votre niveau et le style des accords vin.

Il crée ensuite la page de charte et la base d'archives dans Notion, envoie un premier numéro test, et vous propose de programmer l'envoi quotidien.

## Au quotidien

La tâche planifiée appelle le skill chaque matin. Pour changer le ton, une rubrique ou la réserve de sujets, modifiez simplement la page « Charte et réglages » dans Notion : elle prime sur le skill.

Pour un numéro à la demande : « Envoie le numéro du jour de ma newsletter gastronomie ».

## Contenu du dépôt

```
garde-manger-newsletter/
  SKILL.md                      instructions : modes Setup et Édition du jour
  references/charte-type.md     modèle de charte (grille, encadrés, règles, format)
  references/notion-structure.md  schéma de la base, vues, fiche d'un numéro
  references/production-pdf.md  mise en page, photos, schémas, contrôles
  assets/gabarit.html           gabarit HTML d'un numéro validé
  scripts/build_pdf.py          export PDF A4 + contrôle de mise en page
garde-manger-newsletter.skill   le même dossier, prêt à installer
```
