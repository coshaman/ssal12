# Proof and adversarial audit

Status: `ALL_K_NEAR_BALANCED_PERMUTATION_PROFILES_PROVED`

## Construction

For `Q_m=[m] x [m] x {+1,-1}`, use

`(x,y,c) <_X (x',y',c')` iff `x<x'`, or `x=x'` and `-cy<-c'y'`;

`(x,y,c) <_Y (x',y',c')` iff `y<y'`, or `y=y'` and `cx<c'x'`.

The keys are injective on each tied coordinate, hence define total orders.
For rotations by `c epsilon`, the coordinates are
`(x cos(epsilon)-c y sin(epsilon), y cos(epsilon)+c x sin(epsilon))`.
If `cos(epsilon)-2m sin(epsilon)>0`, a unit separation in an original
coordinate dominates every cross-colour perturbation. On a tie, the two
displayed key rules are exactly the coordinate comparisons. The audit also
checks distinct rotated points directly.

## Defect zero

Fix `k` distinct x-values and `k` distinct y-values. A point set is a
bijection between these value sets, so there are `k!` underlying sets. Each
has `2^k` independent colour choices, and neither order has a tie. Thus
each pattern receives exactly `2^k` contributions per pair of coordinate
sets.

## Defect one

If exactly one x-value is repeated, all y-values are distinct. The two
points at the repeated x occupy adjacent positions in X-order. For the
four colour pairs, the comparisons of `-cy` give two resolutions in each
direction. The remaining colours are free, so each resolution has
`2^(k-1)` colourings. Modulo exchanging the two repeated-x assignments, the
`k!/2` underlying assignments pair all patterns by the same adjacent
transposition; consequently every pattern has the same count.

The y-collision case is symmetric. The tie key `cx` gives two resolutions
in each direction, and the `k!/2` assignments pair all patterns by the
adjacent value transposition created by the repeated y-position.

Configurations with one x- and one y-collision, triple collisions, or two
disjoint collisions have defect at least two and are not used in the exact
cancellation argument.

## Bad count and discrepancy

For an ordered tuple, equality partitions `P_x,P_y` satisfy
`d=2k-|P_x|-|P_y|`. If `d>=2`, the total number of blocks is at most
`2k-2`. There are at most `Bell(k)^2` partition pairs, at most
`m^(|P_x|+|P_y|)` coordinate assignments per pair, and `2^k` colourings.
Dividing the ordered-tuple bound by `k!` gives

`R_k(m) <= 2^k Bell(k)^2 m^(2k-2)/k!`.

The defect-0 and defect-1 layers are pattern-uniform, so subtracting the
uniform total leaves at most `R_k(m)` discrepancy for every pattern. Since
`N=2m^2`, this is `O_k(N^(k-1))`.

## Adversarial checklist

The verifier checks cross-colour distinct coordinates, both copies of one
cell, equal/opposite colours in a defect-one pair, adjacent-position and
adjacent-value pairings, mixed collisions, higher multiplicities, small
`m<k`, total-order uniqueness, geometric distinctness, and divisibility of
the good-layer total through exact per-pattern equality. Mutation tests
remove one colour, make the x tie one-sided, use a one-sided copy, and make
the y tie one-sided; each produces a nonuniform defect-1 profile when that
layer is nonempty.
