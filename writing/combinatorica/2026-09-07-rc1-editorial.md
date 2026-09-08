# Editorial/auditability referee report — RC1

**Candidate:** `2026-09-07-rc1`  
**Review date:** 2026-09-07 (KST)  
**Recommendation:** **Minor revision before author approval/submission; not a strong-accept recommendation.**

## Coverage and artifact identity

I read all 1,742 lines of `main.tex`, all 544 lines of `sharp_four.tex`, the complete 30-page `main.pdf`, and the supplied published Beniamini–Lavee–Linial (BLL) PDF.  I did not edit the candidate sources or PDF.  The requested PDF hash is verified:

```text
f41365799c118ed77faa39ccda341f4d19d6c24e7cfabc68b9d4d71c29a53943  main.pdf
```

The source hashes also agree with `IDENTITY.json`:

```text
f9ca4b61d2af43005211629aba299236d8f96523bac8935f1290365f326c56e3  main.tex
779642411b7a073ba701c8f6afc9f3c25848526fde168f098953b1739868fec4  sharp_four.tex
```

The candidate is 30 pages, MediaBox 612 x 792 pt (US letter).  The source declares 11pt letter paper and 1in geometry; extracted body bounds are consistent with the 1in left/right margins.  A clean two-pass compilation of a disposable copy produced 30 pages, the same extracted text, no overfull/underfull-box messages, and no unresolved cross-references on the final pass.

## Substantive audit

The contribution is framed correctly against BLL.  The manuscript distinguishes:

- the BLL lower bound for every fixed `k >= 4`;
- the universal, `k`-independent all-size family `Pi_N` and its explicit coarse bound;
- the exact complete-rectangle profile and its square/aspect leading terms; and
- the separate `Sigma_N` four-point construction, whose `1/96` result is claimed only within the stated fixed-aspect shifted-row/bounded-rightmost-padding class.

That last scope restriction is visible in the abstract, introduction, theorem statement, conclusion, and the optimality proof.  No claim that `1/96` is optimal over all permutations was found.

I found no mathematical counterexample in the frozen candidate.  The following independent checks passed:

- key injectivity and the small-angle geometric realization, including the signs in the two coordinate keys;
- the mechanical-row prefix/rank formulas and the weighted-rank variation bound;
- the jitter coupling, bad-tuple union ledger, and the constants in `C_rho(k)` and the `14/3` normalization;
- the one-point padding recurrence, including the `k=M+1` convention;
- direct small-rectangle checks of the exact composition formula and the defect-two formula;
- the displayed `Pi_14` permutation, which evaluates to
  `12,7,3,2,6,11,13,8,4,1,5,10,14,9`;
- the `A_m` block/inverse-position ledger for several `m` (and the residue-class argument covering all `m >= 2`);
- the square four-point finite values `61/12`, `141/2`, and `1375/3` for `m=2,3,4`, respectively, and `#_{1234}=1040` at `m=4`;
- the `P_3` and `P_4` root specifications, whose interval endpoint signs alternate as claimed, their Newton power sums, the common moment vector, the shift vector `(-14,3,1,10)/1728`, and the final 24-pattern table; and
- the four-pattern contrast eliminating all terminal corrections `c_t`.

The BLL comparison is also correctly normalized.  The supplied published PDF prints Theorem 8 as `2 n^6/9 + O(n^5)` for the two-sided square construction.  The candidate’s direct count gives `5 m^6/36 + O(m^4) = 5 N^3/288 + O(N^2)` with `N=2m^2`; its finite checks support that conversion.  The BLL PDF is publisher production layout (31 pages and a different page size), so it was used for source/theorem comparison, not as the candidate formatting standard.

## Required revisions before submission

1. **Repair or augment reference [8].**  The journal landing page for Crudele–Dukes–Noel confirms the article and displays DOI `10.19086/da.122973`, but the DOI resolver/Crossref lookup returned HTTP 404 during this audit.  Add the verified Discrete Analysis landing-page URL (or otherwise verify DOI activation/correctness) so the cited source is actually recoverable.  The other DOI/arXiv links checked were recoverable.

2. **Narrow the Cooper–Dukes related-work sentence.**  The sentence that they “classify rational linear combinations of mixed-length patterns whose order-preserving matrix lifts are constant” reads as a classification of the whole class.  The cited arXiv work describes a near-classification in the four-term vanishing case and a classification of specified six-term solutions, not an unrestricted classification.  Reword this sentence and cite the precise scope/section or theorem.

3. **Make the algebraic padding coordinates explicit at the point of use.**  The construction first refers to “the `m` points ... with coordinates from `P_m`,” although `P_m` denotes the two different root polynomials and the actual coordinates are the ordered roots `v_j`.  State explicitly: for `m=3` use the ordered roots of `P_3`, and for `m=4` the ordered roots of `P_4`, with the listed isolating intervals.  For auditability, include the endpoint sign pairs (or an equivalent exact certificate) rather than only saying that signs can be evaluated.  This is a clarity/reproducibility revision, not a detected root error.

4. **Package the two source files together and preserve the include path.**  `sharp_four.tex` is an input fragment depending on macros, labels, and equations in `main.tex`; it is not a standalone source.  The submission source archive must include both files (and any build instructions required by the journal) in the demonstrated relative layout.  The current PDF/source pair is internally consistent.

5. **Author/policy verification of the AI disclosure.**  Before submission, the authors must confirm that the names “OpenAI’s GPT-5.6 and GPT-6 Astra” are the exact tools/models used and that this wording complies with the then-current Combinatorica disclosure policy.  This cannot be verified from the mathematical manuscript and should not be left as an unconfirmed factual declaration.

## Optional editorial improvements

- Lemma 7.2 is introduced at the bottom of page 13 while its displayed statement begins on page 14.  Keep the heading and formula together if possible (`\needspace` or a controlled break).
- A sentence is split across pages 8–9, and page 30 is a sparse second bibliography page.  Neither is defective under the 30-page rule; they are only polish issues.
- Figure 1 and the finite tables are readable at the rendered 11pt submission size and are distinguishable without relying solely on color.  Enlarging the small figure labels would be a taste improvement, not a required change.
- Consider adding one sentence after the root table giving the actual sign pattern; this would improve auditability without changing the construction.

## Verdict and uncertainty

The frozen RC1 is mathematically coherent on the checks above, structurally well ordered, and visually suitable for the stated official submission format.  I recommend revision rather than rejection or a major rewrite, but I would not treat it as submission-ready until the citation/link, related-work scope, root-coordinate wording, source packaging, and author disclosure checks are resolved and approved by all authors.

This report does not certify every all-`k` line by exhaustive enumeration or replace author responsibility for the full proof.  I did not inspect auxiliary review/technical notes or any proposed broader `1/144` insertion theorem outside this immutable RC1; conclusions here concern only the requested `main.tex`, `sharp_four.tex`, candidate PDF, and supplied BLL primary PDF.
