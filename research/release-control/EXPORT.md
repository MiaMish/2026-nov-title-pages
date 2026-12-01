# Curated publication export

`dataset/` is the reviewed preparation source. The independent publication checkout is a release mirror with fresh history, not another research tree. Its distributed maintenance notes are in `dataset/MAINTAINING.md`; historical release instructions are retained here in `PUBLICATION_RELEASING_HISTORY.md`. Runtime reproduction in that repository never needs this preparation checkout.

## First export

After the source has been validated and its `SHA256SUMS` refreshed, run from this repository root:

```sh
python3 research/scripts/export_publication.py \
  --destination /path/to/early-modern-mathematical-title-pages \
  --init-git \
  --manifest research/release-control/export-transfer.json
```

The script copies the current `dataset/` **contents as the new repository root**, byte-for-byte, and optionally runs `git init -b main`. It does not import history, create a remote, commit, push, change visibility, tag a release or publish to Zenodo. It checks the complete source manifest before copying and refuses symlinks or unreviewed top-level paths. The bundled `.gitattributes` disables line-ending conversion so committed and cloned bytes match the checksums. `.git`, bytecode/caches, OS metadata and virtual environments are excluded using the same policy as standalone validation.

Verify both levels from the exported checkout using its `README.md`, inspect it, and create its first commit only after checks pass. Create GitHub hosting explicitly with `gh repo create MiaMish/early-modern-mathematical-title-pages --private`; add the intended remote and push `main`. Check `isPrivate` after creation/push. No release or tag is required for the private initial export.

## Future synchronisation

1. Make accepted changes in the preparation source, preserving frozen inputs and scientific decisions unless explicitly revised. Record scope/manuscript effects in `CHANGES.md`, run the applicable checks and commit the source changes.
2. Fetch/pull the publication checkout as appropriate, preserving any independently made work. Require a clean publication working tree. Never force-push or overwrite unpublished changes.
3. Run a read-only comparison:

   ```sh
   python3 research/scripts/export_publication.py --destination /path/to/publication-checkout --check
   ```

4. After reviewing the source and proposed difference, run the same command with `--update` in place of `--check`, optionally writing a new `--manifest` outside the publication checkout. The update requires a clean independent Git checkout and may remove only paths listed in the preceding publication manifest; it preserves `.git` and history. It never silently accepts arbitrary destination files for deletion.
5. Re-run both exported checks, review/commit/push the publication diff, and use `MAINTAINING.md` for release maintenance. Do not casually reinitialise history for later releases.

The original historical release-boundary baseline is preserved. The author's approval of publication preparation is recorded in `CHANGES.md`; the export transfer report records the exact current approved candidate bytes. A successful export or check does not silently reset the historical baseline or resolve an outstanding rights question.
