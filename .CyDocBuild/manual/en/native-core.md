---
id: native-core
title: How project services fit together
description: Understand editing, language services and the separate headless profile.
section: Reference / Services
parent: overview
order: 3
revision: 21
---

## Identify the application {#current-status}

CyCodeIDE is the desktop application. Its Core handles project documents, transactions and tools; the Reader editor and CyUI render the views. Application and library versions are independent. Consult the application version notes for your installed release.

## Large text files {#paged-text}

Paged text loads bounded fragments rather than the whole file. It retains native revision/save guards, but is not an LSP overlay. See [large files](doc:large-projects#storage) before expecting semantic navigation in a paged view.

## One document context {#ownership}

The open IDE owns its live documents, unsaved changes and editor Undo. An assistant attached to that IDE shares this context. A separate headless process owns a different context; it does not see live tabs automatically. Syntax colouring and a ready service do not prove that every project file has compiler context.

## Choose the right tool {#build}

Use the desktop application for interactive editing. Use its installed `--sdk` CLI for explicit automation. Compilers/build systems remain external project tools; select the project adapter and target in [project tools](doc:projects#projects).

## Live and headless connections {#contract}

Connect to the IDE using the address/configuration from its MCP panel. Choose a separate workspace-bound CLI process only when you want an independent headless session. See [MCP](doc:mcp#connection) and the [public API](doc:api-links#contract).

## Recognize usable results {#validation}

Check the selected workspace, backend and document revision. An empty symbol list, an unavailable compiler and a successful analysis are different outcomes. Refresh results after changing files or compiler settings.

## Keep long work understandable {#large-projects}

Analysis progress and checkpoints describe a bounded scope. Saved traversal progress is not proof of fresh diagnostics for that entire scope. Continue with [analysis progress](doc:analysis-progress#scope).

## When the operating system blocks a tool {#antivirus}

Keep the exact protection/error message and contact the publisher or administrator. Do not disable protection or restore a quarantined binary as a troubleshooting shortcut. Preserve user documents separately.

## Service boundaries {#limits}

Project services, syntax display and third-party tools have different capabilities. See [documented limits](doc:limits#limits) and [troubleshooting](doc:troubleshooting#start).
