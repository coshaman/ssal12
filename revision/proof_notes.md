# Claim, dependency, and proof owner

Status date: 2026-08-30 KST. This owner concerns the writable successor `revision/manuscript.tex`; predecessor statements are cited by their frozen paths.

## Contribution type and current bottleneck

The contribution is a pure extremal-combinatorics theorem with an explicit permutation construction. Its central value is not an algorithm or empirical result: it closes Beniamini--Lavee--Linial's published fixed-`k>4` distance-gap question along the signed-grid family by proving exact first-order collision cancellation for every fixed pattern size. The present proof is short and structurally plausible, but the predecessor package does not yet meet a publishable trust bar. The immediate bottlenecks are (i) obligation-level presentation of the defect-one bijection and quantifiers, (ii) an artifact bug that makes the recorded `total_discrepancy` values invalid, (iii) a bounded current novelty audit, and (iv) determining whether the sparse size restriction `N=2m^2` can be removed or materially densified.

## Exact definitions and conventions

- Integers satisfy `m>=1` and `2<=k<=N=2m^2` unless an asymptotic statement explicitly fixes `k` and lets `m->infinity`.
- `Q_m=[m]x[m]x{+1,-1}`. A point is `(x,y,c)`.
- `X`-order key: `(x,-cy)`; `Y`-order key: `(y,cx)`. The implementation appends `c` only as a redundant deterministic key; equality of the displayed two-part key already forces equality of the point.
- `Pi_m` is the permutation obtained by listing points in `X`-order and taking their `Y`-ranks.
- For a `k`-subset `S`, `r_x(S)` and `r_y(S)` count distinct original grid coordinates and `d(S)=2k-r_x-r_y`.
- The pattern count `#_tau(Pi_m)` ranges over all `tau in S_k`; discrepancy is the `l_infinity` distance from the real uniform coordinate `binom(N,k)/k!`.

## Claim-dependency map

### C-ORD: exact total orders and geometric realization

**Claim.** The two keys are injective on `Q_m`; for every sufficiently small `epsilon>0`, specifically any `epsilon` with `cos(epsilon)-2m sin(epsilon)>0`, rotating color `c` by angle `c epsilon` induces exactly these orders and produces distinct axis-unaligned points.

**Dependencies.** Elementary comparison of points with unequal original coordinates and direct tie evaluation. No external theorem.

**Obligations.** Check both signs, same-cell opposite colors, strictness of the margin, and that simultaneous equality of rotated coordinates cannot occur. The predecessor verifier checks one numerical epsilon only; a symbolic proof belongs in the manuscript.

### C-D0: defect-zero exact uniformity

**Claim.** For fixed `k`-sets `X_0,Y_0 subset [m]`, all subsets using each selected x- and y-coordinate exactly once contribute exactly `2^k` occurrences to every `tau in S_k`.

**Dependencies.** Bijections `X_0 -> Y_0` are in one-to-one correspondence with `S_k`; colors do not affect either order when no coordinate ties occur.

**Obligations.** State that the `k!` underlying cell sets are distinct and that no subset can contain both colors of one cell in defect zero.

### C-D1X/C-D1Y: defect-one exact uniformity

**Claim.** For every fixed x-coordinate multiset with exactly one doubleton and every fixed `k`-set of y-coordinates, the repeated-x layer contributes exactly the same number to every pattern. The transposed statement holds for one repeated y-coordinate.

**Dependencies.** The repeated pair is adjacent in `X`-order. For its two distinct y-values, the four color pairs realize each orientation twice; the other `k-2` colors are free. Quotienting assignments by exchange of the two repeated-x slots gives `k!/2` unordered assignments, whose two adjacent resolutions partition `S_k`. In the y-case they partition by an adjacent transposition of values.

**Obligations.** Replace the predecessor's compressed pairing prose with an explicit bijection: for a fixed repeated position `i`, map each `tau` to the unordered assignment obtained by forgetting the order of `tau(i),tau(i+1)`; then exactly `2^{k-1}` colorings realize `tau`. Spell out the analogous value-adjacent map for y-collisions. Verify `k=2`, small `m`, and that a same-cell color pair has both an x- and y-collision and hence is not in this layer.

### C-BAD: second-order population bound

**Claim.** If `R_k(m)` counts subsets with `d>=2`, then
`R_k(m) <= 2^k B_k^2 m^(2k-2)/k!`.

**Dependencies.** For an ordered selection, equality partitions `P_x,P_y` have block counts summing to at most `2k-2`. There are at most `B_k^2` partition pairs, at most `m^(|P_x|+|P_y|)` coordinate assignments, and `2^k` color assignments.

**Obligations.** Explicitly say this counts non-distinct ordered tuples as well and therefore is an upper bound; every actual `k`-subset has exactly `k!` distinct orderings, so division is valid. `m^(s+t)<=m^(2k-2)` uses `m>=1`.

### C-UPPER: all-pattern upper bound

**Claim.** For fixed `k>=2` and every `m` with `2m^2>=k`,
`delta_{Pi_m,k} <= C_k N^(k-1)`, with the explicit valid choice
`C_k = 2 B_k^2/k!` because `2^k m^(2k-2)=2 N^(k-1)` for `N=2m^2`.

**Dependencies.** C-D0, C-D1X/Y, and C-BAD. If `G` is the total good population and `b_tau` the bad contribution, then `#_tau=G/k!+b_tau`, while `binom(N,k)/k!=G/k!+R/k!`; hence the absolute difference is `|b_tau-R/k!|<=R`.

**Obligations.** Use exact integer/rational arithmetic in validation. The sharper elementary bound `max(R/k!,R-R/k!)` is available but does not change order. Clarify simultaneous-family language: one sequence `(Pi_m)_m` works for every fixed `k`, but constants depend on `k` and the statement is not uniform when `k` grows with `N`.

### C-THETA: exponent-tightness for fixed k>=4

**Claim.** For each fixed `k>=4`, `delta_{Pi_m,k}=Theta_k(N^(k-1))` as `m->infinity` along `N=2m^2`.

**External dependency.** Beniamini, Lavee, and Linial, *How Balanced Can Permutations Be?*, Combinatorica 45 (2025), Article 9, DOI `10.1007/s00493-024-00127-x`, Theorem 7. The published theorem states that for every constant `k>=4`, the minimum discrepancy over `S_N` is `Omega(N^(k-1))`; Section 5.2 proves the matching construction only for `k=4`, and Section 7 explicitly asks whether the lower bound is tight for `k>4`.

**Obligations.** Cite Theorem 7 and use asymptotic quantifiers rather than wording the imported big-Omega as a literal finite-`N` inequality without a threshold. Verify the final version, not only arXiv v1.

### C-PRIORITY: bounded novelty statement

**Claim candidate.** Against the dated searched corpus, no earlier source located proves that the Beniamini--Lavee--Linial two-sided Erdős--Szekeres family has `O_k(N^(k-1))` discrepancy for every fixed `k`.

**Dependencies.** Current primary-source/citation-chain audit in `literature.md`; never an absolute novelty claim.

**Known overlap.** Beniamini--Lavee--Linial Definition 5.6 already defines the same two-sided construction and Theorem 8 computes its `k=4` profile. The new content must therefore be framed as the all-fixed-`k` collision-cancellation theorem for their construction, not as invention of the construction.

## Limitations and incomplete work mined from the predecessor

1. The construction is stated only at `N=2m^2`; no every-`N` result is proved.
2. `k` is fixed. No bound useful for growing `k=k(N)` is established; Bell-number constants grow rapidly.
3. The paper gives a coarse bad-population constant and no exact leading term or tightness profile for the construction.
4. Defect-two and higher layers are not classified; some sublayers may cancel and could sharpen constants or support rectangular/general-size extensions.
5. The predecessor cites only Beniamini--Lavee--Linial and does not delimit overlap with their Definition 5.6/Theorem 8.
6. There is no author/venue metadata and no current format target.
7. The computational audit is finite diagnostic evidence, not a validation of the universal quantifiers. Its driver incorrectly overwrites rather than sums layer counters when computing `total_discrepancy`; the packaged `results.json` differs from the committed one only by CRLF/LF normalization.
8. The historical plan contains unchecked boxes and a stale inaccessible Windows attachment path; it is frozen provenance, not an active completion record.

## Generalization-route dispositions

- Bounded-aspect rectangular complete grids preserve exact defect-zero/one cancellation; their estimate is integrated into the proof as the complete-core input.
- A contiguous partial row fails: its prefix imbalance can create `Theta(sqrt(N) N^(k-1))` exceptional mass. The integrated mechanical-word row supplies strict prefix error below one and closes the every-even-order case.
- Adding or deleting `O(1)` points preserves the target order, but arbitrary `Theta(sqrt N)` padding does not. The construction avoids that invalid route; one-point padding is used only from an even order to the adjacent odd order, with `N=k` handled separately.

## Validation design

The successor validation uses three genuinely different finite formulations: (1) direct subset enumeration from exact combinatorial total orders with `Fraction` discrepancy and an exact all-`k!` pattern-domain contract; (2) an import-independent scaled-geometric oracle that reconstructs the same permutations from integer perturbation coordinates and derives the partial row from prefix-count jumps; (3) a closed-form clean-boundary and complete-core oracle derived from the rank and collision formulas, together with exact prefix, Vandermonde, class-partition, same-axis pair-layer, core-mass, and odd-padding checks. The release driver runs these from an isolated read-only source snapshot and rejects start/end source or frozen-predecessor drift. Mutation tests are diagnostic only. Universal truth remains proof-owned.

A full proof-assistant formalization is not proportionate here. The trust-critical argument couples asymptotic equality-partition counts, discrete summation by parts, and a five-class decomposition; encoding the surrounding finite-asymptotic library would cost more than the six-page proof and would still require a theorem-alignment audit. The scaled-geometric oracle, direct-profile enumerator, and separately implemented binomial oracle attack the construction, full finite counts, and highest-risk identity through distinct routes. Reconsider Lean/Isabelle only if a reusable asymptotic permutation-profile library appears or a reviewer identifies a proof obligation that these routes do not isolate.

## Milestone derivation: extension to every order

Status: proved, integrated, finite-oracle checked, and independently re-reviewed on 2026-08-30. This supersedes the square-only scope.

### Construction

For an even order `N=2E`, let

- `a=floor(sqrt(E))`, `b=floor(E/a)`, and `r=E-ab`;
- `R={ceil(jb/r): 1<=j<=r}` if `r>0`, and `R=empty` if `r=0`;
- `F=([a] x [b]) union ({a+1} x R)`.

Thus `|F|=E`, `0<=r<a`, and `a<=b<=a+2`. Put two coloured copies over every cell of `F` and order them by the same exact keys as the square construction:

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
