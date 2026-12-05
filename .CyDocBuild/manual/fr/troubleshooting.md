---
id: troubleshooting
title: Résoudre un problème de projet
description: Partir du symptôme, vérifier une cause et constater le résultat.
section: Bien démarrer
order: 35
parent: overview
sourceRevision: 1
previous: settings#windows
next: reader#open
---

## Choisir le symptôme {#start}

Conservez le travail non enregistré avant de modifier les réglages. Vérifiez le chemin réel du projet, la cible et le message de sortie ; un outil absent n’est pas un résultat vide.

| Symptôme | Vérification et solution | Résultat attendu |
| --- | --- | --- |
| Texte coloré mais types inconnus | [Vérifier serveur et contexte de compilation](doc:languages#services) ; pour Unreal, inclure les en-têtes générés et les vraies commandes UBT | Définitions/diagnostics proviennent du service configuré |
| Aucun résultat de recherche | Vérifier périmètre, filtres, casse et regex ; essayer un texte littéral distinctif | Un résultat ouvre sa position source |
| Compilation impossible à lancer | Choisir une cible/configuration réelle et installer son compilateur ; lire la [sortie des outils](doc:build#output) | La commande démarre et son résultat est visible |
| Aide ou média absent | Garder tout Documentation/ ; effacer les filtres du lecteur | Pages, deux langues et images locales s’ouvrent |
| Texte non enregistré ou conflit disque | Utiliser la [récupération](doc:recovery#recover), comparer avant de sauvegarder | Le texte voulu est enregistré sans écrasement inaperçu |

## Distinguer apparence et compréhension {#code-services}

```diagram
{"type":"flow","title":"Couleurs ou sémantique ?","description":"Coloration et compréhension du code ont des prérequis distincts.","nodes":[{"id":"0","label":"Texte coloré","x":0,"y":0},{"id":"1","label":"Besoin de définitions ou complétion ?","x":240,"y":0},{"id":"2","label":"Vérifier le contexte et le serveur de langage","x":480,"y":0},{"id":"3","label":"Choisir le mode de coloration","x":480,"y":180}],"edges":[{"from":"0","to":"1"},{"from":"1","to":"2","label":"Oui"},{"from":"1","to":"3","label":"Non"}]}
```

La coloration Zig/ZON n’installe ni ZLS, ni compilateur, ni analyse sémantique Zig. Les couleurs ne prouvent pas qu’un index existe.

## Signaler un problème utile {#report}

Notez version, type de projet, outil choisi, erreur exacte et étapes courtes de reproduction. Retirez jetons, descripteurs privés et sources confidentielles avant de partager le signalement.


## Installation et mises à jour {#updates}

En cas d’échec, gardez les journaux et vérifiez la version et le dossier enregistrés. Une vérification annulée ou en erreur ne signifie pas que l’application est à jour. Utilisez le [parcours CyInstaller](doc:cyinstaller#updates) et conservez vos données avant toute réparation.
