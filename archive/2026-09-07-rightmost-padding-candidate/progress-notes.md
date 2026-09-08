# Publication improvement cycle — 2026-09-07

## Authority and aim
User explicitly chose strongest credible venue independently per paper; journals and conferences permitted, existing targets not binding. Improve correctness, significance, novelty positioning, logical flow, and professional venue-compliant presentation to practical scientific saturation. No submission, public release, invented author declarations, or guaranteed acceptance.

## Baseline
HEAD: 8eba39340e49414fbb210427a83585d69c4664f3
Existing working-tree edits preserved as baseline; temporary source/PDF backups and binary diff: `/home/jihoon/tmp/tasks/paper-review-20260907/`.

## In progress
- Complete skeptical technical and strengthening review.
- Primary literature/priority and strongest credible venue assessment; same-venue comparison papers.
- Parent editorial/layout and reproducibility assessment.

## Closure standard
Resolve demonstrated defects; disposition material strengthening opportunities using evidence. Rebuild, run full validation, repeat deterministic packaging, visually inspect final PDFs, and review exact final artifacts. Automated referee judgments are sampled evidence, not editorial decisions. Any remaining author-controlled or scientific blockers must be named.

## Parent editorial and format pass

- JAC official guidelines verified live through browser (HTML extraction was challenged): https://link.springer.com/journal/10801/submission-guidelines. Requires 150–250-word abstract, 4–6 keywords, decimal headings, bold matrices/vectors, numbered square-bracket citations, DOI links; recommends official Springer Nature template. Unpublished work must remain inline, not in reference list. Retain version-specific inline preprint references, but tighten them where possible.
- Combinatorica official PDF verified: https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/95445_1085900_493_CCA_Instructions_to_authors_20240627.pdf. Maximum 30 pages at 11pt, US letter, 1-inch margins; consecutive section-based theorem numbering; accessible motivation and exact references. Published layout is not a submission requirement.
- Le–Sander results moved ahead of detailed priority survey; main results and related work now separately navigable. Generic adjacency-matrix notation harmonized with inherited bold-matrix conventions. Elementary n=2 case no longer called a stronger theorem.
- ssal12 logarithmic baseline compressed without removing quantitative comparison or source theorem locations; five subsections added to long Section 7; local page enlargement removed; remains 30 pages. Empty acknowledgments sentence removed while no-funding declaration retained.
- AI disclosures updated to include this cycle's GPT-6 Astra alongside recorded GPT-5.6 use; final author approval/verification remains required.

## Baseline validation

- Le–Sander: `python -I run_all.py --full` passed all 7 checks, including multiplicative cospectrality through n=100000 and direct matrix cross-checks through the documented bounds. Parent log: `/home/jihoon/tmp/tasks/paper-review-20260907/le-full-baseline.log`.
- ssal12: `./validation/run.sh` passed 35 tests (68.769s); dedicated `validation.bll_coefficient_audit` passed, supporting grid-side coefficient 5/36 and permutation-size coefficient 5/288. Logs under the same task root.
- These validate bounded instances of baseline claims; neither proof nor novelty nor acceptance is established by test success.

## Additional scientific opportunity under investigation

For ssal12, the odd-size one-point padding already improves on the even-size complete-rectangle constant. A dedicated independent worker is investigating whether two-point padding at even sizes (and fixed larger parity-matched padding if useful) gives a genuinely stronger all-size four-pattern constant. This is not yet a claimed result. Another worker is checking whether the qualitative midpoint quadrature can be made effective at worthwhile cost.

## Additional parent proof and visual checks

- Read Le–Sander certificate, signed-minimum equality proof and real coordinate-pinching proof independently of the review worker. Removed a redundant pre-proof warning already covered by the maximal-support argument; retained the crucial incomparable-index logic inside the proof. Checked the odd-subgroup Gram argument, descending integrality/PSD step, and complete-multipartite contradiction. No defect found in these arguments by this pass.
- Read all 604 lines of ssal12's original sharp_four.tex. Repaired the bounded-prefix Abel lemma's generic polynomial-weight statement: the uniform estimate now explicitly assumes the polynomial sup-norm bound; actual binomial rank weights are shown to satisfy it. The previous unqualified phrase 'binomial polynomials' did not specify coefficient/argument bounds. This is a hypothesis precision repair, not a change to the applications.
- Downloaded and visually inspected actual publisher PDFs: J. W. and T. Sander, JAC58 (2023), 993–1017, DOI10.1007/s10801-023-01259-x (25pages, SHA256 473ce6b6ef087d46e2e2bb28b41023b9d1c0afb2e296a8aafe2842cd645d8ce4); Beniamini–Lavee–Linial, Combinatorica45 (2025), Article9, DOI10.1007/s00493-024-00127-x (31published pages, SHA256 7e609e05ec08d508d0dc63638aca44f1a9540df473512ae02ae0c1dd6016dba0). Observed subject-specific definitions, theorem labels, structured proof sections and restrained mathematical displays; no imitation of publisher logos, acceptance dates, or production page counts.
- A parent mistyped BLL DOI during one download, then verified both baseline and current manuscripts already contain the correct DOI. No reference defect existed; no correction was made or claimed. This observation was explicitly corrected to the literature worker.

## Integrated substantive strengthening (pending final independent review)

- New all-size Sigma_N has an ordinary normalized-discrepancy limit1/96, not merely a parity-dependent limsup. This improves the prior (1+sqrt5)/192 upper constant by38.1966%. The main universal all-k family Pi_N and its proof are unchanged.
- A new dimension-search lemma independently targets ANY fixed aspecttheta>0 and row-densitylambda∈(0,1). Irrational aspects use a fixed finite irrational-rotation net; rational aspects use a discrete quadratic drift along denominator-spaced candidates. Searchwindowceil(B^(2/3)) contains both witnesses. Irrationalrowdensity then supplies the existing midpoint quadrature lemma.
- Final constructor: aspect3/2; row-density3−sqrt5; common rationalshift109/288;4 rightmost points at evenN and3 at oddN. Their ypositions are floor(v_j b)+j/(m+1), with roots of the exact quartic/cubic in sharp_four.tex. Both parities produce the same moment corrections and profile vector.
- Optimality is scoped to fixed-aspect shifted-row/bounded-rightmost-padding constructions. The exact contrast L4213+L3241−L1243−L4321=1/24 proves the1/96lower bound there. This does NOT establish the optimal constant over arbitrary permutations.
- New manuscript still builds in30pages with11pt, letter,1inchgeometry; no margin enlargement, overflow, missing references or unembedded fonts. Validation worker owns code migration and exact tests; final package not yet frozen.

## Primary-reference repairs

- Cooper locator corrected from nonexistent Theorem4.1/Proposition4.4 to Theorem3.1/proof of Proposition3.4, verified against author-hosted fullPDF https://people.math.sc.edu/cooper/quasirandom.pdf (pp12–14). The finite estimate survives: with I=J=[N], decoupling yields error≤kD N^(k−1) about N^(−k)binom(N,k)^2. Comparing that value with binom(N,k)/k! costs≤k(k−1)N^(k−1)/(2(k!)²). Since D≥1/2, one may take C_k=k+k(k−1)/(k!)². Thus this was a wrong locator, not a false baseline.
- Crudele–Dukes–Noel now links its final journal DOI10.19086/da.122973.
- Odd N=k endpoint now gives the explicit strict inequality beta_k<1<14k^(k+2)/(3k!). No theorem change.
- Technical review's request to repeat the already-defined W and U weights near Abel is optional and would duplicate the later full formulas; existing corrected size hypothesis and proof are sufficient.
- Effective-rate branch not inserted: the old dimensions are superseded; the new constant and exact classoptimality are materially stronger, whereas a weak convergence rate would consume proof/pages without changing the main result. No rate beyond the written proof is claimed.

## Reopened material expansion after RC1 freeze

The rightmost-only1/96 optimum is not an obstruction to arbitrary insertion positions. Parent tested the full additive permutation-matrix correction relaxation for finite interior padding; it reaches1/144 at squareaspect1. The result is recorded in2026-09-07-interior-padding-relaxation.json and is NOT yet an attained construction. A dedicated worker is testing exact integer multiplicities on a5x5 rational node grid. Univariate weights(1,2,3,2,1) at(0,1/4,1/2,3/4,1) integrate cubics exactly; their tensor supplies81neutral insertions and can change parity. Parent derived the candidate broader exact contrast L1342+L1423+L3241+L4213−2L1243−L3412−L4321=1/18, annihilating ANY additive permutation-matrix correction. Absolute coefficient sum8 would certify1/144 as optimal in the enlarged finite-padding class. Needs exact feasibility/proof verification before manuscript changes. RC1 reviews remain evidence on their own hash only; they cannot close a later stronger candidate.

Primary verification of Crudele–Dukes–Noel: downloaded publisher-formatted arXivv4 PDF https://arxiv.org/pdf/2303.04776v4 (SHA2561f575c470461d9042d1f97bd5f3e3ae4a1e38bbe9f4ada4b44bc6233ebec3e28); its first page explicitly prints DiscreteAnalysis2024:8,26pp and DOI10.19086/da.122973. Direct journal scrape timed out and two DOI-metadata services returned404, but these do not override the primary printed DOI. No citation correction is warranted beyond the already-added final DOI.

Parent exactly verified the enlarged-class contrast: weighted permutation matrices cancel entrywise, and weighted h coefficients (theta^-1,constant,theta) are(0,16/3,0), hence contrast1/18 and lowerbound1/144. See2026-09-07-interior-contrast.json. Interior worker reports purequarter-grid integer infeasibility; this is not a geometric obstruction. Mixed quarter/third grids and an exact Bernstein-collocation inversion are under test. Exact fallback: double-center target36C; invert4x4 collocation on{0,1/q,2/q,3/q}² to obtain signed atom counts, increase q in{6,12,24,48} to clear denominators, then add positive composite-Simpson tensor to remove negative counts. Add the81neutral quarter-grid tensor to flip parity. Large fixed padding is mathematically valid but compact counts are preferable. Do not stop at a numerical relaxation or an unverified feasibility claim.

Current safe fallback if the broader insertion branch is blocked: RC1 is a fully specified30-page1/96 manuscript; its matching validation implementation completed the full suite and BLL audit (worker transcript deleg_1ea081ad/task-0.log). No code or paper claim of1/144 has been made. Fresh full RC1technical/editorial reports are in progress. Any1/144integration must get a new immutable RC and fresh complete reviews; retain earlier gate identities as historical evidence, not terminal votes.

Parent validation inspection found and repaired an actual source/code mismatch in the1/96fallback: manuscript usesPi_N for ALL N<101, but worker code fell back only for tiny invalid core sizes. The cutoff now matches exactly; added an exhaustive N1..100 equality regression, moved geometry checks to101..151, and replaced misleading small fallback profile tests with actualnewSigma_N profiles at101and102. All11SharpFourCompletionTests pass in8.618s. This repair changes validation only, not frozenmanuscript. A future1/144constructor must again match its written finite cutoff exactly.

Additional insertion/1/144 exact-term searches were attempted and saved in2026-09-07-insertion-priority-search.json. Retrieval was mostly irrelevant; these results are NOT evidence of exhaustive novelty clearance. The venue/novelty assessment continues to rest on the inspected primary papers and bounded recent-work search, with residual priority uncertainty stated explicitly.
