---
id: mcp
title: Connect an MCP client
description: Connect to the running IDE with a read or editing identity.
section: Work in CyCode
order: 260
parent: plugins
revision: 9
---

## Connect to the open IDE {#connection}

Local MCP defaults to **Free**. Open the MCP panel to enable/disable local HTTP
and choose its access profile. A client can connect with the displayed `/mcp` URL
alone in Free, without a token or a second operation confirmation. All registered
operations are available; argument schemas, document revisions, workspace
boundaries, explicit saves and existing business rules still apply.

| Profile | HTTP token | Operations |
| --- | --- | --- |
| Free (default) | No | All registered operations |
| Local controlled | No | Host permission grants |
| Token only | Required | All registered operations |
| Protected | Required | Host permission grants |

In controlled profiles, **Enable editing, builds and plugin commands** grants
the existing Core rights. **Allow editor preference changes** separately grants
`settings.write`. The host checks these rights on every call. Changing the
profile or enabling/disabling HTTP restarts its endpoints and disconnects the
chat; reconnect explicitly. The current Engine and open documents stay intact.

Preferences without an explicit choice migrate to Free. Named profiles and
explicit older `requireToken` / `controlOperations` choices are preserved.
The canonical choice is saved as `automation.localAccessProfile`, with `enabled`,
`allowEditing` and `allowSettings` kept independently. Provider-native filesystem
and terminal permissions remain distinct from the application’s MCP policy.

## Operations and results {#operations}

The IDE adds live tabs, selection, panels and editor preferences to the Core operations. Search capabilities through the compact gateway, inspect a schema and call its canonical name. Reading, modifying and saving are separate actions. Review errors and current revisions; wait for long operations to finish. Open View → Assistant to select a provider/model for integrated chat. Connecting alone sends no message.

## Independent headless sessions {#headless}

A separately launched CLI owns its workspace context and does not inherit unsaved IDE buffers. Use the address or private configuration copied from the running IDE for live work. See [native connections](doc:native-automation#connect) and [public schemas](doc:api-links#contract).
