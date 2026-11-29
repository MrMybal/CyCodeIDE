# CyCodeIDE installation and updates

[Français](Updates.fr.md)

CyCodeIDE 0.2.6 uses CyInstaller for Windows/Linux installations and autonomous portable copies. The permanent application ID remains `mrmybal.cycodeide` and releases come from `MrMybal/CyCodeIDE`.

## Choose a distribution

| Format | Use |
| --- | --- |
| Windows `-setup.exe` | Install the application and its local engine. |
| Linux `-setup.run` | Per-user CyInstaller installation. |
| Linux `.deb` | Install the verified local package with APT; no publisher repository is required. |
| `-portable.zip` | Extract the complete folder, then run the application. |
| `-portable-payload.zip` | Updater input; use the complete portable archive for a first installation. |

An OpenGL driver and the project's own compilers/language servers remain prerequisites. Linux packages target x64 Ubuntu 24.04. Optional Python compatibility commands use system Python 3 on Linux.

## Verification policy

This release explicitly uses **GitHub mode without a key**: the configured repository, HTTPS and SHA-256 protect the distribution path and file integrity. It does **not** claim a cryptographic publisher signature. No GitHub credential is embedded. A private repository would require release assets accessible without authentication for online checks/downloads.

An installation that has already adopted Ed25519 or a root authority refuses a downgrade to GitHub mode through an ordinary update. Keep that trust chain or perform an explicit independent migration. Published CyCodeIDE versions through 0.2.5 use the former updater, not an established CyInstaller Ed25519 chain.

## Migrate an older installation

Save work and close the old application. Keep a complete independent backup of its `data/` outside both application folders. Leave projects at their own locations.

For an installed copy, run the new offline setup into a **separate empty folder**. For an old portable, extract the new complete portable into a separate folder. Transfer compatible settings/history explicitly; do not copy an old updater, cached executable, descriptor or registration into `_cyinstall/`.

The optional `app/scripts/migrate_cyinstaller_state.py` shows a plan first. Copying requires `--apply --confirm-apps-closed`, a NEW independent backup and conflict-free destinations. It never deletes the original data. Retain the old copy until preferences, MCP access choices, sessions and conversations are checked.

## Use application updates

Open **View → Application updates → Open CyInstaller update window**. The engine next to this copy under `_cyinstall/` handles channels, notes, Later/Skip, download, integrity checks, replacement and rollback. Save or discard using the existing IDE dialogs when an accepted update requests normal closure. Cancelling closure keeps the application open. Other copies and installations are independent; no forced termination is configured.

Manual checks run without `--auto`; startup checks use it. Errors never mean “up to date”. Startup confirmation and `--cy-updated-from` belong to the lifecycle; the version argument is never opened as a project. A healthy initialized workspace confirms its start. Repeated failed starts can offer rollback.

## Data locations

- Windows installed: `%APPDATA%/Cyberalien/CyCodeIDE-CyInstaller/config` for preferences; `%LOCALAPPDATA%/Cyberalien/CyCodeIDE-CyInstaller/data` for assistant data, with cache/log siblings.
- Linux `.deb`: per-user XDG directories below `Cyberalien/CyCodeIDE-CyInstaller`, not `/opt`, `/etc` or `/var/lib` for personal data. The `.run` uses the paths recorded by its installation.
- Portable: `data/settings`, `data`, `data/cache`, `data/logs`; `profiles/` is also preserved. Paths are resolved from **this portable root**, never the working directory. Move the whole folder with `_cyinstall/` and its data.

Missing or invalid engine/metadata requires repair or a known complete distribution. The application never manufactures a receipt or silently falls back to the old updater. Keep backups before repair, rollback or uninstall.
