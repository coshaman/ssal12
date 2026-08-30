# Claim, dependency, and proof owner

Status date: 2026-08-30 KST. This owner concerns the writable successor `revision/manuscript.tex`; predecessor statements are cited by their frozen paths.

## Contribution type and current bottleneck

The contribution is a pure extremal-combinatorics theorem with an explicit permutation construction. It closes Beniamini--Lavee--Linial's fixed-`k>4` exponent question at every order: exact same-axis collision cancellation gives the log-free `O_k(N^(k-1))` rate on their complete rectangular cores, and a prefix-balanced partial row plus one-point odd extension supplies all remaining orders. BLL already own the full two-sided rectangular family; the partial row is the new construction component. Cooper's interval-discrepancy transfer and fixed-base self-products already supply the profile upper bound `O_k(N^(k-1) log N)` on orders `N=2^r`, and Král'--Pikhurko already imply qualitative all-fixed-`k` quasirandomness of the BLL square sequence. No unresolved mathematical or package bottleneck remains after the post-correction revalidation; only the author-controlled submission gates in `venue.md` remain.

## Exact definitions and conventions

- For even `N=2E`, set `a=floor(sqrt(E))`, `b=floor(E/a)`, `r=E-ab`, and `R={ceil(jb/r):1<=j<=r}` when `r>0` (empty when `r=0`). Since `r<a<=b`, the ceiling values are strictly increasing, so `|R|=r`. The cell set is `F_E=([a]x[b]) union ({a+1}xR)`.
- Put two coloured points `(x,y,c)`, `c in {+1,-1}`, over every cell. The `X`- and `Y`-order keys are `(x,-cy,c)` and `(y,cx,c)`. The final `c` is redundant on distinct points but makes injectivity immediate.
- `Pi_{2E}` is obtained by listing the `2E` points in `X`-order and recording their `Y`-ranks. For odd `N>1`, append a rightmost-and-highest point to `Pi_{N-1}`; `Pi_1` is unique.
- The complete rectangle `[a]x[b]` is the core. For a core `k`-subset `S`, `r_x(S),r_y(S)` count distinct original coordinates and `d(S)=2k-r_x(S)-r_y(S)`.
- For `2<=k<=N`, `#_tau(Pi_N)` ranges over all `tau in S_k`; discrepancy is the `l_infinity` distance from `binom(N,k)/k!`. Every asymptotic assertion fixes `k` first.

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

**Claim.** On the near-square `a x b` core, the number of subsets with `d>=2` is `O_k(b^(2k-2))=O_k(E^(k-1))`.

**Dependencies.** For an ordered selection, equality partitions `P_x,P_y` have block counts summing to at most `2k-2`. There are at most `B_k^2` partition pairs, at most `a^s b^t` coordinate assignments, and `2^k` colour assignments. The relation `a<=b<=a+2` converts this to the stated order.

**Obligations.** Counting non-distinct ordered tuples is harmless because only an upper bound is needed; passing to subsets only decreases it. This avoids relying on an unjustified exact division.

### C-BOUNDARY: balanced partial row

**Claim.** The mechanical set `R` has prefix counts `|R intersect [z]|=floor(rz/b)`. For each rank polynomial `f_t(y)=C(y-1,t-1)C(b-y,k-t)`, summation by parts and Pascal's identity give `sum_{y in R}f_t(y)=(r/b)C(b,k)+O_k(b^(k-1))`, uniformly in `t`.

**Dependencies.** The inequality `r<a<=b` first makes `j -> ceil(jb/r)` injective. The exact prefix formula, zero total prefix error, discrete Abel summation, Pascal's identity, and Vandermonde's identity then give the estimate.

**Obligations.** Isolate all classes with two partial points or any coordinate collision at total size `O_k(E^(k-1))`; derive the clean one-partial-point formula rather than infer it from finite data. Manuscript Sections 3 and 5 satisfy these obligations.

### C-UPPER: all-pattern upper bound

**Claim.** For every fixed `k>=2`, one explicit family independent of `k` satisfies `delta_{Pi_N,k}<=C_k N^(k-1)` for every `N>=k`.

**Dependencies.** C-D0, C-D1X/Y, C-BAD, and C-BOUNDARY for even orders. Appending one northeast point changes each count and the uniform target by `O_k(N^(k-1))`; this is applied only when the base order has at least `k` points. The exceptional odd boundary `N=k` is absorbed into `C_k`.

**Obligations.** Use exact arithmetic in validation. Clarify simultaneous-family language: one sequence `(Pi_N)_N` works for every fixed `k`, but constants depend on `k` and no growing-`k` assertion is made.

### C-THETA: exponent-tightness for fixed k>=4

**Claim.** For each fixed `k>=4`, `delta_k(N)=Theta_k(N^(k-1))` as `N->infinity` through all integers.

**External dependency.** Beniamini, Lavee, and Linial, *How Balanced Can Permutations Be?*, Combinatorica 45 (2025), Article 9, DOI `10.1007/s00493-024-00127-x`, Theorem 7. The published theorem states that for every constant `k>=4`, the minimum discrepancy over `S_N` is `Omega(N^(k-1))`; Section 5.2 proves the matching construction only for `k=4`, and Section 7 explicitly asks whether the lower bound is tight for `k>4`.

**Obligations.** Cite Theorem 7 and use asymptotic quantifiers rather than wording the imported big-Omega as a literal finite-`N` inequality without a threshold. The published version, not only arXiv v1, was checked.

### C-PRIORITY: bounded novelty statement

**Claim candidate.** Against the dated searched corpus, no earlier source located proves the log-free `O_k(N^(k-1))` bound for every fixed pattern size on the BLL two-sided family, or extends such a bound to every order.

**Dependencies.** Current primary-source/citation-chain audit in `literature.md`; never an absolute novelty claim.

**Known overlap.** BLL Definition 5.6 defines the full rectangular two-sided construction `ES^pm(n,m)`, and Theorem 8 computes the square specialization's `k=4` profile. Král'--Pikhurko's 4-point characterization already turns that square estimate into qualitative all-fixed-`k` quasirandomness. Cooper's interval-discrepancy transfer and fixed-base self-products supply the profile upper bound `O_k(N^(k-1) log N)` on orders `N=2^r`; they do not establish an exact logarithmic-loss profile order. The new content is therefore the log-free finite rate from collision cancellation and the every-order balanced boundary, not any complete rectangular core, qualitative universality, or the existence of a prior near-optimal quantitative family.

## Current limitations and inherited-risk dispositions

1. `k` is fixed. No bound useful for growing `k=k(N)` is established; partition, colour, and summation constants grow rapidly.
2. The proof targets the optimal exponent, not a sharp leading constant or finite-`N` optimizer.
3. Mixed and triple defect-two layers are nonuniform; only the structurally uniform same-axis pair layers were integrated.
4. The dated public search cannot establish absolute priority or cover unpublished/unindexed work.
5. The artifact is finite diagnostic evidence, not proof of universal quantifiers; its exhaustive routes are intentionally limited to small fixed `k`.
6. The frozen predecessor audit overwrites rather than sums layer counters. The successor uses exact `Counter` aggregation, all-pattern domains, independent formulas, and mutation-sensitive release checks; the predecessor remains unchanged as provenance.
7. Author identities/order, affiliations, funding/conflicts, disclosure decisions, artifact licensing, and external submission authority remain author-controlled gates.

## Generalization-route dispositions

- Bounded-aspect rectangular complete grids preserve exact defect-zero/one cancellation; their estimate is integrated into the proof as the complete-core input.
- A contiguous partial row fails: its prefix imbalance can create `Theta(sqrt(N) N^(k-1))` exceptional mass. The integrated mechanical-word row supplies strict prefix error below one and closes the every-even-order case.
- Adding or deleting `O(1)` points preserves the target order, but arbitrary `Theta(sqrt N)` padding does not. The construction avoids that invalid route; one-point padding is used only from an even order to the adjacent odd order, with `N=k` handled separately.

## Validation design

The successor validation uses three genuinely different finite formulations: (1) direct subset enumeration from exact combinatorial total orders with `Fraction` discrepancy and an exact all-`k!` pattern-domain contract; (2) an import-independent scaled-geometric oracle that reconstructs the same permutations from integer perturbation coordinates and derives the partial row from prefix-count jumps; (3) a closed-form clean-boundary and complete-core oracle derived from the rank and collision formulas, together with exact prefix, Vandermonde, class-partition, same-axis pair-layer, core-mass, and odd-padding checks. The release driver runs these from an isolated read-only source snapshot and rejects start/end source or frozen-predecessor drift. Mutation tests are diagnostic only. Universal truth remains proof-owned.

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

so each difference is `O_k(b^{k-2})` and the total variation is `O_k(b^{k-1})`. Vandermonde's identity gives `sum_y f_t(y)=C(b,k)`, independently of `t`. Consequently

`sum_{y in R} f_t(y) = (r/b) C(b,k) + O_k(b^{k-1})`,

uniformly in `t`.

### Profile decomposition

Call the complete rectangle `[a] x [b]` the core and the `r` cells in the last row partial cells.

1. **Core, defect at most one.** The square proof uses only completeness, not equality of side lengths. Therefore all core `k`-subsets with coordinate defect zero or one are exactly pattern-uniform.
2. **Core, defect at least two.** Equality partitions with `s+t<=2k-2` give `O_k(b^{2k-2})=O_k(E^{k-1})` subsets because `a` and `b` differ by at most two.
3. **At least two partial-row points.** There are at most `C(2r,2) C(2E,k-2)=O_k(E^{k-1})` such subsets.
4. **Exactly one partial-row point, but some coordinate collision.** Core `(k-1)`-subsets having any repeated coordinate number `O_k(E^{k-3/2})`; multiplication by `2r=O(sqrt(E))` gives `O_k(E^{k-1})`. A core point sharing the special point's y-coordinate contributes at most `2r(2a)C(2ab,k-2)=O_k(E^{k-1})`. There is no shared x-coordinate because the partial row is new.
5. **Exactly one partial-row point and no coordinate collision.** The special row is last in X-order. If a pattern `tau` has `tau(k)=t`, then its count in this class is

   `A_tau = 2^k C(a,k-1) sum_{y in R} f_t(y)`.

   For fixed selected x-values, selected y-values, and `tau(k)=t`, the remaining entries of `tau` specify a unique bijection from core x-values to the non-special y-values; all `2^k` colourings induce the same pattern because there are no ties. The balanced partial-row lemma therefore implies that every `A_tau` differs from the average of this class by

   `O_k(a^{k-1}b^{k-1})=O_k(E^{k-1})`.

Let `U` be class 1, `A` class 5, and `B` the union of classes 2--4. For each pattern `tau`,

`#_tau(Pi_N)-C(N,k)/k!
 = (A_tau-A/k!) + (B_tau-B/k!)`,

because `U_tau=U/k!`. The first term is `O_k(E^{k-1})`, and the second has absolute value at most `B=O_k(E^{k-1})`. Thus

`delta_{Pi_N,k}=O_k(N^{k-1})`

for every fixed `k` and every sufficiently large even `N`; finitely many smaller `N` are absorbed into the constant.

### Odd orders

Appending one rightmost-and-highest point changes any one `k`-pattern count by at most `C(N-1,k-1)`, since only subsets containing the new point are new, provided `k<=N-1`. The uniform target changes by `C(N-1,k-1)/k!`. Therefore an `O_k(N^{k-1})` bound for `N-1` implies the same bound for odd `N>=k+1`; the sole remaining admissible odd boundary `N=k` (when `k` is odd) is absorbed into the finite adjustment of `C_k` rather than invoking an undefined `(N-1)`-point `k`-profile.

### Consequence and exact quantifiers

For each fixed `k>=2`, there is a constant `C_k` such that the explicit construction above gives a permutation of **every** order `N>=k` with discrepancy at most `C_k N^{k-1}`. Combined with Beniamini--Lavee--Linial Theorem 7, for each fixed `k>=4` the minimum possible discrepancy is `Theta_k(N^{k-1})` as `N` tends to infinity, with no subsequence restriction.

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

An equality-partition probe at `(m,k)=(4,4),(5,4),(5,5)` found these same-axis pair types uniform and many triple/mixed types nonuniform. At `(m,k)=(4,4)`, only one defect-at-least-two type was uniform (two x-pairs with all y distinct; mass 576), while 98 realized types were nonuniform (mass 30,392). At `(5,5)`, three same-axis pair types were uniform (mass 28,800) while 713 realized types were nonuniform (mass 2,009,320). The strengthening is structurally clean but does not lower the `Theta(E^(k-1))` remainder exponent, because nonuniform triple and mixed defect-two types remain. It is integrated as Lemma 4.1; exact-constant work is therefore safely nonblocking.
