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

## Installation location

The Windows per-user setup proposes `%LOCALAPPDATA%/Programs/CyCodeIDE`. The Linux `.run` proposes `~/.local/opt/CyCodeIDE`. Both let you choose another empty destination with the required permissions. The product name and final default folder are **CyCodeIDE**; Program Files is not imposed. The `.deb` retains its package-managed `/opt/mrmybal.cycodeide` location; use `.run` for a custom Linux destination.

A new default does not relocate an existing installation. An installation already registered under `CyCodeIDE-CyInstaller` keeps that actual path during repair or update. Shortcuts and uninstall display names remain CyCodeIDE.

To move a managed installed copy, save work, close every instance and keep an independent backup of its recorded configuration/data and any installation-local `data/`. Uninstall through its registered CyInstaller uninstaller **without `--clean`**, then run the corrected setup in the normal or chosen empty destination. Keep the same scope, application ID and verification policy. Existing external data locations stay unchanged; restore compatible local data only after reviewing the migration plan. Never rename an installed directory or edit receipts/registry paths by hand.

If the normal destination contains an unrelated or legacy installation, identify it, back up its data and run its verified uninstall/migration procedure before setup. Do not delete unidentified files or add an installer suffix to bypass the occupied-folder check.

## Verification policy

This release explicitly uses **GitHub mode without a key**: the configured repository, HTTPS and SHA-256 protect the distribution path and file integrity. It does **not** claim a cryptographic publisher signature. No GitHub credential is embedded. A private repository would require release assets accessible without authentication for online checks/downloads.

An installation that has already adopted Ed25519 or a root authority refuses a downgrade to GitHub mode through an ordinary update. Keep that trust chain or perform an explicit independent migration. Published CyCodeIDE versions through 0.2.5 use the former updater, not an established CyInstaller Ed25519 chain.

## Migrate an older installation

Save work and close the old application. Keep a complete independent backup of its `data/` outside both application folders. Leave projects at their own locations.

For an installed copy, make the normal or deliberately chosen destination empty through the verified old uninstall/migration procedure before running setup. If the old application is elsewhere, confirm that its uninstaller cannot remove the new destination or shared data. For an old portable, extract the new complete portable into a separate folder. Transfer compatible settings/history explicitly; do not copy an old updater, cached executable, descriptor or registration into `_cyinstall/`.

The optional `app/scripts/migrate_cyinstaller_state.py` shows a plan first. Copying requires `--apply --confirm-apps-closed`, a NEW independent backup and conflict-free destinations. It never deletes the original data. Retain the old copy until preferences, MCP access choices, sessions and conversations are checked.

The corrected 0.2.6 packages reuse the validated 0.2.6 executables. An existing 0.2.6 installation does not receive a new SemVer update solely for this packaging correction. CyInstaller 0.1.0 leaves same-version update checks unchanged. Repair uses the exact originally installed payload. To adopt these corrected packages on an existing 0.2.6 installation, follow the controlled uninstall/reinstall procedure above, keeping its current folder or deliberately choosing another one.

## Use application updates

Open **View → Application updates → Open CyInstaller update window**. The engine next to this copy under `_cyinstall/` handles channels, notes, Later/Skip, download, integrity checks, replacement and rollback. Save or discard using the existing IDE dialogs when an accepted update requests normal closure. Cancelling closure keeps the application open. Other copies and installations are independent; no forced termination is configured.

Manual checks run without `--auto`; startup checks use it. Errors never mean “up to date”. Startup confirmation and `--cy-updated-from` belong to the lifecycle; the version argument is never opened as a project. A healthy initialized workspace confirms its start. Repeated failed starts can offer rollback.

## Data locations

The historical `CyCodeIDE-CyInstaller` names below are retained **data** locations, not the program folder or product display name. This packaging correction does not rename them or move personal data.

- Windows installed: `%APPDATA%/Cyberalien/CyCodeIDE-CyInstaller/config` for preferences; `%LOCALAPPDATA%/Cyberalien/CyCodeIDE-CyInstaller/data` for assistant data, with cache/log siblings.
- Linux `.deb`: per-user XDG directories below `Cyberalien/CyCodeIDE-CyInstaller`, not `/opt`, `/etc` or `/var/lib` for personal data. The `.run` uses the paths recorded by its installation.
- Portable: `data/settings`, `data`, `data/cache`, `data/logs`; `profiles/` is also preserved. Paths are resolved from **this portable root**, never the working directory. Move the whole folder with `_cyinstall/` and its data.

Missing or invalid engine/metadata requires repair or a known complete distribution. The application never manufactures a receipt or silently falls back to the old updater. Keep backups before repair, rollback or uninstall.
