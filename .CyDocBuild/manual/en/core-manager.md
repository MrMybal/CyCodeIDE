---
id: core-manager
title: Manage a service connection
description: Choose the process, profile and tools your client will use.
section: Reference / Services
parent: native-core
order: 263
revision: 6
---

## External tools {#dependencies}

Compilers, language servers and VCS tools remain separately installed/configured. A successful client connection does not certify those tools for the project.

## Capabilities and schemas {#mcp-profile}

The compact gateway searches, describes and calls canonical operations. Use the published input/output schema and the current backend capability; a listed operation does not install its external tool.

## Configure the client {#agents}

Copy MCP configuration or CLI configuration from the IDE panel. Keep private descriptors local and refresh them after reopening the application.

## Reconnect after replacement {#updates}

After updating/reopening the IDE, copy the current endpoint configuration. Keep product update and client connection choices separate.

## Handle a failed request {#validation}

Read the structured error and current rights/backend status. A token failure, permission denial and missing tool require different remedies; see [MCP](doc:mcp#connection).

## Public contracts {#references}

The [public API](doc:api-links#contract) groups canonical operations and schemas. Choose a capability according to the current backend, permissions and workspace.

## Four access profiles {#access-profiles}

Free is the default in current IDE sources. Local controlled uses grants without a token; Token only requires a token with exposed operations; Protected requires a token and host grants. See [connection settings](doc:mcp#connection).
