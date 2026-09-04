# Active validation package

This directory is the sole active computational validation package for
`writing/combinatorica/main.tex` and `sharp_four.tex`.

The tests exercise only claims retained by the current 30-page submission:

- the all-size near-square construction and independent geometric realization;
- balanced partial-row prefix counts and the clean boundary formula;
- exact proof-class partitioning, defect-zero/one uniformity, the complete-row
  leading subclasses produced by density replacement, and the complete
  partial-row composition identity used in the repaired boundary proof;
- exact complete-rectangle profiles and square leading coefficients;
- the local defect-two formula, mixed-statistic expectation, and the exact
  `A_(m,q)` witness ledger behind the quantitative `7/6`--`5/3` bracket;
- square-aspect minimality for sampled reciprocal aspects through order nine and
  the strict four-point nonsquare exception;
- the shifted selectors, exact $\mathbb Q(\sqrt5)$ dimension search, unpaired-point
  geometry, even/odd limiting vectors, and direct even/odd $\Sigma_N$ four-profiles
  at orders 100 and 101;
- the two normalized inequalities yielding the global `14/3` coefficient;
- an import-independent signed-grid verifier with adversarial mutations.

These finite checks are regression and falsification evidence.  The manuscript's
proofs do not depend on them.

Retired factorial, transport, perturbation, fixed-offset, obstruction, and
reproduction-driver artifacts are preserved under
`archive/2026-09-02-pre-clean-submission/`; they are not active validation paths.

## Run

From this directory:

```bash
./run.sh
```

or from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
```

The first command runs the full suite.  The second emits the exact finite
table supporting the manuscript's comparison with the square coefficient
printed in Beniamini--Lavee--Linial; it directly enumerates the complete
profiles for every grid side from two through seven and compares them with the
exact formula.

## Package

```bash
./package.sh
```

This writes only current validation deliverables to `release/`:

- `validation-source.zip`;
- `TEST_RESULTS.txt`;
- `BLL_COEFFICIENT_AUDIT.txt`;
- `PAPER_ARTIFACT.sha256`, also embedded in `validation-source.zip`, binding the
  validation release to the exact synchronized manuscript PDF, TeX sources,
  released PDF, and submission-source archive; packaging fails if the live and
  released artifacts or ZIP members disagree;
- `CHECKSUMS.sha256`.

The package script reruns both commands from the live tree and from a fresh
extraction of the ZIP, compares their normalized or exact outputs, tests ZIP
integrity, and removes its disposable worktree on success. ZIP timestamps and
modes are fixed, so archive identity depends on member bytes rather than checkout
mtimes and repeated runs from unchanged source are byte-identical.
