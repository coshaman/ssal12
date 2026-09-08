# Fresh editorial and auditability review

**Artifact reviewed:** `2026-09-07-rc3`  
**Manuscript:** *Near-Balanced Permutations at Every Size*  
**Inputs read:** `main.tex` (1,735 lines), `sharp_four.tex` (601 lines), `SOURCE_README.txt`, `ARTIFACT.json`, and all 30 rendered PDF pages.  
**Review boundary:** editorial, logical-flow, auditability, scope, references, and production review. I did not run mathematical enumeration or independently certify every finite combinatorial identity; that remains the role of a technical referee.

## Artifact and build verification

- `main.pdf` is **30 pages**, US letter (`612 x 792 pt`), unencrypted, with embedded fonts.
- The supplied PDF SHA-256 is verified exactly:

  ```text
  a5d90f58025a37806a7317df15d3327b115e839ad4544f9d1fa3e702a7eda2bd  main.pdf
  ```

- The source hashes recorded in `ARTIFACT.json` also match the reviewed files:

  ```text
  61ee97b289b8d50f3127bac8b6c4e7b1ed1ddaa16f9049bfd2defe4ce38a87ca  main.tex
  39ac4fd1809573228e18d32ad1d8eec537727c0e1ec70be9a373271b425ffd34  sharp_four.tex
  39d7369456dfdc9862d9240661231752d07d6d9673c3de5180be3f4dca2acce6  SOURCE_README.txt
  6c83389afbf6f91b6eb97fc52e629cb1beeaf560e243bb2b8d0a1f12f5f21567  ARTIFACT.json
  ```

- In an isolated disposable build directory, the README command
  (`TZ=UTC SOURCE_DATE_EPOCH=1788307200 FORCE_SOURCE_DATE=1 latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`) reproduced the same PDF byte-for-byte and the same SHA-256. The source candidate was not modified.
- The final two-pass LaTeX build has no unresolved citations or cross-references and no `Overfull \\hbox` or `Underfull \\hbox` diagnostics. The bibliography is manual but resolves correctly.
- The source explicitly requests 11pt, letterpaper, and one-inch geometry. The rendered page size and visual margins agree with that specification. It uses the standard `article` class rather than a Combinatorica house class; this is not a defect under the stated 11pt/letter/one-inch constraint, but the journal's current submission template should be checked separately if one is required.

## Editorial verdict

**Recommendation: revise before submission; not a rejection.** The manuscript has a coherent central argument, a clear all-size construction, a reproducible frozen package, and unusually good explicit scope statements. I found no confirmed fatal editorial or logical-flow defect in this pass. It is not yet at a fully closed auditability standard because several finite certificates and the algebraic insertion design are compressed into assertions that a reader can reconstruct but cannot audit as quickly as the main theorems warrant. There are also two small but real page-break defects.

The needed work is repairable. After the repairs below, the paper should be suitable for a technical mathematical referee; this review does **not** certify the correctness of the combinatorial identities, the cubic-root sign claims, or the published-coefficient correction.

## What the paper establishes, and what it does not

The hierarchy of claims is basically correct and should be preserved:

1. **Global all-size construction:** Theorem 1.1 constructs one explicit family `(Pi_N)` for every `N` and every `2 <= k <= N`, independent of `k`, with the displayed `14 k^3/(3 k!) N^(k-1)` bound. Combined with the cited fixed-`k` lower bound, this closes the fixed-`k` exponent question, not the sharp constant question.
2. **Additional exact core results:** Section 7 and Remark 7.5 give an exact binomial-basis formula for complete two-sheet rectangles, a local defect-two formula, fixed-aspect asymptotics, and the square-aspect conclusion for `k >= 5`. These are explicitly restricted to complete two-sheet rectangles and fixed aspect.
3. **Four-point improvement:** Theorem 8.6 gives an explicit separate family `(Sigma_N)` with
   `lim delta_(Sigma_N,4)/N^3 = 1/144`, and therefore only the global upper bound
   `limsup delta_4(N)/N^3 <= 1/144`.
4. **Scoped optimality:** The converse in Theorem 8.6 is only for a fixed-aspect two-sheet row-completion class with bounded prefix discrepancy and a bounded number of point insertions. It is not a lower bound over all permutations and does not prove that `1/144` is the global sharp constant.

The manuscript itself states these boundaries in several places, including the introduction, the Section 8 opening, Theorem 8.6, and the concluding remarks. The mathematical scope is therefore substantially honest. The remaining issue is proximity: the abstract and the Section 8 heading place the strong phrase “optimal” or the `1/144` number close enough to broad four-point language that a fast reader could overread it. The qualification should be placed directly beside the first `1/144` claim in the abstract and in the Section 8 heading/first paragraph.

The **24/33 insertions are genuinely explicit**, not empirical data: the 24 even-order points are specified by rational grid locations and three roots in explicitly isolating intervals for each cubic; the odd case adds the nine-point neutral rule, giving 33. The finite dimension search has a deterministic interval, an exact distance objective, and a smallest-minimizer tie rule. The construction is mathematically explicit even though it is not presented as executable code.

## Logical flow and theorem accessibility

### Strengths

- The introduction defines standardization, pattern counts, the profile discrepancy, and the optimization target before stating the main theorem.
- Sections 2–6 have a sensible dependency order: construction, mechanical-row balance, core cancellation, boundary completion, then odd-order padding. The main theorem is not made dependent on the later aspect and insertion analysis.
- The proof strategy is visible: collision-free and isolated same-axis classes are uniform; only interacting collisions and the boundary require estimates. Figure 1 supports this explanation rather than replacing it.
- The exact rectangular-profile theorem provides a second, finite description of the core rather than asking the reader to trust the asymptotic collision argument.
- The manuscript repeatedly distinguishes absolute count discrepancy from density discrepancy and states the regimes for growing `k`. The fixed-`k` meaning of `Theta_k` is clear.

### Required auditability repairs

1. **Split or restructure Theorem 1.1.** It currently combines the all-size count bound, the fixed-`k` consequence, an absolute density estimate, and a relative density consequence. This is mathematically economical but difficult to cite and read. Keep the first statement as the main theorem and move the two density statements into named corollaries, or at least label the claims within the theorem. This is especially useful because the first conclusion is global in `N`, while the density statements have additional size hypotheses.

2. **Expand the constant audit in the even-order proof.** The proof from the definitions of `C_rho(k)` through the `14/3` normalization is correct-looking and well organized, but the phrase “the theorem's bound follows by elementary normalization” is too compressed for the central quantitative theorem. Add a short contribution table listing the clean core, clean boundary, two-partial-point class, shared-`y` class, and odd-padding reserve, with each normalized coefficient before the final inequality. This would let a reader check the constant without reverse-engineering equations (10)–(11).

3. **Define the scoped completion class in Theorem 8.6 before using it.** “A sequence of two-sheet row completions satisfying Proposition 8.2” is understandable after reading Section 8, but it should explicitly say that the aspect `theta` is fixed, the prefix-discrepancy constant is uniform, and the number of inserted points is bounded independently of `N`. This is what the contrast proof actually uses and what “class-optimal” means.

4. **Explain the choice `lambda = 3 - sqrt(5)` in the construction of `Sigma_N`.** The proof only needs an irrational limiting row density for the midpoint quadrature; the leading vector is independent of that density after the row term is killed. Using the earlier aspect constant is harmless, but currently looks as if the nonsquare complete-rectangle aspect is required for the `1/144` result. Add one sentence saying that this is a convenient fixed irrational choice and that any irrational `lambda` in `(0,1)` would serve.

5. **Make the finite algebraic certificate more directly auditable.** The insertion design says that the signs of each cubic at six rational endpoints are `-,+,+,-,-,+`, but does not display the exact sign values or a small per-row sign table. Add that table (exact rational numerators are sufficient). Also state explicitly that the roots in `V_i` are ordered increasingly before the 24 locations are listed. The source says “increasing root,” but making this part of the definition avoids any ambiguity.

6. **Strengthen the finite-ledger presentation.** The `A_m` witness in Proposition 7.3 gives a useful inverse-position table, a complete interval ledger for nonzero `H_i V_i`, and one worked row, then says that the other rows follow by the same substitution. That is adequate as a proof outline but not maximally auditable. Add either the three analogous rows or a compact residue-class table showing the endpoint coverage. Likewise, state explicitly in the Section 8 proof that the final 24-pattern ledger has multiplicities summing to 24 and weighted sum zero; the table makes this check possible, but one sentence would make the centering audit immediate.

7. **Provide a small exact verification supplement if the journal permits.** No code is needed to define the construction, and the displayed matrices/ledgers are valuable. Nevertheless, the claims about the `k=5,...,10` witnesses, the 24-pattern classes, the cubic signs, and the finite `m=2,3,4` cross-checks would be much easier to reproduce with a short exact-arithmetic script or an appendix listing the generated tables. This is an auditability recommendation rather than a substitute for proof; floating-point output should not be the certificate.

### Accessibility improvements that are not mathematical gaps

- The notation load becomes high in Sections 4, 7, and 8: `r` is a row remainder, `r_x` is a degree, `c` is a colour, `C` is also used for a matrix, and `M` has several roles. A one-page notation table or a short notation paragraph before Section 7 would reduce friction.
- The introduction could give a two-sentence roadmap saying explicitly that Sections 2–6 prove only the universal family, while Sections 7–8 are independent structural/asymptotic refinements. It already says this, but the distinction is easy to miss in the long “Further results and scope” paragraph.
- The phrase “all-size four-point constant” in the Section 8 theorem title can be read as a global constant. A title such as “Four-point constant for bounded-padding completions” would be safer.

## Finite ledgers and exact claims

The manuscript does more than many papers to expose its finite checks:

- The complete rectangle is encoded by the exact composition/colour-word formula (15), so the `w_tau(alpha,beta)` definition is a finite, non-numerical certificate.
- Lemma 7.2 reduces the leading coefficient to the local statistics `T_x`, `T_y`, and `sum H_i V_i`; the five defect-two types are tabulated.
- The `k=4` square table accounts for all 24 patterns in classes of sizes `1+3+9+3+6+2=24`, and the exact formulas for the extremal patterns give finite cross-checks.
- The Section 8 moment calculation displays `D`, `A`, and `C`, gives the exact matrix identity, and ends with a complete 24-pattern ledger for `288 L_tau`. This is a strong audit trail.

The remaining weakness is not absence of a ledger but uneven completeness: the A_m construction and the cubic sign assertions use phrases such as “the same substitution” and “the signs are” where a small exact table would remove the only real trust step. Those additions should be treated as necessary for a paper that advertises explicit finite constructions and correction of a published coefficient.

## References and scholarly framing

- All 13 bibliography entries are used and resolve in the final build. The source gives DOI links for published papers and arXiv identifiers for preprints.
- The cited locations are consistently specific (`Theorems 6 and 7`, `Definition 5.6`, `Theorem 8`, etc.). The supplied primary-literature and metadata checks are taken as the authority here; I did not perform an unbounded web search.
- The comparison with Beniamini–Lavee–Linial is responsibly separated from the proof of the new upper bounds: the manuscript says its claims do not rely on the printed coefficient. Because it challenges a published numerical coefficient, retain the exact finite formulas and cross-checks, and use cautious wording such as “the coefficient printed in [1]” rather than implying a published theorem is globally invalid before independent confirmation.
- The bibliography is readable and fits on page 30. The `\small` setting is conventional for a 30-page mathematical article. Any conversion to the journal's official style may alter reference punctuation or author formatting, but no missing-reference defect was found.

## Typography and actual PDF layout

The PDF is within the stated production envelope: 30 pages exactly, letter size, one-inch geometry, embedded fonts, no clipping, no visible margin violations, and no final-build overfull/underfull diagnostics. The figure on page 4 is a simple line drawing but is legible at print size; its caption explains the symbols and the role of the cancellation hierarchy. The dense tables and equations on pages 14–17 and 28–29 remain readable at normal print size.

Two visible layout repairs should be made:

1. **Pages 14–15:** page 14 ends with “If they coincide at `i`, there are only two,” while page 15 begins with the orphaned word “possibilities:” above the two-row table. Keep that sentence and table together, or move the entire transition to page 15. This is a real production defect, not merely a taste preference.
2. **Page 21:** the Section 8 heading breaks as “four-point pat- / terns.” Shorten the heading or prevent the hyphenated break. The section title is important for scope, so a clean one-line or intentional two-line heading is preferable.

The following are preferences, not blockers: reducing the density of the first theorem statement, adding a little more whitespace around the Section 7 tables, and replacing the long Section 8 title with a scoped title. The page-1 abstract and affiliation block are dense but not defective; page 30's declarations and references are balanced and legible.

## Scope and novelty boundary to preserve in any revision

The revision must not turn any of the following into broader claims:

- `1/144` is an **asymptotic normalized coefficient** for the explicit `Sigma_N` family and a **global limsup upper bound** for `delta_4(N)`. It is not a finite-size inequality, not an equality for `delta_4(N)`, and not a proved global lower bound.
- The converse at `1/144` is **class-optimal only** for fixed-aspect two-sheet row completions with uniformly bounded prefix discrepancy and a bounded number of point insertions. It is not optimal over arbitrary permutations or arbitrary completions.
- Square-aspect optimality for `k >= 5` is only among fixed-aspect complete two-sheet rectangles. The nonsquare `k=4` aspect result is also internal to that core family.
- The 24/33 insertion construction is explicit and finite, but its explicitness does not imply global extremality.
- The universal family `(Pi_N)` proves the fixed-`k` exponent order at every size; it does not determine the sharp leading constant for each fixed `k`.

The current theorem statements and concluding remarks mostly respect these boundaries. The requested revision is primarily to make the same qualification adjacent to the first headline `1/144` claim, so that a reader cannot miss it.

## Uncertainties and final disposition

No independent mathematical enumeration was run. In particular, this review leaves open for the technical referee:

- the full correctness of the local defect-two formula and all constant arithmetic;
- the complete residue-class verification for the `A_m` witness;
- the exact signs and root isolation for the twelve cubic rows used by the 24-point design;
- the 24-pattern insertion ledger and the seven-pattern contrast calculation;
- the finite cross-checks and the claimed correction to the coefficient printed in Beniamini–Lavee–Linial.

Those are bounded, identifiable checks rather than an indication of a discovered contradiction. On the evidence available here, the package is reproducible and the manuscript's architecture and scope are sound. The honest editorial disposition is **revise before submission, with moderate auditability/production repairs; no confirmed fatal defect in this editorial pass**. A later technical referee should review the complete frozen PDF, not only the requested repairs.
