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


## SDK 0.8.0: discovery, Code Mode and documentation {#sdk-080}

CyCodeIDE 0.2.7 builds CyMCPSDK **0.8.0**, revision
`721df76c33e49d7d7b05bb55dc388e2b2207184b`, from sources. The IDE and Core
share one registry, resource store and access policy. Chat receives the same
six gateway schemas as MCP, rather than the complete business catalogue.

In the MCP panel, **Embedded Code Mode** and **Documentation on demand** are on
by default. Changes restart the automation host; finish active work first.
Existing access profiles and permission choices are preserved. Free still needs
only the loopback address. Protected requires its token and operation grants.

1. Discover categories: `cy_tools_search({"view":"categories"})`.
2. Search a category: `cy_tools_search({"category":"documents","query":"read"})`.
3. Load one schema: `cy_tools_describe({"name":"documents.read"})`.
4. Call: `cy_tools_call({"name":"documents.read","arguments":{"path":"sample.txt"}})`.

Dotted names group the original Core/IDE operations; historical underscore IDs
remain accepted by the call gateway. Pagination must keep the original filters.
Discover argument schemas before modifying a document: revisions and explicit
save semantics remain those of the native Core.

### Filter a retained result {#result-grep}

```json
{"name":"documents.read","arguments":{"path":"sample.txt"},"grep":{"text":"answer","limit":1,"context_lines":1}}
```

Pass this object to `cy_tools_call`. The SDK runs the operation once, filters its
result in memory, and returns a retained resource URI and possibly `nextCursor`.
Continue with `cy_resources_grep`, keeping `uri`, the same search options and the
returned cursor. Do not execute the command again to read the next page, including
after a mutation. Retained results have owner, size and expiry limits. Grep is
literal (optional ASCII case folding), with UTF-8 byte offsets, up to 100 matches
and 5 context lines. It does not launch ripgrep or any other executable.

### Compose APIs inside the application {#code-mode}

`cy_tools_execute` accepts an asynchronous JavaScript function body:

```javascript
const first = await tools.call("documents.read", {path: "sample.txt"});
const second = await tools.call("documents.read", {path: "other.txt"});
return {firstRevision: first.revision, secondRevision: second.revision};
```

QuickJS-NG is embedded in the application. No Node.js, shell, JavaScript CLI,
implicit filesystem or network API is available. CPU, memory, source and bridge
limits apply; cancellation is propagated to the native operations. Completed
writes are not rolled back if a later call fails. Return only useful data.
Disable Code Mode in the MCP panel to retain the five discovery/call/resource
tools. A build without it uses `build.py --without-code-mode`; it does not need
QuickJS. Code Mode does not install a language server or compiler.

### Read documentation on demand {#documentation-index}

`cy_tools_search({"view":"documentation"})` lists metadata. Restrict it with
`kind:"ai"` or `kind:"app"`. The bundled guide and English/French MCP guides are
explicit lazy resources; use `cy_resources_read` or `cy_resources_grep` for entries
marked `readable:true`. CyDoc manual links point to the installed offline reader.
An index entry alone does not download a document or grant arbitrary file access.

The MCP panel accepts a custom index path (press Enter), also persisted in
`automation.documentationIndex`. Empty uses `app/assistant-documentation.json`.
Use `cycode-documentation-index/1`, with `entries` containing `id`, `title`, `uri`,
`kind`, `format`, optional `language`, `version`, `mimeType`, and an optional
host-selected text `file` relative to the index. Text snapshots are bounded and
read lazily; changing a published file requires restarting the host. Supported
format labels include `cydoc`, `markdown`, `html`, `pdf`, `openapi` and custom links;
only explicitly registered text files are readable through this application.

For the native SDK CLI, Core exposes `--mcp-code-mode`, `--no-mcp-code-mode`,
`--mcp-documentation INDEX`, `--no-mcp-documentation` and `--mcp-trace FILE`.
CLI assistant transports use dynamic tools where supported (Codex app-server and
HTTP APIs), or native MCP configuration (Claude, ACP, Codex exec, OpenCode CLI).
Other native CLIs need their own MCP configuration; the IDE reports unsupported
automatic attachment instead of silently sending an empty tool catalogue.

### Optional tracing and platforms {#insight-platforms}

The production build uses the SDK-pinned **shared** CyInsightLib runtime. No
capture starts by default. `CYCODE_IDE_TRACE_FILE` opts the GUI into one host-owned
session; CLI uses its own `--mcp-trace`. Static scope names contain no arguments,
scripts, documentation links or results. `build.py --without-insight` removes
instrumentation. Do not publish private captures. The IDE targets Windows/Linux
x64; this integration does not add an Android desktop distribution.

The complete CyDoc manual is also exposed as two lazy, bounded Markdown text resources (`manual-text-en` / `manual-text-fr`); grep their registered URIs or follow resource chunk links without loading the reader application.
