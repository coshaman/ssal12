# Candidate general square-aspect bounded-insertion theorem

**Status:** mathematical candidate for independent scrutiny, not an active manuscript theorem. It uses the current manuscript's proved core profile and general fixed-k boundary-leading proposition. No assertion about the manuscript's existing k-independent family or global optimality is intended.

## Inputs and candidate statement

Fix an integer k>=4. Put A_k=2 k! (k-2)!, s_k=((k-1)!)^2 and

    g_k(tau)=T_x(tau)+T_y(tau)+(11-4k)/3 - k/(k-1) sum_i H_i V_i,
    q_k=min_{D: sum_ij D_ij=0} max_tau |g_k(tau)-sum_i D_i,tau(i)|.

The minimum is attained: assignment-sum vectors form a finite-dimensional closed linear subspace of R^(k!), and the l-infinity distance to that subspace attains its minimum. A double-centered representative D may be chosen.

**Candidate theorem.** There exists a family of permutations Xi_N^(k), depending on k, obtained from near-square two-sheet cores with bounded-prefix partial rows and at most M_k additional points, such that

    lim_{N->infinity} delta_(Xi_N^(k),k)/N^(k-1) = q_k/A_k.

Here M_k is fixed with respect to N but not explicitly small; the insertion macro-coordinates may depend on N. Moreover, every family in this square-aspect, uniformly bounded-prefix, uniformly bounded-insertion class has liminf of normalized discrepancy at least q_k/A_k. This is NOT an assertion about arbitrary aspects, arbitrary permutations, unbounded insertions, growing k, or an efficient/small-coordinate construction.

Precisely, the lower-bound class consists of cores with positive integers a,b tending to infinity, a/b->1, a partial row {a+1} x R with R subset {1,...,b}, and one constant C bounding all prefix discrepancies of R relative to |R|/b. At each size insert m<=M further points into the two total orders without changing the old orders, for one constant M independent of size. Arbitrary insertion ranks, including endpoints, are allowed. The resulting order is N=2(ab+|R|)+m; the liminf is along every such unbounded sequence of orders. No unmentioned geometric separation of insertions is required.

For k=4,...,8 the accompanying exact rational primal/dual certificates give q_k=2/3,5/4,2,62/21,109/28. The corresponding normalized constants are 1/144,1/1152,1/17280,31/12700800,109/1625702400. These LP values are independently certified; the theorem connecting them to all-size constructions is the object of this candidate review.

## 1. Every centered moment target is attainable by a bounded unit list

Let B(u)=(binom(k-1,j) u^j (1-u)^(k-1-j))_(j=0,...,k-1), P=I-11^T/k, and V={T:T1=0,1^T T=0}. Define the moment map on a finite ordered list Z=((u_l,v_l)) by

    F(Z)=P [sum_l B(u_l)B(v_l)^T] P in V.

Claim: for every compact set K in V, there is one integer m and a continuous choice of m-point lists Z(T), T in K, with all macro-coordinates in a fixed compact subset of (0,1)^2, such that F(Z(T))=T. Repeated macro-coordinates and unit multiplicities are permitted. There are also odd-cardinality neutral lists.

Proof of the claim:

(a) Take a positive k-node Gauss quadrature for Lebesgue measure on [0,1], with distinct interior nodes x_1,...,x_k and weights w_i>0. It is exact through degree 2k-1, hence for degrees 0,...,k-1. For every sufficiently large integer L, choose positive integers n_i with sum n_i=L and n_i/L=w_i+O(1/L). At the original Gaussian rule, the derivatives of the first k-1 moments with respect to any k-1 distinct nodes are d w_i x_i^(d-1), 1<=d<=k-1: an invertible scaled Vandermonde matrix. The implicit-function theorem, treating the weights as parameters and fixing the remaining node, therefore adjusts the nodes by O(1/L) so the rounded weights integrate degrees 1,...,k-1 exactly. The degree-zero constraint is automatic. Thus an equal-weight multiset U_L of cardinality L integrates all B_j exactly, and sum_(u in U_L) B(u)=L*1/k. The construction holds for every sufficiently large L, including odd L, retaining k distinct interior support nodes.

(b) The product of two such multisets is a neutral list Z_0, since its moment matrix is m_0*11^T/k^2. At Z_0, allow the u-coordinate of one indexed point in each distinct support pair to move independently. The derivatives of F are B'(x_i) tensor P B(y_j). The vectors B'(x_i) span the zero-sum hyperplane H: if a linear combination of Bernstein polynomials has derivative zero at k distinct nodes, its degree-(k-2) derivative is identically zero, so it is constant. The vectors P B(y_j) span H because the Bernstein evaluation matrix at k distinct nodes is invertible. Hence the derivative of F is onto V=H tensor H. Fix complementary coordinates to get an invertible (k-1)^2-dimensional derivative. The inverse-function theorem supplies a continuous local right inverse Z(T) for T in some ball about zero, with fixed m_0 and coordinates in a fixed compact interior set.

(c) Choose one integer L so large that K/L lies in a smaller closed ball inside that inverse neighborhood. For each T in K, take L copies of the unit list Z(T/L). Additivity gives F=T with m=L*m_0 fixed. L can be required to be even, so m is even. An odd L_0 product U_(L_0) x U_(L_0) is an odd-cardinality neutral list and can be appended when an odd insertion mass is needed. All counts remain independent of N. This proves the claim; it does not give a useful small bound on m.

## 2. Uniform fixed-list insertion lemma

Suppose a,b->infinity, a/b->1; the core has a bounded-prefix partial row. Fix a bound M and let m<=M. For insertions with macro-coordinates (u_l,v_l) in [0,1]^2, the change of the centered k-pattern count, divided by the original order n^(k-1), is uniformly

    sum_l [sum_i B_(i-1)(u_l) B_(tau(i)-1)(v_l)/s_k
           -1/(k!(k-1)!)] + o(1)
  = sum_i F(Z)_i,tau(i)/s_k + o(1).

Proof for coordinate cuts: configurations containing at least two inserted points are O_(k,M)(n^(k-2)). In a configuration containing exactly one inserted point and k-1 core points, collision-free abscissae and ordinates give independent binomial interval choices. For every fixed integer d>=1, binom(floor(u*a)+O(1),d)=(u*a)^d/d!+O_d(a^(d-1)) uniformly for 0<=u<=1, with interval lengths truncated to their actual nonnegative values at endpoints; the d=0 factor is exactly 1. Applying these uniform absolute estimates to each interval gives absolute error O_k(a^(k-2)b^(k-1)+a^(k-1)b^(k-2))=O_k(n^(k-3/2)). This does not divide by u or 1-u and hence includes endpoints. Configurations with a coordinate collision, or a partial-row point, satisfy the same O_(k,M)(n^(k-3/2)) bound. The leading prefactor is 2^(k-1) a^(k-1)b^(k-1)/n^(k-1)=1+o(1), giving the displayed Bernstein kernel. Finally

    (binom(n+m,k)-binom(n,k))/k! = m*n^(k-1)/(k!(k-1)!) + O_(k,m)(n^(k-2)).

Distinct inserted points are produced by perturbing their geometric coordinates by at most epsilon_N->0, avoiding the finite sets of existing X/Y coordinates and previously chosen inserted coordinates. This is always possible in each small open rectangle. It changes the kernel uniformly by o(1), and all selected points then have distinct X and Y ranks. No uniform separation of the unperturbed macro-points is necessary because configurations containing two insertions were already discarded. The new total order n+m and n have asymptotically identical (k-1)-st powers.

Extension to arbitrary slots (needed for the lower-bound class): for insertion ranks r_X,r_Y among the n old points, set u=r_X/n and v=r_Y/n. A coordinate cut at x=u*a has 2b*floor(u*a)+O(b+|R|) old points to its left; thus its rank differs from r_X by O(a+b), since |R|<=b and n=2ab+2|R|. The corresponding y cut has the same O(a+b) error, using column masses 2a or 2a+2. Moving an insertion between its prescribed slot and these cut slots crosses only d=O(sqrt(n)) old elements in each order. Each crossing affects at most binom(n+m-2,k-2)=O_(k,M)(n^(k-2)) k-subsets (each must contain the insertion and the crossed point), so the total change is O_(k,M)(n^(k-3/2)). Crossings with the at most M other insertions cost only O_(k,M)(n^(k-2)). The cut estimate therefore applies uniformly to arbitrary slots as well. This supplies the general-k slot lemma rather than citing the manuscript's k=4 movement bound verbatim.

## 3. Every-size realization, including the row term

For the usual near-square completion of an even order n=2E, take a=floor(sqrt(E)), b=floor(E/a), r=E-ab, and the ceiling selector R={ceil(jb/r):1<=j<=r} when r>0. Its prefix discrepancy is at most one. In current sharp_four.tex, Proposition boundary-leading is already proved for every fixed k, and gives

    centered_profile/n^(k-1)=g_k/A_k + R_N(tau) + o(1),
    R_N(tau)= 2 q_(k,tau(k))(b,R)/(k-1)!.

Here q_(k,t) is the displayed weighted row error. The bounded-prefix Abel estimate bounds all q_(k,t) by a constant depending only on k, uniformly in n. Also sum_t q_(k,t)=0: sum_t binom(y-1,t-1)binom(b-y,k-t)=binom(b-1,k-1) and k binom(b,k)/b=binom(b-1,k-1). Let E_N be the matrix with last row 2 q_(k,t)/(k-1)! and other rows zero. Then sum E_N=0 and its assignment sum is R_N(tau).

Let D attain q_k and set

    T_N= -s_k * P(D/A_k + E_N)P.

All such T_N lie in a fixed compact ball K, known before selecting the reserved insertion count. Choose an even count m and a realization map for this ball using Section 1, and a fixed odd neutral list of mass h. Reserve m points if N is even, or m+h points if N is odd. Compute the even core-completion order n=N-(m or m+h), its row E_N, and realize T_N by m points; append the h neutral points in the odd case. There is no circularity: the same compact bound on E_N holds for every admissible n, independent of the reserved count. For the finitely many sizes too small to accommodate this construction, choose any permutation.

By Section 2 the insertion correction is -sum_i D_i,tau(i)/A_k -R_N(tau)+o(1). The row term cancels even if it has no limit. The residual vector is therefore (g_k-assignment(D))/A_k+o(1), uniformly over the finite set S_k, and its l-infinity norm converges to q_k/A_k.

## 4. The class lower bound

For any near-square bounded-prefix/bounded-insertion family, Section 2 and the existing boundary proposition express its leading vector as g_k/A_k plus a possibly N-dependent assignment-sum vector from a total-sum-zero matrix, plus o(1). The uniform boundedness of the number of points and row prefix discrepancy controls this error even if insertion positions have no limits. The definition of q_k gives a lower bound q_k/A_k at every N up to o(1). Taking liminf proves the scoped converse. For k=4,...,8 it can equivalently be certified by the archived signed duals, whose position/value marginals are constant.

## Explicit exclusions and review targets

Parent repair after independent review: the earlier candidate hash `12c71e0e573e66a6dd4cf15073319873d13f7761174d0a37e4216bcb1744406c` received the assessment in `2026-09-08-generalized-insertion-review.md`. The explicit class definition and general-k uniform absolute/slot bounds above address that review's requested repair. The revised note has not been presented as a fresh complete-paper review gate.

- The family depends on k and is not the paper's unchanged universal Pi_N.
- It does not prove square aspect optimal after correction, or global optimality over permutations.
- It gives asymptotic existence, not a small, practical, rational-coordinate construction or a finite-N inequality with q_k/A_k.
- Review the compact-target/right-inverse quantifiers, parity bookkeeping, uniform insertion error and use of the general boundary proposition. Any defect must be resolved before manuscript integration.
- Active sources remain main.tex `43bb2ca400c07cf09a04288091903eaf8ae27901170ea9c72d7c2f5791706111`, sharp_four.tex `b26abdd91cc9b1397de5755d6a2321771d36ea92dbb35831bdc88862b02a2892`, PDF `25a3f53638774edd6aa4f1df7362162bb567ade4a7b575f3f6d237606f90e197`.
