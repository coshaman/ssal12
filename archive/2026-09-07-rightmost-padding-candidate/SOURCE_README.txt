Validation source for "Near-Balanced Permutations at Every Size".

Run from the directory containing the top-level validation folder:
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit

The package uses only the Python standard library.  The finite checks are
regression and falsification evidence, not premises of the manuscript proofs.

sharp_four.py implements the active bounded-padding Sigma_N family:
  * exact aspect 3/2 and independent row slope 3-sqrt(5);
  * B=floor(sqrt(2E/3)) and the exact ceil(B^(2/3)) search window;
  * four certified quartic-root padding points for even order and three
    certified cubic-root padding points for odd order;
  * common selector shift delta=109/288;
  * exact 24-pattern ranges, Bernstein moments, beta ledger, and contrast
    lower bound.

The root intervals are rational sign-change certificates.  Finite coordinates
use exact floors of those roots, followed by the prescribed j/(m+1) offsets,
so the new padding Y coordinates are distinct and nonintegral.
