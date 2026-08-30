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
2. Their Definition 5.6 introduces the same geometric object used here: the union of oppositely rotated copies of the `[m] x [m]` grid, called the two-sided Erdos--Szekeres permutation.
3. Their Theorem 8 determines its 4-profile discrepancy, `2m^6/9+O(m^5)` in their grid-side notation, by polynomial interpolation.
4. Their introduction and §7 explicitly say that tightness of the `Omega(n^{k-1})` lower bound for `k>4` remains open and ask whether the true order is `n^{k-1}` or `n^{k-1/2}`.

Therefore the defensible contribution is **not** the square construction. The successor first proves a stronger exact cancellation statement for every same-axis disjoint-pair layer, obtaining the all-fixed-`k` bound on the Beniamini--Lavee--Linial square family. It then removes the size-subsequence restriction with a new prefix-balanced partial row and a one-point odd-order extension. The resulting explicit family is independent of `k` and gives `O_k(N^{k-1})` for every `N>=k`. Combined with their Theorem 7, this closes the stated exponent question for all sufficiently large orders, not merely along `N=2m^2`. Titles, abstracts, related work, and theorem attribution must preserve both boundaries: BLL own the two-sided square family and its `k=4` analysis; the same-axis cancellation proof and every-order boundary balancing are the successor contributions.

## Citation-chain checks

### Later indexed citing work

Semantic Scholar’s DOI record reported one citing paper on 2026-08-30:

- Gal Beniamini and Nir Lavee, “Counting Permutation Patterns with Multidimensional Trees,” ICALP 2025, LIPIcs 334, Article 24, DOI `10.4230/LIPIcs.ICALP.2025.24`, arXiv:2407.04971.
- Official DROPS record and the 18-page paper were inspected. Its contribution is algorithmic pattern counting (`5`-, `6`-, and `7`-profiles) and it cites the baseline only as profile background. It does not state or prove an upper bound on minimum distance from a uniform `k`-profile.
- Temporary PDF: `/home/jihoon/tmp/tasks/ssal12/literature/counting-patterns-icalp2025.pdf`, SHA-256 `34df679539523f292b534aaea7b9e5e6cefa87215c0e239b6b6c0780adca56be`, 18 pages.

OpenAlex’s citing-work query reported zero citing records, whereas Semantic Scholar reported the ICALP paper. This index disagreement is recorded rather than resolved by treating either count as complete.

### Earlier related work

- Joshua Cooper and Andrew Petrarca, “Symmetric and Asymptotically Symmetric Permutations,” arXiv:0801.4181v1 (2008), was inspected at the abstract, introduction, definitions, and asymptotic-symmetry section. It studies exact and asymptotic symmetry and inflation; it predates the finite `Omega(n^{k-1})` distance problem and does not contain the present collision-layer theorem. It is useful background but not the source of the claimed construction or bound.
- The baseline’s own references and discussion connect the question to quasirandom permutations and pattern-profile counting. Those are background lanes, not evidence that the quantitative finite discrepancy theorem was already known.

## Dated searches and decisions

Queries run on 2026-08-30 across the configured research/general/arXiv/code search lanes included:

- exact title and DOI: `"How Balanced Can Permutations Be"`, `"2306.16954"`, and `"s00493-024-00127-x"`;
- problem wording: `"distance from k-balanced" permutation`, `"balanced permutations" "k-profile" discrepancy`, and `permutation profiles approximately balanced uniform discrepancy`;
- construction aliases: `"two-sided Erdős–Szekeres"`, `"two-sided Erdos-Szekeres"`, and combinations with `permutation`, `pattern`, and `profile`;
- result wording: `fixed k`, `k>4`, `tight`, `n^{k-1}`, `near-balanced permutation profiles`, and `collision defect`;
- author/citation chains: `Beniamini Lavee Linial` with `follow-up`, `k-profile`, and `discrepancy`;
- code/artifacts: exact baseline title with `GitHub` and the ICALP artifact chain.

Results were followed to the published baseline, arXiv records, DBLP, the official ICALP record and artifact, and the Cooper--Petrarca primary preprint. No searched public result stated the present all-fixed-`k` upper bound, and none supplied the stronger every-order family. Search-engine results were noisy and several lanes reported incomplete indexing, so the correct novelty language is:

> “Against the public corpus searched on 30 August 2026, we found no previous proof that the two-sided Erdos--Szekeres family has `O_k(N^{k-1})` discrepancy for every fixed `k`, nor an every-order extension with this bound; Beniamini, Lavee and Linial proved the square-family case `k=4` and explicitly left `k>4` open.”

Do not write “first”, “novel”, or “no prior work” without this dated scope.

## Terminal novelty expansion pass (2026-08-30 KST)

A final exact-title/citation-chain refresh queried the published DOI and the phrases `k-balanced`, `two-sided Erdős--Szekeres`, and `permutation profile discrepancy` across the research/general lanes. The Semantic Scholar DOI endpoint still reported exactly one indexed citer, arXiv:2407.04971 / ICALP 2025, whose primary record is an algorithmic profile-counting paper rather than an upper-bound predecessor. OpenAlex citation endpoints were inaccessible in this final pass, and broad search results were noisy; no new primary candidate reached the relevance threshold for a novelty or theorem change. This closes the terminal search lane only within the stated dated corpus and access limits.

## Access limits and negative-search bound

- Public web search cannot cover unpublished manuscripts, unindexed 2026 work, private correspondence, or all non-English sources.
- Google Scholar was not used as a complete citation database; its indexed links were discovery aids only.
- OpenAlex and Semantic Scholar disagreed on citing-work count.
- The Elsevier JCTA official pages blocked automated access; this affects venue comparison, not the scientific priority audit.
- The arXiv exact-title API endpoint was unavailable through one extractor, but the arXiv abstract/PDF and other metadata sources were directly inspected.

## Required manuscript changes

1. Credit Beniamini--Lavee--Linial for both the construction and the `k=4` analysis.
2. State their lower bound with the same fixed-`k`, asymptotic quantifiers.
3. Add Cooper--Petrarca only as concise historical background if space permits; do not imply it proves the quantitative bound.
4. Cite the ICALP 2025 profile-counting paper only if discussing computational verification or the broader `k`-profile literature; it is not a novelty predecessor for the theorem.
5. Bound every priority statement by this dated corpus and locate the contribution in the same-axis layer-uniformity argument plus the prefix-balanced every-order boundary.
