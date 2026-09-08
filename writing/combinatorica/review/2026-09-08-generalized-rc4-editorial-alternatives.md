# Frozen generalized-RC4 editorial, auditability, venue-fit, and alternative-method assessment

**Review date:** 2026-09-08 KST  
**Frozen target:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc4/`  
**Review deliverable:** this file only; the frozen manuscript, validation source, archives, and Git state were not modified.  
**Review boundary:** two distinct whole-paper passes were completed: (I) editorial/auditability/venue fit and (II) alternative methods/publication leverage. This is an author-side gate, not external peer review, mathematical certification, or an acceptance prediction.

## Parent reconciliation

The parent corrected two descriptive phrases in this report: the orientation certificate checks three aspect powers and five mean-polynomial degrees, and RC4 already optimizes aspect for its listed standard-orientation cases. These report clarifications do not change either verdict or the frozen manuscript.

## Verdict I — editorial / auditability / venue fit

**Verdict: no supportable mandatory manuscript repair was found in frozen RC4.** The paper's theorem hierarchy, claim boundaries, audit contract, citations, declarations, and 30-page author-format presentation are coherent. The package is auditable to the finite scope it declares. Human author confirmations and live portal checks remain outside what this review can attest.

### Story and claim-boundary audit

- The primary object is one explicit, `k`-independent family `Pi_N`, defined for every size. The abstract, Theorem 1.1, and the construction/proof sections keep its all-size role separate from later refinements.
- The relative-balance statement is not left as an unsupported abstract assertion. Theorem 1.1(iv) points to the exact-rectangle argument at `main.tex:841–842`; the proof is placed in Corollary `cor:relative-grid` at `main.tex:1248–1283`. It states `k=o(N^{1/4})`, gives the uniform error `O(k^2/sqrt(N))`, and closes the squeeze from the exact rectangle formula. No placement repair is required.
- The explicit `Sigma_N` construction is distinguished from the universal family. The current wording says it uses 24 or 29 insertions **eventually** (`main.tex:73–74`) and again qualifies that this is its asymptotic branch (`main.tex:191–194`). `sharp_four.tex:818–823` records the finite fallback to `Pi_N` for `N-m<100` and for `r=0`. The earlier RC3 “at every size” wording issue is closed.
- The parameter-dependent family is explicitly nonconstructive and may depend on `k` and `theta` (`sharp_four.tex:590–601`). The abstract now says the exact aspect certificates are optimal **within this completion class** (`main.tex:75–79`). The body also says that the family does not replace `Pi_N` and does not optimize over arbitrary permutations. The earlier abstract-scope issue is closed.
- The 1/144 statement is an explicit asymptotic four-pattern result with the printed ledger and contrast. It is not presented as a global optimum over all permutations. The fixed-`k`, prescribed-aspect LP theorem is class-restricted; the exact table is not presented as a table of all `k` or all aspects.
- The introduction correctly separates inherited lower-bound/background work, the new universal construction, exact rectangular profiles, the explicit 24/29 construction, and the nonconstructive completion theorem. It does not convert a finite certificate, an IFT existence argument, or a class-restricted optimum into an effective or global claim.
- The concluding remarks explicitly leave global constants over arbitrary permutations, unlisted aspect optimization, and the largest relative-balancing regime undetermined (`main.tex:1287–1290`). This is an appropriate boundary, not a missing claim.

### Auditability and replay boundary

The supplied `ARTIFACT.json` records 30 pages, a fresh byte-identical writing rebuild, and 59 live/fresh validation tests passed. The surrounding task record also reports that the fresh PDF/archive replay was byte-identical. I did **not** repeat the full package suite, as requested. I reused that freeze evidence and inspected the source, archives, README contract, extracted PDF, renders, and completed candidate reviews.

The named replay contract is present in `SOURCE_README.txt` and `validation-bundle/validation/README.md`:

```text
python3 -B -m validation.certificate_audit
python3 -B -m validation.manuscript_audit
```

The README correctly limits those commands to finite certificate/source-agreement checks; it does not claim that they verify universal proofs, the IFT argument, the nonconstructive family, or arbitrary prose. The local `validation-source.zip` contains the checker, exact certificate JSON, README/source README, artifact hash file, and exact paper copies. The active `submission-source.zip` contains exactly the three intended submission members. A local named supplement is supplied; no public upload, DOI, or external deposit was assumed or performed.

Static source/archive checks performed in this pass found:

- `main.tex`: 1,418 lines read in full; `sharp_four.tex`: 877 lines read in full; `SOURCE_README.txt`, `ARTIFACT.json`, validation README, and validation hash file read.
- `main.pdf` text extraction: all 30 form-feed pages read, 1,867 extracted lines, with no `??` markers. The one extracted occurrence of “undefined” is ordinary manuscript prose (“undefined profile”), not a TeX warning.
- Submission archive members are exactly `main.tex`, `sharp_four.tex`, and `SOURCE_README.txt`; each matches the active file byte-for-byte.
- Validation archive copies `paper/main.tex` and `paper/sharp_four.tex` match the active source byte-for-byte.
- All 14 citation keys have matching bibliography items; all bibliography items are cited. The static label/reference scan found no duplicate labels and no unresolved `ref`/`eqref` target.
- The Cooper pinpoint record is retained at `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-cooper-pinpoint.md`; it identifies Theorem 3.1 and the proof of Proposition 3.4 in the checked author-hosted PDF and correctly distinguishes that version from the older arXiv numbering. No citation-number repair is supportable.

These checks establish package/source agreement and finite replay discoverability. They do not independently prove every analytic step or universal statement.

### Declarations and author-only boundary

The PDF includes funding, competing-interest, data-availability, and generative-AI declarations at `main.tex:1292–1309`. The local text says no funding, no financial or non-financial conflicts, no external datasets, and names the AI systems used while assigning responsibility to the authors. Presence and internal placement were checked; truth, author responsibility, and compliance with the live venue policy must be confirmed by all authors. This is not a manuscript repair identified by this review.

### Venue fit and 30-page presentation

The official Combinatorica aims-and-scope page retrieved on 2026-09-08 describes research in combinatorics and theory of computing, with emphasis on general techniques and unifying principles, and lists combinatorial structures, optimization, algorithms, randomization, and explicit construction among its topics. A paper on permutation-pattern discrepancy, explicit all-size constructions, exact profiles, and finite-dimensional completion certificates is directly within that stated subject scope.

The PDF is 30 pages, 11-point letter format with one-inch margins as supplied. `pdfinfo` reports 612 x 792 pt letter pages, no encryption, no JavaScript, and no missing page. Fonts are embedded. The PDF is not tagged; tagging/accessibility is a possible production improvement if the venue requests it, not a current presentation failure. The exact current portal class, line count, running-title field, and any acceptance-stage figure-source requirements were not established from the submission-guidelines page, which returned a client challenge. I therefore make no claim of portal compliance. Conditional running-title/figure-source work is author production work, not an initial 30-page format defect.

## All-page visual coverage

All 30 pages were rendered individually with `pdftoppm -png -r 200` at 1,700 x 2,200 pixels and inspected at full-page scale and in a complete contact sheet. Dense material was additionally rendered at 400 dpi and cropped under `/home/jihoon/tmp/tasks/ssal-gen4-editorial/crops400/`. The 400-dpi checks covered the defect-two material (pp. 13–14), the `k=4` polynomial table (p. 16), the boundary/centering and density-replacement material (p. 19), the fixed-`k` LP table and `k=6` aspect display (p. 27), the moment matrices (p. 28), the 24-pattern ledger/declarations (p. 29), and the reference page (p. 30). No cropped fraction, table cell, radical, matrix, or ledger entry was visibly overprinted or cut off.

| page | inspected content and disposition |
|---:|---|
| 1 | Title, authors, abstract, keywords, MSC line, affiliations, and introduction opening; clean margins and fully visible text. |
| 2 | Introduction, prior-work comparison, main definitions, and Theorem 1.1 lead; dense but legible, with no clipping or theorem-break defect. |
| 3 | Primary contribution framing and construction opening; displays and prose remain within margins. |
| 4 | Signed two-sheet construction and inline cancellation schematic; lines, labels, and caption are visible. |
| 5 | Mechanical row and weighted-rank definitions; fractions and sums are separated and legible. |
| 6 | Rank-balance continuation and collision statistics; dense equations are fully visible. |
| 7 | Independent-jitter proof and bad-tuple bound; no overlap or margin escape. |
| 8 | Jitter proof continuation and boundary-entry material; formula (7) is readable. |
| 9 | Partial-row counts and coefficient setup; long displays stay inside the text block. |
| 10 | Refined even bound and nested fractions; no fraction collision in the page or high-resolution inspection. |
| 11 | Odd-padding lemma and growing-`k` coefficient statement; clean theorem transition. |
| 12 | Corollary proof and exact-rectangle opening; products and fractions are legible. |
| 13 | Exact profile and defect-two formula lead; dense formulas and table material are complete. |
| 14 | Local-statistics tables and mixed-edge proof; 400-dpi crop confirms separated cells and fractions. |
| 15 | Local-statistics derivation and expectation formulas; no clipping or cramped display. |
| 16 | Fixed-aspect formula and exact `k=4` polynomial table; 400-dpi table crop is clean. |
| 17 | Square coefficient/BLL comparison and Section 8 boundary setup; clean section break. |
| 18 | Boundary vector, example, and Abel estimate; dense mathematics remains readable. |
| 19 | Boundary-leading proof, degree/centering table, and composition replacement; high-resolution crop is clean. |
| 20 | Summation-by-parts proof and universal-family coefficient corollary; dense but not cramped. |
| 21 | Midpoint quadrature and dimension-search lemma; no clipping or margin violation. |
| 22 | Dimension-search proof and insertion-expansion statement; displays are complete. |
| 23 | Insertion-expansion proof and centered moment space; clean continuation. |
| 24 | IFT/moment-realization proof; matrix notation and fractions are legible. |
| 25 | Fixed-`k` completion-class definition and theorem proof start; page break is ordinary. |
| 26 | Exact certificate contract and LP setup; dense but readable, without overprint. |
| 27 | Fixed-`k` six-row table and `k=6` aspect argument; 400-dpi crop confirms readable fractions and surds. |
| 28 | Cubic moment design, roots, radicals, and integer matrices; high-resolution matrix crop is clean. |
| 29 | Explicit 24/29 construction, exact identities, full ledger, contrast, Theorem 8.9, declarations, and AI disclosure; no clipped bottom material. |
| 30 | References and final-page whitespace; all entries are complete and legible, with no accidental blank page or bottom clipping. |

**Visual disposition:** no mandatory typesetting repair. Normal continuation across pages is not a defect. No stylistic reflow is recommended merely to alter page breaks.

### Required and optional findings — Verdict I

#### Mandatory manuscript repairs

**None identified.** RC3's two wording concerns are closed in RC4: the abstract says “eventually using 24 or 29 point insertions,” and it explicitly limits the exact aspect certificates to “this completion class.” The relative-balance proof is present and cross-referenced, the explicit/nonconstructive split is repeated at the theorem and construction levels, and the supplement/replay path is named.

#### Author/submission confirmations, not frozen-manuscript defects

1. **Declarations and final approval.** Before submission, all authors should verify the exact PDF, mathematical claims, certificates, funding/conflict/data statements, and AI disclosure against the live policy. This review cannot attest for an author.
2. **Supplement route.** Preserve the supplied `validation-source.zip` and its README command. If the journal portal requests a supplementary archive, submit this exact local member set through that route. No public DOI or external upload is required by this review and none was performed.
3. **Portal production fields.** Check the live portal for any short running title, separate figure source, line-count/class, license, ORCID, or accessibility fields. These are conditional author/production actions, not a failure of the frozen 30-page PDF.

#### Optional, evidence-backed changes

- No content or proof rewrite is justified by the editorial pass.
- If the venue supports tagged mathematical PDFs, an accessible/tagged production output could be supplied; `Tagged: no` is the only notable PDF metadata limitation and is not an RC4 gate failure.
- At submission, recheck dates/statuses of preprint bibliography entries and the live AI/data/conflict policy. This is routine submission hygiene, not a mandatory RC4 text repair.

### Uncertainty for Verdict I

The validation evidence is finite and source-agreement based. It does not certify universal proofs, the nonconstructive family's execution, or every prose statement. Venue fit is based on the official scope page; exact current portal formatting rules were not verified. No acceptance likelihood is inferred. The 1/192 oriented candidate is deliberately excluded from RC4's current claims and from this verdict's closure judgment.

## Verdict II — alternative-method / publication-leverage expansion

**Verdict: no compulsory new method or expansion is supported for frozen RC4.** The current paper already contains material leverage: an explicit all-size, `k`-independent construction removing the logarithmic all-size loss in the Cooper benchmark; the exact rectangular profile; the explicit 24/29-point `k=4` family and 1/144 constant; the class-restricted nonconstructive fixed-`k` theorem; and exact aspect certificates. Preserve that hierarchy rather than adding an unsupported global optimum or effective-construction claim.

### Material alternative outside structural-proof optimization: the corrected oriented candidate

The completed candidate evidence was reused rather than recomputed here:

- candidate note: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-oriented-completion-candidate.md`, SHA-256 `ad558c152b84adfc185706d49d45a61ebe0e2814089782e560ddcc07a7b15bf4`;
- independent proof review: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-oriented-completion-proof-review.md`, SHA-256 `1291745a1f6f8d79382a87ebd1ba4ed34f0394df61908ab104153b6430af3829`.

This is a genuinely different mechanism, not another optimization of the standard structural proof: it changes the cell-dependent `Y`-tie orientation and the first sign-sensitive mixed defect-two layer. The corrected evidence uses the bond statistic `U`, not the earlier false mean-only orientation model. The completed review reports exact checks over all 24 patterns, three aspect Laurent powers and five mean-polynomial coefficient degrees, exact moment identities, a fixed-period period-eight word, 12-point even/17-point odd insertion masses, and a ten-pattern dual yielding the normalized fixed-`k=4` class bound `1/192`.

The comparison that matters is the corrected oriented candidate (`1/192`) against the frozen corrected explicit baseline (`1/144`); no uncorrected orientation variant is used as evidence and no mean-only model is revived. The candidate is therefore material publication leverage, but it is **not part of RC4** and is not silently adopted here.

The independent proof review found no missing leading term, but did find a proof-completeness gap before theorem merge: the oriented boundary transfer and arbitrary-slot transfer are asserted as carrying over and need explicit fixed-quantifier lemmas. If the candidate is integrated in a future authorized revision, the conditional repair list is:

1. state the fixed-period residue-word lemma and its quantifiers for every defect-two composition;
2. add the oriented defect-zero/defect-one cancellation lemma and the uniform higher-defect `O(b^5)=o(N^3)` remainder;
3. state the oriented arbitrary-slot insertion corollary with fixed insertion count, bounded-prefix constant, and the `O(n^{5/2})` movement bound;
4. print the root endpoint-sign table and the exact `AD=C/32`, `PQP=C/64=-3D_primal/8` identities;
5. say “total-sum-zero assignment matrix” wherever the ten-pattern dual is invoked;
6. retain the fixed-`k=4`, fixed-period, bounded-prefix/bounded-insertion scope and explicitly exclude all-`k`, arbitrary-permutation, unbounded-period, and finite-`N` `1/192` claims.

These are **conditional integration requirements**, not repairs to RC4.

### Pending user decision and scope closure

The broader oriented 12/17-point candidate remains **PENDING SCOPE**. The prior user choice between integration and a separate note timed out blank; this review does not infer authorization.

- **If integrated:** RC4 cannot remain the final frozen target. The manuscript would need a new authorized revision, the explicit lemmas above, new source/validation evidence, and a fresh freeze. The present report's RC4 closure verdict would no longer cover the changed paper.
- **If kept separate:** RC4 stays closed at the current standard-orientation 1/144/24-or-29 construction and class-restricted theorem. The candidate can be developed as a separate oriented fixed-`k=4` result without forcing a change to this manuscript.
- **If deferred:** record it as a material pending research direction; do not call it a result of RC4 or treat its absence as a defect.

### Other genuine alternative mechanisms considered

| alternative | material leverage assessment | disposition |
|---|---|---|
| Cell-dependent oriented ties with corrected `U` term | Genuine mechanism change; completed candidate evidence supports a possible 1/192 fixed-`k=4` class result, subject to explicit proof lemmas. | Pending scope; no RC4 integration without authorization. |
| Nonrectangular or irregular cell sets | Could change the degree/mixed-moment profile, but would require a new exact profile, boundary vector, completion, and contrast comparison. No completed evidence supports a claim. | Future research direction, not a revision request. |
| Mesoscopic or growing insertion clouds | Could reach a different interaction scale beyond bounded insertion counts; the current paper only controls fixed bounded insertions. No theorem or effective construction was supplied. | Do not claim; leave as an open direction if desired in later work. |
| Effective conversion of the IFT family | Would materially improve constructivity, but the current proof gives no explicit inverse radius, Jacobian lower bound, or derivative threshold. | No effective-bound claim or appendix added. |
| Global optimization over arbitrary permutations, or aspect optimization at unlisted pattern lengths | Would go beyond the displayed completion results. RC4 does optimize aspect over all positive values for its listed standard-orientation cases; it does not settle arbitrary permutations or every k. | Do not broaden the theorem. |
| Repeating standard LP/structural proof optimization | Does not provide qualitatively new leverage; the exact class-restricted certificates and square/nonsquare aspect results are already integrated. | No duplicate expansion. |

No false mean-only orientation model was counted, and no uncorrected variant was compared against the corrected baseline.

### Alternative-method disposition

No mandatory alternative-method addition is justified. The publication leverage already in RC4 is sufficient to state a clear contribution boundary. The oriented candidate is the only completed, qualitatively distinct material expansion reviewed here; it remains a user-controlled scope decision, not an editorial obligation.

### Uncertainty for Verdict II

The 1/192 conclusion is inherited from the separately recorded candidate/proof-review evidence and is not in the frozen RC4 validation bundle. It is scoped to fixed `k=4`, fixed period/aspect, bounded prefix, and bounded insertion. It is not a finite-`N` inequality, an all-`k` result, or a lower bound for arbitrary permutations. No conclusion is drawn about unexamined growing-period or mesoscopic constructions.

## Immutable identity and final verification record

| member | SHA-256 |
|---|---|
| `main.pdf` | `6715683a872da64a9cf59225caba1bc96d88cda45e20c0e0f932f530b65e5a79` |
| `main.tex` | `6fcac3048b8f39989f91efe11cd5a54cbbeae7bc6a588c4524eb393ee51a50ea` |
| `sharp_four.tex` | `c99f3c8f4a26f629576e8d21b11e0699a3257f5e8d4709e0206c08e2c32e183d` |
| `SOURCE_README.txt` | `1fc3f8b3d9a6f8ea994d718e1f6e2d55e85842faff206feb13ce2957cf90edef` |
| `submission-source.zip` | `79e9bca73f48649ff83fa5ceebaa7059ebefb0f8802a92b5136865cdd49f356c` |
| `validation-source.zip` | `6984ddb7e1bc8a245d70dbdaf2993cca3f21f8247466ac701e89e49f2f450762` |

`main.pdf` has **30 pages**, letter size (612 x 792 pt), and the supplied source is 11-point, one-inch author format. The post-write check confirmed the hashes and page count above; this report does not enter the frozen target package.

**Disposable evidence location:** `/home/jihoon/tmp/tasks/ssal-gen4-editorial/` (renders, PDF extraction, high-resolution crops, contact sheet, and metadata).