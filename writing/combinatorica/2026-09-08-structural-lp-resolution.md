# Fixed-k additive-correction LP resolution

## Status and scope

This report resolves the fixed-square leading LP for `k=4,...,8` without
using floating feasibility as evidence.  The SciPy LP is used only to produce
candidate coordinates; every displayed certificate is reconstructed as a
`Fraction` and checked by exact arithmetic.  No manuscript, validation, or git
files were edited.

The local statistic is the one bound to the active manuscript at
`main.tex:1149--1154`:
\[
 g_k(\tau)=T_x(\tau)+T_y(\tau)+\frac{11-4k}{3}
 -\frac{k}{k-1}\sum_i H_iV_i.
\]
Put `C_k=2 k! (k-2)!`.  The centered additive LP is
\[
 q_k=\min_{D\in\mathbb R^{k\times k},\;\sum_{ij}D_{ij}=0}
 \max_{\tau\in\mathfrak S_k}
 \left|g_k(\tau)-\sum_{i=1}^kD_{i,\tau(i)}\right|.
\]
The corresponding square leading discrepancy coefficient is `q_k/C_k`.

## Exact certificates

The complete rational primal matrices and signed dual supports are in
`/home/jihoon/tmp/tasks/ssal-current-lp-resolution/exact_lp_certificates.json`.
The independently reproducible generator/checker is
`/home/jihoon/tmp/tasks/ssal-current-lp-resolution/exact_certificates.py`.

| `k` | exact `q_k` | `C_k` | exact `q_k/C_k` | dual `lambda` | nonzero dual weights |
|---:|---:|---:|---:|---:|---:|
| 4 | `2/3` | 96 | `1/144` | 0 | 4 |
| 5 | `5/4` | 1440 | `1/1152` | 0 | 4 |
| 6 | 2 | 34560 | `1/17280` | `1/10` | 10 |
| 7 | `62/21` | 1209600 | `31/12700800` | `1/7` | 14 |
| 8 | `109/28` | 58060800 | `109/1625702400` | `1/8` | 28 |

For every `k`, the exact checks in the JSON are all true:

- `sum(D)=0`;
- every residual lies in `[-q_k,q_k]`, with `max |residual|=q_k`;
- the signed dual vector `c` has `sum |c_tau|=1`;
- for every position/value pair `(i,j)`,
  `sum_{tau: tau(i)=j} c_tau=lambda` exactly;
- `sum_tau c_tau g_k(tau)=q_k` exactly.

The dual identity gives the proof of optimality, not just a numerical
cross-check.  For any feasible `D`, write
`r_tau=g_k(tau)-sum_i D[i,tau(i)]`.  The marginal equations imply
\[
 \sum_\tau c_\tau\sum_iD_{i,\tau(i)}
 =\lambda\sum_{ij}D_{ij}=0.
\]
Therefore
\[
 q_k=\sum_\tau c_\tau g_k(\tau)
 =\sum_\tau c_\tau r_\tau
 \le \sum_\tau|c_\tau|\,\|r\|_\infty
 \le \|r\|_\infty.
\]
The listed primal matrix reaches `q_k`, so these are exact primal/dual
optimality certificates.  In particular the earlier `k=4` value `1/144` is
certified, and the four later claims are certified in the same LP.

## Realization by positive unit insertions

### Insertion kernel and the row term

For fixed `k`, let
\[
 B_s(u)=\binom{k-1}{s}u^s(1-u)^{k-1-s},\qquad
 B(u)=(B_0(u),\ldots,B_{k-1}(u))^T,
\]
and `P=I-11^T/k`.  A unit point inserted at normalized ranks `(u,v)` has
leading centered contribution
\[
 K_{k,\tau}(u,v)=
 \frac{1}{((k-1)!)^2}\sum_{i=1}^k
 B_{i-1}(u)B_{\tau(i)-1}(v)
 -\frac{1}{k!(k-1)!}.
\]
This follows directly by counting the `2^{k-1}` color choices and the
`k-1` core points on each side; the target change from adding one point is
`N^{k-1}/(k!(k-1)!)+O_k(N^{k-2})`.  For a unit list with moment matrix
\[
 Q=\sum_j B(u_j)B(v_j)^T,
\]
the elementary double-centering identity is
\[
 \sum_i(PQP)_{i,\tau(i)}
 =\sum_iQ_{i,\tau(i)}-\frac{\sum_{ij}Q_{ij}}{k}.
\]
Thus the total insertion correction is exactly
`sum_i(PQP)[i,tau(i)]/((k-1)!)^2` at leading order.

The active manuscript's row completion contributes
\[
 R_\tau=\frac{2}{(k-1)!}q_{k,\tau(k)}(b,R)+o(1)
\]
(Proposition `boundary-leading`).  Using the manuscript's midpoint selector
`R_{1/2}` and an irrational limiting density makes every `q_{k,t}` tend to
zero (Lemma `midpoint-quadrature`), so this term is `o(1)`.  More generally,
if a bounded-prefix row has a limiting row vector, it is an additive correction
depending only on `tau(k)` and can be included in the target below.  A limit is
not actually needed for the active ceiling selector: the Abel estimate in the
same proposition gives `|q_{k,t}(b,R)| <= C_k` uniformly, so its bounded,
possibly `N`-dependent row vector can be absorbed separately at every `N`.

For a certified primal matrix `D`, define
\[
 T_D=-\frac{(k-1)!^2}{C_k}PDP
     =-\frac{k-1}{2k}PDP.
\]
Because `sum(D)=0`, assignment sums of `PDP` and `D` agree.  Therefore a
positive insertion design with `PQP=T_D` changes the square leading vector to
\[
 \frac{1}{C_k}\left(g_k(\tau)-\sum_iD_{i,\tau(i)}\right),
\]
which has exact certified norm `q_k/C_k`.  If a nonzero row limit is retained,
replace `T_D` by `T_D-((k-1)!)^2 PEP`, where `E` is the matrix whose last row is
that row correction; the same realization argument handles this target.

### Equal-weight neutral block and implicit-function argument

The needed positive realization exists with unit weights and integer
multiplicities.  Here is the finite argument.

1. The uniform integral satisfies
   `int_0^1 B(u) du = 1/k * 1`.  Take an interior positive Gauss rule with
   `k` distinct nodes `x_r` and positive weights `w_r`; it is exact through
   degree `2k-1`, in particular for degrees `0,...,k-1`. For every sufficiently large integer
   `L`, choose positive integers `n_r` with `sum n_r=L` and
   `n_r/L=w_r+O(1/L)`.  Vary the `k` nodes.  The derivative columns are
   `(n_r/L)B'(x_r)`.  Since the derivatives of the degree `k-1` Bernstein
   basis span the `(k-1)`-dimensional zero-sum hyperplane, the projected
   Jacobian has rank `k-1`.  The implicit-function theorem corrects the
   `O(1/L)` weight-rounding error and gives, for every sufficiently large `L`,
   an equal-weight multiset `U_L` with
   `sum_{u in U_L}B(u)=L/k*1` exactly.  This is an integer-multiplicity,
   unit-weight neutral one-dimensional Bernstein block; the same holds with
   either parity for all sufficiently large `L`.

2. Take two such blocks `U` and `V` and their Cartesian product.  Its unit
   insertion count is `m=|U||V|` and
   \[
   Q_0=\left(\sum_{u\in U}B(u)\right)
       \left(\sum_{v\in V}B(v)\right)^T
      =\frac{m}{k^2}11^T,
   \]
   so `P Q_0 P=0` exactly.  At this product block, vary one point in each
   `(U,V)` support class.  The projected `u`-derivative directions are
   `B'(x_r) tensor P B(y_s)`.  The first factors span the zero-sum hyperplane
   and the second factors span it as well (the Bernstein evaluation matrix at
   distinct nodes is nonsingular).  Hence these directions span
   `H tensor H`, `H={z:sum z=0}`, of dimension `(k-1)^2`, exactly the space of
   possible `PQP` targets.  The implicit-function theorem therefore realizes
   every sufficiently small target `T` by moving points of the same positive
   unit block.

3. For an arbitrary fixed target `T_D` (including the row correction), first
   realize `T_D/L` in one neutral product block for a sufficiently large fixed
   integer `L`, then repeat that entire unit block `L` times.  Moment matrices
   add, so the resulting bounded finite list has `PQP=T_D` exactly.  The same
   argument works for a bounded sequence `T_{D,N}`: choose `L` once for the
   compact target set, realize `T_{D,N}/L` separately at each `N`, and repeat.
   The implicit-function solutions remain in one compact interior neighborhood,
   so the binomial insertion counts are uniform there.  If a distinct-slot
   convention is required, split repeated normalized locations using uniformly
   vanishing coordinate perturbations; their displacement is `o(1)` and does not
   change the leading matrix.  Thus the construction is by admissible finite
   point insertions, all weights one, with multiplicities integers and a count
   depending on `k` and the bounded target set but not on `N`.

For odd/even size bookkeeping, choose the neutral blocks at the required
parity or append an odd-cardinality neutral product block.  Since its centered
moment is zero, this changes neither the LP correction nor the row term.  The
midpoint row choice simultaneously removes the active row-completion lead.

### Disposition and boundary of the result

**Finding:** there is no positivity or integer-multiplicity obstruction at the
leading fixed-`k` level.  The exact optimum matrices certified above are
realizable, in the leading insertion kernel, by bounded positive finite lists;
the active row-completion term is zeroed by the midpoint selector or absorbed
as another additive row target.  With the uniform bounded-`q_{k,t}` estimate,
the same construction gives a qualified existence route for every sufficiently
large `N` using the active near-square mechanical row, separately for each
fixed `k`; the insertion locations may depend on `N`.

This is a general leading-order realization lemma, not an exact finite-`N`
identity for raw pattern counts and not a new explicit all-size discrepancy
theorem for `main.tex`.  The `q_k` claims are only for the square aspect; no
assertion is made that the additive-corrected aspect problem has also been
optimized.  The qualified all-size route still needs a paper-ready statement
of the uniform general-`k` finite-padding estimate and its slot bookkeeping;
that is a presentation/extension gap, not a positivity obstruction.  It does
not claim the resulting insertion counts are as small as the manuscript's
explicit `24/29` four-point design.  The manuscript remains unchanged; this
report and the task-directory artifacts are the only outputs.

## Artifact identities at handoff

Parent reconciliation: the rational certificates were independently checked without a solver against the current `validation/profiles.py` over all 46,224 patterns. Durable copies now live in `structural-evidence-2026-09-08/`. The more explicit all-size candidate and independent assessment are in `2026-09-08-generalized-insertion-candidate.md` and `2026-09-08-generalized-insertion-review.md`; neither has been integrated into the manuscript. The Gauss exactness wording and the unnecessary slot-displacement rate above were corrected by the parent after worker completion.

- exact checker: `d35d1674ee0c0c69151fe0da05f2e0560de374099aa73e2dc384e9cd016af939`
- exact certificate JSON: `83a7b81bff00843b88d3846bf442578487648a2322d0550ea5eff31d4de256a2`
- active source hashes unchanged: `main.pdf`
  `25a3f53638774edd6aa4f1df7362162bb567ade4a7b575f3f6d237606f90e197`,
  `main.tex`
  `43bb2ca400c07cf09a04288091903eaf8ae27901170ea9c72d7c2f5791706111`,
  `sharp_four.tex`
  `b26abdd91cc9b1397de5755d6a2321771d36ea92dbb35831bdc88862b02a2892`.
- this report's final SHA-256 is supplied in the parent handoff after this
  final edit.
