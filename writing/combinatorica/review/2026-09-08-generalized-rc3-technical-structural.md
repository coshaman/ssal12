# ssal12 generalized-rc3 technical and structural review

**Review date:** 2026-09-08 KST  
**Frozen package:** `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc3/`  
**Review boundary:** the frozen `main.pdf`, all of `main.tex`, all of `sharp_four.tex`, the manifest/readme, and the read-only validation source. No paper, validation, or Git file was edited. Disposable extracts, renders, rebuilds, and probes are under `/home/jihoon/tmp/tasks/ssal-gen3-technical/`.

## Parent correction to the structural derivation

Verdict II correctly starts with the multiset upper bound, but its later containment display and U_N formula accidentally drop the `+k-1` terms. With geometric upper-grid dimensions A=a+2 and B=b+1, the correct upper bound is `2^k binom(A+k-1,k) binom(B+k-1,k)`, not `2^k binom(A,k) binom(B,k)`. After normalization its products are rising: `U_N=(2AB/N)^k prod_j(1+j/A)(1+j/B)/prod_j(1-j/N)`. The lower products remain falling. The logarithms are still O(k^2/sqrt(N)), so the parent candidate and the stronger regime survive this correction. The writable successor must print this corrected argument; the report's uncorrected intermediate display must not be copied. See `2026-09-08-growing-k-candidate.md` for the original correct form. This report is not a terminal gate on that successor.

## Immutable identity and verification record

| member | SHA-256 |
|---|---|
| `main.pdf` | `f0d25cda92124407ad624fbae0822f8f6415fee6283cb204b348ec022a7aafb6` |
| `main.tex` | `b0566c41a6aa1f016927604bf2bb87b6520f169167ec34f91fe54713fea9afa8` |
| `sharp_four.tex` | `1e00f0d5d0c11dc3f924f8d2e4ce2e7fb7ca36ca4ac9b0372b4e918b3d91111a` |
| `SOURCE_README.txt` | `1fc3f8b3d9a6f8ea994d718e1f6e2d55e85842faff206feb13ce2957cf90edef` |
| `ARTIFACT.json` | `84a533c44ec9c6ba89590a22ea72b8a62f530361479e366c10e6a9657ba97675` |
| `submission-source.zip` | `eb0c169665a8ffddc8dfe2890915c494a15baba617f847a9e95d2006187e875b` |
| `validation-source.zip` | `81a4f05b80f4eeca3cb21014193f1e7c407de6c12a9a210b2114c0079ef0221d` |
| `validation-bundle/paper/main.tex` | `b0566c41a6aa1f016927604bf2bb87b6520f169167ec34f91fe54713fea9afa8` |
| `validation-bundle/paper/sharp_four.tex` | `1e00f0d5d0c11dc3f924f8d2e4ce2e7fb7ca36ca4ac9b0372b4e918b3d91111a` |
| `validation-bundle/validation/exact_lp_certificates.json` | `50616ebefe39108d61d01d014466a88b0a0a7bbe241f0f2d7db14701722a7f16` |
| `validation-bundle/validation/PAPER_ARTIFACT.sha256` | `8840158d9cdeb0d8e0740ab46d170de5163fbe54e9ccf9959c5d36f0d471ad03` |

`pdfinfo` reports a 30-page, letter-size PDF. I extracted all PDF text (1,849 lines) and rendered all 30 pages in the scratch namespace, inspecting the complete contact sheets and full-size pages 27, 29, and 30. There is no visible clipping, blank page, broken figure, or unreadable/cut-off table. A deterministic out-of-tree `latexmk` rebuild using the `SOURCE_README.txt` command produced the identical PDF hash. The final `main.log` has no actual warning, error, overfull, underfull, undefined-reference, or multiply-defined-reference diagnostic; first-pass citation/reference messages were resolved by the subsequent `latexmk` pass.

The parent/user supplied the final alternate-HOME replay result: exit 0, 57 tests passed, and its validation ZIP is byte-identical to the frozen `validation-source.zip`. I did not rerun that whole suite. The manifest's `"final alternate-HOME replay finishing"` text is a stale freeze-time status note, not treated as a remaining blocker.

## Proof-dependency reconstruction and complete coverage

The paper's dependency chain is coherent:

1. The key-order construction (main lines 205--334) defines the universal, `k`-independent `\Pi_N`. Prefix balance (340--358), integrated mechanical discrepancy (360--374), weighted rank balance (393--443), same-axis color cancellation (466--501), and independent-jitter transfer (512--604) yield the complete-rectangle bound.
2. The boundary count (622--709) separates two-or-more-partial-point classes, collision classes, and the clean one-partial-point class. It feeds the explicit coefficient `C_\rho(k)` (711--800). One-point padding (803--852) handles odd sizes and top endpoints; the growing-`k` consequences follow at 854--911.
3. The exact composition/color-word partition (913--1009) gives the exact rectangle profile. The defect-two lemma (1029--1122), its local statistics and expectation calculation (1124--1193), and the fixed-aspect vector (1195--1236) give the leading core vector and `\Lambda_k`.
4. `sharp_four.tex` supplies the bounded-prefix Abel lemma, boundary-leading proposition, and midpoint quadrature (lines 1--333), then the dimension search (335--366), uniform insertion expansion (368--486), compact moment realization (488--571), and the prescribed-aspect bounded-insertion theorem (573--692).
5. The exact primal/dual certificate definition and aspect argument (sharp lines 694--754) establish the listed finite `q_k(\theta)` values and the exact `k=6` global aspect minimum within the stated class.
6. The cubic moment design, 24/29 insertion lists, limiting ledger, and four-pattern converse (sharp lines 755--897) establish the explicit `\Sigma_N` result.

The PDF page coverage is: pp. 1--3 introduction/construction; p. 4 schematic; pp. 5--6 mechanical row; pp. 7--12 cancellation, boundary, odd completion, and growing consequences; pp. 13--17 exact rectangle/local terms and the BLL comparison; pp. 18--22 Abel, boundary leading, and dimension search; pp. 23--25 insertion and IFT realization; pp. 26--27 certificates/aspect optimization; pp. 28--29 the cubic design and 24/29 theorem; p. 30 declarations and references.

# Verdict I — hostile technical correctness gate

## Gate judgment

**Conditional pass on the mathematical gate: I found no falsified stated theorem or invalid universal cancellation/boundary argument.** The only required release action found in this review is a concrete stale scope statement in the concluding remarks, identified independently in Verdict II below. If that sentence is treated as part of the paper's scientific claims, the frozen PDF is not a clean final pass until it is corrected. No mathematical repair to the main theorem, the fixed-aspect theorem, or the explicit four-point theorem was required.

Numerical and certificate checks below corroborate finite identities and certificates only; they do not replace the universal proofs, the IFT construction, or the bounded-insertion class quantifiers.

## Required finding

**R1 — update the concluding scope claim (main lines 1289--1291; PDF p. 29).** The sentence says that “relative balance beyond `k!k^3=o(N)` remain[s] open.” The exact-rectangle formula already proves a stronger relative-balance result for the same universal family; the proof is given in Verdict II. At minimum, remove or narrow that sentence. A clean version should say what remains open after the new `k=o(N^{1/4})` consequence (for example, a sharper threshold or arbitrary-permutation optimum), rather than claiming that all relative balance beyond the factorial condition is open.

## Technical audit of the requested claims

- **Universal `\Pi_N`, cancellation, boundaries, and odd endpoints — pass.** The mechanical selector satisfies `|R\cap[z]|=\lfloor rz/b\rfloor`; the integrated error is `(b-\gcd(b,r))/2`. The jitter coupling correctly makes every matching/no-repeated-cell tuple exactly uniform and bounds only triples, mixed wedges, and repeated cells. The partial-row decomposition covers all cases, and the clean class has the stated `f_t` rank weight. The padding recurrence is exact, including `k=N` via the explicit zero old profile convention; `N=k` odd is separately bounded. I found no missing collision class or sign error.
- **Exact rectangle/local profile/BLL correction — pass.** The composition formula correctly records equality blocks and admissible color words; strictness excludes duplicate same-colored points. Defect two is exactly `(2,0),(1,1),(0,2)`, and the triple/pair weights and mixed `1-\sum_iH_iV_i` term agree. The expectation `E T_x=E T_y=2(k-2)/3` and `E\sum_iH_iV_i=(k-1)/k` are correct. The exact `k=4` table gives `5/36` against `m^6` (`5/288` against `N^3`), not `2/9`.
- **BLL comparison — supported.** The version-of-record Springer page and the arXiv text for Beniamini--Lavee--Linial display their Theorem 8 as `\delta=2n^6/9+O(n^5)`. The current paper's exact composition formula and finite table independently give `5/36` for the same two-sheet construction. The correction is not used in any bound. The authors should still preserve the explicit “printed coefficient” wording and verify any publisher erratum before publication; this is a source/author action, not a proof failure.
- **One-sided Abel estimate and universal coefficient — pass.** `G(z)=\lfloor rz/b\rfloor-rz/b\in(-1,0]`, and the binomial rank weight is nonnegative and unimodal with the displayed ratio. The weighted sum is trapped by the increase/decrease totals, each at most `\max f_t`, giving `|q_{k,t}|\le1/(k-1)!`. The odd padding coefficient in the corollary is algebraically correct. A reader-facing clarification would be useful: for `k=2`, the lower-order `\delta_{\Pi,1}` term is zero, but the deterministic padding coefficient `(k-1)/(k!(k-1)!)=1/2` is not zero.
- **Uniform insertion lemma — pass with exposition note.** The one-insertion leading term is the product of Bernstein factors, the target increment is `m n^{k-1}/(k!(k-1)!)+O(n^{k-2})`, and partial-row/collision/multi-insertion terms are lower order uniformly, including endpoint slots. The movement estimate through `O(\sqrt n)` old positions is sufficient. The proof is sound, but renaming the base quadrature multiplicity `L` and the later concatenation factor `L_0` would remove an apparent variable collision/circularity.
- **Gauss/IFT moment realization — pass.** Positive Gauss nodes and integer multiplicities give an equal-weight list integrating the degree-`k-1` Bernstein basis exactly. The derivative vectors span the two zero-sum hyperplanes, so their outer products span `\mathcal V_k`; the finite-dimensional IFT gives a fixed interior list locally, and concatenation scales a compact target. The odd neutral product list has odd mass and zero centered moment. No positivity, parity, or continuity counterexample was found.
- **Prescribed-aspect compact-target/parity theorem — pass within scope.** The assignment subspace is closed, `PDP` preserves assignment sums for total-sum-zero matrices, and the row matrix has total sum zero. The even list size and odd `m+h` parity are correct; the neutral odd list contributes zero centered leading vector. The converse only lower-bounds over a larger total-sum-zero assignment space, as required. It does not assert an optimum over arbitrary permutations or over aspects.
- **Exact global `k=6` optimum and `\mathbb Q(\sqrt3)` certificates — pass.** I independently parsed the frozen JSON and checked the primal residual inequalities for all 720 patterns at `\rho=2-2\sqrt3/3`, obtaining the exact `q_*=(37/20,1/12)=(111+5\sqrt3)/60`, with active boundary rows. I independently checked the ten-term dual's `\ell_1` norm, constant marginals, and objective. The three rational global dual forms produce exactly `8/5+1/(3\theta)`, `8/5+\theta/3`, and `12/5-(\theta+\theta^{-1})/5`; their monotonic crossing argument gives exactly `\rho` and `1/\rho` as minimizers within the class.
- **Square-aspect duals — pass.** Independent rational checks of all listed square primals cover 24, 120, 720, 5,040, and 40,320 patterns for `k=4,5,6,7,8`; every residual lies in the stated interval and attains both endpoints. The signed duals have constant assignment marginals and give `\alpha_k=0,0,-1/5,13/42,3/8`. Hence the claimed square optimality for `k=4,5,7,8` and the special `k=6` treatment follow.
- **Explicit 24/29 construction and four-pattern converse — pass.** The four cubic root intervals have the stated signs, so each contains one distinct root in `(0,1)`; Newton identities give the required Bernstein moments. The displayed matrix multiplication gives `AD=C/32`, `C` has zero row and column sums, and the 24-point moment correction is `C/1152`. The two-node and three-node neutral rules have the required equal Bernstein sums, so the five-point odd padding is neutral. The ledger contains all 24 patterns with maximum `2/288=1/144`. The contrast `-z_{1243}+z_{1423}+z_{3241}-z_{3421}` has zero position--value marginals and evaluates to `8/3` on every `h(\theta)`, so it kills every assignment/row/insertion correction and yields the `1/144` converse.

## Finite evidence used

The scratch probes were deliberately bounded and independent of the frozen files:

- `check_finite.py`: exact composition formula, defect-two formula, and local coefficient checks on small rectangles (`k=2..5`); all passed.
- `check_universal.py`: shape/prefix identities through `E=300`, bounded construction tests through `N=26`, and exact odd-padding recurrence through `N=22`, `k\le6`; all passed.
- `check_expect.py`: local expectation identity through `k=8`; all passed. Its first timeout was a probe-cost error caused by recomputing a Fraction sum inside an `O((k!)^2)` generator; caching fixed it and the run passed.
- `check_sharp.py`: exact cubic moment/root-sign and `AD` checks; passed.
- `check_k6.py` and the direct square-primal probe: independent exact checks of the Q(sqrt(3)) `k=6` certificate and all square certificates.
- `check_structural_sandwich.py`: exact finite embedding inequalities for `E=1..8`, `k\le4`, and the composition-count identity; passed.

These checks are finite corroboration, not a universal proof of any theorem.

## Gate scope limits

The gate does not establish an optimum over arbitrary permutations, a global aspect optimum outside the prescribed bounded-prefix/bounded-insertion class, a computable/effective version of the IFT family, or a saturation/optimality threshold for the new relative-balance range. The BLL lower bound is an inherited external theorem, not reproved here. The exact certificates prove only the finite listed LP instances; they do not prove the universal moment theorem.

# Verdict II — structural-strengthening expansion pass

## Expansion judgment

**Material gain found; no mechanical extra-`k` table extension or unsupported saturation claim is recommended.** The exact rectangle theorem yields a simple sandwich that strengthens the universal family's relative-balance range and directly resolves the stale scope sentence R1.

## Decisive sandwich proof

From the exact composition formula, for every rectangle in its stated range and every pattern,
\[
 2^k\binom ak\binom bk
 \le \#_\tau(\mathrm{ES}^{\pm}(a,b))
 \le 2^k\binom{a+k-1}{k}\binom{b+k-1}{k}.
\]
The lower bound is the all-distinct `(1^k,1^k)` term, whose color sum is `2^k`. For the upper bound, `w_\tau(\alpha,\beta)\le2^k` and
\[
 \sum_{\alpha\vDash k}\binom a{\ell(\alpha)}
 =\sum_{\ell=1}^k\binom{k-1}{\ell-1}\binom a\ell
 =\binom{a+k-1}{k},
\]
with the same identity for `b`.

For even `N=2E`, the universal `\Pi_N` contains `\mathrm{ES}^{\pm}(a,b)` and is a point subset of `\mathrm{ES}^{\pm}(a+1,b)`. For odd `N`, its old even part contains the same core, and the appended northeast point can be represented by the signed cell `(a+2,b+1,+1)`; therefore it is a point subset of `\mathrm{ES}^{\pm}(a+2,b+1)`. Point-subset containment preserves every old induced pattern and adding points cannot decrease a pattern count. Thus, eventually when `k\le\min(a,b)`, uniformly in `\tau`,
\[
 2^k\binom ak\binom bk
 \le \#_\tau(\Pi_N)
 \le 2^k\binom{a_+}{k}\binom{b_+}{k},
\]
where `(a_+,b_+)=(a+1,b)` for even `N` and `(a+2,b+1)` for odd `N`.

Here `a,b,a_+,b_+=\Theta(\sqrt N)` and `N=2ab+O(\sqrt N)`. Consequently the lower and upper normalized ratios
\[
 L_N=\frac{k!\,2^k\binom ak\binom bk}{\binom Nk},
 \qquad
 U_N=\frac{k!\,2^k\binom{a_+}k\binom{b_+}k}{\binom Nk}
\]
satisfy
\[
 \log L_N,\,\log U_N=O\!\left(\frac{k^2}{\sqrt N}\right),
\]
provided `k=o(N^{1/4})`. Explicitly, for the lower ratio,
\[
 L_N=\left(\frac{2ab}{N}\right)^k
 \frac{\prod_{i=0}^{k-1}(1-i/a)(1-i/b)}
      {\prod_{i=0}^{k-1}(1-i/N)},
\]
and the upper ratio has the same form with `a,b` replaced by `a_+,b_+`. The size factor contributes `O(k/\sqrt N)` to the logarithm and the falling-factor products contribute `O(k^2/\sqrt N)`. Squeezing between `L_N` and `U_N` gives the concrete new consequence
\[
 \sup_{\tau\in\mathfrak S_k}
 \left|\frac{k!\,\#_\tau(\Pi_N)}{\binom Nk}-1\right|
 =O\!\left(\frac{k^2}{\sqrt N}\right)=o(1)
 \qquad\bigl(k=o(N^{1/4})\bigr).
\]
This is a universal proof for the same explicit `\Pi_N`, not a numerical observation and not an arbitrary-permutation optimum. It strictly broadens the displayed factorial condition for growing `k`; it does not claim that `N^{1/4}` is a sharp threshold.

The finite scratch check verified the exact composition identity and the actual induced-subset inequalities for both even and odd embeddings at `E=1..8`, `k\le4`. Those computations corroborate the containment argument only; the logarithmic estimate above is the proof.

## Structural disposition and optional improvements

- **Required:** add the sandwich corollary (or an equivalent statement) and replace the stale “relative balance beyond `k!k^3=o(N)` remains open” sentence. If page budget is tight, a short paragraph after Theorem 1 plus a revised concluding sentence is enough; no extra `k` tables are needed.
- **Optional clarity:** rename the two uses of `L` in the moment-realization proof; state explicitly that the local inverse is fixed first, then the even concatenation factor is chosen to scale the compact target. Clarify the `k=2` sentence in the universal-family coefficient proof as noted in R1's audit.
- **Optional proof polish:** in the midpoint equidistribution proof, separately mention the trivial `n=0,m\ne0` character case; in the rational dimension-search proof, state the discrete intermediate-value step (or monotonicity) explicitly. Neither omission changes the result.
- **Disposition of other expansion ideas:** no benefit was found in mechanically extending the displayed `k=4..8` tables. No unsupported claim that the new `N^{1/4}` range is saturated should be added. The exact LP/certificate section should remain class-scoped.

## Final residual uncertainty

The frozen mathematical record is sound within its stated classes and inherited BLL input. The one concrete issue is the stale relative-balance scope sentence, and the one concrete new result is the exact-rectangle sandwich above. The report itself is the only durable review artifact written; all other outputs are disposable scratch material.
