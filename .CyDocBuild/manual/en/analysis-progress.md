---
id: analysis-progress
title: Persistent analysis progress
description: Persist native compiler traversal, distinguish historical evidence and measure large projects.
section: Start here
parent: native-core
order: 265
revision: 4
---


## Scope and evidence {#scope}

`analysis.prepare` traverses real compiler commands, one temporary native buffer at
a time. Existing editor buffers retain ownership. Inventory, visited files, current
compiler diagnostics and whole-project index completeness remain distinct.
The same owner serves native clients and the official CyToolsCore SDK/MCP.

## Save and restore traversal {#persistence}

Opt into native metadata under `.cycode/analysis-progress`:

```json
{"scope":"compilation-database","persist":true,"batchSize":64}
```

Keep the issued `checkpoint` ID. Pending work in the current session uses
`continuation`. After shutdown, discover saved IDs with `analysis_checkpoints`
and restore through `analysis_prepare`:

```json
{"checkpoint":"analysis-0123456789abcdef0123456789abcdef","batchSize":64}
```

The identifier above illustrates the format; use the actual issued value. An
optional batch size of zero inventories or restores metadata without parsing a
source. No fixed 128-file traversal ceiling exists. The initial response contains
at most 128 rows; `analysis_results` pages subsequent metadata in groups up to 256.

Restoration reuses traversal order, not compiler proof. All restored rows become
`diagnostics: unknown` with `evidence: historical-checkpoint`. Their old state is
available as `previousDiagnostics`; old revision numbers are historical metadata,
never current mutation capabilities. Read a live document before using a revision.
`historicalObserved` and `currentPassObserved` expose the distinction. The same
restoration works after a live-document change in the same Core process, explicitly
rebasing observations rather than silently reusing stale results.

The compilation database bytes use BLAKE2b-256; its configuration/path and metadata
must also match. Changes require a new inventory. An OS lease protects one writer,
paths remain workspace-relative, redirected cache paths are refused, and cache
format 2 uses immutable pages (up to 256 entries / 16 MiB each) and an atomic
32 MiB manifest. Aggregate progress can exceed 32 MiB; format 1 remains readable.
Only new/changed record pages are published. Saved progress contains no source text. Atomic metadata
publication reuses `CyCode::Files`. Cancellation preserves the completed prefix.
Ordinary restart persistence does not establish power-loss recovery or compiler
index persistence. Cache IDs are not access credentials or independent SDK jobs.

## Isolated source failures {#failures}

Unreadable, invalid UTF-8 or oversized text sources produce an explicit unknown
row with an error. An unopened file has revision zero, which cannot authorize an
edit. Other units continue. Cancellation, source/workspace revision conflicts and
backend failures retain their distinct operation failures; they are not converted
into clean diagnostics. Compiler errors also remain visible, without aborting a
read-only traversal. Rename still requires its stricter all-candidate proof.

## Read progress {#measurement}

Counts and elapsed time describe the observed scope. Distinguish current diagnostics from restored historical observations.

## Check freshness {#validation}

After changing compiler settings or generated headers, prepare the affected scope again. A checkpoint is not proof of current diagnostics for every file.

## Use the IDE view {#ide}

In CyCodeIDE, open **View → Analysis and inspections → Analysis progress**. The
panel separates service availability, each language backend, the file inventory,
active-document diagnostics and source traversal. Choose the active C++ file or
the actual compilation database, set a bounded batch and explicitly prepare it.
**Pause analysis** cancels the operation issued by this view; **Resume next batch**
requests the next portion. Opening the panel does not start a compilation campaign.


Opt into a durable traversal checkpoint for a compilation-database scope. Discover
existing checkpoints and restore one without compiling (batch zero), then request
the next batch explicitly. Result pages retain per-file errors and timings.
Historical and current-pass observations remain separate; old rows cannot
authorize edits. Source traversal percentages do not measure complete compiler
index coverage.

The References panel's **Refresh at caret** requests `refresh: true` for the selected
navigation operation. Use it when index progress leaves a cached initial result.
Automatic cache invalidation from background index progress remains unverified.



## Limits {#limits}

Restored files are skipped as historical traversal; they are not freshly
revalidated. Start a new inventory for a complete fresh pass. The current
editor/source-buffer size bound remains; failed files are reported, not silently
claimed supported. Cache discovery is bounded and reports invalid/truncated
entries without deleting user data. Do not treat an interrupted or restored traversal as a fresh analysis of the whole project.
