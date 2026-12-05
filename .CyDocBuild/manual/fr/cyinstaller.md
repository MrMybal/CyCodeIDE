---
id: cyinstaller
description: Installer l’IDE, conserver son identité et le mettre à jour avec CyInstaller.
title: Installer CyCodeIDE
section: Installation et mises à jour
order: 285
parent: overview
revision: 1
next: troubleshooting#updates
---

## Installation gérée {#contract}

Utilisez les installateurs et portables complets de CyCodeIDE. Le moteur CyInstaller installé gère les mises à jour ; aucune clé utilisateur n’est nécessaire en mode GitHub.

## Migrer une ancienne copie {#migration}

Sauvegardez vos données, fermez les applications et suivez le [guide de migration](doc:updates#windows-installation). Ne fabriquez aucun reçu.

## Choisir le dossier {#install-directory}

Le dossier proposé se nomme CyCodeIDE. Un emplacement personnalisé reste possible avec les permissions nécessaires. Les installations existantes conservent leur chemin enregistré.

## Vérifier et appliquer {#updates}

Ouvrez **Affichage → Mises à jour de l’application**, puis la fenêtre de mise à jour CyInstaller. Voir le [parcours complet](doc:updates#updates).

## Fichiers et vérification {#build}

Installeurs, portables, manifeste et empreintes viennent de la même release GitHub. Vérifiez SHA256SUMS.txt ; aucun update.json.sig n’est attendu en mode GitHub.

## Vérifier le résultat {#validation}

Contrôlez la version, les paramètres conservés et l’ouverture de votre projet. Consultez la [résolution de problèmes](doc:troubleshooting#updates).

## Données de l’installation {#machine-data}

L’identifiant reste mrmybal.cycodeide. Les chemins de données historiques restent inchangés ; voir [identité et données](doc:updates#products).

## Linux x64 {#linux}

Utilisez le .run pour une installation utilisateur avec choix de dossier, le .deb pour l’emplacement système ou le portable complet. Voir [Linux et portables](doc:updates#portable-linux).

## Dépannage Linux {#linux-validation}

Un pilote OpenGL et les bibliothèques système requises sont nécessaires. Ne confondez pas la CLI Core et le binaire graphique CyCodeIDE.
