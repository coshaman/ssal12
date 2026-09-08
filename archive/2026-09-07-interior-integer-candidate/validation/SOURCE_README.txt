Validation source for "Near-Balanced Permutations at Every Size".

Run from the directory containing the top-level validation folder:
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit

The package uses only the Python standard library.  The finite checks are
regression and falsification evidence, not premises of the manuscript proofs.

sharp_four.py is the one active implementation of the selected interior family:
  * theta=1, row-density target 3-sqrt(5), and delta=1/2;
  * N-m<100 uses Pi_N exactly; otherwise E=(N-m)/2, B=isqrt(E), and the
    exact circular search uses the public window ceil(B^(2/3)); r=0 also uses Pi_N;
  * even m=1167601392 and odd m=1167601473;
  * q=36 signed 4-by-4 W plus 100103 times the full composite-Simpson tensor;
  * odd parity adds the neutral quarter-grid tensor with counts (1,2,3,2,1)^2;
  * compressed positivity and exact projected Bernstein moments give the
    complete ledger, contrast 1/18, and limit 1/144.

The active mass is intentionally fixed and unoptimized.  Tests never expand
an active N-point permutation.  They verify compressed atom counts, projected
moments, the exact cutoff, and the globally indexed insertion geometry

  (floor(u*a)+j/(m+1), floor(v*b)+j/(m+1), 0).

The old cubic/quartic-root and 1/96 rightmost-padding implementation is not
part of this package; its archived source is under
archive/2026-09-07-rightmost-padding-candidate/.
