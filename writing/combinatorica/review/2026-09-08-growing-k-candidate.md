# Candidate: stronger growing-k relative balance

Status: parent derivation awaiting independent checking in the RC3 technical/structural pass. No frozen artifact is changed.

For a complete a by b signed rectangle, the exact composition formula has 0 <= w_tau(alpha,beta) <= 2^k, with equality 2^k for the two singleton compositions. Also sum over compositions alpha of k of binom(a,length(alpha)) = binom(a+k-1,k), by counting multisets. Therefore, uniformly over tau,

2^k binom(a,k) binom(b,k) <= #tau(ESpm(a,b)) <= 2^k binom(a+k-1,k) binom(b+k-1,k).

Let a,b,r be the universal Pi_N construction's even-core parameters. Pi_N contains ESpm(a,b). For even N it is induced by a subset of ESpm(a+1,b). For odd N, the appended northeast element can be represented by the single positive point in cell (a+2,b+1); thus Pi_N is induced by a subset of ESpm(a+2,b+1). Restriction preserves both total orders and hence pattern counts are monotone under this containment.

Take A=a+2 and B=b+1 for a uniform upper bound. Then a,b,A,B are comparable to sqrt(N/2), N=2ab+O(sqrt(N)), and 2AB=N+O(sqrt(N)). Dividing the sandwich by binom(N,k)/k! gives lower and upper ratios

L = 2^k (a)_k (b)_k / (N)_k,
U = 2^k A^(rising k) B^(rising k) / (N)_k.

For k=o(N^(1/4)), logarithmic product estimates give log L >= -C k^2/sqrt(N) and log U <= C k^2/sqrt(N), with an absolute C and uniformly in tau. Hence

k! #tau(Pi_N) / binom(N,k) = 1+O(k^2/sqrt(N)) = 1+o(1).

This would strengthen the currently stated factorial sufficient condition to relative balance for k=o(N^(1/4)), for the unchanged explicit universal family. It does not replace the sharper fixed-k N^(-1) error rate or the absolute-balancing regime k=o(N^(1/3)). It does not prove relative balance up to that latter exponent: the elementary product sandwich requires k^2/sqrt(N) to vanish.

Check before integration: exact composition identity and uniform constants; odd induced-subset containment; correct normalization by binom(N,k)/k!, not N^k/k!; absence of circular use of the main theorem; and no novelty claim beyond the self-contained consequence. If sound, a square-only version of the dimension-search lemma suffices for the explicit Sigma_N construction and can save space; preserve its more general predecessor in companion material rather than dropping proofs.
