# Publication improvement — canonical current record

## Contract

Jihoon approved **integrating the general fixed-k theorem and simpler four-pattern proof, rebalancing secondary material within the 30-page Combinatorica target**. Preserve 11pt, US letter, one-inch margins and self-contained proofs. No submission, upload, public release, Git commit/push, licensing, author communication or all-author mathematical attestation is implied. Parent owns integration and closure; do not ask again for permission to execute the agreed revision.

Only active manuscript inputs: `main.tex` and `sharp_four.tex`. Keep the three-member writing ZIP (`main.tex`, `sharp_four.tex`, `SOURCE_README.txt`) and validation ZIP with exact paper copies. Displaced extremal-square/general complete-aspect material is preserved in `2026-09-08-displaced-secondary-derivations.md` and `../../archive/2026-09-08-pre-generalized-insertion/`; do not advertise claims no longer proved inside the article.

## Current frozen artifact

`2026-09-08-generalized-rc2/` — **30 pages**, created after writing and live/fresh validation passed. Read-only paper/source/archive members; reports go outside this directory. `ARTIFACT.json` records:

- `main.tex`: `1b8709bc8d1a64987c3cb14ec0d0003de68452d0c654781a86097389262dbb19`
- `sharp_four.tex`: `4e46eee55742fe078df1605faf69e950b9d42c0860b07e478f3cf4a3ffacff96`
- `main.pdf`: `095cc3b35a28b10b7a8ef88f04a0117a7ca7e10e7a32d3ae703d88b1305dac13`
- `submission-source.zip`: `cd4020374e3a57ca3947582c9cccab998508ae0e6c2ea78392467c195a97d3aa`
- `validation-source.zip`: `d02e8d43ef9fc9c701c0b92fe6e73ce362530783f865779171048b832e320918`

Frozen validation source is also extracted under `validation-bundle/`. Live `main.pdf` equals writing `release/manuscript.pdf`; archived TeX/source README bytes match live files. All manuscript edits invalidate full gates and require a successor snapshot, never modification of this freeze.

## Surviving science and scope

1. Primary explicit k-independent family Pi_N: discrepancy <14k^3 N^(k-1)/(3k!), hence optimal fixed-k exponent for k>=4. Existing growing-k statements and exact complete-rectangle/local leading formulas remain.
2. Explicit Sigma_N: 24 insertions even, 29 odd, with the five-point neutral rule; normalized four-profile discrepancy tends to 1/144. This is asymptotic, not a finite-N inequality.
3. Four-pattern contrast `-1243+1423+3241-3421` annihilates all additive position-value corrections, has normalized core value 1/36 at every fixed aspect and coefficient norm 4, proving the 1/144 lower bound within the specified completion class.
4. New nonconstructive family Xi_N^(k,theta): for fixed k>=4 and prescribed theta>0, bounded-prefix row plus bounded unit insertions attains the exact assignment-LP constant q_k(theta)/(2k!(k-2)!). Compact moment realization uses Gauss-weight rounding/IFT, product submersion, replication, row cancellation and odd neutral padding. Count and family depend on k,theta; no efficient/small/rational-coordinate realization or growing-k theorem is claimed.
5. Exact certified cases `(k,theta,q,normalized)`: `(4,1,2/3,1/144)`, `(5,1,5/4,1/1152)`, `(6,1,2,1/17280)`, `(7,1,62/21,31/12700800)`, `(8,1,109/28,109/1625702400)`, `(6,6/7,419/210,419/7257600)`.
6. Inversion-symmetrized square dual slopes are `0,0,-1/5,13/42,3/8`. Thus square aspect is optimal within completion classes for k=4,5,7,8, but not k=6. The nonsquare improvement is 0.238% and matters as a structural exception, not a large numerical gain. Best k6 aspect and unrestricted permutation constants remain open in this candidate.
7. Exact square six-class table and scoped BLL coefficient correction remain in the paper. General complete-aspect optimization/classification proofs were displaced, not refuted.

## Verification already complete on generalized-rc2

- Writing `./package.sh`: `BUILD_OK pages=30`, `PACKAGE_OK pages=30`; fresh source-archive rebuild byte-identical.
- Validation `./package.sh`: **53 tests passed live and fresh**, with source binding and reproducible source ZIP. Background handle `proc_efb5f677ddb9` was inspected and exited 0.
- Actual-source audit passes D/C matrices, all 24 ledger entries, four-pattern contrast, all six square polynomial classes/normalization, and the six-row four-column prescribed-aspect LP table `eq:fixed-k-optima`. Ten deliberate source mutations detected.
- Exact certificate audit consumes rational JSON and independently checks primal bounds and dual identities on **46,944** patterns. Six corruption checks include aspect, normalization and square-dual slope. No float solver at validation runtime.
- Parent fixed unsupported-k rejection before factorial enumeration and removed a broken temporary fixture that had replaced actual `main.tex` in source-agreement tests. Tests now consume live/packaged paper bytes; unsupported syntax fails closed.
- These finite/structural checks do not verify universal proofs or execute the nonconstructive family. The complete-paper gates below remain required.

## Active full gates (same generalized-rc2 hash)

Native delegation **deleg_48f61609**, transcripts `/home/jihoon/.hermes/cache/delegation/live/deleg_48f61609/task-{0,1,2,3}.log`. Workers have read-only freeze access and isolated scratch; parent owns all source mutation.

| Gate | Worker | Durable report |
|---|---|---|
| Complete hostile technical | `sa-0-6f67013e` | `review/2026-09-08-generalized-rc2-technical.md` |
| Complete editorial/auditability/all-page visual | `sa-1-51537fba` | `review/2026-09-08-generalized-rc2-editorial.md` |
| Structural-strengthening expansion | `sa-2-c48b1aec` | `review/2026-09-08-generalized-rc2-structural.md` |
| Alternative-method/effective-consequence expansion | `sa-3-a92f67b0` | `review/2026-09-08-generalized-rc2-alternatives.md` |

Structural worker alone investigates whether bounded parametric-LP analysis can finish the k6 best-aspect problem; do not duplicate its search. The alternatives worker explicitly excludes k6 optimization. No gate is satisfied by timeout, stopped worker, old/delta verdict, favorable score, or report without complete coverage. If a real material gain/repair is found, verify it, integrate into writable sources, repair layout/package/audits and freeze generalized-rc3; restart every full gate on that hash. Otherwise disposition all optional suggestions with evidence and record only artifact-scoped completion.

## Evidence/recovery map

- `2026-09-08-generalized-rc1/review/structural.md` found the prescribed-aspect extension and exact k6 aspect6/7 improvement; it is historical expansion evidence, not a terminal rc2 gate. Its raw verifier was inspected and run by the parent.
- `2026-09-08-generalized-insertion-candidate.md` and `2026-09-08-generalized-insertion-review.md` are pre-integration proof notes. Explicit uniform-slot/absolute-binomial repairs were made before integration.
- `2026-09-08-generalized-priority.md`: bounded primary literature check found no matched theorem in accessible checked material. Seymour–Zaslavsky is cited for general averaging/design background only; its full theorem text was inaccessible. Cooper–Dukes and feasible-permuton-region results have different targets. No universal novelty guarantee.
- `2026-09-08-structural-assessment.md`, `2026-09-08-structural-lp-resolution.md` and `structural-evidence-2026-09-08/` preserve exact pre-integration certificates.
- Mesoscopic worker's exact one-insertion cancellation was disproved: old coordinate collisions were omitted. Its construction/asymptotic claims are quarantined in `2026-09-08-structural-mesoscopic-resolution.md`; exact continuum pair data is separate. Natural grouped H pair direction is blocked by the four-pattern dual after additive reoptimization. The 16-block row has exact limit 1277/73728>1/144 and unbounded prefix discrepancy; this rules out that row, not arbitrary new constructions.
- The old RC4 structural worker hit its cap without its report; earlier 'two terminal expansion passes complete' was unsupported and explicitly withdrawn. Recovered history is in `2026-09-07-rc4-expansion-structural.md`.
- Prior canonical detail (including old hashes, fixes, and worker handles) is preserved in `review/2026-09-08-before-gen2-canonical.md`. Old RC4/generalized-rc1 verdicts do not close rc2.

## Successor preparation after RC2 gates

- Technical worker `sa-0-6f67013e` and structural worker `sa-2-c48b1aec` stopped because session storage was busy. They did not produce final complete-paper verdicts; neither counts as passed.
- Structural scratch contained a real exact gain. Parent read and reran `structural-evidence-2026-09-08/verify_global_aspect.py` successfully: all 720 k6 inequalities at rho=2−2sqrt(3)/3, explicit centered primal and three exact dual forms. The best aspect over this completion class is rho or 1/rho, with q*=(111+5sqrt(3))/60 and normalized q*/34560. The lower envelope proof is recorded in `review/2026-09-08-generalized-rc2-structural.md`; this is a parent recovery, not a terminal independent review.
- Alternative-method worker completed a full-PDF pass and found a safe sharper universal-family fixed-k corollary: replace C_1(k) by C_1(k)−1/(k−1)!+1/((k−1)!)^2 using the already proved sharp odd-padding recurrence. Parent verified the algebra; strict improvement is only for k>=3, equality at k2. Its overextension to growing-prefix rows was corrected in the report. It did not establish a new nonseparable construction.
- The editorial worker is still finishing its rc2 all-page review; reconcile its concrete findings before the successor freeze. The current immutable rc2 remains intact and cannot close its successor.
- New validation owner: `sa-0-4437d4ad`, native delegation `deleg_2b4c6a7d`, transcript `/home/jihoon/.hermes/cache/delegation/live/deleg_2b4c6a7d/task-0.log`, progress `/home/jihoon/tmp/tasks/ssal-k6-optimum-validation/progress.md`. Sole ownership `../../validation/**`; no paper edits, no final package until parent stable source. It implements a pure-stdlib exact Q(sqrt3) certificate path and source-bound algebraic aliases, replacing the active rational6/7 witness (preserved in rc2) with the exact optimum. Parent owns manuscript and docs.
- Agreed source interface for successor: keep six-row/four-column `eq:fixed-k-optima`; final row `6&\\rho&q_*&q_*/34560`; definition `eq:k6-aspect-optimum` with `\\rho=2-\\frac{2\\sqrt3}{3},\\quad q_*=\\frac{111+5\\sqrt3}{60}`. Source audit must parse the numerical alias definitions rather than just accept fixed spellings; negative tests must include algebraic/aspect/normalization corruption.
- RC2 repeat packaging was independently run again: PDF, submission-source ZIP and validation-source ZIP remain byte-identical to its manifest. Do not repeat these rc2 checks without new changes.

## Current status: RC3 integration

The writable paper now includes the exact k6 aspect optimum, the stronger universal coefficient corollary, and named supplement/replay instructions. It builds at 30 pages. Parent visually found and repaired overlapping LP-table fractions using scoped arraystretch=2. All 57 tests passed before that layout correction. Updated validation packaging is running as proc_9beff1bcdf68. One portability fix remains: restore a HOME/TMPDIR-based default in validation/package.sh rather than a hard-coded /home/jihoon path. Then package, freeze generalized-rc3, and run fresh whole-paper technical/structural and editorial/alternative-method gates. No old verdict closes RC3. Details of the stronger coefficient proof are in review/2026-09-08-universal-coefficient-proof-review.md; the rejected Cooper warning is reconciled in review/2026-09-08-cooper-pinpoint.md.

## Historical RC2 handoff

**RC2 built and packaged; a verified theorem-level gain requires RC3, not closure.** Reconcile editorial findings, integrate exact k6 optimum and sharper fixed-k corollary in the writable paper, keep 30-page typography and full proofs, synchronize new algebraic certificate validation, rebuild/package/repeat, freeze generalized-rc3, then restart all four complete-paper gates. Continue through in-scope blockers. Authors must approve exact new mathematics/declarations/cover letter; no external submission or Git publication has occurred.
