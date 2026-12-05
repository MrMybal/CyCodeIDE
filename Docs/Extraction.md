# Core / IDE / Reader separation

The presentation was extracted from CyCode af0c149e1366c3b50d5e509153dbab380dc3f368.
This guide covers contributor build settings and shared-service integration.
For application features, downloads and first steps, read the [README](../README.md).

## Offline help — CyDoc 0.2.0

The IDE owns its reader toolchain in [`.CyDocBuild/`](../.CyDocBuild/README.md),
pinned to CyDoc `9837f815cdaa67e3206f68e15d04f4700f040dbf`. The build overlays
IDE user pages on the pinned Core manual and regenerates public API references
in an isolated workspace. It does not modify Core or copy raw source listings.

Use `python -B .CyDocBuild/build.py`; the existing app script remains a compatibility
entry point. CMake uses this IDE-owned package's native link helper. Staging and
packaging require the complete bilingual export and verify image/gallery/graph
modules, local resources, stable addresses, notices and contextual help targets.
Human help access is described in [English](Manual.md) and [French](Manual.fr.md).

## Unreleased sources — CyInstaller / 0.2.6 / 2026-11-27

The IDE now owns one process adapter for installed CyInstaller 0.1.0, pinned to
`a74e1b751e895cb60b6755e21f2bd387b040e91e` in `.cyinstaller/engine-source.lock.json`.
The application's permanent ID is `mrmybal.cycodeide`; its distribution repository
remains `MrMybal/CyCodeIDE`. The engine version is independent of IDE 0.2.6.
Read [the migration guide](Updates.md) and [local authoring](../.cyinstaller/README.md).

`CyInstallerClient` resolves only the engine next to the explicit installation
root. Core Process owns bounded/cancellable CLI calls; a small GUI process relay
keeps the update window alive through normal IDE shutdown. The final JSON result
and process status are checked. Only the engine selects/downloads/verifies/applies
releases. Check errors never preserve an old “up to date” observation. No old IDE
helper is built or shipped, and no automatic fallback exists. Historical updater
sources are retained unchanged for review. The Core update library remains linked
because its SDK/CLI NativeOwner still needs `installationUse`; it does not drive
the IDE update panel.

`startup` precedes workspace initialization; 103 relays to the engine recovery UI.
A healthy workspace confirms from a worker. The main parser consumes
`--cy-updated-from`. Save/discard and multi-window preferences stay in the existing
IDE flow, with graceful-only process closure. Explicit legacy check/skip choices
are converted through `config`/`skip`, then the engine owns these settings.

Managed configuration and data use separate external directories taken from the
engine-created installation record. Development/unmanaged copies retain their
historical paths. The optional migration tool plans first, backs up to a new
independent directory, copies only compatible state and rejects conflicts; it
never moves the old source or imports updater/bridge state. Projects remain with
the existing Core owners. No installation is fabricated by copying a helper.

The package author keeps the existing source/binary identity and locked-runtime
checks. It creates a complete application folder; signed artifacts are delegated
to CyInstaller `release`, optionally with its real previous `update.json`. Source
changes never publish files or add/enable/run workflows. A public signing key is
still unconfigured until trusted native keygen/public-key import is authorized.
No private key is kept in the repository.

The standalone engine CLI/UI compiled with `CYI_BUILD_TESTS=OFF`. Windows x64
Release IDE 0.2.6 also compiled and linked with `BUILD_TESTING=OFF`; the complete
local review folder contains 180 files without an old helper, receipt or user state. Twenty-two inert
Python checks, canonical Core/Reader contracts and 27 panel help aliases pass.
The IDE-owned EN/FR update pages are rebuilt with the pinned official CyDoc tooling
and canonical Core API generators in an isolated authoring directory; no Core
manual/source is edited. The export validates 680 pages, 6,932 routes and complete
bilingual anchors. Native installer/GUI/relaunch/rollback tests require a new
owner exception beyond the earlier MCP/chat scope and remain pending. No
installer/release is published; Linux/macOS and a clean machine remain unverified.

## Unreleased sources — MCP discovery 0.7.5 / 2026-11-26

The clean Core dependency is locked to local commit
`36c7f630f4888bd0757ed5026f08b9acce1c76f5`; its SDK lock selects 0.7.5
`35d2d4fd85982d3d0ba278594e85fa37f325b4f2`. The SDK is compiled from local
sources, including Core/Platform/HTTP/MCP/AI and the existing host ChatUI sources.
libcurl is now required by HTTP clients; `--curl-root` / `CURL_ROOT` select its
installation. The reviewed Windows prefix uses static libcurl 8.23.0 with Schannel.
The SDK and its curl license are retained in staged resources.

The pinned Core commit is published on CyCode/main. This workspace keeps a clean local
dependency cache; an explicit clean source may also be selected with `--core-root`. No upstream source is patched. Reader, CyUI and native
plugin contracts retain their existing locks/versions.

`Host::mcpServer("CyCodeIDE")` reuses the native registry, jobs and resources.
`LocalMcpEndpoint` publishes public identity on each existing IDE HTTP listener.
Its `requires_token` callback matches the selected profile, and its explicit MCP
handler leaves `/v1` authentication and permissions intact. Free remains the
unset-profile default; existing explicit choices and independent settings are
preserved. The SDK's protocol-server identity version is 0.7.5, independently of
the desktop product version 0.2.5. The announcement contains no credentials,
workspace paths or tool schemas. Read the [assistant guide](AssistantMCP.md#local-discovery-development-sources-sdk-075).

Production builds retain `BUILD_TESTING=OFF`. The standalone SDK production
libraries and Windows x64 Release IDE compile successfully from these sources;
14 inert Python checks, Core/Reader contracts and 27 native-help aliases pass.
The source/data Gitleaks scan reports no secrets.

Under the owner's explicit isolated-testing exception, the production IDE and
CLI were run against a synthetic UTF-8 project and a local simulated HTTP model.
The opt-in `app/scripts/verify_mcp_discovery.py` verified:

- Public, minimal advertisements on both listeners and SDK probes in all four
  profiles, with the SDK identity matching MCP initialization.
- Tokenless Free UI/document reads and live-buffer writes, revision checks,
  explicit saving, editor preferences and invalid-argument rejection.
- Existing CLI URL calls, headless catalogue and MCP stdio; streamed chat invokes
  a real IDE tool and receives its result.
- Missing/invalid token rejection, controlled operation grants, separate editor
  settings permission, explicit profile restoration and legacy preference migration.
- CyMCPHub 0.3.3 detection in Free using a configured URL and its own port scan.

The installed Hub 0.3.3 does not identify the protected server without a token;
SDK 0.7.5 `probe-local-mcp` correctly returns `authentication_required` with the
public identity. No Hub source or SDK source is modified. Real external provider
accounts and Linux/macOS are unverified; native fixture/CTest suites were not run.
The script always creates a separate installation and project; normal builds
never launch it. The local test folder has no user data and retains the existing
0.2.5 offline manual, supplemented by the updated assistant guides.
No GitHub Actions, push, release or installer is part of this update.

## Unreleased sources — Zig/ZON / 2026-11-20

CyUI is locked to published commit `e8ccec0a96ed820fc46e86059e010efafcef687e`
(`Add native Zig and ZON syntax highlighting`). Core, Reader and SDK locks are
unchanged. A separate clean dependency checkout is used; developer checkouts
are never reset. No dependency source is patched.

The IDE status-bar selector uses `codeLanguages()`. Empty `syntaxLanguage` means
automatic path/plugin detection with `CodeEditor::setLanguageForPath`; explicit
session values are stable text IDs restored with `codeLanguageFromName`. Unknown
plugin IDs are retained. Manual modes bypass path-based legacy lexers. Native
source edits use the existing Core transactions and Reader Undo; syntax changes
never replace document text. Plugin catalogue changes refresh cached ordinary,
preview, Diff and paged presentation. Paged lexical ranges are contextual UTF-8
byte slices with the existing 32 MiB budget. Read the [syntax guide](SyntaxLanguages.md)
for usage, semantics exclusions and the local validation restriction. Windows x64
Release production compilation passed with `BUILD_TESTING=OFF`; no application or
native fixture was launched. Fourteen inert Python tests, catalogue consistency,
Core/Reader contracts, UI help aliases and a source/data Gitleaks scan passed.
Native editing/session/Diff/paged scenarios are added but remain unexecuted.
Visual theme/DPI/selection/scroll behavior and Linux/macOS remain unverified.

## Current integration — 0.2.5 / 2026-11-20

The Core lock selects 0.1.6 `b902736b0edb9a76365a47778af8a223d50e5b83`;
its SDK lock selects 0.7.2 `e562c731a146d599e3404718ea8414bb5b96b66d`, including
the requested `34d4bca` local-access API. SDK sources come from the clean local
checkout. Core applies `Policy::allow_all()` for Free and Token only; IDE HTTP uses
the SDK's explicit unauthenticated-loopback constructor for Free and Local controlled.
Schema validation and the shared native Engine remain unchanged.

`automation.localAccessProfile` persists the selected profile independently of
`enabled`, `allowEditing`, `allowSettings` and performance/resource settings.
Only an unset choice migrates to Free. Explicit SDK aliases and older token/control
flags retain their semantics. Saving editor preferences preserves the whole automation
block. Changing transport settings stops the previous endpoint and reconnects through
the existing Engine; chat reconnect remains explicit. Read the
[assistant/MCP guide](AssistantMCP.md) for the URL, stdio compatibility and profile matrix.

## Previous integration — 0.2.4 / 2026-11-20

The source locks now select Core 0.1.5 with its host-owned SDK target fix,
CyUI `6ef01cfcdb197f3a89d64618ce5ef8818c704728`, and the unchanged Reader editor.
Core’s lock selects CyMCPSDK 0.7.0. The IDE adds AI and ChatUI to the shared
Core/Platform/Http/MCP graph; no dependency sources are patched. Explicit clean
sources can be selected with `--core-root`, `--cymcp-source` and `--cyui`.

The native host reuses the current window’s Engine and Core automation registry.
It appends eight UI operations, marshals their handlers to the rendering thread,
and shares rights and durable receipts between chat, CLI and external MCP. The
headless Core catalogue remains unchanged. Read the
[integration and connection guide](AssistantMCP.md) for operations, exclusions,
provider setup, private endpoints, history, legacy jobs and independent options.

Windows Release compilation and isolated production CLI/MCP/chat/hidden-GUI checks
passed with a local simulated provider under the owner’s explicit exception.
The checks covered real UI actions, rights, unsaved Core edits, explicit save,
conversation cancellation/restoration without mutation replay, stale revisions,
read invalidation and complete chunked Unicode reads. Ten Python checks passed.
Installer execution, real provider accounts, online replacement/restart and
Linux/macOS remain unverified. Normal builds retain `BUILD_TESTING=OFF`, and
GitHub Actions remain disabled. Earlier evidence below applies to its named revisions.

## Development builds

The [README](../README.md#source-build-and-required-libraries) lists build prerequisites.
The normal build compiles production targets with `BUILD_TESTING=OFF` and never
launches the application, CLI, updater or native tests. Read [AGENTS.md](../AGENTS.md)
for the current local execution restrictions before choosing validation commands.

```sh
python app/scripts/build.py --fetch
python app/scripts/build.py --build-dir runtime/build-dev --fetch
```

Windows output is `runtime/build/app/Release/CyCodeIDE.exe`; single-configuration
generators use `runtime/build/app/CyCodeIDE`. The internal executable target remains
named `CyCode`.

### Dependency selection and shared editor

Exact published revisions are recorded in the [Core](../app/core-source.lock.json),
[Reader](../app/editor-source.lock.json) and [CyUI](../app/cyui-source.lock.json) locks.
Default builds retrieve these revisions and check native capabilities and the
shared `PagedTextBackend.h` / `PagedTextEditor.h` headers. Native/editor dependency
locks remain upstream; [image dependencies](../app/dependencies.lock.json) are pinned here.
The embedded Reader editor reuses the IDE-selected clean Core; Reader's standalone
Core lock remains independent. No shared service or editor implementation is forked.

For coordinated changes, use explicit development checkouts:

```sh
python app/scripts/build.py --core-root <CyCode> --editor-root <CyCodeReader> --fetch
```

### Documentation and staging

The offline manual is generated by default from the selected Core's canonical
CyDoc sources. `--without-documentation` is an explicit compile-only option.
Staging reuses Core's facade, operation manifest and CLI without creating another
operation registry. It excludes local workspaces, settings and downloaded task data.
Keep `app/Documentation/Documentation.html` with its complete `DocData/` directory.

## Ownership and preserved behavior

Presentation/host units, UI helper headers and presentation fixture sources
belong to this repository. The IDE links CyCode::Core, not a duplicate Engine.
The project Engine and Reader TextSession use the same native BufferState,
codecs, guarded I/O, process/protocol and endpoint implementation. Project and
standalone text policies remain explicit profiles; Reader does not acquire
semantic analysis merely by opening a coloured file.

Reader supplies shared graphical editor source API 1. The target graph has one
native Files/Snippets owner and one compatible ImGui/backend. The IDE retains its
themes, locale catalog, context help, keymaps, multi-window docking and editor
Undo/Redo; project operations retain Core-issued revisions, previews, disk checks,
explicit saves and coherent transactions. Project and text plugin C ABIs remain
distinct and unchanged. There is no stable C++ binary ABI promise.

The native CLI/stdin service and socket adapter reuse the same persistent Engine.
The canonical manual and public operation schemas remain in Core. Build staging
copies only the facade/manifest, selected assets/notices, CLI and bundled providers;
it copies no local workspace, settings, runtime data or credentials.

## Actual checks on 2026-11-08

- Core runtime revision 84e4c7831afeab27406a958a957db23fe005eae8 passed the
  63-case native suite on Windows x64, Ubuntu x64 and macOS arm64. MSBuild is
  skipped on POSIX. The existing Core case includes 80 concurrent child ownership
  probes on POSIX; the formerly failing macOS replay passed and then passed
  three extra repetitions:
  https://github.com/MrMybal/CyCode/actions/runs/42492881492
- Reader runtime revision 671c588b924f9da2655843f64615b6b6bc7076e6 passed all
  17 service/editor/view cases on those systems plus its separate seven-case
  headless graph. Actual codecs, plugins, guarded edits, IPC/EOF, comparison,
  history, syntax, filtering and default/custom completion chords are covered:
  https://github.com/MrMybal/CyCodeReader/actions/runs/42493128377
- IDE runtime revision 6d9176c713af50c663667bb2d0837ab5eb7f333b passed all
  seven view cases on Windows x64, Ubuntu x64 and macOS arm64:
  https://github.com/MrMybal/CyCodeIDE/actions/runs/42496974728
  This workflow builds the real Core, editor, IDE and offline help, then runs
  workflows/session, templates, modules, images, extension/provider reviews,
  recovery and resource view contracts. All three jobs completed successfully;
  this is view-test acceptance in addition to the production builds.
- The extracted image fixture was restored. Shared Keymap accepts displayed and
  canonical strokes without losing contexts/chords. Session snapshots and
  restoration use initialized editor state; transient clipping no longer drops
  valid folds. The provider fixture advertises its real diff capability and
  produces a genuine unified diff; the capability guards remain enforced.
- New-window commands launch CyCodeIDE, retaining project/theme/locale/keymap
  arguments. The IDE has its own product version definition. Build staging
  derives its actual launch name while preserving Core operations and permissions,
  includes the logo/fonts/notices, and excludes local settings/project data.
  Its inert staging regression passed locally. The development update panel
  points to CyCodeIDE; the old updater executable is not built or staged. Its
  obsolete generated output was removed from the local build directory.
- Both final semantic workloads completed on actual clangd/CLI. The real Core
  CMake project has 121 translation units. Exact observations, raw reports and
  limits are retained in the Core guide:
  https://github.com/MrMybal/CyCode/actions/runs/42492881444
  Short synthetic responses improved after incoming-message wakeup. The real
  completion/analysis observations do not establish an overall speedup or complete
  index coverage. No CLion/IntelliJ comparison is claimed.
- Fresh Windows production builds passed for the CLI, minimal native components,
  Reader GUI and IDE with tests OFF and no native execution locally. Minimal
  component configuration builds no Engine/CLI/GUI or unused native libraries.
- Final offline CyDoc exports passed EN/FR, guide coverage, resources and aliases:
  Core/IDE 612 pages / 6328 routes / 91 guides / 26 topics; Reader 76 pages /
  462 routes. Both keep the actual local HTML reader and image/gallery modules.
- The original CyCode checkout's 154 changed/untracked source files remain
  byte-identical to their preservation snapshot; active Reader sources are untouched.

The current Core source pin 716947280c376b7f291d76f87f9625af67a98094 adds only
README/CyDoc/source-guide/benchmark-report updates to accepted runtime revision
84e4c78. The tracked diff was verified to contain no native/build/manifest change.
This keeps the final accepted manual in default source builds without changing
the native code validated by that matrix. Reader editor source API 1 is pinned
to d27e84f1097b68c12630dc4c10fcc406d4628760; its subsequent 671c588 change only
selects the same fixed Core for the standalone app.

## UI follow-up and Core coordination — 2026-11-11

The build time limit is now a bounded integer property in the existing CyUI
Inspector. It participates in English/French filtering and the shared
draft/commit/cancel lifecycle; only a committed edit changes preferences.
Validation reuses Core's BuildLimits helper. The inspector's text-size, clangd
and build-timeout validation messages have English/French catalogue entries.

Source/data checks passed for seven Python and seven JSON files. Regenerating
the UI catalogue preserved all 1,659 existing entries and added four entries.
The existing Windows Release x64 cycode_ui production library compiled with
BUILD_TESTING=OFF and BuildProjectReferences=false, reusing existing dependency
outputs. This check used explicit development sources: Core a34db1ddf413b29cd86c856ce2a58c4c636adc43,
Reader 00daef69fc59bbefd0424098e96c23c4f10b9613 and the locked CyUI c5b0f8ad818a.
It is presentation compilation evidence, not a full link/distribution build,
default-pin acceptance, desktop interaction test or Linux/macOS validation.
No application, CLI, helper or native fixture was launched.

The coordinated Core integration target a34db1d is committed locally but not
published. Keep the versioned Core pin at 5dc05f4 until publication is authorized;
the Reader and CyUI locks are unchanged too. New analysis.inspect presentation
and additional clangd transformations belong to that later integration. The
inspector change requires no new Core API. GitHub Actions remain paused.

## Diagnostic and context-action interactions — 2026-11-11

Current-file diagnostic navigation now rebases on the caret line after a manual
move instead of continuing from an unrelated old selection. Filtered-out
diagnostics keep their selection identity without showing an unrelated detail.
The panel distinguishes no diagnostics from no filter matches, offers filter
reset and disables navigation when no visible location is navigable.

Context actions use a persistent CyUI text filter for titles, kinds and
unavailability reasons, with result counts and clipped table rows. Filtering
retains original Core action indices and existing availability/revision guards.
Search fields and popups own their keyboard input; Preview activation keeps
preview intent rather than also requesting Apply. Action titles render as text,
including literal ImGui label markers.

Five additional EN/FR entries were generated without changing previous entries.
Regression cases were added to the existing problem-navigation and module-view
suite sources for manual caret movement, filter selection and Enter during text
input. Those native fixtures were neither built nor executed locally.
The updated Windows Release x64 cycode_ui library compiled with zero warnings
and zero errors, BUILD_TESTING=OFF and dependency builds disabled, using the same
explicit development sources recorded above. Source/data and diff checks passed.
This remains a presentation-only compilation check; desktop interaction,
full-link/default-pin and Linux/macOS acceptance are unverified for this change.
Core/Reader/CyUI pins, pre-existing local changes and paused Actions are preserved.

## CyUI code presentation — 2026-11-11

The IDE now pins published CyUI 6173630ad5eb1e585eee1a0e7d3617285563e774.
Core 5dc05f4 and Reader d27e84f remain unchanged. The existing locked Reader's
build-local backend preparation accepts this CyUI without editing either
dependency or copying another editor implementation.

Code, editor and diff views use CyUI's embedded JetBrains Mono Regular 2.304,
shared syntax roles, local 50–300% wheel zoom and brace-scope guide correction.
Each IDE editor shows its current zoom percentage; clicking it resets that view
to 100%. Portable control icons merge into interface fonts only. The existing
font resource and SIL OFL notice match CyUI's original bytes and remain staged.

The build helper accepts --build-dir for an independent configuration. A fresh
Windows Release production build with BUILD_TESTING=OFF rebuilt the locked Core,
CLI/providers, Reader, all selected CyUI modules and the IDE together, including
the 612-page EN/FR offline manual. It used a clean explicit CyUI source at the
new lock; default dependency resolution selects the same published revision.
This avoids mixing libraries built against different native Palette layouts.

Source/data and distribution checks passed, including the font/license hashes,
the staged Core operation manifest and complete offline-reader resources.
Earlier local edits and the previous build remain preserved; Core, Reader and
CyUI sources were not modified. No application, helper or native fixture was
launched, no release was published, and GitHub Actions remain paused. Actual
desktop wheel/font/theme/DPI acceptance and Linux/macOS builds remain unverified.

## Native analysis and shared paged integration — 2026-11-11

Core is pinned to published f5e6261bf8acf22d0b3241622ed4294322724fb9 and CyUI
to 0ba1ba663b4b2bf46d066a32829bc91ea2743cba. Core now owns 252 canonical
operations, including native history status/preparation and plan/receipt status.
The IDE stages the original schemas/permissions and only derives launch metadata.
The canonical EN/FR manual and its UI analysis/inspection routes come from Core.

The Analysis and inspections view separates service lifecycle, each language
backend, file inventory, active-revision diagnostics and bounded compiler traversal.
Jobs run off the UI thread; cancellation is correlated to the view's operation.
Checkpoint restoration uses a zero-sized batch and distinguishes historical from
current-pass observations. No compiler campaign starts on opening the view and
the stopped Unreal campaign is not resumed. Navigation offers explicit refresh;
automatic invalidation from background index progress is not claimed.

Actual saved-source clang-tidy profiles use real compilation databases, revision
guards and native process cancellation. Results retain stale/truncated status,
native output and one-based UTF-8 byte columns. Existing offered clangd actions,
annotations, multi-file Apply/Undo and bounded before/after preview remain native.
The native history inspector prepares multi-file/annotated Undo/Redo for review.

Reader owns PagedTextEditor/PagedTextBackend and CyUI owns PagedCodeEditor. The
IDE backend translates those graphical intents to its persistent project Engine:
native page/line reads, byte-edit preparation, authoritative atomic commit receipts,
native history, complete Save/Save As/close and explicit durable checkpoints.
It creates no LargeText, SpoolStore, independent text session or text Undo stack.
Optional bounded caret metadata refers to native transaction IDs only.
Clipboard and literal search use guarded native bytes and the shared text helpers.
Native line metrics/UTF-16 positions remain distinct from UTF-8/BOM/visual columns.
Paged views receive external native revision updates and retain cancelled typing
and rejected proposals for explicit recovery rather than silent replay.

The versioned Reader lock now selects published 889dd5fd8db8bfabdba4601f5d2a955723c91301,
including the shared paged adapter and the three reviewed integration corrections.
The published revision was retrieved into a clean dependency cache; the IDE build
uses default Reader resolution rather than the active Reader development checkout.
The capability/header gate checks the native operation subset and shared headers.
Reader source publication was explicitly authorized; it creates no IDE release.

The shared editor CMake now consumes a clean Core already selected by an embedding
IDE, checking native/common source API 1, matching Core SOURCE_DIR, tracked Git
cleanliness and the common component's existing one-source-owner guard. Standalone
Reader/editor-only resolution enforces Reader's own published Core lock, now
f5e6261 in Reader 889dd5f. The IDE does not rewrite that independent lock.
Shared adapter corrections keep the widget
drawing while a native edit is pending so CyUI can retain typing, and detect the
first physical newline beyond a page boundary. Pre-change Reader files are backed
up under ignored integration runtime data; other Reader work is preserved.

Ordinary buffers keep the 4 MiB GUI/LSP policy. Paged text has no LSP overlay;
syntax uses complete bounded context up to 32 MiB and explicitly refuses larger
contextual coloration. Native history retains at most 256 transactions and is
invalidated by close/path rebinding, including paged Save As. Explicit checkpoint
publication does not save the source. Baseline conflicts require reconciliation.
Sessions preserve profile/path/caret, not an automatic unsaved paged backup.

Windows Release x64 production compilation/link and the offline EN/FR manual pass
with Core f5e6261, the published locked Reader editor and locked CyUI 0ba1ba6.
Source/data checks, inert staging and Reader resolver checks pass. MSVC /Zs checks
the IDE paged backend fixture, module fixture and shared paged editor fixture;
these fixtures are neither linked as tests nor executed. Prepared cases include
96 MiB text, long-line CRLF/BOM/Unicode, cross-page edits, same-Engine visibility,
stale IDs/revisions, multi-step Undo/Redo, whole saves/Save As, explicit restoration,
external conflicts and typing queued behind a rejected asynchronous proposal.
No native app, CLI, helper, installer or test is launched. Actual runtime/GUI,
clipboard, themes/density/DPI/keymaps and Linux/macOS acceptance remain unverified.
GitHub Actions stay disabled. Source publication on main is separately authorized;
no installer or release is created by this integration.

## CyCodeIDE update identity — 2026-11-11

The current Core pin is published 8b8b7cefef47272871afe7774999f8b838ba1ab1.
The host configures one native CyCode::Updates library for CyCodeIDE,
MrMybal/CyCodeIDE and the independent IDE version before adding the Core target.
Target properties, generated configuration and native product-bound manifests
prevent accepting the historical CyCode/Reader update stream. The Windows helper
is CyCodeIDEUpdater.exe; installation restarts CyCodeIDE.exe after normal save/close
and exclusive installation ownership. Core retains transfer, hashes, leases,
managed-file policy, transactions, journals and recovery. The IDE owns its dialogs,
installer identity and package composition. No dependency implementation is copied.

The package author reuses Core's UpdateProduct, payload/validate_payload,
write_archive, PE resource reader, MCP bundle verifier and installer author.
It preserves the CLI/providers, real isolated MCP, complete help and MSVC runtime;
private data and build trees are excluded. Setup has an independent AppId,
CyCodeIDE-installed.flag and registry/install directory. Actual install/restart,
online replacement and Linux/macOS remain unexecuted under local restrictions.
The owner authorized the separate v0.2.3 Windows release with these limits. See [the update workflow](Updates.md).

## Build and validation commands

```sh
python app/scripts/build.py --fetch
# Only on an explicitly opted-in runner while local native execution is suspended:
cmake -S . -B runtime/build -DBUILD_TESTING=ON
cmake --build runtime/build --config Release --parallel 4 --target cycode_workflow_ui_tests cycode_template_ui_tests cycode_module_tests cycode_image_tests cycode_extension_ui_tests cycode_recovery_ui_tests cycode_resource_ui_tests
ctest --test-dir runtime/build -C Release --output-on-failure --no-tests=error -R "^(workflows_ui|templates_ui|ui_modules|images|extension_ui|recovery_ui|resources_ui)$"
```

The workflow builds the actual pinned native services, shared editor, CyUI and
offline help before those headless view cases. Theme/locale/DPI loops belong to
specific cases; they do not validate OS windows, GPU drivers or multiple monitors.

## Release boundary

The owner authorized the first separate CyCodeIDE v0.2.3 Windows release on main.
The update identity is migrated to CyCodeIDE. Portable/installed replacement and
restart remain unexecuted; release notes record this validation boundary. Historical
updater code remains disabled in this build; its old CMake target is archived in
app/legacy/UpdaterHost.cmake.txt and is not included by production configuration.
No native application, CLI, helper, updater or test binary is run locally while
antivirus removals remain unexplained.
No exclusions, quarantine restores or hidden application launches are used.


## SDK 0.8.0 / IDE 0.2.7 — 2026-12-05

Core b29fdd9436bf3a9b01022f20ee4a1cb8aee4b63d pins SDK 721df76c33e49d7d7b05bb55dc388e2b2207184b (0.8.0). Both MCP and dynamic chat use Core’s compact categorized gateway, shared policies and retained resources. GUI defaults enable Code Mode and the explicit lazy documentation index; no dependency implementation is copied. Reader 6fbc53527121dd2a9ef0a0ea1312060fc3a9ecce supplies the MIT editor API 1. Production compilation is independent of the opt-in isolated native acceptance script. See Docs/AssistantMCP.md for configuration and limits.

Validation for this integration: MSVC Release and GCC Release builds with
BUILD_TESTING=OFF; eight SDK suites across Code Mode ON/OFF using CTest -j4;
14 inert installer/package checks; the opt-in production application suite on
Windows and Linux (MCP advertisement/probe, categories/counts, schemas, retained
paginated grep, principal isolation, parallel calls, simple/chained APIs, chat
with a local HTTP fixture, all access profiles, configuration persistence and
private static-name tracing). The offline manual validates 688 EN/FR pages,
7,038 routes and all 680 legacy addresses. No desktop control, antivirus changes,
remote model account or GitHub Actions was used. Android desktop acceptance and
real account-backed assistant CLIs were not performed. CLI/MCP uses the actual
native Engine; native SDK tests were built in separate opt-in directories.
