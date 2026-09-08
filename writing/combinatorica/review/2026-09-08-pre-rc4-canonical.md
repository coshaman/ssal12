# Publication improvement: current canonical record

## User contract

Jihoon chose to integrate the general fixed-k theorem and simpler four-pattern proof into ssal12, rebalancing secondary material within the 30-page Combinatorica target. Preserve 11pt, US letter, one-inch margins, self-contained proofs, and the explicit k-independent primary theorem. No upload, submission, licensing, Git commit or push is authorized by this work. All-author mathematical approval remains required.

Active manuscript inputs remain `main.tex` and `sharp_four.tex`; writing ZIP members remain those two files plus `SOURCE_README.txt`. Exact computational certificates belong in the accompanying `validation-source.zip`, which includes exact paper copies and a standard-library Python replay. Displaced secondary derivations are preserved in `2026-09-08-displaced-secondary-derivations.md` and the frozen predecessor; they are not hidden proof dependencies of the active article.

## Current immutable candidate

`2026-09-08-generalized-rc3/`, 30 pages. All source/PDF/archive files are read-only review inputs. `ARTIFACT.json` records their hashes; its pending-replay text describes freeze time, not current status. The replay subsequently passed without any artifact change.

- main.tex: `b0566c41a6aa1f016927604bf2bb87b6520f169167ec34f91fe54713fea9afa8`
- sharp_four.tex: `1e00f0d5d0c11dc3f924f8d2e4ce2e7fb7ca36ca4ac9b0372b4e918b3d91111a`
- main.pdf: `f0d25cda92124407ad624fbae0822f8f6415fee6283cb204b348ec022a7aafb6`
- submission-source.zip: `eb0c169665a8ffddc8dfe2890915c494a15baba617f847a9e95d2006187e875b`
- validation-source.zip: `81a4f05b80f4eeca3cb21014193f1e7c407de6c12a9a210b2114c0079ef0221d`

## Scientific content

- The explicit, k-independent every-size family Pi_N and optimal fixed-k exponent are preserved, including the proved growing-k regimes.
- The universal fixed-k corollary is improved to `limsup delta(Pi_N,k)/N^(k-1) <= Lambda_k/2^(k-1)+(3k-1)/(k!(k-1)!)`. Its proof uses the ceiling selector's one-sided prefix error, unimodal rank weights, the general boundary proposition and sharp odd padding. It is an upper bound, not an equality or a growing-k estimate.
- At each prescribed positive aspect theta and fixed k, bounded unit insertions attain the centered-assignment LP optimum q_k(theta)/(2k!(k-2)!). The family is nonconstructive and parameter-dependent, separate from Pi_N. Compact moment targets cancel the possibly nonconvergent row term at every size; parity is handled by an odd neutral product list.
- Exact duals show square aspect optimal within the completion classes for k=4,5,7,8. For k=6, the minimizing aspects are exactly rho=2-2sqrt(3)/3 and 1/rho, with q*=(111+5sqrt(3))/60. Three global dual curves and an exact algebraic primal establish this; no unrestricted permutation optimum is claimed.
- The explicit four-point family still uses 24/29 insertions and has limit 1/144. A four-pattern contrast replaces the former seven-pattern proof. Exact rectangle/local formulas, the square polynomial table and BLL coefficient comparison remain active.

## Verification completed

- Writing `./package.sh`: 30-page build and byte-identical rebuild from the source ZIP; all fonts embedded and build guards passed.
- Validation `./package.sh`: all 57 tests pass in live and fresh extracted trees. The last run used a different HOME with TMPDIR/SSAL12_TMP_ROOT unset; it passed and produced a ZIP byte-identical to frozen RC3. Process `proc_f3282ce73706` exited 0. The packager now defaults through HOME/TMPDIR rather than a hard-coded user path.
- Exact certificate checks cover 46,944 pattern inequalities across five square cases and the algebraic k6 optimum, matching dual objectives, square alpha identities and global dual forms. Runtime arithmetic is pure standard-library Q(sqrt(3)), without a solver, numerical root approximation or expression eval.
- Source audit reads the actual D/C matrices, 24-pattern ledger, four-pattern contrast, six-class square table, six-row LP table and numerical rho/q* aliases. Mutations include surd signs/coefficients, normalization and an invalid equality prefix. No canned fixture replaces live source. Qsqrt3 rational hashing/equality was repaired and tested.
- Parent rendered the new dense section and found an overlap missed by the prior editorial review. Scoped `arraystretch=2` now separates all LP-table fractions; parent re-rendered page 27 and confirmed the repair. This is preflight, not a substitute for a whole-paper editorial gate.

## Current full review gates: still pending

Native delegation `deleg_654b7c9b` has two independent full-paper review units, each with two separate verdicts:

1. `sa-0-4fe83f2e`: hostile technical correctness AND structural-strengthening expansion. Report `review/2026-09-08-generalized-rc3-technical-structural.md`; transcript `/home/jihoon/.hermes/cache/delegation/live/deleg_654b7c9b/task-0.log`.
2. `sa-1-4f1dff18`: editorial/auditability AND qualitatively distinct alternatives expansion. Report `review/2026-09-08-generalized-rc3-editorial-alternatives.md`; transcript `/home/jihoon/.hermes/cache/delegation/live/deleg_654b7c9b/task-1.log`.

Both must read the complete RC3 artifact. No earlier hash, partial verdict or favorable label substitutes. Do not edit the manuscript during these gates. Reconcile all concrete findings; any manuscript edit requires a writable successor, fresh packages, new freeze and all full gates again. Failed or incomplete workers do not count as passing.

## Dispositions and recovery evidence

- Cooper pinpoint warning was rejected after fresh primary retrieval confirmed Theorem 3.1 and Proposition 3.4. The older arXiv numbering differs. Evidence: `review/2026-09-08-cooper-pinpoint.md`. Do not repeat a mistaken locator repair.
- The supplement-discoverability finding was accepted: the article names the ZIP, certificate file and replay command. No public upload is necessary for preparing this local submission bundle.
- RC2 technical and structural workers failed on session-storage busy. Structural certificates were recovered and independently rerun, yielding the exact k6 optimum, but those partial reviews did not close RC2 or RC3.
- The stronger universal coefficient has a separate proof review at `review/2026-09-08-universal-coefficient-proof-review.md`.
- The 16-block row and natural grouped H pair direction have exact negative dispositions in `structural-evidence-2026-09-08/`. The earlier mesoscopic worker's finite single-insertion formula omitted collisions; it is quarantined, not a proved construction. Arbitrary growing-prefix rows or other nonseparable geometries remain outside those obstructions.
- Earlier detailed state is preserved in `review/2026-09-08-pre-rc3-canonical.md` and `review/2026-09-08-before-gen2-canonical.md`. Preserve frozen RC1/RC2 and pre-integration artifacts; their verdicts do not close RC3.

## New structural lead pending proof check

The parent derived a potentially stronger relative-balancing regime for the unchanged universal Pi_N: the exact rectangle formula sandwiches each pattern count between collision-free and multiset coordinate counts, and Pi_N lies between nearby complete signed grids. Product estimates appear to give relative error O(k^2/sqrt(N)), hence relative balance for k=o(N^(1/4)). This is materially stronger than the current factorial condition and must be verified or dispositioned before closure. The derivation is in `review/2026-09-08-growing-k-candidate.md`; it was sent to current technical/structural worker sa-0-4fe83f2e. Frozen RC3 is unchanged. If accepted, strengthen the current claim, preserve all proofs within 30 pages (a square-only dimension-search lemma suffices for Sigma_N; retain generality in companion evidence), then rebuild/package/freeze and restart full gates.

## Completion boundary

The current candidate is built, packaged and verified computationally; the two whole-paper review units remain open. Continue through their in-scope findings. Only after complete artifact-matched gates and evidence-backed dispositions may the result be described as 'no supportable revision found by these gates on this artifact.' Do not claim universal saturation, journal acceptance, author verification, or completion from package tests alone. Final delivery should identify the PDF and both ZIPs, explain theorem scope and finite-check limits, and state that all-author approval and external submission remain outstanding.
