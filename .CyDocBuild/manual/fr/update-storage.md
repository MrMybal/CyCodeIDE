---
id: update-storage
title: Téléchargements, stockage et historique des mises à jour
description: Reprendre un téléchargement, examiner les données conservées et interpréter les reçus.
section: Travailler dans CyCode
parent: updates
order: 291
sourceRevision: 6
---

## Téléchargements {#downloads}

Utilisez la fenêtre CyInstaller pour télécharger et vérifier. Un payload partiel
n’est pas une mise à jour installée. Les signatures/empreintes invalides restent
des erreurs ; l’IDE ne les contourne pas et n’extrait pas lui-même une release.

## Stockage du moteur {#storage}

CyInstaller possède les caches de mise à jour et la version précédente. Utilisez
ses outils de maintenance ; ne déplacez/supprimez pas ses reçus et n’importez pas
l’état arbitraire d’un ancien updater. Préférences, assistant et projets restent
hors du payload. La désinstallation normale conserve configuration/données ;
gardez une sauvegarde avant un nettoyage explicite.

## Résultats et historique {#history}

Le panneau montre le dernier résultat du moteur, avec indication hors ligne/cache.
Une erreur efface l’ancienne observation de recherche. Les journaux décrivent des
opérations passées, sans prouver l’intégrité actuelle des fichiers. Utilisez la
vérification/réparation CyInstaller si nécessaire.
