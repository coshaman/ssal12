# Canonical permutation-profile paper

**Active submission source (2026-08-31):** `revision/manuscript.tex`

This repository is the sole active scientific successor of the overlapping
`ssal10-high`, `ssal12`, and `ssal13-temp1` permutation-profile manuscripts.
The consolidated paper is titled:

> *Every-Order Near-Balanced Permutations: Exact Profiles, Transport, and
> Growing Pattern Length*

Build and verify from the repository root with an absolute output path outside
the repository:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B revision/reproduce.py \
  --out /absolute/path/to/new/output
```

`ssal10-high` and `ssal13-temp1` are provenance/verification sources only and
are retired as standalone submissions. See `CONSOLIDATION_PROVENANCE.md` for
the exact absorption and exclusion map.
