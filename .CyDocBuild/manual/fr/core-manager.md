---
id: core-manager
title: Gérer une connexion de service
description: Choisir le processus, le profil et les outils utilisés par le client.
section: Référence / Services
parent: native-core
order: 263
sourceRevision: 6
---

## Outils externes {#dependencies}

Compilateurs, serveurs de langage et outils de versions restent installés/configurés séparément. Une connexion client réussie ne valide pas ces outils pour le projet.

## Capacités et schémas {#mcp-profile}

La passerelle compacte recherche, décrit et appelle les opérations canoniques. Utilisez le schéma publié et les capacités réelles du service ; une opération listée n’installe pas son outil externe.

## Configurer le client {#agents}

Copiez la configuration MCP ou CLI depuis le panneau de l’IDE. Gardez les descripteurs privés localement et actualisez-les après réouverture.

## Se reconnecter après remplacement {#updates}

Après mise à jour/réouverture de l’IDE, copiez sa configuration courante. Distinguez mise à jour du produit et choix de connexion du client.

## Traiter une requête échouée {#validation}

Lisez l’erreur structurée et l’état des droits/services. Jeton incorrect, droit refusé et outil absent nécessitent des solutions distinctes ; voir [MCP](doc:mcp#connection).

## Contrats publics {#references}

L’[API publique](doc:api-links#contract) regroupe opérations et schémas. Choisissez une capacité selon le service, les droits et l’espace de travail actuels.

## Quatre profils d’accès {#access-profiles}

Free est le profil par défaut des sources actuelles. Local contrôlé applique des droits sans jeton ; Jeton seul exige un jeton pour les opérations exposées ; Protégé exige jeton et droits de l’hôte. Voir les [réglages de connexion](doc:mcp#connection).
