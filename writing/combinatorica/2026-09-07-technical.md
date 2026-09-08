# Skeptical technical review: near-balanced permutations

**Review date:** 2026-09-07 (KST)  
**Scope:** the current `writing/combinatorica/main.tex` (1736 lines), included `sharp_four.tex` (606 lines), and the active `validation/` package. I did not edit manuscript source, validation source, or git state. This report is the only artifact written by this review.

## Executive judgment

I found no counterexample to a central theorem, no normalization error in the `14/3` global coefficient, and no failure in the all-size constructions. The proofs are materially stronger than the finite tests: the finite checks corroborate the exact profile identity, but the all-size result rests on the jitter coupling, bounded-prefix cancellation, and padding arguments, all of which survived a line-by-line audit and independent reimplementation.

The paper's mathematical risk is now **minor/expository rather than foundational**:

1. The earlier concern about the generic bounded-prefix Abel corollary is resolved in the current `sharp_four.tex`: the statement now explicitly assumes `\|W\|_\infty=O_d(b^d)` and the proof explains why the actual binomial weights have this bound (lines 59--91). It would still be clearer to list the two concrete weights used later, rather than rely on the phrase “binomial factors ... arguments between 0 and b.”
2. The odd edge case `N=k` is correct but compressed into “bounded by the same padding term” (main lines 865--867). One explicit inequality would close this small auditability gap.
3. The optional effective rate for the midpoint quadrature is not needed for any stated theorem. The present qualitative Weyl argument is sufficient. A rate is available at additional proof/page cost, but I do not recommend adding it unless the authors want a quantitative convergence theorem.

The four-point result is correctly stated as an **upper bound** for `\limsup_N delta_4(N)/N^3`; the manuscript does not claim that `(1+sqrt(5))/192` is the sharp minimum over all permutations. The square-aspect optimality claim is only for complete two-sheet rectangles and is stated with that scope.

## Proof-coverage audit

### 1. Definitions, construction, and geometric realization

**Locations:** main lines 90--335.

- The profile convention is consistent: `#_tau` counts position subsets, the target is `binom(N,k)/k!`, and all later centered vectors use the same average.
- For `N=2E`, the shape parameters satisfy `a^2 <= E < (a+1)^2`, hence `0 <= r < a` and `a <= b <= a+2`; the partial columns `ceil(jb/r)` are distinct because `r<a<=b` when `r>0`.
- The keys `K_X=(x,-cy,c)` and `K_Y=(y,cx,c)` are injective. The rotated realization is valid: unequal x-coordinates remain ordered because the perturbation is at most `2b sin(epsilon)`, and unequal y-coordinates analogously use `2(a+1) sin(epsilon)`. The chosen `tan(epsilon)<1/(2M)` is strict enough for both inequalities. Equal coordinates are resolved by exactly the displayed tie keys.
- The odd construction really is northeast padding: appending a rightmost/highest point preserves the old order and gives the stated pattern recurrence.

No construction defect was found, including small orders, the `r=0` case, or the `N=1` case.

### 2. Mechanical row and weighted rank balance

**Locations:** main lines 337--444.

The prefix identity
\[
 |R\cap[z]|=\lfloor rz/b\rfloor
\]
is exact. The integrated error formula
\[
 \sum_{z=1}^{b-1}\left|\lfloor rz/b\rfloor-rz/b\right|
 = (b-\gcd(b,r))/2
\]
has the correct residue multiplicities.

The weighted-rank lemma is sound. For endpoint ranks the weight is monotone with variation `binom(b-1,k-1)`. For interior ranks, the Pascal ratio is positive and nonincreasing wherever defined, so the weight is unimodal and has variation at most twice its maximum. The `v_t=1,2` constants are therefore valid, including the zero-binomial cases.

### 3. Jitter transfer and interacting-collision bound

**Locations:** main lines 446--621.

This is the main proof mechanism, and I checked each normalization.

- For an ordered cell tuple `z`, `A_z` counts actual distinct signed colorings and `B_z=2^k q_z` is the randomized tie-resolution mass.
- If the equality graph is a matching and there is no repeated cell, every x- or y-edge has two compatible color pairs for either prescribed tie resolution. The edge constraints use disjoint color variables. Thus `A_z=B_z` on every good tuple, not merely after averaging.
- The three bad events are exhaustive: an axis with three labels, a mixed x/y wedge with different neighbours, or a repeated cell. Their union-bound counts give exactly `I_k(F)` in (4.2). The mixed term uses `M_11=sum_(x,y) r_x c_y`; the factor `k(k-1)(k-2)` is correct for an ordered centre and two ordered neighbours.
- The centered-vector inequality with coordinate sums at most `2^k` gives the factor `2^k` in (4.1). For a complete `a x b` rectangle, `R_3=a b^3`, `C_3=b a^3`, and `M_11=(ab)^2`, producing
\[
 K_{k,\eta}=\binom{k}{3}(\eta+\eta^{-1})+\binom{k}{2}(2k-3).
\]
- The randomized global x- and y-orders are independently uniform, so `J_F` is uniform for a complete rectangle. Hence the conversion from `\|k!P-J\|_cen` to profile discrepancy is exact.

A formula-free signed-grid verifier was also written independently and checked `A_z=B_z` for every good tuple on three irregular cell sets, for `k=2,3,4`; all bad-tuple counts were below the stated `I_k(F)` bounds.

### 4. Boundary completion and the global `14/3` bound

**Locations:** main lines 623--800.

The partition is exhaustive:

1. at least two partial-row points;
2. exactly one partial point and a collision among the other core points;
3. exactly one partial point sharing its y-coordinate with a core point;
4. exactly one partial point and no coordinate collision.

The cardinality bounds use only valid inequalities (`r^2<=E`, `rb<=ab`, and `ar<=E`). The clean class is counted exactly by
\[
 A_\tau=2^k\binom{a}{k-1}
 \sum_{y\in R}\binom{y-1}{t-1}\binom{b-y}{k-t},
 \qquad t=\tau(k).
\]
The average over patterns is handled correctly because every final rank `t` occurs for `(k-1)!` patterns and the rank errors sum to zero.

The reserved `\beta_k/(k-1)!` term is correctly introduced solely to pay for odd padding. Recomputing the normalization independently gives the same expressions:

- when `k<=2ab`, replacing `eta` by `2+8/k` yields
\[
 \frac{k!}{k^3}C_{\rho}(k)
 \leq \frac{14k^3-22k^2+k+16}{3k^3}<\frac{14}{3};
\]
- when the core is empty, the remaining normalized expression is
\[
 \frac{2k^2-3k+4}{k^2}<\frac{14}{3}.
\]

The odd padding recurrence is exact. If the new point is used, only patterns with last value `k` receive old `(k-1)`-pattern copies; the deterministic centering term is `(k-1) binom(M,k-1)/k!`. Both the coarse and sharp recurrences follow.

The growing-k corollaries are also correctly normalized. The product lower bound `binom(N,k)>=3N^k/(4k!)` under `N>=2k^2+1` gives `56/9<7`; the relative statement follows exactly from `k!k^3=o(N)`. The `14/3+O(1/k+k^2/N)` coefficient follows from the exact `C_rho` expression and the standard falling-factorial expansion.

**Small exposition repair:** for the omitted odd case `N=k`, replace the current sentence at main lines 865--867 by, for example,

```tex
If $N=k$ is odd, then $
\delta_{\Pi_k,k}=\beta_k<1$.  Since $k\ge3$,
\[
 1<\frac{14k^{k+2}}{3k!}
   =\frac{14k^3}{3k!}\,k^{k-1},
\]
so the claimed strict global bound also holds in this case.
```

This is not a counterexample; it simply makes the endpoint proof self-contained.

### 5. Exact rectangular profile and defect-two leading vector

**Locations:** main lines 929--1210.

The composition formula is correct. A selected set has unique consecutive x-equality blocks in final X-order and y-equality blocks in final Y-order. The `X_i(c)` and `Y_j(c)` tests exactly encode the two tie keys; strictness excludes repeated selection of the same signed point. Choosing increasing coordinate values contributes `binom(a,ell(alpha)) binom(b,ell(beta))`, so (9.1) is an exact formula for every `a,b,k`, not just an asymptotic identity.

The defect-zero and defect-one layers are genuinely pattern-uniform after the full color sum. The first nonuniform layer is defect two. The five cases in the local lemma are complete: one triple or two disjoint pairs on either axis, or one pair on each axis.

The mixed-pair statistic was checked carefully. The active-endpoint signs `h_e,v_f` give normalized weight `1-sum_i h_e(i)v_f(i)`, including the repeated-cell case. Summing edge pairs gives `M=(k-1)^2-sum_i H_iV_i`. The conditional table for `E[H_iV_i | tau(i)=j]`, including the less-obvious `BD` numerator `k-2+(i-2)(j-2)`, is correct; it yields
\[
 E\sum_iH_iV_i=(k-1)/k.
\]
Consequently the centered local formula
\[
 g_k(\tau)=T_x+T_y+\frac{11-4k}{3}-\frac{k}{k-1}\sum_iH_iV_i
\]
and the prefactor `2^(k-2)/(k!(k-2)!)` are correct.

### 6. Square extrema, witnesses, and aspect optimization

**Locations:** main lines 1212--1501.

The support identities for `H` and `V` are correct. They imply
\[
 S\le k-1-P,
 \qquad
 g_k+(k+1)/3\ge P/(k-1),
\]
so the identity is the unique negative minimizer. The finite values for `k=2,3,4` agree with direct enumeration. The `A_m` witness family is valid: its six blocks cover `[6m-1]`, the inverse ledger gives `X=2`, `Y=m-1`, and the nonzero-product intervals give `S=-4(m-1)`. Appending up to five increasing terminal values changes only `S`, exactly as claimed, and proves the positive side for all large `k`; the six displayed witnesses cover `5<=k<=10`.

Independent direct construction of `A_{m,q}` for all `2<=m<=100`, `0<=q<=5` confirmed the permutation, peak counts, `S=-4(m-1)+q`, and the complete nonzero-product support ledger.

For fixed aspect, the three defect-two terms give
\[
 h_{k,\tau}(\theta)=\theta^{-1}(T_x-\mu_k)
 +1-\frac{k}{k-1}S+\theta(T_y-\mu_k).
\]
The inversion argument proving square optimality for `k>=5` is valid: a positive square maximizer has `P<=mu_k`, so the average of its aspect value and the inverse-pattern aspect value is at least the square value. The `k=4` table has all 24 patterns accounted for, and exact comparison gives the minimum at `theta=3-sqrt(5)` or its reciprocal with constant `(1+sqrt(5))/192`.

An independent exact `Q(sqrt(5))` evaluation reproduced the `k=4` aspect table and verified all 24 pattern values. An independent direct profile audit for square sides `m=2,...,7` reproduced the exact formulas and discrepancies in the manuscript, including `#1234=1040` at `m=4` and the `5/36` leading coefficient against `m^6` (equivalently `5/288` against `N^3`).

### 7. `sharp_four.tex`: shifted selectors and all-size completion

**Locations:** sharp lines 1--606.

- The shifted set `R_delta(b,r)` is well-defined, has distinct entries in `[b]`, and has the claimed bounded prefix error. The exact upper-fractional-part identity for the prefix error is correct.
- The current bounded-prefix Abel lemma (lines 59--91) is mathematically sufficient. Its polynomial corollary explicitly assumes `||W||_infty=O_d(b^d)`, and the proof uses bounded degree to control total variation. The later weights `W_{q,j}` and `U_v` do have arguments in `[0,b]` on their support and therefore have the required size bounds.
- The boundary-leading proposition correctly isolates the clean partial-row term as `2 q_{k,t}(b,R)/(k-1)!`. The density-replacement argument for one or two required ranks is valid; in the two-rank term the inner support is an interval, its prefix sums are bounded by `2C`, and `U_v` has size and variation `O_k(b^{q-2})`. Defect-one main terms become pattern-uniform only after the full admissible color sum, which the proof explicitly respects.
- The midpoint lemma is sound. The Weyl sum for the pair `(z/b, delta+rz/b mod 1)` is geometric; the possible divisibility obstruction is excluded by convergence to an irrational slope. The exceptional upper-fractional-part indices are `O(gcd(r,b))=o(b)`. The finite-difference scaling of `f_{k,t}` and the resulting integral have the correct sign and endpoint values, giving the stated limit.
- The bounded-type rotation-window lemma and the current dimension search prove `r/b=kappa+O(B^{-1/3})` and `a/b=kappa+O(B^{-2/3})`. The circular-to-ordinary remainder passage is explicitly handled using that `kappa` lies in the interior of `(0,1)`. The search is finite, deterministic, and exact over `Q(sqrt(5))` in the validation implementation.
- The even `Sigma_N` construction therefore converges to the aspect-`kappa` vector. For odd sizes, the `R_{3/10}` row contributes the correct endpoint correction, and the unpaired point has normalized y-rank tending to `1/4`. The `O(b^5)` exceptional-copy count is of lower order than `N^3=Theta(b^6)`. The target increment is exactly `binom(N_0,3)/24`.
- Independent exact arithmetic reproduced the sixteen distinct odd limiting values, the maximum at `4213`, the second-largest absolute value at `1243`, and
\[
 D_*=(5+12\sqrt5)/2304=C_*-7/2304<C_*.
\]
Thus the even subsequence determines the stated limsup.

## Specific bounded-prefix concern and exact repair status

A broad statement of the form “a product of fixed-degree binomial polynomials is `O(b^d)`” would be false without controlling the arguments or the sup norm. For example, with `g(1)=1`, `g(b)=-1`, and all other `g=0`, the prefix sums are bounded by one, but `W(y)=binom(b y,1)=by` has degree one in `y` and gives a sum of order `b^2`, not `O(b)`.

That counterexample does **not** apply to the latest manuscript: sharp lines 73--75 now include the explicit hypothesis `||W||_infty=O_d(b^d)`, and lines 76--90 explain the application-specific binomial bound. The only worthwhile remaining wording improvement is to replace the final generic sentence by an explicit application statement, for example:

```tex
For clarity, the only weights used below are
\[
 W_{q,j}(y)=\binom{y-1}{j-1}\binom{b-y}{q-j}
\]
and, for fixed $v$,
\[
 U_v(u)=\binom{u-1}{j-1}
       \binom{v-u-1}{\ell-j-1}
       \binom{b-v}{q-\ell}.
\]
On their nonzero supports every binomial argument lies in $[0,b]$ and every
lower index is fixed (for fixed $k$); hence their sup norms and total
variations are respectively $O_k(b^{q-1})$ and $O_k(b^{q-2})$ as used below.
```

This is an optional clarity patch, not a validity repair. The parent has already made the substantive sup-norm repair in the current branch.

## Effective-rate opportunity (not required for the theorem)

The current midpoint proof only needs `q_{k,t}->0`, and its qualitative equidistribution argument is complete. A quantitative version appears feasible but should be treated as a separate strengthening, not silently inferred from the current text.

The current dimension search gives `epsilon=|r/b-kappa|=O(b^{-1/3})`. For bounded-type `kappa`, a standard discrepancy estimate for the irrational rotation gives `D_H=O(log H/H)`. On a block of length `H`, replacing `kappa` by `r/b` perturbs phases by `O(H epsilon)`, so the block average of the sawtooth prefix error is bounded at the scale
\[
 O\!\left(\frac{\log H}{H}+H\epsilon\right).
\]
Choosing `H` of order `epsilon^{-1/2}=b^{1/6}` and applying Abel summation to the smooth rank weight suggests
\[
 q_{k,t}(b,R_{1/2}(b,r))=O_k(b^{-1/6}\log b).
\]
Since `b=Theta(N^{1/2})`, this would lead, after a complete block-discrepancy proof and explicit finite-range handling, to an optional even-order estimate of the form
\[
 \delta_{\Sigma_N,4}\le C_*N^3+O(N^{35/12}\log N).
\]
The aspect error `O(b^{-2/3})` and the finite rectangular expansion are smaller than this proposed quadrature error. I did not count this as a proved result: the manuscript does not need it for the limsup, and adding it would require a new discrepancy lemma, block-endpoint bookkeeping, and a page-cost decision. The current qualitative theorem is not weakened by its absence.

## Validation and reproducibility evidence

Completed checks:

- Active canonical suite: `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v`; all **35 tests passed**.
- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit`; all sides `m=2,...,7` matched the exact formula and direct enumeration, and the audit ended with `BLL_COEFFICIENT_AUDIT_OK`.
- Formula-free independent checks: all passed. These covered local extrema and aspect inequalities (`k=5,...,9`), defect-two profiles (`k=2,...,7` on two rectangles), clean partial-row profiles for `E=2,...,25`, and the global theorem bound for all tested `N<=35` plus `N=40,50,60` for `k<=4`.
- Formula-free jitter checks: all good tuples matched randomized tie mass exactly, and bad-tuple counts were below `I_k(F)` on three irregular cell sets for `k=2,3,4`.
- Direct `A_{m,q}` audit: all `2<=m<=100`, `0<=q<=5` passed.
- Independent exact odd `Q(sqrt(5))` table audit: all 24 patterns were covered; the stated `D_*` maximizer and gap passed.
- A disposable copy of the current TeX sources compiled with `latexmk` to a **30-page PDF**. An earlier disposable build also found no unresolved references/citations or overfull-box diagnostics.
- Active Python files passed `py_compile`.

One intentionally overbroad all-`k` brute-force script was terminated for resource control after it began redundant factorial-scale enumeration; it produced no result and is not counted as evidence or failure.

## Final disposition

- **Central all-size theorem:** no mathematical defect found; proof coverage is complete at the stated level.
- **Growing-k claims:** arithmetic and quantifiers checked; no counterexample found.
- **Finite bounds and aspect optimization:** independently recomputed; constants and strict inequalities are correct.
- **All-size four-point completion:** current shifted-selector, dimension-search, parity, and limiting-table arguments are coherent and independently checked.
- **Required action:** none for correctness. Recommended only: the explicit `N=k` inequality, and optionally the concrete-weight wording in the Abel lemma.
- **Strengthening:** the effective quadrature rate is plausible and potentially useful, but not necessary and should not be added without a complete quantitative proof and a page-budget decision.
