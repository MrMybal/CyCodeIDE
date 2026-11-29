---
id: update-storage
title: Downloads, storage and update history
description: Resume a download, review retained payloads and interpret historical receipts.
section: Work in CyCode
parent: updates
order: 291
revision: 6
---

## Downloads {#downloads}

Use the CyInstaller window for downloads and their verification. A partial payload
is not an installed update. Verification or integrity failures remain errors; the IDE
does not bypass them or extract a release itself.

## Engine-owned storage {#storage}

CyInstaller owns update caches and the previous version. Use its maintenance tools;
do not move/delete engine receipts or copy arbitrary old updater state into them.
Configuration, assistant data and project documents are outside the payload.
Normal uninstall preserves configuration/data; keep a backup before explicit cleanup.

## Results and history {#history}

The panel displays the last engine result, clearly marking offline/cache responses.
An error clears a stale check observation. Engine records describe past operations,
not proof of current file integrity. Use CyInstaller verification/repair when needed.
