---
id: native-automation
title: CLI et MCP natifs
description: CyMCPSDK, recherche indexée, tâches durables et ressources privées.
section: API et extensions
parent: core-agents
order: 264
sourceRevision: 6
---

## Connexion native {#connect}

Le CLI autonome du Core propose commandes SDK, MCP et opérations sur le projet. Pour travailler sur les documents non sauvegardés de l’IDE, connectez-vous à son service actif ; un processus de projet séparé ne partage pas cet état. Pour le tchat graphique et la connexion MCP locale de l’IDE, consultez [Assistant et MCP](doc:mcp#connection).

```text
cycode_cli --sdk --workspace <projet> --connection-state <dossier-prive> --disable-plugins mcp
cycode_cli --sdk --workspace <projet> --data-dir <etat> describe-operation search_text
cycode_cli --sdk --workspace <projet> --data-dir <etat> invoke search_text --params-file query.json
```

`query.json` : `{"query":"answer","engine":"index","waitMs":20000}`. Cette opération
utilise l’index persistant du Core, pas un parcours du projet par le ripgrep du SDK.
`--connection-state` isole les tâches de chaque connexion et partage l’index du
projet ; `CYCODE_INDEX_DIR` explicite reste prioritaire. Les anciennes commandes
natives et Python restent compatibles. Les nouvelles configurations du Manager
lancent directement le binaire natif.

## Découverte et droits {#operations}

Le profil compact annonce cinq outils : `cy_tools_search`, `cy_tools_describe`,
`cy_tools_call`, `cy_resources_read`, `cy_resources_grep`. Conservez les schémas
chargés et appelez une opération réelle ainsi :

```json
{"name":"documents_read","arguments":{"path":"Source/main.cpp"}}
```

`direct-full` expose les noms canoniques. `code`/`full` conservent les anciens
`op_<id>` et contrôles de tâches. Free est le défaut ; les profils contrôlés
appliquent les droits du lanceur à l’édition, VCS, processus, plugins et paramètres.
Relisez les révisions, prévisualisez/appliquez les transactions et enregistrez
uniquement sur demande. `--native-descriptor FICHIER` agit sur les documents non
enregistrés et l’Undo/Redo de l’Engine existant. `serve --service-descriptor FICHIER`
publie des connexions HTTP privées de lecture/édition ;
`--bridge-config FICHIER --access read|edit mcp` s’y connecte. Protégé et Jeton seul exigent un jeton ; Free demande uniquement l’adresse.

## Profils d’accès local {#access-profiles}

Les sources choisissent **Free** lorsqu’aucun accès n’est sélectionné. L’adresse locale `/mcp` suffit au client HTTP pour appeler toutes les opérations enregistrées sans autre confirmation. Arguments, révisions, chemins du projet et racines d’import/export configurées restent validés.

| Profil | Jeton HTTP | Politique des opérations |
|---|---|---|
| Free (par défaut) | Aucun | Toutes les opérations enregistrées |
| Local contrôlé | Aucun | Droits de l’hôte |
| Jeton seul | Requis | Toutes les opérations enregistrées |
| Protégé | Requis | Droits de l’hôte |

Choisir `--local-access-profile free|local-controlled|token-only|protected` ou `CYCODE_MCP_ACCESS_PROFILE`. Le serveur écoute sur `127.0.0.1`. Les profils explicites et anciens droits lecture/édition sont conservés ; les configurations sans choix migrent vers Free. Le profil du serveur est enregistré dans son `local-access.json` privé et repris au redémarrage. Les arguments et variables explicites sont prioritaires. Le jeton concerne HTTP ; stdio utilise déjà l’identité locale de l’hôte.

## Découverte locale publique {#public-discovery}

Le service HTTP publie `/.well-known/cymcp` sur ses ports loopback existants.
L’annonce contient uniquement le protocole MCP, le chemin `/mcp`, le nom de
l’application, la version du serveur et `requiresToken` selon le profil actif.
Elle est lisible sans jeton, même en mode Protégé, sans catalogue d’outils,
chemin de projet ni identifiants. Les contrôles Host/Origin restent actifs.
Le handler MCP est distinct ; `/v1` garde les droits de son profil existant.
Le transport stdio n’ouvre pas de port HTTP.

`cycode_cli --sdk probe-local-mcp http://127.0.0.1:PORT/mcp --timeout 3` appelle
la sonde officielle du SDK avec un délai total borné, sans charger les outils
ni appeler d’opération métier. Le Core ne scanne pas les ports : CyMCPHub gère
leur inventaire. Un hôte choisit son nom avec `Host::mcpServer("CyCodeIDE")` ;
le défaut reste `CyCodeCore`. La version annoncée correspond à serverInfo
du serveur MCP (SDK 0.7.5).

Compiler avec la révision SDK propre et les fichiers de développement libcurl
avec TLS. Passer `--curl-root <prefixe>` au script de build ou utiliser
`CURL_ROOT`/`CMAKE_PREFIX_PATH` pour une installation particulière. La validation
Windows utilise libcurl statique 8.23.0/Schannel ; les builds partagés demandent
leurs bibliothèques et notices. Le Core publié 0.1.6 précède cette évolution
des sources et l’annonce de découverte.

## Résultats et optimisations {#results}

Les mutations possèdent une tâche durable. Découvrez `core_job_submit/get/list/cancel`
par la passerelle. Les tâches en attente/en cours interrompues deviennent échouées
au redémarrage et ne sont jamais rejouées. L’import unique par le script Python
standard conserve anciennes bases SQLite, identités et chemins d’artefacts ;
le paquet installé lance cette conversion si nécessaire. Arrêtez l’ancien propriétaire.

Les gros résultats disposent de références privées lisibles intégralement par
morceaux. Une expiration ne rejoue jamais une action : récupérez sa tâche durable
ou relancez explicitement une lecture. Des options indépendantes règlent découverte,
seuil d’inclusion, quotas mémoire/disque, stockage temporaire, durées des résultats
et du cache, notifications et mesures JSONL sans contenu sensible. Le grep des
ressources ne parcourt pas les dossiers du projet. Les événements natifs mettent
à jour la ressource optionnelle `cycode://workspace/changes` ; les anciens clients
utilisent les durées de cache et le rafraîchissement explicite.

Le schéma projeté du SDK omet les contraintes pattern/dependency/contains ; le
Core vérifie toujours le contrat canonique complet. Lisez
`cycode://contracts/<id>` ou `core_contract`. Les détails d’erreur natifs restent
dans le message MCP encodé en JSON et dans la tâche durable. Voir
[les contrats complets](api-links#contract).

## Utiliser le CLI installé {#build}

Le paquet contient CyCodeIDE.exe et cycode_cli.exe avec --sdk. Utilisez --sdk --help pour les commandes installées. Lire ce manuel ne demande ni processus CLI ni serveur.

