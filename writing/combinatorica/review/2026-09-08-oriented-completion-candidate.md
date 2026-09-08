# Candidate: an oriented 12/17-point completion with constant 1/192

Status: research candidate, not integrated into the active manuscript. The first mean-only orientation model and its 5/1152 number were falsified; they must not be used. This note uses the corrected bond term. An independent all-size proof check and a publication-scope decision are still required.

## 1. Geometry and exact four-point leading vector

For a fixed periodic row-sign sequence sigma_x in {-1,+1}, with period P and mean eta, use the keys

    K_X(x,y,c) = (x,-c*y,c),
    K_Y(x,y,c) = (y,sigma_x*c*x,c)

on F x {-1,+1}, with positive integer grid coordinates. They are injective: distinct absolute x or y values cannot collide in the secondary keys, and opposite colors at one cell have opposite secondary coordinates. Inserted points have color zero and use secondary coordinate zero.

Retain the manuscript's local statistics T_x,T_y,S=sum_i H_i V_i. Define the additional bond statistic

    U(tau) = #{i<4 : |tau(i+1)-tau(i)|=1}.

For a/b -> theta>0, the corrected centered four-pattern core vector, normalized by (2ab)^3, is h(theta,eta)/96, where

    h = (T_x-4/3)/theta + theta*(T_y-4/3)
        + 1 - (4*eta/3)*S - (2*(1-eta)/3)*U.

This is a k=4 statement here, not a claimed universal all-k extension.

### Complete finite color-word certificate

The exact color-word enumerator is `structural-evidence-2026-09-08/orientation/color_words.py`. It enumerates every one of the 24 patterns, every defect-two composition pair, every row-sign assignment, and every color assignment. `polynomial_check.py` averages the signs symbolically as products (1+eta*s)/2, then checks all 360 coefficients: three aspect Laurent powers (-1,0,1), five possible eta powers (0,...,4), and 24 patterns. All coefficients agree with the displayed formula, including vanishing higher eta powers. This is an exhaustive finite identity for the four-point leading coefficients, not a sampled extrapolation.

The missing term in the rejected model is explained by two equality edges sharing both endpoints. Such a pair corresponds exactly to a bond of tau. In one cell K_X fixes the color order; reversing the row sign reverses whether those two points form an increasing or decreasing pair. The resulting mixed count has the additional -(1-eta)U/2 term before centering. The same-axis types are orientation-independent. The centering identities are E[T_x]=E[T_y]=4/3, E[S]=3/4, and E[U]=3/2.

### From periodic signs to the leading coefficient at every size

For any prescribed residue word of length p in the chosen distinct row coordinates, its number of occurrences in [a] is

    a^p/(P^p*p!) + O_{P,p}(a^(p-1)).

To see this, choose distinct period blocks for a lower bound and weakly increasing period blocks for an upper bound. The two counts are bounded by binom(floor(a/P),p) and binom(ceil(a/P)+p-1,p), with the same leading coefficient. Thus the leading residue distribution factors, giving exactly the sign average used by the finite certificate. The remainder is one row degree lower. The nonnegative exact coordinate/color decomposition then gives the displayed h/96 with o(1) error for fixed k=4 and fixed positive aspect. No restriction to grid sides divisible by P is needed.

## 2. Boundary and bounded-insertion interfaces

For F=([a]x[b]) union ({a+1}xR), with uniformly bounded prefix discrepancy for R, the current boundary proof carries over at k=4. The color counts for defect zero and one are independent of row signs. The clean one-partial-point term is still q_(4,t)/3, with t=tau(4). Density replacement in the other leading partial-row terms makes them pattern-independent; the remainder is one degree lower. Sign-dependent higher-defect terms can be bounded in absolute value by the same finite color count, so they are lower order. The independent orientation report checked all defect-zero and defect-one color words as well as the changed defect-two core terms.

For a fixed number of inserted points, the leading single-insertion configurations have distinct old x and y coordinates. The row signs are therefore not consulted by the Y tie-break on those configurations. The Bernstein kernel remains

    K_tau(u,v) = sum_i B_(i-1)(u)*B_(tau(i)-1)(v)/36 - 1/144.

Old coordinate collisions, partial-row use in that single-insertion layer, and configurations with two insertions have the same lower-order cardinality bounds as in the current uniform insertion lemma. This gives, for the oriented completion,

    centered profile / N^3 = h(theta,eta)/96
        + q_(4,tau(4))/3 + sum_j K_tau(u_j,v_j) + o(1).

All row and insertion corrections are centered assignment sums. In particular their representing matrix has total sum zero.

## 3. Exact LP certificate and larger-class lower bound

The corrected LP certificate is `orientation/bond-certificate.json`, not the rejected `conditional-certificate.json` in scratch. At theta=1 and eta=1/4 it supplies a doubly centered rational matrix D_primal with

    max_tau |h(1,1/4)-sum_i D_primal[i,tau(i)]| = 1/2.

It also supplies the following signed dual, divided by 16:

    -2[1243] + 2[1342] + 2[1423] + 2[2134] - [2143]
    + [2413] + [3142] + 2[3241] - [3412] + 2[4213].

Its l1 norm is one; every position-value incidence is 1/8. It therefore annihilates assignment sums of total-sum-zero matrices (not arbitrary uncentered matrices). The exact weighted statistics are

    W(1)=1/2, W(T_x)=W(T_y)=3/4, W(S)=1/8, W(U)=1/4.

Hence for every theta>0 and eta,

    W(h(theta,eta)) = 1/3 + (theta+1/theta)/12 >= 1/2.

The dual is already invariant under pattern inversion. It proves a lower bound 1/192 for normalized four-discrepancy throughout the fixed-period row-oriented, fixed-aspect, bounded-prefix-row, bounded-insertion class. Equality can only have theta=1. This is not a lower bound for arbitrary permutations or arbitrary changing geometries.

## 4. Explicit twelve-point moment rule

Let A_(s,i)=B_s(i/3), with s,i=0,...,3. Define the integer matrices

    D_int = [[51,5,-8,-48], [18,-36,-63,81],
             [-63,-9,72,0], [-6,40,-1,-33]],
    C = [[9,-1,-4,-4], [-1,-3,-2,6],
         [-4,-2,3,3], [-4,6,3,-5]],
    D = D_int/192.

They satisfy AD=C/32. For each row i, put beta_is=3/4+D_is/2 and define the three power sums and cubic exactly as in the current manuscript's Newton construction:

    mu1=(beta1+2*beta2+3*beta3)/3,
    mu2=beta2/3+beta3, mu3=beta3,
    f(z)=z^3-mu1*z^2+(mu1^2-mu2)*z/2
           -(mu1^3-3*mu1*mu2+2*mu3)/6.

For each i, use its three roots v, each ONCE, at abscissa u=i/3. Thus there are twelve points, not twenty-four. The integer polynomial coefficients and root checks are in `orientation/bond-moment-rule.json`; `moment_rule.py` exactly checked three distinct roots in (0,1) for all four polynomials. A convenient common set of disjoint root intervals is (1/10,1/5), (2/5,7/10), (3/4,19/20); endpoint sign verification should be part of integration validation.

The uncentered moment matrix is Q=A(3/4 J+D/2). Therefore its centered projection is C/64 = -(3/8)D_primal. The insertion contribution is sum_i C_(i,tau(i))/2304, giving exactly the LP residual divided by 96.

Append the unchanged five-point neutral rule H=({0}xG2) union ({1}xG3) at odd sizes. Its leading insertion correction is zero independently of the old row signs. The resulting insertion masses are 12 and 17.

## 5. An explicit all-size family

Choose the period-eight mechanical row orientation

    sigma_x = 2*(floor(5*x/8)-floor(5*(x-1)/8))-1,

whose period is (-,+,-,+,+,-,+,+) and mean is eta=1/4.
For N even reserve m=12 points; for N odd reserve m=17. Use the current square dimension-search algorithm at E=(N-m)/2 and the same irrational row-density target lambda=3-sqrt(5), followed by the midpoint selector R_(1/2). The square-only dimension lemma suffices. For the finitely many small or zero-remainder cases, use the existing universal Pi_N.

Use the oriented keys on the old signed row completion, then insert the listed roots/neutral points with the current global-index perturbation rule. Both defining key orders are injective, including the inserted points, and the total point count is exactly N. The dimension search gives a/b ->1 and r/b ->lambda; midpoint quadrature makes the row term tend to zero.

The exact limiting ledger, scaled by 2304, is:

    -12: 1243,1324,2143,3412,4231
     -8: 4321
     -4: 2341,3421,4123,4312
      0: 1234,1432,2314,2431,3124,3214,4132
     12: 1342,1423,2134,2413,3142,3241,4213

All 24 patterns occur. The maximum absolute coefficient is 12/2304=1/192. Subject to the all-size proof audit, this gives an explicit family with normalized four-discrepancy tending to 1/192, and hence limsup delta_4(N)/N^3 <=1/192. It improves the current 1/144 upper bound by 25% asymptotically, while using fewer inserted points. No practical finite-N inequality with that coefficient is asserted.

## Integration boundary

The existing RC4 manuscript remains unchanged and verified. This new result changes the construction class and the explicit four-point family, not merely a constant in the old theorem. If adopted, the paper must distinguish the standard-orientation 1/144/four-pattern barrier from the larger oriented class and its ten-pattern centered dual. The general fixed-k standard-orientation theorem remains valid. Fitting both within 30 pages may require moving longer standard-aspect examples to the companion record. No choice or publication action is implied by this candidate note.
