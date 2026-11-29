---
id: analysis-progress
title: Progression persistante de l’analyse
description: Reprendre le parcours natif, distinguer les preuves historiques et mesurer les grands projets.
section: Pour commencer
parent: native-core
order: 265
sourceRevision: 4
---


## Périmètre et preuves {#scope}

`analysis.prepare` parcourt les vraies commandes de compilation, avec un seul
tampon temporaire natif à la fois. Les documents déjà ouverts restent propriétaires
de leur contenu. Inventaire, fichiers visités, diagnostics actuels et complétude
de l’index sont des observations différentes. Le même propriétaire natif sert les
clients et le véritable SDK/MCP CyToolsCore.

## Enregistrer et reprendre le parcours {#persistence}

Activez explicitement les métadonnées natives dans `.cycode/analysis-progress` :

```json
{"scope":"compilation-database","persist":true,"batchSize":64}
```

Conservez l’identifiant `checkpoint` émis. Le processus courant poursuit un lot
avec `continuation`. Après fermeture, `analysis_checkpoints` retrouve les
identifiants et `analysis_prepare` reprend un instantané :

```json
{"checkpoint":"analysis-0123456789abcdef0123456789abcdef","batchSize":64}
```

Ce nom illustre le format ; utilisez l’identifiant réellement retourné. Un lot de
taille zéro inventorie ou restaure les métadonnées sans analyser de source.
Le parcours n’est pas limité à 128 fichiers. La réponse initiale contient au plus
128 lignes ; `analysis_results` fournit les suivantes, par pages de 256 au maximum.

La reprise conserve l’ordre du parcours, pas une preuve du compilateur. Les lignes
restaurées deviennent `diagnostics: unknown`, avec `evidence: historical-checkpoint`.
Leur état antérieur reste dans `previousDiagnostics`. Les anciennes révisions sont
des métadonnées historiques, jamais des autorisations actuelles de modification :
relisez d’abord le document vivant. `historicalObserved` et `currentPassObserved`
séparent les observations. Une restauration dans le même processus, après une
modification de document, applique également cette invalidation explicite.

La base de compilation est protégée par BLAKE2b-256 ; configuration, chemin et
métadonnées doivent aussi correspondre. Sinon, un nouvel inventaire est requis.
Un verrou système réserve l’écriture. Les chemins restent relatifs au projet,
les redirections sont refusées. Le format 2 publie des pages immuables de 256
entrées au plus (16 Mio par page) et un manifeste atomique de 32 Mio. L’ensemble
peut dépasser 32 Mio ; seules les pages nouvelles/modifiées sont écrites. Le
format 1 reste lisible.
Les instantanés ne stockent aucun texte source. Leur publication atomique utilise
`CyCode::Files`. Une annulation conserve le préfixe terminé. La persistance après
fermeture normale ne prouve ni la récupération après coupure électrique ni la
persistance de l’index du compilateur. Les identifiants ne sont ni des secrets
d’accès ni un ordonnanceur SDK supplémentaire.

## Erreurs isolées de sources {#failures}

Une source illisible, non UTF-8 ou trop volumineuse produit une ligne inconnue
avec son erreur, puis les autres unités continuent. Un fichier non ouvert porte
la révision zéro, inutilisable pour modifier un document. Annulation, conflit de
révision du document/espace de travail et panne de serveur restent des échecs
distincts ; aucun ne devient un diagnostic propre. Les erreurs du compilateur
restent visibles sans interrompre tout le parcours en lecture seule. Le renommage
conserve ses conditions plus strictes sur tous les candidats.

## Lire la progression {#measurement}

Compteurs et durée décrivent le périmètre observé. Distinguez diagnostics actuels et observations historiques restaurées.

## Contrôler l’actualité {#validation}

Après changement de configuration ou d’en-têtes générés, reprenez le périmètre affecté. Un point de reprise ne prouve pas que les diagnostics sont actuels pour chaque fichier.

## Utiliser la vue de l’IDE {#ide}

Dans CyCodeIDE, ouvrez **Affichage → Analyse et inspections → Progression de
l’analyse**. Le panneau distingue disponibilité du service, serveurs de langage,
inventaire des fichiers, diagnostics du document actif et parcours des sources.
Choisissez le fichier C++ actif ou la véritable base de compilation, fixez un lot
borné puis demandez sa préparation. **Mettre l’analyse en pause** annule l’opération
émise par cette vue ; **Reprendre le lot suivant** demande la portion suivante.
Ouvrir le panneau ne lance aucune campagne de compilation. 

Pour la base de compilation, activez explicitement un point de reprise durable.
Retrouvez les points existants et restaurez-en un sans compilation (lot zéro),
puis demandez le lot suivant. Les pages de résultats gardent erreurs et durées
par fichier. Observations historiques et courantes restent distinctes ; une
ancienne ligne n’autorise pas de modification. Le pourcentage du parcours ne
mesure pas la couverture complète de l’index du compilateur.

Dans Références, **Actualiser au curseur** demande `refresh: true` pour la navigation
choisie. Utilisez-le quand la progression de l’index conserve un résultat initial
en cache. L’invalidation automatique liée à cette progression reste non validée.



## Limites {#limits}

Les fichiers restaurés restent un historique de parcours, sans nouvelle analyse.
Relancez un inventaire pour une passe intégralement fraîche. La taille maximale des
tampons sources reste en vigueur : les fichiers refusés sont signalés. La découverte
des instantanés est bornée et rapporte les entrées invalides ou tronquées sans
effacer de données. Ne considérez pas un parcours interrompu ou restauré comme une nouvelle analyse de tout le projet.
