---
id: troubleshooting
title: Troubleshoot a project
description: Start from the symptom, check one cause and verify the result.
section: Start here
order: 35
parent: overview
revision: 1
previous: settings#windows
next: reader#open
---

## Choose the symptom {#start}

Keep unsaved work before changing settings. Check the actual project path, selected target and output message; a missing tool is different from an empty result.

| Symptom | Check and remedy | Success |
| --- | --- | --- |
| Text has colours but types are unresolved | [Check the language server and compilation context](doc:languages#services); for Unreal, include generated headers and real UBT commands | Definitions/diagnostics come from the configured backend |
| No search results | Check workspace scope, file filters, case and regex; retry a distinctive literal | A result opens its source location |
| Build cannot start | Select a real target/configuration and install its required compiler; read [tool output](doc:build#output) | The command starts and its exit/result is visible |
| Help/media is missing | Keep the complete Documentation/ tree; clear reader search filters | Pages, both languages and local images open |
| Unsaved text or disk conflict | Use [Recovery](doc:recovery#recover), compare before saving | The intended text is saved without an unnoticed overwrite |

## Separate appearance and understanding {#code-services}

```diagram
{"type":"flow","title":"Colours or semantics?","description":"Syntax colours and compiler understanding have separate prerequisites.","nodes":[{"id":"0","label":"Coloured text","x":0,"y":0},{"id":"1","label":"Need definitions or completion?","x":240,"y":0},{"id":"2","label":"Check project context and language server","x":480,"y":0},{"id":"3","label":"Choose the syntax mode","x":480,"y":180}],"edges":[{"from":"0","to":"1"},{"from":"1","to":"2","label":"Yes"},{"from":"1","to":"3","label":"No"}]}
```

Zig/ZON syntax colouring does not install ZLS, a compiler or Zig semantic analysis. Do not interpret colours as proof of an index.

## Report a useful issue {#report}

Record the application version, project type, selected tool, exact error and short reproduction steps. Remove tokens, private descriptors and private source content before sharing a report.


## Installation and updates {#updates}

On failure, keep logs and check the recorded version and destination. A cancelled or failed check does not mean the application is up to date. Follow the [CyInstaller flow](doc:cyinstaller#updates) and preserve data before repair.
