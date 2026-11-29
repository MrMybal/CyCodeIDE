---
id: core-installation
title: Utiliser Core séparément
description: Distinguer le service intégré d’une session indépendante sans interface.
section: Référence / Services
parent: native-core
order: 262
sourceRevision: 12
---

## Intégré ou séparé {#distribution}

CyCodeIDE inclut déjà ses services natifs et son CLI. Une distribution Core autonome est un produit distinct, non requis pour éditer dans l’IDE. Consultez son propre manuel avant de l’installer.

## Quel processus possède le résultat ? {#history}

Un résultat appartient au service actif choisi, pas au paquet le plus récent sur disque. Reconnectez-vous après remplacement/redémarrage du service.

## Se relier au travail actif {#connect}

Utilisez l’adresse MCP copiée depuis l’IDE actif pour partager ses documents. Free utilise l’adresse seule ; les profils à jeton exigent leur identifiant.

## Sessions indépendantes {#versioned-installation}

Un CLI séparé possède son propre contexte de projet. Utilisez l’adresse de l’IDE pour les onglets non enregistrés ; un second service n’hérite pas de ces tampons.

## Mettre à jour le bon produit {#updates}

Les mises à jour de CyCodeIDE passent par son panneau dédié. Un Core autonome a son propre cycle de distribution ; n’utilisez pas l’installeur d’un autre produit.

## Garder l’installation complète {#package}

Conservez CLI, ressources et descripteurs exigés par la distribution choisie. Voir les [mises à jour IDE](doc:updates#windows-installation) et les [connexions natives](doc:native-automation#connect).
