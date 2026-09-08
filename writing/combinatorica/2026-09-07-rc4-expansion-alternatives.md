# RC4 terminal expansion pass: alternatives, priority, and effective improvements

**Assessment date:** 2026-09-07 KST  
**Artifact reviewed:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc4/main.pdf`  
**Verified SHA-256:** `d369bd2cbc2d85bfa9712f9ba570fd2c25b8545596d8b1ee46986741870a2851`  
**PDF gate:** 30 pages, US letter, 11pt/one-inch submission format. `pdfinfo` reports 30 pages; the full `pdftotext -layout` extraction was read (30 form-feed pages, 115,193 characters). I also read `main.tex`, `sharp_four.tex`, `ARTIFACT.json`, and `SOURCE_README.txt` in the frozen RC4 directory. No manuscript/source or git files were changed; this memo and disposable diagnostics are the only outputs of this pass.

## Executive disposition

**Keep the current headline and do not delay submission for a broad expansion.** The defensible priority claim is the one already stated in RC4: one explicit family `Pi_N`, independent of `k` and available at every integer size, has simultaneous profile discrepancy `O_k(N^(k-1))` for every fixed `k`, matching the Beniamini--Lavee--Linial lower exponent. The all-size completion removes the logarithm from the Cooper/Sos interval-discrepancy route, but does so by a different collision-cancellation mechanism; it is not itself a classical low-discrepancy permutation.

The most valuable *new* extension would be an effective finite-size version of the separate four-point family `Sigma_N`, replacing its qualitative limit `delta_{Sigma_N,4}/N^3 -> 1/144` by a computable error term. That is a real strengthening but requires a quantitative midpoint-sum/Diophantine argument that RC4 does not currently contain. The safest low-cost improvement found here is a positive neutral five-point rule that reduces the odd-order padding from 33 to 29 points without changing the `1/144` limit. It is an engineering improvement, not a new venue-level theorem.

Low-discrepancy alternatives, a generic forcing-set angle, and a general positive-cubature program should not replace the current story. They either reproduce only the logarithmic baseline, are asymptotic rather than finite constructions, or require a new weighted-to-unweighted insertion argument.

## What is already genuinely new

RC4's central theorem (`main.tex`, Theorem 1.1 / clauses (i)--(iv)) gives
\[
  \delta_{\Pi_N,k}<\frac{14k^3}{3k!}N^{k-1}\qquad(2\le k\le N),
\]
for one explicit family and every `N`. Together with BLL's Theorems 6 and 7, this closes the fixed-`k` exponent question for every fixed `k >= 4`. The same theorem gives the stated absolute and relative growing-order ranges. The rectangle profile, mechanical-word completion, isolated-collision cancellation, and parity treatment explain why the construction works rather than merely asserting a computer-generated family.

The separate `sharp_four.tex` family is correctly qualified: its `1/144` statement is a limit and a completion-class lower bound, not a proof that the global minimax constant for `delta_4(N)` is `1/144`. The conclusion also correctly leaves global leading constants for `k >= 4` and relative balance beyond `k! k^3 = o(N)` open. Those qualifications should remain.

## 1. Low-discrepancy permutations

### Sourced baseline

The directly relevant sources are:

- J. N. Cooper, **Quasirandom permutations**, *J. Combin. Theory Ser. A* 106 (2004), 123--143, DOI [`10.1016/j.jcta.2004.01.006`](https://doi.org/10.1016/j.jcta.2004.01.006). In the checked primary PDF, Theorem 3.1 gives the asymptotic equivalence between interval balance, separability, and pattern-subsequence statistics; the proof of Proposition 3.4 tracks the finite error in the implication to `m`-subsequence counts.
- J. N. Cooper, **Quasirandom arithmetic permutations**, *J. Number Theory* 114 (2005), 153--169, DOI [`10.1016/j.jnt.2005.05.003`](https://doi.org/10.1016/j.jnt.2005.05.003). Proposition 2.3 gives the universal lower bound `D(sigma) = Omega(log n)` for interval discrepancy. Theorem 3.24 gives `D(beta_alpha) = O(log n)` for Sos permutations when the continued-fraction partial quotients of `alpha` are bounded in average; the golden-ratio choice in RC4 is in this class. Cooper also records H. Faure's stronger constants for generalized van der Corput permutations: H. Faure, **Good permutations for extreme discrepancy**, *J. Number Theory* 42 (1992), 47--56, PII [`0022314X9290107Z`](https://linkinghub.elsevier.com/retrieve/pii/0022314X9290107Z).

Thus `Theta(log N)` is the natural best possible order for the classical interval-discrepancy objective, up to constants. The Sós construction cited in RC4 supplies exactly the comparison `delta = O_k(N^(k-1) log N)` through the pattern-transfer bridge.

### Relation to `Pi_N`

RC4 does not need, and should not claim, that `Pi_N` has logarithmic interval discrepancy. Its proof instead uses the key-order construction (`main.tex`, equations (2)--(3)), exact colour cancellation through collision defect one (`main.tex`, Lemma `core-uniform`), and a mechanical partial row with prefix discrepancy `< 1` (`main.tex`, Lemmas `prefix` and `rank-balance`). Those are pattern-specific higher-order cancellations, not uniform balance of every interval rectangle.

As a bounded diagnostic, a direct implementation of the RC4 key orders gives ordinary non-wrapping interval discrepancy

| `N` | `D(Pi_N)` | `D(Pi_N)/sqrt(N)` |
|---:|---:|---:|
| 100 | 7.00 | 0.700 |
| 200 | 9.50 | 0.672 |
| 400 | 13.84 | 0.692 |
| 800 | 19.50 | 0.689 |

The script is disposable and lives at `/home/jihoon/tmp/tasks/ssal-rc4-alternatives/d_perm_diagnostic.py`; these values are a diagnostic, not a theorem or manuscript evidence. They reinforce the conceptual point: the log-free profile result is not a disguised claim of optimal interval discrepancy.

### Disposition

**Do not pursue a low-discrepancy replacement.** Any family with `D = O(log N)` fed only through Cooper's transfer still gives a logarithm. A genuine future advance would have to combine near-optimal interval discrepancy with the RC4-style cancellation, or prove a stronger pattern-sensitive transfer that bypasses the `D` lower bound. Neither is a small expansion, and neither is needed for the current priority claim.

## 2. Discrepancy-to-pattern transfer

### What the checked source actually supports

The RC4 introduction states, with citation to Cooper's Theorem 3.1 and the proof of Proposition 3.4, a finite baseline of the form
\[
  \delta_{\pi,k}\le C_k D(\pi)N^{k-1}.
\]
The source's Proposition 3.4 proof tracks an error `< (m+5) epsilon n^m` after assuming an interval discrepancy of order `epsilon n`; taking the full intervals gives the global pattern count, and replacing `n^m/m!` by `binom(n,m)/m!` costs only another `O_m(n^(m-1))` term. This is enough for the stated `C_k` baseline after absorbing constants.

There is one convention to state explicitly if this bridge is made self-contained: Cooper defines intervals in `Z_n`, so wrap-around intervals are allowed, whereas RC4's displayed `D(pi)` uses ordinary intervals in `[N]`. A cyclic interval is a union of at most two ordinary intervals on each axis, so the two discrepancy conventions differ by only an absolute factor. That factor is harmless inside `C_k`, but the manuscript should not present the displayed `C_k` estimate as a literal source theorem without either defining the cyclic convention or adding the conversion lemma.

The current RC4 locator itself is now appropriate: it cites **Theorem 3.1 and the proof of Proposition 3.4**, not the stale `Theorem 4.1/Proposition 4.4` locator mentioned in an older venue note. No citation repair is required for the current frozen source on this point.

### Disposition

**Optional exposition improvement, not a new advance.** If space permits, state a short finite transfer lemma with the interval convention and an explicit (even coarse) `C_k`. This makes the logarithmic comparator auditable and cleanly separates the Cooper baseline from the new cancellation proof. It does not change the priority claim and should not displace the main construction.

The forcing and permutation-limit sources in the current bibliography (Král'--Pikhurko, Chan et al., Crudele--Dukes--Noel, Kurečka, and Cooper--Dukes) remain background, not competing finite all-pattern constructions. Their asymptotic forcing identities cannot be substituted for RC4's all-size `ell_infty` profile bound.

## 3. Positive moment designs and insertion alternatives

### Current RC4 design

`sharp_four.tex`, equations (in the subsection **A cubic moment design**), uses 24 targeted insertions. With the cubic Bernstein vector
\[
 B(v)=(B_0(v),B_1(v),B_2(v),B_3(v))^{\mathsf T}
\]
and centering projection `P = I - 11^T/4`, the displayed positive root lists realize a moment matrix `Q` satisfying
\[
  P Q P=C/32.
\]
Consequently the insertion kernel in equation `interior-correction` has the desired pattern-dependent correction. For odd orders RC4 appends a neutral `G x G` rule with 9 points, where `G` is the three-point equal-weight cubic rule; this gives 33 total insertions. Theorem `sharp-four` then obtains the seven-pattern ledger with maximum `2/288 = 1/144`.

A positive-moment theorem is relevant but does not automatically improve this construction:

- C. Bayer and J. Teichmann, **The proof of Tchakaloff's Theorem**, arXiv:[math/0502473v2](https://arxiv.org/abs/math/0502473v2), DOI [`10.48550/arXiv.math/0502473`](https://doi.org/10.48550/arXiv.math/0502473). It gives positive cubature representations with support bounded by the dimension of the tested function space.
- J. Glaubitz, **Constructing Positive Interpolatory Cubature Formulas**, arXiv:[2009.11981v1](https://arxiv.org/abs/2009.11981v1), DOI [`10.48550/arXiv.2009.11981`](https://doi.org/10.48550/arXiv.2009.11981). Its abstract explicitly gives positive nodes and weights no larger in number than the function-space dimension and supplies a constructive procedure.
- J. Glaubitz, **Construction and application of provable positive and exact cubature formulas**, arXiv:[2108.02848v3](https://arxiv.org/abs/2108.02848v3), related DOI [`10.1093/imanum/drac017`](https://doi.org/10.1093/imanum/drac017).

Tchakaloff/Glaubitz applies to a positive lifted moment functional, not directly to RC4's signed centered matrix `C`. Even after a sparse positive representation is found, its weights may be irrational or non-integral. Actual point insertions have unit multiplicity, so a weighted cubature rule must either have rational weights that can be replicated with bounded integer multiplicities or be approximated with a controlled additional error. The current equal-weight root construction deliberately avoids that issue.

### A verified five-point neutral rule

There is, however, a small exact simplification of the odd neutral padding. Define
\[
 G_2=\left\{\frac12-\frac1{2\sqrt3},\frac12+\frac1{2\sqrt3}\right\},
 \qquad
 G_3=\left\{\frac12-\frac1{2\sqrt2},\frac12,\frac12+\frac1{2\sqrt2}\right\}.
\]
Direct Bernstein-moment calculation gives
\[
 \sum_{v\in G_2}B(v)=\frac12\mathbf 1,
 \qquad
 \sum_{v\in G_3}B(v)=\frac34\mathbf 1.
\]
Use the five insertion locations
\[
 H=\bigl(\{0\}\times G_2\bigr)\;\cup\;\bigl(\{1\}\times G_3\bigr).
\]
Their moment matrix is
\[
 Q_H=B(0)\left(\frac12\mathbf1^{\mathsf T}\right)
    +B(1)\left(\frac34\mathbf1^{\mathsf T}\right),
\]
so `Q_H P = 0` and hence `P Q_H P=0`. Since `|H|=5`, for every pattern `tau` the sum of RC4's insertion kernels is
\[
 \sum_{(u,v)\in H}K_\tau(u,v)
 =\frac1{36}\left(\frac12+\frac34\right)-\frac5{144}=0.
\]
The finite-padding lemma in `sharp_four.tex` allows insertion ranks anywhere in `[0,1]^2`, including the endpoints used here. Therefore the odd `Sigma_N` list can use the existing 24 targeted points plus these five neutral points: `m=29` instead of `m=33`. The parity condition still works because odd `N` minus odd `29` is even.

**Disposition:** this is an exact, low-risk finite construction improvement, but it does not change `1/144`, the completion-class lower bound, or the main `Pi_N` theorem. It is worth keeping as an optional small patch or appendix note if the authors want a cleaner all-size four-point implementation; it is not worth expanding the 30-page submission solely for this constant additive reduction. The possibility of reducing the 24 targeted atoms is substantially harder because equal integer multiplicities, positivity, and the specific centered matrix must all be preserved.

### General positive-design program

For a fixed `k`, a future program could solve a positive lift of the desired Bernstein moment correction and then sparsify it with positive cubature. This may reduce insertion counts or optimize the leading constant. It is not compatible for free with RC4's strongest uniformity claim: a design whose size grows with `k` would no longer be a single bounded-padding mechanism independent of `k`. It is a future fixed-`k` optimization problem, not a current priority advance.

## 4. Explicit convergence rates for `Sigma_N`

RC4's `sharp_four.tex` deliberately proves a qualitative result:

- the midpoint lemma (`midpoint-quadrature`, equations `midpoint-abel` and following) assumes `r/b -> lambda` with irrational `lambda` and proves `q_{k,t}(b,R_{1/2}) -> 0` by Weyl equidistribution;
- the dimension-search lemma proves only `a/b -> theta` and `r/b -> lambda`;
- the all-size theorem concludes `delta_{Sigma_N,4}/N^3 -> 1/144`.

No finite `epsilon_N`, no explicit threshold, and no `O(N^{-alpha})` rate is currently claimed. The proof does expose the route to one: equation `midpoint-abel` is an exact finite sum, and the insertion lemma's proof has uniform errors from `O_M(b^5)` boundary/slot effects and `O_M(N^2)` multi-insertion terms, which are of order at most `O(N^{-1/2})` after the `N^3` normalization once their constants are tracked. The unresolved part is an effective bound for the rational midpoint sum and the search error, not the existence of the limiting ledger.

A credible rate project would:

1. bound the finite Abel sum in terms of the reduced denominator `b/gcd(b,r)` (or use a quantitative discrepancy/Weyl estimate rather than qualitative Weyl's criterion);
2. make the `theta=1` dimension-search crossing argument quantitative; and
3. combine those bounds with the already uniform finite-padding estimates to output a computable `epsilon_N` in
   `delta_{Sigma_N,4}/N^3 <= 1/144 + epsilon_N`.

Because `lambda=3-sqrt(5)` is a quadratic irrational with bounded continued-fraction partial quotients, Cooper's quantitative arithmetic-permutation results are a useful model, but they do not by themselves bound RC4's rational row sum: the selected `r/b` can have a nontrivial gcd and the relevant test function is a polynomially weighted midpoint selector. A restriction to reduced fractions or continued-fraction denominators would need a new every-`E` existence proof.

**Disposition:** this is the highest-value genuine expansion if an additional theorem is desired. It makes the optional four-point result practically verifiable at finite sizes and would distinguish the asymptotic `1/144` construction from a limit-only statement. It is medium/high effort and must not be advertised as already implied by the current convergence proof. Keep the current theorem unchanged unless the quantitative lemma is independently proved.

## 5. Stronger practical all-size consequences

### Consequences already implied by RC4

The paper already contains the main finite information:

- the refined even-order coefficient `C_{rho_E}(k)` and the exact `rho_E=b/a` dependence (`main.tex`, equations `C-rho` and `refined-even`);
- the odd one-point recurrence and explicit padding bounds (`main.tex`, Lemma `one-point-padding`, equations `padding-coarse` and `padding-sharp`);
- the asymptotic `14/3 + O(1/k+k^2/N)` coefficient (`growing-pattern-coefficient`);
- the absolute density bound `7k^3/N` and relative condition `k!k^3=o(N)`.

A tolerance-form corollary would be useful for readers but is algebra only, not a new result:
\[
 N\ge \max\{2k^2+1,7k^3/\varepsilon\}
 \implies
 \left|\frac{\#_\tau(\Pi_N)}{\binom Nk}-\frac1{k!}\right|<\varepsilon,
\]
and
\[
 N\ge \max\{2k^2+1,7k!k^3/\varepsilon\}
 \implies
 \left|\frac{k!\#_\tau(\Pi_N)}{\binom Nk}-1\right|<\varepsilon.
\]
Likewise, replacing an error bound by `min(1,7k^3/N)` or by the trivial `delta <= (1-1/k!) binom(N,k)` is only a cap, not a mathematical advance.

### Genuine usability additions

Two short practical additions would be defensible if space is available:

- state generation cost: the key-order construction can be generated using `O(N)` stored points and two `O(N log N)` sorts; the `Sigma_N` dimension search tests `O(B^(2/3)) = O(N^(1/3))` candidate widths before the same sort step;
- give a finite-certificate recipe for `Sigma_N`: compute the exact rational row sum `q_{4,t}(b,R)`, the finite moment matrix of the insertion list, and the explicit residual terms in the padding lemma. This would not be a rate theorem, but it would make each requested size auditable.

The five-point neutral rule above is the only concrete construction-level improvement found that is exact and immediately compatible with the existing finite-padding lemma.

## Priority-ranked action list

1. **Preserve the current headline (mandatory):** BLL exponent closure; one `k`-independent family; every size; log-free `O_k(N^(k-1))`. This is the true advance and is already present.
2. **If adding one theorem (optional, highest value):** prove an effective finite convergence bound for `Sigma_N` using the exact midpoint Abel sum and a quantitative denominator/search estimate. Do not add a rate claim without that proof.
3. **If making a low-risk construction patch (optional):** replace the odd 9-point neutral `G x G` rule by the exact five-point `H` rule, giving 29 rather than 33 total insertions. This improves finite engineering only.
4. **If improving exposition (optional):** state the finite Cooper transfer lemma with cyclic/non-cyclic interval conversion and an explicit coarse constant. This is auditability, not novelty.
5. **Do not expand toward:** a new low-discrepancy permutation family, a forcing-set theorem, a claim of global `1/144` optimality, or a general positive-cubature theorem. Each is either already covered by the cited literature, only a future program, or materially changes the proof burden.

## Exact source ledger

### Frozen local artifact and reused evidence

- RC4 PDF: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc4/main.pdf`, SHA-256 above, 30 pages.
- RC4 source: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-rc4/main.tex` and `sharp_four.tex`; especially Theorem `thm:main`, Lemmas `jitter`, `prefix`, `rank-balance`, `midpoint-quadrature`, `dimension-search`, `finite-padding`, and Theorem `sharp-four`.
- Existing priority evidence reused: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-07-venue-novelty.md`.
- Checked local primary extracts: `/home/jihoon/tmp/tasks/paper-review-20260907/ssal-venue/bll_pdf.md`, `cooper_jcta_pdf.md`, and `cooper_arith_arxiv.md`; the original primary PDFs are in the same task directory.

### External primary sources

- Beniamini, Lavee, Linial, **How balanced can permutations be?**, *Combinatorica* 45 (2025), Article 9, DOI [`10.1007/s00493-024-00127-x`](https://doi.org/10.1007/s00493-024-00127-x), arXiv:[2306.16954](https://arxiv.org/abs/2306.16954). Relevant locators: Theorems 6, 7, and 8.
- Cooper, **Quasirandom permutations**, *JCTA* 106 (2004), 123--143, DOI [`10.1016/j.jcta.2004.01.006`](https://doi.org/10.1016/j.jcta.2004.01.006). Relevant locators: Theorem 3.1 and Proposition 3.4 proof.
- Cooper, **Quasirandom arithmetic permutations**, *JNT* 114 (2005), 153--169, DOI [`10.1016/j.jnt.2005.05.003`](https://doi.org/10.1016/j.jnt.2005.05.003). Relevant locators: Proposition 2.3, Theorem 3.24, Corollary 3.25, and Proposition 3.26.
- Faure, **Good permutations for extreme discrepancy**, *JNT* 42 (1992), 47--56, PII [`0022314X9290107Z`](https://linkinghub.elsevier.com/retrieve/pii/0022314X9290107Z). Cited by Cooper for generalized van der Corput discrepancy constants.
- Bayer--Teichmann, **The proof of Tchakaloff's Theorem**, arXiv:[math/0502473v2](https://arxiv.org/abs/math/0502473v2), DOI [`10.48550/arXiv.math/0502473`](https://doi.org/10.48550/arXiv.math/0502473).
- Glaubitz, **Constructing Positive Interpolatory Cubature Formulas**, arXiv:[2009.11981v1](https://arxiv.org/abs/2009.11981v1), DOI [`10.48550/arXiv.2009.11981`](https://doi.org/10.48550/arXiv.2009.11981).
- Glaubitz, **Construction and application of provable positive and exact cubature formulas**, arXiv:[2108.02848v3](https://arxiv.org/abs/2108.02848v3), related DOI [`10.1093/imanum/drac017`](https://doi.org/10.1093/imanum/drac017).

**Bottom line:** no decision-changing prior construction was found that weakens RC4's central priority claim. The real optional expansion is an effective finite `Sigma_N` rate; the exact five-point neutral design is a useful but non-headline simplification; the low-discrepancy and positive-cubature literatures do not supersede the current all-size pattern-cancellation result.
