# Claim, dependency, and proof owner

Status date: 2026-08-30 KST. This owner concerns the writable successor `revision/manuscript.tex`; predecessor statements are cited by their frozen paths.

## Contribution type and current bottleneck

The contribution is a pure extremal-combinatorics theorem with an explicit permutation construction. It closes Beniamini--Lavee--Linial's fixed-`k>4` exponent question at every order, but no longer stops at that exponent: the proof tracks a simultaneous `2*3^(k-1)k^4/k!` coefficient, improves it to `4e^2k^4/k!` when `N>=2k^2+1`, gives relative balance whenever `k!k^4=o(N)`, and derives an exact composition/colour-word formula for every profile entry of every complete rectangle. The square specialization determines the leading coefficient for every fixed `k` and corrects BLL's printed `k=4` coefficient from `2/9` to `5/36`. A reusable stability theorem allows `O(sqrt(A))` exterior cells in arbitrarily many rows when their aggregate column prefix discrepancy is bounded. BLL already own the full two-sided rectangular family; the partial row is the new construction component. Cooper's 2004 transfer together with his 2005 every-order Sós family supplies the nearest `O_k(N^(k-1) log N)` benchmark, while Král'--Pikhurko supplies the qualitative benchmark. The remaining risks are exact-formula/correction verification and bounded priority, not theorem breadth.

## Exact definitions and conventions

- For even `N=2E`, set `a=floor(sqrt(E))`, `b=floor(E/a)`, `r=E-ab`, and `R={ceil(jb/r):1<=j<=r}` when `r>0` (empty when `r=0`). Since `r<a<=b`, the ceiling values are strictly increasing, so `|R|=r`. The cell set is `F_E=([a]x[b]) union ({a+1}xR)`.
- Put two coloured points `(x,y,c)`, `c in {+1,-1}`, over every cell. The `X`- and `Y`-order keys are `(x,-cy,c)` and `(y,cx,c)`. The final `c` is redundant on distinct points but makes injectivity immediate.
- `Pi_{2E}` is obtained by listing the `2E` points in `X`-order and recording their `Y`-ranks. For odd `N>1`, append a rightmost-and-highest point to `Pi_{N-1}`; `Pi_1` is unique.
- The complete rectangle `[a]x[b]` is the core. For a core `k`-subset `S`, `r_x(S),r_y(S)` count distinct original coordinates and `d(S)=2k-r_x(S)-r_y(S)`.
- For `2<=k<=N`, `#_tau(Pi_N)` ranges over all `tau in S_k`; discrepancy is the `l_infinity` distance from `binom(N,k)/k!`. The extremal `Theta_k` and square leading-coefficient assertions fix `k`, while the explicit family bound is simultaneous and yields a separate growing-`k` corollary.

## Claim-dependency map

### C-ORD: exact total orders and geometric realization

**Claim.** The two keys are injective on `F_E x {+1,-1}`. With `M=max(a+1,b)`, every `0<epsilon<arctan(1/(2M))` makes rotation of colour `c` through `c epsilon` induce exactly these orders.

**Dependencies.** Elementary comparison of points with unequal original coordinates and direct tie evaluation. The principal-interval bound is essential: the weaker periodic condition `epsilon>0` and `tan(epsilon)<1/(2M)` admits `epsilon=pi`, which collapses the two copies already at `N=2`. No external theorem.

**Obligations.** Check both signs, same-cell opposite colours, strictness of the margin, unequal-coordinate preservation on both axes, and tie resolution. The manuscript gives the symbolic comparison; the scaled-geometric oracle implements independent integer perturbation coordinates.

### C-D0: defect-zero exact uniformity

**Claim.** In any complete rectangle, for fixed `k`-sets `X_0,Y_0`, all subsets using each selected coordinate exactly once contribute exactly `2^k` occurrences to every `tau in S_k`.

**Dependencies.** Bijections `X_0 -> Y_0` are in one-to-one correspondence with `S_k`; colors do not affect either order when no coordinate ties occur.

**Obligations.** State that the `k!` underlying cell sets are distinct and that no subset can contain both colors of one cell in defect zero.

### C-D1X/C-D1Y: defect-one exact uniformity

**Claim.** For every fixed x-coordinate multiset with multiplicity at most two and every fixed `k`-set of y-coordinates, the repeated-x layer contributes equally to every pattern. With `q` repeated pairs, every pattern has exactly `2^(k-q)` colourings. The transposed statement holds for y-multisets.

**Dependencies.** Repeated pairs are disjoint adjacent blocks in the selected-point `X`-order. For each pair, the four colour pairs realize either local orientation twice; singleton colours are free. Pair choices are independent. The `Y`-case is symmetric.

**Obligations.** State adjacency relative to the selected points, independence across pairs, and that a same-cell colour pair has both an x- and y-collision. These are explicit in Lemma 4.1 and checked on multiple rectangles and pattern sizes.

### C-BAD: second-order population bound

**Claim.** On the near-square `a x b` core, the number of subsets with `d>=2` is at most
`(2^k/k!) C(k(k-1),2) b^(2k-2)`.

**Dependencies.** There are `k(k-1)` elementary pair-equality events over the two axes. Defect at least two forces at least two distinct events; any two impose two independent coordinate equalities. Union bound over event pairs, choose colors, then divide exactly by the `k!` injective labelings of every genuine subset.

**Obligations.** Counting non-distinct labelled tuples is harmless because only an upper bound is needed. The division by `k!` is justified only after restricting the target to genuine distinct subsets, each of which has exactly `k!` labelings.

### C-BOUNDARY: balanced partial row

**Claim.** The mechanical set `R` has prefix counts `|R intersect [z]|=floor(rz/b)`. For each rank polynomial `f_t(y)=C(y-1,t-1)C(b-y,k-t)`, summation by parts, Pascal, and Vandermonde give error at most `v_t C(b-1,k-1)`, where `v_t=1` at the two endpoint ranks and `v_t=2` otherwise.

**Dependencies.** The inequality `r<a<=b` first makes `j -> ceil(jb/r)` injective. The exact prefix formula, zero total prefix error, discrete Abel summation, Pascal's identity, and Vandermonde's identity then give the estimate.

**Obligations.** Isolate all classes with two partial points or any coordinate collision at total size `O_k(E^(k-1))`; derive the clean one-partial-point formula rather than infer it from finite data. The weighted-rank lemma, stability theorem, and specialized boundary-decomposition section satisfy these obligations.

### C-STABILITY: aggregate balanced-boundary theorem

**Claim.** Let `C=[a]x[b]`, `A=ab`, and let `H` be any finite set of exterior cells with `x>a` and `y in [b]`. If `w_y` is the aggregate number of boundary cells in column `y`, then the clean one-boundary stratum has exact profile `2^k C(a,k-1) S_{tau(k)}(w)`. Its centered discrepancy is controlled by the rank functional `Delta_k(w)`, and the finite master inequality in Theorem 6.1 bounds all remaining strata by core collision counts, two-boundary mass, and shared-column mass. Bell partition counting gives `T_{j,>=d} <= 2^j B_j^2 rho^(d/2) A^(j-d/2)/j!`. Therefore bounded aspect ratio, `|H|=O(sqrt(A))`, and bounded aggregate prefix discrepancy imply `O_k(N^(k-1))` independently of the number and shapes of exterior rows.

**Dependencies.** C-D0/C-D1, the weighted version of C-BOUNDARY, equality-partition counting, and a disjoint class assignment that sends one-boundary core collisions before shared-column cases. The generic theorem is fixed-`k`; the factorial-preserving specialized ledger remains the owner of growing-`k` consequences.

**Evidence and obligations.** Independent symbolic audits found no P0/P1 defect; one P2 wording defect in the source report (overlapping classes called a partition) was removed by the ordered class assignment. A standalone exhaustive checker covered 4,008 full-profile instances over 1,341 boundary configurations and 20,469,749 directly enumerated subsets, including repeated columns, multiple exterior rows, `k=2`, and `k` above one or both side lengths, with no inequality or formula failure. The committed test independently checks seven representative multirow cases, the exact clean formula, weighted-rank bound, Bell estimates, and finite master inequality.

### C-UPPER: all-pattern upper bound

**Claim.** For all `2<=k<=N`, one explicit family independent of `k` satisfies
`delta_{Pi_N,k} <= 2*3^(k-1) k^4 N^(k-1)/k!`. If `N>=2k^2+1`, the coefficient improves to `4e^2 k^4/k!`. Hence absolute profile-density error is at most `6e^2 k^4/N`, while relative error is at most `6e^2 k^4 k!/N`.

**Dependencies.** C-D0, C-D1X/Y, C-BAD, and C-BOUNDARY for even orders. Put `rho=b^2/E`, so `rho<=3` globally and `rho<=1+2/k` once `E>=k^2`. The proof-owned coefficient `C_rho(k)` tracks clean boundary, core defect, one-partial collision, two-partial/shared-y, and odd padding terms separately. One-point padding costs exactly at most `(1-1/k!)C(M,k-1)`.

**Obligations.** Preserve the factorial denominators instead of discarding them; handle odd `N=k` directly rather than by padding. For normalized bounds use `C(N,k)>=(3/4)N^k/k!` when `N>=2k^2+1`. Distinguish absolute density balance (`k=o(N^(1/4))`) from relative balance (`k!k^4=o(N)`, in particular `k<=(1-epsilon)log N/log log N`).

### C-EXACT: exact rectangular profile and square leading coefficients

**Claim.** For compositions `alpha,beta` of `k`, let `w_tau(alpha,beta)` count colour words whose same-coordinate tie keys realize `tau`. Then
`#_tau(ES^pm(a,b))=sum w_tau(alpha,beta) C(a,len(alpha)) C(b,len(beta))` exactly. In the square specialization, centering removes every coefficient from defect zero and one; defect two gives an explicit `lambda_(k,tau)` and
`delta=Lambda_k m^(2k-2)+O_k(m^(2k-3))`.

**Evidence.** A structurally separate implementation enumerates compositions and admissible colour words, not point subsets. It agrees pattern-by-pattern with direct profiles on square cases through `k=5` and on five nonsquare rectangles through `k=5`; its total mass is `C(2ab,k)`. On squares it gives `Lambda_2=1/2`, `Lambda_3=4/9`, `Lambda_4=5/36`, `Lambda_5=1/40`, `Lambda_6=43/16200`.

**Obligations.** The admissibility inequalities must encode both final tie orders and exclude repeated coloured points. The bivariate formula must choose `len(alpha)` x-values from `a` and `len(beta)` y-values from `b`. The square leading-term deduction must explicitly use exact defect-zero/one uniformity, not merely degree counting. For `k=4`, all 24 patterns fall into the six centred polynomial values printed in the manuscript; the resulting exact discrepancy is independently checked for `2<=m<=10`.

### C-THETA: exponent-tightness for fixed k>=4

**Claim.** For each fixed `k>=4`, `delta_k(N)=Theta_k(N^(k-1))` as `N->infinity` through all integers.

**External dependency.** Beniamini, Lavee, and Linial, *How Balanced Can Permutations Be?*, Combinatorica 45 (2025), Article 9, DOI `10.1007/s00493-024-00127-x`, Theorem 7. The published theorem states that for every constant `k>=4`, the minimum discrepancy over `S_N` is `Omega(N^(k-1))`; Section 5.2 proves the matching construction only for `k=4`, and Section 7 explicitly asks whether the lower bound is tight for `k>4`.

**Obligations.** Cite Theorem 7 and use asymptotic quantifiers rather than wording the imported big-Omega as a literal finite-`N` inequality without a threshold. The published version, not only arXiv v1, was checked.

### C-PRIORITY: bounded novelty statement

**Claim candidate.** Against the dated terminology-diverse searched corpus, no earlier source located proves the log-free all-`k` rate on the BLL two-sided family, the exact composition/colour-word profile formula and general leading coefficient, the explicit growing-`k` regime, or the every-order extension.

**Dependencies.** Current primary-source/citation-chain audit in `literature.md`; never an absolute novelty claim.

**Known overlap.** BLL Definition 5.6 defines the full rectangular two-sided construction `ES^pm(n,m)` and Theorem 8 uses interpolation for the square `k=4` profile, but its printed `2/9` leading discrepancy coefficient is inconsistent with the exact profile: the corrected value is `5/36`. Král'--Pikhurko's 4-point characterization already turns asymptotic square balance into qualitative all-fixed-`k` quasirandomness. Cooper's interval-discrepancy transfer and 2005 Sós permutations supply an explicit every-order profile bound `O_k(N^(k-1) log N)`; therefore every-order explicitness alone is not new. The new content is the exact profile/leading-term theorem, balanced-boundary stability, explicit growing-`k` control, and the log-free finite rate, not any complete rectangular core or qualitative universality.

## Current limitations and inherited-risk dispositions

1. The explicit coefficient yields relative balance up to the factorial threshold `k!k^4=o(N)` and absolute density balance whenever `k=o(N^(1/4))`; no claim is made that either threshold is sharp.
2. The exact formula determines the square construction's leading constant, not the sharp leading constant for the extremal minimum `delta_k(N)` or a finite-`N` optimizer.
3. The every-order family provably has no universal normalized leading coefficient: three `k=4` subsequences have distinct limits. A full classification of all residue-dependent coefficients remains open.
4. The dated terminology-diverse public search cannot establish absolute priority or cover unpublished/unindexed work. The stronger claims increase, rather than eliminate, the need for expert priority scrutiny.
5. The artifact is finite diagnostic evidence, not proof of universal quantifiers; its exhaustive routes are intentionally limited to small fixed `k`.
6. The frozen predecessor audit overwrites rather than sums layer counters. The successor uses exact `Counter` aggregation, all-pattern domains, independent formulas, and mutation-sensitive release checks; the predecessor remains unchanged as provenance.
7. Author identities/order, affiliations, funding/conflicts, disclosure decisions, artifact licensing, and external submission authority remain author-controlled gates.

## Generalization-route dispositions

- Bounded-aspect rectangular complete grids preserve exact defect-zero/one cancellation; their estimate is integrated into the proof as the complete-core input.
- Sparse boundary cells need not lie in one row: the integrated stability theorem allows `O(sqrt(A))` cells in arbitrarily many exterior rows when their aggregate column weights have bounded prefix discrepancy. A contiguous partial row still fails this condition and can create `Theta(sqrt(N) N^(k-1))` exceptional mass. The mechanical-word row supplies strict prefix error below one and, with the sharper ledger, closes the every-even-order case uniformly in `k`.
- Adding or deleting `O(1)` points preserves the target order, but arbitrary `Theta(sqrt N)` padding does not. The construction avoids that invalid route; one-point padding is used only from an even order to the adjacent odd order, with `N=k` handled separately.

## Validation design

The successor validation uses four genuinely different finite formulations: (1) direct subset enumeration from exact combinatorial total orders with `Fraction` discrepancy and an exact all-`k!` pattern-domain contract; (2) an import-independent scaled-geometric oracle; (3) the closed-form clean-boundary oracle; and (4) the composition/colour-word rectangular formula, which never enumerates point subsets. A standalone C++ coordinate/subset enumerator independently matched 97 rectangular cases (`1<=a,b<=5`, all admissible `k<=5`, plus `k=N` degeneracies) over 4,667,323 subsets. A separate exhaustive balanced-boundary checker covered 694 parameter triples and 58,701 multirow/repeated-column boundary sets; the release test retains seven representative exact cases. Exact prefix, Vandermonde, class-partition, same-axis pair-layer, structural-boundary, rectangular-profile mass/domain, leading-vector, boundary-oscillation, and simultaneous-bound checks all use exact arithmetic. The schema-3 payload now carries every audited profile bin, including zero bins. Both validators independently rebuild the `S_k` label set and recompute profile mass, range, and discrepancy from these raw counts; mutations to a nonnegative discrepancy, a count, or a domain label are release-blocking. They also reject impossible shapes, negative errors, false predicates, missing/duplicated cases, missing leading or boundary entries, and malformed roots; a sparse-profile test separately requires `exact_discrepancy` to include omitted zero bins, while the composition-coefficient test rejects empty, zero, negative, Boolean, or nonintegral multiplicity parts. Authoritative reproduction re-executes a byte-identical read-only driver copy, requires it to match live and snapshotted source, enforces exactly 24 tests, sanitizes inherited Python/TeX state, postchecks source bytes and snapshot permissions, rebuilds with `latexmk -norc`, and rechecks frozen predecessor paths. Universal truth remains proof-owned.

A full proof-assistant formalization is not proportionate here. The trust-critical argument couples asymptotic equality-partition counts, discrete summation by parts, and a five-class decomposition; encoding the surrounding finite-asymptotic library would cost more than this short paper's proof and would still require a theorem-alignment audit. The scaled-geometric oracle, direct-profile enumerator, and separately implemented binomial oracle attack the construction, full finite counts, and highest-risk identity through distinct routes. Reconsider Lean/Isabelle only if a reusable asymptotic permutation-profile library appears or a reviewer identifies a proof obligation that these routes do not isolate.

## Milestone derivation: extension to every order

Status: proved, integrated, finite-oracle checked, and independently re-reviewed on 2026-08-30. This supersedes the square-only scope.

### Construction

For an even order `N=2E`, let

- `a=floor(sqrt(E))`, `b=floor(E/a)`, and `r=E-ab`;
- `R={ceil(jb/r): 1<=j<=r}` if `r>0`, and `R=empty` if `r=0`;
- `F=([a] x [b]) union ({a+1} x R)`.

Since `r<a<=b`, one has `b/r>1` when `r>0`; therefore the ceiling values are strictly increasing and `|R|=r`. Thus `|F|=E`, `0<=r<a`, and `a<=b<=a+2`. Put two coloured copies over every cell of `F` and order them by the same exact keys as the BLL rectangular core:

`(x,y,c) <_X (x',y',c')` by `(x,-cy,c)`, and
`(x,y,c) <_Y (x',y',c')` by `(y,cx,c)`.

These injective keys define a permutation `Pi_N` on exactly `2E=N` points. For odd `N>1`, form `Pi_N` by appending one new rightmost-and-highest point to `Pi_{N-1}`. The order-one case is trivial.

### Balanced partial-row lemma

For every prefix `[z] subseteq [b]`,

`|R intersect [z]| = floor(rz/b)`.

Indeed, `ceil(jb/r)<=z` iff `j<=rz/b`. Hence the prefix sums of `d_y=1_R(y)-r/b` have absolute value less than one and total sum zero.

For `1<=t<=k`, define

`f_t(y)=C(y-1,t-1) C(b-y,k-t)`,

with out-of-range binomial coefficients zero. Discrete summation by parts gives

`|sum_y d_y f_t(y)| <= sum_{y=1}^{b-1} |f_t(y+1)-f_t(y)|`.

Pascal's identity yields

`f_t(y+1)-f_t(y)
 = C(y-1,t-2)C(b-y-1,k-t)
 - C(y-1,t-1)C(b-y-1,k-t-1)`,

and Vandermonde bounds the sum of the two nonnegative terms by `2 C(b-1,k-1)`. Also `sum_y f_t(y)=C(b,k)`, independently of `t`. Consequently

`|sum_{y in R} f_t(y) - (r/b) C(b,k)| <= 2 C(b-1,k-1)`,

uniformly in `t`.

### Profile decomposition

Call the complete rectangle `[a] x [b]` the core and the `r` cells in the last row partial cells.

1. **Core, defect at most one.** The square proof uses only completeness, not equality of side lengths. Therefore all core `k`-subsets with coordinate defect zero or one are exactly pattern-uniform.
2. **Core, defect at least two.** Equality partitions give at most `2^k B_k^2 (3E)^(k-1)` subsets.
3. **At least two partial-row points.** There are at most `2^(k-1)E^(k-1)` such subsets.
4. **Exactly one partial-row point, but some coordinate collision.** Repeated core coordinates contribute at most `2^(k-1)k^2E^(k-1)`, and sharing the special point's y-coordinate contributes at most `2^kE^(k-1)`.
5. **Exactly one partial-row point and no coordinate collision.** The special row is last in X-order. If a pattern `tau` has `tau(k)=t`, then its count in this class is

   `A_tau = 2^k C(a,k-1) sum_{y in R} f_t(y)`.

   For fixed selected x-values, selected y-values, and `tau(k)=t`, the remaining entries of `tau` specify a unique bijection from core x-values to the non-special y-values; all `2^k` colourings induce the same pattern because there are no ties. Since the rank errors sum to zero over `t`, every `A_tau` differs from the class average by at most `2^(k+1)C(a,k-1)C(b-1,k-1) <= 2^(k+1)E^(k-1)`.

Let `U` be class 1, `A` class 5, and `B` the union of classes 2--4. For each pattern `tau`,

`#_tau(Pi_N)-C(N,k)/k!
 = (A_tau-A/k!) + (B_tau-B/k!)`,

because `U_tau=U/k!`. The first term has the preceding explicit bound, and the second has absolute value at most `B`. Using `B_k<=k^k` gives

`delta_{Pi_N,k}<=(16 k^2)^k E^(k-1)`

for every even order and every `2<=k<=N`.

### Odd orders

Appending one rightmost-and-highest point changes the centered count by at most `(1-1/k!)C(N-1,k-1)`. The sole odd boundary `N=k` has discrepancy exactly `1-1/k!`. Both are absorbed by the padding term in `C_rho(k)` without a finite-case asymptotic convention.

### Consequence and exact quantifiers

For every `2<=k<=N`, the construction gives discrepancy at most `2*3^(k-1)k^4 N^(k-1)/k!`; when `N>=2k^2+1`, the coefficient improves to `4e^2k^4/k!`. The latter yields absolute density error at most `6e^2k^4/N` and relative error at most `6e^2k^4k!/N`. Combined with Beniamini--Lavee--Linial Theorem 7, the fixed-`k` extremal minimum is `Theta_k(N^(k-1))` for every `k>=4`.

This theorem materially strengthens the predecessor. It was integrated after the balanced-row formula, exception counts, odd-order boundary, geometric realization, and broad direct finite profiles passed local and specialist checks; the surviving proof-review findings were closed by explicit quantifier and angle bounds.

## Milestone: direct all-order sweep (2026-08-30)

A direct all-order sweep, independent of the symbolic profile formulas, enumerated every $k$-subset, reconstructed each pattern from the one-line permutation, and used exact `Fraction` arithmetic for all orders in `k=2, N=2..1000`; `k=3, N=3..120`; `k=4, N=4..42`; and `k=5, N=5..24`. The largest observed values of `delta(Pi_N,k)/N^(k-1)` were, respectively,

- `2333/1942` at `N=971`, with discrepancy `2333/2`;
- `34207/79350` at `N=115`, with discrepancy `34207/6`;
- `4933/128625` at `N=35`, with discrepancy `4933/3`;
- `39/13720` at `N=7`, with discrepancy `273/40`.

This bounded sweep is not a proof of the universal theorem. Its role is adversarial edge-case and scaling validation across every order in the stated ranges, complementing the symbolic class decomposition and rank-balance oracle.

## Milestone strengthening: same-axis disjoint pairs (2026-08-30)

The defect-zero/one lemma extends exactly. Fix an x-coordinate multiset with `q` repeated pairs and no multiplicity above two, and fix `k` distinct y-coordinates. For any target pattern, the x-blocks determine a unique uncoloured coordinate assignment. Every repeated pair has exactly two of its four colourings giving the required local order, independently of the other pairs, and all singleton colours are free. Thus every pattern has exactly `2^q 2^(k-2q)=2^(k-q)` colourings. The y-axis statement is symmetric.

An equality-partition probe at `(m,k)=(4,4),(5,4),(5,5)` found these same-axis pair types uniform and many triple/mixed types nonuniform. At `(m,k)=(4,4)`, only one defect-at-least-two type was uniform (two x-pairs with all y distinct; mass 576), while 98 realized types were nonuniform (mass 30,392). At `(5,5)`, three same-axis pair types were uniform (mass 28,800) while 713 realized types were nonuniform (mass 2,009,320). The strengthening is structurally clean but does not lower the `Theta(E^(k-1))` remainder exponent. The exact rectangular-profile formula below now classifies these nonuniform strata collectively rather than discarding them.

## Milestone strengthening: exact rectangular profile and growing pattern size (2026-08-30)

For every rectangular core, each selected set has unique consecutive equality-block compositions `alpha,beta` in final X- and Y-order. Once their distinct coordinate values are chosen, the two tie-key orders depend only on a colour word. Requiring strict increase of the induced X-keys within each `alpha` block and Y-keys within each `beta` block defines `w_tau(alpha,beta)`. This gives the exact bivariate binomial-basis identity

`#_tau(ES^pm(a,b)) = sum_(alpha,beta) w_tau(alpha,beta) C(a,len(alpha)) C(b,len(beta))`.

The proof is a bijection, not interpolation. After centering, all coefficients from defect zero and one vanish by exact pattern uniformity. Terms of total defect two supply the coefficient of `m^(2k-2)`; higher defect has degree at most `2k-3`. Thus the formula gives a finite exact leading coefficient for every fixed `k`.

The defect-two layer itself has a local closed form. With `T_x` the number of length-three position windows whose middle value is not a peak, `T_y=T_x(tau^(-1))`, and local incidence signs `H_i,V_i` as defined in the manuscript,

`g_k(tau)=T_x+T_y+(11-4k)/3-(k/(k-1)) sum_i H_i V_i`,

`lambda_(k,tau)=2^(k-2) g_k(tau)/(k!(k-2)!)`.

This follows from a complete five-type classification: one triple or two pairs on either axis, or one pair on each axis. It reduces evaluation of the square discrepancy constant from a composition/colour-word sum to `O(k k!)`. The release artifact requires the local vector to agree exactly with the independent composition vector for every pattern through `k=6`; an additional disposable `k=7` cross-check covered all `5040` patterns, returned `Lambda_7=1/4050`, and agreed exactly (composition `191.199s`, local `0.038s`).

At `k=4`, the 24 centred profile polynomials take six values with multiplicities `1,3,9,3,6,2`. Their maximum absolute value gives

`delta = m^2(m^2-1)(16m^2-3)/144` for `m=2,3`, and
`delta = 5m^2(m^2-1)(4m^2-9)/144` for `m>=4`.

Hence the leading coefficient is `5/36`, not the `2/9` printed in BLL Theorem 8. This correction was found by the composition formula, then reproduced by direct subset profiles from the exact keys and by a floating-point small-angle geometric construction. The release artifact hard-codes neither the profile counts nor the proof: it computes admissible colour words, checks full domains and masses, and compares with direct enumeration.

Tracking pair-equality witnesses and preserving all factorial denominators yields the global and refined coefficients above. Relative balance holds throughout `k!k^4=o(N)`, including `k<=(1-epsilon)log N/log log N`; absolute profile-density balance holds already for `k=o(N^(1/4))`. The threshold is not claimed sharp.

The every-order leading constant does not exist for this family. Appending `q=O(1)` northeast points adds the leading centred vector

`q 2^(k-1)(k 1_{tau(k)=k}-1)/(k!(k-1)!)`.

For `k=4`, maximizing the combined vectors gives, respectively,

`delta(Pi_N,4)/N^3 -> 5/288, 1/48, 1/24`

along `N=2m^2, 2m^2+1, 2m^2+2`. At the last order the two partial-row points fail to be northeast only relative to `O(m)` tied top-row points, an `O(m^5)` lower-order class. Thus arithmetic boundary oscillation is proved, not merely listed as an unresolved caveat.
