# Installation et mises à jour de CyCodeIDE

[English](Updates.md)

CyCodeIDE 0.2.6 utilise CyInstaller pour les installations Windows/Linux et les copies portables autonomes. L’identifiant permanent reste `mrmybal.cycodeide` et les releases proviennent de `MrMybal/CyCodeIDE`.

## Choisir une distribution

| Format | Utilisation |
| --- | --- |
| Windows `-setup.exe` | Installer l’application et son moteur local. |
| Linux `-setup.run` | Installation personnelle par CyInstaller. |
| Linux `.deb` | Installer le paquet local vérifié avec APT ; aucun dépôt éditeur n’est nécessaire. |
| `-portable.zip` | Extraire tout le dossier, puis lancer l’application. |
| `-portable-payload.zip` | Entrée de l’updater ; pour une première installation, utiliser l’archive portable complète. |

Un pilote OpenGL et les compilateurs/serveurs de langage du projet restent nécessaires. Les paquets Linux ciblent Ubuntu 24.04 x64. Les commandes facultatives de compatibilité Python utilisent Python 3 du système sous Linux.

<a id="emplacement-installation"></a>

## Emplacement d’installation

Le setup personnel Windows propose `%LOCALAPPDATA%/Programs/CyCodeIDE`. Le `.run` Linux propose `~/.local/opt/CyCodeIDE`. Tous deux permettent de choisir un autre dossier vide avec les droits nécessaires. Le produit et le dossier final proposé s’appellent **CyCodeIDE** ; Program Files n’est pas imposé. Le `.deb` conserve son emplacement géré par le paquet, `/opt/mrmybal.cycodeide` ; utilisez le `.run` pour une destination Linux personnalisée.

Un nouveau défaut ne déplace aucune installation existante. Une copie déjà enregistrée dans `CyCodeIDE-CyInstaller` conserve ce chemin réel pendant une réparation ou mise à jour. Les noms des raccourcis et de désinstallation restent CyCodeIDE.

Pour déplacer une copie installée gérée, enregistrez le travail, fermez toutes ses instances et gardez une sauvegarde indépendante de ses dossiers enregistrés de configuration/données et de son éventuel `data/` local. Désinstallez avec son désinstalleur CyInstaller enregistré, **sans `--clean`**, puis lancez le setup corrigé dans la destination normale ou choisie, vide. Conservez le périmètre, l’identifiant applicatif et la politique de vérification. Les emplacements externes de données restent identiques ; restaurez les données locales compatibles seulement après examen du plan de migration. Ne renommez jamais un dossier installé et ne modifiez pas ses reçus ou chemins de registre à la main.

Si la destination normale contient une installation ancienne ou sans rapport, identifiez-la, sauvegardez ses données et exécutez sa désinstallation/migration vérifiée avant setup. Ne supprimez pas de fichiers non identifiés et n’ajoutez pas de suffixe d’installeur pour contourner le refus d’un dossier occupé.

## Politique de vérification

Cette release choisit explicitement le **mode GitHub sans clé** : dépôt configuré, HTTPS et SHA-256 protègent le canal de distribution et l’intégrité des fichiers. Elle ne revendique **pas de signature cryptographique d’éditeur**. Aucun identifiant GitHub n’est embarqué. Un dépôt privé demanderait des assets de release accessibles sans authentification pour les recherches et téléchargements en ligne.

Une installation ayant déjà adopté Ed25519 ou une autorité racine refuse de revenir au mode GitHub par une mise à jour ordinaire. Conservez sa chaîne de confiance ou réalisez une migration indépendante explicite. Les versions publiées de CyCodeIDE jusqu’à 0.2.5 utilisent l’ancien updater, pas une chaîne Ed25519 CyInstaller établie.

## Migrer une ancienne installation

Enregistrez le travail et fermez l’ancienne application. Conservez une sauvegarde indépendante de tout son `data/`, hors des deux dossiers applicatifs. Laissez les projets à leurs emplacements.

Pour une installation classique, libérez la destination normale ou volontairement choisie par la désinstallation/migration ancienne vérifiée avant de lancer setup. Si l’ancien programme est ailleurs, vérifiez que son désinstalleur ne peut supprimer ni la nouvelle destination ni les données partagées. Pour un ancien portable, extrayez le nouveau portable complet dans un dossier séparé. Transférez explicitement réglages et historique compatibles ; ne copiez ni ancien updater, ni exécutable en cache, ni descripteur, ni enregistrement dans `_cyinstall/`.

Le script facultatif `app/scripts/migrate_cyinstaller_state.py` commence par un plan. La copie exige `--apply --confirm-apps-closed`, une NOUVELLE sauvegarde indépendante et des destinations sans conflit. Il ne supprime jamais les données d’origine. Conservez l’ancienne copie jusqu’à vérification des préférences, profils MCP, sessions et conversations.

Les paquets 0.2.6 corrigés réutilisent les exécutables 0.2.6 validés. Une installation déjà en 0.2.6 ne reçoit pas de nouvelle mise à jour SemVer pour cette seule correction de paquetage. CyInstaller 0.1.0 ne remplace pas une version déjà identique lors d’une vérification de mise à jour. La réparation utilise le paquet exact initialement installé. Pour adopter ces paquets corrigés sur une installation 0.2.6 existante, suivez la désinstallation/réinstallation contrôlée ci-dessus, dans le dossier actuel ou dans un autre emplacement choisi.

## Utiliser les mises à jour de l’application

Ouvrez **Affichage → Mises à jour de l’application → Ouvrir la fenêtre CyInstaller**. Le moteur de cette copie, sous `_cyinstall/`, gère canaux, notes, Plus tard/Ignorer, téléchargement, intégrité, remplacement et retour arrière. Enregistrez ou abandonnez les modifications par les dialogues habituels lorsque la mise à jour acceptée demande une fermeture normale. Annuler la fermeture laisse l’application ouverte. Les autres copies et installations restent indépendantes ; aucun arrêt forcé n’est configuré.

Les recherches manuelles omettent `--auto` ; celles au démarrage l’utilisent. Une erreur ne signifie jamais « à jour ». La confirmation du démarrage et `--cy-updated-from` appartiennent au cycle de vie ; la version ne s’ouvre jamais comme un projet. Un espace initialisé sain confirme son démarrage. Des échecs répétés peuvent proposer un retour arrière.

## Emplacements des données

Les noms historiques `CyCodeIDE-CyInstaller` ci-dessous désignent les **données**, pas le dossier du programme ni son nom affiché. Cette correction de paquetage ne les renomme pas et ne déplace aucune donnée personnelle.

- Installation Windows : `%APPDATA%/Cyberalien/CyCodeIDE-CyInstaller/config` pour les préférences ; `%LOCALAPPDATA%/Cyberalien/CyCodeIDE-CyInstaller/data` pour les données d’assistant, avec cache/journaux voisins.
- `.deb` Linux : répertoires XDG personnels sous `Cyberalien/CyCodeIDE-CyInstaller`, et non `/opt`, `/etc` ou `/var/lib` pour les données personnelles. Le `.run` utilise les chemins enregistrés par son installation.
- Portable : `data/settings`, `data`, `data/cache`, `data/logs` ; `profiles/` est également préservé. Les chemins partent de **la racine de cette copie**, jamais du dossier courant. Déplacez tout le dossier, dont `_cyinstall/` et ses données.

Un moteur ou des métadonnées absents/invalides demandent une réparation ou une distribution complète connue. L’application ne fabrique jamais de reçu et ne reprend pas silencieusement l’ancien updater. Gardez une sauvegarde avant réparation, retour arrière ou désinstallation.
