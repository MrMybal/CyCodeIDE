---
id: mcp
title: Connecter un client MCP
description: Connectez-vous à l’IDE actif avec une identité de lecture ou d’édition.
section: Travailler dans CyCode
order: 260
parent: plugins
sourceRevision: 9
---

## Se connecter à l’IDE ouvert {#connection}

Le MCP local utilise **Free** par défaut. Dans le panneau MCP, activez/désactivez
le serveur HTTP local et choisissez son profil d’accès. En Free, le client se
connecte avec l’URL `/mcp` affichée, sans jeton ni confirmation supplémentaire
par opération. Toutes les opérations enregistrées sont disponibles ; les schémas
d’arguments, révisions, limites du projet, sauvegardes explicites et règles métier
existantes restent applicables.

| Profil | Jeton HTTP | Opérations |
| --- | --- | --- |
| Free (défaut) | Non | Toutes les opérations enregistrées |
| Local contrôlé | Non | Autorisations accordées par l’hôte |
| Jeton seul | Obligatoire | Toutes les opérations enregistrées |
| Protégé | Obligatoire | Autorisations accordées par l’hôte |

Dans les profils contrôlés, **Autoriser l’édition, les compilations et les commandes
de plugins** accorde les droits existants du Core. **Autoriser la modification des
préférences de l’éditeur** accorde séparément `settings.write`. Les droits sont
contrôlés à chaque appel. Changer de profil ou activer/désactiver HTTP redémarre
ses points d’accès et déconnecte le chat ; reconnectez-le explicitement. Le moteur
courant et les documents ouverts sont conservés.

Les configurations sans choix explicite migrent vers Free. Les profils nommés et
les anciens choix explicites `requireToken` / `controlOperations` sont conservés.
Le choix canonique est enregistré dans `automation.localAccessProfile` ; `enabled`,
`allowEditing` et `allowSettings` restent indépendants. Les droits natifs fichiers
et terminal du fournisseur restent distincts de la politique MCP de l’application.

## Opérations et résultats {#operations}

L’IDE ajoute onglets actifs, sélection, panneaux et préférences aux opérations du Core. Recherchez une capacité dans la passerelle compacte, examinez le schéma puis appelez son nom canonique. Lire, modifier et enregistrer sont distincts. Examinez erreurs et révisions ; attendez la fin des opérations longues. Ouvrez Affichage → Assistant pour choisir fournisseur/modèle du chat. La connexion seule n’envoie aucun message.

## Sessions indépendantes sans interface {#headless}

Un CLI séparé possède son contexte de projet et n’hérite pas des tampons non enregistrés. Utilisez l’adresse ou la configuration privée copiée depuis l’IDE pour le travail actif. Voir les [connexions natives](doc:native-automation#connect) et les [schémas publics](doc:api-links#contract).


## SDK 0.8.0 : découverte, Code Mode et documentation {#sdk-080}

CyCodeIDE 0.2.7 compile CyMCPSDK **0.8.0**, révision
`721df76c33e49d7d7b05bb55dc388e2b2207184b`, depuis ses sources. L’IDE et le Core
partagent registre, ressources et politiques d’accès. Le chat reçoit les six
schémas de la passerelle MCP, sans charger tout le catalogue métier.

Dans le panneau MCP, **Code Mode embarqué** et **Documentation à la demande**
sont activés par défaut. Un changement redémarre l’hôte d’automatisation : terminez
les opérations en cours avant de changer ces options. Les choix explicites de
profil et de droits sont conservés. Free fonctionne avec l’adresse locale seule ;
Protégé conserve son jeton et ses droits d’opération.

1. Catégories : `cy_tools_search({"view":"categories"})`.
2. Recherche ciblée : `cy_tools_search({"category":"documents","query":"read"})`.
3. Schéma nécessaire : `cy_tools_describe({"name":"documents.read"})`.
4. Appel : `cy_tools_call({"name":"documents.read","arguments":{"path":"sample.txt"}})`.

Les noms avec un point regroupent les opérations Core/IDE originales. Les anciens
identifiants avec underscore restent acceptés par la passerelle d’appel. Conservez
les filtres lors de la pagination. Consultez le schéma avant toute modification :
révisions et sauvegardes explicites restent gérées par le Core natif.

### Filtrer un résultat conservé {#result-grep}

```json
{"name":"documents.read","arguments":{"path":"sample.txt"},"grep":{"text":"answer","limit":1,"context_lines":1}}
```

Passez cet objet à `cy_tools_call`. Le SDK exécute l’opération une seule fois,
filtre son résultat en mémoire et retourne une URI de ressource conservée, avec
éventuellement `nextCursor`. Poursuivez avec `cy_resources_grep`, la même `uri`,
les mêmes options et le curseur reçu. Ne relancez pas la commande pour obtenir
la page suivante, même après une modification. Les résultats restent soumis aux
limites de propriétaire, de taille et d’expiration. Le grep littéral accepte la
casse ASCII facultative, les offsets en octets UTF-8, jusqu’à 100 résultats et
5 lignes de contexte. Il ne lance aucun exécutable externe.

### Enchaîner les API dans l’application {#code-mode}

`cy_tools_execute` accepte le corps d’une fonction JavaScript asynchrone :

```javascript
const first = await tools.call("documents.read", {path: "sample.txt"});
const second = await tools.call("documents.read", {path: "other.txt"});
return {firstRevision: first.revision, secondRevision: second.revision};
```

QuickJS-NG est embarqué : aucun Node.js, shell, programme JavaScript auxiliaire,
accès implicite aux fichiers ou au réseau. Des limites de temps CPU, mémoire,
source et appels s’appliquent ; les annulations sont transmises aux opérations
natives. Une écriture terminée n’est pas annulée si un appel suivant échoue.
Retournez seulement les données utiles. Désactivez Code Mode dans le panneau MCP
pour conserver les cinq outils de découverte, appel et ressources. La compilation
`build.py --without-code-mode` n’utilise pas QuickJS. Code Mode ne fournit ni
serveur de langage ni compilateur.

### Lire la documentation à la demande {#documentation-index}

`cy_tools_search({"view":"documentation"})` liste les métadonnées. Filtrez avec
`kind:"ai"` ou `kind:"app"`. Le guide IA et les guides MCP anglais/français sont
des ressources explicitement publiées : utilisez `cy_resources_read` ou
`cy_resources_grep` pour les entrées `readable:true`. Les liens CyDoc ouvrent le
lecteur hors ligne installé. L’index ne télécharge aucun document et ne donne
pas accès à des fichiers arbitraires.

Le panneau MCP accepte un chemin d’index personnalisé (valider avec Entrée),
conservé dans `automation.documentationIndex`. Vide, il utilise
`app/assistant-documentation.json`. Format `cycode-documentation-index/1`, tableau
`entries` avec `id`, `title`, `uri`, `kind`, `format`, et facultativement
`language`, `version`, `mimeType`, `file`. Le fichier texte choisi par l’hôte est
relatif à l’index, borné et lu à la demande. Redémarrez l’hôte après sa modification.
Les formats de lien peuvent être `cydoc`, `markdown`, `html`, `pdf`, `openapi` ou
personnalisés ; seuls les fichiers texte explicitement publiés sont lisibles.

Le SDK CLI natif conserve les options Core `--mcp-code-mode`, `--no-mcp-code-mode`,
`--mcp-documentation INDEX`, `--no-mcp-documentation` et `--mcp-trace FILE`.
Les assistants CLI utilisent les outils dynamiques lorsqu’ils sont pris en charge
(Codex app-server et API HTTP), sinon MCP natif (Claude, ACP, Codex exec, OpenCode
CLI). Les autres CLI natifs demandent leur configuration MCP propre : l’IDE
signale l’absence de raccordement automatique sans transmettre silencieusement
un catalogue vide.

### Traces facultatives et plateformes {#insight-platforms}

La compilation de production utilise le runtime **partagé** CyInsightLib verrouillé
par le SDK. Aucune capture ne démarre par défaut. `CYCODE_IDE_TRACE_FILE` active
une session unique appartenant à l’application ; la CLI utilise `--mcp-trace`.
Les noms de traces sont statiques, sans arguments, scripts, liens ni résultats.
`build.py --without-insight` retire l’instrumentation. Ne publiez pas les captures
privées. L’IDE cible Windows/Linux x64 ; aucun paquet Android n’est ajouté.

Le manuel CyDoc complet est aussi publié en deux ressources texte Markdown bornées, lues à la demande (`manual-text-en` / `manual-text-fr`) : utilisez le grep sur leurs URI ou les liens de fragments, sans charger l’application du lecteur.
