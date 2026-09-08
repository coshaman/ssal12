# Cover-letter draft — Combinatorica

Dear Editors,

Please consider **“Near-Balanced Permutations at Every Size”** for publication in *Combinatorica*.

Beniamini, Lavee, and Linial proved an order-N^(k−1) lower bound for every fixed k≥4, and matched that order for four-point patterns along the square orders 2m². A generic all-size baseline from Cooper’s discrepancy estimate and explicit Sós permutations gives O_k(N^(k−1) log N). Our primary contribution is one explicit family, independent of k and defined at every permutation size, with pattern discrepancy below 14k³N^(k−1)/(3k!). Combined with the Beniamini–Lavee–Linial lower bound, this establishes the optimal fixed-k exponent at every size. A direct exact-profile comparison also gives relative balance throughout k=o(N^(1/4)) for the same universal family.

The proof’s central mechanism is a pattern-uniform coupling for collision-free classes and isolated same-axis collision pairs, leaving only interacting collisions to estimate. We also obtain the exact complete-rectangle profile, a local leading-vector formula, and an eventual explicit 24/29-point completion whose normalized four-pattern discrepancy tends to 1/144. A four-pattern contrast proves optimality within the stated fixed-aspect, bounded-prefix-row, bounded-insertion framework.

A separate fixed-k theorem characterizes the optimum at each prescribed positive aspect θ by the finite centered-assignment LP value q_k(θ)/[2k!(k−2)!]. Equal-weight moment realization cancels the bounded row term at every size. This theorem is nonconstructive and parameter-dependent, not a replacement for the explicit universal family. Exact certificates show square-aspect optimality within these completion classes for k=4,5,7,8. For k=6, the exact best aspects in this framework are 2-2sqrt(3)/3 and its reciprocal, with minimum LP value (111+5sqrt(3))/60. We make no claim of optimality over arbitrary permutations.

The analytical arguments are given in the manuscript. The finite LP values and dual comparisons have exact rational and Q(sqrt(3)) certificates and a standalone solver-free checker in the accompanying validation package. That package also independently checks finite profiles, displayed source data, and the scoped Beniamini–Lavee–Linial coefficient comparison. Finite validation does not replace the universal proofs.

We believe the connection to *Combinatorica*’s paper *How Balanced Can Permutations Be?*, together with the all-size exponent result and bounded-completion theory, makes the manuscript appropriate for the journal.

**Before submission, all authors must confirm:** the exact final manuscript and certificates; original and exclusive submission; authorship and author order; declarations; and the included generative-AI disclosure. The disclosure identifies AI assistance with proof exploration, checking, auxiliary computations, and editing; the authors retain responsibility. Jihoon’s approval of this revision’s scope is not an all-author attestation of its new mathematics.

Sincerely,

Wonjun Cho, Seonguk Choi, Minho Cho, and Jihoon Oh

Correspondence: Jihoon Oh — `jihoonoh@hanyang.ac.kr`
