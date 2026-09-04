Validation source for "Near-Balanced Permutations at Every Size".

Run from the directory containing the top-level validation folder:
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit

The second command is the deterministic finite audit for the square
coefficient comparison in the manuscript.

`sharp_four.py` implements the all-size four-pattern selectors, exact
Q(sqrt(5)) dimension search, unpaired-point geometry, and limiting
constants C_* and D_*. `PAPER_ARTIFACT.sha256` binds this package to the
synchronized Combinatorica PDF, TeX sources, released PDF, and
submission-source ZIP.

The package uses only the Python standard library.  Its finite checks are
regression evidence and are not premises of the manuscript proofs.
