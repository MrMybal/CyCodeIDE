---
id: languages
title: Coloration et services de langage
description: Distinguez les modes de coloration de la complétion et des refactorisations.
section: Travailler dans CyCode
order: 110
sourceRevision: 4
---

## Modes de coloration {#syntax}

Le mode Automatique utilise chemins et associations de plugins. Cliquez sur le langage dans la barre d’état pour choisir un mode manuel ou revenir à Automatique. Le choix est conservé pour le document/session.

Zig .zig (dont build.zig) et ZON .zon (dont build.zig.zon) possèdent une coloration. Elle ne fournit ni ZLS, ni compilateur Zig, ni analyse sémantique. Les couleurs ne prouvent pas que les types sont résolus.

## Configurer un service {#services}

Ouvrez les commandes de serveurs de langage dans Problèmes. Consultez leur disponibilité, activez, redémarrez ou désactivez le serveur sélectionné, puis réglez ses arguments et paramètres pour le projet. Les serveurs supplémentaires installés peuvent démarrer à l’ouverture de leurs fichiers. Une simple consultation n’installe pas de chaîne de compilation.

| Langage | Service |
| --- | --- |
| C/C++ et Unreal | clangd |
| C# | csharp-ls / Roslyn |
| Rust | rust-analyzer |
| Java | Eclipse JDT LS |
| JavaScript / TypeScript | typescript-language-server |
| HTML / CSS | Serveurs de langage VS Code |
| Python / GLSL | Pyright / GLSL Analyzer |

Les capacités dépendent du serveur. HTML n’annonce pas les mêmes opérations de référence et de renommage que C++ ; GLSL ne propose pas toutes les opérations de symboles. Consultez les [outils de shaders](doc:shaders#compile) pour les compilateurs nécessaires.

## Verse {#verse}

Les fichiers terminés par `.verse`, y compris les fichiers générés `.digest.verse`,
sélectionnent automatiquement Verse. La coloration distingue les mots-clés,
types primitifs, attributs `@editable`, spécificateurs `<public>` / `<suspends>`,
noms d’appels, nombres, chaînes et expressions interpolées. Les commentaires
`#`, imbriqués `<# ... #>` et indentés `<#>` conservent leur état entre les lignes.

```verse
score_counter := class:
    var Score:int = 0
    Add(Amount:int)<transacts>:void =
        set Score += Amount
```

Ce mode de coloration ne démarre pas de serveur de langage Verse et ne compile
pas les projets UEFN. La compilation Verse et la liaison avec Fortnite en cours
d’exécution ne sont pas intégrées. Consultez le
[Book of Verse](https://verselang.github.io/book/00_overview/) pour le langage.
