---
id: update-recovery
title: Recover an interrupted update
description: Follow the retained recovery instructions for a portable installation.
section: Work in CyCode
parent: updates
order: 317
revision: 6
---

## Startup recovery {#recover}

Managed startup calls the installed engine's `startup`. Code 103 opens CyInstaller's
startup recovery window, then the IDE exits normally without confirming that start.
A healthy initialized workspace calls `confirm` in a worker. Missing/corrupt engine
registration requires repair or a verified setup. Keep user-state backups.

## Restore and restart {#restore}

CyInstaller owns rollback and relaunch. Save documents before accepting closure;
Later keeps the IDE running. If an application cannot close, the operation reports
that state rather than forcing termination. The IDE consumes `--cy-updated-from`
as lifecycle metadata and never opens the version string as a project.
