# CyCodeIDE development

Read README.md, Docs/Extraction.md and the pinned CyCode app/Docs/CoreExtraction.md.
This repository owns only the IDE presentation; reuse CyCode::Core for native
services and Reader editor API 1 for graphical editing. Never fork contracts,
semantic indexes or document transactions. Read Core's app/AGENTS.md too.
Use the pinned CyUI modules, palette roles and dp/style; no vendor source edits.
Preserve locales, keymaps, themes, multi-window behavior and native revisions.
Ordinary builds keep BUILD_TESTING=OFF. Do not launch GUI/CLI/helper/native test
executables locally while antivirus removals remain unexplained; no exclusions,
restores or rebuild/retry loops. Use source checks and production-only builds.
Do not publish an installer/release until its new identity and updates are migrated.
Never publish runtime/data, credentials, private sample projects or machine paths.

English UI is the default, French is selectable. Add labels in app/scripts/write_locales.py and regenerate app/locales/ui.json here. Core retains only a compatibility entry for that generator. The IDE derives its catalogue launch metadata at staging; operation IDs, schemas and permissions remain Core-owned.

## GitHub Actions paused by the owner (2026-11-09)

- Do not launch, rerun, enable or add automatically triggered GitHub Actions workflows without new explicit authorization. The owner paused Actions to preserve the account's remaining minutes.
- CyCode, CyCodeIDE and CyCodeReader workflows are manually disabled on GitHub. Keep them disabled. Do not push changes that could trigger Actions; any separately authorized push must preserve this pause.
- Use source/data checks and production-only local builds within the existing antivirus restrictions. Record unexecuted platform/native checks honestly; do not replace CI with local native test launches or change antivirus/billing settings.
