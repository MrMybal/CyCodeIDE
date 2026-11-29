---
id: quickstart
title: Open your first project
description: Open a real project, save one edit and find related text.
section: Start here
order: 10
parent: overview
revision: 3
previous: overview#getting-started
next: tour#interface
---

## First useful edit {#first-work}

Goal: open an existing project and save one small change. You need the complete application and a writable project. A compiler is only needed for the later build step.

```steps
{"items":[{"title":"Open the right root","body":"Open a workspace folder from File, or choose a solution (.sln) / Unreal project (.uproject). Use the source project rather than a build output directory.","result":"Project shows the selected workspace.","troubleshooting":"If generated entries are missing, see the Unreal guide; do not treat them as deleted physical files."},{"title":"Open one document","body":"Select a source file in Project. Ctrl+click opens an additional tab. The active document should be visible in the editor.","result":"The text appears with a syntax mode based on its path.","troubleshooting":"Colours alone do not prove that language services are ready."},{"title":"Edit and save","body":"Make a small edit, then press Ctrl+S. Read any disk-conflict or Save As prompt.","result":"The dirty indicator clears after a successful save.","troubleshooting":"Keep your changes if saving fails; follow [recovery](doc:recovery#recover)."},{"title":"Find related text","body":"Use Ctrl+F for this document or Ctrl+Shift+F for workspace text. Select a result to inspect it.","result":"Document search stays near the document; workspace results include a location and preview.","troubleshooting":"If nothing matches, check scope, file filters and case/regex options."}]}
```

For the next step, select a target/configuration in [project tools](doc:projects#projects); configure [language services](doc:languages#services) for semantic assistance.

## Close without losing work {#close}

Read Save / Discard / Cancel before closing. Cancel keeps the workspace open. Closing a tab is different from deleting its file. Session restoration does not restore running terminals, debuggers or the complete Undo history.
