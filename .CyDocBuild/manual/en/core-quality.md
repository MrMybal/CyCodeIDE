---
id: core-quality
title: Interpret diagnostics and changes
description: Check revisions, tool output and the scope of an analysis result.
section: Reference / Services
parent: native-core
order: 264
revision: 4
---

## Save and conflicts {#atomic}

A save checks the expected document/disk state. If a conflict appears, compare versions before choosing what to keep; do not assume the last visible buffer is already on disk.

## Project configuration {#msbuild}

Select a solution configuration/platform and inspect the actual MSBuild output. Loading a solution does not install its toolchain or generated files.

## Compiler inspections {#inspections}

C++ inspections need a usable compiler command and the configured inspection tool. Distinguish unsupported/unavailable files from files checked with no reported diagnostics.

## Preview a transformation {#refactoring}

Use the backend-supported rename or code action. Review affected files and apply to the expected revision. Saving remains a separate action when the tool exposes a preview transaction.

## Compare observations {#benchmarks}

Compare the same project scope and tool configuration. A quick response does not imply exhaustive indexing, and counts alone do not measure semantic correctness.

## Check the result {#validation}

Inspect the diagnostic location, document revision and process exit status. Repeat an affected query after edits rather than interpreting an older observation as current.

## Use the right view {#ide}

Problems shows diagnostics; build/task output explains process failures; analysis progress describes the scanned scope. Follow [troubleshooting](doc:troubleshooting#start) when these disagree.

## Know the limits {#limits}

Backends and adapters do not all support the same operations. Availability must be checked for your actual project rather than inferred from the syntax language.
