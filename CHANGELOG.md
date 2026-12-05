# Changelog

## 0.2.7 — 2026-12-05

- CyMCPSDK 0.8.0 with categorized discovery and schemas on demand.
- Native retained-result grep, embedded Code Mode and lazy bilingual documentation enabled.
- Shared application-owned CyInsight tracing, optional at build time and disabled at runtime by default.
- MIT Windows/Linux application rebuilds; existing access profiles and native tools preserved.


Application versions follow SemVer. The engine version remains independent.

## [0.2.6] - 2026-11-29
<!-- cyinstaller: severity=recommended -->

### Added
- Complete Windows/Linux installers and autonomous portable distributions.
- CyDoc 0.2.0 bilingual documentation with guided navigation, troubleshooting and graphs.
- CyInstaller managed updates, startup confirmation and recovery.
- Local MCP discovery with CyMCPSDK 0.7.5.
- Zig/ZON syntax highlighting and stable manual language selection.

### Changed
- Explicit GitHub verification mode (HTTPS and SHA-256), without a signing key or a claim of cryptographic publisher signatures.
- Portable receipts resolve relative to their own root; Linux Debian packages keep personal data in XDG directories.
- New managed installations propose the CyCodeIDE folder under the existing per-user parent and retain custom destination selection; configuration/data directories stay outside the payload.
- Discovery, downloads, verification and replacement are delegated to the installed CyInstaller engine.

### Packaging correction
- Reuse the validated 0.2.6 binaries; correct the default program folder to CyCodeIDE without changing application version, identity, trust or data paths. Existing installations remain at their recorded locations.

### Migration
- Existing releases migrate manually through a verified offline setup, with an external backup and explicit copying of compatible state.
- Keep the independent data backup and the previous verified installer until the application and imported preferences have been checked.
