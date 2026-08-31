# Proof and validation record

## Scope

The active theorem concerns one explicit every-order permutation family and the exact profiles of complete two-sided Erdős–Szekeres rectangles. The predecessor remains frozen. This file records proof obligations and evidence; the manuscript is authoritative for statements and notation.

## 1. Construction and uniform layers

For each retained cell `(x,y)`, take the two colours `c=±1` and order by

- `K_X=(x,-cy,c)`;
- `K_Y=(y,cx,c)`.

An even order `N=2E` uses a near-square complete `a by b` core plus a partial row in columns `ceil(jb/r)`, `1<=j<=r`. Its prefix discrepancy is strictly below one. Odd order appends a northeast point.

For selected core points, coordinate defect is `(k-r_x)+(k-r_y)`. When all repeated coordinates lie on one axis and have multiplicity at most two, each required tie resolution has two colour choices and singleton colours are free. Defect-zero and defect-one layers are therefore exactly uniform.

## 2. Independent-jitter transfer and cubic simultaneous bounds

For a cell set `F`, put `E=|F|`, row degrees `r_x`, column degrees `c_y`,

- `R3=sum r_x^3`;
- `C3=sum c_y^3`;
- `M11=sum_(x,y in F) r_x c_y`.

The colour average agrees with independent random ordering inside every coordinate equality class unless the equality graph has a vertex of degree at least two or a same-cell pair. The responsible labelled tuples are bounded by

`I_k(F)=C(k,3)(R3+C3)E^(k-3)+k(k-1)(k-2)M11 E^(k-3)+C(k,2)E^(k-1)`.

For a complete `a by b` rectangle with aspect bound `rho>=1`, independent jitter is exactly uniform and gives

`delta <= 2^k A^(k-1) K_(k,rho)/k!`,

where `K_(k,rho)=C(k,3)(rho+rho^(-1))+C(k,2)(2k-3)`.

The partial row is split into the exact clean layer, one-boundary collision classes, and at least-two-boundary classes. The corrected one-collision event bound uses at most `b A^(k-2)` cell assignments per equality event and `rb<=A`; it does not carry a spurious `rho^(k-2)` factor. Exact normalization gives

- global coefficient `<16 k^3/(3k!)`;
- near-square coefficient `<14 k^3/(3k!)` when `N>=2k^2+1`.

The coarse normalized consequence is absolute density error `<7k^3/N`, hence balance for `k=o(N^(1/3))`. The artifact independently reconstructs the exact `C_rho(k)` ledger and pins the two published envelopes literally as `16k^3/(3k!)` and `14k^3/(3k!)` for every `2<=k<=100`, rather than only comparing two mutable helpers.

## 3. Factorial-preserving ledger

Define

`M_(a,b)(j)=2^j C(a+j-1,j) C(b+j-1,j)`.

In falling-factorial form, the defect-zero/one subtraction is

`2^j/(j!)^2 [(a)_j(b)_j + j(j-1)(a)_(j-1)(b)_j + j(j-1)(a)_j(b)_(j-1)]`.

The factors `j(j-1)` include both the `j-1` possible doubled blocks and the denominator conversion from `(j-1)!j!` to `(j!)^2`. Subtracting the defect-zero and defect-one contributions from the all-composition envelope gives `D_(a,b)(j)`. Summing layers with at least two boundary points gives `T_(a,b,s)(j)`. Comparing the actual partial row with the corresponding fraction of a complete new row yields the manuscript’s exact five-term inequality.

For bounded aspect and `r=O(sqrt(A))`, put `z=k(k-1)(1/a+1/b)` and `y_s=k^2 s/A`. Relative to `2^k A^k/(k!)^2`, the two envelope bounds are

- `exp(z)-1-z` for `D`;
- `exp(z/2)(exp(y_s)-1-y_s)` for `T`.

The second factor `exp(z/2)` is essential; the smaller bound without it has finite counterexamples. Taking `s=r,b`, all five normalized ledger terms are `O(k^4/A)`. Thus, uniformly for `k=o(N^(1/4))`,

`delta = O(k^4 N^(k-1)/(k!)^2)`

and relative profile error is `O(k^4/N)=o(1)`. The sharper one-point padding inequality uses both `delta_(k)` and `delta_(k-1)` and preserves this scale for odd orders.

## 4. Exact rectangular and leading profiles

Compositions encode consecutive equality blocks in the two coordinate orders. For fixed compositions and a colour word, strict order constraints determine whether the word is admissible. Summing admissible colour counts times `C(a,len alpha) C(b,len beta)` gives every rectangular profile entry exactly.

Defect zero and one cancel after centering. Defect two has five equality types: two same-axis edges, two mixed disjoint edges, and three possible shared-endpoint mixed configurations. The local statistics `T_x,T_y,H,V` yield the square leading vector `lambda_(k,tau)`.

For aspect `a/b -> theta`, the normalized coefficient is

`h_(k,tau)(theta)=theta^(-1)(T_x-mu_k)+1-k S/(k-1)+theta(T_y-mu_k)`,

with `mu_k=2(k-2)/3` and `S=sum H_i V_i`. Axis swap gives the reciprocal symmetry.

For `k=4`, pairwise comparison of the eight quadratic classes gives transition points `3-sqrt(5)` and `(3+sqrt(5))/4`. The minimum complete-rectangle coefficient is `(1+sqrt(5))/192`; the square value is `5/288`, corresponding to `5m^6/36+O(m^4)`.

## 5. Square extremizers

Writing `X,Y` for peak counts of the permutation and inverse and `S=sum H_iV_i`,

`g_k=(2k-1)/3-(X+Y)-kS/(k-1)`.

Support counts give `S<=k-1-(X+Y)`, hence `g_k>=-(k+1)/3`. Equality forces both paths to be valley shaped and their unique zero positions to coincide, so the identity is the unique minimizer.

The explicit six-block family `A_m`, with up to five terminal fixed points, has a positive value strictly exceeding `(k+1)/3` for all `k>=11`; six direct witnesses cover `5<=k<=10`. Therefore the positive maximum controls `Lambda_k` for every `k>=5`, and `Lambda_k=Theta(2^k k/(k!(k-2)!))`.

Independent audits:

- exhaustive direct local-statistic evaluation of all 409,112 permutations for `2<=k<=9`;
- complete lexicographic enumeration through `k=12`, including all maximizers;
- independent family verification through `m=500` and all six residue classes;
- no analytic claim beyond `k=12` depends on the optimizer table.

## 6. Critical perturbation transfer

Starting from `[a]x[b]`, add `H` and delete `Q`; assign signs `+1` and `-1`. The one-cell kernel `K_tau(z)` chooses `k-1` distinct core abscissae and ordinates around the rank of `z`; its mean is explicit. The signed centred sum `E_tau` is the entire first-order perturbation.

The exact difference from the first-order model is bounded by:

- one perturbed cell plus a colliding core selection;
- two or more perturbed points;
- for holes, clean subsets containing another deleted cell.

If `|H|+|Q|=O(sqrt(A))` and the core aspect is bounded, this error is `O_k(A^(k-1))`. Consequently `O_k(N^(k-1))` stability holds if and only if `max_tau |E_tau|=O_k(A^(k-1))`. This includes arbitrary exterior rows, interior holes, and two-dimensional perturbations. In the exterior-row case, summation by parts reduces the criterion to bounded aggregate column-prefix discrepancy. The `sqrt(A)` restriction is the natural uniform scale for the displayed first-order remainder; structured perturbations can remain balanced beyond it, and no optimality claim is made.

The theorem is fixed-`k`; no factorial or growing-`k` conclusion is derived from its Bell-number collision bound.

## 7. Nonnegative fixed-offset limits

For fixed `r>=0`, `epsilon in {0,1}`, and `N_m=2m^2+2r+epsilon`, the boundary columns satisfy `y_j/m -> j/r`. The exact clean-layer formula yields an explicit rank vector `B_(k,r,t)`; the final northeast point yields `P_(k,t)`. Thus each centred profile entry equals

`(lambda_(k,tau)+B_(k,r,tau(k))+epsilon P_(k,tau(k))) m^(2k-2)+O_(k,r)(m^(2k-3))`.

For `k=4`, `(r,epsilon)=(0,0),(0,1),(1,0)` give `5/288`, `1/48`, and `1/24` after normalization by `N^3`.

## 8. Consolidated selector, packet, and comparison results

For the mechanical selector `R={ceil(jb/r):1<=j<=r}`, summation by
parts gives the exact integrated discrepancy

`W(R)=sum_(z=1)^(b-1) |#(R cap [z])-rz/b|=(b-gcd(b,r))/2`.

This is the bridge from the retired midpoint-selector analysis to the
canonical mechanical selector: it preserves the fixed-offset locations
while supplying the same sharp `W(R)<=b/2` transport budget.

The packet theorem treats a fixed core `P` and disjoint optional packets
`Q_u`.  A one-packet occurrence count `g_tau(u)` is Lipschitz in a chosen
packet metric.  Coupling the signed packet masses gives a linear term
`K W_1`, while occurrences meeting at least two packets are bounded by
the second elementary masses `e_2(C)` and `alpha e_2(U)`.  Applied to a
strip of `h` complete rows over a signed `a by b` core, moving a packet
between columns crosses exactly `2a|y-y'|` core points, yielding the
explicit strip theorem in the manuscript.  The one-row mechanical
completion has `W(R)<=b/2` and `r(b-r)=O(A)` in the near-square regime.

The same bridge transfers the complementary controller envelope.  For a
complete `u by v` signed rectangle, coupling distinct colour controllers to
independent ideal tie coins gives endpoint coefficient
`(u/v+v/u)/3+(u-1)(v-1)/(2uv)`.  At both canonical endpoints this is at most
`7/6`.  The transport term costs one `(k)_2` because
`4a W(R)<=2a(b-1)<=2ab<=X`; the interaction term costs one more because
`4r(b-r)<=b^2<=X`.  The binomial chord costs one, and odd padding costs
`k`, so `7(k)_3/6+3(k)_2+k+1 <= 7k^3/6`.  Since the endpoint size is at
most `N+2sqrt(N)`, this proves the complementary all-order estimate recorded
in the manuscript.  It does not replace the jitter proof or the factorial
`21/43` estimate; the available finite bounds are minimized pointwise.

The alternating one-sheet comparison is independent of the main
two-sheet proof.  Defect-zero layers are exactly uniform.  For defect
one, alternating row/column orientation converts the pattern-dependent
part into alternating sums of degree-`k-2` polynomials.  Selections with
coordinate defect at least two contribute only
`O_k(p^(k-2)q^k+p^kq^(k-2)+p^(k-1)q^(k-1))`, hence fixed-`k`
`O_k(N^(k-1))` discrepancy at bounded aspect.

## 9. Explicit all-order envelope and obstructions

The factorial ledger can be made completely explicit.  Using weak
composition counts `B_u(j)=C(u+j-1,j)`, the complete-rectangle endpoint
ledger, one-row transport term, interaction term, and target chord sum to

`delta_(Pi_N,k) <= 21 k^4 N^(k-1) exp(3k^2/sqrt(N))/(k!)^2`

for even `N`; the exact one-point recurrence yields

`delta_(Pi_N,k) <= 43 k^4 N^(k-1) exp(4k^2/sqrt(N))/(k!)^2`

for every order.  A complementary weak-sequence encoding bounds each
pattern count by `B_(2b+O(1))(k) B_(a+1+O(1))(k)`.  Together, these show
normalized additive error `O_eta(N^(-1))` uniformly through
`k<=N-(3/sqrt(2)+eta)sqrt(N)`.

The square subsequence `N=2t^2` has an exact increasing-pattern count.
Poisson tilting gives relative ratio `exp(-c^3/6)` at
`k~cN^(1/3)`, proving construction-specific loss of relative balance.
For every permutation, support counting gives relative discrepancy at
least one when `k!>C(N,k)`; its transition is at `k=(e+o(1))sqrt(N)`.
The interval between the proved `o(N^(1/4))` relative range and the
`N^(1/3)` square obstruction remains open.

## 10. Exact computational evidence

The schema-4 artifact has 27 tests and five independent evidence routes:

1. direct subset enumeration from exact total orders, including zero-count bins;
2. an import-independent scaled-geometric oracle for orders 1–100;
3. exact clean-boundary formulas and class decompositions;
4. the composition/colour-word formula, independent of point-subset enumeration;
5. local/aspect/fixed-offset vectors, perturbation kernels, and composition envelopes.

The validator reconstructs every raw profile semantically from its pattern labels, not merely its mass/range. Independent literal release fixtures and canonical hashes pin every recorded profile and the complete square/aspect/fixed-offset/kernel/envelope vectors, so coordinated relabelling or sign mutation cannot survive a self-consistent serializer change. Selected labelled coefficients are also pinned independently of the serialized vectors: square-aspect identity `-5/288` and `4213` `1/72`, zero-offset identity `-5/36` and `4213` `1/9`, and the `k=2` exterior kernel values `±32`. It rejects false predicates, missing or relabelled bins, inconsistent discrepancy, mutated semantic vectors, malformed structures, and inflated check ranges. The test contract is exactly 27 unskipped tests.

Additional disposable independent evidence includes:

- 97 rectangular C++ enumeration cases over 4,667,323 subsets;
- 4,008 structural full-profile instances, 1,341 boundary configurations, 20,469,749 enumerated subsets, and 100,108 assertions;
- direct/interpolated fixed-offset checks for both parities;
- exact aspect-envelope and perturbation-kernel scripts.

The mandatory consolidation checker additionally pins 10,996 exact
controller-envelope inequalities, the mechanical earthmover identity for all
`2<=b<=500`, 256 pattern-specific packet-support interpolation inequalities,
97 adjacent-swap packet cases, 63 selector-transport cases, exact one-sheet
defect-one formulas, and the square increasing-pattern formula.
`reproduce.py` requires the exact checker key set and counts.

## 11. Reproduction contract

The authoritative command is:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B revision/reproduce.py --output-dir /absolute/empty/directory
```

The driver uses a byte-copy bootstrap, rejects symbolic-link sources, creates a read-only full-source snapshot, runs the schema-4 audit under an explicit subprocess-environment allowlist, records resolved tool paths and binary hashes, resolves both absolute and relative `.fls` inputs against the recorded TeX working directory, sets deterministic build variables, pins visible author names and exact PDF title/author/subject/keywords, detects source drift, directly compares every frozen filesystem blob/mode/path against `9e2527b1336b34498854e2ad5d70fe8e8624de0c` independently of Git index flags, and rejects skipped or expected-failure unit-test reports.

## 12. Claim boundaries

- The complete rectangular core and its qualitative square quasirandomness are prior work.
- Cooper’s Sós permutations are already explicit at every order with generic `O_k(N^(k-1) log N)` profile error.
- Novelty searches are dated and corpus-bounded; they cannot exclude unpublished or unindexed work.
- The exact paper corrects a printed coefficient under source-matched notation but does not infer authorial intent.
- The sharp extremal leading constant and optimal growing-length threshold remain open.
- Funding/acknowledgments, conflicts/contributions/AI disclosure if required,
  venue, license/archive, preprint, and submission authority remain unresolved
  external gates; confirmed author metadata is already pinned in source and PDF.