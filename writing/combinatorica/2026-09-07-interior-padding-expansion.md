# Interior padding expansion: exact `1/144` witness and lower certificate

**Status.** The requested leading formula is correct.  Exact finite rational-node
integer multiplicities attaining the relaxed value `1/144` exist in both parity
classes.  A compact witness with small collocation support was found, but its
nonnegative realization is deliberately not count-optimized: it has
`8,260,957,778` points in the even padding and `8,260,957,859` in the odd
padding.  The exact dual below proves `1/144` is a lower bound for the entire
finite bounded-position additive-correction model, not just for the searched
grid.  No statement about the optimum over all permutations is made.

All calculations in this report use exact rational arithmetic.  The report and
scripts are the only artifacts changed for this task; the manuscript,
validation package, and git state were not modified.

## 1. Leading contribution of an interior point

Write
\[
 B_{3,s}(z)=\binom{3}{s}z^s(1-z)^{3-s},\qquad 0\leq s\leq3.
\]
Let the complete part of the two-sheet core be
\([a]\times[b]\times\{\pm1\}\), so its cardinality is `2ab`, and let the
partial-row part have `O(b)` points.  Assume `a/b` stays bounded away from
zero and infinity.  Add a fixed number `m` of new unpaired points.  A point
with normalized coordinates `(u,v)` is placed, for example, at
\[
 x=\lfloor ua\rfloor+\frac{j}{m+1},\qquad
y=\lfloor vb\rfloor+\frac{j}{m+1},
\tag{1}
\]
with a distinct global index `j` for every new point.  Thus no new coordinate
ties occur, and no new coordinate equals an old integer coordinate.

For a pattern `\tau\in S_4`, suppose the new point is the `i`-th point in the
selected `X` order.  It must then be the `\tau(i)`-th point in the selected `Y`
order.  Put
\[
 A=\lfloor ua\rfloor,\qquad B=\lfloor vb\rfloor.
\]
The clean configurations containing this point and three complete-core points
are exactly, up to the eight independent old sheet colours,
\[
 8\binom{A}{i-1}\binom{a-A}{4-i}
   \binom{B}{\tau(i)-1}\binom{b-B}{4-\tau(i)}.
\tag{2}
\]
The selected `X` and `Y` coordinates determine the matching of the three old
cells uniquely; there is no extra `3!` factor.  Summing (2) over `i` gives the
clean one-new-point count.  Configurations using a partial-row point or an old
coordinate collision are `O(b^5)`, while configurations using at least two of
the fixed new points are `O_m(b^4)`.  Since `N^3=\Theta(b^6)`, both are lower
order.

Using `A=ua+O(1)`, `B=vb+O(1)`, and `N=2ab+O(b)+m`, (2) gives
\[
\begin{aligned}
\frac{\#\{\text{clean copies containing the point}\}}{N^3}
&\longrightarrow
\frac{u^{i-1}(1-u)^{4-i}}{(i-1)!(4-i)!}
\frac{v^{\tau(i)-1}(1-v)^{4-\tau(i)}}
     {(\tau(i)-1)!(4-\tau(i))!}\\
&=\frac{B_{3,i-1}(u)B_{3,\tau(i)-1}(v)}{36}.
\end{aligned}
\tag{3}
\]
The uniform target changes by
\[
\frac{1}{24}\left(\binom N4-\binom{N-m}4\right)
=\frac{m}{144}N^3+o(N^3).
\tag{4}
\]
Consequently one point contributes to the normalized leading error exactly
\[
 q_\tau(u,v)
 =\frac1{36}\sum_{i=1}^4
 B_{3,i-1}(u)B_{3,\tau(i)-1}(v)-\frac1{144}.
\tag{5}
\]
This verifies the formula in the task.  The script
`verify_interior_witness.py` checks (2)--(5) at exact rational sample points
and checks the limiting value numerically through exact finite counts.

For a fixed finite multiset of points, the total contribution is the sum of
(5).  The same formula applies when the point coordinates are at endpoints
`u,v\in\{0,1\}`: (1) puts them strictly between the old integer layers, and
all interactions with the partial row remain lower order.

## 2. Row choice and baseline at aspect one

Use the existing shifted partial-row construction with aspect target
\(\theta=1\), an irrational row-density target, say
\[
 \lambda=\sqrt2-1,
\]
and phase/shift parameter
\(\delta=1/2\).  The established row formula is
\[
 \rho_t(\delta)=
 \frac{2\delta-1}{36}{\bf1}_{t=1}
 +\frac{1-2\delta}{36}{\bf1}_{t=4},
\tag{6}
\]
where `t` is the terminal rank `\tau(4)`.  Thus the row term vanishes at
`\delta=1/2`.  The independent dimension search for rational aspect one and
irrational row density supplies sequences `a,b,r` with `a/b\to1` and
`r/b\to\lambda`; its use is essential to retain the row equidistribution
argument.  The old leading vector is therefore
\[
 b_\tau=\frac{h_{4,\tau}(1)}{96}.
\tag{7}
\]

The rational matrix below is the correction representative from the relaxed
calculation in `2026-09-07-interior-padding-relaxation.json`, expressed in
units of `1/288`:
\[
 D=\begin{pmatrix}
 0&0&0&-2\\
 0&0&3&0\\
 -1&0&3&0\\
 -2&-2&1&0
 \end{pmatrix}.
\tag{8}
\]
For a permutation `\tau`, define
\[
 d_\tau=\frac1{288}\sum_{i=1}^4D_{i,\tau(i)}.
\tag{9}
\]
The target leading vector is `b_\tau+d_\tau`.

## 3. Exact signed witness on rational nodes

At the four-by-four rational collocation nodes
\[
 (u,v)=(a/36,b/36),\qquad 0\leq a,b\leq3,
\]
use the following signed multiplicity matrix:
\[
 W=\begin{pmatrix}
 291014&-13&-1&-357177\\
 92277&-3099168&3212352&0\\
 54502&2744118&-2832975&-179418\\
 1&-1008132&1037298&45084
 \end{pmatrix}.
\tag{10}
\]
Its signed mass is
\[
 m_W=\sum_{a,b=0}^3W_{ab}=-238.
\tag{11}
\]
Let
\[
 M_{it}=\sum_{a,b=0}^3 W_{ab}
 B_{3,i-1}(a/36)B_{3,t-1}(b/36).
\tag{12}
\]
Direct exact multiplication gives, for every `\tau\in S_4`,
\[
 \frac1{36}\sum_{i=1}^4M_{i,\tau(i)}-rac{m_W}{144}
 =\frac1{288}\sum_{i=1}^4D_{i,\tau(i)}=d_\tau.
\tag{13}
\]
A compact way to audit (13) without printing the large entries of `M` is that
`G=M-D/8` has the exact row-plus-column form
\[
 G_{it}=r_i+c_t,
\]
with
\[
\begin{aligned}
r={}&\left(-\frac{6564511}{93312},-rac{16573}{3456},
 -\frac{75191}{31104},-\frac{216797}{93312}\right),\\
c={}&\left(0,\frac{28633}{1944},\frac{6433}{1944},\frac{4565}{1944}\right).
\end{aligned}
\tag{14}
\]
Moreover,
\[
 \sum_i r_i+\sum_t c_t=-\frac{119}{2}=\frac{m_W}{4}.
\]
Therefore, for every permutation,
\[
 8\sum_iM_{i,\tau(i)}-2m_W
 =\sum_iD_{i,\tau(i)},
\]
which is exactly (13).  This is an exact finite rational identity, not a
floating-point approximation.

Adding (9) to the baseline (7), the resulting values, grouped by their value
in units of `1/288`, are:
\[
\begin{array}{c|l}
288(b_\tau+d_\tau)&\tau\\ \hline
-2&1234,1243,1432,3214,3412,3421,4312,4321\\
-1&3142,4123\\
0&1324,3124,4132,4231\\
1&2341,2413\\
2&1342,1423,2134,2143,2314,2431,3241,4213.
\end{array}
\tag{15}
\]
Thus the signed witness already has maximum absolute leading error
\(2/288=1/144\).  It is only an algebraic intermediate because `W` has
negative entries.

## 4. Nonnegative integer padding and both parities

Let `q=36` and define the composite-Simpson weights on all nodes
`j/q`, `0\leq j\leq q`, by
\[
 s_j=\begin{cases}
 1,&j=0,q,\\
 4,&j\text{ odd},\\
 2,&0<j<q\text{ even}.
 \end{cases}
\tag{16}
\]
They satisfy, exactly,
\[
 \sum_{j=0}^{36}s_j=108,
 \qquad
 \sum_{j=0}^{36}s_jB_{3,i}(j/36)=27=108/4
 \quad (0\leq i\leq3).
\tag{17}
\]
The second identity is just exact composite Simpson quadrature for a cubic.
Hence the tensor `s\otimes s` is neutral for (5): for every pattern,
\[
 \frac1{36}\sum_{i=0}^3 27\cdot27
 -\frac{108^2}{144}=0.
\tag{18}
\]

On the first four nodes, `(s_0,s_1,s_2,s_3)=(1,4,2,4)`.  Set
\[
 K=708244
 =\max_{W_{ab}<0}\left\lceil\frac{-W_{ab}}{s_as_b}\right\rceil.
\tag{19}
\]
The maximum is attained at `(a,b)=(2,2)`, where
\(-W_{22}/(s_2s_2)=2832975/4=708243.75`.
Define the nonnegative integer array on the full `37\times37` grid
\[
 H^{(e)}_{jk}=K s_js_k+{f1}_{0\leq j,k\leq3}W_{jk}.
\tag{20}
\]
Equation (19) proves every entry is nonnegative; outside the first four rows
and columns it is strictly positive.  Its total mass is
\[
 m_e=K\,108^2-238=8,260,957,778,
\tag{21}
\]
which is even.  By (18), `H^(e)` has exactly the same leading correction as
`W`, hence achieves (15) with honest nonnegative integer multiplicities.

For the odd parity, embed the task's quarter-grid neutral tensor into the
`q=36` grid.  Let
\[
 w=(1,2,3,2,1),
\]
and put `Q_{jk}=w_{j/9}w_{k/9}` when `j,k\in\{0,9,18,27,36\}`, and zero
otherwise.  Directly,
\[
 \sum_{
u=0}^4w_\nu B_{3,i}(\nu/4)=9/4,
 \qquad \sum_\nu w_\nu=9,
\tag{22}
\]
so `Q` has mass `81` and is neutral by the same calculation as (18).  Define
\[
 H^{(o)}=H^{(e)}+Q,
 \qquad m_o=m_e+81=8,260,957,859.
\tag{23}
\]
This is nonnegative, has odd mass, and has exactly the same leading vector.

The signed matrix `W` and the two neutral fill tensors are therefore an exact
finite rational-node integer-multiplicity padding for both parities.  The
counts are intentionally left unoptimized; their only role here is to prove
attainability at the exact lower-bound constant.

## 5. Realizing the padding in the two-sheet construction

For a desired sufficiently large `N` of parity `e` or `o`, use the corresponding
fixed padding mass `m_p` from (21) or (23), and set
\[
 E=(N-m_p)/2.
\]
For matching parity this is an integer.  Apply the existing finite dimension
search to write `E=ab+r` with `a/b\to1` and `r/b\to\lambda`; use the shifted
partial row with `\delta=1/2`.  Add the `m_p` points prescribed by `H^(p)` at
node `(j/36,k/36)` with the distinct fractional offsets in (1), all with a
common new colour `c_0`.  Since the offsets have distinct global indices, all
new `X` and `Y` coordinates are distinct and fractional, so they avoid old and
new ties.  A node at `u=1` lies in `(a,a+1)`, before the old partial row at
`a+1`; the analogous statement holds for `v=1` and the old `Y` range.

The row contribution is zero by (6), the padding contribution is (13), and
all interactions omitted from (2) are `o(N^3)`.  Thus each parity has the
limiting vector (15), and
\[
 \limsup_{N\to\infty}\frac{\delta_{\Sigma_N,4}}{N^3}
 \leq\frac1{144}
\]
for this two-sheet family.  The lower certificate in the next section makes
the limiting maximum equal to `1/144` within the additive-correction model.

## 6. Exact dual lower certificate

For any aspect `\theta`, let `L_\tau` be a leading vector of the form
\[
 L_\tau=\frac{h_{4,\tau}(\theta)}{96}
       +\sum_{i=1}^4c_{i,\tau(i)}+d,
\tag{24}
\]
where `c` is any additive correction matrix.  Interior points have
\(c_{it}=B_{3,i-1}(u)B_{3,t-1}(v)/36\) and `d=-1/144` per point; shifted-row
terms are also additive corrections.  The following functional annihilates
all such corrections:
\[
\Phi(L)=L_{1342}+L_{1423}+L_{3241}+L_{4213}
 -2L_{1243}-L_{3412}-L_{4321}.
\tag{25}
\]
The coefficient sum is zero, so the common term `d` cancels.  The coefficient
of every cell `c_{it}` is also zero.  For example, the occurrences of `(1,1)`
have coefficients `1+1-2=0`, those of `(3,4)` have `1+1-2=0`, and the other
cells cancel in the same way; the full `4\times4` cell-total table is zero.

For completeness, the baseline statistics `(T_x,T_y,S)` for the seven terms
in (25), in the same order as their coefficients, are
\[
\begin{array}{c|ccc|r}
\tau&T_x&T_y&S&\alpha_\tau\\ \hline
1342&1&1&0&1\\
1423&1&1&0&1\\
3241&1&2&0&1\\
4213&2&1&0&1\\
1243&1&1&1&-2\\
3412&1&1&0&-1\\
4321&2&2&2&-1
\end{array}
\tag{26}
\]
The weighted sums are
\[
 \sum\alpha_\tau=0,\qquad
 \sum\alpha_\tau T_x=0,\qquad
 \sum\alpha_\tau T_y=0,\qquad
 \sum\alpha_\tau S=-4.
\]
Using
\[
 h_{4,\tau}(\theta)=\theta^{-1}(T_x-4/3)+1-4S/3
                       +\theta(T_y-4/3),
\]
we obtain the exact, aspect-independent identity
\[
 \Phi(L)=\Phi(h/96)=\frac1{96}\left(-\frac43\right)(-4)=\frac1{18}.
\tag{27}
\]
If `T=max_\tau|L_\tau|`, then
\[
 \frac1{18}=|\Phi(L)|\leq
 (1+1+1+1+2+1+1)T=8T,
\]
so
\[
 T\geq\frac1{144}.
\tag{28}
\]
The witness (15) has the four positive-support terms in (25) equal to
`+1/144` and the three negative-support terms equal to `-1/144`, so it
saturates (28).  This is an exact dual lower certificate for arbitrary bounded
finite interior padding and row shifts after the additive leading expansion.

## 7. Bounded search record and limitations

* The exact `q=36` first-four-node witness (10) is smaller than the previously
  available `q=72` collocation fallback in coefficient scale, but the Simpson
  fill still produces billions of points.  No claim of minimal padding mass is
  made.
* One final bounded exact search on the nine spread nodes
  \(\{0,3,9,12,18,24,27,33,36\}/36\) in each coordinate, with 81 integer
  variables constrained to `[-10,10]`, was UNSAT for the saturated target
  equations.  This only excludes that small bounded box; it is not an
  obstruction to exact attainment and was not used in the proof.
* The lower bound is scoped to leading vectors represented by (24), i.e. the
  two-sheet/asymptotic additive-correction family.  It is not a lower bound
  over arbitrary permutations or over unmodeled `N`-dependent padding whose
  cardinality grows with `N`.
* The exact arithmetic witness proves the algebraic leading constant.  The
  independent finite-size validation of the surrounding two-sheet construction
  remains outside this task's mutation scope.

## Reproducibility

From the task directory:

```text
python3 verify_interior_witness.py
python3 bounded_spread_reduction.py --run
```

The first command checks the one-point count limit, both neutral tensors, the
signed and nonnegative witnesses, all 24 pattern values, and the dual identity
using `fractions.Fraction`.  The second performs only the bounded exact
spread-node check and reports `unsat` (120-second solver timeout configured).
