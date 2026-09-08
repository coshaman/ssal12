# Publication improvement: canonical current state

## Confirmed scope and authority

Jihoon approved integrating the general fixed-k theorem and four-pattern proof into ssal12, with secondary material rebalanced inside a 30-page Combinatorica author-format target. Preserve 11pt, US letter, one-inch margins, the primary explicit k-independent family, and self-contained active proofs. No upload, submission, license acceptance, author communication, or Git publication has been performed or authorized as a required step.

The later question asking whether to adopt the broader oriented 1/192 construction **timed out with no answer**. Do not record that option as approved. RC4 remains the confirmed active submission target; the oriented result is a separate, proof-reviewed research candidate pending user scope choice.

## Active frozen candidate: generalized-RC4

Directory: `2026-09-08-generalized-rc4/`. Paper/source/archive members are immutable; write review reports outside it. The current live manuscript matches this freeze.

- PDF: **30 pages**; SHA-256 `6715683a872da64a9cf59225caba1bc96d88cda45e20c0e0f932f530b65e5a79`.
- `main.tex`: `6fcac3048b8f39989f91efe11cd5a54cbbeae7bc6a588c4524eb393ee51a50ea`.
- `sharp_four.tex`: `c99f3c8f4a26f629576e8d21b11e0699a3257f5e8d4709e0206c08e2c32e183d`.
- Writing ZIP: `79e9bca73f48649ff83fa5ceebaa7059ebefb0f8802a92b5136865cdd49f356c`.
- Validation ZIP: `6984ddb7e1bc8a245d70dbdaf2993cca3f21f8247466ac701e89e49f2f450762`.
- All members and source copies were parent-verified. Full identities are in `ARTIFACT.json`.

Deliverables remain `main.pdf`, `release/submission-source.zip`, and `../../validation/release/validation-source.zip`. The writing ZIP has exactly `main.tex`, `sharp_four.tex`, and `SOURCE_README.txt`; the validator includes exactly two manuscript copies. Do not add extra LaTeX inputs or silently weaken the source-reader coverage.

## Science in RC4

1. The original explicit universal Pi_N and optimal fixed-k exponent remain intact. Theorem 1.1(iv) is strengthened to **relative balance for k=o(N^(1/4))**, with uniform relative error O(k^2/sqrt(N)). The proof uses nearby-grid containment and correctly distinguishes falling lower and rising upper factorials. It does not make the moment-realization theorem uniform in k.
2. A one-sided mechanical rank bound and the boundary-leading proposition give the additional fixed-k limsup bound Lambda_k/2^(k-1)+(3k-1)/(k!(k-1)!), not an equality.
3. Exact rectangular profiles and local leading formulas remain. The general prescribed-aspect bounded-insertion theorem is fixed-k and nonconstructive, not optimality over arbitrary permutations.
4. Exact standard-orientation certificates establish square-aspect optima for k=4,5,7,8. For k=6 the exact minimizing aspects are rho=2-2sqrt(3)/3 and 1/rho, with q*=(111+5sqrt(3))/60. The finite certificate is over Q(sqrt(3)).
5. The active explicit Sigma_N still uses **24/29 insertions in its eventual branch**, with a finite fallback, and has four-pattern limit **1/144**. Its four-pattern lower-bound proof is scoped to the standard-orientation completion class.
6. General weighted-rank and independent aspect/density-search material were preserved in `2026-09-08-displaced-secondary-derivations.md`. The active paper has the sharper mechanical-row lemma and only the square dimension-search case needed for Sigma_N. No active proof relies on omitted companion material.

## Verification completed

- Writing package builds at 30 pages and fresh-extract rebuilding is byte-identical.
- Both live and fresh validation suites passed **59 tests**. Latest complete run: `proc_7ac6c77ab062`, exit 0, `VALIDATION_PACKAGE_OK tests=59`.
- Exact finite LP checking covers **46,944** pattern constraints, rational/Q(sqrt(3)) arithmetic, three global k6 dual forms, and square-dual alpha identities. No numerical solver runs in the published validator.
- Source agreement reads actual D/C, ledger, four-pattern contrast, six-class square table, six LP cases, and rho/q* alias definitions; negative mutations include surd coefficients/signs and prefixed-alias syntax.
- New runtime tests check the actual grid embedding through order128, direct envelope counts through order20/k4, and one-sided rank bounds through18 columns/k6. These support ingredients, not universal asymptotic proof verification.
- Parent visually checked the new relative comparison and proof continuation. A real LP-table fraction overlap was repaired earlier with scoped arraystretch=2. No font/margin shrinking was used.
- Validator packaging uses HOME/TMPDIR-based temporary paths; an alternate-HOME replay passed at RC3. The extracted supplement's replay instructions are separate from full-repository release regeneration.

## Completed RC4 full-paper gates

- The first technical/structural worker hit its call cap. Its full incomplete summary was recovered from child session `20260908_074216_74ce9c`, message 6117262, and saved as `review/2026-09-08-generalized-rc4-incomplete-technical-recovered.md`; it is not counted as a pass.
- The replacement complete analytical review is `review/2026-09-08-generalized-rc4-technical-structural-completion.md`. It reports no mandatory technical repair and no additional confirmed-scope structural revision after reading the full exact RC4 source, with explicit proof-coverage and scope limitations.
- The completed all-page editorial/auditability and alternative-method review is `review/2026-09-08-generalized-rc4-editorial-alternatives.md`. It found no mandatory manuscript, citation, declaration, auditability or presentation repair. Parent corrected two descriptive report phrases, not the manuscript.
- Both completed reports identify the exact RC4 PDF hash above. Optional presentation/research suggestions do not alter the current artifact: larger effective bounds, arbitrary-permutation optimality, and unproved higher growing-k regimes are not claimed. The proved orientation candidate remains pending user choice, not rejected or automatically incorporated.

Within the confirmed RC4 scope, no supportable mandatory revision was found by these complete-paper gates. Specific optional signposting dispositions and a family/evidence map are in `READER_GUIDE.md`: the article already states the needed scope and proof estimates; duplicate maps, raw endpoint values and another parity figure were not inserted at the expense of printed proofs. This is not unconditional scientific saturation or external acceptance. Any later manuscript edit requires a new freeze and full gates.

## Separate orientation candidate: pending user decision

Files: `review/2026-09-08-oriented-completion-candidate.md` and `review/2026-09-08-oriented-completion-proof-review.md`; exact data/scripts in `structural-evidence-2026-09-08/orientation/`.

- The first mean-only model and its 5/1152 output were **falsified**: same-cell pairs require a bond statistic U(tau). Never use the old `conditional-certificate.json` as a real construction.
- The corrected k4 model has 360 exact formal coefficient identities and 2,112 lower-defect row-mask checks. It gives q=1/2 at aspect1 and mean orientation eta=1/4; a ten-pattern centered-assignment dual yields the larger-class lower bound.
- Four explicit cubics, one copy of each root, give 12 even insertions; the same neutral five-point tail gives17 odd. Exact moments and24 endpoint-sign checks pass. The proposed all-size limit is **1/192**, 25% below1/144, optimal within the stated fixed-period row-orientation completion class, not over arbitrary permutations.
- A focused independent proof review supports the candidate, requiring explicit interface lemmas and scope in any manuscript integration. It is not a final integrated-paper review and the active constructor has NOT been replaced.
- User-facing choice: integrate this stronger result while preserving the primary theorem and moving secondary details if needed for30pages, or retain RC4 and develop it as a separate note. The question timed out; leave this decision open and visible.

## Prior findings and wider task

- Cooper's author-hosted PDF really has Theorem3.1 and Proposition3.4; the contrary review warning was rejected after primary-source checking. See `review/2026-09-08-cooper-pinpoint.md`.
- The RC3 structural report dropped +k-1 in one upper-bound transcription. Its parent correction and the actual RC4 rising-factorial proof fix this; do not copy the erroneous display.
- The 16-block row and natural H-pair directions have scoped negative evidence. Old mesoscopic finite one-insertion counts omitted collisions and are quarantined. Higher relative regimes need new uniform per-pattern control; see `review/2026-09-08-relative-regime-frontier.md`.
- Older detailed state is in `review/2026-09-08-pre-rc4-canonical.md` and earlier archives.
- Le–Sander now has a separately reviewed 22-page PSD-RC2, with its positive-part proof and both-support odd-component extension. Full8 and fresh-smoke8 passed and the archive repeated byte-identically. Its current record is `/home/jihoon/paper_ssal/Le-Sander-Conjecture/validation/journal-of-algebraic-combinatorics/review/IMPROVEMENT_2026-09-07.md`. Neither paper's checks substitute for the other's; author/submission decisions remain external.

## Completion boundary

The confirmed RC4 and Le PSD-RC2 artifacts now have completed scope-matched review gates and passing packages. The separate orientation target choice remains a user-dependent boundary, not a rejection or approval. No unconditional scientific saturation or journal acceptance is claimed. Authors must verify/approve exact mathematics, declarations, supplements and cover letters; no external submission or Git publication has occurred.
