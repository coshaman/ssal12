# Orientation-mean model check (2026-09-08)

## Parent follow-up (after this completed model check)

The old mean-only 5/1152 candidate is rejected. Parent formal coefficient checking now verifies the corrected bond model for all 24 patterns, all three aspect Laurent powers and all five possible mean-polynomial coefficients (360 exact identities). A corrected exact LP has q=1/2 at theta=1, eta=1/4, and a rational moment rule uses 12 even / 17 odd inserted points. See `2026-09-08-oriented-completion-candidate.md` and the `structural-evidence-2026-09-08/orientation/` files. The proposed all-size limit1/192 and its larger-class lower bound are undergoing a separate proof review; this worker report alone does not attest to that composition. The active RC4 paper remains unchanged.

## Disposition

**Falsified.** The proposed
\[
 h_{\theta,\eta}=\theta^{-1}(T_x-\mu)+\theta(T_y-\mu)
   +\eta\left(1-\frac{k}{k-1}S\right),
 \qquad \mu=\frac{2(k-2)}3,
\]
does agree with the standard orientation at `eta=+1`, but it is not the leading
vector of the row-signed key
\[
 K_X=(x,-cy,c),\qquad K_Y=(y,\sigma_xcx,c).
\]
The first exact failure is the mixed defect-two class (one pair on each axis),
not a centering or lower-order error. Therefore the parent-certified
`q_4=5/12` LP remains only a certificate for the proposed conditional model;
it does **not** give an all-size bounded-insertion construction for the actual
row-signed keys.

No manuscript, validation source, or Git file was modified. Only the two
allowed report/task locations were written.

## Exact model and enumeration

The frozen source defines the standard keys at
`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc4/main.tex:241-250`.
Its exact composition/color-word parametrization is at `main.tex:887-905`,
and its five defect-two classes and un-oriented local formula are at
`main.tex:990-1082`. I retained those conventions: `alpha` is the composition
of equal `X` coordinates in final `X` order, `beta` is the composition of equal
`Y` coordinates in final `Y` order, and `tau` is the induced pattern.

The disposable exact enumerator is:

- `/home/jihoon/tmp/tasks/ssal-orientation-model-check/check.py`
- `/home/jihoon/tmp/tasks/ssal-orientation-model-check/direct_check.py`

It enumerates all `24` patterns, all composition pairs with
`8-len(alpha)-len(beta)=2`, and all `2^4` color words. It uses integer keys and
`fractions.Fraction`; it does not fit numerical data. Run commands:

```text
python3 -B /home/jihoon/tmp/tasks/ssal-orientation-model-check/check.py
python3 -B /home/jihoon/tmp/tasks/ssal-orientation-model-check/direct_check.py
```

For a fixed square `a=b=m`, let
\[
 C_\tau(\eta)=\sum_{\substack{\alpha,\beta\vDash4\\
                         8-\ell(\alpha)-\ell(\beta)=2}}
 \frac{\overline w_\tau^\eta(\alpha,\beta)}
      {\ell(\alpha)!\ell(\beta)!},
\]
where `overline w` is the exact leading row-sign average. `C_tau` is the
coefficient of `m^6` in the defect-two profile. Since `N=2m^2`, the centered
normalized coefficient is
\[
 \frac{C_\tau(\eta)-\frac1{24}\sum_\rho C_\rho(\eta)}8.
\]
The script gives the exact common pattern average
\[
 \frac1{24}\sum_\rho C_\rho(\eta)=\frac{47}{36}
\]
for every tested `eta`.

### All five defect-two types

The exact `k=4` enumeration gives this orientation audit:

| defect-two type | composition lengths | row-sign dependence |
|---|---:|---|
| two disjoint `X`-pairs; one `X`-triple | `(2,4)` | none |
| one pair on each axis | `(3,3)` | **changed** |
| two disjoint `Y`-pairs; one `Y`-triple | `(4,2)` | none |

Thus `T_x`, `T_y`, `Q_4`, and the pure same-axis terms survive. The mixed
term represented by `M(tau)=(k-1)^2-S` does not survive the row-sign
replacement in the proposed form.

### First exact counterexample

Take `tau=1234` and the mixed composition pair
\[
 \alpha=\beta=(2,1,1).
\]
The first two selected positions are the two colors in one repeated cell.
If the row sign of that cell is `s`, the exact compatible-color count is
\[
 w_{1234}((2,1,1),(2,1,1);s=+1)=0,
 \qquad
 w_{1234}((2,1,1),(2,1,1);s=-1)=4.
\]
Reason: `K_X` forces the `+` point before the `-` point in the repeated cell.
For `s=+1`, `K_Y` reverses that pair; for `s=-1`, it agrees. The remaining
two singleton colors are free, giving `4` in the agreeing case.

For `tau=1234`, the three diagonal mixed pairs
\[
(2,1,1)^2,\quad (1,2,1)^2,\quad (1,1,2)^2
\]
have this same `(0,4)` count. The other six of the nine `(3,3)` composition
pairs have count `4` for either row sign. If `E[s]=eta`, their exact mixed
leading contribution is therefore
\[
 M^{\rm row}_{1234}(\eta)
 =\frac{3\cdot 2(1-\eta)+6\cdot4}{3!3!}
 =\frac56-\frac\eta6.
\]
The two pure-axis contributions are `1/4` each, so
\[
 C_{1234}(\eta)=\frac14+\left(\frac56-\frac\eta6\right)+\frac14
               =\frac43-\frac\eta6.
\]
In particular,
\[
 C_{1234}(-1)=\frac32,
 \qquad
 C_{1234}(7/16)=\frac{121}{96}.
\]

The proposed local formula has, for this pattern,
\[
 (T_x,T_y,S)=(2,2,3),\qquad \mu=\frac43,
\]
so
\[
 h_{1234}(\eta)=\frac43-3\eta.
\]
At `eta=-1`, the exact row-signed coefficient is
\[
 \frac{C_{1234}(-1)-47/36}{8}=\frac7{288},
\]
whereas the proposed model gives
\[
 \frac{h_{1234}(-1)}{96}=\frac{13}{288}.
\]
The exact gap is `-1/48`. At `eta=7/16`, the exact value is
`-13/2304`, while the proposed value is `1/4608`, with exact gap `-3/512`.
At `eta=+1`, both values are `-5/288`, as required by recovery of the
standard key.

Across all `24` patterns, the script reports:

- `eta=+1`: maximum exact raw-coefficient difference `0`;
- `eta=-1`: all `24` patterns fail, maximum raw difference `1/6` (normalized
  maximum `1/48`);
- `eta=7/16`: all `24` patterns fail, maximum raw difference `3/64`
  (normalized maximum `3/512`).

The same command then checks the corrected formula after multiplying the
centered square coefficient by `12` (the conversion from the `m^6` coefficient
to the `h` normalization):

```text
CORRECTED_K4 1 max_h_difference 0 bad_count 0
CORRECTED_K4 -1 max_h_difference 0 bad_count 0
CORRECTED_K4 0 max_h_difference 0 bad_count 0
CORRECTED_K4 7/16 max_h_difference 0 bad_count 0
```

The missing term is the same-cell bond statistic
\[
 U(\tau)=\#\{1\le i<k:\ |\tau(i+1)-\tau(i)|=1\}.
\]
A mixed edge pair whose two equality edges have the same two endpoints is
exactly one of these `U(tau)` bonds. For such a pair, with row sign `s`, the
normalized compatible-word count is
\[
 {\bf1}_{\{\tau(i)>\tau(i+1),\ s=+1\}}
 +{\bf1}_{\{\tau(i)<\tau(i+1),\ s=-1\}},
\]
whereas the standard proof at `s=+1` uses only the first indicator. The
noncoincident mixed pairs give the old `S` covariance term; the same-cell
pairs require this separate correction.

For `k=4`, the exact enumeration agrees for every one of the `24` patterns
with the corrected local vector
\[
 \boxed{
 h^{\rm corr}_{\theta,\eta}(\tau)=
 \theta^{-1}(T_x-\mu)+\theta(T_y-\mu)+1
 -\frac{k\eta}{k-1}S
 -\frac{k(1-\eta)}{2(k-1)}U(\tau)
 }
\]
for `eta=1,-1,0,7/16`; the maximum exact difference is `0` in each case.
The same exact check at rectangular aspects `theta=1/2` and `theta=2` gives
zero difference for `eta=1,-1,7/16` in every case. This supports the displayed
`theta` dependence for the checked `k=4` local model, while remaining distinct
from an all-`k` proof.
Equivalently,
\[
 h^{\rm corr}_{\theta,\eta}
 =h_{\theta,\eta}
 -\frac{k(1-\eta)}{2(k-1)}
   \left(U-\frac{2(k-1)}k\right).
\]
This is a verified `k=4` correction, not a universal all-`k` theorem. A
sign-labeled composition count remains the safe definition outside this
checked case.

## Direct finite-grid cross-check

`direct_check.py` constructs the actual total orders and enumerates every
`4`-subset for `m=2,3,4,5`. The following are exact values for pattern `1234`;
the last column is
`(#1234 - binom(N,4)/24)/N^3`.

| row signs | `m` | `#1234` | centered error | normalized error |
|---|---:|---:|---:|---:|
| all `+` | 2 | 0 | `-35/12` | `-35/6144` |
| all `+` | 3 | 60 | `-135/2` | `-5/432` |
| all `+` | 4 | 1040 | `-1375/3` | `-1375/98304` |
| all `+` | 5 | 7700 | `-11375/6` | `-91/6000` |
| all `-` | 2 | 3 | `1/12` | `1/6144` |
| all `-` | 3 | 153 | `51/2` | `17/3888` |
| all `-` | 4 | 1756 | `773/3` | `773/98304` |
| all `-` | 5 | 10900 | `7825/6` | `313/30000` |

These finite values include lower-degree terms. They cross-check the key
orientation and the sign of the exact local discrepancy; the rational local
enumeration above, rather than a floating extrapolation, supplies the leading
coefficient.

## Required audits

### Core centering

The uniform target remains `binom(N,4)/24`, and the exact pattern average
`47/36` is independent of the row-sign mean in this `k=4` defect-two check.
Thus the failure is not a bad choice of profile centering or of `mu`. The
centered orientation vector itself is wrong.

### Periodic signs versus their mean

For `k=4`, every sign-sensitive defect-two word count found above depends on
only one selected row sign. Consequently a fixed period-32 sequence with
`23` plus signs and `9` minus signs has the same leading average as the exact
mean `eta=7/16`: residue-count errors are one degree lower. This validates
mean replacement for the *actual* `k=4` local enumeration, but it produces
the mixed coefficient above, not `eta(1-4S/3)`. No all-`k` mean-only theorem
was established; if higher-degree products of row signs occur, first-moment
control alone would not suffice.

### Same-axis terms

The two `X`-side and two `Y`-side defect-two classes are exactly unchanged for
all `24` patterns under `s=+1` versus `s=-1`. The proposed `T_x,T_y` terms
therefore pass this part of the audit.

### Row completion and parity

The current boundary proof is in
`/home/jihoon/paper_ssal/ssal12/writing/combinatorica/2026-09-08-generalized-rc4/sharp_four.tex:90-170`.
It identifies the clean `(k,k)` partial-row term as the surviving leading row
term (`lines 147-169`) and sends the defect-one partial-row rows to `o(1)`
(`lines 150-155`). Exact `k=4` word enumeration for all defect-zero and
defect-one composition pairs shows no dependence on the row sign, so the
clean `q_4` term, row-prefix/parity bookkeeping, and point count are not the
first failure. This does not authorize the proposed core vector.

### First-insertion kernel

The fixed-`k` insertion lemma is at
`sharp_four.tex:366-465`. Its leading one-insertion term (`lines 407-431`)
uses configurations with distinct old `x` and `y` coordinates. On those
configurations `sigma_x` is never consulted in the `Y` tie-break, so the
Bernstein insertion kernel is unchanged. Configurations involving old
coordinate collisions or multiple inserted points are lower order as in
`lines 433-465`; row signs can change those lower-order counts but not the
leading fixed-`M` kernel. This interface therefore survives conditionally,
while the old core input to it does not.

## LP/construction decision

The parent supplied the exact certificate
`/home/jihoon/tmp/tasks/ssal-orientation-screen/conditional-certificate.json`
for the conditional model: `eta=7/16`, `q=5/12`, with exact centered
assignment and signed-dual checks. That certificate is valid for the stated
vectors `h_0` and `h_1=1-4S/3`. The local counterexample above proves those
vectors are not the leading vector of the actual row-signed permutation.
Therefore the certificate cannot be composed with the current row completion
and insertion lemma to prove a real all-size bounded-insertion construction.
A corrected `k=4` LP would need to use `h^{corr}` (or the underlying
sign-labeled composition counts); its optimum and any all-size realization
were not solved here. No corrected constant or improved construction is
claimed.

**Uncertainty boundary:** the disposition is decisive for the proposed
orientation-mean model and for using its `q_4=5/12` certificate. The displayed
`U` correction is exact for the checked `k=4` defect-two model, not a proof for
all `k`. It does not rule out a different row-sign statistic, a new corrected
LP, or a future all-size construction. No publication claim or current-paper
change is made.
