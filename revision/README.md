# Every-Order Near-Balanced Permutations — reproducible consolidated successor

This directory is the sole active scientific successor to the frozen predecessor and to the retired `ssal10-high` and `ssal13-temp1` manuscripts. It contains the canonical manuscript, standard-library Python audits, and isolated reproduction driver.

## Scientific result

The construction is an explicit permutation of every order, independent of the pattern length. An even order uses a near-square complete signed rectangle plus a mechanical prefix-balanced partial row; an odd order appends one northeast point.

The manuscript proves:

- `delta(Pi_N,k) < 16 k^3 N^(k-1)/(3 k!)` for all `2<=k<=N`;
- the improved coefficient `14/3` when `N>=2k^2+1`;
- `delta_k(N)=Theta_k(N^(k-1))` for each fixed `k>=4`;
- absolute profile-density balance for `k=o(N^(1/3))`;
- factorial-preserving relative balance with error `O(k^4/N)` for `k=o(N^(1/4))`;
- the exact mechanical-selector identity `W(R)=(b-gcd(b,r))/2`, the complementary bound `7 k^3 (N+2sqrt(N))^(k-1)/(6k!)`, and the factorial-resolved all-order bound `43 k^4 N^(k-1) exp(4k^2/sqrt(N))/(k!)^2`;
- a weighted packet-support interpolation lemma and an explicit boundary-strip transport theorem;
- normalized additive error `O_eta(N^(-1))` through `k<=N-(3/sqrt(2)+eta)sqrt(N)`;
- a square-subsequence relative obstruction at `k~cN^(1/3)` and the universal support threshold at `k~e sqrt(N)`;
- an independent alternating one-sheet comparison family with fixed-`k` optimal-order discrepancy;
- an exact bivariate binomial-basis profile formula for every complete signed rectangle;
- the full fixed-aspect leading vector and, for `k=4`, the optimal complete-rectangle aspect `3-sqrt(5)` (or its reciprocal) with normalized coefficient `(1+sqrt(5))/192`;
- the corrected square coefficient `5/36` against grid side, equivalently `5/288` against permutation order;
- a closed-form unique negative square extremizer and an explicit positive family proving the absolute value can be removed for `k>=5`;
- a two-sided critical perturbation theorem for additions and holes;
- exact leading profiles for every fixed nonnegative offset `N=2m^2+2r+epsilon`, including the limits `5/288`, `1/48`, and `1/24`.

The exact complete rectangle is the Beniamini–Lavee–Linial core. The new construction component is the balanced completion; the paper preserves Cooper’s prior every-order explicit `O_k(N^(k-1) log N)` benchmark and claims the log-free rate, exact profiles, parameter dependence, perturbation criterion, and growing-length results.

## Authoritative reproduction

From the repository root, use an absolute empty output directory outside the repository:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B revision/reproduce.py \
  --output-dir /absolute/empty/directory
```

The driver refuses a nonempty or in-repository output path. It:

1. re-executes an immutable byte copy of itself under isolated Python;
2. directly compares every frozen filesystem blob, mode, missing path, and extra path against commit `9e2527b1336b34498854e2ad5d70fe8e8624de0c`, independently of Git index flags;
3. rejects symbolic-link sources, snapshots all `revision/` sources read-only, and checks live/snapshot/driver hashes;
4. builds subprocess environments from an explicit allowlist, isolates Git, TeX, and XDG user surfaces, and records resolved tool paths and binary hashes;
5. runs exactly **27** unskipped unit tests and rejects skipped, expected-failure, or unexpected-success reports;
6. emits and independently validates schema-4 raw profile, leading-vector, aspect, fixed-offset, kernel, and envelope evidence against literal fixtures and canonical hashes of every full semantic field;
7. runs `artifact/consolidation_verify.py`, pins its exact output schema and check counts, and records `consolidation-audit.json`;
8. builds the paper with `latexmk -norc`, rejects warnings and box defects, resolves both absolute and relative `.fls` inputs against approved roots, extracts text, pins title/author/subject/keywords and visible author names, checks fonts, and rechecks all sources and frozen paths.

Principal products are `results.json`, `consolidation-audit.json`, `manuscript.pdf`, `manuscript.txt`, and `manifest.json`. Generated products stay out of the repository.

## Layout

- `manuscript.tex` — active paper.
- `artifact/construction.py` — every-order construction.
- `artifact/profiles.py` — exact profiles, leading vectors, kernels, and envelopes.
- `artifact/oracle.py` — import-independent geometric oracle.
- `artifact/verify.py` — schema-4 exact audit and semantic validator.
- `artifact/consolidation_verify.py` — independent checks for imported selector, packet, one-sheet, and square-obstruction claims.
- `artifact/test_artifact.py` — mutation-resistant tests.
- `reproduce.py` — authoritative isolated driver.
- `proof_notes.md`, `literature.md`, `frontier.md`, `venue.md` — proof, priority, review, and venue records.

## Publication boundary

The supplied source contains the confirmed author order, affiliations, correspondence, and the two available ORCIDs. Acknowledgments and funding, conflicts and contribution disclosures, AI/tool disclosure if required, venue choice, preprint decision, archive/license authority, and submission authority remain author-controlled gates. No external publication or archive is implied by this repository.