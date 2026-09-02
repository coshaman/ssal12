# Frozen pre-clean submission artifacts

Frozen: 2026-09-02 KST.

This tree preserves the superseded writing and validation artifacts that were
active before the focused Combinatorica submission and its current validation
package were separated.  It is recovery/provenance material only.

- `writing/` preserves retired manuscripts, proof/frontier/venue notes, and the
  consolidation plan/provenance.
- `validation/` preserves the retired broad artifact/reproduction suite, the
  earlier signed-grid verifier, and its frozen audit ZIP.
- `ARCHIVED_FILES.tsv` maps every original path to its archive path and records
  byte count, mode, and pre-move SHA-256.
- `CHECKSUMS.sha256` verifies the archived payload and archive metadata.

Current active paths are:

- writing: `writing/combinatorica/`;
- validation: `validation/`.

Do not import, edit, or package files from this archive for the current
submission.  Restore only deliberately for historical reproduction.
