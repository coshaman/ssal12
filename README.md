# Near-balanced permutation profiles

## Active writing package

The active submission sources are:

`writing/combinatorica/main.tex` and its included `sharp_four.tex`.

Target: **Combinatorica**.

Build and package:

```bash
cd writing/combinatorica
./build.sh
./package.sh
```

The current article keeps one explicit, k-independent family Pi_N with the optimal fixed-k discrepancy exponent at every size. It also proves relative profile-density balance for k=o(N^(1/4)), with error O(k^2/sqrt(N)); the absolute-density guarantee for k=o(N^(1/3)) remains. The fixed-k limsup coefficient is bounded by Lambda_k/2^(k-1)+(3k-1)/(k!(k-1)!), where Lambda_k is the exact square coefficient.

Exact rectangular profiles lead to a separate explicit Sigma_N family. Its eventual 24/29-point insertion rule has four-pattern limit 1/144, and a four-pattern contrast proves optimality within the stated bounded-prefix-row, bounded-insertion class, not over arbitrary permutations.

A separate nonconstructive theorem characterizes the best constant at each fixed k and prescribed positive aspect by an exact additive LP. Within these completion classes, square aspect is optimal for k=4,5,7,8; at k=6 the minimizing aspects are 2-2*sqrt(3)/3 and its reciprocal. The finite values have exact rational or Q(sqrt(3)) certificates. This moment-realization theorem remains fixed-k and does not give small or efficient insertion lists.

Displaced weighted-rank, independent dimension-target, extremal-square, and complete-aspect derivations are preserved in companion material and frozen predecessors. Current artifacts and review status are recorded in `writing/combinatorica/IMPROVEMENT_2026-09-07.md`; only artifact-matched full gates can close the revision.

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
