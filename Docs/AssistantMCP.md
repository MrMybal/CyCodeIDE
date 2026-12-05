# Assistant and native automation

Open **View → Assistant**, or **Open assistant** in the MCP panel. The native
CyMCPSDK chat shares the Core Engine that owns this window: open documents,
unsaved changes, the project index and guarded transactions remain in that Engine.

Choose **Detect providers** or select a provider and its real executable/service.
An API key is read from the named environment variable; it is never saved in the
connection preferences. Remote APIs require a model from their actual catalogue.
**Connect / New conversation** does not send a message. Streaming, cancellation,
model selection, attachments and provider errors use the SDK's native panel.
**Restore conversation** restores the selected private checkpoint or reconnects
its exact native session; a missing session is an error, not a new conversation.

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

## Local discovery (development sources, SDK 0.8.0)

Each enabled IDE HTTP listener publishes `GET /.well-known/cymcp`. It returns only
`protocol: "mcp"`, `path: "/mcp"`, `name: "CyCodeIDE"`, the MCP server version and
`requiresToken` for the active profile. This endpoint needs no token, including in
Protected and Token only. It publishes no tools, arguments, credentials, workspace
path or document content. Host/Origin checks still apply and responses use
`Cache-Control: no-store`. Disabling local MCP stops its listeners and advertisement.

The MCP identity uses the SDK protocol-server version (`0.8.0`), matching
`server/discover` and `initialize`; the desktop product version remains independent.
Free and Local controlled advertise `requiresToken: false`; Token only and Protected
advertise `true`. `/mcp` uses an explicit SDK handler; `/v1` keeps its existing
endpoint, transport authentication and operation permissions. A public advertisement
does not grant access to protected operations.

CyMCPHub owns listener enumeration and port scanning. The IDE adds no port scan,
background catalogue crawl or automatic connection to unrelated applications.
The SDK probe checks one loopback URL without listing or calling business tools:

```text
cycode_cli.exe --sdk probe-local-mcp <MCP-URL> --timeout 2
CyCodeIDE.exe --sdk probe-local-mcp <MCP-URL> --timeout 2
```

An open MCP endpoint is reported as `active`. A protected endpoint with verified
public identity is `authentication_required` with the name/version advertised;
failed or non-MCP endpoints stay `unverified`. A generic 401 alone is not identity
proof. The public metadata never contains the credential needed to authenticate.

The SDK 0.8.0 probe identifies protected endpoints from this public metadata.
The installed CyMCPHub 0.3.3 was verified with Free by configured URL and port scan;
it does not yet display the protected server identity without a token.

## CLI and external MCP

The existing Core CLI and its legacy commands remain available. The IDE executable
also accepts `--sdk` before SDL/window creation. For the state of an already open
window, use **Copy MCP address** in the MCP panel. With Free, the URL alone is sufficient:

```text
CyCodeIDE.exe --sdk --help
cycode_cli.exe --sdk --connect <MCP-URL> list-operations
cycode_cli.exe --sdk --connect <MCP-URL> describe-operation ide_state
cycode_cli.exe --sdk --connect <MCP-URL> invoke ide_state --params-file query.json
cycode_cli.exe --sdk --connect <MCP-URL> invoke ide_open_document --params-file open.json
```

`query.json` may contain `{ "offset": 0, "limit": 50 }`; `open.json` may contain
`{ "path": "src/main.cpp", "line": 0, "character": 0 }`. Positions are zero-based
UTF-16. JSON results go to stdout, diagnostics to stderr; errors return a nonzero
exit code. Without a connection descriptor the Core CLI can work headlessly on
an explicitly selected workspace; `ide_*` operations require an open IDE instance.

**Copy MCP address** copies the HTTP URL; **Copy MCP configuration** copies a
direct HTTP configuration, adding an Authorization header only for token profiles.
**Copy CLI configuration** keeps the native stdio connection available, using
`--bridge-config <private-descriptor.json>`. For token profiles, address-only CLI
connections read `CYMCP_TOKEN` from the current process environment. Its private
descriptor selects the real window. Endpoints bind only to `127.0.0.1`; descriptors
and any bearer credentials stay private. Closing or reconfiguring the window
invalidates its endpoint; obtain a new configuration after reopening.
The compact profile exposes six SDK tools by default, or five with Code Mode disabled. Search, describe, then call the original operation. `--mcp-profile direct-full`
keeps full discovery available. Complete Core contracts are preserved; only these
presentation operations are appended:

| Operation | Purpose | Controlled-profile permission |
| --- | --- | --- |
| `ide_state` | Current document, paginated tabs, panels and editor preferences | Read |
| `ide_commands` | Paginated command catalogue and shortcuts; discovery only | Read |
| `ide_selection` | Live editor selection and observed revision | Read |
| `ide_open_document` | Open/reveal a workspace document | `workspace.write` |
| `ide_activate_document` | Focus an open document | `workspace.write` |
| `ide_close_document` | Close a clean tab at its expected revision | `workspace.write` |
| `ide_show_panel` | Focus a supported tool window | `workspace.write` |
| `ide_editor_preferences` | Shared code zoom, font size and minimap | `settings.write` |

Closing dirty or unsettled documents, discarding changes, arbitrary command
execution, application shutdown and changing host roots/credentials are excluded.
Use the existing Core edit/preview/apply/undo/save contracts for document mutations.
UI calls are marshalled to the rendering thread; Core owns cancellation and durable
job receipts. Mutations are never cached or automatically replayed.

## History and independent options

Completed jobs and conversations are private under `data/automation/<workspace>/slots/`.
Each live window leases a separate slot; inactive slots are reused after restart.
SDK result expiry never removes durable Core job receipts. Interrupted work is not
replayed. Existing old job databases remain intact; use the Core's shipped
`app/scripts/migrate_legacy_jobs.py --state-dir <old-state>` to explicitly import an
inactive legacy state, then query that state with the native CLI's `--data-dir`.
See the selected Core's `app/Docs/NativeAutomation.md` for recovery and ownership.

The provider editor controls deferred tool discovery and the API context budget
independently. The budget is bytes, not a token estimate; full history remains
stored, tool/result groups stay together, and native CLI agents manage their own
context. No automatic summarizer is used.

Trusted host configuration `automation` may separately set `inlineBytes`,
`resultTtlSeconds`, `cacheTtlMs`, `diskResults`, `notifications` and `telemetry`.
Disk spooling, notifications and metadata-only performance JSONL default off.
Resources use bounded chunk reads and private expiring handles; retrieve all chunks
before expiry. Recover a durable mutation receipt rather than repeating an action.
Subscription delivery depends on the transport; TTL and explicit refresh remain
available. Project search uses Core's index and its existing bounded fallback;
no second SDK filesystem search root is exposed. Relaying third-party application MCP tools is not included in this integration.
The local inference-engine supervision module is disabled.

## Source integration

The Core revision is recorded in `app/core-source.lock.json`. Its SDK lock selects
CyMCPSDK **0.7.2**, revision `e562c731a146d599e3404718ea8414bb5b96b66d`.
The SDK is built from clean local sources, with Core, Platform, Http, MCP, AI and
ChatUI. Local engine supervision, example applications and SDK tests are disabled
in the production graph. SDK code is not copied or modified. CyUI and the Reader
editor share the host's one ImGui/backend graph.

```text
python app/scripts/build.py --core-root <clean-Core> --cymcp-source <clean-CyMCPSDK> --cyui <locked-CyUI> --fetch
```

Local SDK changes are preserved: select a separate clean checkout of the pinned
revision. Git retrieval is a fallback only when local SDK sources are absent.
The new package contains no CyToolsCore or Python MCP runtime. Its optional stdlib
Python compatibility runtime is retained only for old CLI uses and job migration.


## Version 0.2.5 validation

Fourteen isolated production checks exercised the real IDE: Free reads/writes by
URL alone, Protected token rejection and grants, all profiles, argument validation,
migration/persistence, CLI and MCP stdio, then chat streaming, cancellation and
restoration without mutation replay with a local simulated provider. Real provider
accounts and interactive attachment dialogs remain unverified. See the [version notes](../VERSION.md).


## SDK 0.8.0: discovery, Code Mode and documentation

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

### Filter a retained result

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

### Compose APIs inside the application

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

### Read documentation on demand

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

### Optional tracing and platforms

The production build uses the SDK-pinned **shared** CyInsightLib runtime. No
capture starts by default. `CYCODE_IDE_TRACE_FILE` opts the GUI into one host-owned
session; CLI uses its own `--mcp-trace`. Static scope names contain no arguments,
scripts, documentation links or results. `build.py --without-insight` removes
instrumentation. Do not publish private captures. The IDE targets Windows/Linux
x64; this integration does not add an Android desktop distribution.

The complete CyDoc manual is also exposed as two lazy, bounded Markdown text resources (`manual-text-en` / `manual-text-fr`); grep their registered URIs or follow resource chunk links without loading the reader application.
