# Active validation package

This directory is the sole active computational validation package for the
current `writing/combinatorica/main.tex` and `sharp_four.tex` manuscript.
The tests are finite regression and falsification evidence; the manuscript
proofs do not depend on them.

## Covered claims

- the all-size near-square construction and its independent geometric oracle;
- balanced partial-row prefix counts, exact proof-class partitions, and the
  clean boundary formula;
- exact complete-rectangle profiles, square leading coefficients, and the
  local defect-two ledger;
- the generalized dimension search with aspect `3/2`, independent row slope
  `3-sqrt(5)`, exact `B=floor(sqrt(2E/3))`, and exact public window
  `ceil(B^(2/3))`; candidates minimize the circular distance to
  `Z+(3-sqrt(5))`, with smallest-column tie breaking;
- the new bounded-padding `Sigma_N`: four rightmost points for even orders,
  three for odd orders, common shift `delta=109/288`, and the certified
  quartic/cubic root intervals used in the point coordinates;
- exact Newton/Bernstein moments, all 24 terminal-rank ranges, the common
  beta ledger `(-14,3,1,10)/1728`, the exact contrast lower bound `1/96`,
  and direct small-order profiles of the new permutations;
- the import-independent signed-grid verifier and its adversarial mutations.

The new construction uses the fallback `Pi_N` for every `N < 101` and
for dimension-search outputs with zero remainder.  Every constructed point has
an exact rational coordinate; algebraic roots are used through certified
integer floors, so no floating-point root decision enters the permutation.

## Run

From the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
```

or from this directory:

```bash
./run.sh
```

The first command runs the full suite.  The second emits the deterministic
finite audit for the square coefficient comparison with
Beniamini--Lavee--Linial.

## Package

```bash
./package.sh
```

`package.sh` is intentionally not part of the validation run.  It writes only
current release deliverables under `release/`, reruns the suite from the live
tree and a fresh source extraction, compares normalized outputs, checks ZIP
integrity, and records checksums.  Run it only after the manuscript artifacts
are frozen and synchronized.

The package uses only the Python standard library.
