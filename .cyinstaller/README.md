# CyCodeIDE release authoring

The permanent ID is `mrmybal.cycodeide`; release repository `MrMybal/CyCodeIDE` remains public. CyInstaller 0.1.1 is pinned to `6026757a0f239acae66dffa23233177b0d38a8c7` and built locally with native tests disabled. `engine-assets.lock.json` retains the historical 0.1.0 download checksums; it is not the engine selected for this release. The compiled engine-build.json records both current binary hashes. Verify an archive before executing it, and keep both engine binaries with their provenance record.

The active manifest explicitly selects `signing.mode: github`. It needs no key, `--key`, signing workflow or external verifier. Do not call a hash check a publisher signature. Never downgrade an existing Ed25519/root-authority installation through an ordinary update. Earlier public CyCodeIDE packages use a different updater and need the documented first migration.

## Application name and existing locations

Keep `app.name` equal to CyCodeIDE. The user-install default is `{programs}/{app.name}` and `install.allow_custom_dir` stays true. Preserve the existing parent and allow permitted custom destinations. Shortcuts and uninstall labels use the real product name; keep `_cyinstall/` and engine executable names intact.

Existing suffixed installations keep their recorded location. Support relocation only through verified backup plus normal uninstall/reinstall preserving external data; never rename a managed directory or alter receipts/registry. Historical `CyCodeIDE-CyInstaller` data paths stay unchanged, including the compiled Debian XDG adapter, so no native recompile or data migration is required for this correction. Do not invent another suffix for an occupied target.

Reviewed instructions: [CyInstaller main guide](https://github.com/MrMybal/CyInstaller/blob/d0d6ae28e4cbcf3139e97bcb7a42d1e33fa17e79/Documentation/DocData/guides/CYINSTALLER-INTEGRATION.fr.md).

## Build and package locally

Use the clean pinned Core, Reader, SDK and CyUI sources with `app/scripts/build.py`; ordinary compilation keeps `BUILD_TESTING=OFF`. `app/scripts/package_windows.py` remains the compatible entry point and now accepts verified Windows or Linux build metadata. It checks source/binary receipts, complete resources, local help, runtime tools and notices before writing a new payload folder.

```text
python app/scripts/package_windows.py --build <build> --output <NEW-output> --cyinstall <verified-engine>/cyinstall.exe --mcp-bundle <Windows-stdlib-bundle> --tools-root <locked-tools>
```

For a packaging-only correction with unchanged compiled inputs, reuse the validated Release build and its binary/source receipts. Regenerate the offline manual with its dedicated script; do not invoke a native build. Record the original compiled-source revision and the packaging revision separately when reusing release binaries.

On Linux select `cyinstall`, the Linux build and Linux tools; no embedded Windows Python/CRT is copied. For later CyInstaller releases add `--previous <previous-update.json>`. Do not pass a legacy IDE updater manifest. The wrapper never publishes or installs by itself. The official engine creates setup, update payload, complete portable, portable payload, engine, application manifest, update.json and SHA256SUMS. Publish the whole coherent set. Merge multi-platform update metadata only with both complete platform records, preserving every platform hash and link.

Linux `.run` and `.deb` come from the Linux engine. No publisher APT repository is configured. APT installs a verified local `.deb`; the application's local engine remains responsible for checks/downloads. Portable roots retain `data/settings`, `data`, `data/cache`, `data/logs` and `profiles`; only CyInstaller generates their receipts.

## Release verification

Use isolated destinations and data roots for installer/portable acceptance. Exercise the actual app's update action, normal save/close, relaunch argument, startup/confirm, corrupted payload refusal, two moved portable copies, independent installed copies and available rollback. Do not invent success from source/DOM checks. Native launches remain forbidden by default in AGENTS.md; the owner's explicit exception is scoped to the authorized release tests.

Scan publishable source, pushed history and extracted distributions with Gitleaks. Keep reports, credentials, private state and build trees out of artifacts. Use the normal owner identity with GitHub noreply and no AI co-author. Actions stay disabled; inspect remote workflow states before push/tag/publication. Follow [user migration guidance](../Docs/Updates.md).
