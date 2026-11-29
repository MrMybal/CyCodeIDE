---
id: quickstart
title: Ouvrir votre premier projet
description: Ouvrir un vrai projet, enregistrer une modification et rechercher le texte associé.
section: Bien démarrer
order: 10
parent: overview
sourceRevision: 3
previous: overview#getting-started
next: tour#interface
---

## Première modification utile {#first-work}

Objectif : ouvrir un projet existant et enregistrer une petite modification. Il vous faut l’application complète et un projet accessible en écriture. Un compilateur n’est nécessaire que pour l’étape de compilation suivante.

```steps
{"items":[{"title":"Ouvrir la bonne racine","body":"Ouvrez un dossier depuis Fichier, ou choisissez une solution (.sln) / un projet Unreal (.uproject). Choisissez le projet source plutôt qu’un dossier de compilation.","result":"Projet affiche l’espace de travail choisi.","troubleshooting":"Si des entrées générées manquent, consultez le guide Unreal ; elles ne sont pas forcément des fichiers physiques supprimés."},{"title":"Ouvrir un document","body":"Sélectionnez un fichier source dans Projet. Ctrl+clic ouvre un onglet supplémentaire. Le document actif doit être visible dans l’éditeur.","result":"Le texte apparaît avec un mode de coloration adapté au chemin.","troubleshooting":"Les couleurs seules ne prouvent pas que les services de langage sont prêts."},{"title":"Modifier et enregistrer","body":"Faites une petite modification, puis Ctrl+S. Lisez les éventuelles demandes de résolution de conflit disque ou d’enregistrement sous un autre nom.","result":"L’indicateur de modification disparaît après une sauvegarde réussie.","troubleshooting":"Conservez vos modifications si l’enregistrement échoue ; voir la [récupération](doc:recovery#recover)."},{"title":"Rechercher le texte associé","body":"Utilisez Ctrl+F pour ce document ou Ctrl+Maj+F pour le texte de l’espace de travail. Sélectionnez un résultat pour l’examiner.","result":"La recherche du document reste près de celui-ci ; les résultats globaux indiquent un emplacement et un aperçu.","troubleshooting":"Sans résultat, vérifiez le périmètre, les filtres de fichiers et les options casse/regex."}]}
```

Pour continuer, sélectionnez une cible/configuration dans les [outils de projet](doc:projects#projects) ; configurez les [services de langage](doc:languages#services) pour l’assistance sémantique.

## Fermer sans perdre le travail {#close}

Lisez Enregistrer / Abandonner / Annuler avant de fermer. Annuler laisse l’espace de travail ouvert. Fermer un onglet ne supprime pas son fichier. La restauration de session ne rétablit ni terminaux actifs, ni débogueurs, ni historique Undo complet.
