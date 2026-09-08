# Fresh editorial/auditability review

**Candidate:** `2026-09-07-rc2`  
**Reviewed:** 2026-09-07 (KST)  
**Reviewer scope:** complete source/PDF editorial and auditability review. I read `main.tex`, `sharp_four.tex`, `SOURCE_README.txt`, `ARTIFACT.json`, and the complete `main.pdf`. I also compared the local published BLL PDF specified in the task. I did not rerun the paper's mathematical enumeration or perform an open-ended literature search.

## Verdict

**Weak accept on editorial/auditability grounds; no mandatory editorial revision identified on the reviewed artifact.** This is deliberately not a `strong_accept` and is not a mathematical-correctness, novelty, or journal-acceptance verdict. The exact candidate is unusually explicit about what is finite, asymptotic, construction-specific, and globally claimed.

## Artifact identity and production gate

- The observed `main.pdf` SHA-256 is exactly
  `754c47204264166538391bed520bbc806a0aa984ff01bbb59da0027a7e35e1c5`.
- The PDF has **30 pages**, exactly the stated limit.
- `pdfinfo` reports US-letter pages, `612 x 792` pt. The source declares `article[11pt,letterpaper]` and `geometry[margin=1in]`.
- The PDF has embedded fonts, no encryption or JavaScript, and no external figures or data files. The source manifest hashes agree with the observed source hashes for `main.tex`, `sharp_four.tex`, and `SOURCE_README.txt`.
- The fixed-time build command and byte-reproducibility claim are documented in `SOURCE_README.txt`; I did not rebuild the manuscript in this review, so that claim remains documentary rather than independently re-certified here.

The reviewed PDF is the exact hash above; no manuscript source was edited. The only requested deliverable is this report.

## Contribution hierarchy and scope

The hierarchy is clear and survives a full read:

1. Theorem 1.1 is explicitly identified as the central result. It gives one `k`-independent family `Pi_N`, a strict finite bound for every `N` and `2 <= k <= N`, and the fixed-`k` exponent consequence.
2. Sections 2--6 are explicitly identified as the proof of that primary all-size theorem. The construction, collision cancellation, jitter transfer, mechanical-row boundary estimate, and odd-size padding are introduced before the later structural material.
3. Section 7 is clearly secondary: an exact profile for complete two-sheet rectangles, local defect-two statistics, fixed-aspect limits, square-aspect comparison, and the BLL coefficient audit.
4. Section 8 is clearly a separate four-pattern completion family `Sigma_N`, not a strengthening of the finite universal theorem. The text says that the fixed insertion count is not optimized, that `1/144` is an asymptotic coefficient rather than a finite-size bound, and that the optimality statement is only within the stated completion class.

The manuscript repeatedly makes the important distinctions that could otherwise be overread:

- finite all-size bound versus asymptotic coefficient;
- `Pi_N` versus the separate `Sigma_N` construction;
- complete-rectangle results versus row-completed constructions;
- fixed-aspect or subsequence statements versus every size;
- class-restricted optimality versus optimality over all permutations;
- absolute density balance versus relative balance under `k! k^3 = o(N)`.

The conclusion also records the remaining global leading-constant and growing-`k` questions. I found no hierarchy or scope overclaim that requires correction. A preference-level improvement would be to name `Sigma_N` directly in the abstract sentence containing `1/144`, so that a reader scanning only the abstract cannot momentarily associate that coefficient with `Pi_N`.

## BLL comparison and citation locators

The comparison is auditably framed rather than presented as a vague priority claim. The manuscript gives locators for BLL's `Theorems 6 and 7`, `Definition 5.3`, `Definition 5.6`, `Notation 5.1`, and `Theorem 8`, and the local BLL PDF contains the cited definitions and results. The candidate also supplies the DOI and compares the actual finite construction, not merely two similarly named families.

The normalization discussion is particularly useful and complete:

- both constructions have permutation size `N = 2 m^2` in the square case;
- the centered `ell_infinity` statistic is identified;
- the candidate gives the exact finite formula, finite checks at `m=2,3,4`, and the `m=4` pattern check;
- it converts `m^6` to `N^3` explicitly;
- it states that the printed BLL `2 m^6/9` coefficient changes the displayed constant, not the `O(N^3)` order, and that no main theorem depends on the printed coefficient.

This is sufficient as a citation locator and normalization audit. No mandatory BLL-citation change was found. Preference only: adding the relevant published-PDF page numbers alongside the theorem/definition locators would make the correction easier for an editor to check, but theorem-level locators are already precise and stable.

The reference list is embedded in the source, all citation keys resolve, and the local cross-reference audit found no unresolved manuscript labels after accounting for the included `sharp_four.tex` file. The BLL PDF used for comparison was the supplied local file (observed SHA-256 `7e609e05ec08d508d0dc63638aca44f1a9540df473512ae02ae0c1dd6016dba`, 31 pages); I did not treat its Springer production marks or page geometry as requirements for this candidate.

## Self-containedness and auditability

The manuscript is self-contained at the level expected of a mathematical submission:

- pattern standardization, profile counts, discrepancy, and the uniform target are defined before use;
- the cell set, two colours, lexicographic keys, mechanical row, collision defect, and geometric realization are defined locally;
- the coupling/jitter vector is defined before the transfer bound, and the good/bad tuple classification explains every term in the interaction moment bound;
- the boundary class is counted exactly before its centered estimate is applied;
- the exact rectangular profile is expressed through compositions and admissible colour words, with a small `k=2` example;
- the local statistics `T_x`, `T_y`, `H`, `V`, and `M` are defined and tied back to the defect-two table;
- the four-pattern section gives finite polynomial ledgers and an explicit seven-pattern contrast rather than referring to an unavailable computation.

`sharp_four.tex` is explicitly listed as part of the submission source and is included by `main.tex`; there is no hidden source dependency, figure, dataset, or executable code needed to understand the claims. The declarations correctly state that auxiliary computations were finite checks and that the results are proved in the manuscript.

The only auditability preference is to print the smallest residual/nonnegativity slack in the finite insertion ledger (or its residual matrix) in addition to the displayed data. The present text exposes the weights, integer moment equations, matrix, baseline, and the finite check to be made; it reduces the check to a small stated ledger rather than hiding it behind code. I therefore do not classify the extra residual display as mandatory.

## Integer-moment ledger and the `1/144` scope

The large fixed insertion count used by the new `1/144` construction is openly stated in the sharp-four source and is not silently treated as a variable depending on `N` or `k`. The ledger makes clear that this constant belongs only to the separate asymptotic completion family. It does not enter, weaken, or alter the finite universal bound for `Pi_N` in Theorem 1.1.

The displayed integer-moment/Simpson ledger is structurally adequate for an editorial audit: target moments are specified, the correction matrix is displayed, nonnegativity is reduced to the finite set of stated entries, and the parity/limit passage is separated from the finite construction. The theorem's contrast is also explicitly normalized by the sum of absolute contrast coefficients and explicitly restricted to bounded-prefix-discrepancy rows and boundedly many insertions. I found no scope leak from that class result to a global lower bound for `delta_4(N)`.

This review did not independently enumerate the 24 four-pattern values or rerun the finite search, by instruction. Accordingly, the ledger assessment is an audit of presentation and inspectability, not an independent technical certificate of every arithmetic entry.

## Prose, notation, and scholarly presentation

The prose is formal and generally economical. The paper distinguishes inherited material from the new ingredient, uses descriptive theorem/lemma names, and places the main caveats next to the claims they qualify. The AI-use declaration is explicit, and funding, conflicts, data, and responsibility statements are present.

Preference-level polish only:

- name the separate `Sigma_N` family in the abstract next to `1/144`;
- optionally add PDF page locators to the BLL theorem/definition citations;
- optionally state the minimum residual in the integer ledger;
- before actual submission, confirm that the target submission system accepts this article-class source and its author-metadata convention. That is a venue-process check, not a defect under the stated 11pt/US-letter/1-inch requirement.

## All-page layout audit

I rendered all 30 candidate pages and inspected the full contact sheet plus full-resolution pages covering the title/abstract, the construction figure, dense proof pages, the ledger/table pages, the BLL comparison, the four-pattern formulas, and the final declarations/references page. The PDF text bounding boxes remain within the one-inch text block on every page; the recurring page-number footer is consistent.

No page-specific production defect was found:

- no clipped or overlapping text, equations, tables, or figure caption;
- no blank page or unexplained page break;
- no overfull line extending beyond the text block;
- no unreadable display or broken equation number;
- no missing, duplicated, or misplaced page number;
- no bad final-page break. Page 30 ends with the complete references list and normal remaining whitespace.

Figure 1 is compact but legible at full resolution, and the dense tables/ledgers remain readable. The candidate does not mimic the BLL PDF's Springer headers, article marks, or production furniture, as requested; its own simple page numbering is consistent. The layout therefore passes the stated 30-page, 11pt, US-letter, 1-inch editorial gate.

## Uncertainty and disposition

Confidence is high for the hash/page-count/layout and citation-locator findings, and moderate for the self-contained ledger assessment because I intentionally did not rerun mathematical enumeration or external literature verification. This report does not certify the mathematical correctness of the proofs, the novelty/priority record beyond the supplied BLL comparison, or eventual journal acceptance.

**Disposition on the exact hash `754c47204264166538391bed520bbc806a0aa984ff01bbb59da0027a7e35e1c5`: no supportable mandatory editorial/auditability revision found.** Any later source change requires a new PDF hash and a fresh package review.
