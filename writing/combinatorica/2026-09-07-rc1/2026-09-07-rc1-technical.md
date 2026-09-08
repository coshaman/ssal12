# Fresh skeptical technical review

## Artifact and review contract

- Candidate: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc1/`
- Read completely: `main.tex` (1742 lines), `sharp_four.tex` (544 lines), and the complete 30-page `main.pdf` (text extraction covered all 30 pages). No prior report was used.
- `main.pdf` SHA-256: `f41365799c118ed77faa39ccda341f4d19d6c24e7cfabc68b9d4d71c29a53943`, exactly matching the requested hash and `IDENTITY.json`.
- Also verified source hashes against `IDENTITY.json`:
  - `main.tex`: `f9ca4b61d2af43005211629aba299236d8f96523bac8935f1290365f326c56e3`
  - `sharp_four.tex`: `779642411b7a073ba701c8f6afc9f3c25848526fde168f098953b1739868fec4`
- PDF metadata reports exactly 30 pages. No source files were edited. The only durable file created is this report; disposable checks are under `/home/jihoon/tmp/tasks/ssal-final-technical/`.

## Verdict

**Minor revision required; no major mathematical defect found.** The universal all-`k` argument, the collision coupling, the finite estimates, the growing-`k` statements, the rectangular/aspect analysis, and Section 8 survive a fresh hostile audit. I found one literal false statement in `sharp_four.tex` that should be corrected before submission. It does not propagate into the Section 8 proof, but leaving it unchanged makes the manuscript factually inconsistent.

This is a technical verdict on the frozen artifact, not a guarantee of journal acceptance or a re-verification of the cited external lower bound.

## Required revision

### 1. Correct the midpoint-selector identification

In `sharp_four.tex`, line 28 (Section 8.1), the manuscript says:

> “The midpoint set `R_{1/2}(b,r)` is the even-order selector below.”

This is false for the selector defined in Section 2. For example, with `(b,r)=(5,2)`:

\[
R_{b,r}=\{\lceil jb/r\rceil:j=1,2\}=\{3,5\},
\]
whereas
\[
R_{1/2}(5,2)=\{\lfloor (j-1/2)5/2\rfloor+1:j=1,2\}=\{2,4\}.
\]

Suggested exact replacement:

> “The midpoint set `R_{1/2}(b,r)` is the centered shifted selector used below; it is distinct in general from the ceiling selector `R_{b,r}` used in the even-order construction.”

The example immediately following the sentence already uses `{2,4}`, so the subsequent quadrature argument is consistent with the shifted selector. This is a local exposition/factual correction, not a theorem-level repair.

## Technical audit

### Universal construction and all-size proof

- The Euclidean shape parameters satisfy `r<a` and `a<=b<=a+2`; the mechanical ceiling set has the claimed cardinality and distinct columns. The two key orders are injective, and the small-angle geometric realization gives exactly those orders.
- The odd construction by a rightmost/highest point is well-defined, including the top case `k=N` under the stated convention.
- Prefix balance and the integrated mechanical discrepancy identity were checked directly. The weighted-rank lemma is valid: the summation-by-parts step uses the zero total discrepancy, and the total-variation bound for the binomial rank weights gives the stated endpoint/interior factors.
- Lemma 4.1 correctly gives exact pattern uniformity for collision-free and isolated same-axis pair classes. For `q` disjoint pairs, the color count `2^q 2^{k-2q}=2^{k-q}` is independent of the pattern.
- Lemma 4.2's coupling covers the complete bad-tuple union bound: a triple on either axis, a mixed wedge, and a repeated cell. The `M_{11}` term counts the center cell and its two incident choices; overlaps are harmless because the bound is a union bound. The repeated-cell term is needed because the jitter model allows an ordered tuple to repeat a cell even though a genuine subset cannot repeat a labelled point.
- For a complete rectangle, the independent jitter mass is exactly uniform: independently refined labelled `x` and `y` orders are independent uniform permutations. The normalization from the coupling to (4.3) is correct.
- The boundary split is complete: at least two partial points, exactly one partial point with a collision, and the clean exactly-one-partial-point class. In (6), `2E` is the total number of signed points, so choosing the remaining points from all `2E` points is a valid union bound even when the subset contains more than two partial points.
- The clean boundary formula (8), the zero-average error term, and the `m_k` constants are correct. The reserved odd-padding term is accounted for exactly once. The strict coarse estimate reduces to
  \[
  \frac{14k^3-22k^2+k+16}{3k^3}<\frac{14}{3}
  \]
  in the core-present case; the core-empty case has the stated smaller bound. The odd recurrence cancels the reserved term as claimed.
- The top odd case `N=k` is separately handled correctly by `delta=1-1/k!`; the displayed global bound is then greater than one for `k>=3`.

I found no missing high-`k` case in the finite proof. In particular, the binomial-zero convention and the explicit core-empty branch handle `k>2ab`; the clean collision-free boundary class is then empty and the remaining subsets are in the bad class.

### Growing `k`

- The product lower bound for `binom(N,k)` under `N>=2k^2+1` is valid, and the factor `56/9<7` is correctly used.
- The relative-balance hypothesis `k! k^3=o(N)` implies the required size condition eventually.
- The refined coefficient calculation gives `14/3+O(1/k+1/N)` before the binomial-denominator expansion, and the stated displayed error `O(1/k+k^2/N)` after division is consistent with `k=o(N^{1/2})`.
- The conclusion is an upper bound only; the paper does not overstate it as a sharp growing-`k` result.

### Exact rectangular profiles and aspect analysis

- The composition/color-word formula (15) is a valid exact partition. The strict within-block conditions correctly enforce both the tie orders and exclusion of selecting the same coloured point twice.
- The defect-one cancellation and defect-two decomposition are consistent. The five defect-two types are all present: two `x` pairs, an `x` triple, one pair on each axis (including the repeated-cell case), two `y` pairs, and a `y` triple.
- The active-endpoint calculation for the mixed pair class gives the normalized weight `1-sum_i H_i V_i`; the repeated-cell case agrees with the same formula (descent allowed, ascent forbidden).
- The local statistic formula (18)-(19), the uniform mixed expectation, and the square leading vector agree. The square extrema argument correctly derives the negative minimum and uses the positive witness family for `k>=5`.
- The aspect function has the right axis-swap symmetry. The square-aspect proof for `k>=5` is logically sound: a positive square maximizer and its inverse force at least the square value for every aspect. The `k=4` piecewise formula and the nonsquare minimizers are internally consistent.
- The exact four-point polynomial table and the published-square-coefficient comparison are consistent with the local formula and with direct finite counts. The scope is correctly limited to the coefficient of the displayed two-sheet construction, rather than asserting a global optimum for arbitrary permutations.

### Section 8: boundary lemma, Diophantine search, padding, and optimality scope

- The shifted selector has distinct entries and bounded prefix discrepancy. The Abel estimate and the density-replacement argument for `|Q|<=2` are sufficient for the two defect-one classes; importantly, the proof invokes core uniformity only after summing all admissible color words.
- The clean boundary term has the stated coefficient `2/(k-1)!` after division by `N^{k-1}`. The remaining composition terms have degree at most `2k-3` or become pattern-uniform after density replacement.
- The midpoint quadrature proof is valid under the stated irrational limit `r/b -> lambda`: the varying rational lattice is equidistributed on the two-torus because, for each fixed Fourier mode, the complete geometric sum vanishes unless `b` divides `m+nr`, and that divisibility cannot persist when `r/b` tends to an irrational number. The exceptional integer-fractional-part indices are `O(gcd(r,b))=o(b)`. The endpoint calculation gives exactly the displayed `(delta-1/2)` correction. The only issue here is the false identification of the midpoint selector with the Section 2 ceiling selector noted above.
- The dimension-search lemma covers both cases needed for the paper. For irrational `theta`, a finite prefix of the irrational rotation supplies a net inside the `B+B^{2/3}` search window. For rational `theta=u/v`, the subsequence `b=B+vj`, `j<=2 sqrt(B)`, makes `F_j=E/(B+vj)+uj` traverse an interval of asymptotic length `4uv` with step size tending to zero; this forces the target coset `Z+lambda` to be approached. Since `lambda` is in `(0,1)`, the resulting fractional remainder tends to `lambda`, not to an endpoint wraparound. No rationality assumption on `lambda` is missing.
- The padding-point count is correct. One new point contributes the Bernstein weight `B_{t-1}(v_j)/36`; subsets using an old partial point or an old coordinate collision are `O(b^5)`, and subsets using at least two new points are `O(N^2)`. The target shift contributes `mN^3/144` with the correct sign.
- Exact rational sign evaluations confirm one root in every listed isolating interval for both `P_3` and `P_4`; since the intervals are disjoint and their number equals the degree, all roots are real, distinct, and in `(0,1)`. Newton identities give the stated first three power sums and the four Bernstein moments in (34). Substitution of `delta=109/288` gives exactly `(c_1,c_2,c_3,c_4)=(-14,3,1,10)/1728` for both parity choices.
- Both parity branches use `m=4` (even) or `m=3` (odd), with `E=(N-m)/2`; the dimension search makes the same limiting aspect and row-density limits, and the fallback `r=0` can occur only finitely often. The finite terminal-value table gives `max |L_tau|=18/1728=1/96`.
- The four-pattern contrast cancels every terminal-value correction and is exactly `1/24`; hence `4 max|L_tau|>=1/24`, giving the claimed `1/96` lower bound within the explicitly scoped fixed-aspect shifted-row/rightmost-bounded-padding class. The optimality statement is not being made for arbitrary permutations or arbitrary completions.

## Independent bounded checks

These were diagnostics only; no auxiliary computation was used as a proof premise.

- Constructed the signed permutations directly for small sizes. The `E=7` example reproduces
  `Pi_14=(12,7,3,2,6,11,13,8,4,1,5,10,14,9)`.
- Checked permutation validity for even sizes through `E=34`; checked the stated all-`k` bound for all manageable small profiles, including `N<=30`, `k<=6`, and all manageable `N<=17` cases.
- Compared the exact composition formula with direct profiles for all `a,b<=3` and tested pattern lengths through four; all entries agreed.
- Scanned local statistics in one pass over `S_k` for `k<=8` (no nested factorial enumeration). The extrema, the `k=5,...,10` witnesses, the `A_m` peak/product ledgers for `m=2,...,7`, the Section 8 terminal-value multisets, and the four-pattern contrast all agreed with the manuscript.
- Rechecked the polynomial isolating-interval signs and Bernstein moments using exact rational arithmetic.
- Ran bounded exact rational sweeps of the finite coefficient inequality over representative aspect/`k` ranges; no violation was found.

## Residual uncertainty

- This review did not independently re-prove the external Beniamini--Lavee--Linial lower bound or audit literature priority/novelty.
- The checks establish consistency and expose no counterexample, but they do not replace a formal proof of every asymptotic statement.
- Subject to correcting the one false selector-identification sentence, I found no supportable major or additional minor paper-only revision on this immutable hash.
