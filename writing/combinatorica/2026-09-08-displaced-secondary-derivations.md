# Companion note: displaced secondary derivations

**Status: frozen predecessor material; not part of the submitted manuscript.**

This note preserves the secondary derivations removed while integrating the
fixed-$k$ bounded-insertion theorem into the live Combinatorica source.  It is not
included by `main.tex`, and no active theorem cites it as an external proof.
The active paper retains the exact rectangle formula, the local `g_k`
derivation, the unoptimized fixed-aspect leading formula needed by the
boundary theorem, and the concise `k=4` aspect baseline.  The claims below
are preserved for provenance and future use only; they are not claimed as
results of the active submission.

**Displaced source:** the former `main.tex` block beginning at old line 1218
(`Extremal square coefficients`) and ending immediately before old line 1509
(`Exact four-point profiles and the published square coefficient`).

**Frozen predecessor:** `archive/2026-09-08-pre-generalized-insertion/`, whose
`main.tex` and `sharp_four.tex` are retained unchanged by this integration.

## Displaced material (verbatim LaTeX source)

```latex
\subsection{Extremal square coefficients}

The following construction determines one side of this finite optimization.  Let
$X(\tau)$ be the number of strict interior peaks of $\tau$, put
$Y(\tau)=X(\tau^{-1})$, $P=X+Y$, and retain
$S=\sum_iH_iV_i$.

\begin{proposition}[square extrema]\label{prop:square-extrema}
For every $k\geq2$,
\[
 \min_{\tau\in\Ssym_k}g_k(\tau)=-\frac{k+1}{3},
\]
uniquely at the identity.  For every $k\geq5$, the positive maximum is
strictly larger than $(k+1)/3$; hence
\[
 \Lambda_k=\frac{2^{k-2}}{k!(k-2)!}\max_\tau g_k(\tau)
 \qquad(k\geq5).
\]
For $k=2$ the two sides tie, while for $k=3,4$ the identity controls
$\Lambda_k$.  More quantitatively,
\[
 \frac76\leq\liminf_{k\to\infty}\frac{\max_\tau g_k(\tau)}k
 \leq\limsup_{k\to\infty}\frac{\max_\tau g_k(\tau)}k\leq\frac53,
\]
and hence
$\Lambda_k=\Theta\!\left(2^k k/(k!(k-2)!)\right)$.
\end{proposition}

\begin{proof}
If $d_i={\bf1}_{\tau(i)>\tau(i+1)}$, with $d_0=1$ and $d_k=0$, then
$H_i=d_{i-1}+d_i-1$.  The binary word $(d_i)_{i=0}^k$ has $2X+1$
transitions, so $|\operatorname{supp}H|=k-1-2X$; the inverse gives
$|\operatorname{supp}V|=k-1-2Y$.  Since
\[
 g_k=\frac{2k-1}{3}-P-\frac{k}{k-1}S,
 \qquad
 S\leq|\operatorname{supp}H\cap\operatorname{supp}V|
 \leq k-1-P,
\]
we have $g_k+(k+1)/3\geq P/(k-1)$.  Equality forces $P=0$ and
$S=k-1$.  Then $\tau$ and $\tau^{-1}$ are each decreasing and then
increasing.  The sole zero of $H$ is at the position of the value $1$,
whereas the sole zero of $V$ is at position $1$; equality of the supports
forces these positions to agree, and hence $\tau$ is the identity.
Direct evaluation of the local formula gives
\[
 (\min g_k,\max g_k)=(-1,1),\quad(-4/3,2/3),\quad(-5/3,4/3)
\]
for $k=2,3,4$, respectively, proving the finite assertions.

For the positive side, define for $m\geq2$ the permutation $A_m$ by
concatenating
\[
 \begin{gathered}
 (6m-3-6j)_{j=0}^{m-1};\quad
 (8+6j)_{j=0}^{m-2},6m-2;\quad
 (6m-8-6j)_{j=0}^{m-2},2;\\
 (7+6j)_{j=0}^{m-2},6m-1;\quad
 (6m-7-6j)_{j=0}^{m-2},1;\quad
 (6+6j)_{j=0}^{m-2}.
 \end{gathered}
\]
The six strings are disjoint and cover $[6m-1]$: reading residues modulo
$6$ accounts for every value, with the four displayed terminal entries
$2,1,6m-2,6m-1$ filling the omitted endpoints of their residue strings.
Their position intervals and directions are
\[
\begin{array}{c|cccccc}
\text{positions}&[1,m]&[m+1,2m]&[2m+1,3m]&[3m+1,4m]
 &[4m+1,5m]&[5m+1,6m-1]\\ \hline
\text{direction}&\searrow&\nearrow&\searrow&\nearrow&\searrow&\nearrow .
\end{array}
\]
The joins from the first, third, and fifth blocks to the next are ascents,
whereas the other two joins are descents.  Hence the only ascent--descent
joins, and therefore the only peaks of $A_m$, are at positions $2m$ and $4m$.
For completeness, the inverse positions are
\[
\begin{array}{c|c|c}
\text{value}&A_m^{-1}(\text{value})&\text{range}\\ \hline
6t&5m+t&1\le t<m\\
6t+1&3m+t&1\le t<m\\
6t+2&m+t&1\le t<m\\
6t+3&m-t&0\le t<m\\
6t+4&3m-1-t&0\le t<m-1\\
6t+5&5m-1-t&0\le t<m-1
\end{array}
\]
with the four omitted endpoints
$A_m^{-1}(1)=5m$, $A_m^{-1}(2)=3m$, $A_m^{-1}(6m-2)=2m$, and
$A_m^{-1}(6m-1)=4m$.  Comparing each consecutive-value triple in this ledger
shows that the peak positions of $A_m^{-1}$ are exactly
$6,12,\ldots,6(m-1)$, so $X=2$, $Y=m-1$.

The same block and residue comparisons give the complete nonzero-product
ledger
\[
\begin{array}{c|c|c}
\text{position interval}&H_i&V_i\\ \hline
{[m+1,2m-1]}&-1&1\\
{[2m+1,3m-1]}&1&-1\\
{[3m+1,4m-1]}&-1&1\\
{[4m+1,5m-1]}&1&-1,
\end{array}
\]
Here is one row of the check.  If $i=m+t$ with $1\leq t<m$, then
$A_m(i)=6t+2$ lies in an increasing position block, so $H_i=-1$.
The inverse-position table places $6t+3$ before $i$ and $6t+1$ after $i$,
so $V_i=1$.  The other three rows follow from the same substitution in the
corresponding residue class.  At every omitted interior position at least one
of $H_i,V_i$ vanishes, and direct substitution at the block endpoints gives
$H_iV_i=0$.  Thus the table is exhaustive, not merely a list of contributing
examples.  Its four intervals are disjoint and each has
length $m-1$, so $S=-4(m-1)$.
For $q\in\{0,\ldots,5\}$, append the
increasing terminal block $6m,6m+1,\ldots,6m+q-1$ (empty when $q=0$)
and call the resulting permutation $A_{m,q}$.  It has size
$k=6m-1+q$.  The terminal block creates no peak in the permutation or its
inverse.  The old terminal position keeps $H=-1$ because its former
out-of-range successor is replaced by a larger one, and the old maximum keeps
$V=-1$ because every new value occurs later in inverse order.  All other old
$H_i,V_i$ are unchanged, while each of the $q$ new positions has
$H_i=V_i=-1$ and hence adds $1$ to $S$.  Thus, among $X,Y,S$, only $S$
changes, to
$S=-4(m-1)+q$, so $-S=4m-4-q$.  Substitution in the displayed
formula for $g_k$ gives
\[
 g_k(A_{m,q})-\frac{k+1}{3}
 =m-2+\frac q3+\frac{k}{k-1}(4m-4-q)>0;
\]
For $q\leq4$ every displayed summand is nonnegative and the total is
positive.  For $q=5$ the last parenthesis $4m-9$ is positive when $m\geq3$;
the sole negative case is $(m,q)=(2,5)$, where $k=16$ and the difference is
$5/3-16/15=3/5$.  This proves the strict inequality for every pair
$m\geq2$, $0\leq q\leq5$, and covers $k\geq11$.  For $5\leq k\leq10$,
the following witnesses and local statistics complete the proof:
\[
\begin{array}{c|c|rrrr}
k&\tau&T_x&T_y&S&g_k(\tau)\\ \hline
5 &(2,5,3,1,4)&2&2&-1&9/4\\
6 &(2,5,6,3,1,4)&3&3&-1&43/15\\
7 &(6,2,5,7,3,1,4)&4&4&-2&14/3\\
8 &(7,3,2,6,8,4,1,5)&5&5&-2&37/7\\
9 &(3,8,4,2,7,9,5,1,6)&5&6&-3&145/24\\
10&(4,9,5,1,3,8,10,6,2,7)&6&6&-4&61/9
\end{array}
\]
The witness formula gives
$g_k(A_{m,q})=7k/6+O(1)$ as $k=6m-1+q\to\infty$.
Conversely, $T_x+T_y\leq2(k-2)$ and $S\geq-(k-1)$, so the local
formula gives $g_k(\tau)\leq(5k-1)/3$ for every $\tau$.  This proves
the quantitative bounds and the asserted order of $\Lambda_k$.
\end{proof}

\subsection{Optimizing the rectangular aspect}

The same local statistics give the full fixed-aspect leading profile.
Put $\mu_k=2(k-2)/3$, $S(\tau)=\sum_iH_iV_i$, and, for $\theta>0$,
\[
 h_{k,\tau}(\theta)
 =\theta^{-1}(T_x(\tau)-\mu_k)
  +1-\frac{k}{k-1}S(\tau)
  +\theta(T_y(\tau)-\mu_k).
\]
If $a,b\to\infty$ with $a/b\to\theta$, then
\begin{align}
 \#_\tau(\mathrm{ES}^{\pm}(a,b))
 -\frac1{k!}\binom{2ab}{k}
 &=\frac{2^{k-2}(ab)^{k-1}}{k!(k-2)!}
   h_{k,\tau}(a/b)
   +O_k((a+b)^{2k-3}),\label{eq:rectangular-leading}\\
 \frac{\delta_{\mathrm{ES}^{\pm}(a,b),k}}{(2ab)^{k-1}}
 &\longrightarrow
 \widehat\Lambda_k(\theta)
 :=\frac1{2k!(k-2)!}\max_\tau|h_{k,\tau}(\theta)|.
 \label{eq:aspect-leading}
\end{align}
Swapping the axes sends $\tau$ to $\tau^{-1}$, so
$\widehat\Lambda_k(\theta)=\widehat\Lambda_k(1/\theta)$.
The square formula is the specialization
$h_{k,\tau}(1)=g_k(\tau)$.

\begin{proposition}[square-aspect optimality]\label{prop:square-aspect}
For every $k\geq5$ and every $\theta>0$,
\[
 \widehat\Lambda_k(\theta)\geq\widehat\Lambda_k(1).
\]
Thus the square minimizes the leading discrepancy among fixed-aspect
complete two-sheet rectangles.  In conjunction with
\eqref{eq:k4-aspect} below, $k=4$ is the only order $k\geq4$ for which a
nonsquare aspect gives a strict improvement over the square.
\end{proposition}

\begin{proof}
Retain $X=X(\tau)$, $Y=X(\tau^{-1})$, $P=X+Y$, and $S=\sum_iH_iV_i$.
The support identities in the proof of Proposition~\ref{prop:square-extrema}
give
\[
 S\geq-\min\{k-1-2X,k-1-2Y\}
 \geq-\bigl(k-1-2\lceil P/2\rceil\bigr).
\]
Since $T_x=k-2-X$ and $T_y=k-2-Y$, it follows that
\[
 g_k(\tau)\leq U_k(P):=
 \frac{5k-1}{3}-P-\frac{2k}{k-1}\left\lceil\frac P2\right\rceil.
\]
The function $U_k(P)$ is strictly decreasing on the integers.  If
$P>\mu_k$, then $P\geq P_0:=\lfloor2(k-2)/3\rfloor+1$, and direct
substitution gives
\[
 \frac{k+1}{3}-U_k(P_0)=
 \begin{cases}
  \dfrac{k+1}{3(k-1)},&k\equiv0\pmod3,\\[3pt]
  0,&k\equiv1\pmod3,\\[3pt]
  \dfrac{5k-1}{3(k-1)},&k\equiv2\pmod3.
 \end{cases}
\]
Hence $g_k(\tau)\leq(k+1)/3$ whenever $P>\mu_k$.

By Proposition~\ref{prop:square-extrema}, for $k\geq5$ a positive square
maximizer $\tau_*$ satisfies
\[
 g_k(\tau_*)=\max_\tau|g_k(\tau)|>\frac{k+1}{3}.
\]
Its value $P_*=X(\tau_*)+Y(\tau_*)$ therefore satisfies
$P_*\leq\mu_k$.  Write
\[
 A=T_x(\tau_*)-\mu_k,\qquad
 B=1-\frac{k}{k-1}S(\tau_*),\qquad
 C=T_y(\tau_*)-\mu_k.
\]
Inversion swaps $A$ and $C$ and preserves $B$, while
$A+C=\mu_k-P_*\geq0$.  Therefore
\begin{align*}
 \frac{h_{k,\tau_*}(\theta)+h_{k,\tau_*^{-1}}(\theta)}2
 &=B+\frac{A+C}{2}(\theta+\theta^{-1})\\
 &\geq A+B+C=g_k(\tau_*).
\end{align*}
At least one of the two terms on the left is at least $g_k(\tau_*)$.
Taking the maximum over patterns in \eqref{eq:aspect-leading} proves the
claim.
\end{proof}

For $k=4$, the 24 values collapse to eight quadratic classes.  Comparing
them gives, with $\kappa=3-\sqrt5$ and
$\kappa^{-1}=(3+\sqrt5)/4$,
\begin{equation}\label{eq:k4-aspect}
 \widehat\Lambda_4(\theta)=\frac1{288}
 \begin{cases}
  2/\theta+3-\theta,&0<\theta\leq\kappa,\\
  9-2/\theta-2\theta,&\kappa\leq\theta\leq\kappa^{-1},\\
  -1/\theta+3+2\theta,&\theta\geq\kappa^{-1}.
 \end{cases}
\end{equation}
The strict-interval maximizers are respectively $4213$, $1234$, and
$3241$.  The outer branches are monotone toward the transition points,
while the middle branch has equal endpoint minima and a maximum at
$\theta=1$.
Hence the best fixed aspect among complete rectangles is
$\theta\in\{\kappa,\kappa^{-1}\}$ and
\[
 \min_{\theta>0}\widehat\Lambda_4(\theta)
 =\frac{1+\sqrt5}{192}<\frac5{288}
 =\widehat\Lambda_4(1).
\]
Consequently, along $N_m=2m\lfloor\kappa m\rfloor$,
\[
 \liminf_{m\to\infty}\frac{\delta_4(N_m)}{N_m^3}
 \leq\frac{1+\sqrt5}{192}.
\]
Equation \eqref{eq:k4-aspect} follows directly from
\eqref{eq:rectangular-leading}: after multiplication by $3$, the eight
distinct values of $h_{4,\tau}$, with all $24$ patterns accounted for, are
\[
\begin{array}{c|c|l}
 3h_{4,\tau}(\theta)&\#&\tau\\ \hline
 2/\theta-9+2\theta&1&1234\\
 -(1/\theta+1+\theta)&3&1243,1324,1432\\
 -(1/\theta-3+\theta)&9&
 \begin{gathered}1342,1423,2143,2413,2431,\\
                 3142,3412,4132,4231\end{gathered}\\
 (1-2\theta)(2/\theta-1)&3&2134,3214,4321\\
 (1-1/\theta)(2\theta+1)&3&2314,2341,3421\\
 -(\theta-1)(1+2/\theta)&3&3124,4123,4312\\
 -1/\theta+3+2\theta&1&3241\\
 2/\theta+3-\theta&1&4213
\end{array}
\]
Taking absolute values, the maxima on the three intervals are attained
respectively by the last, first, and penultimate displayed expressions.
```

## Claim inventory

- The square-extrema proposition classifies the minimum of `g_k`, gives the
  positive-side witnesses and asymptotic bounds, and concludes the order of
  the square leading coefficient.
- The rectangular-aspect subsection defines `h_{k,tau}(theta)` and proves
  square-aspect optimality for `k >= 5`.
- Its `k=4` calculation gives the complete fixed-aspect piecewise formula and
  the nonsquare complete-rectangle baseline.

These are deliberately not used by the integrated fixed-`k` theorem.  In
particular, the active paper makes no general `k >= 5` square-optimality
claim and no claim that its fixed-`k` insertion constants are global optima
among all permutations.


## Additional displaced finite $k=4$ audit

The following source block was also moved out of the active paper to keep the
main exposition focused on the exact rectangle formula, its local leading
vector, and the explicit inserted family.  It is retained verbatim as a
frozen secondary derivation; the active paper's concise finite check and
leading coefficient remain before `\input{sharp_four}`.

```latex
\subsection{Exact four-point profiles and the published square coefficient}

For $k=4$, the finite colour sum in \eqref{eq:exact-rectangle} can be
audited before expansion by grouping terms by block lengths.  With
$c_j=\binom mj$, the two eventual extremal patterns give
\[
\begin{aligned}
 \#_{1234}={}&4c_1c_4+12c_2c_3+24c_2c_4
 +24c_3c_3+48c_3c_4+16c_4c_4,\\
 \#_{4213}={}&c_1c_2+3c_1c_3+2c_1c_4+6c_2c_2
 +30c_2c_3+20c_2c_4\\
 &\qquad+36c_3c_3+48c_3c_4+16c_4c_4.
\end{aligned}
\]
These are direct collections of the composition terms in
\eqref{eq:exact-rectangle}; no asymptotic truncation is used.  Expanding these
identities, and applying the same finite substitution to the remaining
patterns, gives six polynomial classes for $m\ge2$ (some coincide at small $m$):
\[
\begin{array}{c|c|l}
\displaystyle
 \frac{144}{m^2(m^2-1)}
 \left(\#_\tau-\frac1{24}\binom{2m^2}{4}\right)
 &\#&\tau\\ \hline
 -5(4m^2-9)&1&1234\\
 -(12m^2-13)&3&1243,1324,1432\\
 4m^2-3&9&\begin{gathered}1342,1423,2143,2413,2431,\\
                         3142,3412,4132,4231\end{gathered}\\
 -(4m^2-5)&3&2134,3214,4321\\
 -11&6&2314,2341,3124,3421,4123,4312\\
 16m^2-3&2&3241,4213
\end{array}
\]
In particular,
\begin{align*}
 \#_{1234}-\frac1{24}\binom{2m^2}{4}
 &=-\frac{5m^2(m^2-1)(4m^2-9)}{144},\\
 \#_{3241}-\frac1{24}\binom{2m^2}{4}
 =\#_{4213}-\frac1{24}\binom{2m^2}{4}
 &=\frac{m^2(m^2-1)(16m^2-3)}{144}.
\end{align*}
The positive pair is extremal for $m=2,3$; the increasing pattern is
uniquely extremal for $m\geq4$.  Consequently,
\begin{equation}\label{eq:k4-exact}
\delta_{\mathrm{ES}^{\pm}(m,m),4}
=\begin{cases}
 \dfrac{m^2(m^2-1)(16m^2-3)}{144},&m=2,3,\\[4pt]
 \dfrac{5m^2(m^2-1)(4m^2-9)}{144},&m\geq4.
\end{cases}
\end{equation}
In particular the leading coefficient is $\Lambda_4=5/36$.
\begin{remark}[comparison with the published square coefficient]
\label{rem:bll-correction}
The coordinate keys in \eqref{eq:keys} agree, up to exchanging the two
colour names, with the square specialization of
$\mathrm{ES}^{\pm}(n,m)$ in \cite[Definitions~5.3 and 5.6]{BLL}; both use
$N=2m^2$ and the centred profile statistic.  Our exact formula therefore
shows that this construction has leading coefficient $5/36$ against $m^6$
(or $5/288$ against $N^3$), rather than the printed $(2/9)m^6$ in
\cite[Theorem~8]{BLL}.  This bibliographic correction is not used in any
bound: the coefficient follows here from
Theorem~\ref{thm:exact-rectangle}, Lemma~\ref{lem:defect-two}, and
\eqref{eq:k4-exact}.
\end{remark}
The displayed values show $\Lambda_k>0$ for $k=2,3$ by direct inspection;
for every $k\geq4$, positivity of $\Lambda_k$ also follows from the
Beniamini--Lavee--Linial lower bound, since otherwise
\eqref{eq:leading-delta} would be $o(m^{2k-2})$.
```


## General independent aspect and density search

Retained from generalized-RC3; the active paper only needs the square case.

```latex
\begin{lemma}[dimension search]\label{lem:dimension-search}
Fix $\theta>0$ and $\lambda\in(0,1)$.  For sufficiently large integers $E$,
put $B=\lfloor\sqrt{E/\theta}\rfloor$ and $L=\lceil B^{2/3}\rceil$.
Among $b=B,B+1,\ldots,B+L$, choose the smallest minimizer of
$d(E/b,\lambda)$, where $d(u,v)=\min_{m\in\mathbb Z}|u-v-m|$, and set
$a=\lfloor E/b\rfloor$ and $r=E-ab$.  Then
\begin{equation}\label{eq:dimension-search}
 a/b\longrightarrow\theta,\qquad r/b\longrightarrow\lambda.
\end{equation}
In particular, $0<r<b$ for all sufficiently large $E$.
\end{lemma}

\begin{proof}
Because $L=o(B)$, every candidate has $b/B\to1$ and $a/b\to\theta$.
If $\theta$ is irrational, a finite $\varepsilon$-net among
$\{-\theta j:0\le j\le M\}$ and the expansion
$E/(B+j)=E/B-\theta j+O_{\theta,M}(B^{-1})$ show that the minimum
distance to $\lambda$ tends to zero.

If $\theta=u/v$ is rational, use the candidates $b_j=B+vj$ for
$0\le j\le J=\lfloor2\sqrt B\rfloor$; eventually $vJ<L$. Set
$F_j=E/(B+vj)+uj$. Uniformly in this range,
\[
 F_j=E/B+uvj^2/B+O_{u,v}(B^{-1/2}),
 \qquad F_{j+1}-F_j=O_{u,v}(B^{-1/2}),
\]
while $F_J-F_0\to4uv$.  The sequence therefore crosses an interval
of length greater than one with vanishing steps, so some $F_j$ approaches
$\mathbb Z+\lambda$.  Since $uj\in\mathbb Z$, the same holds for $E/b_j$.
As $\lambda\in(0,1)$, this is exactly $r/b\to\lambda$ rather than a
wraparound.  The lemma follows.
\end{proof}

```


## General weighted-rank lemma

Retained research generality; the article uses the sharper mechanical-row lemma.

```latex
For nonnegative integer column weights $w=(w_1,\ldots,w_b)$, put
\[
 s=\sum_{y=1}^b w_y,
 \qquad
 D(w)=\max_{0\leq z\leq b}
 \left|\sum_{y\leq z}w_y-\frac{sz}{b}\right|.
\]
For $U\subseteq[b]$, abbreviate $D(U)=D((\mathbf1_{y\in U})_{y=1}^b)$.

\begin{lemma}[weighted rank balance]\label{lem:weighted-rank}
Put $v_t=1$ for $t\in\{1,k\}$ and $v_t=2$ otherwise.  Then
\begin{equation}\label{eq:weighted-rank}
 \left|\sum_{y=1}^b w_y f_t(y)-\frac sb\binom bk\right|
 \leq v_tD(w)\binom{b-1}{k-1}.
\end{equation}
\end{lemma}

\begin{proof}
Vandermonde's identity gives
$\sum_{y=1}^b f_t(y)=\binom bk$, independently of $t$.
Let $d_y=w_y-s/b$ and $P_z=\sum_{y=1}^z d_y$.  Thus $P_b=0$ and
$|P_z|\leq D(w)$.  Discrete summation by parts yields
\[
 \left|\sum_{y=1}^b d_y f_t(y)\right|
 \leq D(w)\sum_{y=1}^{b-1}|f_t(y+1)-f_t(y)|.
\]
We bound this total variation directly.  If $t=1$, then
$f_1(y)=\binom{b-y}{k-1}$ is nonincreasing, so its variation is
$\binom{b-1}{k-1}$.  Similarly, if $t=k$, then
$f_k(y)=\binom{y-1}{k-1}$ is nondecreasing with the same variation.
For $2\le t\le k-1$, the positive part of the sequence is unimodal.  Indeed,
whenever both sides are positive, Pascal's ratio is
\[
 \frac{f_t(y+1)}{f_t(y)}
 =\frac{y}{y-t+1}\,\frac{b-y-k+t}{b-y},
\]
and each factor is positive and nonincreasing in $y$.  Moreover,
$f_t(1)=f_t(b)=0$, so the total variation is at most twice its maximum.
Finally, $f_t(y)$ counts the $(k-1)$-subsets of
$[b]\setminus\{y\}$ in which $y$ has rank $t$, and hence
$f_t(y)\le\binom{b-1}{k-1}$.  Therefore
\[
 \sum_{y=1}^{b-1}|f_t(y+1)-f_t(y)|
 \le v_t\binom{b-1}{k-1},
\]
which proves \eqref{eq:weighted-rank}.
\end{proof}

```
