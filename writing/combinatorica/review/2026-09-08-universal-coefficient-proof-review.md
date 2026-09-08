# Fixed-$k$ limsup bound review

## Verdict

The proposed bound is sound as a **fixed-$k$ upper bound** for the existing universal family, with no normalization or sign correction needed:

\[
 \limsup_{N\to\infty}\frac{\delta_{\Pi_N,k}}{N^{k-1}}
 \leq \frac{\Lambda_k}{2^{k-1}}
       +\frac{3k-1}{k!(k-1)!},\qquad k\ge 2.
\]
For $k=1$, use the separate exact statement $\delta_{\Pi_N,1}=0$.
This is an upper bound, not an assertion that either the triangle inequality or the padding bound is sharp.

## Source snapshot

Frozen/current files inspected under
`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc2`:

- `main.pdf`: SHA-256 `095cc3b35a28b10b7a8ef88f04a0117a7ca7e10e7a32d3ae703d88b1305dac13`
- `main.tex`: SHA-256 `1b8709bc8d1a64987c3cb14ec0d0003de68452d0c654781a86097389262dbb19`
- `sharp_four.tex`: SHA-256 `4e46eee55742fe078df1605faf69e950b9d42c0860b07e478f3cf4a3ffacff96`

Relevant references are to these unchanged files: the ceiling selector and construction are `main.tex:207--235`, prefix balance is `main.tex:342--360`, the boundary $q$ definition and proposition are `sharp_four.tex:34--110`, the clean boundary calculation is `sharp_four.tex:161--172`, and the density-replacement proof is `sharp_four.tex:174--255`. The existing square leading coefficient relation is `main.tex:969--997` and `main.tex:1228--1233`; the padding recurrence/proof is `main.tex:805--854`; the current coarse fixed-pattern corollary is `main.tex:915--928`.

## Ceiling selector and the one-sided Abel improvement

For $r=0$, everything below is zero. For $0<r<b$, `main.tex:221--228` defines
\[
 R_{b,r}=\{\lceil jb/r\rceil:1\le j\le r\}.
\]
The proof at `main.tex:342--359` gives, with
$g_y={\bf1}_{R_{b,r}}(y)-r/b$,
\[
 G_z:=\sum_{y\le z}g_y=\left\lfloor\frac{rz}{b}\right\rfloor-\frac{rz}{b}
 \in(-1,0],\qquad G_b=0.
\]
Thus summation by parts has no endpoint term:
\[
 S:=\sum_{y=1}^b g_yW(y)
 =-\sum_{z=1}^{b-1}G_z\bigl(W(z+1)-W(z)\bigr).
\]
Writing $H_z=-G_z\in[0,1)$, $S=\sum H_z\Delta W_z$. If $W$ is nonnegative and unimodal, the total positive increment is $W_{\max}-W(1)$ and the magnitude of the total negative increment is $W_{\max}-W(b)$. Since $0\le H_z<1$, separately bounding these two parts gives
\[
 |S|\le \max\{W_{\max}-W(1),W_{\max}-W(b)\}\le W_{\max},
\]
not $2W_{\max}$. This remains valid for the endpoint cases $t=1$ and $t=k$: only one endpoint need be zero, and both endpoint values are nonnegative. There is no omitted boundary term because $G_b=0$.

For
\[
 W(y)=\binom{y-1}{t-1}\binom{b-y}{k-t},
\]
the positive support is an interval. Where both adjacent terms are positive,
\[
 \frac{W(y+1)}{W(y)}
 =\frac{y}{y-t+1}\,\frac{b-y-k+t}{b-y},
\]
and each factor is nonincreasing in $y$ (with the monotone endpoint cases included). Hence the zero-padded sequence is unimodal. Also $W(y)$ counts only the $(k-1)$-subsets of $[b]\setminus\{y\}$ having rank $t$, so
\[
 W_{\max}\le \binom{b-1}{k-1}\le \frac{b^{k-1}}{(k-1)!}.
\]
Using the definition in `sharp_four.tex:41--45` therefore gives the uniform exact estimate
\[
 |q_{k,t}(b,R_{b,r})|
 \le \frac{\binom{b-1}{k-1}}{b^{k-1}}
 \le \frac1{(k-1)!}.
\]
The sign in the displayed summation-by-parts identity is consistent with the manuscript's $q$ convention; in any event, only its absolute value enters the limsup bound.

## Even orders: normalization check

The clean class calculation at `sharp_four.tex:163--172` is
\[
 A_\tau-\frac1{k!}\sum_\sigma A_\sigma
 =2^k\binom{a}{k-1}b^{k-1}q_{k,\tau(k)}(b,R).
\]
Since $N=2(ab+r)$, $r<b$, and $a/b\to1$, division by $N^{k-1}$ gives exactly the proposition's coefficient
\[
 \frac{2}{(k-1)!}\,q_{k,\tau(k)}(b,R)+o(1),
\]
with the **plus** sign shown in `sharp_four.tex:103--106`. The last $X$-rank is correctly $\tau(k)$ because the partial row is last in $X$-order (`sharp_four.tex:693--700`).

The construction has $a/b\to1$ by `main.tex:217--220`. From the manuscript's square leading formula (`main.tex:993--997`) and its normalized rectangular formula (`main.tex:1228--1233`),
\[
 \frac{h_{k,\tau}(1)}{2k!(k-2)!}
 =\frac{\lambda_{k,\tau}}{2^{k-1}}.
\]
Taking the maximum over the finite fixed-$k$ pattern set and applying the $q$ estimate yields
\[
 \limsup_{\substack{N\to\infty\\N\ {
m even}}}
 \frac{\delta_{\Pi_N,k}}{N^{k-1}}
 \le \frac{\Lambda_k}{2^{k-1}}+\frac{2}{((k-1)!)^2}.
\]
The boundary-leading proposition already places all other partial-row terms in the $o(1)$/pattern-uniform part, so the old coarse bad-class terms are not needed here.

## Odd orders

The sharp recurrence in `main.tex:821--838` gives, for $M=N-1$,
\[
 \delta_{\Pi_N,k}
 \le \delta_{\Pi_M,k}+\delta_{\Pi_M,k-1}
      +\frac{k-1}{k!}\binom{M}{k-1}.
\]
For fixed $k\ge3$, the existing universal bound gives
$\delta_{\Pi_M,k-1}=O_k(M^{k-2})$; for $k=2$ the manuscript's convention is exactly $\delta_{\Pi_M,1}=0$ (`main.tex:816--820`). Therefore the odd subsequence adds only
\[
 \frac{k-1}{k!(k-1)!}
\]
to the normalized even limsup. Since
\[
 \frac{2}{((k-1)!)^2}=\frac{2k}{k!(k-1)!},
\]
the all-size coefficient is
\[
 \frac{\Lambda_k}{2^{k-1}}
 +\frac{2k+k-1}{k!(k-1)!}
 =\frac{\Lambda_k}{2^{k-1}}
 +\frac{3k-1}{k!(k-1)!}.
\]

## Publication usefulness

This is materially better than the proposed older expression
$C_1(k)-1/(k-1)!+1/((k-1)!)^2$: it removes the coarse collision/bad-class contribution and retains only the intrinsic square coefficient $\Lambda_k$ plus the ceiling and odd-padding costs. It is publication-ready provided it is stated as a fixed-$k$ limsup corollary and $\Lambda_k$ is accepted as the already-defined finite, computable quantity (`main.tex:986--989`, `main.tex:1209--1211`). It should not be advertised as an optimum for the universal family or as an equality. For scale, using the manuscript's $\Lambda_4=5/36$ (`main.tex:1284--1285`), the proposed coefficient is $3/32$, whereas substituting the current $C_1$ formula into the older expression gives $479/72$.

## Exact finite checks (supporting evidence only)

A direct exact-arithmetic enumeration over $b=1,\ldots,40$, all $0\le r<b$, all $2\le k\le\min(9,b+3)$, and all $1\le t\le k$ checked 35,800 cases. It found:

- zero violations of $|q_{k,t}|\le1/(k-1)!$;
- zero violations of the exact Abel identity, $G_b=0$, or the one-sided variation bound $|S|\le W_{\max}$;
- zero failures of the zero-padded $W$ unimodality test.

Examples for the ceiling selector: $(b,r,k,t)=(5,2,4,3)$ has $R=\{3,5\}$ and $q=0$; $(5,2,4,1)$ has $q=-2/125$; $(7,1,3,2)$ has $q=-5/49$; and $(10,4,2,1)$ has $q=-2/5$. These checks support the constants and endpoint handling but do not prove the asymptotic proposition.

Only this disposable report was created; manuscript and code were not modified.
