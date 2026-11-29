---
id: mcp
title: Connecter un client MCP
description: Connectez-vous à l’IDE actif avec une identité de lecture ou d’édition.
section: Travailler dans CyCode
order: 260
parent: plugins
sourceRevision: 9
---

## Se connecter à l’IDE ouvert {#connection}

Le MCP local utilise **Free** par défaut. Dans le panneau MCP, activez/désactivez
le serveur HTTP local et choisissez son profil d’accès. En Free, le client se
connecte avec l’URL `/mcp` affichée, sans jeton ni confirmation supplémentaire
par opération. Toutes les opérations enregistrées sont disponibles ; les schémas
d’arguments, révisions, limites du projet, sauvegardes explicites et règles métier
existantes restent applicables.

| Profil | Jeton HTTP | Opérations |
| --- | --- | --- |
| Free (défaut) | Non | Toutes les opérations enregistrées |
| Local contrôlé | Non | Autorisations accordées par l’hôte |
| Jeton seul | Obligatoire | Toutes les opérations enregistrées |
| Protégé | Obligatoire | Autorisations accordées par l’hôte |

Dans les profils contrôlés, **Autoriser l’édition, les compilations et les commandes
de plugins** accorde les droits existants du Core. **Autoriser la modification des
préférences de l’éditeur** accorde séparément `settings.write`. Les droits sont
contrôlés à chaque appel. Changer de profil ou activer/désactiver HTTP redémarre
ses points d’accès et déconnecte le chat ; reconnectez-le explicitement. Le moteur
courant et les documents ouverts sont conservés.

Les configurations sans choix explicite migrent vers Free. Les profils nommés et
les anciens choix explicites `requireToken` / `controlOperations` sont conservés.
Le choix canonique est enregistré dans `automation.localAccessProfile` ; `enabled`,
`allowEditing` et `allowSettings` restent indépendants. Les droits natifs fichiers
et terminal du fournisseur restent distincts de la politique MCP de l’application.

## Opérations et résultats {#operations}

L’IDE ajoute onglets actifs, sélection, panneaux et préférences aux opérations du Core. Recherchez une capacité dans la passerelle compacte, examinez le schéma puis appelez son nom canonique. Lire, modifier et enregistrer sont distincts. Examinez erreurs et révisions ; attendez la fin des opérations longues. Ouvrez Affichage → Assistant pour choisir fournisseur/modèle du chat. La connexion seule n’envoie aucun message.

## Sessions indépendantes sans interface {#headless}

Un CLI séparé possède son contexte de projet et n’hérite pas des tampons non enregistrés. Utilisez l’adresse ou la configuration privée copiée depuis l’IDE pour le travail actif. Voir les [connexions natives](doc:native-automation#connect) et les [schémas publics](doc:api-links#contract).
