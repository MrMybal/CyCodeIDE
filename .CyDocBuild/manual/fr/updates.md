---
id: updates
title: Mettre à jour l’application
description: Consultez les versions, téléchargez une mise à jour et choisissez son installation.
section: Bien démarrer
order: 290
parent: overview
sourceRevision: 7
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

L’updater publié en 0.2.5 ne lit pas le nouveau protocole. Obtenez le setup hors
ligne vérifié de l’éditeur et choisissez un **dossier vide distinct**, par défaut
`%LOCALAPPDATA%/Programs/CyCodeIDE-CyInstaller`. Gardez une sauvegarde indépendante
complète de l’ancien `data/` et laissez les projets à leurs emplacements actuels.
Setup laisse l’IDE fermé par défaut pour importer les préférences avant ouverture.
L’outil facultatif `app/scripts/migrate_cyinstaller_state.py` affiche d’abord un plan ;
la copie exige `--apply --confirm-apps-closed`, une nouvelle sauvegarde externe et
aucun conflit cible. Il ne déplace pas la source et n’importe pas les anciens
caches d’updater/bridge. Gardez l’ancienne copie et la sauvegarde jusqu’à validation
des projets, sessions, profils MCP et historiques. Aucun ancien désinstalleur ne part automatiquement.

## Identité et données {#products}

L’identité permanente est `mrmybal.cycodeide` ; les releases publiques
appartiennent à `MrMybal/CyCodeIDE`. Le moteur n’utilise pas de jeton GitHub utilisateur.
Son dossier `_cyinstall` et son enregistrement font autorité ; copier un helper seul
ne crée pas une installation gérée. Ne fabriquez jamais son reçu.
Préférences : `%APPDATA%/Cyberalien/CyCodeIDE-CyInstaller/config` ; données assistant :
`%LOCALAPPDATA%/Cyberalien/CyCodeIDE-CyInstaller/data`, avec cache/journaux séparés.
La compatibilité CLI du Core peut conserver un `data/` local déclaré séparément.
Les dépôts de développement désactivent les recherches automatiques. Un reçu absent
exige setup/réparation, sans retour vers l’ancien updater IDE.

## Distributions portables et Linux {#portable-linux}

Utilisez le `-portable.zip` complet, pas le `-portable-payload.zip`. Moteur et reçu portables sont générés par CyInstaller. Déplacez tout le dossier ; les préférences restent dans `data/settings`, les données d’assistant dans `data/`, et cette copie utilise toujours son propre moteur `_cyinstall/`. `profiles/` est également préservé.

Les paquets Linux x64 ciblent Ubuntu 24.04 : `.run`, `.deb` local et portable complet. Aucun dépôt APT éditeur n’est ajouté. Le `.deb` conserve les données personnelles dans les emplacements XDG plutôt que dans le dossier installé.

## Mode de vérification GitHub {#github-mode}

Cette release choisit explicitement le mode GitHub sans clé : dépôt configuré, HTTPS et SHA-256. Elle n’a pas de signature cryptographique d’éditeur et n’embarque aucun jeton GitHub. Une politique Ed25519/autorité racine déjà adoptée ne peut être rétrogradée par mise à jour ordinaire ; conservez sa chaîne de confiance ou migrez indépendamment.
