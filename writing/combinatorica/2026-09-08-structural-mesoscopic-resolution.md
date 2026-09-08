# Structural mesoscopic resolution — 2026-09-08

## Parent verification warning

**The completed worker report below is not accepted as a proved mesoscopic construction.** Its formula at lines formerly 109–116 counts only old triples with distinct abscissae and ordinates, not every old triple. The claim that the exact finite one-insertion seven-contrast vanishes is false. Parent direct enumeration found contrast 8 for a 2x2 signed core with an insertion at (1/3,1/4), and numerous further nonzero cases; `structural-evidence-2026-09-08/one_insertion_countercheck.py` and its JSON preserve these checks. Nonzero finite contrast does not itself refute the proposed asymptotic limit, but the missing collision/remainder analysis must be supplied before the limit or the full 24-vector formula can be called proved. The exact continuum pair kernels remain separately checkable. The discussion below is retained as a worker derivation with these unverified claims quarantined, not as an accepted terminal gate.

The parent also found a stronger obstruction for the natural, grouped, parallel-diagonal H pair direction in the *leading-profile relaxation*: the normalized four-pattern dual (-1243+1423+3241-3421)/4 has value 1/144 on every fixed-aspect core, kills every additive correction, and has strictly positive contraction (15+4sqrt(3)-12sqrt(2))/96 with the reported B vector. Thus this pair direction cannot improve 1/144 even if the bounded additive design is reoptimized. This is conditional on the stated H ordering and on the pair-layer model, not an obstruction for all mesoscopic layouts.

## Worker scope and verdict (subject to warning above)

This resolves the two-insertion lead without editing `main.tex`, `sharp_four.tex`, the validation tree, or git state. All disposable derivations and checks are in `/home/jihoon/tmp/tasks/ssal-current-mesoscopic-resolution/`.

**Verdict.** The mesoscopic mechanism is real: a first-order-neutral five-point rule, repeated `L` times with `m=5L` and `m` proportional to the square root of the old size, changes the seven-pattern contrast at order `N^3`. The change is an exact negative pair term. It also leaves every one of the 24 centered pattern discrepancies of order `N^3`. However, the full 24-vector moves in the wrong direction for the current `1/144` ledger: for the natural H ordering, pattern `1423` increases immediately above `1/144`; all 12 within-boundary tie orderings of H have the same minimax conclusion. Thus the negative contrast is not an improvement construction. No universal obstruction for every possible neutral measure was proved; the actionable lead is closed as a non-improvement, while an all-size row-completion use would additionally require exact control of the mesoscopic single-insertion remainder.

## Exact pair kernel

Let the old signed core have size `n=N_0`, with side lengths comparable to `sqrt(n)`. For two inserted points `q=(u,v)` and `q'=(U,V)`, first assume `u<U` and `v<V`. Let `P_tau^+ (u,U;v,V)` be the limiting probability of pattern `tau` when the two old points are independent uniform points in the square (the old signs do not affect the generic continuum limit). For the opposite orientation use `P_tau^- (u,U;v,V)`, where `q` is lower in x but higher in y, so `V<v`.

An exact, compact certificate is the 12-order formula in `pair_kernel_exact.py` / `pair_kernel_formulas.txt`. The x-order words are the permutations of `q1,q2,o1,o2` with `q1` before `q2`; the weight of a word is the product of gap lengths, with a factor `1/2` when both labelled old points occupy the same gap. For example, the 12 weights are

```
q1 q2 o1 o2, q1 q2 o2 o1       (1-U)^2/2
q1 o1 q2 o2, q1 o2 q2 o1       (U-u)(1-U)
q1 o1 o2 q2, q1 o2 o1 q2       (U-u)^2/2
 o1 q1 q2 o2, o2 q1 q2 o1      u(1-U)
 o1 q1 o2 q2, o2 q1 o1 q2      u(U-u)
 o1 o2 q1 q2, o2 o1 q1 q2      u^2/2.
```

Use the same weights in y for `P^+`; for `P^-`, use the y words with `q2` before `q1` and the gaps `V`, `v-V`, `1-v`. Reading the y-ranks in the x word gives `tau`, so

\[
 K^\pm(u,U;v,V)=
 \sum_{\alpha,\beta} c_{\operatorname{pat}(\alpha,\beta)}
       X_\alpha(u,U)Y^\pm_\beta(v,V),
\]

where the seven coefficients are
`c_1342=c_1423=c_3241=c_4213=1`, `c_1243=-2`, and
`c_3412=c_4321=-1`. This is the exact seven-pattern pair expectation, not a Monte Carlo estimate. `pair_kernel_formulas.txt` also records the expanded polynomials. The expanded same-orientation polynomial is

\[
\begin{aligned}
K^+={}&-3U^2Vv+3U^2V-\tfrac32U^2-3UV^2u+3UV^2
 +8UVuv+2UVu+2UVv-8UV\\
&-3Uuv^2-4Uuv+2Uv+3U-	frac32V^2-3Vu^2v-4Vuv+2Vu+3V\\
&+3u^2v+3uv^2-u-v-1.
\end{aligned}
\]

The opposite-orientation polynomial is

\[
\begin{aligned}
K^-={}&-\tfrac92U^2V^2+9U^2Vv-3U^2V-\tfrac92U^2v^2+3U^2v
 +9UV^2u+6UV^2-24UVuv+12UVu-6UVv\\
&+9Uuv^2-6Uuv+3Uv^2-2Uv-\tfrac92V^2u^2-6V^2u-\tfrac32V^2
 +9Vu^2v-6Vu^2+12Vuv-4Vu+V\\
&-\tfrac92u^2v^2+6u^2v-\tfrac32u^2-3uv^2+u.
\end{aligned}
\]

The coefficient sum of the seven contrast is zero, so this is already centered: subtracting the uniform `1/24` pair probability does not change `K`. The one-sided diagonal limits are important for clusters:

\[
 K_{\parallel}(u,v)=-\frac12\left(8u^2v^2-8u^2v+3u^2-8uv^2+8uv-4u+3v^2-4v+2\right),
\]

when the two inserted points approach the same location in the same order in x and y, and

\[
 K_{\times}(u,v)=-\frac12\left(12u^2v^2-12u^2v+3u^2-12uv^2+12uv-2u+3v^2-2v\right),
\]

when their microscopic x and y orders are opposite. For example, at `(1/2,1/2)`, these are `0` and `-1/8`, respectively. A diagonal value cannot be assigned without specifying the two total-order tie conventions.

## Correct normalization and old-probe defects

For one fixed insertion pair, the raw count is

\[
 \binom n2 P_\tau(q,q')+O(n^{3/2}),
\]

so its centered contribution is

\[
 \binom n2\left(P_\tau(q,q')-\frac1{24}\right)+O(n^{3/2}).
\]

Consequently, after division by `n^3`, the whole pair layer is

\[
 \frac1{2n}\sum_{j<\ell}\Phi_\tau(q_j,q_\ell)+o(1),
 \qquad \Phi_\tau=P_\tau-\frac1{24}.
\]

`pair_contrast.cpp` accumulates `C` and divides by `choose(N_0,2)`. Its printed quantity is therefore the old-pair expectation `C/choose(N_0,2)`, not `C/N_0^2`; it is asymptotically twice the latter. The label `C/N0^2` is wrong by this factor. At `a=60`, with generic same-orientation coordinates `(u,v,U,V)=(.231,.193,.717,.811)`, the old probe gives `-0.0610567` under its actual normalization, approaching the exact kernel value `-14922543563/250000000000 = -0.059690174252`; under `N_0^2` normalization the corresponding value would be half of the probe output. The opposite-orientation run similarly gives `-0.0577605` at `a=60`, approaching the exact polynomial value `-0.057977898494`.

The probes also use floating coordinates and incomplete tie keys. In `pair_contrast.cpp` and `neutral_pairs.cpp`, two colour-zero inserted points with equal x (or y) compare equivalent; `std::sort` is not required to preserve their input order. Equal inserted coordinates therefore do not define a total order. Equal coordinates with an old signed point are resolved by the intended colour key only for the old `+/-` pair. `neutral_with_repeats.cpp` is better because its final index fallback makes ties deterministic, but its `zc/(4*a^4)` quantity is `C/N_0^2`, whereas `mean_per_oldpair` is `C/choose(N_0,2)`. `monte_pair_coupling.cpp` explicitly divides its sampled mean by two for the `N_0^2`-equivalent convention. The exact certificate avoids all of these ambiguities by using labelled order words and one-sided limits.

## Mesoscopic decomposition and error scales

With `m` insertions, Vandermonde gives an exact decomposition of the centered profile into old-only, one-insertion, two-insertion, and `r>=3` insertion layers. The one-insertion leading term is

\[
 S_\tau(q)-\frac{\binom n3}{24}
 =n^3K_\tau(u,v)+O(n^{5/2}),
\qquad
 K_\tau(u,v)=\frac1{36}\sum_{i=1}^4B_{3,i-1}(u)B_{3,\tau(i)-1}(v)-\frac1{144}.
\]

The `O(n^{5/2})` scale is side-length `O(a^5)` with `n=Theta(a^2)`. For `m=Theta(sqrt(n))`, the accumulated approximation error is `O(n^3)`, so it cannot be silently put into `o(n^3)`. This is especially relevant for the current partial-row completion: copies containing one row point and two core points are `O(a^5)` per insertion, and their nonuniform remainder has the same mesoscopic aggregate scale. The displayed pair limit is therefore rigorously clean on the complete-rectangle subsequence, where the seven-contrast part of every exact one-insertion count vanishes, but it is not by itself an all-size limit for the row-completed family.

For the complete core, if `h` and `ell` are the old x/y ranks of one insertion, the exact one-insertion count is

\[
 8\sum_i \binom h{i-1}\binom{a-h}{4-i}
       \binom\ell{\tau(i)-1}\binom{a-\ell}{4-\tau(i)}.
\]

This is additive in the position/value cell `(i,j)`. The 4 by 4 cell-balance matrix of the seven coefficients is identically zero, so the seven contrast annihilates this exact finite expression, not merely its Bernstein approximation. That is why the complete-core subsequence supplies an actual contrast construction despite the generic `O(n^{5/2})` one-insertion error for individual patterns.

Pair self-clusters must be retained. If every insertion location has bounded multiplicity, diagonal pairs are only `O(m)` and disappear after the `m^2/n` scaling. If a fixed atom is repeated `Theta(m)` times, its diagonal pairs are `Theta(m^2)` and contribute at leading order; H uses the parallel diagonal convention. Pairs in one old coordinate block, or with microscopic separation `O(1/a)` in normalized coordinates, change only `O(a^3)=O(n^{3/2})` old-pair counts per pair and hence `O(n^{5/2})` in aggregate. The diagonal orientation, not the microscopic width, is the leading issue.

The total-size centering has no hidden extra term if the exact Vandermonde layer decomposition is used: the pair target is exactly `choose(n,2)/24`, the one-point target is `choose(n,3)/24`, and so on. Replacing `n^3` by the final `N^3=(n+m)^3` multiplies the leading constants by `1+O(m/n)=1+O(n^{-1/2})`. Finally, three-insertion and four-insertion layers are bounded by

\[
 O(m^3n+m^4)=O(n^{5/2})
\]

when `m=O(sqrt(n))`, so they are `o(n^3)`.

## An actual neutral mesoscopic sequence

Use

\[
 G_2=\left\{\frac12-\frac1{2\sqrt3},\frac12+\frac1{2\sqrt3}\right\},\qquad
 G_3=\left\{\frac12-\frac1{2\sqrt2},\frac12,\frac12+\frac1{2\sqrt2}\right\},
\]

and

\[
 H=(\{0\}\mathbin\times G_2)\cup(\{1\}\mathbin\times G_3).
\]

The exact Bernstein identities `sum_{G2} B_s=1/2` and `sum_{G3} B_s=3/4` give `P Q_H P=0`; hence `sum_{q in H} K_tau(q)=0` for all 24 patterns. Repeat each of the five H locations `L` times, giving `m=5L`, with distinct fractional slot keys. List H lexicographically, and list repeated copies in the same order in both total orders. On the complete-square subsequence, append these points to the existing 24-point design, with old size `n=2a^2` and `m/sqrt(n) -> gamma`.

The exact H pair certificate defines

\[
 A_\tau=\sum_{r<s}P_\tau(H_r,H_s)+\frac12\sum_rP_\tau(H_r,H_r),
 \qquad B_\tau=A_\tau-\frac{25}{48}.
\]

The `25/48` is the uniform pair target for the `L^2` coefficient: there are asymptotically `(25/2)L^2` insertion pairs, each with target probability `1/24`. The complete exact 24-pattern table is in `h_pair_full_certificate.txt`; it records both `A_tau` and `B_tau`. Its seven contraction is

\[
 \mathcal C(A)=\frac{\sqrt3-2}{2},
\]

and the same holds for `B` because the contrast coefficients sum to zero. Therefore the final normalized contrast is

\[
 \mathcal C(L^{(\gamma)})
 =\frac1{18}+\frac{\gamma^2}{50}\,\frac{\sqrt3-2}{2}
 =\frac1{18}+\frac{\gamma^2(\sqrt3-2)}{100}+o(1).
\]

This is a genuine order-`N^3` negative shift, not a raw probe artefact. Every pattern has the finite limit `L_tau+(gamma^2/50)B_tau`, so all 24 discrepancies remain `O(N^3)`. The exact construction can be indexed by `N=2a^2+24+5L` with `L/sqrt(2a^2)` tending to `gamma/5`; no row term is needed for this subsequence.

## Why it is not an improvement

The current 24-point construction has the exact limiting ledger from `sharp_four.tex`: eight entries at `-2/288`, two at `-1/288`, four at zero, two at `1/288`, and eight at `2/288`. In particular `L_1423=2/288=1/144`. For natural H ordering, the centered pair coefficient is

\[
 B_{1423}=\frac{25+4\sqrt3-12\sqrt2}{48}
          =0.311617510037466\ldots>0,
\]

so every nonzero `gamma` gives

\[
 L^{(\gamma)}_{1423}=\frac1{144}+\frac{\gamma^2}{50}B_{1423}+o(1)
 >\frac1{144}

after taking a fixed positive density. Pattern `2314` has the same bad sign. Thus the negative seven-contrast term is accompanied by a larger maximum coordinate.

The exact finite checks in `h_variant_certificate.txt` enumerate all `2! 3! = 12` within-boundary H tie orders and solve the one-parameter minimax problem for `max_tau |L_tau+lambda B_tau|`, `lambda>=0`. Every case has minimum `1/144` only at `lambda=0`; the exact extreme-coordinate slopes are recorded. Four structured neutral product rules (`G2 x G2`, `G2 x G3`, `G3 x G2`, `G3 x G3`), with reversed lexicographic orientations, were also checked in `product_rule_certificate.txt`; none improves the current ledger. These are finite candidate checks, not a theorem over all neutral measures.

## Checks and artifacts

- `pair_kernel_exact.py` constructs both orientation polynomials from exact order-cell probabilities and writes `pair_kernel_formulas.txt`; the order probabilities sum to one exactly.
- `h_pair_certificate.py` verifies `P Q_H P=0`, all 24 neutral assignment sums, the parallel/cross diagonal limits, and the exact H seven coefficient `(-2+sqrt(3))/2`.
- `h_pair_full.py` produces the exact 24-pattern H table, including centered `B_tau`.
- `h_variant_search.py` checks all 12 H within-boundary orders against the current ledger; `h_symmetry_search.py` checks the dihedral images and available tie orders (52 cases total).
- `product_rule_candidates.py` checks the four small Gauss-rule product candidates and their four lexicographic reversals.
- The old C++ probe was compiled without changing its source and run at `a=30,60`; the corrected normalization and convergence agree with the exact kernel as stated above.

The report and all listed scripts/certificates are the only files changed for this task. No manuscript, validation, or git files were edited. The pair certificate is sufficient to reproduce the derivation; the finite checks do not establish a universal impossibility for arbitrary first-order-neutral measures. **Disposition for ssal12:** retain the current manuscript unchanged. This is a bounded mesoscopic resolution and a precise obstruction for the available H/product neutral rules, not an all-N improvement theorem. The partial-row `O(n^{5/2})` single-insertion remainder must be resolved separately before transferring the pair limit to every current row-completed size.

## Final identity hashes

The bound source/PDF identities remain unchanged:

```text
25a3f53638774edd6aa4f1df7362162bb567ade4a7b575f3f6d237606f90e197  main.pdf
43bb2ca400c07cf09a04288091903eaf8ae27901170ea9c72d7c2f5791706111  main.tex
b26abdd91cc9b1397de5755d6a2321771d36ea92dbb35831bdc88862b02a2892  sharp_four.tex
(report self-hash is recorded in the completion message below)
fa2a397b7447aaa9f59e5c06dd032480ff90f02660a5ad3c2292b7c4e3b8baae  pair_kernel_formulas.txt
8b8650972ee0aad1104bdce3ec7e74f4dcd605919801e428eeb869d065e49b90  h_pair_certificate.txt
646630ba15e2dc2aa42477a9dce45d0b0778654a37d19162991b2fbe6b821d3f  h_pair_full_certificate.txt
663c186c26807d2424c56ed0b9283ba8086b2d495310c29d6bfbeef9918f2c82  h_variant_certificate.txt
30a7e5cb5d5171ed08d39a281e2664ab9c3a810af7101435059a46bf12d8a242  product_rule_certificate.txt
798473865ee402df559e74da01687ce7c6c42d84d80cb2ed80b0ec0b21655cd5  h_symmetry_certificate.txt
```
