# CyCodeIDE presentation sources

Follow ../AGENTS.md. This directory owns the graphical application and resources;
Core services and native public contracts come from the pinned CyCode dependency.
Do not add native document/semantic owners here or copy dependency implementations.
Keep explicit CyUI targets, locale generation, palette/dp and shared editor API 1.
Normal builds use BUILD_TESTING=OFF and never launch GUI/CLI/updater/test binaries.
Application update flows delegate exclusively to the installed CyInstaller engine
through the IDE process adapter. Reuse Core Process and the SDK/CLI installation
leases; never add a legacy updater fallback or fabricate an installation receipt.
Keep the CyCodeIDE identity/trust distinct from CyCode and Reader. Development
checkouts cannot be replaced in place. Native installer acceptance still requires
the owner's explicit execution exception under ../AGENTS.md.
