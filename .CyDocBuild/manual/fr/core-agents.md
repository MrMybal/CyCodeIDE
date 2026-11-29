---
id: core-agents
title: Travailler avec un assistant externe
description: Connecter un client et comprendre son accès au projet actif.
section: Référence / Services
parent: mcp
order: 261
sourceRevision: 10
---

## Se relier au travail actif {#connect}

Utilisez l’adresse MCP copiée depuis l’IDE actif pour partager ses documents. Free utilise l’adresse seule ; les profils à jeton exigent leur identifiant.

## Configurer le client {#configuration}

Copiez la configuration MCP ou CLI depuis le panneau de l’IDE. Gardez les descripteurs privés localement et actualisez-les après réouverture.

## Capacités et schémas {#methods}

La passerelle compacte recherche, décrit et appelle les opérations canoniques. Utilisez le schéma publié et les capacités réelles du service ; une opération listée n’installe pas son outil externe.

## Index et contexte de compilation {#index}

Index texte/projet et symboles résolus par le compilateur apportent des informations distinctes. Définitions/références nécessitent service configuré et contexte de compilation exploitable.

## Opérations longues {#jobs}

Attendez le résultat de la tâche émise, examinez les erreurs et annulez si nécessaire. Une action interrompue n’est pas rejouée automatiquement. Gardez privés les résultats volumineux.

## Périmètre d’analyse {#analysis}

Choisissez le périmètre utile et observez la progression. Les points enregistrés décrivent un parcours passé ; les diagnostics actuels exigent le contexte documentaire/de compilation actuel.

## Examiner les changements {#refactor}

Prévisualisez les modifications, vérifiez chemins et révisions puis appliquez/enregistrez explicitement. Une transaction périmée ou échouée doit être réconciliée avant réessai.

## Traiter une requête échouée {#errors}

Lisez l’erreur structurée et l’état des droits/services. Jeton incorrect, droit refusé et outil absent nécessitent des solutions distinctes ; voir [MCP](doc:mcp#connection).

## Historique documentaire {#history}

Undo de l’éditeur et transactions natives ont des propriétaires explicites. Vérifiez la révision avant modification ; un redémarrage ne restaure pas forcément tout l’historique Undo.
