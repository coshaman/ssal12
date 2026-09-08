# Frozen RC4 analytical technical gate and structural-strengthening disposition

**Review date:** 2026-09-08 KST  
**Frozen package:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc4/`  
**Review output:** this report only; the frozen paper, supplement, and validation sources were treated as read-only.

This is an author-side analytical and structural gate, not an acceptance prediction or an external referee report.  In particular, a finite replay does not prove a universal theorem, and nothing below upgrades the paper's class-restricted optima to optima over arbitrary permutations.

## Immutable identity and evidence record

The complete source files were read once in this pass: `main.tex` (1,418 lines; 58,954 bytes) and `sharp_four.tex` (877 lines; 37,371 bytes).  The source hash ledger and frozen PDF identity are:

| frozen member | SHA-256 |
|---|---|
| `main.tex` | `6fcac3048b8f39989f91efe11cd5a54cbbeae7bc6a588c4524eb393ee51a50ea` |
| `sharp_four.tex` | `c99f3c8f4a26f629576e8d21b11e0699a3257f5e8d4709e0206c08e2c32e183d` |
| `main.pdf` | `6715683a872da64a9cf59225caba1bc96d88cda45e20c0e0f932f530b65e5a79` |
| `SOURCE_README.txt` | `1fc3f8b3d9a6f8ea994d718e1f6e2d55e85842faff206feb13ce2957cf90edef` |
| `submission-source.zip` | `79e9bca73f48649ff83fa5ceebaa7059ebefb0f8802a92b5136865cdd49f356c` |
| `validation-source.zip` | `6984ddb7e1bc8a245d70dbdaf2993cca3f21f8247466ac701e89e49f2f450762` |

`main.pdf` has exactly **30 pages**, letter size (612 x 792 pt), is unencrypted, and is 496,306 bytes.  The freeze comparison reports all six listed payload members matching their manifest.  The disposable verification ledger also records `ARTIFACT.json` as `706063528801d39e6c5bc001fd07493c92552aa0a598291e4f11a142c0620d19`.

The following evidence was reused from the already completed replay and the disposable review workspace `/home/jihoon/tmp/tasks/ssal-gen4-technical/`:

* An out-of-tree rebuild reproduced the frozen PDF byte-for-byte (`probes/rebuild.log`, `probes/rebuilt-pdf-sha256.txt`).  The final log scan found zero overfull/underfull boxes, unresolved references, multiply-defined labels, LaTeX errors, or package warnings (`probes/final-log-scan.txt`).
* All 30 pages were extracted and rendered and no confirmed clipping, blank page, broken figure, or other visible layout defect was found.  The page map is `probes/page-map.txt`; `pdfinfo` is `probes/pdfinfo.txt`.
* The prior live/fresh replay record reports 59 tests.  The targeted record retained in this workspace independently reports 16 passing tests; the complete count breakdown is below.  The full 59-test suite was not replayed again here, because that evidence was already verified and is not needed to resolve the remaining analytical questions.
* The exact LP audit checked six certificates over 46,944 patterns using rational and `\mathbb Q(\sqrt3)` arithmetic.  The certificate input hash is `50616ebefe39108d61d01d014466a88b0a0a7bbe241f0f2d7db14701722a7f16`; the formula-code hash is `6ebb13a28cb376773a1c555c97737501763c49d03247458b08d50850b9c92a95`.  The audit detected all deliberate primal, dual, floating-objective, aspect, normalization, square-alpha, surd-sign, surd-coefficient, and global-dual-form corruptions.

## Coverage map

### Source-to-proof coverage

| claim/dependency | source locator | PDF pages | disposition |
|---|---:|---:|---|
| Definitions, discrepancy, literature positioning, and master Theorem 1.1 | `main.tex:89-206` | 1-3 | Read and dependency-checked |
| Every-size cell set, signed keys, injectivity, geometric realization, odd northeast padding | `main.tex:207-337` | 3-4 | Read; construction logic is coherent |
| Mechanical selector, prefix balance, integrated discrepancy, rank balance | `main.tex:338-404` | 4-5 | Read; rank proof checked against its unimodality/Abel argument |
| Same-axis cancellation, independent-jitter transfer, interaction moments, rectangle bound | `main.tex:406-581` | 5-7 | Read; collision partition and normalization traced |
| Partial-row classes, clean boundary profile, bad-class bound, even-order constant | `main.tex:583-760` | 8-10 | Read; clean/bad/odd-reserved terms reconciled |
| One-point padding recurrence, odd orders, absolute and growing-k claims | `main.tex:762-872` | 10-11 | Read; top-padding convention and constants checked |
| Exact composition formula and polynomial leading expansion | `main.tex:874-970` | 11-12 | Read; composition/color-word bijection traced |
| Defect-two types, modified rank/local formula, square and fixed-aspect vectors | `main.tex:972-1184` | 12-15 | Read; mixed-pair active-endpoint proof checked |
| Square k=4 table, BLL coefficient remark, corrected relative comparison | `main.tex:1186-1283` | 15-17 | Read; current rising-factorial upper envelope is present |
| Shifted selectors, Abel estimate, boundary leading vector and density replacement | `sharp_four.tex:1-256` | 17-21 | Read; defect-one cancellation occurs only after full color sum, as required |
| Midpoint quadrature and dimension search | `sharp_four.tex:275-346` | 20-21 | Read; irrational equidistribution and crossing argument traced |
| Uniform insertion expansion, including endpoints and slots in blocks | `sharp_four.tex:348-466` | 21-23 | Read; movement and collision errors are lower order |
| Centered moment realization, even/odd neutral lists | `sharp_four.tex:468-551` | 23-24 | Read; IFT derivative spanning argument traced |
| Prescribed-aspect bounded-insertion theorem and converse | `sharp_four.tex:553-672` | 24-26 | Read; class quantifiers retained |
| Exact LP certificates, square/aspect consequences, k=6 nonsquare optimum | `sharp_four.tex:674-734` | 26-27 | Exact certificate replay passed |
| Cubic 24-point design, five-point odd neutral rule, all-size Sigma family | `sharp_four.tex:735-826` | 27-29 | Matrix/root/neutrality checks passed |
| Four-pattern contrast, 1/144 upper/lower limit, declarations | `sharp_four.tex:827-877`, `main.tex:1287-1418` | 29-30 | Read; scope and author-only declarations preserved |

The dependency graph is: construction and selector lemmas -> core cancellation and boundary estimates -> even/odd universal bound; exact rectangle and defect-two formulas -> fixed-aspect and relative consequences; boundary leading vector + insertion expansion + moment realization -> the parameter-dependent `Xi` theorem; boundary leading vector + midpoint/dimension lemmas + the cubic moment design + contrast -> the explicit `Sigma` theorem.  The LP certificates corroborate the finite constants and aspect statements but are not used as a substitute for the analytic insertion theorem.

### Replay and certificate coverage

| check | verified scope/result |
|---|---|
| Exact rectangular profile | 5 small rectangles: `(1,1,2)`, `(2,2,3)`, `(2,3,4)`, `(3,3,5)`, `(3,4,4)` |
| Defect-two local formula | 4 small rectangles: `(2,2,2)`, `(2,3,3)`, `(3,3,4)`, `(3,4,5)` |
| Mechanical rank bound | 21,818 exact cases |
| Construction and embedding | through `N=128` |
| Universal bound/density | 114 exact checks through `N=40`, `k<=4` |
| Odd padding recurrence | 29 exact checks |
| Relative embedding squeeze | 245 exact checks through `N=100` |
| Targeted unit tests | 16/16 passed |
| Exact LP certificates | 6 certificates; 46,944 patterns (`46,224 + 720`) |
| Cubic/explicit four-point audit | `D`, `C`, `AD=C/32`, 24-pattern ledger, 24/29 neutrality, contrast, and k=4 square table all agreed with the manuscript |
| Mutation resistance | All listed deliberate certificate and manuscript-display mutations were detected |

This is broad finite corroboration, not an exhaustive proof.  It does not enumerate every `N,k`, formalize the asymptotic arguments, execute the nonconstructive `Xi` family for all sizes, or establish any result outside the completion classes stated in the paper.

# Verdict I — technical correctness

## Gate disposition

**PASS for the mathematical claims as stated in frozen RC4, with explicit evidence limitations; no blocking analytical gap was identified.** This is a proof-consistency disposition, not a journal recommendation.  The current source does not claim that `Pi_N` is globally optimal, that the LP value is optimal over arbitrary permutations, or that the largest possible relative-balancing regime has been determined.  Those boundaries are mathematically important and must remain in any revision.

The former RC3 concern about using a falling-factorial upper envelope in the relative comparison is **not present**.  In `main.tex:1258-1282`, the lower all-distinct term and the upper containment term use respectively falling and rising factorials, and the upper estimate is the correct rising-factorial envelope.  The 245 relative squeeze checks are consistent with that proof; no stale-scope sentence needs to be imported from RC3.

## Analytical proof findings

1. **Universal construction and all-size bound — no gap found.**  The cell count, `R_{b,r}` selector, signed-key injectivity, small-rotation interpretation, and northeast odd padding are mutually consistent (`main.tex:207-337`).  The prefix identity and rank estimate (`main.tex:342-404`) feed the clean boundary class without an unproved equidistribution assumption.  The even-order proof separates the complete core, one-partial-point clean class, and all remaining partial classes; its normalization to `N^{k-1}` and the strict `14k^3/(3k!)` inequality were reconciled term by term (`main.tex:672-760`).

2. **Core cancellation and interaction bound — no gap found.**  The same-axis lemma is applied after summing colors, not to an individual sign word.  The jitter transfer identifies good tuples on which the actual colored count equals the independently refined count, and bounds only triples, mixed wedges, and repeated cells.  The rectangle moment substitutions produce `K_{k,eta}` with the stated `eta+eta^{-1}` factor (`main.tex:473-581`).  The finite rectangle and defect-two checks support, but do not replace, this analytic argument.

3. **Boundary completion — no gap found.**  The clean one-partial-point formula (`main.tex:631-670`) correctly centers the rank weight and uses `sum_t e_t=0`.  The remaining classes are controlled by explicit union bounds; the `k=2` conventions and the shared-y class are not silently omitted.  The proof's use of the mechanical row is at the centered-profile level, which is the correct scale because the collision-free boundary class itself has order `E^{k-1/2}` before rank cancellation.

4. **Odd padding and absolute/growing claims — no gap found.**  The recurrence (`main.tex:764-812`) handles both `tau(k)=k` and `tau(k)!=k`, including the top case `k=M+1`.  The reserved padding term is carried into the odd estimate.  The binomial-product lower bound establishes the absolute density statement, while the later exact-grid squeeze establishes the relative statement; the two regimes are not conflated.

5. **Exact rectangle and modified rank/dimension arguments — no gap found.**  The composition/color-word formula (`main.tex:881-970`) is a genuine bijective partition.  The defect-two proof accounts for two same-axis pairs, a triple, mixed pairs, and the repeated-cell case; the active-endpoint definitions `H_i,V_i` produce the displayed `M(tau)` rather than assuming mixed constraints are independent (`main.tex:990-1083`).  The local expectation calculation and the fixed-aspect factors are consistent with the claimed `h_{k,tau}(theta)`.

   The two new auxiliary arguments in `sharp_four.tex` also survive analytical inspection.  The midpoint lemma uses the geometric exponential sum for `(z/b, (1/2+rz/b) mod 1)` and removes the vanishing exceptional set when the reduced denominators diverge; the irrational limit is used exactly there.  The dimension search considers `b=B,...,B+L`, finds a crossing of `Z+lambda` over a four-unit window with step `O(B^{-1/2})`, and therefore forces `r/b -> lambda` while `a/b -> 1`.  It does not rely on an unproved random choice.

6. **Relative `N^{1/4}` comparison — no gap found.**  The all-distinct core term gives the lower envelope, and containment in `ES^{+-}(A,B)` gives the rising-factorial upper envelope.  Factoring `2ab=N+O(sqrt N)` and `2AB=N+O(sqrt N)` leaves `O(k^2/sqrt N)` in the logarithms.  This tends to zero exactly for `k=o(N^{1/4})`; the source does not claim more.  The finite embedding/squeeze replay is consistent with the inequalities.

7. **Insertion expansion and nonconstructive completion — no gap found, but this is the principal proof-reliance boundary.**  The insertion formula is uniform over boundedly many locations, including endpoints and slots inside coordinate blocks; the movement error is `O(n^{k-3/2})` and the multi-insertion classes are lower order (`sharp_four.tex:366-466`).  The Gauss/implicit-function construction spans the centered matrix space because the Bernstein derivative vectors and centered evaluation vectors span the two zero-sum hyperplanes.  Concatenation realizes a compact set and the odd product rule is neutral (`sharp_four.tex:491-551`).  This is a valid analytic existence argument as written, but it is not executable evidence and is not covered by the finite certificate audit.

8. **LP constants and explicit four-point family — no gap found in the stated scope.**  The primal/dual conditions are the correct finite `ell_infty`/`ell_1` certificate pair.  The exact audit verifies the five square cases and the `k=6, rho` case, including `rho=2-2sqrt3/3` and `q_*=(111+5sqrt3)/60`.  The inversion argument and three lower forms isolate the two minimizing aspects for `k=6` within the prescribed completion class.  The cubic moment design has row sums, root intervals, `AD=C/32`, and projected moment identity as printed; the 24-pattern ledger has maximum `2/288=1/144`, and the four-pattern contrast kills every assignment correction and gives the matching class-restricted lower bound.

## Mandatory findings and dispositions

There is **no mandatory mathematical correction** arising from this gate.  The following release conditions are mandatory if the paper or supplement is revised, and are already satisfied by frozen RC4:

* Retain the quantifiers and class restrictions: the `Xi` theorem may depend on `k,theta`; the `q_k(theta)` optimum is only for prescribed-aspect bounded-prefix bounded-insertion completions; and the `1/144` result is not an arbitrary-permutation optimum.  These restrictions appear in `main.tex:190-202` and `sharp_four.tex:553-601,827-840`.
* Retain the exact-certificate boundary: certificates corroborate finite LP data, while the universal insertion/IFT arguments remain printed mathematics.  The checker location and command are given in `sharp_four.tex:674-696`, and the data-availability declaration points to the supplement (`main.tex:1299-1303`).
* Do not replace the current relative-balance statement by a claim beyond `k=o(N^{1/4})`.  The concluding remark correctly says that the largest regime remains undetermined (`main.tex:1287-1290`).
* Do not silently add the broader oriented `12/17` or `1/192` candidate to RC4.  Its focused proof review is material for a future author scope decision, not a proved requirement of this frozen paper and not evidence that all broader research directions are exhausted.

## Optional technical strengthening

These are reader-safety improvements, not repairs to a demonstrated gap:

1. Add a short exact sign table for the three endpoint intervals used to locate each cubic root in `sharp_four.tex:760-775`.  The current sign assertion is consistent with the exact audit, but printing the rational signs would make the 24-point design independently inspectable.
2. Add the hash of `validation/exact_lp_certificates.json` and the validation-code revision beside the checker command.  The disposable audit already records these hashes, but the manuscript currently gives the filename and command rather than a stable identity.
3. If the BLL coefficient correction in `main.tex:1234-1246` is retained, add a one-line convention comparison (same order orientation, color swap, and normalization) or soften the remark until an author verifies it against the published definitions.  The internal exact formula supports the stated value; this is a bibliographic-risk reduction, not a defect in the RC4 bounds.

# Verdict II — structural strengthening within confirmed RC4 scope

## Disposition

**Proceed with bounded structural strengthening; do not expand the mathematical scope in this gate.** The manuscript has a coherent central architecture, but it carries four related objects and several asymptotic regimes: the universal all-size family `Pi_N`, the exact rectangle, the parameter-dependent `Xi_N^{(k,theta)}` completion, and the explicit `Sigma_N` four-point family.  The source already distinguishes them, but the distinctions are distributed across the introduction and Section 8.  A small amount of explicit signposting would reduce the main reader risk without changing a theorem.

The confirmed RC4 structure is:

* **Main theorem:** `Pi_N`, independent of `k`, gives the all-size absolute bound and the fixed-`k` exponent closure, with absolute density balance for `k=o(N^{1/3})` and relative balance for `k=o(N^{1/4})`.
* **Analytic engine:** complete two-sheet rectangles, exact composition formula, defect-two/local statistics, and the mechanical boundary selector explain the cancellation and the fixed-aspect leading vector.
* **Class-restricted optimization:** `Xi_N^{(k,theta)}` is a nonconstructive, parameter-dependent bounded-insertion completion theorem; it is not a replacement for `Pi_N`.
* **Explicit refinement:** `Sigma_N` uses 24 even or 29 odd insertions and attains `1/144` for four-pattern discrepancy; its lower bound is the four-pattern contrast within the stated completion class.
* **Out of scope:** arbitrary-permutation global optimality, unrestricted aspect optimization beyond the tabulated class results, and the largest relative-balancing regime.

## Concrete structural findings and dispositions

| priority | proposed strengthening | evidence and disposition |
|---|---|---|
| High | Add a one-page theorem/quantifier map immediately after the introduction roadmap: family, whether it is explicit, dependence on `k,theta`, parity, and optimization class. | Current roadmap is `main.tex:190-206`, and the distinctions are correct but spread out. **Recommended; non-blocking.** |
| High | Put a compact “what is optimized” paragraph or box before the LP table. | `sharp_four.tex:1-12` and `553-601` already state the restriction, but the table at `674-734` is easy to read as a global optimum. **Recommended; no theorem change.** |
| High | Keep a visible evidence legend separating printed proof, exact certificate, finite replay, and author-only declaration. | The current data-availability and certificate text is correct (`sharp_four.tex:674-696`; `main.tex:1299-1308`). **Disposition: already satisfied; optionally make the distinction more prominent.** |
| Medium | Add one worked line connecting the corrected rising-factorial squeeze to the `1/4` exponent. | `main.tex:1258-1282` is correct, but this is the most likely place for a future reader to import the old falling-factorial error. **Recommended explanatory addition only.** |
| Medium | Add a small table of the five defect-two classes and their aspect factors near the local formula. | The table is already present at `main.tex:1009-1017`; no duplication is necessary unless the section is reorganized. **No action required.** |
| Medium | Make the 24/29 parity-neutral construction visually explicit, including the role of the five-point odd rule. | The source proves it at `sharp_four.tex:777-825` and the audit checks it. **Optional reader aid.** |
| Low | Keep the BLL coefficient correction as a clearly marked bibliographic remark rather than part of the contribution claim. | It is already a `remark` and not used in a bound (`main.tex:1234-1246`). **No structural change required; author convention check remains advisable.** |
| Low | Add a supplemental coverage ledger rather than adding more finite examples to the main text. | Existing replay already covers the central finite mechanisms. **Prefer supplement/report; avoid cosmetic example growth.** |

No structural expansion should add the pending oriented `12/17`, `1/192` candidate at this gate.  The correct disposition is **hold for author decision**: it may become a future theorem/candidate section if its scope, proof status, and comparison are explicitly chosen, but it is neither required to strengthen RC4 nor approved for silent inclusion.  Conversely, its pending status must not be used to weaken or invalidate the standard-orientation theorems proved in RC4.

## Structural and technical limitations

* Source inspection and exact replay establish internal consistency and strong finite corroboration, not an independent proof of every asymptotic statement.
* The IFT-based moment realization and the nonconstructive `Xi` family were reasoned through analytically; they were not converted into an executable all-size construction by the certificate package.
* The exact LP audit is limited to the six displayed certificate cases.  It does not optimize other `k`, other aspects, arbitrary insertion counts, or arbitrary permutations.
* The 59-test replay, byte-identical rebuild, PDF render review, and current editorial checks are inherited verified facts; the full suite was not rerun in this completion pass.
* The manuscript-agreement audit covers displayed matrices, ledgers, tables, aliases, and selected normalizations.  It explicitly does not cover all prose, all TeX, all proof steps, IFT verification, execution of the nonconstructive family, or claims outside those displays.
* No acceptance, venue, authorship, AI-disclosure, or universal-closure conclusion follows from this report.  The frozen declarations remain author responsibilities.

**Final disposition:** RC4 clears the analytical technical gate as stated, with no blocking proof gap identified and with the above scope safeguards preserved.  A modest quantifier/evidence signpost would strengthen the structure; no broader theorem or pending candidate should be folded into this frozen report without a separate author decision.
