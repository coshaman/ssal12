# Fresh mathematical referee report: ssal12 rc2

## Artifact and scope

This is a fresh review of the candidate in
`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc2/`.
I read all of `main.tex`, all of `sharp_four.tex`, and the extracted text of all
30 pages of `main.pdf`; no earlier review was used.  The source and PDF were
not modified.

Verified hashes:

```text
e1acc91aafc8d5fca33eed5e136bf179e1c2d476964b218fa0b5b4a2069708be  main.tex
890813c83f8464a62c4093bfe6c44b26fa8c602e743a19f6d18edf96c1b71627  sharp_four.tex
754c47204264166538391bed520bbc806a0aa984ff01bbb59da0027a7e35e1c5  main.pdf
```

`pdfinfo` reports 30 pages, size 463041 bytes, unencrypted PDF 1.5.  A
clean two-pass LaTeX build succeeds in a disposable directory, and its
layout text agrees with the candidate extraction.  The requested PDF SHA256 is
therefore verified exactly.

## Executive verdict

I did **not** find a counterexample to the all-k theorem, the exact rectangle
formula, the fixed-aspect formulas, or the new `1/144` construction.  The
requested attempt to falsify the `1/144` theorem instead reproduces its
arithmetic and asymptotic mechanism:

* the irrational/rational dimension-search argument reaches the prescribed
  aspect and row density;
* midpoint mechanical rows have vanishing leading rank error at the selected
  irrational density;
* the finite insertion kernel has the stated Bernstein form;
* the integer design has nonnegative multiplicities, zero correction mass,
  the stated projected moment matrix, and neutral Simpson product rules;
* the complete 24-pattern ledger has maximum absolute value `2/288=1/144`;
* the seven-pattern contrast gives exactly `1/18`, and its coefficient
  l1-norm is 8, yielding `1/144`.

Thus the theorem is not falsified by the new construction.  The result is
credible under its explicitly restricted scope.  The global statement is only
an upper bound for `delta_4(N)`, and the optimality statement is only for the
fixed-aspect, bounded-prefix-row, bounded-number-of-insertions class; neither
should be advertised as global optimality.

I recommend revision for proof presentation and scope formalization, not a
change to the `1/144` constant.  The mathematical uncertainty is low for the
stated claims after the repairs below, but the converse and the large finite
certificate need to be made more self-contained.

## 1. Universal all-k collision argument

The central coupling is sound.

1. For a cell tuple `z`, the signed-point count `A_z` and independently
   jittered count `B_z` are correctly related by `k! P_F` and `J_F`.
2. When the union of equal-x/equal-y edges is a matching and no repeated cell
   occurs, each equality edge has two compatible colour pairs per prescribed
   resolution.  The edge constraints are disjoint, so `A_z=B_z` for every
   pattern.  The repeated-cell exclusion is necessary and is included.
3. The bad-tuple union bound has the right three terms:

   ```text
   binom(k,3)(R_3+C_3) E^(k-3)
   k(k-1)(k-2) M_11 E^(k-3)
   binom(k,2) E^(k-1).
   ```

   The last term uses `E^(k-1)`, not `E^(k-2)`, correctly: choose the repeated
   cell and the other `k-2` cells.
4. Centering two nonnegative vectors of coordinate sums at most `2^k` gives
   the stated `2^k I_k(F)` bound.  The complete rectangle has
   `R_3=A b^2`, `C_3=A a^2`, `M_11=A^2`, and independent jitter is exactly
   uniform, giving the displayed `K_{k,rho}`.

The boundary analysis is also valid.  Two or more partial points, one partial
point plus an old coordinate collision, and a partial point sharing a y-level
are all `O_k(E^(k-1))` after the stated union bounds.  The only larger boundary
class is the collision-free one-partial-point class; the rank-balance lemma
centres it correctly and produces a pattern term depending only on the final
rank `tau(k)`.  The mechanical-row prefix formula and its weighted variation
bound are correct, including endpoint ranks and `k=2`.

The odd-padding recurrence is correct.  For a northeast appended point,
patterns ending in `k` use the standardized `(k-1)`-prefix, and the other
patterns receive no new copy.  The coarse and sharp centred bounds follow with
`(k-1) binom(M,k-1)/k!` for the former case.

**Minor scope repair:** the text defines `Pi(F)` for arbitrary
`F subset Z^2`, whereas the geometric realization and several informal
colour-order descriptions are written for positive rectangular coordinates.
The proof is used only for the positive core/partial-row sets.  Either state
that restriction where the cancellation lemma is invoked, or explicitly note
why the final-coordinate tie rule makes the abstract statement valid for all
integer coordinates.

## 2. Finite and growing-k bounds

The normalization was checked directly.  With `m_k=1` for `k=2` and `2`
otherwise, the exact coefficient before coarse bounding is

```text
2 k! m_k / (k^3 ((k-1)!)^2)
+ 2 K_{k,rho}/k^3
+ beta_k (2 J_k/k^2 + 3(k-1)/k^2 + 1/k^2).
```

Replacing `beta_k` by one, using `rho+rho^{-1}-2 <= 8/k` when
`k <= 2ab`, and adding the clean term gives

```text
(14 k^3 - 22 k^2 + k + 16)/(3 k^3) < 14/3.
```

If `k>2ab`, deleting the empty core term leaves
`(2 k^2-3 k+4)/k^2 < 14/3`.  The odd recurrence cancels the reserved
`beta_k/(k-1)!` term as claimed.  The top case `N=k` is separately covered by
`delta_{Pi_k,k}=1-1/k!`.

The density estimate uses
`binom(N,k) >= (3/4)N^k/k!` under `N >= 2k^2+1`, so `56/9<7` gives the
stated absolute bound.  Multiplication by `k!` gives the relative assertion
under `k! k^3=o(N)`.  The growing-coefficient corollary has the correct
expansion: the shape error is `O(1/N)`, the normalized coefficient is
`14/3+O(1/k+1/N)`, and the falling-factorial correction is `O(k^2/N)`.

No finite-performance assertion was inferred from the asymptotic bounds; the
paper correctly separates the fixed-k, growing-k, and finite-size statements.

## 3. Exact profiles and aspect analysis

The composition/binomial-basis formula is correct.  A selected set has unique
consecutive equality-block compositions in final X and Y order; choosing the
coordinate levels and summing admissible colour words gives exactly

```text
sum_{alpha,beta} w_tau(alpha,beta)
  binom(a,ell(alpha)) binom(b,ell(beta)).
```

Defect zero and defect one are pattern-uniform after the full colour sum.  The
defect-two formula correctly separates two pairs, one triple, and one pair on
each axis.  The mixed term
`M=(k-1)^2-sum_i H_i V_i` includes the repeated-cell case; the sign check in
the active-endpoint argument is consistent.

The local formula

```text
g_k(tau) = T_x + T_y + (11-4k)/3 - k/(k-1) sum_i H_i V_i
```

and the rectangular profile `h_{k,tau}(theta)` reproduce the square
specialization.  The support argument proves the identity as the unique
negative minimizer, and the block witnesses give the positive-side bounds.
The square-aspect comparison for `k>=5` is logically valid: a positive square
maximizer has `P <= 2(k-2)/3`, so inversion and
`theta+theta^{-1}>=2` force at least one of the paired aspect values to be no
smaller than the square value.

For `k=4`, the eight quadratic classes and transition points check out.  The
minimum is at `theta=3-sqrt(5)` or its reciprocal and equals
`(1+sqrt(5))/192`; the square value is `5/288`.  The exact square polynomial
table, including the finite extremal switch at `m=4`, is consistent.

## 4. Attempted falsification of the new `1/144` theorem

### 4.1 Dimension search, rational and irrational aspects

For irrational `theta`, the finite initial orbit of `-theta j` is an epsilon-net
modulo one, and
`E/(B+j)=E/B-theta j+O(B^{-1})` for fixed `j`; this proves a candidate row
fraction near any target `lambda`.

For rational `theta=u/v`, the candidates `b_j=B+vj` with
`0<=j<=floor(2 sqrt(B))` lie in the stated search window eventually.  With
`F_j=E/(B+vj)+uj`, the expansion

```text
F_j = E/B + uv j^2/B + O(B^{-1/2})
```

is uniform in this range, `F_J-F_0` tends to `4uv`, and successive increments
are `O(B^{-1/2})`.  The sequence therefore approaches a point of
`Z+lambda`; the integer `uj` does not change the fractional part of
`E/b_j`.  Since `lambda` is interior to `(0,1)`, this gives `r/b -> lambda`
without endpoint wraparound.

For the actual choice `theta=1`, `lambda=3-sqrt(5)`, the target is irrational
and in `(0,1)`.  The search therefore supplies `a/b->1` and
`r/b->lambda` for every sufficiently large `E`, not merely a subsequence.

**Repair:** define `dist(x,Z+lambda)` explicitly as the circle distance (and
state the smallest-minimizer tie rule in the construction), and write the
one-line containment `2v sqrt(B) <= B^(2/3)` used in the rational case.
These are clarity repairs, not counterexamples.

### 4.2 Finite insertion kernel and midpoint row

The one-insertion count is correct.  If the inserted point occupies X position
`i` and Y value `tau(i)`, the three distinct-coordinate core choices are

```text
8 binom(h,i-1) binom(a-h,4-i)
  binom(ell,tau(i)-1) binom(b-ell,4-tau(i)).
```

After division by `N^3`, this is
`(1/36) B_{i-1}(u) B_{tau(i)-1}(v)`.  Copies involving a partial point,
coordinate collisions, or at least two insertions are lower order for fixed
insertion count.  The target change is exactly
`m N^3/144+O_m(N^2)`, yielding

```text
K_tau(u,v) = (1/36) sum_i B_{i-1}(u)B_{tau(i)-1}(v) - 1/144.
```

The midpoint quadrature lemma is sound.  The Weyl sum for
`(z/b, delta+rz/b mod 1)` is geometric; the only possible nonvanishing
subsequence would force `n lambda` to be integral, impossible for irrational
`lambda`.  The exceptional upper-fractional-part indices are
`O(gcd(r,b))=o(b)`.  Abel summation and the finite-difference limit then give

```text
q_{k,t}(R_delta) -> (delta-1/2)(1_{t=1}-1_{t=k})/(k-1)!.
```

In particular the midpoint row term tends to zero.

**Repair:** the equidistribution paragraph should explicitly cite Weyl's
criterion for this triangular sequence and state that the test function is
Riemann integrable.  The current proof contains the ingredients but compresses
this point too much for a central theorem.

### 4.3 Exact integer W design, projection, and neutral cubature

All finite arithmetic checks pass exactly over the rationals:

* `sum(W)=0`;
* the minimum of `W_ij+100103 s_i s_j` over the sixteen nonzero correction
  entries is `2` (at zero-based `(i,j)=(2,2)`); all other multiplicities are
  positive;
* `m_0=100103(108)^2=1,167,601,392` is even;
* the odd product rule contributes `81`, so
  `m_1=1,167,601,473` is odd;
* Simpson moments are `(108,54,36,27)=108/(d+1)` for `d=0,1,2,3`;
* the 5-point rule moments are `(9,9/2,3,9/4)=9/(d+1)`;
* with `A_{si}=B_s(i/36)` and `P=I-11^T/4`, exact multiplication gives

  ```text
  P A W A^T P = C/32,
  C = [[ 5, 4,-5,-4],
       [ 0,-1, 2,-1],
       [-3, 0, 3, 0],
       [-2,-3, 0, 5]].
  ```

The product rules have constant Bernstein moment matrices, so they are neutral
after centering.  The insertion correction is consequently
`(1/1152) sum_i C_{i,tau(i)}` as stated.

**Repair:** for self-contained verification, include the minimum-multiplicity
certificate and either the short rational multiplication or a machine-readable
exact certificate.  The present sentence “direct rational multiplication” is
true but leaves a large opaque integer claim to the reader.

### 4.4 Full 24-pattern ledger

I independently recomputed `h_{4,tau}(1)` and the `C` correction for all
24 permutations.  The resulting ledger is exactly:

```text
288 L_tau = -2: 1234,1243,1432,3214,3412,3421,4312,4321       (8)
             -1: 3142,4123                                   (2)
              0: 1324,3124,4132,4231                       (4)
              1: 2341,2413                                 (2)
              2: 1342,1423,2134,2143,2314,2431,3241,4213  (8)
```

The class counts total 24, and the limiting maximum is exactly
`2/288=1/144`.  No missing pattern, sign reversal, or normalization factor was
found.

### 4.5 Contrast and the scoped converse

For

```text
Ccal(z) = z_1342+z_1423+z_3241+z_4213
          -2 z_1243-z_3412-z_4321,
```

every position-value pair has equal positive and negative multiplicity.  Thus
it annihilates every kernel of the form `sum_i d_{i,tau(i)}`, including each
one-point insertion kernel.  It also annihilates any row term depending only
on `tau(4)`.  Exact summation gives

```text
Ccal(h_4(theta)) = 16/3       for every theta>0,
Ccal(L) = 1/18.
```

The absolute coefficient sum is 8, so every completion in the stated class
has normalized maximum discrepancy at least
`(1/18)/8=1/144` along the relevant subsequence.  Passing to a subsequence
with fixed bounded insertion count and convergent normalized ranks is valid.

The converse is not a global lower bound and should remain explicitly scoped.
It also needs a formal definition of “additional point” and “normalized
insertion rank”: the proof directly covers distinct nonintegral displayed
points and then sketches the rank-perturbation extension.  If arbitrary exact
coordinate ties, signed insertions, or insertions on the partial row are
allowed, state the model and add the corresponding lower-order estimate.  For
fixed bounded count these interactions should still be `o(N^3)`, but that
fact should be proved under the exact class definition rather than left
implicit.

## Independent finite checks

The following bounded computations were performed without materializing the
billion-point insertion list:

* direct permutation statistics for the square-extremum witnesses through
  `k=8`, including the unique identity minimizer and the stated `A_{m,q}`
  block statistics;
* direct composition-formula checks against enumerated signed rectangles for
  small `a,b,k`, and all six exact `k=4` polynomial classes for `m=2,3,4,5`;
* exact boundary composition sums for several midpoint rows, with the
  normalized values converging to the displayed `h/96+(1/3)q` formula;
* exact profile enumeration of the universal construction for all `2<=N<=14`
  and every `2<=k<=N` (91 cases), with no violation of the strict
  `14 k^3/(3 k!) N^(k-1)` bound;
* exact rational W/moment/projection, ledger, and contrast checks described
  above.

These checks support the proof but do not replace the requested formal repairs.

## Required repairs and final recommendation

1. **Define the scoped converse class precisely.** Specify the base geometry,
   allowed insertion coordinates/ties/colours, normalized ranks, and whether
   insertions may lie in the partial row. Prove the stated `o(N^3)` stability
   for that exact class.
2. **Make the finite certificate auditable.** Record the minimum multiplicity,
   the moment sums, the projection multiplication, and a compact exact ledger
   certificate (or supplementary exact script).
3. **Expand the dimension-search and quadrature justifications** at the two
   compressed steps noted above, and define the distance/tie-breaking
   notation.
4. **Clarify the domain of the abstract `Pi(F)` cancellation lemma** or
   restrict it to the positive-coordinate sets actually used.
5. Keep the scope warning prominent: `1/144` is an asymptotic coefficient for
   the separately constructed family and a lower bound only for the specified
   completion framework; the fixed insertion count is intentionally enormous
   and gives no finite-N performance claim.

Subject to these repairs, my verdict is **mathematically plausible / no found
fatal error**, with **high confidence in the `1/144` arithmetic and construction
under the stated scope** and **moderate confidence in the converse until its
class is formalized**.  I do not recommend rejecting the theorem as false; the
fresh falsification attempt did not succeed.
