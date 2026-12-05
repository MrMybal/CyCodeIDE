<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="Docs/Manual.md">Manual</a><br>
      <a href="https://github.com/MrMybal/CyCodeIDE">Repository</a><br>
      <a href="VERSION.md">Version notes</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="icons/CyCode.png" alt="CyCodeIDE" width="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Application license</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>IDE version</sub><br><a href="VERSION.md"><strong>0.2.7</strong></a><br><strong>IN DEVELOPMENT</strong></p>
      <p><a href="https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7"><strong>Download</strong></a><br><sub>Windows / Linux x64 · installer / portable</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCodeIDE</h1>

A native IDE for editing code, exploring projects and working with development tools.

> **CyCodeIDE 0.2.7 · Windows / Linux x64 · 2026-11-29**
>
> Connect an assistant by local MCP URL with Free, or keep your selected access profile.
> Read the [version notes and limitations](VERSION.md).
> [Download installer or portable ZIP](https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7)
> · [Version notes](VERSION.md).

## About CyCodeIDE

Write and explore code, inspect problems and preview changes in one workspace.
Arrange panels and windows to suit your project, then use the build, debugging
and version-control tools you have configured.

Completion, navigation and analysis depend on the language server and tools
configured for your project. The
[manual](Docs/Manual.md)
explains how to get started.

## Features

- **Code editing:** syntax highlighting, Undo/Redo, JetBrains Mono, shared text size/zoom and an optional minimap.
  Also supports [Zig/ZON syntax and manual language selection](Docs/SyntaxLanguages.md), without bundled Zig semantic tooling.
- **Code assistance:** completion, symbol navigation, diagnostics and previews of
  suggested changes with your configured language server.
- **Analysis and inspections:** inspect project files, pause and resume analysis,
  and run clang-tidy checks for C++.
- **Large text files:** paged UTF-8 editing, search, selection and saving.
  See the [current limits](VERSION.md).
- **Project tools:** build, debugging and version-control panels.
- **Workspace:** dockable panels, multiple windows, themes and configurable shortcuts.
- **Application updates:** CyInstaller handles installed and portable updates, relaunch and rollback. The portable stays independent after moving its folder. See the [migration guide](Docs/Updates.md).
- **Integrated assistant:** streamed conversations, cancellation and saved history,
  with configurable access to the current project. Open **View → Assistant**.
  Code Mode and documentation on demand are enabled in the MCP panel; discover tools and filter retained results before sending them to an assistant.
- **CLI and MCP:** work with an external assistant or terminal on the current
  window’s live documents. Local MCP defaults to **Free**, connecting by URL alone;
  Local controlled, Token only and Protected remain available. See the
  [assistant and automation guide](Docs/AssistantMCP.md). Also publishes local MCP discovery metadata for CyMCPHub (SDK 0.8.0).
- **English and French:** selectable interface language and a bilingual manual
  available offline with the application.

---

## Installation

Download the [Windows or Linux x64 distributions](https://github.com/MrMybal/CyCodeIDE/releases/tag/v0.2.7).

- **Windows 10/11 x64:** offline `.exe` installer or complete `-portable.zip`.
- **Linux x64 (Ubuntu 24.04):** `.run` installer, local `.deb` package or complete `-portable.zip`. The `.deb` needs administrator rights to install; no publisher APT repository is added.

The Windows setup proposes `%LOCALAPPDATA%/Programs/CyCodeIDE`; the Linux `.run` proposes `~/.local/opt/CyCodeIDE`. You can choose another folder with the required permissions. Existing installations keep their recorded location; see [installation locations and relocation](Docs/Updates.md#installation-location).

Extract the complete portable archive before launching `CyCodeIDE.exe` (Windows) or `CyCodeIDE` (Linux). An OpenGL driver is required. Portable settings remain under `data/` in that copy. Files named `-portable-payload.zip` are updater inputs, not the user-facing portable distribution.

Updates use the configured GitHub repository, HTTPS and SHA-256. **This release does not use a cryptographic publisher signature.** Never supply a GitHub token to the updater. Existing versions through 0.2.5 first migrate through the new offline installer or a separately extracted portable; see [updates and data preservation](Docs/Updates.md).

### Read the manual

Use the [English manual](Docs/Manual.md)
or [French manual](Docs/Manual.fr.md)
for help access and reading paths. In the application, use **Ctrl+F1** to open the bundled manual or **Shift+F1** for the current tool.

The offline manual needs no server, account or Internet connection. Keep the
complete `app/Documentation/` folder, including `DocData/`, beside the application.

## Source, build and required libraries

Build tools: **CMake 3.24+**, **Python 3.11+**, **Git** and a **C++20** toolchain.
Windows builds use the Visual Studio 2022 C++ x64 tools. Linux/macOS source builds
require Ninja and platform OpenGL development libraries; their current validation
status is recorded in the [version notes](VERSION.md).
**Node.js 22+ and npm** generate the bundled manual.
Development sources using SDK 0.8.0 also require **libcurl development files**
(`CURL::libcurl`). Use `--curl-root <libcurl-prefix>` or `CURL_ROOT` for a custom
installation; Windows builds also recognize the local SDK’s prepared curl prefix.

```sh
git clone https://github.com/MrMybal/CyCodeIDE.git
cd CyCodeIDE
python app/scripts/build.py --fetch
```

The build script fetches the required libraries. Documentation generation builds the
locked CyDoc sources and checks the complete English/French offline export; see
the [documentation build guide](.CyDocBuild/README.md). On Windows, the application is
written to `runtime/build/app/Release/CyCodeIDE.exe`.
See the [development guide](Docs/Extraction.md) for dependency selection,
separate build directories and validation commands.

---

## License

**CyCodeIDE’s original source uses the [MIT License](LICENSE) (`MIT`).**
See [COPYRIGHT](COPYRIGHT). Dependencies retain their own licenses and notices.

### Native components and interface

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [CyCode Core](https://github.com/MrMybal/CyCode) | [MIT](https://github.com/MrMybal/CyCode/blob/main/LICENSE) | Shared native project services, documents and CLI. |
| [CyCodeReader editor](https://github.com/MrMybal/CyCodeReader) | [MIT](https://github.com/MrMybal/CyCodeReader/blob/main/LICENSE) | Shared graphical editor source API 1. |
| [CyUI](https://github.com/MrMybal/CyUI) | [MIT](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/LICENSE) | Selected interface, code, comparison and panel modules. |
| [CyMCPSDK](https://github.com/MrMybal/CyMCPSDK) | [MIT](app/licenses/CyMCPSDK.txt) | Assistant, native tool registry, CLI and MCP. |
| [CyInstaller](https://github.com/MrMybal/CyInstaller) | [MIT](app/licenses/CyInstaller.txt) | Local engine for setup, GitHub/SHA-256 updates and rollback. |
| [Dear ImGui](https://github.com/ocornut/imgui) | [MIT](https://github.com/ocornut/imgui/blob/d682dc41f58b98c9343ffbaa7d94f07e9024b3ca/LICENSE.txt) | Shared native UI and SDL/OpenGL backends. |
| [SDL3](https://github.com/libsdl-org/SDL) | [zlib](https://github.com/libsdl-org/SDL/blob/release-3.4.18/LICENSE.txt) | Native windows, input and platform integration. |
| [ImGuiColorTextEdit](https://github.com/goossens/ImGuiColorTextEdit) | [MIT](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/third_party/texteditor/LICENSE) | CyUI editor backend; Reader adapts build-local copies. |
| [Lexilla / Scintilla](https://github.com/ScintillaOrg/lexilla) and [SciTE properties](https://github.com/mirror/scite) | [Permissive component notices](https://github.com/MrMybal/CyUI/blob/e8ccec0a96ed820fc46e86059e010efafcef687e/THIRD_PARTY_NOTICES.md) | Lexical engines, public headers and keyword data; no Scintilla editor UI. |
| [Tree-sitter and grammars](https://github.com/tree-sitter) | [MIT; component notices](app/THIRD_PARTY_NOTICES.md) | Shared editor syntax parsing. |
| [stb_image](https://github.com/nothings/stb) | [MIT or Unlicense](app/THIRD_PARTY_NOTICES.md) | Image decoding. |
| [libwebp](https://github.com/webmproject/libwebp) | [BSD-style and patent grant](app/THIRD_PARTY_NOTICES.md) | Decoder-only image support. |
| [PCRE2](https://github.com/PCRE2Project/pcre2) | [BSD-3-Clause with PCRE2 exception](app/THIRD_PARTY_NOTICES.md) | Core UTF-8 snippet matching. |
| [utf8proc](https://github.com/JuliaStrings/utf8proc) | [MIT and Unicode data terms](app/THIRD_PARTY_NOTICES.md) | Core Unicode snippet casing. |
| [Monocypher](https://monocypher.org) | [BSD-2-Clause or CC0-1.0](app/THIRD_PARTY_NOTICES.md) | Core package signature verification. |
| [TinyXML2](https://github.com/leethomason/tinyxml2) | [zlib](app/THIRD_PARTY_NOTICES.md) | Core XML project data. |
| [libvterm](https://www.leonerd.org.uk/code/libvterm/) | [MIT](app/THIRD_PARTY_NOTICES.md) | Native terminal emulation. |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](app/THIRD_PARTY_NOTICES.md) | Native JSON data and protocols. |
| [JetBrains Mono 2.304](https://github.com/JetBrains/JetBrainsMono) | [SIL OFL 1.1](app/resources/fonts/JetBrainsMono-OFL.txt) | Embedded code font and offline fallback. |
| [Roboto](https://github.com/googlefonts/roboto-2) | [Apache-2.0](app/resources/fonts/Roboto-LICENSE.txt) | Offline interface font fallback. |
| [Microsoft Codicons 0.0.36](https://github.com/microsoft/vscode-codicons) | [CC BY 4.0](app/resources/fonts/Codicons-LICENSE.txt) | Adapted, renamed CyCode Controls icon font. |

### Documentation and optional tools

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [CyDoc 0.2.0](https://github.com/MrMybal/CyDoc) | [MIT](https://github.com/MrMybal/CyDoc/blob/9837f815cdaa67e3206f68e15d04f4700f040dbf/LICENSE) | Offline reader with image, gallery and graph modules. |
| [marked 17.0.6](https://github.com/markedjs/marked) | [MIT](https://github.com/markedjs/marked/blob/v17.0.6/LICENSE.md) | Build-time Markdown compilation. |
| [PrismJS 1.30.0](https://github.com/PrismJS/prism) | [MIT](https://github.com/PrismJS/prism/blob/v1.30.0/LICENSE) | Build-time documentation syntax highlighting. |
| [esbuild 0.25.12](https://github.com/evanw/esbuild) | [MIT](https://github.com/evanw/esbuild/blob/v0.25.12/LICENSE.md) | Build-time documentation bundling. |

Language servers, compilers, debug adapters and optional AI services
retain their own component terms. They are separate prerequisites or selected
runtime packages, rather than universally bundled features. See the
[third-party notices](app/THIRD_PARTY_NOTICES.md) for their scope.

These tables index the main components and do not replace complete transitive
notices. Keep distributed license texts, font notices and
`Documentation/DocData/licenses/` with their components.

## References and links

- [English manual](Docs/Manual.md) · [Manuel en français](Docs/Manual.fr.md).
- [Source repository](https://github.com/MrMybal/CyCodeIDE) · [Version notes and limitations](VERSION.md).
- [CyCode Core](https://github.com/MrMybal/CyCode) · [CyCodeReader](https://github.com/MrMybal/CyCodeReader) · [CyUI](https://github.com/MrMybal/CyUI).

<details>
<summary><strong>AI Usage</strong></summary>

- [Start here: repository instructions](AGENTS.md) — scope, important guides and development restrictions.
- [Implement the interface](app/AGENTS.md) — CyUI presentation and shared service ownership.
- [Integrate Core](https://github.com/MrMybal/CyCode/blob/36c7f630f4888bd0757ed5026f08b9acce1c76f5/app/Docs/CoreExtraction.md) — pinned native architecture and source contracts.

</details>
