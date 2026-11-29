---
id: core-installation
title: Use Core separately
description: Distinguish the bundled IDE service from an independent headless session.
section: Reference / Services
parent: native-core
order: 262
revision: 12
---

## Bundled or separate {#distribution}

CyCodeIDE already includes its native project services and CLI. A standalone Core distribution is a separate product; it is not required to edit in the IDE. Consult that product’s own documentation before installing it.

## Which process owns the result? {#history}

A result belongs to the selected running service, not to the newest package on disk. Reconnect after replacing/restarting a service.

## Connect to live work {#connect}

Use the MCP address copied from the running IDE to share its live documents. Free connects by address alone; token profiles require their credential.

## Independent sessions {#versioned-installation}

A separately launched CLI owns its workspace context. Use the running IDE address for unsaved tabs; do not start a second service expecting it to inherit those buffers.

## Update the selected product {#updates}

CyCodeIDE updates belong to the IDE’s update panel. A standalone Core has its own distribution lifecycle; do not substitute another product’s installer.

## Keep the complete installation {#package}

Retain the CLI, resources and descriptors required by the selected distribution. See [IDE updates](doc:updates#windows-installation) and [native connections](doc:native-automation#connect).
