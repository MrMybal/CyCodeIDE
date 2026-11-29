---
id: tour
title: Se repérer dans l’interface
description: Repérez l’arbre du projet, l’éditeur et les fenêtres d’outils.
section: Bien démarrer
order: 20
parent: overview
previous: quickstart#first-work
next: settings#appearance
sourceRevision: 6
---

## Plan de l’interface {#interface}

Le schéma suivant situe les zones principales. Il s’agit d’un plan explicatif, pas d’une capture de l’application. Agrandissez une image dans cette fenêtre, puis appuyez sur Échap pour la réduire.

```image
{"id":"interface-image","src":"assets/interface-fr.svg","alt":"Arbre du projet, éditeur et fenêtres d’outils de CyCode","controls":"minimal"}
```

```gallery
{"id":"interface-gallery","controls":"minimal","items":[{"type":"image","src":"assets/interface-fr.svg","alt":"Plan de l’interface","description":"Repérez les fichiers du projet, l’éditeur, les diagnostics et la sortie."},{"type":"image","src":"assets/app-logo.png","alt":"Logo CyCode","description":"Le logo de l’application."}]}
```

## Aide et navigation {#help-flow}

Ctrl+F1 ouvre ce manuel ; Maj+F1 ouvre l’aide de l’outil courant. F1 ouvre également l’aide avec les profils Rider et Visual Studio. Le profil VS Code conserve F1 pour sa palette d’actions.

La recherche en haut du manuel retrouve les pages, exemples et opérations d’API. Ctrl+K ouvre sa boîte de recherche. Développez les rubriques latérales pour accéder aux sous-pages. Le changement de langue conserve la page et la section explicite. Les positions de lecture sont conservées lorsque le stockage du navigateur est disponible.

Voir [les contrôles du lecteur](doc:reader#navigate) pour recherche locale, langues et notes personnelles.

## Suivre un cycle de travail {#working-cycle}

```graph
{"id":"project-workflow","description":"Suivre une tâche du projet puis revenir à l’édition grâce aux diagnostics.","nodes":[{"id":"open","title":"Ouvrir","x":0,"y":0,"inputs":[{"id":"in","label":"Départ","type":"exec"}],"outputs":[{"id":"out","label":"Suite","type":"exec"}],"link":"doc:quickstart#first-work"},{"id":"edit","title":"Modifier et enregistrer","x":260,"y":0,"inputs":[{"id":"in","label":"Départ","type":"exec"}],"outputs":[{"id":"out","label":"Suite","type":"exec"}],"link":"doc:editing#documents"},{"id":"find","title":"Rechercher le code associé","x":520,"y":0,"inputs":[{"id":"in","label":"Départ","type":"exec"}],"outputs":[{"id":"out","label":"Suite","type":"exec"}],"link":"doc:search#find"},{"id":"build","title":"Configurer / compiler","x":780,"y":0,"inputs":[{"id":"in","label":"Départ","type":"exec"}],"outputs":[{"id":"out","label":"Suite","type":"exec"}],"link":"doc:projects#projects"},{"id":"problems","title":"Lire les diagnostics","x":1040,"y":0,"inputs":[{"id":"in","label":"Départ","type":"exec"}],"outputs":[{"id":"out","label":"Suite","type":"exec"}],"link":"doc:diagnostics#problems"}],"links":[{"from":["open","out"],"to":["edit","in"]},{"from":["edit","out"],"to":["find","in"]},{"from":["find","out"],"to":["build","in"]},{"from":["build","out"],"to":["problems","in"]},{"from":["problems","out"],"to":["edit","in"]}]}
```
