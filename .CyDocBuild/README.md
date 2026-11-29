# Build the CyCodeIDE manual

This workspace contains contributor tooling. The generated user manual is `../Documentation/`; assistant instructions ship separately as `DocAI.md`.

## Generate and check

Use Python 3.11+, Node.js 22+, npm and Git. Fetch the pinned Core dependency using the normal IDE build first, or pass its source directory explicitly:

```sh
python -B .CyDocBuild/build.py
python -B .CyDocBuild/build.py --core runtime/deps/cycode --output Documentation
```

`app/scripts/build_documentation.py` remains a compatible entry point for CMake/staging. `--output` may be repeated. `--build-dir` is accepted for old callers; scratch work stays here in `internal/`. No IDE, CLI, installer or native test executable is launched.

`cydoc.lock.json` pins CyDoc 0.2.0 at `9837f815cdaa67e3206f68e15d04f4700f040dbf` and the reviewed npm archive hash. Preparation reads this exact commit from a sibling CyDoc checkout, archives it without changing that checkout, then runs `npm ci` and `npm pack` in an isolated source snapshot. If no sibling checkout is present, it clones into `internal/`. npm dependencies use the committed lockfiles. Archive integrity is checked before installing the local package; a mismatch stops generation.

Do not reset or clean a developer checkout to prepare documentation. Network access is needed only when source/packages are absent. Reading the final export requires neither Node.js nor a server.

## Maintain the content

- `manual/en/` and `manual/fr/` contain IDE-owned overlays. Other shared pages and public operation references are generated from the pinned Core sources in a private temporary workspace, never by editing Core.
- `assets/` contains local application branding and explanatory SVGs.
- `cydoc.config.json` owns the reader identity, navigation aliases and selected image/gallery/graph modules. No Three.js runtime is used.
- `compatibility.json` protects pre-existing page addresses and headings in both languages. Keep stable IDs, explicit anchors, media IDs and aliases when rewriting text.
- Keep authoring notes, validation history and source snapshots in ignored `internal/`, outside content roots. Keep AI instructions in `DocAI.md`.
- Add full English and French pages with matching IDs/anchors and revisions. Translate prose, descriptions, captions and diagrams; do not use copied English as a French placeholder.

The build verifies translations, all internal destinations, legacy addresses, native help topics, local resources, optional modules and license notices. It publishes only into an empty destination or a recognized export whose owned files still match their hashes; unrelated or locally modified files are preserved by stopping with an error.

## Reader fixture

After preparation, the private official source snapshot supplies its locked `happy-dom` development dependency:

```sh
node --test .CyDocBuild/verify-reader.mjs
```

This exercises the exported manifest with the pinned reader in a DOM fixture, with resource loading and network calls disabled. It checks links, language/section navigation, search, the reading path and enabled media controls. It does not prove native F1 launching, visual layout, browser storage restrictions or target-device behavior. Those checks remain subject to the repository's executable restrictions. Do not use GitHub Actions.
