---
id: search
title: Chercher du texte et des fichiers
description: Utilisez les recherches dans le document, le projet et partout.
section: Travailler dans CyCode
order: 80
sourceRevision: 4
---

## Choisir le périmètre {#find}

Ctrl+F ouvre une barre en haut du document texte actif. Ctrl+Maj+F recherche le texte du projet dans une fenêtre dédiée avec liste et aperçu. Ctrl+Alt+F recherche les noms de fichiers ; double Maj ouvre la recherche globale. Ces périmètres sont indépendants.

Le texte non enregistré des documents ouverts est inclus. Vérifiez filtres, casse et regex avant d’élargir le périmètre. Sélectionnez un résultat pour examiner sa position. Un onglet d’image n’a pas de recherche de texte documentaire.

## Résultats et actions {#results}

Utilisez Haut/Bas et Entrée dans la recherche partout. Préfixez une requête avec `>` pour les actions, `@` pour les membres ou `#` pour les symboles. Les symboles nécessitent un serveur actif et son index du projet. Consultez la [navigation dans le code](doc:navigation#symbols) pour les définitions, références et occurrences.

Une liste peut conserver une observation antérieure après la modification d’un fichier. Actualisez la recherche si un emplacement n’est plus courant. Un message du compilateur reste copiable même si sa position ne peut pas être associée à un fichier de l’espace de travail.
