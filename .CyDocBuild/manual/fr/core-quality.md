---
id: core-quality
title: Interpréter diagnostics et changements
description: Vérifier révisions, sorties des outils et périmètre des résultats.
section: Référence / Services
parent: native-core
order: 264
sourceRevision: 4
---

## Sauvegarde et conflits {#atomic}

Une sauvegarde vérifie l’état attendu du document et du disque. En cas de conflit, comparez les versions avant de choisir ; le tampon visible n’est pas forcément enregistré.

## Configuration du projet {#msbuild}

Sélectionnez configuration/plateforme et examinez la sortie MSBuild réelle. Charger une solution n’installe ni outils ni fichiers générés.

## Inspections du compilateur {#inspections}

Les inspections C++ nécessitent une commande de compilation exploitable et l’outil configuré. Distinguez les fichiers indisponibles de ceux vérifiés sans diagnostic signalé.

## Prévisualiser une transformation {#refactoring}

Utilisez un renommage ou une action pris en charge par le service. Examinez les fichiers concernés et appliquez à la révision attendue. La sauvegarde reste distincte lorsque l’outil expose une transaction de prévisualisation.

## Comparer les observations {#benchmarks}

Comparez le même périmètre et la même configuration d’outils. Une réponse rapide n’implique pas un index complet et les seuls compteurs ne mesurent pas la justesse sémantique.

## Contrôler le résultat {#validation}

Examinez position du diagnostic, révision et code de sortie. Relancez une requête affectée après modification plutôt que de considérer une ancienne observation comme actuelle.

## Utiliser la bonne vue {#ide}

Problèmes affiche les diagnostics ; les sorties expliquent les erreurs des processus ; la progression décrit le périmètre parcouru. Utilisez le [dépannage](doc:troubleshooting#start) si ces observations divergent.

## Connaître les limites {#limits}

Services et adaptateurs ne prennent pas tous en charge les mêmes opérations. Vérifiez la disponibilité sur votre projet plutôt que de la déduire du mode syntaxique.
