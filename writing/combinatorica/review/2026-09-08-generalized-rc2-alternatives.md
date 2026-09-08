# Generalized RC2 alternatives pass — final report

## Artifact and coverage

- **Frozen artifact:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc2/main.pdf`
- **PDF:** 30 pages; SHA-256 `095cc3b35a28b10b7a8ef88f04a0117a7ca7e10e7a32d3ae703d88b1305dac13`.
- **Full read:** `pdftotext -layout` extraction was read from line 1 through line 1834, including the introduction, universal construction, boundary proof, exact rectangle formula, local defect-two formula, all fixed-k insertion sections, declarations, and references. Relevant source passages in `main.tex` and `sharp_four.tex` were also checked. The frozen source/PDF/validation bundle was not modified.
- **Scratch evidence:** `/home/jihoon/tmp/tasks/ssal-gen2-alternatives/sigma_scan.cpp` contains an exact four-pattern enumeration for a cellwise two-sheet orientation variant; it is disposable task material only.

## Parent reconciliation

The parent corrected the report's overextension from uniformly bounded-prefix rows to arbitrary growing-prefix rows; no such universal obstruction was proved by this pass. The sharpened fixed-k coefficient was algebraically checked and is strict only for k>=3. These are report corrections, not edits to the frozen paper. The low-cost corollary is accepted for the writable successor, alongside the separately recovered exact k=6 aspect optimum; hence this report is not a terminal gate on that successor.

## Bottom line

No qualitatively distinct construction was found that is both evidence-backed and ready to replace or materially strengthen the published results. The current paper already contains the strongest supported universal statement in the checked scope: an explicit, k-independent, all-size family, together with the sharper `14/3+o(1)` growing-k prefactor in its later corollary. The fixed-k theorem is correctly scoped to a prescribed aspect and the bounded-prefix, bounded-insertion completion class.

The best low-cost publication improvement is a sharper fixed-k coefficient corollary obtained from a recurrence already proved in the paper; it does not use additive-LP parameter optimization. A second low-cost improvement is one sentence making the Seymour--Zaslavsky/design precursor boundary explicit. Neither changes the main construction or the `1/144` four-pattern result. No effective numerical bound for the nonconstructive insertion number `M_{k,theta}` is supported by the present proof without a new quantitative inverse-function argument.

## 1. What the current paper already rules out structurally

The paper has three distinct layers, and keeping them separate is important.

1. The universal family `Pi_N` uses the two-sheet key construction over a near-square rectangle plus one mechanically balanced partial row. The exact cancellation lemma handles defect zero and defect one; only interacting defect-two configurations and the controlled boundary remain in the bound. This is a construction theorem, not an optimization over arbitrary permutations.
2. The exact rectangle formula gives the leading vector `h_{k,tau}(theta)`. The fixed-aspect insertion expansion says that a bounded list of point insertions changes the leading vector by a centered Bernstein moment matrix, equivalently an assignment sum `A_D(tau)=sum_i D_{i,tau(i)}`. The partial-row leading term is also an assignment-type row correction.
3. Theorem 8.7 optimizes only this displayed completion class. Its converse is exactly why a new bounded-insertion interpretation cannot silently be advertised as a global optimum.

The most consequential fact for alternative mechanisms is Lemma 8.5: with at most a fixed number `M` of insertions, configurations containing two inserted points are `O_{k,M}(n^{k-2})`, while the one-insertion configurations are the Bernstein outer-product terms that produce `A_D`. Hence a bounded number of insertions cannot create a new nonseparable correction at the `N^{k-1}` scale. This is an exact consequence of the paper's expansion, not a heuristic.

After cancellation of the linear moment term, a genuinely pair-interaction insertion mechanism would need roughly `m^2 n^{k-2}` configurations to reach `n^{k-1}`, so `m` of order `sqrt(n)` is the natural threshold. That is a mesoscopic/unbounded-insertion problem, outside Theorem 8.7 and outside the current explicit family.

## 2. Alternative construction interpretations

### A. Reinterpret the existing geometry

**Disposition: no new result.** The paper's geometric interpretation is already the right one: `ES^{+-}(a,b)` is the Beniamini--Lavee--Linial two-sided Erdős--Szekeres order (up to color naming), and the new contribution is the all-size partial-row completion and its cancellation analysis. The introduction already says that the complete rectangle and the lower bound are inherited from BLL and that the all-size completion is new.

BLL's primary arXiv record describes the same boundary accurately: their lower bound is `Omega_n(n^{k-1})` for `k>=4`, and the bound is matched by an Erdős--Szekeres construction for `k=4`. The present paper should not recast the BLL core as a new geometric object. Its exact rectangle formula and the printed-coefficient correction are enough to make the present contribution clear.

**Optional wording only:** retain or slightly strengthen the existing sentence that the core is inherited while the mechanical-row completion, all-size theorem, and fixed-k realization are new. No alternative interpretation is needed.

### B. Change the cell set rather than the tie rule

A nonrectangular finite cell set `F` is not ruled out by the current theorems. The paper's independent-jitter transfer gives a useful diagnostic: the leading collision bound depends on row-degree and column-degree moments `R_3`, `C_3`, the mixed moment `M_{11}`, and repeated-cell terms. A near-square rectangle already has essentially equal row and column degrees, so simple degree smoothing has no obvious room to improve the upper-bound ingredients; a sparse or irregular shape would need a new exact leading-profile calculation, not just the existing jitter estimate.

**Disposition:** credible research direction, not a supportable manuscript revision. The missing step is an analogue of the exact composition formula and the defect-two vector for the proposed nonrectangular family, followed by an all-size boundary completion. No evidence in this pass establishes a lower leading constant.

### C. Cell-dependent orientation: a concrete exploratory test

A more specific variation keeps two points per cell but lets the `Y`-tie orientation vary by cell. At a cell `(x,y)`, use the key-level orders

`K_X=(x,-c y,c)`,

`K_Y=(y,sigma(x,y)c x,c)`, with `c in {+1,-1}`.

The paper uses `sigma=+1` everywhere. A balanced checkerboard or periodic `sigma` can reduce the mixed-wedge contribution at small sizes, so this is a genuine nonseparable old-geometry mechanism rather than additive insertion optimization.

I enumerated all 4-pattern counts exactly for square cores with `m=2,...,8` for the constant, checkerboard, and two periodic choices. Selected values of `delta/N^3` were:

| `m` (`N=2m^2`) | constant `sigma=+1` | checkerboard | period-4 choice |
|---:|---:|---:|---:|
| 2 (`8`) | 0.009928 | 0.017741 | 0.017741 |
| 4 (`32`) | 0.013987 | 0.009939 | 0.010203 |
| 6 (`72`) | 0.015824 | 0.009114 | 0.009869 |
| 8 (`128`) | 0.016489 | 0.009333 | 0.010455 |

The constant-orientation values trend toward the paper's exact square-core coefficient `5/288` (approximately `0.017361`). The tested periodic variants are lower at these sizes but remain above the explicit completed-family constant `1/144` (approximately `0.006944), and no asymptotic formula or partial-row analysis was established. Small irregular cellwise choices can produce transiently smaller finite values, but they do not constitute a scalable family.

**Disposition:** retain as an optional research lead, not as a claimed improvement. To become publishable it would need (i) a uniform leading-vector formula for the orientation field, (ii) a scalable low-discrepancy orientation pattern, (iii) partial-row and odd-size control, and (iv) a comparison against the four-pattern contrast. The finite scan is evidence of a mechanism worth studying, not evidence of a better asymptotic constant.

## 3. Boundary mechanisms

### A. One partial row

**Disposition: no improvement for the four-pattern target within this mechanism.** Proposition 8.2 shows that the leading pattern-dependent boundary term for one partial row depends only on the final value `tau(k)`. Thus its leading vector is a last-row assignment correction. It can be absorbed by the same assignment space used in Theorem 8.7.

More strongly, the four-pattern contrast

`C_4(z) = -z_1243 + z_1423 + z_3241 - z_3421`

annihilates every assignment correction. It also annihilates the one-row boundary term because the four patterns have the same final-value multiplicities. The paper computes `C_4(h(theta))=8/3` for every fixed aspect; after the core normalization and division by the contrast `l^1` norm, this gives the lower bound `1/144`. Therefore changing the selector inside the uniformly bounded-prefix one-row completion class cannot beat the `1/144` four-pattern constant; the selector need not be the particular mechanical word. This conclusion does not extend the proposition to rows with growing prefix discrepancy.

This is an exact scoped obstruction, not a statement about all possible shapes with several boundary pieces.

### B. Growing-prefix or block rows

The prior exact disposition of the tested 16-block Thue--Morse row remains valid: its prefix discrepancy is linear (`b/32`), so it is outside the bounded-prefix class, and the exact limit is `1277/73728` for the four-pattern normalized discrepancy, strictly larger than `1/144`. This rules out that row, not every macroscopic boundary profile.

A row with macroscopic density variation is outside the hypotheses used to reduce the row effect to an assignment term: the density-replacement errors for boundary configurations need not remain lower order. No arbitrary-growing-prefix-row obstruction was established in this pass. Several partial rows or a genuinely two-dimensional boundary also need a new leading-profile analysis, not a drop-in use of the present proposition.

### C. Natural mesoscopic direction

The previously tested grouped `H` mesoscopic direction is already dispositioned and should not be reopened as a manuscript alternative. Its exact continuum pair kernel is usable, but its normalized four-pattern dual contraction is

`(15+4 sqrt(3)-12 sqrt(2))/96 > 0`.

Consequently, for nonnegative strength `beta`, even after arbitrary additive reoptimization, the tested direction has lower bound

`1/144 + beta(15+4 sqrt(3)-12 sqrt(2))/96`.

This does not rule out all mesoscopic measures, but it rules out the tested direction as a material gain. The earlier exact single-insertion argument that omitted coordinate collisions is not usable; no claim based on it enters this report or the paper.

## 4. Sharper uniform-k statements

The paper already contains more than the headline `14k^3/(3k!)` bound. Equation (C-rho) gives an explicit finite coefficient `C_rho(k)`, the refined even-order estimate retains the clean boundary subtraction, and the growing-pattern corollary states

`(14/3 + O(1/k+k^2/N)) k^3/N`

for `k -> infinity` and `k=o(sqrt(N))`. Thus there is no supportable new growing-k regime to add in this pass. The existing `k=o(N^{1/3})` absolute-balance consequence and `k! k^3=o(N)` relative-balance consequence are consistent with that bound.

There is, however, a low-cost sharper fixed-k corollary hidden in an already proved lemma. The paper proves the sharp padding recurrence

`delta_{pi^+,k} <= delta_{pi,k}+delta_{pi,k-1}+(k-1)/k! * binom(M,k-1)`,

but the final odd-order estimate uses the coarser range bound. For fixed `k`, the even construction has leading coefficient

`C_1(k) - beta_k/(k-1)!`, where `beta_k=1-1/k!`,

and `delta_{Pi_M,k-1}=O_k(M^{k-2})`. Applying the sharp recurrence to the odd order therefore gives the derived all-size bound

`limsup_N delta_{Pi_N,k}/N^{k-1}
 <= C_1(k) - beta_k/(k-1)! + (k-1)/(k!(k-1)!).`

This equals `C_1(k)-1/(k-1)!+1/((k-1)!)^2`, strictly sharper for `k>=3` and equal for `k=2`, and uses no LP parameter optimization or new construction. It is the strongest concrete publication improvement found in this pass. It can be added as a short corollary or remark if the authors want a sharper fixed-k description; it is optional because it does not change the exponent, the universal theorem's headline, or the `k=4` constant.

## 5. Effective realization bound for `M_{k,theta}`

**Disposition: no effective bound established here.** Lemma 8.6 proves existence by:

1. constructing equal-weight one-dimensional Bernstein rules near a Gauss rule;
2. taking a product neutral rule;
3. using surjectivity of the centered moment-map derivative;
4. applying a local inverse and concatenating copies to cover a compact target set.

The proof does not give a numerical radius for the local inverse, a lower singular-value bound for the Jacobian, or an explicit threshold for the equal-weight quadrature construction. Consequently the resulting even list size and odd neutral list size, and hence `M_{k,theta}`, are finite but non-effective as stated.

An effective version is plausible in principle for fixed `k` and fixed `theta`, but it would require a new quantitative appendix: explicit Gauss-node separation and weight bounds, a lower bound on the relevant Vandermonde/Jacobian singular value, a bound on second derivatives on an interior box, and an explicit compact bound for the target matrices (including the row term). That is a technical new result, not a safe editorial inference from the current proof. Do not replace “nonconstructive” by “effective,” “computable,” or a claimed polynomial/exponential bound without that work.

The paper already cites Seymour--Zaslavsky [14] at the moment-realization lemma. The primary publication synopsis supports its role as a general equal-weight averaging/design precursor, but not the specialized finite-permutation insertion theorem. The current attribution is sufficient; the only useful change would be one sentence explicitly saying that the product Bernstein right inverse, compact centered realization, slot handling, and odd padding are specialized to this paper.

## 6. Related-work decisions that affect these alternatives

- **Beniamini--Lavee--Linial:** primary source establishes the no-exact-balance obstruction/lower bound and the Erdős--Szekeres `k=4` matching construction. The present work should continue to identify the complete two-sheet rectangle as inherited and the arbitrary-size mechanical-row completion and general fixed-k realization as new. No competing construction claim was found.
- **Cooper 2004/2005:** the existing role as the interval-discrepancy transfer and the all-size logarithmic benchmark is correct. An alternative construction would need to beat that benchmark without reintroducing logarithmic discrepancy; none of the tested mechanisms does so.
- **Cooper--Dukes:** their fuzzy-permutation-matrix identities are algebraic rational combinations, including mixed pattern lengths, not one finite permutation with an `N^{k-1}` profile bound or bounded unit insertions. The current introduction draws this boundary correctly; it can be repeated once near the fixed-k theorem but should not be expanded into a priority claim.
- **Garbe et al.:** the feasible-region/dimension result is a permuton local-independence statement, not a finite integer-permutation realization or an effective bound for `M_{k,theta}`. It does not supply the missing quantitative inverse argument.
- **Seymour--Zaslavsky:** relevant classical averaging/design context, already cited as [14]. It should not be described as proving the displayed bounded-insertion theorem.

## Exact facts versus conjectural leads

**Exact facts used in the disposition:**

- PDF page count and hash above; all 30 pages were read.
- The bounded-insertion expansion has additive assignment leading terms and `O(n^{k-2})` multi-insertion terms for fixed insertion count.
- The one-row boundary leading term is last-value/assignment type.
- The four-pattern contrast gives `1/144` against that class at every fixed aspect.
- The exact 16-block row coefficient is `1277/73728 > 1/144`.
- The tested natural mesoscopic direction has the positive four-pattern lower-bound contraction quoted above.
- The sharp odd-padding recurrence yields the displayed optional fixed-k corollary.
- The cellwise-orientation numbers in the table are exact finite enumerations from the scratch program, not asymptotic claims.

**Conjectural or unresolved leads, not manuscript claims:**

- A low-discrepancy cellwise orientation field or a nonrectangular two-dimensional cell set might change the defect-two vector.
- Mesoscopic insertion clouds with `m` around `sqrt(N)` might create nonseparable leading interactions after their linear moments are neutralized.
- A quantitative version of the moment-map inverse might produce an effective `M_{k,theta}`.

None of these was promoted to a required revision because no one has a proved asymptotic gain, all-size construction, or scoped lower/upper comparison in this pass.

## Recommended action

1. **Optional, strongest low-risk revision:** add the sharper fixed-k limsup corollary from the sharp padding recurrence, and/or promote the existing explicit `C_rho(k)` refined bound in the theorem summary.
2. **Optional framing revision:** add one sentence near Lemma 8.6 delimiting Seymour--Zaslavsky as a general averaging precursor rather than the present insertion theorem; retain the existing boundaries for BLL, Cooper--Dukes, and Garbe et al.
3. **Do not add:** a global optimality claim, an effective `M_{k,theta}` claim, a new cellwise-orientation family, a general mesoscopic cancellation claim, or a stronger growing-k regime.

**Final disposition:** no supportable qualitatively distinct construction or nonseparable/boundary revision found by this pass. The sharpened odd-padding corollary is a concrete optional result improvement; otherwise the frozen paper's current scope and open-problem boundary should be preserved.
