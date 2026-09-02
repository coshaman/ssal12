Validation source for "Near-Balanced Permutations at Every Size".

Run from the directory containing the top-level validation folder:
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit

The second command is the deterministic finite audit for the square
coefficient comparison in the manuscript.

The package uses only the Python standard library.  Its finite checks are
regression evidence and are not premises of the manuscript proofs.
