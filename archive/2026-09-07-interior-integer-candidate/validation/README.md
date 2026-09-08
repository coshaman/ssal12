# Validation package

This directory is the sole active computational validation package for the
current `writing/combinatorica/main.tex` and `sharp_four.tex`.  The tests are
finite regression and falsification evidence; the manuscript proofs do not
depend on them.

## Current four-point family

`sharp_four.py` validates the selected interior-insertion witness recorded in
`writing/combinatorica/2026-09-07-interior-selected-witness.json`:

- aspect `theta=1`, independent row-density target `3-sqrt(5)`, and midpoint
  shift `delta=1/2`;
- `m_0=1,167,601,392` inserted points for even orders and
  `m_1=1,167,601,473` for odd orders;
- a `q=36` signed `4x4` witness, made nonnegative by adding the positive
  composite-Simpson tensor with multiplier `100103`;
- odd orders add the neutral quarter-grid tensor with weights
  `(1,2,3,2,1)^2`, contributing `81` points;
- exact projected Bernstein moments, mass, positivity, the complete 24-pattern
  ledger, seven-pattern contrast `1/18`, and limiting maximum `1/144`.

The fixed mass is deliberately unoptimized.  No finite-order bound with
coefficient `1/144` is claimed.  Because the active branch contains more than
a billion points, validation never expands it.  It checks compressed atom
multiplicities and exact moments, and checks the coordinate rule

```text
(floor(u*a) + j/(m+1), floor(v*b) + j/(m+1), 0)
```

with one globally sequential `j`.  The exact family branch is selected as
follows: if `N-m < 100`, use `Pi_N`; otherwise set `E=(N-m)/2`,
`B=isqrt(E)`, `L=ceil(B^(2/3))`, and perform the exact circular search toward
`3-sqrt(5)`.  A selected remainder `r=0` also falls back to `Pi_N`.

The superseded cubic/quartic-root and `1/96` rightmost-padding validation is
not an active path.  Its historical source is preserved outside this package
under `archive/2026-09-07-rightmost-padding-candidate/`.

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

The package uses only the Python standard library.  `package.sh` is separate
from validation and is not part of the run above.
