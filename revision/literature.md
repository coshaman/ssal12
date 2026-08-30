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
3. Their Theorem 8 specializes to the square `ES^pm(m,m)` and determines its 4-profile discrepancy, `2m^6/9+O(m^5)` in grid-side notation, by polynomial interpolation.
4. Their introduction and §7 explicitly say that tightness of the `Omega(n^{k-1})` lower bound for `k>4` remains open and ask whether the true order is `n^{k-1}` or `n^{k-1/2}`.

Therefore the defensible contribution is **not** any complete rectangular core, qualitative all-pattern quasirandomness, or the existence of one deterministic family for all fixed pattern sizes. BLL own the full two-sided rectangular family and the square `k=4` analysis. The successor first proves a stronger exact cancellation statement for every same-axis disjoint-pair layer, obtaining the log-free all-fixed-`k` bound on those complete cores. It then adds the genuinely new construction component: a prefix-balanced partial row, followed by a one-point odd-order extension. The resulting explicit family is independent of `k` and gives `O_k(N^{k-1})` for every `N>=k`. Combined with their Theorem 7, this closes the stated exponent question for all sufficiently large orders, not merely along `N=2m^2`. Titles, abstracts, related work, and theorem attribution must preserve all boundaries: Král'--Pikhurko already imply qualitative all-fixed-`k` uniformity of the BLL square sequence; Cooper's transfer and fixed-base products supply the nearest earlier general profile upper bound, with one logarithmic loss; the same-axis cancellation proof and every-order boundary balancing are the successor contributions.

## Citation-chain checks

### Later indexed citing work

Semantic Scholar’s DOI record reported one citing paper on 2026-08-30:

- Gal Beniamini and Nir Lavee, “Counting Permutation Patterns with Multidimensional Trees,” ICALP 2025, LIPIcs 334, Article 24, DOI `10.4230/LIPIcs.ICALP.2025.24`, arXiv:2407.04971.
- Official DROPS record and the 18-page paper were inspected. Its contribution is algorithmic pattern counting (`5`-, `6`-, and `7`-profiles) and it cites the baseline only as profile background. It does not state or prove an upper bound on minimum distance from a uniform `k`-profile.
- Temporary PDF: `/home/jihoon/tmp/tasks/ssal12/literature/counting-patterns-icalp2025.pdf`, SHA-256 `34df679539523f292b534aaea7b9e5e6cefa87215c0e239b6b6c0780adca56be`, 18 pages.

OpenAlex’s citing-work query reported zero citing records, whereas Semantic Scholar reported the ICALP paper. This index disagreement is recorded rather than resolved by treating either count as complete.

### Earlier related work

- Joshua N. Cooper, “Quasirandom Permutations,” *Journal of Combinatorial Theory, Series A* 106 (2004), 123--143, DOI `10.1016/j.jcta.2004.01.006`, arXiv:math/0211001, was inspected from the primary PDF. Theorem 4.1 and Proposition 4.4 show that interval discrepancy `D(sigma)` implies, for every fixed pattern size `k`, profile error `O_k((D(sigma)+1)N^{k-1})`. Corollary 5.5 and the discussion on pp. 25--27 give fixed-base self-products `sigma^(r)` of orders `N=2^r` with `D=O(r)=O(log N)`, hence the profile upper bound `O_k(N^{k-1} log N)` on those orders; Corollary 5.7 gives the matching `Omega(log N)` order for interval discrepancy of every permutation. Thus Cooper's generic transfer cannot certify a log-free profile rate merely by choosing a lower-interval-discrepancy family. This is the mandatory nearest quantitative comparison. It does not prove that the product profiles have discrepancy of exact logarithmic-loss order, the present log-free rate, or the present every-order construction. Temporary primary PDF: `/home/jihoon/tmp/tasks/ssal12/literature-refresh/cooper-quasirandom-permutations.pdf`, SHA-256 `5a156ec9c54aae1a2526f121d8ff6abd4184d70f44f373ea1520d56812be5b32`, 30 pages.
- Daniel Král' and Oleg Pikhurko, “Quasirandom Permutations Are Characterized by 4-Point Densities,” *Geometric and Functional Analysis* 23 (2013), 570--579, DOI `10.1007/s00039-013-0216-9`, arXiv:1205.3074, was inspected at Theorem 1, Proposition 2, and Theorem 3. Since BLL's square family has every 4-pattern density tending to `1/24`, this characterization already implies that every fixed pattern density tends to uniform on the same family. That is only an `o(N^k)` error statement; it does not supply the finite `O_k(N^{k-1})` rate. Temporary primary PDF: `/home/jihoon/tmp/tasks/ssal12/literature-refresh/kral-pikhurko-quasirandom.pdf`, SHA-256 `f32401ee99e73320df73e353d35a6186dc93320c752d01ac53549c58d69fcb31`, 10 pages.
- Joshua Cooper and Andrew Petrarca, “Symmetric and Asymptotically Symmetric Permutations,” arXiv:0801.4181v1 (2008), was inspected at the abstract, introduction, definitions, and asymptotic-symmetry section. It studies exact and asymptotic symmetry and inflation; it predates the finite `Omega(n^{k-1})` distance problem and does not contain the present collision-layer theorem. It is useful background but not the source of the claimed construction or bound.
- Crudele--Dukes--Noel (arXiv:2303.04776) and the 2026 Cooper--Dukes fuzzy-Latin-square work were checked as title-adjacent qualitative/fractional lanes. Neither proves a finite `O_k(N^{k-1})` bound for a single permutation.

## Dated searches and decisions

Queries run on 2026-08-30 across the configured research/general/arXiv/code search lanes included:

- exact title and DOI: `"How Balanced Can Permutations Be"`, `"2306.16954"`, and `"s00493-024-00127-x"`;
- problem wording: `"distance from k-balanced" permutation`, `"balanced permutations" "k-profile" discrepancy`, and `permutation profiles approximately balanced uniform discrepancy`;
- construction aliases: `"two-sided Erdős–Szekeres"`, `"two-sided Erdos-Szekeres"`, and combinations with `permutation`, `pattern`, and `profile`;
- result wording: `fixed k`, `k>4`, `tight`, `n^{k-1}`, `near-balanced permutation profiles`, and `collision defect`;
- contradiction queries: `permutation discrepancy O(log n)`, `low discrepancy permutation intervals`, `quasirandom permutations O(log N)`, and `N^{k-1} log N` pattern discrepancy;
- author/citation chains: `Beniamini Lavee Linial` with `follow-up`, `k-profile`, and `discrepancy`;
- code/artifacts: exact baseline title with `GitHub` and the ICALP artifact chain.

Results were followed to the published baseline, arXiv records, DBLP, the official ICALP record and artifact, Cooper's 2004 primary paper, the Král'--Pikhurko primary paper, and the Cooper--Petrarca primary preprint. Cooper materially narrows the significance boundary: his discrepancy transfer and fixed-base self-products supply the prior `O_k(N^{k-1} log N)` profile upper bound for every fixed pattern size on orders `N=2^r`, not merely the random `N^{k-1/2}` scale. Král'--Pikhurko materially narrows the qualitative boundary: all-fixed-`k` quasirandomness of the BLL square family was already implicit. No searched public result stated the present log-free all-fixed-`k` upper bound for that family, and none supplied the stronger every-order family. Search-engine results were noisy and several lanes reported incomplete indexing, so the correct novelty language is:

> “Against the public corpus searched on 30 August 2026, we found no previous proof that the two-sided Erdos--Szekeres family has log-free `O_k(N^{k-1})` discrepancy for every fixed `k`, nor an every-order extension with this bound. Beniamini, Lavee and Linial proved the square-family case `k=4` and explicitly left `k>4` open; Král'--Pikhurko imply qualitative all-fixed-`k` uniformity; Cooper's generic discrepancy transfer and fixed-base products supply a profile upper bound with an additional logarithmic factor on geometric orders.”

Do not write “first”, “novel”, or “no prior work” without this dated scope.

## Terminal novelty expansion passes (2026-08-30 KST)

The first exact-title/citation-chain refresh queried the published DOI and the phrases `k-balanced`, `two-sided Erdős--Szekeres`, and `permutation profile discrepancy` across the research/general lanes. A late independent significance review then exposed a real omission in that pass: Cooper 2004 and Král'--Pikhurko 2013 had not been followed from broad quasirandom-permutation background into their exact quantitative and qualitative consequences. Their primary papers were inspected, and the manuscript was corrected rather than treating the earlier negative search as closure. A subsequent adversarial search for `O(log N)` interval-discrepancy permutations and pattern-count consequences found no closer log-free theorem. The Semantic Scholar DOI endpoint still reported exactly one indexed BLL citer, arXiv:2407.04971 / ICALP 2025, whose primary record is algorithmic profile counting. This closes the refreshed lane only within the stated dated corpus and access limits; it is not an absolute priority guarantee.

## Access limits and negative-search bound

- Public web search cannot cover unpublished manuscripts, unindexed 2026 work, private correspondence, or all non-English sources.
- Google Scholar was not used as a complete citation database; its indexed links were discovery aids only.
- OpenAlex and Semantic Scholar disagreed on citing-work count.
- The Elsevier JCTA official pages blocked automated access; this affects venue comparison, not the scientific priority audit.
- The arXiv exact-title API endpoint was unavailable through one extractor, but the arXiv abstract/PDF and other metadata sources were directly inspected.

## Manuscript constraints after the refreshed audit

1. Credit Beniamini--Lavee--Linial for both the construction and the `k=4` analysis.
2. State their lower bound with the same fixed-`k`, asymptotic quantifiers.
3. Cite Cooper 2004 as the nearest quantitative comparison and state the one-logarithm gap without implying his product orders already give the present every-order result.
4. Cite Král'--Pikhurko to distinguish prior qualitative all-pattern quasirandomness from the new finite `O_k(1/N)` normalized rate.
5. Keep Cooper--Petrarca as concise historical background; it does not prove the quantitative bound.
6. Cite the ICALP 2025 profile-counting paper only when discussing computational verification or the broader `k`-profile literature; it is not a novelty predecessor for the theorem.
7. Bound every priority statement by this dated corpus and locate the contribution in the log-free same-axis layer-uniformity argument plus the prefix-balanced every-order boundary.
