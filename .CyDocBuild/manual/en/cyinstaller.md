---
id: cyinstaller
description: Install the IDE, keep its identity and update it with CyInstaller.
title: Install CyCodeIDE
section: Installation and updates
order: 285
parent: overview
revision: 1
next: troubleshooting#updates
---

## Managed installation {#contract}

Use the complete CyCodeIDE installers and portables. The installed CyInstaller engine owns updates; GitHub mode needs no user signing key.

## Migrate an older copy {#migration}

Back up data, close the applications and follow the [migration guide](doc:updates#windows-installation). Never manufacture an installation receipt.

## Choose the directory {#install-directory}

The proposed folder is named CyCodeIDE. Custom destinations remain available with suitable permissions. Existing installations retain their recorded location.

## Check and apply {#updates}

Open **View → Application updates**, then the CyInstaller update window. See the [complete update flow](doc:updates#updates).

## Files and verification {#build}

Installers, portables, manifest and checksums belong to one GitHub release. Check SHA256SUMS.txt; GitHub mode does not produce update.json.sig.

## Check the result {#validation}

Check the version, preserved settings and project startup. See [troubleshooting](doc:troubleshooting#updates).

## Installation data {#machine-data}

The identity remains mrmybal.cycodeide. Historical data paths remain unchanged; see [identity and state](doc:updates#products).

## Linux x64 {#linux}

Use .run for a user installation with directory choice, .deb for the system location, or the complete portable. See [Linux and portables](doc:updates#portable-linux).

## Linux troubleshooting {#linux-validation}

An OpenGL driver and the required system libraries are necessary. The Core CLI and the CyCodeIDE graphical binary are distinct entry points.
