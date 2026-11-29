# CyCodeIDE manual

[Français](Manual.fr.md)

Open the bundled manual with **Ctrl+F1**, or use **Shift+F1** for help about the current tool. F1 also opens help in the Rider and Visual Studio keymaps; the VS Code keymap keeps it for the action palette.

The manual is available in English and French. Change the language in its header: the current page and section stay selected. No account, server or Internet connection is needed for reading. Search with **Ctrl+K**; filters distinguish guides, API references and media. Personal notes and bookmarks stay in the browser when local storage is available.

## Choose a reading path

| Task | Pages in the manual |
| --- | --- |
| First project | Overview → First steps → Find your way around → Settings |
| Edit and find code | Editing → Search → Language services |
| Understand a problem | Troubleshooting → Diagnostics → Analysis progress |
| Build or compare changes | Projects → Build → Version control |
| Connect an assistant | Assistant and MCP; also see the [connection guide](AssistantMCP.md) |
| Install or update | Installation → Application updates; also see [updates and recovery](Updates.md) |

The interface map is an explanatory illustration. Images and diagrams enlarge inside the reader window. The project workflow graph also has a text view and links to the relevant instructions.

## Open the files directly

In an installed distribution, open `app/Documentation/Documentation.html` beside `CyCodeIDE.exe`. Keep the whole `app/Documentation/` directory, including `DocData/`. If help is missing, reinstall the complete distribution rather than copying only the HTML file.

In a source checkout, the generated export is `Documentation/Documentation.html`. It uses CyDoc 0.2.0; [generation instructions](../.CyDocBuild/README.md) are kept separately from the user manual. This source manual can describe development features beyond the latest published release; check the [version notes](../VERSION.md).
