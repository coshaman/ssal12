# Fresh technical referee report

## Identity and scope

Reviewed the frozen candidate at
`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc3/`:

- all 1,735 lines of `main.tex`;
- all 601 lines of `sharp_four.tex`;
- the released 30-page `main.pdf`, including extracted text for the complete document and the sharp-four section;
- `ARTIFACT.json` and `SOURCE_README.txt` only for artifact identity/build metadata.

The PDF identity check passed exactly:

```text
a5d90f58025a37806a7317df15d3327b115e839ad4544f9d1fa3e702a7eda2bd  main.pdf
```

`pdfinfo` reports 30 pages, 465,311 bytes, no encryption, and no JavaScript. The source hashes also agree with `ARTIFACT.json`:

```text
61ee97b289b8d50f3127bac8b6c4e7b1ed1ddaa16f9049bfd2defe4ce38a87ca  main.tex
39ac4fd1809573228e18d32ad1d8eec537727c0e1ec70be9a373271b425ffd34  sharp_four.tex
a5d90f58025a37806a7317df15d3327b115e839ad4544f9d1fa3e702a7eda2bd  main.pdf
```

The PDF text contains the current all-size construction, exact rectangle section, exact four-point formulas, sharp-four section, cubic-root construction, correction matrix, 24-pattern ledger, and converse; no unresolved-reference markers were found in the extracted PDF.

## Verdict

**No blocking mathematical error was found.** The all-
`k` construction and its growing-
`k` consequences are internally consistent, and the collision/core/aspect arguments and the scoped `1/144` theorem survive independent exact checks. The `1/144` result is correctly stated as an all-size upper-bound construction plus an optimality result only within the bounded-prefix-row/bounded-insertion class; it is not presented as a global proof that `lim δ_4(N)/N^3=1/144`.

**Recommended disposition:** mathematically acceptable, with optional exposition-strengthening edits below. This is not a formal verification of every cited external theorem or of the infinite asymptotic arguments by machine.

## Coverage and independent checks

### 1. Universal all-size and growing-
`k` theorem

Audited the construction and proof in `main.tex` §§3--5 (roughly lines 213--932):

- the Euclidean shape `E=ab+r`, `a <= b <= a+2`, `0 <= r < a`;
- distinctness and prefix identity for the ceiling mechanical row;
- the integrated mechanical discrepancy formula
  `W(R)=(b-gcd(b,r))/2`;
- weighted rank balance, including the endpoint factors and unimodality/variation bound;
- the exact clean one-partial-row count and its centered profile bound;
- the collision-free/same-axis cancellation lemma;
- the independent-jitter coupling, including the good-tuple color count and the three bad-event union bounds;
- the normalization from `E` to `N=2E`, the empty-core case `k>2ab`, and the reserved odd-padding term;
- the rightmost/highest insertion recurrence for odd sizes, including the top case `k=M+1`;
- the constants leading to `14/3`, the strict `14k^3/(3k!)` theorem bound, the `7k^3/N` density bound, and the relative regime `k!k^3=o(N)`.

Independent exact/finite checks included:

- the displayed `E=7` example independently produces
  `(12,7,3,2,6,11,13,8,4,1,5,10,14,9)`;
- exact profile enumeration for the construction at all sizes `N=2,...,10` found no violation of the stated all-
  `k` bound (all applicable `k` were checked; `N=1` is the separately defined singleton);
- exact permutation/profile and defect-formula checks for the rectangular core at `k=3,4` and `2 <= a,b <= 6` found no mismatch;
- the algebraic coarse normalization reproduces the manuscript's numerator
  `(14k^3-22k^2+k+16)/(3k^3)` and the empty-core bound.

I found no missing collision class: triple-axis events, mixed wedges, and repeated-cell tuples cover the nonmatching equality graph, while matching same-axis pairs are handled exactly by the color cancellation.

### 2. Exact rectangle, collision/core, and defect-two formula

Audited `main.tex` §§6--8 (roughly lines 934--1216):

- the composition/binomial-basis formula is consistent with the two key orders;
- strict admissibility correctly removes repeated colored points and handles opposite colors over one cell;
- defect zero and defect one are pattern-uniform after the full color sum;
- the five defect-two types have the stated coordinate choices and local weights;
- the mixed-pair term `M=(k-1)^2-sum H_iV_i` is correct;
- the square centering identities
  `E[T_x]=E[T_y]=2(k-2)/3` and `E[sum H_iV_i]=(k-1)/k` are correct;
- the fixed-aspect vector `h_{k,tau}(theta)` has the correct `theta^{-1}`/`theta` placement.

I enumerated every pattern for `k=2,...,10` using exact integer/rational local statistics. The reported minima/maxima for `k=2,3,4` agree, the identity is the unique minimum, and the displayed witnesses for `k=5,...,10` have the stated values. The proof's support argument for the lower extremum and the inversion argument for square-aspect optimality are sound.

The exact four-point aspect branches were also checked symbolically. The seven-pattern contrast used later evaluates to `16/3` for every positive aspect `theta`, not only at the square.

### 3. Four-point exact profile and published-coefficient audit

Audited `main.tex` lines 1460--1600:

- the eight quadratic aspect classes account for all 24 patterns;
- the two exact composition sums for `1234` and `4213` are correct;
- the six square polynomial classes and multiplicities sum to 24;
- the finite extremizers at `m=2,3` and `m>=4` follow from those classes;
- the exact checks at `m=2,3,4` are reproduced:
  `61/12`, `141/2`, `1375/3`, with `#1234=1040` at `m=4`;
- the square leading coefficient is `5/36` against `m^6`, hence `5/288` against `N^3` for `N=2m^2`.

The exact formulas, rather than the external citation, support the internal coefficient correction. I did not treat the cited Beniamini--Lavee--Linial lower bound as independently reproved; it is an external input to the fixed-
`k` lower-bound conclusion.

### 4. Dimension search and row quadrature

Audited `sharp_four.tex` lines 12--389. The shifted selector is in `[b]`, has the claimed bounded prefix discrepancy, and the Abel estimate is correctly used. The midpoint limit is supported by the Weyl calculation: for fixed Fourier indices the geometric sum is `-1` unless the indicated divisibility holds, and convergence to an irrational row density rules out persistent resonances.

The dimension-search proof handles both irrational and rational `theta`. In the rational case, the subsequence `b=B+vj` cancels the linear term, gives a quadratic drift of asymptotic length `4uv`, and has step size tending to zero; this yields `r/b -> lambda` while `a/b -> theta`. Direct numerical checks for `E=10^2` through `5*10^6` with `theta=1`, `lambda=3-sqrt(5)` show the selected `r/b` converging toward the target and no persistent zero remainder.

### 5. Arbitrary insertion-rank stability and the `1/144` theorem

Audited `sharp_four.tex` lines 391--601:

- the reference insertion points have the intended normalized ranks, including endpoint ranks and the partial row;
- one-insertion/three-core-point counts give the Bernstein kernel with the stated factor `1/36`;
- partial-row and old-collision terms are lower order; two-or-more-insertion terms are `O(N^2)`;
- moving an insertion across `d` old positions changes at most `d*binom(N,2)` relevant four-subsets, proving stability for arbitrary microscopic insertion slots;
- the boundary term has coefficient `1/3` for `k=4`;
- the uniform target increment contributes `m/144` and is correctly absorbed into `K_tau`.

For the cubic root design, I evaluated all four cubics with exact rational arithmetic. For every row, the endpoint signs on
`(1/10,1/4)`, `(1/3,3/5)`, and `(4/5,9/10)` are exactly `-,+,+,-,-,+`; hence there is exactly one root in each interval. Newton moments reproduce the displayed `beta` values. The nine-point `G x G` rule has exact power sums `3/(d+1)` for `0 <= d <= 3` and zero projected Bernstein moment.

The correction calculation was independently multiplied:

- `(27A)(192D)=162C`, hence `AD=C/32`;
- the matrix `C` has zero row and column sums, so projection gives `PQP=C/32`;
- adding the neutral nine points leaves the projection unchanged;
- the 24-pattern ledger agrees exactly with the manuscript:
  `288L_tau` has classes `-2` (8 patterns), `-1` (2), `0` (4), `1` (2), `2` (8).

The seven-pattern contrast has equal positive/negative position--value multiplicities, annihilates every insertion kernel and every `tau(4)`-only row term, evaluates to `16/3` on every aspect, and has coefficient `ell_1` norm 8. Thus the scoped lower bound is exactly `1/(18*8)=1/144`. The 24/33 parity argument is valid because the nine-point rule contributes zero to every centered pattern coordinate.

## Required repairs

**None identified for mathematical correctness.** In particular, I found no required repair to the universal all-
`k` theorem, the exact rectangle formula, the aspect theorem, the four-point root/moment design, the correction matrix, the 24/33 ledger, or the bounded-row/insertion converse.

## Optional improvements

1. State explicitly before the normalized six-class `k=4` table that `m>=2`; at `m=1` the displayed normalization has a zero denominator and the four-point profile is not defined.
2. In the generic `F subset Z^2` discussion of the jitter lemma, replace the specific example listing which two cross-color pairs resolve an `x`-tie by “exactly two of the four color pairs,” since the identity of those two pairs can depend on the signs/magnitudes of the ordinates. The count used for the positive-coordinate construction remains correct.
3. Give a small exact sign/moment table for the four cubics (or an auxiliary computation certificate). The current sign assertion is sufficient, but the table would make the “explicit” root construction easier to audit.
4. Formalize the converse quantifiers in one sentence: base sizes tend to infinity, the aspect limit is fixed, the insertion count is bounded independently of the sequence, and a subsequence is taken with fixed count and convergent normalized ranks. The proof already performs this subsequence reduction.
5. In the rational dimension-search paragraph, make the “crosses an interval” step explicit by invoking the first index crossing a chosen point of `Z+lambda`; this is a presentation improvement, not a mathematical gap.
6. The correction of the external BLL coefficient should be checked against the final published PDF or accompanied by a short reproducible citation note. The paper's own exact finite formulas and local enumeration are internally sufficient for its stated construction coefficient.

## Uncertainty and boundaries

- The exact finite checks validate the formulas and ledgers on the tested ranges; they do not replace the universal proofs.
- I did not independently reprove the cited Beniamini--Lavee--Linial lower bound or every bibliographic statement.
- I verified the frozen PDF's identity, page count, extracted content, and absence of unresolved-reference markers; I did not rebuild the PDF in the project directory.
- The report concerns mathematical correctness of the frozen candidate, not publication policy, prose style, or a global solution of the unrestricted `delta_4` minimization problem.
