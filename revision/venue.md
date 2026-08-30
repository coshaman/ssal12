# Venue fit and submission gates

Date: 2026-08-30 KST.

## Recommendation

**Primary target: Combinatorica**, subject to the author-controlled gates below.

The paper now has a coherent specialist contribution rather than a single narrow exponent improvement:

- it resolves Beniamini–Lavee–Linial’s exponent question at every order for each fixed `k>=4`;
- obtains explicit cubic-in-`k` simultaneous constants;
- proves absolute and relative growing-pattern regimes;
- gives exact rectangular profiles and a full aspect-dependent leading vector;
- optimizes the `k=4` complete-rectangle aspect and corrects the printed square coefficient;
- identifies the unique negative square extremizer and all nonnegative fixed-offset limits;
- proves a reusable necessary-and-sufficient critical perturbation criterion for additions and holes.

This combination of exact enumeration, extremal asymptotics, explicit construction, and structural transfer is plausibly within Combinatorica’s scope. It remains a venue recommendation, not an acceptance prediction.

## Fallbacks

If a handling editor judges the conceptual breadth below Combinatorica’s bar, the strongest natural fallbacks are:

1. *Journal of Combinatorial Theory, Series A*;
2. *European Journal of Combinatorics*;
3. *Electronic Journal of Combinatorics*.

The current paper should not be padded to pursue a broader venue. Its proofs and exact formulas are already dense; extra examples or a construction figure would add length without closing a scientific gap.

## Evidence against desk rejection

The final manuscript should make these points visible in the abstract/introduction:

- every-order explicitness alone is prior work (Cooper 2005);
- the quantitative advance is the log-free exponent-optimal rate plus exact and growing-length results;
- BLL own the complete rectangular core;
- the `5/36` statement is source-normalized and carefully worded;
- fixed-`k`, growing-`k`, and extremal claims are separated;
- the perturbation theorem has an iff first-order criterion at its stated `O(sqrt(A))` scale, not only a construction-specific sufficient condition.

The revised source now does so.

## Validation bar before submission

- all theorem statements and constants independently rederived;
- exact artifact schema semantically validates pattern labels and all raw vectors;
- exactly 26 tests pass under Python 3.10 and 3.12 if both remain available;
- two fresh authoritative reproductions are byte-identical;
- source snapshot, toolchain isolation, frozen predecessor, references, PDF text/metadata/fonts, and visual pages pass;
- no generated product is committed;
- novelty wording remains dated and corpus-bounded.

## External author-controlled gates

These cannot be completed autonomously and must remain explicit:

- author identity, order, affiliations, and email addresses;
- corresponding author;
- acknowledgments and funding;
- conflicts of interest;
- author contributions;
- AI/tool-use disclosure if required by the selected venue;
- approval of the `2/9 -> 5/36` correction wording;
- final venue and cover letter;
- preprint decision;
- artifact license, archive authority, and immutable URL/DOI;
- submission/publication authority.

No invented attestations or placeholder licenses should be added. The source’s availability statement records that the finite-check package and isolated driver are supplied with the manuscript source, but that the driver is invoked from the repository root and a standalone `revision/` copy is not a complete reproduction contract.

## Decision

Scientifically, the paper is suitable for a Combinatorica attempt after final validation. Administratively, it is not submission-ready until the external gates above are resolved by the authors.