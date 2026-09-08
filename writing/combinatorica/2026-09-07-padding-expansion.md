# Fixed bounded padding for the four-point construction

**Date:** 2026-09-07  
**Scope:** bounded unpaired rightmost padding only; no manuscript files were edited.  
**Audited sources:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/main.tex` and `sharp_four.tex`, read in full.

## Result

The bounded-padding family has an exact optimum
\[
  C_{\mathrm{pad}}=\frac1{96}=0.010416666666666\ldots .
\]
It is attained at the rational aspect
\[
  \theta_0=\frac32
\]
by four unpaired rightmost points on even orders and three on odd orders.  A
single rational row shift works in both parities.  Consequently a new all-size
family should satisfy
\[
 \limsup_{N\to\infty}\frac{\delta_{\Sigma_N,4}}{N^3}=\frac1{96},
 \qquad
 \limsup_{N\to\infty}\frac{\delta_4(N)}{N^3}\leq\frac1{96}.
\]
The leading vectors have entries equal to `+/-1/96`, so the first equality is
also forced for the proposed explicit family, not merely an upper bound.

This is strictly below both existing constants:
\[
 C_* = \frac{1+\sqrt5}{192}=0.0168545207161\ldots,
 \qquad
 D_* = \frac{5+12\sqrt5}{2304}=0.0138163262717\ldots,
\]
with
\[
 C_*-\frac1{96}=\frac{\sqrt5-1}{192}>0,
 \qquad
 D_*-\frac1{96}=\frac{12\sqrt5-19}{2304}>0.
\]

The key point is that the optimum is not a numerical accident: a two-pattern
same-terminal-rank range bound gives `1/96` for every aspect and for every
fixed number of rightmost padding points.  The exact three- and four-point
parameters below attain that lower bound.

## Leading formula being optimized

The local formula in `main.tex` is
\[
 h_{4,\tau}(\theta)
 =\theta^{-1}\bigl(T_x(\tau)-4/3\bigr)
  +1-\frac43 S(\tau)
  +\theta\bigl(T_y(\tau)-4/3\bigr),
\]
and the complete-core leading profile is
\[
  \frac{h_{4,\tau}(\theta)}{96}.
\]
For a shifted row `R_delta`, `sharp_four.tex` gives the leading row term
\[
  \rho_t(\delta)=
  \frac{2\delta-1}{36}{\bf1}_{t=1}
  +\frac{1-2\delta}{36}{\bf1}_{t=4},
  \qquad t=\tau(4).
\]

Use the standard Bernstein polynomial
\[
 B_{3,s}(v)=\binom3s v^s(1-v)^{3-s}.
\]
If `m` fixed unpaired points are last in the `X` order and their normalized
`Y` ranks tend to distinct `v_1,...,v_m`, then the point with rank `v_j`
contributes, for `t=1,...,4`,
\[
 \pi_t(v_j)=\frac{B_{3,t-1}(v_j)}{36}-\frac1{144}.
\]
Thus the proposed leading vector is
\[
 L_\tau(\theta,\delta;v_1,\ldots,v_m)
 =\frac{h_{4,\tau}(\theta)}{96}
  +\rho_{\tau(4)}(\delta)
  +\sum_{j=1}^m \pi_{\tau(4)}(v_j).
 \tag{P}
\]
The `-1/144` per point is the leading change in the uniform target when the
old size `N_0=N-m` is replaced by `N`.

### Why multi-padding terms are lower order

Let the complete part of the signed core be `[a] x [b]`, with `a,b` both of
order `b`, so `N_0` is of order `b^2`.  For a new point `p_j`, let
`ell_j=floor(v_j b)` up to the fixed fractional offset used below.  Copies
using `p_j` and three complete-core points with distinct old coordinates are
exactly, at leading order,
\[
 P_{\tau,j}
 =2^3\binom a3\binom{\ell_j}{t-1}
               \binom{b-\ell_j}{4-t}+O(b^5).
 \tag{1}
\]
The `O(b^5)` term includes a partial-row old point or an old coordinate
collision.  Since `N_0^3` is of order `b^6`, these errors are negligible.
Copies using two or more of the `m` new points use at most two old points and
are `O_m(b^4)=o(N_0^3)`.  Dividing (1) by `N^3` gives
\[
 \frac{P_{\tau,j}}{N^3}
 \longrightarrow
 \frac{v_j^{t-1}(1-v_j)^{4-t}}
      {6(t-1)!(4-t)!}
 =\frac{B_{3,t-1}(v_j)}{36}.
\]
Also
\[
 \frac1{24}\left(\binom N4-\binom{N_0}4\right)
 =\frac{m}{144}N^3+o(N^3),
\]
which proves (P), uniformly over the finite set of 24 patterns.

## Clean optimality: a same-terminal-rank range lower bound

Every term added by a shifted row or a rightmost padding point depends on a
pattern only through `t=tau(4)`.  Therefore it shifts two patterns with the
same `t` by exactly the same amount; their difference is unchanged.

For `1243` and `4213`, both of which have `t=3`, the eight-class formula in
`main.tex` gives
\[
 3h_{4,1243}(\theta)=-(\theta^{-1}+1+\theta),
 \qquad
 3h_{4,4213}(\theta)=2\theta^{-1}+3-\theta.
\]
Hence
\[
 L_{4213}-L_{1243}
 =\frac{\theta^{-1}+4/3}{96}.
\]
If `theta <= 3/2`, two real numbers with this difference force
\[
 \max_\tau|L_\tau|
 \geq \frac{\theta^{-1}+4/3}{192}
 \geq \frac1{96}.                                    \tag{2}
\]

For `3241` and `4321`, both with `t=1`,
\[
 3h_{4,3241}(\theta)=-\theta^{-1}+3+2\theta,
 \qquad
 3h_{4,4321}(\theta)=(1-2\theta)(2\theta^{-1}-1),
\]
so
\[
 L_{3241}-L_{4321}=\frac{8-3/\theta}{288}.
\]
If `theta >= 3/2`, this gives
\[
 \max_\tau|L_\tau|
 \geq \frac{8-3/\theta}{576}
 \geq \frac1{96}.                                    \tag{3}
\]
Equations (2)--(3) prove a `1/96` lower bound for this entire fixed-bounded-
rightmost-padding family, for any `m`, any row shift, and any padding
coordinates.  It also explains why the optimum occurs at `theta=3/2`.

## Exact four-point even construction

The clean even-parity choice uses `m=4`.  Let `v_1,...,v_4` be the four
roots of
\[
 Q(z)=z^4-2z^3+\frac{97}{72}z^2-\frac{151}{432}z+\frac{27}{1000}=0.
                                                               \tag{4}
\]
Equivalently,
\[
 54000Q(z)=54000z^4-108000z^3+72750z^2-18875z+1458.
\]
The roots are distinct and lie in the certified disjoint intervals
\[
\begin{aligned}
 &(0.1324,0.1325),\quad (0.3865,0.3867),\\
 &(0.5956,0.5958),\quad (0.8852,0.8853).
\end{aligned}
\]
The endpoint signs of `54000Q` change across each interval; four sign changes
therefore certify all four real roots and their location.  Numerically they are
\[
 0.1324359849\ldots,
 \quad0.3865905549\ldots,
 \quad0.5957061833\ldots,
 \quad0.8852672769\ldots.
\]

At the equality value `18/1728`, the `t=3` range forces `x_2=1`, while the
`t=1` and `t=4` ranges force `x_0+x_3=-4`; using
`S_0+S_1+S_2+S_3=m` gives the target conditions
\[
 S_1=\frac m4+\frac1{16},\qquad S_2=\frac m4+\frac1{48}.
\]
For `m=4` these are `17/16` and `49/48`.  We choose the convenient rational
power sums `p_1=2`, `p_2=47/36`, `p_3=139/144` and then choose a rational
fourth elementary symmetric function `e_4=27/1000` that makes all four roots
lie in `(0,1)`.  Newton identities for the quartic give
\[
 p_1=\sum_jv_j=2,\qquad p_2=\sum_jv_j^2=\frac{47}{36},
 \qquad p_3=\sum_jv_j^3=\frac{139}{144}.
\]
Consequently, with `S_s=sum_j B_{3,s}(v_j)`,
\[
 S_0=4-3p_1+3p_2-p_3,\quad
 S_1=3(p_1-2p_2+p_3),\quad
 S_2=3(p_2-p_3),\quad S_3=p_3.
\]
Thus
\[
 (S_0,S_1,S_2,S_3)
 =\left(\frac{137}{144},\frac{17}{16},\frac{49}{48},\frac{139}{144}\right). 
                                                               \tag{5}
\]
Use in both parities the rational row shift
\[
 \delta=\frac{109}{288}.                                  \tag{6}
\]
For `m=4`, set `x_s=48S_s-48`; (5)--(6) give
\[
 (x_0,x_1,x_2,x_3)=\left(-\frac73,3,1,-\frac53\right),
 \qquad d=48(2\delta-1)=-\frac{35}{3}.                    \tag{7}
\]
The same shifted row and the same terminal-rank shifts will be used for the
three-point odd construction below.

For comparison, `m=2` also attains `1/96`, but its simplest exact coordinates
are roots of a cubic-derived quadratic and its balancing row shift is an
additional algebraic number.  The four-point choice above is preferable for
integration: both parities use the single rational `delta=109/288`.

Let `w_1,w_2,w_3` be the three roots of
\[
 432z^3-648z^2+276z-31=0.                            \tag{9}
\]
They are distinct and lie in the disjoint certified intervals
\[
 (0.177,0.178),\qquad (0.479,0.480),\qquad (0.843,0.844).
\]
Numerically they are
\[
 0.17761702\ldots,\\quad 0.47908432\ldots,
 \quad 0.84329866\ldots.
\]
The elementary symmetric functions of the roots are
\[
 e_1=\frac32,\qquad e_2=\frac{23}{36},\qquad e_3=\frac{31}{432}.
\]
Newton identities give power sums
\[
 p_1=\frac32,\qquad p_2=\frac{35}{36},\qquad p_3=\frac{103}{144}.
\]
Therefore, with `S_s=sum_j B_{3,s}(w_j)`,
\[
 (S_0,S_1,S_2,S_3)
 =\left(\frac{101}{144},\frac{13}{16},\frac{37}{48},\frac{103}{144}\right). \\tag{10}
\]
For odd orders use the same rational row shift
\[
 \delta_3=\frac{109}{288}.                          \tag{11}
\]
For `m=3`, set `x_s=48S_s-36` and `d=48(2\delta_3-1)`.  Equations (10)--(11)
give the entirely rational identities
\[
 (x_0,x_1,x_2,x_3)=\left(-\frac73,3,1,-\frac53\right),
 \qquad d=-\frac{35}{3}.                            \tag{12}
\]

## The finite 24-pattern check

At `theta=3/2`, let
\[
 u_\tau=1728\,h_{4,\tau}(3/2)/96.
\]
Direct evaluation of the local formula gives the following complete table;
there are exactly six patterns in each terminal-rank column.

\[
\begin{array}{c|l|c}
 t & \tau:u_\tau & \text{range}\\ \hline
1 &2341:8,\ 2431:5,\ 3241:32,\ 3421:8,\ 4231:5,\ 4321:-4
  &[-4,32]\\
2 &1342:5,\ 1432:-19,\ 3142:5,\ 3412:5,\ 4132:5,\ 4312:-7
  &[-19,5]\\
3 &1243:-19,\ 1423:5,\ 2143:5,\ 2413:5,\ 4123:-7,\ 4213:17
  &[-19,17]\\
4 &1234:-28,\ 1324:-19,\ 2134:-4,\ 2314:8,\ 3124:-7,\ 3214:-4
  &[-28,8]
\end{array}
\]

For either exact construction, write `x_t` for the padding shift in units of
`1/1728`, and add `d` at `t=1` and `-d` at `t=4`.  The identities (7) or
(12) give
\[
\begin{array}{c|c|c}
 t & \text{core range} & \text{final range in units }1/1728\\ \hline
1&[-4,32]&[-18,18]\\
2&[-19,5]&[-16,8]\\
3&[-19,17]&[-18,18]\\
4&[-28,8]&[-18,18]
\end{array}
\]
Thus every one of the 24 entries has absolute value at most
`18/1728=1/96`.  Several entries attain both signs, so the limiting maximum
for the explicit family is exactly `1/96`.

## All-size implementation without the rational-rotation gap

The old dimension-search lemma ties `a/b` and `r/b` to the same irrational
`kappa`; simply replacing that target by the rational optimum `3/2` would
break the row equidistribution proof.  A slightly more general search fixes
this: the aspect and row-density targets are independent.

### Generalized dimension search

Fix any `theta>0` and any `lambda in (0,1)`.  For a core cell count `E`, put
\[
 B=\left\lfloor\sqrt{E/\theta}\right\rfloor,
 \qquad a(b)=\left\lfloor\frac Eb\right\rfloor,
 \qquad r(b)=E-ba(b).
\]
Search `b` in `B<=b<=B+ceil(B^(2/3))`, but use the following subsearch.

If `theta` is irrational, for each fixed `epsilon>0` choose `M` so that
`{ -theta*j:0<=j<=M }` is an `epsilon`-net modulo one.  For fixed `j<=M`,
\[
 \frac E{B+j}=\frac EB-\theta j+O_{\theta}(M^2/B),
\]
and `E/B^2=theta+O_theta(1/B)`.  Translation by `E/B` preserves the
`epsilon`-net property, so for large `B` one of these fixed `j` has
`dist(E/(B+j),Z+lambda)<=2epsilon`.  Since `epsilon` is arbitrary, the
selected remainder ratio tends to `lambda`; also `b/B->1` gives `a/b->theta`.

If `theta=u/v` is rational in lowest terms, restrict to
\[
 b_j=B+vj,\qquad 0\leq j\leq C\sqrt B,
\]
where `C` is any fixed constant with `uv C^2>2`.  Set
\[
 F(j)=\frac E{B+vj}+uj.
\]
The added term `uj` is integral, so `F(j)` and `E/b_j` have the same
fractional part.  Taylor expansion, uniformly for `j=O(sqrt B)`, gives
\[
 F(j)-F(0)
 =\left(u-v\frac E{B^2}\right)j
  +\frac{v^2E}{B^3}j^2+O_{\theta,u,v}(j^3/B^2).
\]
Since `E/B^2=theta+O(1/B)=u/v+O(1/B)`, the linear coefficient is `O(1/B)`
and the quadratic coefficient is `uv/B+O(1/B^2)`.  Thus the endpoint span
is `uv C^2+o(1)>2`, while every increment is `O(B^{-1/2})`.  After at most
finitely many initial indices the increments are positive (the same expansion
for first differences shows the quadratic term dominates the `O(1/B)` linear
term); consequently the discrete path crosses some integer plus `lambda`
with error `O(B^{-1/2})`.  This proves
\[
 \frac{a(b)}b\longrightarrow\theta,
 \qquad \frac{r(b)}b\longrightarrow\lambda.          \tag{13}
\]
The rational subsearch lies inside the public `B^(2/3)` window for large `B`.
This proof works for every fixed positive `theta`, not only `3/2`.

For the present construction take
\[
 \theta_0=\frac32=\frac uv,\qquad u=3,\ v=2,
 \qquad \lambda=\kappa=3-\sqrt5.
\]
The row-density limit remains irrational, so the existing equidistribution
proof for `R_delta(b,r)` in `sharp_four.tex` applies unchanged and gives the
row term in (P).  Use the common rational shift `delta=109/288` in both
parities.

For even `N`, take `m=4` and core size `N_0=N-4=2E`.  For odd `N`, take
`m=3` and core size `N_0=N-3=2E`.  Build the same signed core over
\[
 ([a]\times[b])\cup(\{a+1\}\times R_\delta(b,r)).
\]
Add the `m` points, all with sheet/color coordinate `c=0`, at
\[
 p_j=\left(a+1+j,\;\lfloor z_jb\rfloor+\frac{j}{m+1},\;0\right),
 \qquad 1\leq j\leq m,                              \tag{15}
\]
where `z_j` denotes the quartic-root list for `m=4` and the cubic-root list for
`m=3`.
The `x` coordinates in (15) are new and strictly to the right of the core.
The fractional parts `j/(m+1)` are distinct and nonzero, so the new `y`
coordinates are distinct and nonintegral; this avoids coordinate ties without
having to rely on an algebraic irrationality argument.  Their normalized
`Y` ranks tend to `z_j`.  Use the same key orders
`K_X=(x,-cy,c)` and `K_Y=(y,cx,c)` as in `sharp_four.tex`.

For finitely many small `N`, or an exceptional `r=0`, use the existing
fallback family.  Formula (13) shows that this affects only finitely many
sizes and does not change the limsup.

## Numerical exploration and what it did (and did not) establish

`optimize_padding.py` enumerates all 24 patterns and uses SciPy differential
evolution followed by Nelder--Mead.  The run took 33.4 seconds in the active
Python environment, below the three-minute budget.  The useful minima were:

\[
\begin{array}{c|c|c|c|l}
 m&\text{best max}&\theta&\delta&\text{one numerical padding set}\\ \hline
1&0.0109621429024&1.7795645257&0.3309427095&0.3845648328\\
2&0.0104166666667&1.5000000000&0.3103279161&0.1772956852,\ 0.6864157025\\
3&0.0104166666667&1.5000000000&0.2342117&0.0815468,\ 0.4259015,\ 0.7040307\\
4&0.0104166666667&1.5000000000&0.5258059&0.2197082,\ 0.5145023,\ 0.5935124,\ 0.9669445
\end{array}
\]
The numerical optimizer confirms that `m=2,3,4` can reach the same lower
bound, while `m=1` cannot.  The exact integration choice is `m=4` even and
`m=3` odd because it uses the common rational shift `109/288`; the quartic
(4) and cubic (9) are preferable to the algebraic balancing shift in the
optional `m=2` construction.

One point alone improves the old odd constant but cannot attain the universal
`1/96` lower bound at `theta=3/2`: equality there would require simultaneously
`B_{3,1}(v)=5/16` and `B_{3,2}(v)=13/48`, which is inconsistent.  It is not
needed, because three points give the exact clean odd construction.

## Proposed TeX replacement block

The following is a compact replacement for the current odd-padding ledger and
its 16-entry table.  It is intentionally not applied to the manuscript here.
The finite table above is the complete 24-pattern audit; the manuscript can
keep only the four terminal-rank ranges and the two low-degree root definitions.

```tex
Put $\theta_0=3/2$ and $\lambda=3-\sqrt5$.  For even $N$ use
$N_0=N-4$ signed core points and for odd $N$ use $N_0=N-3$ signed core
points.  Choose $a,b,r$ by the generalized search in (13), and use the
common selector shift $\delta=109/288$.

For the even padding let $v_1,\ldots,v_4$ be the roots of
$z^4-2z^3+97z^2/72-151z/432+27/1000=0$.
For the odd padding let $w_1,w_2,w_3$ be the roots of
$432z^3-648z^2+276z-31=0$.
Let $z_j=v_j$ in the even case and $z_j=w_j$ in the odd case.  Add the
rightmost points $p_j=(a+1+j,\lfloor z_jb\rfloor+j/(m+1),0)$.

At $\theta_0$, write $u_\tau=1728h_{4,\tau}(\theta_0)/96$.  Grouping all
24 patterns by $t=\tau(4)$ gives the four core ranges
$[-4,32],[-19,5],[-19,17],[-28,8]$.  The exact Bernstein sums give
$(x_0,x_1,x_2,x_3)=(-7/3,3,1,-5/3)$ and
$48(2\delta-1)=-35/3$ for both $m=4$ and $m=3$.  Hence the final four ranges, in units of
$1/1728$, are $[-18,18],[-16,8],[-18,18],[-18,18]$.
Therefore every pattern is bounded by $18/1728=1/96$.
Conversely, the pairs $(1243,4213)$ for $\theta\le3/2$ and
$(3241,4321)$ for $\theta\ge3/2$ give the same-terminal-rank range lower
bound $1/96$.  Thus $1/96$ is optimal for this bounded-padding family.
```

## Reproducibility files

All disposable support files are under
`/home/jihoon/tmp/tasks/ssal12-padding-expansion/`:

- `audit_padding_exact.py`: standard-library exact 24-pattern table, rational
  `m=3` and quartic-root `m=4` proof, plus a high-precision check of the
  optional algebraic `m=2` choice.
- `optimize_padding.py`: exhaustive 24-pattern continuous search for `m=1,2,3,4`.
- `optimization-results.txt`: output of a 33.4-second run.
- `exact-audit-results.txt` and `dimension-search-results.txt`: recorded outputs
  of the two fast standard-library audits.
- `audit_dimension_search.py`: sample audit of the generalized independent-target
  search for rational `theta=3/2` and irrational row limit `lambda=kappa`,
  using the `B^(2/3)` public window.

Commands:

```text
python3 /home/jihoon/tmp/tasks/ssal12-padding-expansion/audit_padding_exact.py
python3 /home/jihoon/tmp/tasks/ssal12-padding-expansion/optimize_padding.py
python3 /home/jihoon/tmp/tasks/ssal12-padding-expansion/audit_dimension_search.py
```

The exact audit finishes in about 0.13 seconds; the dimension-search sample
finishes in under 0.1 seconds; the continuous optimization run is under one
minute in the recorded environment.

## Remaining integration risks

1. The original dimension-search proof uses one irrational rotation for both
   `a/b` and `r/b`; a rational optimum cannot be obtained by merely changing
   its target.  The generalized independent-target search in (13) is the
   required replacement.  Its rational branch uses `b=B+vj` and a
   `sqrt(B)` curvature window, while its irrational branch uses a fixed
   epsilon-net prefix.
2. The all-size theorem remains a limsup statement.  The leading bound is
   exactly `1/96`; finite-size lower-order errors are not claimed to have a
   fixed-sign bound at every individual `N`.
3. The report does not alter `main.tex` or `sharp_four.tex`.  A parent
   integration should recheck the exact definition of the signed core and key
   orders against the local construction, then run a fresh finite-size
   computation if a literal theorem statement (rather than the asymptotic
   family statement) is desired.
4. No claim is made that unrestricted four-point discrepancy itself has
   asymptotic constant `1/96`; the result is an upper bound supplied by this
   explicit bounded-padding family, with `1/96` optimal only within the family
   described by (P).
