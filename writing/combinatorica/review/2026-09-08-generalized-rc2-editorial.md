# Complete-paper editorial, auditability, and venue-fit review

**Candidate:** `2026-09-08-generalized-rc2`  
**Target:** COMBINATORICA  
**Review date:** 2026-09-08  
**Review type:** author-side final gate; not an external referee report, acceptance prediction, novelty guarantee, or author-approval assumption.

## Parent disposition of findings

M1 was independently checked and rejected: a fresh retrieval of the exact author-hosted Cooper PDF cited by this review contains Theorem 3.1 and Proposition 3.4 with the required decoupling proof. See `2026-09-08-cooper-pinpoint.md` for the URL, PDF hash, version and decisive locations. The manuscript locator is retained. M2 is accepted for the successor: name the separate `validation-source.zip` supplement, the exact certificate file, and replay command in the article. Conditional production requirements remain acceptance-stage items, not permission to upload or to change the author-format contract. This is a parent reconciliation of the completed review, not a new verdict on the successor.

## 1. Gate result

**Editorial gate: pass with two pre-submission repairs and two conditional production checks.** The frozen PDF is a coherent 30-page manuscript in the requested author format. I found no visible clipping, overfull material, unresolved cross-reference, or broken bibliography item. The central universal construction, the separate parameter-dependent nonconstructive completion theorem, and the finite certificate evidence are distinguished in the prose. The two repairs below are concrete auditability/citation risks rather than findings that the mathematics is false.

The review does **not** certify every proof step or establish acceptance. The supplied checker itself is intentionally narrower than the mathematical claims, and the report preserves that boundary.

## 2. Immutable identity and verification

Frozen package reviewed read-only:

`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc2/`

The active manuscript inputs are exactly:

- `main.tex` — 1,439 lines;
- `sharp_four.tex` — 868 source lines; these are the only TeX inputs named by `SOURCE_README.txt`.

The frozen `ARTIFACT.json` and independent hashing agree on:

- `main.pdf` SHA-256: `095cc3b35a28b10b7a8ef88f04a0117a7ca7e10e7a32d3ae703d88b1305dac13`;
- `main.tex` SHA-256: `1b8709bc8d1a64987c3cb14ec0d0003de68452d0c654781a86097389262dbb19`;
- `sharp_four.tex` SHA-256: `4e46eee55742fe078df1605faf69e950b9d42c0860b07e478f3cf4a3ffacff96`;
- `submission-source.zip` SHA-256: `cd4020374e3a57ca3947582c9cccab998508ae0e6c2ea78392467c195a97d3aa`;
- `validation-source.zip` SHA-256: `d02e8d43ef9fc9c701c0b92fe6e73ce362530783f865779171048b832e320918`.

PDF/build facts:

- 30 pages exactly;
- 612 x 792 pt (US letter);
- source declares `11pt,letterpaper` and `geometry` margin `1in`;
- final PDF has embedded Type 1 fonts and no encryption/JavaScript;
- fixed build command from `SOURCE_README.txt` was run in a disposable copy with `TZ=UTC SOURCE_DATE_EPOCH=1788307200 FORCE_SOURCE_DATE=1 latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`;
- rebuilt PDF SHA-256 was exactly the frozen hash above (byte-identical);
- final build log had zero `Overfull \\hbox`, `Underfull \\hbox`, undefined-reference, multiply-defined-reference, `LaTeX Error`, or unresolved-citation matches.

## 3. Validation and auditability evidence

I copied the validation bundle to `/home/jihoon/tmp/tasks/ssal-gen2-editorial/replay/`, never wrote the freeze, and ran its package command there. It returned:

`VALIDATION_PACKAGE_OK tests=53`

The resulting deterministic reports state:

- `MANUSCRIPT_AGREEMENT_OK`: displayed `D` and `C` matrices, the `1/192` and `AD/32` relations, the complete 24-pattern `288L` ledger, the four-pattern contrast, the six-row square `k=4` polynomial table, and all six rows of `eq:fixed-k-optima` agree with the active TeX;
- all six displayed fixed-`(k,theta)` rows agree with exact rational primal/dual certificates;
- `LP_CERTIFICATE_AUDIT_OK`: 46,944 exact pattern inequalities/dual constraints across `(4,1),(5,1),(6,1),(7,1),(8,1),(6,6/7)` were checked without a runtime solver;
- deliberate in-memory corruptions of matrix entries, ledger/contrast terms, table values, normalization, aspect, and certificate data were detected;
- the exact certificate table reports `q=2/3,5/4,2,62/21,109/28,419/210` for those six cases, with the displayed normalizations in the package report.

The zip contracts also pass in the disposable replay: `submission-source.zip` contains exactly `main.tex`, `sharp_four.tex`, and `SOURCE_README.txt`, byte-for-byte matching the active sources; `validation-source.zip` contains the validation source and exact paper copies. The package README correctly says that these checks do **not** verify arbitrary TeX, prose, proof steps, the inverse-function-theorem proof, the universal construction, the general nonconstructive family, asymptotic limits, or claims outside the listed displays.

The disposable artifacts, renders, extracted text, rebuild, and validation replay remain under:

`/home/jihoon/tmp/tasks/ssal-gen2-editorial/`

## 4. Reconstructed claim/dependency flow

The manuscript's logical architecture is coherent and, importantly, keeps its quantifiers visible.

1. **Definitions and objective (`main.tex`, Introduction).** Pattern counts and the profile discrepancy `delta_{pi,k}` are defined before use; the uniform target is `binom(N,k)/k!`.
2. **Universal all-size family (`Pi_N`).** A signed two-sheet rectangle is completed by a mechanical partial row for even sizes; odd sizes use a one-point northeast padding. The coordinate keys in (3) define the two total orders. The partial-row prefix estimate and the weighted-variation argument control the only nonuniform boundary term. The independent tie-breaking coupling shows that collision-free configurations and isolated same-axis collision pairs are pattern-uniform; interacting collisions are lower order. This yields the even bound, then odd padding and the growing-`k` consequences yield Theorem 1.1.
3. **Exact rectangular profile.** The composition/colour-word partition gives an exact binomial formula for every complete two-sheet rectangle. The defect-zero and defect-one layers are uniform; the defect-two layer is reduced to three local statistics. The square `k=4` specialization is then audited by its six exact polynomial classes.
4. **Fixed-aspect completion theory (`sharp_four.tex`).** A shifted mechanical selector gives bounded prefix discrepancy and a boundary vector `q_{k,t}(b,R)`. Midpoint quadrature supplies irrational row-density targets; a separate dimension-search lemma supplies any prescribed aspect and row density. The uniform insertion expansion converts bounded insertions into an assignment-space correction plus the boundary term.
5. **Finite LP and realization.** `q_k(theta)` is the exact finite distance of the local vector to the centered assignment subspace. A moment map plus a rank argument and the inverse function theorem realizes a compact set of centered corrections with a fixed finite list size. This gives the parameter-dependent family `Xi_N^(k,theta)` and the matching lower bound within the explicitly scoped bounded-prefix/bounded-insertion class.
6. **Explicit `k=4` sharp family.** The cubic-root construction gives `Sigma_N` with 24 or 29 insertions, the displayed four-pattern contrast gives the `1/144` lower certificate, and the all-size upper/lower conclusion is stated separately.

The dependence on external mathematics is stated rather than hidden: the fixed-`k` lower order in Theorem 1.1 uses the Beniamini--Lavee--Linial result, and the all-size logarithmic baseline cites Cooper. The analytic reduction and moment-realization argument are presented in the article; the exact finite certificate data are supplementary evidence, not premises silently substituted for proofs.

### Quantifier/scope check

This is a strong point of the revision. The text says that `(Pi_N)` is explicit and independent of `k` (abstract and `main.tex:141--169`). It separately calls the fixed-`k`, prescribed-`theta` completion theorem **nonconstructive**, says its family may depend on both parameters, and says it neither replaces `Pi_N` nor optimizes over arbitrary permutations (`main.tex:188--200`; `sharp_four.tex:1--12`; Theorem 8.6). The LP/certificate claims are likewise limited to finite prescribed-aspect data. I found no supported universal-to-parameter-dependent quantifier collapse.

## 5. Notation, self-containedness, and declarations

- The main definitions (`st`, pattern counts, profile, discrepancy, interval discrepancy, signed cell set, coordinate keys, compositions, Bernstein vectors, centered matrices, assignment subspace, and `q_k`) occur before their substantive use or are clearly introduced in the adjoining section.
- `sharp_four.tex` is correctly an input fragment rather than a standalone manuscript; the source README makes this explicit.
- Cross-file labels and references resolve in the rebuilt PDF. A scan over both TeX inputs found all 14 bibliography keys used and no unresolved citation; the bibliography has no unused key once citations in `sharp_four.tex` are included.
- Funding, competing-interest, data-availability, and generative-AI declarations are visible on page 30. The AI paragraph states that GPT-5.6 and GPT-6 Astra assisted with searches, proof exploration/checking, auxiliary computation, and editing, and assigns responsibility to the authors. I do not treat that statement as independently authenticated.
- The “No external datasets” wording is compatible with the package being mathematical verification material rather than a dataset. The exact certificate package should nevertheless be made discoverable as described below.

## 6. Mandatory or high-priority repairs

### M1 — verify and repair the Cooper pinpoint citation

**Location:** `main.tex:125--126`, page 2. The text attributes the finite estimate
`delta_{pi,k} <= C_k D(pi) N^(k-1)` to “Theorem 3.1 and the proof of Proposition 3.4” of Cooper.

This locator is edition/version-sensitive and did not match the numbering in the author-hosted/published-version material checked during this review (the corresponding discussion is organized under different section/proposition numbering in the checked copy). Before submission, authors should verify the exact edition intended by the bibliography entry and replace the locator with the correct theorem/proposition/corollary, or cite the result without a pinpoint and give a short derivation. This is a citation-production repair, not a claim that the estimate is false.

### M2 — make the exact-certificate artifact externally discoverable

**Locations:** `main.tex:1320--1324`, page 30; `SOURCE_README.txt:18--21`; the separate `validation-source.zip`.

The PDF says that the exact rational primal/dual certificates and an independent checker are in “the accompanying validation package,” but the manuscript does not name an archive, stable URL/DOI, repository commit, or checksum. The submission source archive intentionally contains only the two TeX inputs and its README; the validation archive is separate. A reader who receives only the manuscript cannot reconstruct the six dual certificates from the PDF (the table gives the approved values, not all certificate arrays).

If the certificate claim remains in the paper, attach `validation-source.zip` as supplementary material or provide a stable public artifact link and state the exact replay command. Include the archive name/version and, preferably, the certificate/source hashes. Keep the package's scope sentence: finite exact-table agreement is not verification of the universal proof, IFT proof, or nonconstructive family. This is the single most important auditability repair.

## 7. Conditional and optional improvements

### C1 — final-production format checklist (conditional on acceptance)

The current author-format PDF meets the 30-page rule and renders the inline `picture` schematic correctly. The official COMBINATORICA instructions checked for this review require, for the final version, separate vector figure files, an abbreviated running title of at most 35 characters, affiliations/e-mail addresses, and MSC codes. The current source already contains affiliations/e-mails and MSC codes, but has no separate figure file and no abbreviated running title. This is not a submission blocker for the current article-format PDF; it should be recorded as an acceptance-stage production item.

### O1 — one low-cost page-flow improvement

Page 14 begins with the continuation “Then” and the displayed defect-two formula after the statement began on page 13. The statement remains readable and no equation is clipped, so this is not a gate failure. If the layout is being touched for another reason, keeping the `Lemma 7.2` statement together would reduce the reader's need to turn pages. Do not spend a revision solely on this if it would disturb the verified 30-page layout.

The exact-profile/defect-two displays on pages 13--17, the finite certificate table on page 27, the matrices/cubic data on page 28, and the ledger on page 29 are dense but legible at the rendered-page zoom used here. I found no basis for a blanket font-size or cosmetic redesign recommendation.

### A1 — author-only compliance confirmations

Before submission, a human author should confirm that (a) all authors approve the AI-disclosure wording and the statement of responsibility, (b) the funding/conflict statements are current, (c) the preprint/reference metadata and citation locators are current, and (d) the artifact can actually be accessed by the intended reader. I did not assume any of these approvals.

## 8. Full rendered-page coverage

All 30 pages were rendered from the frozen PDF at 180 dpi (individual page images plus five six-page contact sheets and fifteen two-page vertical review groups). Every page received an individual visual pass; dense/new-proof/table pages received individual zoom inspection. The page table records the content and visual result. “Clear” means no visible clipping, overlap, margin breach, malformed glyph, or unreadably compressed display was found; it does not mean the underlying proof was independently certified.

| Page | Main content inspected | Visual result |
|---:|---|---|
| 1 | Title, authors/affiliations, abstract, keywords, MSC | Clear; title/abstract and author block fit the page. |
| 2 | Introduction definitions, prior-work framing, Cooper baseline | Clear; displayed definitions/equations and citations legible. Citation pinpoint is the M1 issue. |
| 3 | Main theorem, contributions/scope, coordinate-key setup | Clear; no clipped theorem or display. |
| 4 | Two-sheet/partial-rectangle schematic and construction start | Clear; schematic labels/caption readable, no overlap. |
| 5 | Mechanical selector and weighted boundary estimate | Clear; dense displays remain legible. |
| 6 | Variation/Abel estimate and completion setup | Clear; proof continuation and section transition are readable. |
| 7 | Exact cancellation and independent tie-breaking setup | Clear; matrices and collision classes are not clipped. |
| 8 | Jitter/coupling proof and bad-configuration count | Clear; dense proof has normal margins and readable displays. |
| 9 | Boundary classes and partial-row contribution | Clear; long formulas fit and remain readable. |
| 10 | Even-order bound and normalized error estimate | Clear; no overfull display or bad break. |
| 11 | Odd-order padding lemma and completion proof | Clear; theorem/lemma transition is not stranded. |
| 12 | Growing-`k` conclusion and exact-rectangle section start | Clear; displayed asymptotic and section heading fit. |
| 13 | Exact rectangular profile formula; defect-two setup | Clear; formula continues logically to page 14. |
| 14 | Defect-two formula and local collision cases | Clear but dense; the “Then” continuation is O1 only. |
| 15 | Mixed defect-two cases and normalized local terms | Clear; no table/display clipping. |
| 16 | Local-statistics reduction and fixed-aspect conclusion | Clear; proof completion and transition are readable. |
| 17 | Exact `k=4` six-class table and start of sharp-family section | Clear; pattern lists/fractions/table number are matchable at zoom. |
| 18 | Shifted selector and boundary-leading setup | Clear; selector definitions and estimates fit the page. |
| 19 | Proposition 8.2 and `q_{k,t}(b,R)` boundary vector | Clear; displayed proposition and q definition legible. |
| 20 | Boundary proposition proof and colour-sum/Abel calculation | Clear; long display and paragraph fit the margins. |
| 21 | Midpoint quadrature and dimension-search lemma statement | Clear; small displays and the page-bottom lemma are readable. |
| 22 | Dimension-search proof and insertion representatives | Clear; insertion formula and section transition legible. |
| 23 | Uniform fixed-`k` insertion expansion proof | Clear; dense proof displays have no clipping or overlap. |
| 24 | Moment map, centered matrix space, local inverse statement | Clear; compact definitions and display are readable. |
| 25 | Inverse-function-theorem realization and fixed-`k` theorem start | Clear; no bad break or margin violation. |
| 26 | Fixed-`k` theorem proof and finite LP setup | Clear; continuation into the certificate definition is readable. |
| 27 | Dual certificate definition and six-row exact table | Clear; all fractions, headers, and rows are legible. |
| 28 | Exact four-point cubic roots, matrices, insertion list | Clear; matrices and root data are readable and uncut. |
| 29 | All-size four-point theorem, ledger, contrast, conclusions | Clear; dense ledger and theorem displays fit the page. |
| 30 | Funding, competing interests, data/AI declarations, bibliography | Clear; `\small` bibliography and DOI lines remain readable, with no clipping. M2 is discoverability, not a page-layout defect. |

## 9. Venue fit

The official COMBINATORICA instructions checked for this review state a maximum of 30 pages in 11-point LaTeX on US letter paper with 1-inch margins, ask for a brief abstract, favor consecutively numbered theorem-like results, and emphasize clarity, motivation, background, and exact references. The official aims/scope page describes combinatorics and theory of computing, including combinatorial structures, optimization, geometry/number theory, algorithms, complexity, randomization, and explicit construction, with emphasis on general techniques and unifying principles.

This manuscript fits that scope directly: permutation patterns, discrepancy, explicit construction, exact profile enumeration, and finite-dimensional/LP structure are central rather than incidental. The verified PDF is exactly 30 pages in the specified author format, has a brief abstract, uses section-numbered theorem-like environments, gives MSC codes, and supplies a substantial reference list. The main venue-risk is therefore clarity/auditability at submission—not a mismatch of subject or length. The 30-page conclusion is only for the stated author format; journal production reflow can change pagination.

Sources checked: official Springer COMBINATORICA instructions PDF (length/style/final-production requirements) and official aims-and-scope page, accessed 2026-09-08. No acceptance or novelty conclusion is drawn from venue fit.

## 10. What was not checked / limits

- I did not independently re-prove every analytic or combinatorial step, the inverse-function-theorem argument, the universal `Pi_N` construction, the general nonconstructive family, or the asymptotic limit arguments. The finite checker explicitly excludes those tasks.
- I did not execute the nonconstructive family as a general realization procedure, nor certify claims outside the displays covered by `manuscript_agreement` and `certificate_audit`.
- I did not perform a complete historical literature/novelty search. I performed the targeted Cooper locator check and read the supplied venue guidance; authors should verify all references and current preprint metadata before submission.
- I did not test an external/public artifact URL, supplementary-upload workflow, or a clean machine beyond the disposable local replay/build. The artifact-discoverability repair is consequently conditional on how the submission is packaged.
- I did not verify author consent, funding/conflict status, privacy of e-mail addresses, or compliance with the latest AI-disclosure policy; those are human author/venue actions.
- The review concerns only the frozen `2026-09-08-generalized-rc2` package. Later successor work or recovered technical results were not used to alter this verdict.

## 11. Final re-verification

The frozen package remained unchanged after the review. The report itself is outside the freeze at:

`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-generalized-rc2-editorial.md`

The exact frozen PDF hash and 30-page count remain as recorded in Section 2; the disposable validation replay and byte-identical rebuild remain under `/home/jihoon/tmp/tasks/ssal-gen2-editorial/`.