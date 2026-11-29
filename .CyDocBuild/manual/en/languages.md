---
id: languages
title: Highlighting and language services
description: Separate syntax modes from completion, diagnostics and refactoring.
section: Work in CyCode
order: 110
revision: 4
---

## Syntax modes {#syntax}

Automatic mode uses file paths and plugin associations. Click the syntax-language label in the editor status bar to choose a manual mode or return to Automatic. The choice is retained for that document/session.

Zig .zig (including build.zig) and ZON .zon (including build.zig.zon) have syntax colouring. This does not supply ZLS, a Zig compiler or semantic analysis. Colours alone do not prove that types are resolved.

## Configure a service {#services}

Open the language-server controls in Problems. Review availability, enable/restart/disable the selected server and adjust its project-specific executable arguments/settings. Additional installed servers can start when their files are opened. Inspection alone does not install a toolchain.

| Language | Service |
| --- | --- |
| C/C++ and Unreal | clangd |
| C# | csharp-ls / Roslyn |
| Rust | rust-analyzer |
| Java | Eclipse JDT LS |
| JavaScript / TypeScript | typescript-language-server |
| HTML / CSS | VS Code language servers |
| Python / GLSL | Pyright / GLSL Analyzer |

Capabilities vary by server. HTML does not advertise the same reference/rename operations as C++; GLSL does not provide every symbol operation. See [shader tools](doc:shaders#compile) for compiler requirements.

## Verse {#verse}

Files ending in `.verse`, including generated `.digest.verse` files, select Verse
automatically. Highlighting covers keywords, primitive types, `@editable`
attributes, `<public>` / `<suspends>` specifiers, call names, numbers, strings
and interpolation expressions. `#`, nested `<# ... #>` and indented `<#>`
comments retain their state across lines.

```verse
score_counter := class:
    var Score:int = 0
    Add(Amount:int)<transacts>:void =
        set Score += Amount
```

This syntax mode does not start a Verse language server or compile UEFN projects.
Verse compilation and live Fortnite integration are not included.
See the [Book of Verse](https://verselang.github.io/book/00_overview/) for the language.
