# Changelog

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
- New managed installations use a separate per-user folder and distinct configuration/data directories outside the payload.
- Discovery, downloads, verification and replacement are delegated to the installed CyInstaller engine.

### Migration
- Existing releases migrate manually through a verified offline setup, with an external backup and explicit copying of compatible state.
- Keep the previous installation until the new application and its imported preferences have been verified.
