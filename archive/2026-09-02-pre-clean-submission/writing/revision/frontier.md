# Saturation frontier — canonical final record

Date: 2026-08-31 KST
Active source: `revision/manuscript.tex`
Frozen baseline: `9e2527b1336b34498854e2ad5d70fe8e8624de0c`

This is the sole frontier. A finding is closed only after integration or an evidence-backed terminal disposition.

## Terminal finding table

| ID | Priority | Status | Finding | Disposition / evidence |
|---|---:|---|---|---|
| PROOF-001 | P0 | CLOSED | Predecessor aggregation omitted defect layers and zero bins. | Successor direct profiles include all `k!` bins, exact class sums, and semantic reconstruction. |
| PROOF-002 | P1 | CLOSED | Same-axis pair-collision cancellation needed a proof for multiple disjoint pairs. | Independent colour-choice derivation proves `2^(k-q)` realizations for `q` repeated pairs; direct class checks agree. |
| PROOF-003 | P1 | CLOSED | Coarse second-order bound had poor exponential and `k^4` dependence. | Replaced as quantitative engine by independent jitter; a hostile audit removed an avoidable factor 3. Final coefficients are cubic in `k`. |
| PROOF-004 | P1 | CLOSED | One-boundary collision estimate retained a spurious `rho^(k-2)` factor. | Recounted one equality event as at most `b A^(k-2)` assignments and used `rb<=A`; manuscript and artifact use the corrected factor-free term. |
| PROOF-005 | P1 | CLOSED | Odd padding used only the range bound and lost factorial scale. | Added exact prefix-pattern decomposition and sharper inequality using `delta_(k-1)`. |
| PROOF-006 | P0 | CLOSED | Exact rectangular formula and BLL `2/9 -> 5/36` correction required source-matched normalization. | Exact composition proof, C++ direct enumeration, independent interpolation, all 24 pattern classes, and primary-source Definition 5.6/Notation 5.1/Theorem 8 comparison all agree. |
| PROOF-007 | P1 | CLOSED | Square leading-vector finite maximization was structurally unexplained. | Derived unique identity minimum for all `k`; explicit six-block family and six finite witnesses show positive dominance for `k>=5`; exact enumeration through `k=12`. |
| PROOF-008 | P1 | CLOSED | First draft of the factorial envelope subtracted defect-one compositions with coefficient `j-1` instead of `j(j-1)`. | Corrected both axes in the manuscript and artifact; a direct composition sum now checks the exact defect-at-least-two envelope, restoring the second-order `O(k^4/N)` remainder. |
| PROOF-009 | P1 | CLOSED | The first normalized multi-boundary estimate omitted the complete-rectangle factor `exp(z/2)` and had finite counterexamples. | Replaced it by `exp(z/2)(exp(y_s)-1-y_s)`, retained the `q=j` layer, added the termwise derivation, and added a regression where the old bound fails but the corrected bound holds. |
| GEN-001 | P1 | CLOSED—INTEGRATED | Square-only leading terms hid aspect dependence. | Integrated full fixed-aspect vector, reciprocal symmetry, exact `k=4` phase transitions, golden-ratio aspect optimum, and improved extremal upper bound. |
| GEN-002 | P1 | CLOSED—INTEGRATED | Three arithmetic subsequences did not exhaust fixed boundary offsets. | Integrated all fixed nonnegative `(r,epsilon)` leading profiles for every fixed `k`. Independent direct interpolation checked both parities. |
| GEN-003 | P1 | CLOSED—INTEGRATED | Exterior-row stability was one-sided and only sufficient. | Replaced with a two-sided kernel theorem for additions and holes, an explicit finite remainder, an iff critical-scale criterion, an exterior-row corollary, and an explicit account of why second-order perturbation terms enter beyond the `sqrt(A)` first-order scale. |
| GEN-004 | P1 | CLOSED—INTEGRATED | Previous relative-balance threshold `k!k^4=o(N)` was an artifact of the coarse ledger. | Exact composition envelopes preserve both factorials and prove relative error `O(k^4/N)` for `k=o(N^(1/4))`; coarse jitter gives absolute balance through `k=o(N^(1/3))`. |
| GEN-005 | P1 | CLOSED—INTEGRATED | The imported BLL lower bound was described as non-uniform in `k` for relative discrepancy. | Added relative-monotonicity: `r! delta_r / C(N,r) <= k! delta_k / C(N,k)`. Thus `k! delta_k(N)/C(N,k) = Omega(1/N)` uniformly for every `4<=k<=N`, while additive `Omega_k(N^(k-1))` constants still depend on `k`. |
| GEN-006 | P2 | CLOSED—OBSTRUCTED | Could the paper determine the exact positive square maximizer for all `k`? | Complete enumeration through `k=12` and exact optimization farther show nontrivial changes; the explicit family gives scale and dominance but not a universal optimizer. Claiming one would be unsupported and disproportionate. |
| GEN-007 | P2 | CLOSED—OBSTRUCTED | Could the `k=o(N^(1/4))` relative threshold be sharpened within the current composition estimates? | Exponential remainders depend on `k^2/sqrt(A)`; without new cancellation their vanishing exactly requires `k=o(A^(1/4))=o(N^(1/4))`. The paper states no optimality claim. |
| CONSOL-001 | P0 | CLOSED—INTEGRATED | `ssal10-high` duplicated the fixed-`k` headline but contained distinct transport, explicit all-order, high-`k`, and obstruction results. | Kept the canonical mechanical selector, proved its exact earthmover identity, and integrated the weighted packet theorem, strip theorem, complementary `7/6` envelope, constants `21/43`, near-top additive regime, square obstruction, and support threshold. The midpoint selector and duplicate headline proof remain provenance only. |
| CONSOL-002 | P0 | CLOSED—INTEGRATED | `ssal13-temp1` overlapped the main theorem but contained a distinct alternating one-sheet cancellation mechanism. | Integrated one compact comparison theorem; retired the vector-rounding proof and the repository as a standalone submission. |
| CONSOL-003 | P1 | CLOSED | Consolidated claims lacked a source-independent verification gate and canonical-status record. | Added `artifact/consolidation_verify.py`, exact checker-schema enforcement in `reproduce.py`, root provenance/status files, and retirement notices in both source repositories. |
| LIT-001 | P1 | CLOSED—CORRECTED | Early drafts underattributed BLL’s full rectangular core. | Manuscript now attributes every complete rectangle to BLL and identifies only the balanced completion and analysis as new. |
| LIT-002 | P1 | CLOSED—CORRECTED | “Every-order explicitness” ignored Cooper’s 2005 Sós permutations. | Added primary citation and `O_k(N^(k-1) log N)` benchmark; novelty is log-free control and stronger exact/structural results. |
| LIT-003 | P1 | CLOSED—BOUNDED | Exact, aspect, extremizer, perturbation, and growing-length claims required refreshed priority searches. | Terminology-diverse primary-source/later-citer searches found no closer public result. Claims remain dated and corpus-bounded in `literature.md`. |
| LIT-004 | P2 | CLOSED—INTEGRATED | Related work omitted 2024–2025 forcing/feasible-region developments. | Added Crudele–Dukes–Noel and Garbe–Král’–Malekshahian–Penaguiao, with qualitative/quantitative boundary. |
| LIT-005 | P1 | CLOSED—INTEGRATED | Closest first-variation/composition predecessors (Kurečka 2022; Král’–Lee–Noel 2024) were missing. | Cited both as permuton-level infinitesimal tools; novelty remains the finite two-sided additions/holes kernel with controlled remainder. |
| EXP-001 | P1 | CLOSED | Standardization and profile notation were not self-contained. | Introduction now defines standardization, induced pattern, profile, and interval discrepancy. |
| EXP-002 | P1 | CLOSED | Mixed defect-two weight table was too abrupt. | Added representative compatible/incompatible tie explanations; independent reviewer confirmed all five types. |
| EXP-003 | P1 | CLOSED | Abstract/roadmap understated the stronger results and had stale constants. | Rewritten around cubic bounds, relative regime, aspect optimization, perturbation iff criterion, and fixed-offset formula. |
| EXP-004 | P2 | CLOSED—INTEGRATED | Conclusion and availability statement were weak or overstated a standalone ancillary package. | Availability now records repository-root invocation and that a standalone `revision/` copy is not a complete reproduction contract. |
| EXP-006 | P1 | CLOSED | Fixed-offset proof divided by `r` even at `r=0`; abstract left core area `A` undefined; `k=2,3` positivity wording contradicted the displayed negative local minima. | Separated the `r=0` case, defined `A` as core area, and stated `Lambda_k>0`. |
| EXP-005 | P2 | CLOSED—DISPROPORTIONATE | Reviewer suggested adding a construction figure. | The exact key orders and explicit formulas are compact and unambiguous; a figure would add TeX complexity/pages without resolving a proof gap. Kept prose self-contained. |
| EDIT-001 | P1 | CLOSED | Handling-editor review found the paper scientifically narrow for Combinatorica. | Integrated four material expansions rather than cosmetic padding: cubic transfer, aspect optimization/extrema, factorial relative balance, and two-sided perturbation transfer. Scientific depth is no longer the dominant submission weakness. |
| EDIT-002 | P1 | EXTERNAL | Declarations, funding, conflicts, contribution/AI disclosure, venue approval, and submission authority are absent. | Author identity/order/affiliation/correspondence and the two confirmed ORCIDs are integrated; the remaining items are explicit external author-controlled gates and are not invented. |
| EDIT-003 | P2 | CLOSED—INTEGRATED | PDF metadata and language tag were absent. | Added title/subject/keywords and `/Lang (en-US)`; full tagged-PDF conversion is not a stated venue requirement and would add fragility. |
| EDIT-004 | P1 | CLOSED—INTEGRATED | The consolidated middle read like a packet of predecessor assets: abstract packet transport interrupted the promised path from critical transfer to the sharper boundary ledger, while the one-sheet comparison had no proof dependency. | Packet transport is now the final structural subsection of the completed boundary decomposition, immediately before the high-pattern-length section; the one-sheet result is isolated in Appendix A. The 27-page length is unchanged. |
| ETHICS-001 | P0 | CLOSED—INTEGRATED | Overlapping working drafts created a disclosure and duplicate-submission risk. | The introduction now states that the present manuscript consolidates and supersedes the sibling drafts and is the sole intended archival submission; retirement notices and the exact source map remain outside the manuscript. |
| ART-001 | P0 | CLOSED | Direct profile audit could omit zero-count patterns. | Full domain equality and exact `k!` bins enforced. |
| ART-002 | P1 | CLOSED | Schema-3 validator could accept correct mass/range under relabelled pattern keys; sparse literal fixtures still permitted coordinated nonidentity relabelling. | Schema 4 reconstructs every profile from semantic labels, compares it with direct enumeration, and the release driver pins canonical hashes of every full profile and complete semantic vector. |
| ART-003 | P1 | CLOSED | Exact formula evidence lacked raw leading vectors. | Schema 4 emits and revalidates square, aspect, fixed-offset, kernel, and envelope vectors; independent literal fixtures pin representatives from every family. |
| ART-004 | P1 | CLOSED | Release contract depended on a mutable test count, accepted skipped tests, and used a stale synthetic fixture. | Exactly 27 unskipped tests enforced; skipped, expected-failure, and unexpected-success reports are rejected. |
| ART-005 | P1 | CLOSED | PATH and user Git/TeX/XDG/Perl configuration could influence reproduction. | Subprocesses receive an explicit allowlist environment, fixed PATH, isolated HOME/TEXMF/XDG roots, and recorded tool paths/hashes; malicious `PERL5OPT`, `PYTHONPATH`, and `TEXINPUTS` smoke probes are inert. |
| ART-006 | P1 | CLOSED | Startup source-load TOCTOU, symbolic-link sources, and writable snapshot risk. | Byte-copy re-execution, rejection of both a symlink `revision/` root and interior links, live/driver/snapshot hash equality, read-only snapshot, and post-run hash/permission checks remain enforced. |
| ART-007 | P1 | CLOSED | The LaTeX recorder check ignored relative `INPUT` paths. | The parser now requires the recorded working directory, resolves absolute and relative inputs, and restricts both to snapshot/output/system TeX roots; a relative escape regression is included. |
| ART-008 | P2 | CLOSED—DISPROPORTIONATE | Copying every `revision/` file makes unrelated notes part of the reproducibility hash. | This is intentionally fail-closed: the source package is small, and hashing all successor files prevents hidden drift. A whitelist would reduce coverage without a current external packaging contract. |
| ART-009 | P1 | CLOSED | A historical mutation screen showed that the suite checked the exact simultaneous coefficient only against a potentially mutable upper-envelope helper, so zeroing the exact ledger or doubling the published envelope could survive. | The existing coefficient test now reconstructs `C_rho(k)` independently and pins the published envelopes literally to `16k^3/(3k!)` and `14k^3/(3k!)` for `2<=k<=100`. |
| ART-010 | P0 | CLOSED | `git diff`/`status` could be bypassed with `skip-worktree` or `assume-unchanged`, so a mutated or missing frozen predecessor could be falsely reported clean. | The driver now enumerates the baseline tree, compares every live blob and executable mode directly, rejects missing/extra/symlink entries, and includes a regression test for index-flag, missing-file, and extra-file attacks. |
| ART-011 | P1 | CLOSED | A coordinated author/PDF-metadata mutation and a packet checker that exercised only total subset mass could pass the previous release contract. | Exact title/author/subject/keywords and visible author names are pinned; packet interpolation now enumerates all pattern profiles for the small boundary-packet model (256 inequalities). |
| ART-012 | P1 | CLOSED | The LaTeX-log gate missed package/class/pdfTeX warnings and underfull boxes despite documentation promising warning/box rejection. | A single tested validator now rejects LaTeX/font/package/class/pdfTeX warnings, overfull and underfull boxes, and undefined references/citations. |
| REP-001 | P1 | CLOSED | Prior generated outputs were historical rather than authoritative after edits. | Final twin reproduction is a mandatory close step; only post-integration schema-4 products will be authoritative. |
| REP-002 | P1 | CLOSED | PDF text, font, warning, visual, and deterministic-product checks could diverge. | Driver checks logs/text/fonts/inputs; final close includes twin byte comparison and visual inspection. |
| REP-003 | P1 | CLOSED | Recording current reproduction hashes inside `frontier.md` changed a source that the recorded manifest itself hashed, so the record could never describe the exact final source tree. | The frontier now names stable twin output locations but leaves product hashes in their out-of-tree manifests; no successor source is changed after the source-exact twins run. |

## Review expansion passes

### Pass A — specialist parallel review

Eight independent lanes covered:

1. theorem-by-theorem combinatorics;
2. novelty/significance and terminology-diverse priority search;
3. exposition/accessibility;
4. artifact/reproducibility attacks;
5. structural mathematical expansion;
6. hostile audit of the BLL coefficient correction;
7. Combinatorica desk/editor fit;
8. meta-referee rejection attempt.

Material outcomes were not merely dispositioned: they triggered the jitter theorem, cubic constants, aspect-dependent leading vector, square extremizers, factorial-preserving relative regime, critical additions/holes transfer, fixed-offset theorem, semantic schema-4 validation, and prose/metadata repairs.

### Pass B — qualitatively different expansion and hostile audits

Independent research lanes pursued leading asymptotics, sharp constants, parameter dependence, converses/tightness, and growing parameters. Separate hostile audits rederived:

- the rectangular aspect formula and `k=4` envelope;
- the nonnegative fixed-offset formula;
- the independent-jitter interaction ledger and sharpened factor;
- the critical perturbation theorem and iff criterion;
- the square-minimum/crossing proof and explicit positive family.

Reported flaws were repaired before integration: malformed ellipsis at `m=2`, undefined run terminology, an avoidable factor 3, and a missing remainder class in the initial perturbation draft.

## Current saturation judgment

No known P0 or P1 issue remains within local authority. Every known potentially material scientific direction—leading constants, aspect dependence, growing length, structural perturbations, converses/tightness, and priority—was integrated or terminally obstructed with evidence. The remaining gates are external author decisions listed in EDIT-002.

Source-exact authoritative twin reproductions are stored at
`/home/jihoon/tmp/tasks/ssal12-consolidation/reproduction-consolidated-v24-{1,2}`.  Their
out-of-tree `manifest.json` files carry the exact source and product
SHA-256 inventories; the twins are byte-identical.  Both runs passed 27
unskipped tests, schema-4 exact audit, frozen-predecessor comparison,
LaTeX/reference/text/font checks, and source-snapshot integrity.  The
27-page US Letter PDF was visually inspected.  This stable record omits
self-referential product hashes so the recorded source remains exactly the
source exercised by the twins.