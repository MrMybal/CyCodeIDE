---
id: tour
title: Find your way around
description: Locate the project tree, editor and tool windows.
section: Start here
order: 20
parent: overview
previous: quickstart#first-work
next: settings#appearance
revision: 6
---

## Interface map {#interface}

The following diagram identifies the main areas. It is an explanatory layout, not an application screenshot. Enlarge an image inside this window, then press Escape to reduce it.

```image
{"id":"interface-image","src":"assets/interface-en.svg","alt":"CyCodeIDE project tree, editor and tool windows","controls":"minimal"}
```

```gallery
{"id":"interface-gallery","controls":"minimal","items":[{"type":"image","src":"assets/interface-en.svg","alt":"Interface map","description":"Locate project files, the editor, diagnostics and output."},{"type":"image","src":"assets/app-logo.png","alt":"CyCodeIDE logo","description":"The application's logo."}]}
```

## Help and navigation {#help-flow}

Ctrl+F1 opens this manual; Shift+F1 opens help for the current tool. F1 also opens help in the Rider and Visual Studio profiles. The VS Code profile keeps F1 for its action palette.

The manual's header searches pages, examples and API operations. Ctrl+K opens the search dialog. Expand sidebar topics for their subpages. Language selection keeps the same page and explicit section. Reading positions are retained when browser storage is available.

See [reader controls](doc:reader#navigate) for local search, language selection and personal notes.

## Follow a working cycle {#working-cycle}

```graph
{"id":"project-workflow","description":"Follow one project task, then return to editing with diagnostic feedback.","nodes":[{"id":"open","title":"Open","x":0,"y":0,"inputs":[{"id":"in","label":"Start","type":"exec"}],"outputs":[{"id":"out","label":"Continue","type":"exec"}],"link":"doc:quickstart#first-work"},{"id":"edit","title":"Edit and save","x":260,"y":0,"inputs":[{"id":"in","label":"Start","type":"exec"}],"outputs":[{"id":"out","label":"Continue","type":"exec"}],"link":"doc:editing#documents"},{"id":"find","title":"Search related code","x":520,"y":0,"inputs":[{"id":"in","label":"Start","type":"exec"}],"outputs":[{"id":"out","label":"Continue","type":"exec"}],"link":"doc:search#find"},{"id":"build","title":"Configure / build","x":780,"y":0,"inputs":[{"id":"in","label":"Start","type":"exec"}],"outputs":[{"id":"out","label":"Continue","type":"exec"}],"link":"doc:projects#projects"},{"id":"problems","title":"Read diagnostics","x":1040,"y":0,"inputs":[{"id":"in","label":"Start","type":"exec"}],"outputs":[{"id":"out","label":"Continue","type":"exec"}],"link":"doc:diagnostics#problems"}],"links":[{"from":["open","out"],"to":["edit","in"]},{"from":["edit","out"],"to":["find","in"]},{"from":["find","out"],"to":["build","in"]},{"from":["build","out"],"to":["problems","in"]},{"from":["problems","out"],"to":["edit","in"]}]}
```
