# Validation package

This directory is the active computational validation package for the current
writing artifact. The checks are finite regression, exact-certificate, source-
agreement, and falsification evidence. They are not a replacement for the
manuscript proofs.

## Run

From the extraction root of `validation-source.zip`, or the full repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest \
  validation.test_validation validation.test_lp_certificates \
  validation.test_manuscript_agreement -v
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.certificate_audit
```

Release regeneration is a maintainer operation, not a replay requirement. It
needs the complete repository and synchronized writing artifacts:

```bash
(cd writing/combinatorica && ./package.sh)
validation/package.sh
```

`manuscript_audit` reads the exact active `main.tex` and `sharp_four.tex`
sources. In a fresh validation package it instead reads the exact copies at
`paper/main.tex` and `paper/sharp_four.tex`. The report is independent of paths
and timestamps: it records SHA-256 hashes of both source
byte streams and of `exact_lp_certificates.json`. The package command runs the
live and freshly extracted suites and audits, compares their normalized output,
and emits `release/MANUSCRIPT_AGREEMENT_AUDIT.txt` and
`release/CERTIFICATE_AUDIT.txt`.

`validation-source.zip` retains the existing contract: it contains the
validation source plus exactly the two paper copies at `paper/main.tex` and
`paper/sharp_four.tex`; no extra manuscript file is added. The separate
submission-source.zip contract is checked for exactly `main.tex`,
`sharp_four.tex`, and `SOURCE_README.txt`, byte-for-byte matching the active
writing sources.

## Additional construction checks

The tests verify the actual universal permutation's induced embedding between
nearby signed grids for orders 2 through 128, direct pattern-count bounds for
orders through 20 and pattern lengths through 4, and the one-sided ceiling-row
rank bound for up to 18 columns and pattern lengths through 6. These are finite
checks of the growing-pattern argument's ingredients, not a proof of its
asymptotic regime or an automatic reading of its prose.

## Finite manuscript agreement coverage

`manuscript_agreement.py` is intentionally a narrow checked reader, not a
general TeX parser. It requires supported forms and raises a clear error for a
missing, ambiguous, malformed, or unsupported form; it never silently skips a
target. It reads and checks only:

- the displayed four-by-four `D` matrix in `sharp_four.tex`, including its
  `1/192` factor, by recomputing the cubic Newton/Bernstein moments;
- the displayed four-by-four `C` matrix, by recomputing the projected
  24-point moments and checking the displayed `AD=C/32` relation;
- the complete displayed 24-pattern `288 L_tau` ledger and the displayed
  four-pattern contrast
  `C(z)=-z_{1243}+z_{1423}+z_{3241}-z_{3421}`;
- the displayed six-class exact square `k=4` polynomial table in `main.tex`,
  including its `144/[m^2(m^2-1)]` normalization;
- the displayed `eq:k6-aspect-optimum` exact `rho,q_*` aliases and the
  displayed `eq:fixed-k-optima` four-column six-row table in `sharp_four.tex`,
  including the exact normalization header
  `q_k(theta)/(2k!(k-2)!)`, displayed `theta`, and the six prescribed cases
  `(4,1),(5,1),(6,1),(7,1),(8,1),(6,rho)`.

The fixed-k table accepts exact integer cells, slash rationals, and braced
`\dfrac{numerator}{denominator}` cells for the five square rows, followed by
the exact symbolic row `6&\rho&q_*&q_*/34560`. The aliases are parsed from
the labelled equation rather than substituted from a source-independent table:
the supported exact forms are linear combinations of rational values and
`\sqrt3` with braced `\frac` terms. One optional `\hline` before the final
row is allowed. Decimals, unbraced fractions, `\frac`/`\tfrac` table cells,
alternate alias commands, unsupported radicals, symbolic cells in the square
rows, and other unsupported TeX forms fail closed and are reported loudly.

The source reader consumes both `k` and displayed `theta`, keys each row by
`(k,theta)`, and compares every row's `q_k(theta)` and normalization with the
matching exact rational or `Q(sqrt(3))` primal/dual certificate. In-memory
mutation tests cover `D`, `C`, a ledger entry, a four-pattern coefficient, the
square polynomial and normalization, fixed-k case/angle/value/normalized
cells, and the k=6 alias surd sign, coefficient, and unsupported syntax.
Paper sources are never written by negative tests.

The audit does not verify arbitrary LaTeX, prose, theorem statements, proof
steps, the universal construction, IFT proof verification, execution of the
nonconstructive general family, asymptotic limit arguments, or claims outside
the displays listed above.

## Solver-free prescribed-aspect certificates

`exact_lp_certificates.json` is the packaged exact input table copied from the
parent structural evidence. Every record is keyed by exact `(k,theta)`;
`lp_certificates.py` plus the small pure-standard-library `quadratic.py` path
is the one maintainable validation checker for all six cases. It does not
import the optional candidate generator, SymPy, or a solver. Rational values
are parsed as `fractions.Fraction`; the k=6 `rho` record stores `D_at_rho` and
the exact `rho,q_*` values as typed `{a,b}` coefficient pairs, never as
runtime-evaluated expression strings. It rejects unsupported `k` before any
factorial-sized enumeration.

For square cases `theta=1` and the prescribed `(k,theta)=(6,rho)` case it
checks every pattern inequality and every dual constraint, for a total of
`24+120+720+5040+40320+720 = 46,944 = 46,224+720` patterns. It checks
centered primal matrices, exact residual maxima, signed dual support,
constant dual assignment marginals, exact dual objective equality, positivity,
exact rational/algebraic aspects, and the approved values

```text
case (k,theta)=(4,1):     q=2/3,    normalized=1/144
case (k,theta)=(5,1):     q=5/4,    normalized=1/1152
case (k,theta)=(6,1):     q=2,      normalized=1/17280
case (k,theta)=(7,1):     q=62/21,  normalized=31/12700800
case (k,theta)=(8,1):     q=109/28, normalized=109/1625702400
case (k,theta)=(6,rho):   q=(111+5*sqrt(3))/60, normalized=(111+5*sqrt(3))/2073600
```

The same audit checks the three exact global lower-dual forms
`8/5+1/(3theta)`, `8/5+theta/3`, and
`12/5-(theta+1/theta)/5` from their six-point/ten-point supports, then
checks their exact intersections with `q_*` at `rho` and `1/rho`.
This is finite certificate validation; monotonicity and the global proof remain
manuscript arguments.

`certificate_audit` emits a deterministic source-hashed report and requires
representative centered-primal, dual-weight, aspect, normalization, alpha, and
floating-input corruptions to be rejected. For each square record it also
computes the exact signed-dual `alpha` from `_local_statistics`:
`0,0,-1/5,13/42,3/8` for `k=4,...,8`. Only the nonnegative indices
`k=4,5,7,8` support the square-over-fixed-aspects consequence; `k=6` is not
claimed optimal over all aspects. The certificate scope is finite LP data only;
it is not IFT proof verification, general realization verification, or runtime
execution of the nonconstructive family.

## Active four-point family

`sharp_four.py` validates the exact small insertion family recorded in
`writing/combinatorica/2026-09-07-small-exact-optimal-design.json`:

- `theta=1`, row-density target `3-sqrt(5)`, and midpoint shift `delta=1/2`;
- even padding mass `m=24` and odd padding mass `m=29`;
- `u=i/3` for `i=0,1,2,3`, with three isolated roots of one integer cubic
  polynomial in each group;
- every even `(u,v)` pair is repeated twice consecutively, in increasing group
  and increasing root order;
- the odd list appends the five lexicographically ordered points in
  `H=({0}xG2) union ({1}xG3)`.

The implementation uses exact rational root isolation and exact floors. The
full 24-pattern ledger is parity independent, the active four-pattern contrast
has value `1/36`, absolute weight `4`, and certifies `1/144`.

The JSON design file is reference input only; the active module remains
self-contained and uses no external runtime package.
