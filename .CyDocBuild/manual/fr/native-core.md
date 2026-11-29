---
id: native-core
title: Comprendre les services du projet
description: Comprendre l’édition, les services de langage et le profil sans interface.
section: Référence / Services
parent: overview
order: 3
sourceRevision: 21
---

## Identifier l’application {#current-status}

CyCodeIDE est l’application de bureau. Son Core gère documents, transactions et outils ; l’éditeur Reader et CyUI affichent les vues. Les versions de l’application et des bibliothèques sont indépendantes. Consultez les notes de votre version installée.

## Grands fichiers texte {#paged-text}

Le texte paginé charge des fragments bornés plutôt que le fichier entier. Il conserve les contrôles natifs de révision/sauvegarde, sans être une surcouche LSP. Voir les [grands fichiers](doc:large-projects#storage) avant d’attendre une navigation sémantique dans cette vue.

## Un seul contexte documentaire {#ownership}

L’IDE ouvert possède ses documents actifs, modifications non enregistrées et historique Undo. Un assistant relié à cet IDE partage ce contexte. Un processus séparé sans interface possède un autre contexte et ne voit pas automatiquement les onglets actifs. Coloration et service prêt ne prouvent pas que chaque fichier possède un contexte de compilation.

## Choisir le bon outil {#build}

Utilisez l’application pour l’édition interactive et son CLI installé `--sdk` pour l’automatisation explicite. Les compilateurs restent des outils de projet externes ; choisissez adaptateur et cible dans les [outils de projet](doc:projects#projects).

## Connexions actives et sans interface {#contract}

Reliez-vous à l’IDE avec l’adresse/configuration du panneau MCP. Choisissez un processus CLI lié au projet si vous souhaitez une session indépendante sans interface. Voir [MCP](doc:mcp#connection) et l’[API publique](doc:api-links#contract).

## Reconnaître un résultat exploitable {#validation}

Vérifiez espace de travail, service et révision du document. Une liste de symboles vide, un compilateur absent et une analyse réussie sont des résultats différents. Actualisez après changement de fichier ou de configuration de compilation.

## Suivre un travail long {#large-projects}

Progression et points de reprise décrivent un périmètre borné. Une progression enregistrée ne prouve pas que les diagnostics du périmètre sont actuels. Voir le [suivi d’analyse](doc:analysis-progress#scope).

## Quand le système bloque un outil {#antivirus}

Conservez le message exact de protection/erreur et contactez l’éditeur ou l’administrateur. Ne désactivez pas la protection et ne restaurez pas un binaire en quarantaine comme raccourci de dépannage. Conservez séparément les documents utilisateur.

## Limites des services {#limits}

Services de projet, affichage syntaxique et outils tiers ont des capacités distinctes. Voir les [limites](doc:limits#limits) et le [dépannage](doc:troubleshooting#start).
