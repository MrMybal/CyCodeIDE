<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="Docs/Manual.fr.md">Manuel</a><br>
      <a href="https://github.com/MrMybal/CyCodeIDE">Dépôt</a><br>
      <a href="VERSION.fr.md">Notes de version</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="icons/CyCode.png" alt="CyCodeIDE" width="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Licence de l’application</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>Version de l’IDE</sub><br><a href="VERSION.fr.md"><strong>0.2.7</strong></a><br><strong>EN DÉVELOPPEMENT</strong></p>
      <p><a href="https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7"><strong>Télécharger</strong></a><br><sub>Windows x64 · installateur / portable</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCodeIDE</h1>

Un IDE natif pour modifier du code, explorer des projets et utiliser ses outils de développement.

> **CyCodeIDE 0.2.7 · Windows / Linux x64 · 2026-11-29**
>
> Connectez une IA par URL MCP locale avec Free, ou conservez le profil d’accès choisi.
> Consulter les [notes de version et limites](VERSION.fr.md).
> [Télécharger l’installateur ou le ZIP portable](https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7).

## À propos de CyCodeIDE

Écrire et parcourir du code, consulter les problèmes et prévisualiser les
modifications dans un même espace de travail. Organiser les panneaux et fenêtres
selon son projet, puis utiliser les outils de compilation, de débogage et de
gestion de versions configurés.

L’autocomplétion, la navigation et l’analyse dépendent du serveur de langage et
des outils configurés pour le projet. Le
[manuel](Docs/Manual.fr.md)
explique comment commencer.

## Fonctionnalités

- **Édition du code** : coloration syntaxique, annulation/rétablissement,
  JetBrains Mono, taille/zoom partagés et minicarte en option.
  Les sources de développement ajoutent la [coloration Zig/ZON et le choix du langage](Docs/SyntaxLanguages.md), sans outils sémantiques Zig intégrés.
- **Assistance au code** : autocomplétion, navigation entre symboles, diagnostics
  et aperçus des modifications proposées avec le serveur de langage configuré.
- **Analyse et inspections** : examiner les fichiers du projet, mettre l’analyse
  en pause et la reprendre, lancer des contrôles clang-tidy pour C++.
- **Grands fichiers texte** : édition UTF-8 paginée, recherche, sélection et
  enregistrement. Consulter les [limites actuelles](VERSION.fr.md).
- **Outils de projet** : panneaux de compilation, de débogage et de gestion de versions.
- **Espace de travail** : panneaux ancrables, fenêtres multiples, thèmes et
  raccourcis configurables.
- **Mises à jour de l’application** : CyInstaller gère installations et portables, relance et retour arrière. La copie portable reste indépendante après déplacement. Voir le [guide de migration](Docs/Updates.fr.md).
- **Assistant intégré :** réponses progressives, annulation et historique conservé,
  avec accès configurable au projet courant. Ouvrez **Affichage → Assistant**.
  Code Mode et la documentation à la demande sont activés dans le panneau MCP ; découvrez les outils et filtrez les résultats conservés avant leur transmission à l’assistant.
- **CLI et MCP :** travaillez depuis un terminal ou une IA externe sur les
  documents courants de la fenêtre. Le MCP local utilise **Free** par défaut,
  avec connexion par URL seule ; Local contrôlé, Jeton seul et Protégé restent disponibles.
  Voir le [guide de l’assistant et de l’automatisation](Docs/AssistantMCP.fr.md). Publie aussi
  l’annonce MCP locale pour CyMCPHub (SDK 0.8.0).
- **Anglais et français** : langue de l’interface au choix et manuel bilingue
  fourni hors ligne avec l’application.

---

## Installation

Téléchargez les [distributions Windows ou Linux x64](https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7).

- **Windows 10/11 x64** : installeur `.exe` hors ligne ou archive complète `-portable.zip`.
- **Linux x64 (Ubuntu 24.04)** : installeur `.run`, paquet `.deb` local ou archive complète `-portable.zip`. Le `.deb` exige des droits administrateur à l’installation ; aucun dépôt APT éditeur n’est ajouté.

Le setup Windows propose `%LOCALAPPDATA%/Programs/CyCodeIDE` ; le `.run` Linux propose `~/.local/opt/CyCodeIDE`. Vous pouvez choisir un autre dossier avec les droits nécessaires. Les installations existantes gardent leur emplacement enregistré : voir [emplacements et déplacement pris en charge](Docs/Updates.fr.md#emplacement-installation).

Extrayez toute l’archive portable avant de lancer `CyCodeIDE.exe` (Windows) ou `CyCodeIDE` (Linux). Un pilote OpenGL est nécessaire. Les réglages portables restent sous `data/` dans cette copie. Les fichiers `-portable-payload.zip` servent à l’updater, pas à la distribution portable utilisateur.

Les mises à jour utilisent le dépôt GitHub configuré, HTTPS et SHA-256. **Cette release n’utilise pas de signature cryptographique d’éditeur.** Aucun jeton GitHub n’est demandé par l’updater. Les versions jusqu’à 0.2.5 migrent d’abord par le nouvel installeur hors ligne ou une archive portable extraite séparément ; voir [mise à jour et conservation des données](Docs/Updates.fr.md).

### Lire le manuel

Consulter le [manuel en français](Docs/Manual.fr.md)
ou le [manuel anglais](Docs/Manual.md)
pour les accès à l’aide et les parcours de lecture. Dans l’application, utilisez **Ctrl+F1** pour ouvrir le manuel fourni, ou **Maj+F1** pour l’outil courant.

Le manuel hors ligne ne nécessite ni serveur, ni compte, ni connexion Internet.
Conserver le dossier complet `app/Documentation/`, avec `DocData/`, à côté de
l’application.

## Sources, compilation et bibliothèques nécessaires

Outils de compilation : **CMake 3.24+**, **Python 3.11+**, **Git** et une chaîne
**C++20**. Sous Windows, utiliser les outils C++ x64 de Visual Studio 2022.
Les sources Linux/macOS nécessitent Ninja et les bibliothèques de développement
OpenGL de la plateforme ; leur état de validation figure dans les
[notes de version](VERSION.fr.md).
**Node.js 22+ et npm** génèrent le manuel fourni avec l’application.
Les sources utilisant le SDK 0.8.0 demandent aussi les **fichiers de développement
libcurl** (`CURL::libcurl`). Une installation personnalisée se sélectionne avec
`--curl-root <préfixe-libcurl>` ou `CURL_ROOT` ; sous Windows, le préfixe préparé
à côté des sources locales du SDK est également reconnu.

```sh
git clone https://github.com/MrMybal/CyCodeIDE.git
cd CyCodeIDE
python app/scripts/build.py --fetch
```

Le script récupère les bibliothèques nécessaires. La génération du manuel compile
les sources verrouillées de CyDoc et contrôle l’export anglais/français ; voir
le [guide de génération](.CyDocBuild/README.md). Sous Windows, l’application
est produite dans `runtime/build/app/Release/CyCodeIDE.exe`.
Le [guide de développement](Docs/Extraction.md) détaille le choix des dépendances,
les répertoires de compilation séparés et les commandes de validation.

---

## Licence

**Le code propre à CyCodeIDE utilise la [licence MIT](LICENSE) (`MIT`).**
Voir [COPYRIGHT](COPYRIGHT). Les dépendances conservent leurs licences et notices.

### Composants natifs et interface

| Bibliothèque · sources | Licence · texte | Utilisation / périmètre |
| --- | --- | --- |
| [CyCode Core](https://github.com/MrMybal/CyCode) | [MIT](https://github.com/MrMybal/CyCode/blob/main/LICENSE) | Services natifs de projet, documents et CLI partagés. |
| [Éditeur CyCodeReader](https://github.com/MrMybal/CyCodeReader) | [MIT](https://github.com/MrMybal/CyCodeReader/blob/main/LICENSE) | API source 1 de l’éditeur graphique partagé. |
| [CyUI](https://github.com/MrMybal/CyUI) | [MIT](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/LICENSE) | Modules sélectionnés d’interface, code, comparaison et panneaux. |
| [CyMCPSDK](https://github.com/MrMybal/CyMCPSDK) | [MIT](app/licenses/CyMCPSDK.txt) | Assistant, registre natif d’outils, CLI et MCP. |
| [CyInstaller](https://github.com/MrMybal/CyInstaller) | [MIT](app/licenses/CyInstaller.txt) | Moteur local pour setup, mises à jour GitHub/SHA-256 et retour arrière. |
| [Dear ImGui](https://github.com/ocornut/imgui) | [MIT](https://github.com/ocornut/imgui/blob/d682dc41f58b98c9343ffbaa7d94f07e9024b3ca/LICENSE.txt) | Interface native et adaptateurs SDL/OpenGL partagés. |
| [SDL3](https://github.com/libsdl-org/SDL) | [zlib](https://github.com/libsdl-org/SDL/blob/release-3.4.18/LICENSE.txt) | Fenêtres natives, saisie et intégration à la plateforme. |
| [ImGuiColorTextEdit](https://github.com/goossens/ImGuiColorTextEdit) | [MIT](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/third_party/texteditor/LICENSE) | Éditeur CyUI ; Reader adapte des copies propres à la compilation. |
| [Lexilla / Scintilla](https://github.com/ScintillaOrg/lexilla) et [propriétés SciTE](https://github.com/mirror/scite) | [Notices permissives des composants](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/THIRD_PARTY_NOTICES.md) | Analyse lexicale, en-têtes publics et données de mots-clés ; sans interface d’éditeur Scintilla. |
| [Tree-sitter et grammaires](https://github.com/tree-sitter) | [MIT ; notices des composants](app/THIRD_PARTY_NOTICES.md) | Analyse syntaxique de l’éditeur partagé. |
| [stb_image](https://github.com/nothings/stb) | [MIT ou Unlicense](app/THIRD_PARTY_NOTICES.md) | Décodage d’images. |
| [libwebp](https://github.com/webmproject/libwebp) | [Licence de type BSD et concession de brevets](app/THIRD_PARTY_NOTICES.md) | Décodage d’images uniquement. |
| [PCRE2](https://github.com/PCRE2Project/pcre2) | [BSD-3-Clause avec exception PCRE2](app/THIRD_PARTY_NOTICES.md) | Recherche UTF-8 dans les extraits de code de Core. |
| [utf8proc](https://github.com/JuliaStrings/utf8proc) | [MIT et conditions des données Unicode](app/THIRD_PARTY_NOTICES.md) | Conversion de casse Unicode des extraits de Core. |
| [Monocypher](https://monocypher.org) | [BSD-2-Clause ou CC0-1.0](app/THIRD_PARTY_NOTICES.md) | Vérification des signatures de paquets par Core. |
| [TinyXML2](https://github.com/leethomason/tinyxml2) | [zlib](app/THIRD_PARTY_NOTICES.md) | Données XML des projets Core. |
| [libvterm](https://www.leonerd.org.uk/code/libvterm/) | [MIT](app/THIRD_PARTY_NOTICES.md) | Émulation du terminal natif. |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](app/THIRD_PARTY_NOTICES.md) | Données et protocoles JSON natifs. |
| [JetBrains Mono 2.304](https://github.com/JetBrains/JetBrainsMono) | [SIL OFL 1.1](app/resources/fonts/JetBrainsMono-OFL.txt) | Police de code embarquée et police de repli hors ligne. |
| [Roboto](https://github.com/googlefonts/roboto-2) | [Apache-2.0](app/resources/fonts/Roboto-LICENSE.txt) | Police de repli hors ligne pour l’interface. |
| [Microsoft Codicons 0.0.36](https://github.com/microsoft/vscode-codicons) | [CC BY 4.0](app/resources/fonts/Codicons-LICENSE.txt) | Police d’icônes CyCode Controls adaptée et renommée. |

### Documentation et outils optionnels

| Bibliothèque · sources | Licence · texte | Utilisation / périmètre |
| --- | --- | --- |
| [CyDoc 0.2.0](https://github.com/MrMybal/CyDoc) | [MIT](https://github.com/MrMybal/CyDoc/blob/9837f815cdaa67e3206f68e15d04f4700f040dbf/LICENSE) | Lecteur hors ligne avec les modules image, galerie et graphe. |
| [marked 17.0.6](https://github.com/markedjs/marked) | [MIT](https://github.com/markedjs/marked/blob/v17.0.6/LICENSE.md) | Compilation Markdown pendant la génération. |
| [PrismJS 1.30.0](https://github.com/PrismJS/prism) | [MIT](https://github.com/PrismJS/prism/blob/v1.30.0/LICENSE) | Coloration du code de la documentation pendant la génération. |
| [esbuild 0.25.12](https://github.com/evanw/esbuild) | [MIT](https://github.com/evanw/esbuild/blob/v0.25.12/LICENSE.md) | Assemblage de la documentation pendant la génération. |

Serveurs de langage, compilateurs, adaptateurs de débogage et environnements
SDK/MCP optionnels conservent les conditions de leurs composants. Ce sont des
prérequis distincts ou des paquets sélectionnés, pas des fonctions livrées
systématiquement. Les [notices tierces](app/THIRD_PARTY_NOTICES.md) précisent leur
périmètre.

Ces tableaux recensent les principaux composants sans remplacer leurs notices
transitives complètes. Conserver les textes de licence distribués, les notices
des polices et `Documentation/DocData/licenses/` avec leurs composants.

## Références et liens

- [Manuel en français](Docs/Manual.fr.md) · [English manual](Docs/Manual.md).
- [Dépôt des sources](https://github.com/MrMybal/CyCodeIDE) · [Notes de version et limites](VERSION.fr.md).
- [CyCode Core](https://github.com/MrMybal/CyCode) · [CyCodeReader](https://github.com/MrMybal/CyCodeReader) · [CyUI](https://github.com/MrMybal/CyUI).

<details>
<summary><strong>AI Usage</strong></summary>

- [Commencer ici : instructions du dépôt](AGENTS.md) — périmètre, guides importants et restrictions de développement.
- [Développer l’interface](app/AGENTS.md) — présentation CyUI et responsabilités des services partagés.
- [Intégrer Core](https://github.com/MrMybal/CyCode/blob/36c7f630f4888bd0757ed5026f08b9acce1c76f5/app/Docs/CoreExtraction.md) — architecture native verrouillée et contrats source.

</details>
