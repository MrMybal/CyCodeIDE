---
id: search
title: Find text and files
description: Use document search, project search and Search Everywhere.
section: Work in CyCode
order: 80
revision: 4
---

## Choose the search scope {#find}

Ctrl+F opens a search bar at the top of the active text document. Ctrl+Shift+F searches workspace text in a separate window with result list and preview. Ctrl+Alt+F searches filenames; double Shift opens Search Everywhere. These scopes are independent.

Unsaved text is included for open documents. Check file filters, case and regex before widening the scope. Select a result to inspect its location. An image tab has no document-text search.

## Results and actions {#results}

Use Up/Down and Enter in Search Everywhere. Prefix a query with `>` for actions, `@` for members or `#` for symbols. Symbol results need an enabled server and its current project index. Use [source navigation](doc:navigation#symbols) for definitions, references and occurrences.

Result lists can retain an older observation after a file changes. Refresh the query when a location is no longer current. A compiler message can be copied even when its reported position cannot be mapped to a workspace file.
