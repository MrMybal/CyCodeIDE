# Manuel de CyCodeIDE

[English](Manual.md)

Ouvrez le manuel fourni avec **Ctrl+F1**, ou utilisez **Maj+F1** pour l’aide de l’outil courant. F1 ouvre également l’aide avec les raccourcis Rider et Visual Studio ; le profil VS Code le conserve pour sa palette d’actions.

Le manuel est disponible en anglais et en français. Changez la langue dans son en-tête : la page et la section courantes restent sélectionnées. La lecture ne nécessite ni compte, ni serveur, ni connexion Internet. Recherchez avec **Ctrl+K** ; les filtres distinguent guides, références d’API et médias. Notes personnelles et favoris restent dans le navigateur lorsque le stockage local est disponible.

## Choisir un parcours

| Besoin | Pages du manuel |
| --- | --- |
| Premier projet | Présentation → Premiers pas → Se repérer → Réglages |
| Modifier et retrouver du code | Édition → Recherche → Services de langage |
| Comprendre un problème | Dépannage → Diagnostics → Progression de l’analyse |
| Compiler ou comparer des changements | Projets → Compilation → Gestion de versions |
| Connecter un assistant | Assistant et MCP ; voir aussi le [guide de connexion](AssistantMCP.fr.md) |
| Installer ou mettre à jour | Installation → Mises à jour de l’application ; voir aussi [mises à jour et récupération](Updates.fr.md) |

La carte de l’interface est une illustration explicative. Images et schémas s’agrandissent dans la fenêtre du lecteur. Le graphe du parcours de projet propose aussi une vue textuelle et des liens vers les instructions utiles.

## Ouvrir directement les fichiers

Dans une distribution installée, ouvrez `app/Documentation/Documentation.html` à côté de `CyCodeIDE.exe`. Conservez tout le dossier `app/Documentation/`, dont `DocData/`. Si l’aide manque, réinstallez la distribution complète plutôt que de copier uniquement le fichier HTML.

Dans les sources, l’export généré est `Documentation/Documentation.html`. Il utilise CyDoc 0.2.0 ; les [instructions de génération](../.CyDocBuild/README.md) restent séparées du manuel utilisateur. Ce manuel issu des sources peut décrire des fonctions en développement absentes de la dernière version publiée ; consultez les [notes de version](../VERSION.fr.md).
