---
id: updates
title: Mettre à jour l’application
description: Consultez les versions, téléchargez une mise à jour et choisissez son installation.
section: Bien démarrer
order: 290
parent: overview
sourceRevision: 8
---

## Mises à jour gérées {#updates}

Ouvrez **Affichage → Mises à jour de l’application**, puis **Ouvrir la fenêtre de
mise à jour CyInstaller**. Le moteur gère versions/canaux, notes, Plus tard/Ignorer,
téléchargements, vérification SHA-256, installation et retour arrière. Ouvrir sa fenêtre laisse
l’IDE ouvert. Une mise à jour acceptée demande la fermeture normale : enregistrez,
abandonnez ou annulez avec les dialogues habituels. Les autres instances doivent
fermer normalement ; le manifeste n’autorise aucun arrêt forcé.
Les recherches manuelles omettent `--auto`, celles du démarrage l’utilisent.
Une recherche échouée/annulée est une erreur, jamais « à jour ». Les résultats
hors ligne/en cache sont indiqués.

## Première migration Windows {#windows-installation}

L’updater publié en 0.2.5 ne lit pas le nouveau protocole. Obtenez le setup hors ligne
vérifié. Sa destination normale est `%LOCALAPPDATA%/Programs/CyCodeIDE` ; choisissez
un autre dossier si nécessaire avec les droits requis. Avant setup, sauvegardez
l’ancienne configuration et les données hors du dossier programme, fermez ses
processus et utilisez sa désinstallation/migration vérifiée pour libérer la cible.
N’ajoutez pas de suffixe d’installeur et ne supprimez pas de fichiers non identifiés
pour contourner un dossier occupé. Gardez les projets à leurs emplacements actuels.
Setup laisse l’IDE fermé par défaut. Le script facultatif
`app/scripts/migrate_cyinstaller_state.py` affiche un plan ; la copie exige
`--apply --confirm-apps-closed`, une nouvelle sauvegarde indépendante et aucun
conflit cible. Il ne déplace pas la source et n’importe pas l’ancien updater/bridge.

## Installation gérée existante {#existing-installation}

Changer le défaut ne déplace pas une installation enregistrée. Une copie déjà dans
`CyCodeIDE-CyInstaller` conserve son chemin réel pendant réparation/mise à jour,
avec ses données. Les paquets 0.2.6 corrigés réutilisent les exécutables 0.2.6 validés ;
cette seule correction de paquetage ne crée pas de nouvelle version applicative.

Pour changer d’emplacement, enregistrez le travail et fermez toutes les instances.
Sauvegardez indépendamment les dossiers enregistrés de configuration/données et
l’éventuel `data/` local. Utilisez le désinstalleur CyInstaller enregistré sans
`--clean`, puis installez dans le dossier normal ou volontairement choisi, vide,
avec les mêmes périmètre, identité et confiance. Les données externes gardent leurs
emplacements. Examinez le plan de migration avant restauration des données locales
compatibles. Ne renommez pas le dossier installé et ne réécrivez ni reçu ni registre.
Les copies portables gardent leur déplacement pris en charge du dossier complet.

## Identité et données {#products}

L’identité permanente est `mrmybal.cycodeide` ; les releases publiques
appartiennent à `MrMybal/CyCodeIDE`. Le moteur n’utilise pas de jeton GitHub utilisateur.
Son dossier `_cyinstall` et son enregistrement font autorité ; copier un helper seul
ne crée pas une installation gérée. Ne fabriquez jamais son reçu.
Préférences : `%APPDATA%/Cyberalien/CyCodeIDE-CyInstaller/config` ; données assistant :
`%LOCALAPPDATA%/Cyberalien/CyCodeIDE-CyInstaller/data`, avec cache/journaux séparés.
Ces noms historiques de dossiers de données restent identiques pour la compatibilité ;
ils ne désignent ni le dossier programme ni le nom de désinstallation.
La compatibilité CLI du Core peut conserver un `data/` local déclaré séparément.
Les dépôts de développement désactivent les recherches automatiques. Un reçu absent
exige setup/réparation, sans retour vers l’ancien updater IDE.

## Distributions portables et Linux {#portable-linux}

Utilisez le `-portable.zip` complet, pas le `-portable-payload.zip`. Moteur et reçu portables sont générés par CyInstaller. Déplacez tout le dossier ; les préférences restent dans `data/settings`, les données d’assistant dans `data/`, et cette copie utilise toujours son propre moteur `_cyinstall/`. `profiles/` est également préservé.

Les paquets Linux x64 ciblent Ubuntu 24.04 : `.run`, `.deb` local et portable complet. Le `.run` propose `~/.local/opt/CyCodeIDE` et permet une destination vide personnalisée. Le `.deb` conserve son emplacement géré par le paquet, `/opt/mrmybal.cycodeide`, et les données personnelles dans les dossiers XDG. Aucun dépôt APT éditeur n’est ajouté.

## Mode de vérification GitHub {#github-mode}

Cette release choisit explicitement le mode GitHub sans clé : dépôt configuré, HTTPS et SHA-256. Elle n’a pas de signature cryptographique d’éditeur et n’embarque aucun jeton GitHub. Une politique Ed25519/autorité racine déjà adoptée ne peut être rétrogradée par mise à jour ordinaire ; conservez sa chaîne de confiance ou migrez indépendamment.
