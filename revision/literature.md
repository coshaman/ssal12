# Literature and novelty audit

Audit date: 2026-08-30 KST. Scope: public sources reachable without credentials or license acceptance. This owner bounds priority claims; it does not assert absolute novelty or absence of unpublished work.

## Primary baseline and exact contribution boundary

**Gal Beniamini, Nir Lavee, and Nati Linial, “How Balanced Can Permutations Be?”, Combinatorica 45 (2025), Article 9.**

- Published DOI: <https://doi.org/10.1007/s00493-024-00127-x>.
- arXiv:2306.16954v1, submitted 2023-06-29: <https://arxiv.org/abs/2306.16954>.
- DBLP: `journals/combinatorica/BeniaminiLL25`.
- Published PDF inspected in full where claim-critical: introduction/§1.1, Theorem 7, Definition 5.6 and Theorem 8 in §5.2.1, and §7.
- Local temporary evidence copy: `/home/jihoon/tmp/tasks/ssal12/literature/bll-published.pdf`, SHA-256 `7e609e05ec08d508d0dc63638aca44f1a9540df473512ae02ae0c1dd6016dba0`, 31 pages.
- arXiv evidence copy: `/home/jihoon/tmp/tasks/ssal12/literature/bll-arxiv-2306.16954v1.pdf`, SHA-256 `f48903f89051976931889c1315f6ef9b52954ea2d960c44ed1e5c73d1e84139d`.

Applicable results and hypotheses:

1. Their Theorem 7 defines the extremal distance `delta_k(n)` and proves `delta_k(n)=Omega(n^{k-1})` for every **constant** `k>=4` as `n` tends to infinity. The successor must cite this asymptotically; it must not restate it as a pointwise lower bound with an unspecified universal constant for every small `n`.
2. Their Definition 5.6 introduces the rectangular family used as every complete core here: the union of oppositely rotated copies of the `[n] x [m]` grid, called the two-sided Erdos--Szekeres permutation `ES^pm(n,m)`.
3. Their Theorem 8 specializes to the square `ES^pm(m,m)` and **states** 4-profile discrepancy `2m^6/9+O(m^5)` in grid-side notation, based on polynomial interpolation from computer-generated data that the paper says are omitted. The successor's exact binomial-basis formula and independent direct/geometric enumeration instead give `5m^6/36+O(m^4)`, with the exact piecewise polynomial in the manuscript. The definitions, order type, and `l_infinity` centering agree, so this is treated as a correction to the printed coefficient, not as a different normalization.
4. Their introduction and §7 explicitly say that tightness of the `Omega(n^{k-1})` lower bound for `k>4` remains open and ask whether the true order is `n^{k-1}` or `n^{k-1/2}`.

Therefore the defensible contribution is **not** the construction of any complete rectangular core, qualitative all-pattern quasirandomness, or explicit every-order quasirandomness by itself. BLL own the full two-sided rectangular family and initiated the square `k=4` analysis; Cooper's Sós permutations already give an explicit every-order `O_k(N^{k-1} log N)` profile benchmark through interval discrepancy. The successor contributes: (i) an exact bivariate composition/colour-word formula for every profile entry of every complete rectangle and a local `O(k k!)` formula for the square leading vector, including correction of the printed `k=4` constant; (ii) a simultaneous `2*3^(k-1)k^4/k!` coefficient, improved to `4e^2k^4/k!` for `N>=2k^2+1`, and relative balance whenever `k!k^4=o(N)`; (iii) the log-free all-`k` collision analysis; (iv) a balanced-boundary stability theorem for sparse cells in arbitrarily many exterior rows; (v) a rational-mechanical boundary completion giving the log-free rate at every order; and (vi) a proof that this every-order family's normalized `4`-discrepancy has three distinct arithmetic subsequential limits. Combined with BLL Theorem 7, this closes the exponent question for all sufficiently large orders. Král'--Pikhurko and both Cooper papers remain mandatory boundaries for qualitative and quantitative prior results.

## Citation-chain checks

### Later indexed citing work

Semantic Scholar’s DOI record reported one citing paper on 2026-08-30:

- Gal Beniamini and Nir Lavee, “Counting Permutation Patterns with Multidimensional Trees,” ICALP 2025, LIPIcs 334, Article 24, DOI `10.4230/LIPIcs.ICALP.2025.24`, arXiv:2407.04971.
- Official DROPS record and the 18-page paper were inspected. Its contribution is algorithmic pattern counting (`5`-, `6`-, and `7`-profiles) and it cites the baseline only as profile background. It does not state or prove an upper bound on minimum distance from a uniform `k`-profile.
- Temporary PDF: `/home/jihoon/tmp/tasks/ssal12/literature/counting-patterns-icalp2025.pdf`, SHA-256 `34df679539523f292b534aaea7b9e5e6cefa87215c0e239b6b6c0780adca56be`, 18 pages.

OpenAlex’s citing-work query reported zero citing records, whereas Semantic Scholar reported the ICALP paper. This index disagreement is recorded rather than resolved by treating either count as complete.

### Earlier related work

- Joshua N. Cooper, “Quasirandom Permutations,” *Journal of Combinatorial Theory, Series A* 106 (2004), 123--143, DOI `10.1016/j.jcta.2004.01.006`, arXiv:math/0211001, was inspected from the primary PDF. Theorem 4.1 and Proposition 4.4 show that interval discrepancy `D(sigma)` implies, for every fixed pattern size `k`, profile error `O_k((D(sigma)+1)N^{k-1})`. Corollary 5.5 and the discussion on pp. 25--27 give fixed-base self-products `sigma^(r)` of orders `N=2^r` with `D=O(r)=O(log N)`, hence the profile upper bound `O_k(N^{k-1} log N)` on those orders; Corollary 5.7 gives the matching `Omega(log N)` order for interval discrepancy of every permutation. Thus Cooper's generic transfer cannot certify a log-free profile rate merely by choosing a lower-interval-discrepancy family. This is the mandatory nearest quantitative comparison. It does not prove that the product profiles have discrepancy of exact logarithmic-loss order or the present log-free rate. Temporary primary PDF: `/home/jihoon/tmp/tasks/ssal12/literature-refresh/cooper-quasirandom-permutations.pdf`, SHA-256 `5a156ec9c54aae1a2526f121d8ff6abd4184d70f44f373ea1520d56812be5b32`, 30 pages.
- Joshua N. Cooper, “Quasirandom Arithmetic Permutations,” *Journal of Number Theory* 114 (2005), 153--169, DOI `10.1016/j.jnt.2005.05.003`, arXiv:math/0310384, was inspected at Definition 3.22 and Theorems 3.23--3.24. For a fixed irrational `alpha`, the Sós permutation orders `[N]` by the fractional parts `{alpha j}` and is therefore explicit at every order. If the continued-fraction partial quotients of `alpha` are bounded in average—for example, for a quadratic irrational—its interval discrepancy is `O(log N)`. Combined with Cooper 2004, this yields the explicit every-order profile benchmark `O_k(N^{k-1} log N)`. It does not yield the present log-free rate. Primary PDF and extract: `/home/jihoon/tmp/tasks/ssal12/priority-expansion/quasirandom/cooper_arithmetic2005.{pdf,txt}`.
- Daniel Král' and Oleg Pikhurko, “Quasirandom Permutations Are Characterized by 4-Point Densities,” *Geometric and Functional Analysis* 23 (2013), 570--579, DOI `10.1007/s00039-013-0216-9`, arXiv:1205.3074, was inspected at Theorem 1, Proposition 2, and Theorem 3. Since BLL's square family has every 4-pattern density tending to `1/24`, this characterization already implies that every fixed pattern density tends to uniform on the same family. That is only an `o(N^k)` error statement; it does not supply the finite `O_k(N^{k-1})` rate. Temporary primary PDF: `/home/jihoon/tmp/tasks/ssal12/literature-refresh/kral-pikhurko-quasirandom.pdf`, SHA-256 `f32401ee99e73320df73e353d35a6186dc93320c752d01ac53549c58d69fcb31`, 10 pages.
- Joshua Cooper and Andrew Petrarca, “Symmetric and Asymptotically Symmetric Permutations,” arXiv:0801.4181v1 (2008), was inspected at the abstract, introduction, definitions, and asymptotic-symmetry section. It studies exact and asymptotic symmetry and inflation; it predates the finite `Omega(n^{k-1})` distance problem and does not contain the present collision-layer theorem. It is useful background but not the source of the claimed construction or bound.
- Crudele--Dukes--Noel (arXiv:2303.04776) and the 2026 Cooper--Dukes fuzzy-Latin-square work were checked as title-adjacent qualitative/fractional lanes. Neither proves a finite `O_k(N^{k-1})` bound for a single permutation.

## Dated searches and decisions

Queries run on 2026-08-30 across the configured research/general/arXiv/code search lanes included:

- exact title and DOI: `"How Balanced Can Permutations Be"`, `"2306.16954"`, and `"s00493-024-00127-x"`;
- problem wording: `"distance from k-balanced" permutation`, `"balanced permutations" "k-profile" discrepancy`, and `permutation profiles approximately balanced uniform discrepancy`;
- construction aliases: `"two-sided Erdős–Szekeres"`, `"two-sided Erdos-Szekeres"`, and combinations with `permutation`, `pattern`, and `profile`;
- result wording: `fixed k`, `k>4`, `tight`, `n^{k-1}`, `near-balanced permutation profiles`, and `collision defect`;
- exact/leading wording: `profile polynomial`, `binomial basis`, `leading coefficient`, `sharp constant`, `growing k`, `uniform in k`, `Beatty`, `Sturmian`, `Ferrers`, and `balanced boundary` with permutation-pattern terms;
- correction checks: exact searches for `"2n^6/9"`, `"2m^6/9"`, `"5/36"`, the two-sided construction with `erratum`/`correction`, and the journal DOI;
- contradiction queries: `permutation discrepancy O(log n)`, `low discrepancy permutation intervals`, `quasirandom permutations O(log N)`, and `N^{k-1} log N` pattern discrepancy;
- author/citation chains: `Beniamini Lavee Linial` with `follow-up`, `k-profile`, and `discrepancy`;
- code/artifacts: exact baseline title with `GitHub` and the ICALP artifact chain.

Results were followed to the published baseline, its downloadable source, arXiv records, DBLP, the official ICALP record and artifact, both Cooper primary papers, the Král'--Pikhurko primary paper, and the Cooper--Petrarca primary preprint. Cooper narrows the quantitative boundary and Král'--Pikhurko narrows the qualitative one. No searched public result stated the exact bivariate composition profile formula, the local defect-two leading vector, the corrected coefficient, the arithmetic boundary-oscillation result, the growing-`k` regime, the balanced-boundary stability theorem, the log-free all-fixed-`k` upper bound, or an every-order family with that bound. No public erratum or later corrected version for the `2/9` coefficient was located. Search results were noisy and several indexes were incomplete, so the correct novelty language is:

> “Against the public corpus searched on 30 August 2026, we found no previous exact all-pattern bivariate binomial-basis formula or local general-`k` square leading vector for the two-sided Erdos--Szekeres family, no prior correction of its printed `k=4` coefficient or arithmetic boundary-oscillation theorem, no comparable balanced-boundary stability theorem, no explicit growing-`k` relative-balance regime, and no log-free all-fixed-`k` every-order theorem. Beniamini, Lavee and Linial introduced the full rectangular family and left the `k>4` exponent open; Král'--Pikhurko imply qualitative all-fixed-`k` uniformity; Cooper's generic transfer and Sós permutations give an explicit every-order upper bound with an additional logarithmic factor.”

Do not write “first”, “novel”, or “no prior work” without this dated scope.

## Terminal novelty expansion passes (2026-08-30 KST)

The first exact-title/citation-chain refresh queried the published DOI and the phrases `k-balanced`, `two-sided Erdős--Szekeres`, and `permutation profile discrepancy` across the research/general lanes. A late independent significance review then exposed a real omission in that pass: Cooper 2004 and Král'--Pikhurko 2013 had not been followed from broad quasirandom-permutation background into their exact quantitative and qualitative consequences. A subsequent adversarial search found Cooper's 2005 every-order Sós family and corrected the manuscript again: every-order explicitness itself is prior, while the log-free rate remains the bounded distinction. Searches using `balanced boundary`, `Ferrers`, `Beatty`, `Sturmian`, multirow, and low-discrepancy terminology found no comparable public stability theorem. The Semantic Scholar DOI endpoint still reported exactly one indexed BLL citer, arXiv:2407.04971 / ICALP 2025, whose primary record is algorithmic profile counting. This closes the refreshed lane only within the stated dated corpus and access limits; it is not an absolute priority guarantee.

## Access limits and negative-search bound

- Public web search cannot cover unpublished manuscripts, unindexed 2026 work, private correspondence, or all non-English sources.
- Google Scholar was not used as a complete citation database; its indexed links were discovery aids only.
- OpenAlex and Semantic Scholar disagreed on citing-work count.
- The Elsevier JCTA official pages blocked automated access; this affects venue comparison, not the scientific priority audit.
- The arXiv exact-title API endpoint was unavailable through one extractor, but the arXiv abstract/PDF and other metadata sources were directly inspected.

## Manuscript constraints after the refreshed audit

1. Credit Beniamini--Lavee--Linial for the full construction and the original `k=4` interpolation analysis, while stating their printed coefficient and the exact correction precisely rather than repeating it as validated fact.
2. State their lower bound with the same fixed-`k`, asymptotic quantifiers.
3. Cite Cooper 2004 as the generic interval-discrepancy-to-profile transfer, and Cooper 2005 for the explicit every-order Sós benchmark; state the one-logarithm gap without implying that every-order explicitness itself is new.
4. Cite Král'--Pikhurko to distinguish prior qualitative all-pattern quasirandomness from the new finite `O_k(1/N)` normalized rate.
5. Keep Cooper--Petrarca as concise historical background; it does not prove the quantitative bound.
6. Cite the ICALP 2025 profile-counting paper only when discussing computational verification or the broader `k`-profile literature; it is not a novelty predecessor for the theorem.
7. Bound every priority statement by this dated corpus and locate the contribution in the exact profile/leading-term theorem, balanced-boundary stability, explicit growing-`k` control, log-free collision argument, and prefix-balanced every-order boundary.
