Validation source for "Near-Balanced Permutations at Every Size".

Run from the directory containing the top-level validation folder:
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation validation.test_lp_certificates validation.test_manuscript_agreement -v
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.certificate_audit

The package uses only the Python standard library. It supplies finite
regression/source-agreement checks and exact rational/Q(sqrt(3)) certificates
for the numeric LP values. These do not replace the universal analytic proofs.

The source-agreement audit reads exact UTF-8 copies of main.tex and
sharp_four.tex. It checks the displayed D and C matrices, the displayed
24-pattern 288 L ledger and four-pattern contrast, the exact square k=4
polynomial table, the labelled eq:k6-aspect-optimum rho/q_* definitions, and
the labelled eq:fixed-k-optima six-row (k,theta) table. Every displayed
fixed-k row is compared with its exact primal/dual certificate by the same
(k,theta) key. The certificate checker evaluates all 46,944 pattern
inequalities and dual constraints with fractions.Fraction and a typed
Q(sqrt(3)) quadratic field; no floating solver runs at validation runtime.

The fixed-k reader is intentionally narrow. It accepts integer cells, slash
rationals, and braced dfrac cells in the five square rows, plus the exact
symbolic final row 6&rho&q_*&q_*/34560. It parses rho and q_* numerically from
the labelled equation using exact rational coefficients and supported frac
radicals. It rejects unbraced fractions, decimals, frac/tfrac table cells,
unsupported radicals, symbolic square cells, missing displays, and ambiguous
displays loudly.
Negative tests mutate matrix entries, ledger/contrast terms, polynomial and
fixed-k case/angle/value/normalization cells, certificate surd sign and
coefficient data, global dual-form data, and alias syntax in memory only.

The audit scope is finite source-to-validation agreement and the finite
prescribed-aspect additive LP certificates, including the three global lower
dual forms and their exact intersections at rho and 1/rho. It does not verify arbitrary TeX,
prose, proof steps, IFT proof verification, asymptotic arguments, the
universal construction, or execution of the nonconstructive general family.

Release regeneration via `validation/package.sh` requires the full repository
and synchronized writing release; it is not needed to replay this extracted
supplement. It preserves the submission-source.zip contract: that
paper archive must contain exactly `main.tex`, `sharp_four.tex`, and
`SOURCE_README.txt`, byte-for-byte matching the active writing sources. Its
separate deterministic `validation-source.zip` includes the validation source,
`exact_lp_certificates.json`, and exactly the two paper copies at
`paper/main.tex` and `paper/sharp_four.tex`; live and fresh suites/audits are
compared, and reports record source SHA-256 hashes. No extra manuscript file is
included.

`sharp_four.py` is the one active implementation of the exact small family:
  * theta=1, row-density target 3-sqrt(5), and delta=1/2;
  * even m=24 and odd m=29;
  * u=i/3 for i=0,1,2,3, with three roots per group of the four embedded
    integer cubics;
  * each even pair is listed twice consecutively in increasing group/root order;
  * the odd list appends the five points in H=({0}xG2) union ({1}xG3);
  * roots are isolated by rational intervals and floor(u*a), floor(v*b) use
    exact polynomial-sign binary search, including rational-root equality.

The active four-pattern contrast is
C(z)=-z_1243+z_1423+z_3241-z_3421; its normalized leading value is 1/36 and its
absolute weight is 4, giving the 1/144 lower-bound certificate.
