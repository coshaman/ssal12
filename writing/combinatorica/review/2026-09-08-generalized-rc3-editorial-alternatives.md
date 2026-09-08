# Frozen generalized-RC3 editorial and alternatives review

**Review date:** 2026-09-08 KST  
**Artifact:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc3/`  
**Review type:** author-side editorial, auditability, venue-fit, and publication-leverage gate.  
**Read-only boundary:** the frozen paper, validation source, and Git worktree were not modified. Disposable renders, extracts, replay copies, and exploratory outputs are under `/home/jihoon/tmp/tasks/ssal-gen3-editorial/` (apart from explicitly reused prior evidence named below).

## Verdict I — editorial / auditability / venue fit

**Manuscript-level verdict: clear, with one minor wording repair. Submission-level verdict: hold for author and portal actions, not for a mathematical or typesetting defect.**

The complete source and 30-page PDF are coherent. The primary theorem is stated as a single explicit, `k`-independent family valid at every size; the later `Sigma_N` four-point family and the `Xi_N^(k,theta)` nonconstructive family are distinguished in both the introduction and Section 8. The prescribed-aspect optimum is repeatedly restricted to the bounded-prefix, bounded-insertion completion class and is not presented as an optimum over arbitrary permutations. The universal growing-`k` statements retain their hypotheses and are not turned into equality or a global-optimization claim.

The validation package is replayable from the frozen archive and its finite scope is honestly stated. The only manuscript wording that is factually too strong is the introduction's phrase that the `Sigma_N` construction uses 24 or 29 insertions “at every size”: the construction explicitly falls back to `Pi_N` for finitely many small sizes and whenever the selected remainder is zero (`sharp_four.tex`, lines 838–845). Correct that sentence to “in the asymptotic branch” or “with at most 24/29 insertions.” Before submission, the named validation archive must actually be attached or given a stable public/archive location; no upload has been authorized or performed. All author declarations and final approval remain human actions.

Combinatorica's official aims-and-scope page describes research in combinatorics and the theory of computing, emphasizing general techniques, unifying principles, and explicit construction. This paper fits that scope directly. The current 11-point, US-letter, one-inch author-format PDF is visually sound, but the current portal's exact class, line/page rules, running-title field, and production-file requirements were not independently established here; the project author record lists a short running title and separate vector figure source as production items. Thus this is not an acceptance prediction and not a claim of portal compliance.

## Verdict II — qualitatively distinct alternatives / publication leverage

**Verdict: no compulsory new method or new research is supported. Preserve the current theorem hierarchy.**

The strongest safe leverage is already in the paper: the exact rectangular profile, the explicit 24/29-point `k=4` construction, the four-pattern contrast, the nonconstructive fixed-`k` realization theorem, and Corollary 8.3's sharper universal-family limsup coefficient. A finite exact test of cell-dependent tie orientations gives a genuine non-additive alternative mechanism, but its tested periodic variants remain above `1/144` and have no all-size or asymptotic proof. Nonrectangular cell sets, mesoscopic insertion clouds, and effective bounds for `M_{k,theta}` remain research directions, not revisions that should be asserted now. The paper should not add a global optimum claim, an effective/nonconstructive conversion, or a favorable conclusion based only on finite scans.

## 1. Immutable identity and coverage

### Frozen hashes

`ARTIFACT.json` records 30 pages and the following SHA-256 values; direct recomputation matched all of them:

| member | SHA-256 |
|---|---|
| `main.pdf` | `f0d25cda92124407ad624fbae0822f8f6415fee6283cb204b348ec022a7aafb6` |
| `main.tex` | `b0566c41a6aa1f016927604bf2bb87b6520f169167ec34f91fe54713fea9afa8` |
| `sharp_four.tex` | `1e00f0d5d0c11dc3f924f8d2e4ce2e7fb7ca36ca4ac9b0372b4e918b3d91111a` |
| `SOURCE_README.txt` | `1fc3f8b3d9a6f8ea994d718e1f6e2d55e85842faff206feb13ce2957cf90edef` |
| `submission-source.zip` | `eb0c169665a8ffddc8dfe2890915c494a15baba617f847a9e95d2006187e875b` |
| `validation-source.zip` | `81a4f05b80f4eeca3cb21014193f1e7c407de6c12a9a210b2114c0079ef0221d` |

I read all 1,419 source lines of `main.tex` and all 897 lines of `sharp_four.tex`, including the inline `picture` figure, theorem/proof source, declarations, and bibliography. The full `pdftotext -layout` extraction was read through all 1,849 extracted lines/form-feed pages. The submission archive extracted to exactly `main.tex`, `sharp_four.tex`, and `SOURCE_README.txt`, byte-for-byte matching the active source.

### Build and replay evidence

- In a disposable build directory I ran the README's fixed-environment command:
  `TZ=UTC SOURCE_DATE_EPOCH=1788307200 FORCE_SOURCE_DATE=1 latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
  The rebuilt 30-page PDF was 497,362 bytes and had the frozen PDF SHA-256 exactly. The first TeX pass had ordinary unresolved-reference/citation warnings; after the automatic second pass, the final log had zero undefined references, zero undefined citations, zero multiply-defined references, zero overfull/underfull boxes, and zero TeX errors.
- Before the detailed review, a read-only copy of the package verifier was run in a disposable fake repository. It returned `VALIDATION_PACKAGE_OK tests=57`. The release audit outputs include `BLL_COEFFICIENT_AUDIT_OK`, `LP_CERTIFICATE_AUDIT_OK`, and `MANUSCRIPT_AGREEMENT_OK`.
- The frozen `validation-source.zip` was separately extracted under the task scratch root. Running the exact documented commands from the extraction root,
  `python3 -B -m validation.certificate_audit` and
  `python3 -B -m validation.manuscript_audit`, returned both `..._OK` markers. The certificate audit checked six certificate cases and 46,944 pattern inequalities (`46,224+720`), including the exact `Q(sqrt(3))` `k=6` case at `rho`; the manuscript audit matched the displayed matrices, ledger, contrast, square table, fixed-`k` table, aliases, and source hashes.
- Additional parent-provided evidence reports that the final portable-HOME replay also exited 0 with 57 tests and that its validation ZIP byte-matched the frozen `validation-source.zip`. I did not repeat that full suite after writing this report.
- The validation archive contains 23 members, including the checker, exact certificate JSON, README/source README, artifact hash file, and exact copies at `paper/main.tex` and `paper/sharp_four.tex`. Its `PAPER_ARTIFACT.sha256` points to the frozen PDF/source/submission archive hashes above.

These are finite implementation/source-agreement checks. They do not verify every prose or proof step, the IFT proof quantitatively, the universal asymptotic argument, or execution of the nonconstructive family.

## 2. Theorem narrative, self-containedness, and scope audit

### Primary universal theorem

`main.tex`, lines 54–79 and 146–169 (PDF pp. 1–2), define the pattern profile and state one explicit family `Pi_N`, independent of `k`, with the all-size bound for every `2 <= k <= N`. The construction is actually specified: near-square `a,b,r`, mechanical partial row, two signed points per cell, lexicographic keys, and northeast padding for odd sizes (`main.tex`, lines 205–334; PDF pp. 3–4). The proof separates the collision-free/same-axis cancellation, interacting-collision estimate, bounded mechanical boundary, and odd padding (`main.tex`, lines 336–899; PDF pp. 4–12). The lower-bound consequence is correctly only for each fixed `k >= 4`, via Beniamini–Lavee–Linial.

The growing-`k` qualifiers are present and consistent:

- absolute density bound: `N >= 2k^2+1`, uniformly in the pattern, with the stated `k=o(N^(1/3))` consequence;
- relative density bound: `k! k^3=o(N)`;
- later coefficient corollary: `k -> infinity`, `k=o(N^(1/2))`, with the `14/3+O(1/k+k^2/N)` prefactor and the narrower balancing consequence.

No statement turns the universal upper bound into a growing-`k` equality, and no claim says the universal family is optimal.

### Exact rectangle and fixed-aspect layers

The exact binomial-basis profile and local defect-two formula (`main.tex`, lines 913–1010 and 1011–1287; PDF pp. 12–21) are correctly presented as later refinements. The composition/colour-word definitions are sufficient to reconstruct the exact count; the square leading coefficient is fixed-`k` asymptotic data, not a finite equality. The source uses the exact finite `k=4` polynomial table and separately calls out the published-square-coefficient comparison.

`sharp_four.tex`, lines 573–622 and 624–692 (PDF pp. 23–27), define the prescribed-aspect bounded-insertion completion sequence before stating Theorem 8.8. The theorem says explicitly that the family may depend on `k` and `theta`, is nonconstructive, need not have rational or efficiently computable coordinates, and is optimal only within the displayed class. The converse allows the bounded-prefix row correction and bounded insertion moment to vary with the sequence; it does not silently assume convergence of those corrections. This is the right universal/nonconstructive separation.

The exact LP contract is printed before the table (`sharp_four.tex`, lines 694–754). The table records five square cases and the `k=6` `rho` case; it does not purport to tabulate every `k` or every aspect. The three rational `k=6` dual forms and the exact `Q(sqrt(3))` primal establish the two reciprocal minimizing aspects inside the completion class. The prose immediately states that square optimality and the nonsquare `k=6` result are scoped to that class. The introduction also says the refinements are not premises of Theorem 1.1.

### Explicit `Sigma_N` versus nonconstructive `Xi_N`

The separate `Sigma_N` family is explicit in the mathematical sense: its dimension search is a finite exact minimization, its row is the midpoint selector, and the 24-point moment design is given by a rational matrix plus roots isolated in rational intervals (`sharp_four.tex`, lines 762–845; PDF pp. 28–29). The five-point odd neutral rule is explicit. The validation implementation checks exact algebraic floors and root certificates.

The general `Xi_N^(k,theta)` family is not described as explicit: its compact centered moment realization uses an implicit-function theorem and explicitly disclaims rational or efficient coordinates. That distinction is visible in the abstract, introduction, Section 8 heading, theorem, proof, and source README. No correction is needed to the mathematical hierarchy.

### Self-containedness and audit boundary

The analytic reduction, exact profile formula, insertion expansion, and moment-realization proof are contained in the two manuscript source files. Standard background such as Gauss quadrature, the inverse-function theorem, and the cited equal-weight-design literature is identified rather than hidden. The supplement is only needed for the finite exact certificate arrays and checker; the README and validation README expressly say that finite checks are not universal-proof verification. This is an honest and acceptable boundary, provided the archive is attached at submission.

The exact certificate package is discoverable from the PDF (`main.tex`, lines 1300–1304; `sharp_four.tex`, lines 694–716) by an exact filename, internal JSON path, and command. It is not yet externally discoverable: no public upload or author-authorized archival release has occurred. That is a submission-package condition, not evidence of a mathematical gap.

## 3. Citation, prior-work, and author-only audit

### Citations

The combined source has 68 unique labels and 93 `ref/eqref` uses with no unresolved references or duplicate labels. All 14 citation keys are present in the 14 bibliography items; the final TeX pass has no citation warnings. The bibliography supplies DOI or arXiv locators for each entry.

The current Cooper locator is retained. The author-hosted primary PDF `https://people.math.sc.edu/cooper/quasirandom.pdf` was previously checked under SHA-256 `32b10f638f61619c520c55df075d70066bfce474b83ea77d83df332bbec9c281`; its October 2, 2003 version has Theorem 3.1 and the proof of Proposition 3.4 at the cited locations. Do not replace those locators with Theorem 4.1/Proposition 4.4 from the older arXiv copy. The manuscript accurately describes the displayed Cooper inequality as a proof-level estimate rather than claiming that the exact finite inequality is printed as the theorem statement.

The Beniamini–Lavee–Linial comparison is properly framed as inherited core/lower-bound work, while the arbitrary-size completion and later exact analysis are new here. The exact finite BLL comparison audit returned `BLL_COEFFICIENT_AUDIT_OK`, including `5/36` against grid-side `m^6` (`5/288` against permutation-size `N^3`) and the `m=4` profile check. The paper's Remark 7.3 labels the difference from the printed `2/9` coefficient as a bibliographic correction and says it is not used in the main bound; retain that cautious wording and have the authors recheck the published PDF before submission.

Seymour–Zaslavsky is cited only as general equal-weight-averaging background; the local Bernstein moment-map construction is explicitly said to be specialized to this paper. Cooper–Dukes, Garbe et al., and the other adjacent references are described without upgrading their results into the present finite construction. I found no missing close reference that requires adding a new citation. Preprint entries should be status/date-checked at submission.

### Author-only declarations and authority

The PDF prints no funding, no financial or non-financial conflicts, no external datasets, a validation-source filename/command, and a generative-AI disclosure naming GPT-5.6 and GPT-6 Astra (`main.tex`, lines 1293–1310; PDF p. 30). The project authority record says that all four authors must verify the exact revised PDF, the new moment-realization/parity/insertion claims, certificates, AI disclosure, and cover letter; earlier approval does not cover these revised claims. It also says no upload, public release, license acceptance, or communication on another author's behalf is authorized.

Those statements cannot be attested by this review. Before submission, all authors must confirm the declarations, source/certificate availability, the exact PDF, and the AI-disclosure wording against the live Combinatorica policy and portal. The portal-dependent ORCID/CRediT/address/license fields remain author tasks.

## 4. Required and optional findings

### Required before submission or the next writable revision

| ID | finding and evidence | disposition |
|---|---|---|
| **R1 — finite-fallback wording** | `main.tex`, lines 188–192, says `Sigma_N` uses 24 or 29 insertions “at every size.” `sharp_four.tex`, lines 838–845, instead sets `Sigma_N=Pi_N` below the cutoff and again when `r=0`; the 24/29 insertion branch is the eventual branch. | Make the sentence literally correct: “with at most 24/29 insertions,” or “using 24/29 insertions in the asymptotic branch.” This is a minor required editorial repair, not a construction change. |
| **R2 — explicit abstract scope** | The body and Theorems 8.8–8.9 repeatedly say the LP/aspect optimum is only within the bounded-prefix, bounded-insertion class, but the abstract sentence “Exact certificates determine optimal aspects for `k=4,...,8`” can be read globally in isolation (`main.tex`, lines 72–78). | Add “within this completion class” to that abstract sentence. The current body is adequate; this is a high-priority scope clarification rather than a mathematical correction. |
| **R3 — actual supplement attachment** | `validation-source.zip` is present locally, extracts cleanly, and the exact command works, but the project record confirms no public upload or author-authorized release. | Attach the exact frozen archive to the submission or create an author-approved stable archive/link. Preserve the PDF/source/archive hashes and README command. Do not state that it is publicly available until that human action occurs. |
| **R4 — author approval/declarations** | New fixed-`k` realization, 24/29 construction, exact `k=6` aspect result, certificates, AI disclosure, and final text require all-author approval according to `AUTHOR_CONFIRMATION_REQUIRED.md`. | Obtain and record all-author approval of the exact PDF and cover letter, and recheck live venue AI/data/conflict policies. Automated replay is not an attestation. |
| **R5 — portal production checks** | The TeX source has no running-title field; the full title is 40 characters. Figure 1 is an inline LaTeX `picture`, and the submission archive contains no separate figure source. The project venue record lists a running title of at most 35 characters and separate vector figure source as acceptance-stage items. | Before portal submission, verify the current Combinatorica/production instructions, supply a short running title (for example, “Near-Balanced Permutations”), and provide the requested vector figure source if still required. This is not a defect in the frozen PDF's author-format rendering. |

### Optional, evidence-backed improvements

1. **Construction replay clarity.** Near the root intervals and formula (33), add one sentence that the isolated algebraic roots and the floor values are evaluated by exact polynomial-sign comparisons; the source README already documents this. It would make “explicit” immediately reproducible without sending the reader to the archive.
2. **Scope visibility.** Add a short contribution sentence or table distinguishing BLL's inherited complete core, Cooper's logarithmic all-size benchmark, the new `Pi_N` theorem, and the Section 8 class-restricted results. The current prose is already correct, so avoid repetitive expansion.
3. **Promote existing leverage only if useful.** Corollary 8.3 already gives
   `limsup delta_{Pi_N,k}/N^(k-1) <= Lambda_k/2^(k-1) + (3k-1)/(k!(k-1)!)`.
   A conspicuous one-line pointer in the introduction could help readers, but a new fixed-`k` coefficient theorem is not needed.
4. **Page flow.** The PDF has a few ordinary but awkward sentence splits: the primary-contribution paragraph crosses pp. 2–3; the jitter proof crosses pp. 7–8; and the defect-two explanation crosses pp. 13–14. If the required wording repair is made, a small page-break adjustment could avoid ending on “and,” “normalized,” or “contributions.” Do not reflow the paper solely to remove normal continuation pages.
5. **Accessibility.** `pdfinfo` reports embedded fonts, no encryption/JavaScript, and `Tagged: no`. If the venue supports tagged mathematical PDFs, tagging/accessible source is a useful production improvement, not a current gate failure.

## 5. All-page visual inspection

Every page was rendered individually with `pdftoppm -png -r 200` at 1,700 x 2,200 pixels and inspected at full-page scale. Dense material was additionally rendered at 400 dpi (3,400 x 4,400) and cropped under `/home/jihoon/tmp/tasks/ssal-gen3-editorial/render/crops400/`. Eighteen targeted crops were inspected, including `p10-normalized-bound.png`, `p14-defect-table.png`, `p16-four-table.png`, `p27-lp-table.png`, `p28-cubic-design.png`, `p28-matrices.png`, and `p29-ledger.png`. The page-27 `arraystretch=2` table has separated, readable cells: `1/144`, `1/1152`, `1/17280`, `31/12700800`, `109/1625702400`, and `q_*/34560` show no overlap or clipping. The p14 and p16 fraction/table crops and the p28 radicals/matrices are likewise clean. The p29 24-pattern ledger is readable without overprinting.

| page | visual coverage and disposition |
|---:|---|
| 1 | Title, authors, abstract, keywords; clean, no clipping or crowded title block. |
| 2 | Introduction and main theorem lead; dense but legible; ordinary continuation to p. 3. |
| 3 | Main-contribution/scope prose and construction opening; clean margins and displays. |
| 4 | Inline two-panel construction/cancellation schematic and key definitions; vector-like lines and captions clean. |
| 5 | Mechanical-row and weighted-rank formulas; fractions/sums separated and legible. |
| 6 | Rank-balance continuation and collision statistics; dense displays clean. |
| 7 | Independent-jitter lemma and bad-tuple bound; no overlap; one sentence continues to p. 8. |
| 8 | Jitter proof and boundary-entry material; formula (7) readable, no clipping. |
| 9 | Partial-row counts and coefficient setup; long displays stay within margins. |
| 10 | Refined even bound and nested fractions; 400-dpi crop confirms no fraction collision. |
| 11 | Odd padding lemma and growing-`k` coefficient statement; clean theorem break. |
| 12 | Corollary proof and exact-rectangle opening; products and fractions legible. |
| 13 | Exact profile and defect-two formula lead; clean, though “normalized” continues to p. 14. |
| 14 | Five-row defect-two table and mixed-edge proof; full-resolution crop confirms every cell is separated. |
| 15 | Local-statistics derivation and expectation table/formulas; clean page balance. |
| 16 | Fixed-aspect formula and exact `k=4` polynomial table; full-resolution crop clean. |
| 17 | Square coefficient/BLL comparison and Section 8 boundary setup; clean. |
| 18 | Boundary vector, example, and Abel estimate; dense math remains readable. |
| 19 | Boundary-leading proof and composition replacement; table/formulas clean. |
| 20 | Summation-by-parts proof and universal-family coefficient corollary; full page is dense but not cramped. |
| 21 | Midpoint quadrature and dimension-search lemma; no clipping or margin violation. |
| 22 | Dimension-search proof and insertion-expansion statement; clean displays and normal continuation. |
| 23 | Insertion expansion proof and centered moment space; clean. |
| 24 | IFT/moment-realization proof; matrix notation and fractions legible. |
| 25 | Fixed-`k` class definition and theorem proof start; clean page break. |
| 26 | Certificate contract and LP setup; dense but readable, no overprint. |
| 27 | Exact fixed-`k` LP table and aspect argument; 400-dpi crop confirms the formerly sensitive fractions do not overlap. |
| 28 | Cubic moment design, radicals, and integer matrices; full-resolution crops clean. |
| 29 | 24/29-point construction, exact correction, complete ledger, contrast, and theorem; ledger crop clean. |
| 30 | Concluding remarks, declarations, references; bibliography is legible, bottom whitespace is normal rather than accidental, and no declaration is clipped. |

No visible page has clipping, overfull text, an overprinted fraction/table cell, margin escape, or an accidental blank page. The final build log agrees with this visual result. The 30-page length itself is not a problem for the supplied author-format requirement, but no claim is made here that it satisfies an unverified current portal page/line limit.

## 6. Alternative-method and publication-leverage dispositions

### A. Reference comparison and framing — retain, small optional sharpening

The present introduction makes the correct contribution boundary: BLL supplies the complete two-sheet core/lower-bound context; Cooper supplies the all-size interval-discrepancy benchmark with a logarithmic loss; the new theorem removes that loss with one `k`-independent family and no subsequence restriction. Cooper–Dukes is correctly described as a mixed-length linear-identity classification, not a finite all-pattern construction. The Garbe et al. feasible-region reference and Seymour–Zaslavsky averaging reference are not used to overclaim finite realization. No new reference-based method is supportable from the checked evidence.

### B. Cell-dependent tie orientation — real alternative, rejected as a manuscript replacement

A prior exact finite scan changed the `Y`-tie key from the uniform orientation to cell-dependent signs while retaining two points per cell. The scan source is `/home/jihoon/tmp/tasks/ssal-gen2-alternatives/sigma_scan.cpp` (SHA-256 `f1dcc7359da10fb5cdf8cf0c46d6542e8a867c9ed7090a73641aaf6f8f8a9265`); its binary was run as a corroborating exploratory check, not as a paper validation dependency. At `m=8` (`N=128`), the constant orientation, checkerboard orientation, and one tested periodic orientation gave exact normalized four-pattern discrepancies `0.016489`, `0.009333`, and `0.010455`, respectively, against `1/144 = 0.006944...`. The checkerboard is lower than the uncompleted square core at these sizes but remains above the paper's completed-family constant; no scalable orientation-field formula, partial-row completion, or asymptotic comparison was established. Disposition: retain only as an optional research lead, not a claimed improvement.

### C. Nonrectangular cell sets — no safe insertion into this paper

The jitter bound depends on row-degree and column-degree cubic moments, the mixed degree moment, and repeated-cell terms. A near-square rectangle already equalizes the basic degrees; a sparse/irregular shape would require a new exact profile formula, defect-two vector, boundary completion, and comparison with the four-pattern contrast. No evidence in this review supplies those steps. Disposition: credible future direction, not a required revision.

### D. Nonseparable or mesoscopic insertion mechanisms — scope clarification, not a result claim

Lemma 8.6 shows that with a fixed number `m` of insertions, the leading one-insertion correction is a sum of Bernstein outer products, hence an assignment-type correction, while configurations containing at least two inserted points are `O_{k,M}(n^(k-2))`. After the linear moment term is neutralized, a pair-interaction contribution has the natural scale `m^2 n^(k-2)` and would need `m` of order `sqrt(n)` to reach the `n^(k-1)` scale. This identifies why the current bounded-insertion converse does not close all possible constructions; it does not prove an obstruction for growing insertion clouds. A one-sentence, explicitly qualified remark could improve publication leverage, but no mesoscopic claim should be added without a new theorem.

### E. Effective bound for `M_{k,theta}` — do not claim one

The moment-realization proof gives finite `M_{k,theta}` by Gauss nodes, an implicit-function local inverse, compactness, and concatenation. It does not provide a local inverse radius, Jacobian singular-value lower bound, second-derivative bound, or explicit threshold for the equal-weight quadrature. Therefore the “nonconstructive” and “not necessarily efficiently computable” qualifiers are necessary. An effective bound would be a new quantitative appendix, not an editorial inference.

### F. Existing coefficient leverage — already integrated

The earlier possible low-cost sharpening via the sharp odd-padding recurrence is not needed as a new alternative: the current manuscript already includes Corollary 8.3, derived from the exact rectangular coefficient, the ceiling-row Abel estimate, and the odd-padding term. It is a safe optional visibility improvement, not a missing theorem. The exact global `k=6` aspect result is retained as already integrated structural work and is not rebranded here as a new global optimization result.

## 7. Final disposition

1. Make the finite-fallback wording correction and add the direct abstract class qualifier before the next writable freeze.
2. Attach the exact `validation-source.zip` and obtain all-author approval before any submission or public release.
3. Verify current portal production requirements for a short running title, vector figure source, accessibility, and declaration fields.
4. Make no compulsory new construction or optimization claim. Keep the current explicit/universal versus parameter-dependent/nonconstructive hierarchy and the open-problem boundary.

After those human/submission actions, I find no editorial, auditability, venue-scope, or 30-page typography blocker in the frozen package. This conclusion is a gate report, not external mathematical certification or an acceptance prediction.
