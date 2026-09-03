# Near-balanced permutation profiles

## Active writing package

The sole writable submission source is:

`writing/combinatorica/main.tex`

Target: **Combinatorica**.

Build and package:

```bash
cd writing/combinatorica
./build.sh
./package.sh
```

The clean paper is a focused 30-page article proving the all-size fixed-pattern discrepancy theorem (with an explicit fixed-pattern limsup coefficient, the quantitative growing-pattern prefactor `14/3+O(1/k+k^2/N)` for `k->infinity` and `k=o(N^(1/2))`, absolute density balance for `k=o(N^(1/3))`, and relative balance for `k! k^3=o(N)`), exact complete-rectangle profiles, square-aspect optimality for every `k >= 5`, the exceptional four-point aspect optimum, and an aspect-optimized all-size four-profile limsup bound. The former growing-pattern factorial ledgers, perturbation calculus, packet transport, and square-obstruction program are not claims of this submission.

## Active validation package

The sole active computational validation path is `validation/`.  It contains
only checks for claims retained by the focused submission.

```bash
./validation/run.sh
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
./validation/package.sh
```

The middle command is the dedicated finite audit for the published square
coefficient comparison.  Current validation deliverables are written to
`validation/release/`.

With unchanged source, repeated writing and validation package runs produce
byte-identical PDFs, ZIP archives, and text reports.

## Frozen recovery archive

All superseded writing and validation artifacts are preserved under
`archive/2026-09-02-pre-clean-submission/`, with an original-path manifest and
SHA-256 checksums.  The archive is provenance/recovery material only and is not
an active writing, validation, build, or packaging path.

## Submission authority

No upload, public release, license acceptance, or submission is authorized by repository preparation. See `writing/combinatorica/AUTHOR_CONFIRMATION_REQUIRED.md`.
