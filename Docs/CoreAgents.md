# Use CyCode Core while developing CyCodeIDE

This page is for coding assistants and contributors. It is separate from the user manual. Follow [repository instructions](../AGENTS.md), [presentation instructions](../app/AGENTS.md) and the pinned Core's `app/Docs/CoreAgents.md` / `app/Docs/NativeAutomation.md`.

The current integration uses **CyMCPSDK**, not CyToolsCore. Discover the actual tool catalogue and schemas from the connected Core or IDE before calling an operation. Native discovery can use `cycode_cli --sdk --workspace <project> mcp`; the user's chosen MCP profile still applies. Free is the default for previously unset local access choices; keep existing explicit choices.

For the IDE's unsaved documents, connect to its live Engine. An independent headless process has its own document state. Read issued revisions, use the operation's documented position encoding, preview guarded changes, apply explicitly and save deliberately. Never store private descriptors, tokens, local assistant configuration or provider credentials in Git.

Compiler navigation and diagnostics require a real compilation context and available backend. Syntax colours alone do not demonstrate compiler analysis. Use the pinned service operations for project discovery, compiler commands, definitions, references and diagnostics; do not create a second semantic index in the IDE.

Native acceptance is subject to AGENTS.md and the owner's explicit scope. Do not launch tests, installers or GitHub Actions merely because configuration or source checks succeed.
