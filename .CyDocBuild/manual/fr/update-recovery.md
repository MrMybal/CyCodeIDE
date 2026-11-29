---
id: update-recovery
title: Récupérer une mise à jour interrompue
description: Suivez les instructions conservées pour une installation portable.
section: Travailler dans CyCode
parent: updates
order: 317
sourceRevision: 6
---

## Récupération au démarrage {#recover}

Le démarrage géré appelle `startup` du moteur installé. Le code 103 ouvre la
récupération CyInstaller, puis l’IDE ferme normalement sans confirmer ce démarrage.
Un espace de travail initialisé sainement appelle `confirm` hors du rendu. Un
moteur/reçu absent ou corrompu nécessite une réparation ou un setup vérifié.
Conservez les sauvegardes des données utilisateur.

## Restauration et relance {#restore}

CyInstaller gère le retour arrière et la relance. Enregistrez avant d’accepter la
fermeture ; Plus tard laisse l’IDE ouvert. Si l’application ne ferme pas, l’opération
signale cet état sans arrêt forcé. L’IDE reconnaît `--cy-updated-from` comme donnée
du cycle de vie, sans ouvrir le numéro de version comme projet.
