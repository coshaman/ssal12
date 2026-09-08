# Reader and author guide to the confirmed SSAL RC4

This guide is not an additional theorem or a substitute for the article's proofs. It refers to `2026-09-08-generalized-rc4/main.pdf`, SHA-256 `6715683a872da64a9cf59225caba1bc96d88cda45e20c0e0f932f530b65e5a79`.

| Object | Construction and parameters | Result actually stated | Boundary |
|---|---|---|---|
| Universal family Pi_N | Explicit at every size; independent of the queried pattern length k | The all-size absolute discrepancy bound, optimal fixed-k exponent for k>=4, and relative balance for k=o(N^(1/4)) | The largest possible relative regime is not determined |
| Complete signed rectangle | Exact core with dimensions a,b | Exact finite profile and local leading vector | A diagnostic/analytic core, not by itself the every-size completion |
| Xi_N^(k,theta) | Fixed k and prescribed positive aspect; bounded insertions obtained by moment realization | Exact optimal leading constant within the specified standard-orientation, bounded-prefix-row/bounded-insertion class | Nonconstructive; no small insertion-count or efficient-coordinate guarantee; not arbitrary-permutation optimality |
| Explicit Sigma_N | 24 even / 29 odd insertions in its eventual branch, with a finite fallback | Four-pattern discrepancy divided by N^3 tends to 1/144 | The four-pattern converse is restricted to its stated completion framework |

The relative-balance proof uses falling factorials for the lower count and rising factorials for the upper count. Its logarithmic error is O(k^2/sqrt(N)); the condition k=o(N^(1/4)) makes this quantity tend to zero. This does not make the separate IFT construction uniform in k.

## Evidence layers

- The analytical arguments are printed in the article.
- The LP table has exact primal/dual certificates, including the Q(sqrt(3)) k=6 optimum and its three global aspect bounds.
- `validation-source.zip` contains the exact certificate data, checker and copied paper inputs. Replay with `python3 -B -m validation.certificate_audit` and `python3 -B -m validation.manuscript_audit` from its extraction root.
- The source audit covers specified displays; it is not a parser or proof checker for the entire article.
- `PAPER_ARTIFACT.sha256`, the release checksums and the source-hashed audit reports identify the accompanying artifact. No public upload has been made.
- Human authors must approve the exact mathematics, references, disclosures and submission declarations.

## Optional-review dispositions

The full-paper completion review suggested a one-page quantifier map and a more prominent evidence legend. This guide supplies them without displacing printed proofs from the 30-page article; the introduction and theorem statements already give the necessary in-paper restrictions.

A further exact table of the cubic endpoint values was not inserted: the article supplies all polynomial data and the common sign pattern, and the exact validation checks every endpoint. Repeating the large rational values would add data volume rather than a missing premise. A second parity diagram was likewise not added: the explicit H rule and mass calculation already identify the five-point neutral tail.

The proposed extra BLL convention comparison is already in the labeled remark (coordinate keys, color exchange, N=2m^2 and centered normalization). The formula-to-N^(1/4) connection is also already explicit in the logarithmic estimate. Exact artifact hashes remain in the manifest/audit files instead of being duplicated into the mathematical text.

## Separate pending scope

The proof-reviewed oriented 12/17-point candidate with constant 1/192 changes the tie-orientation construction class. It is not part of RC4. Its adoption question received no answer, so neither approval nor rejection is presumed. See `review/2026-09-08-oriented-completion-candidate.md` and the accompanying focused proof review.
