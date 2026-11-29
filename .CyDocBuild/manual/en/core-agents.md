---
id: core-agents
title: Work with an external assistant
description: Connect a client and understand its access to live project data.
section: Reference / Services
parent: mcp
order: 261
revision: 10
---

## Connect to live work {#connect}

Use the MCP address copied from the running IDE to share its live documents. Free connects by address alone; token profiles require their credential.

## Configure the client {#configuration}

Copy MCP configuration or CLI configuration from the IDE panel. Keep private descriptors local and refresh them after reopening the application.

## Capabilities and schemas {#methods}

The compact gateway searches, describes and calls canonical operations. Use the published input/output schema and the current backend capability; a listed operation does not install its external tool.

## Index and compiler context {#index}

Text/project index results and compiler-resolved symbols are different evidence. Definitions/references need the configured backend and a usable compilation context.

## Long-running operations {#jobs}

Wait for the issued job result, inspect errors and use cancellation when needed. Interrupted actions are not automatically replayed. Keep large-result resources private.

## Analysis scope {#analysis}

Choose the scope you need and inspect progress. Saved checkpoints describe past traversal; fresh diagnostics need the current document/compiler context.

## Review changes {#refactor}

Preview edits, check affected paths and revisions, then apply/save explicitly. A failed or stale transaction must be reconciled before retrying.

## Handle a failed request {#errors}

Read the structured error and current rights/backend status. A token failure, permission denial and missing tool require different remedies; see [MCP](doc:mcp#connection).

## Document history {#history}

Editor Undo and native project transactions have explicit owners. Inspect the current revision before changes and avoid assuming that restarting restores the complete editor Undo history.
