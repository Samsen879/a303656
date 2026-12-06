# Pay the #3511 off-diagonal height term by the actual power growth

This prices only the physical entry-clock term in #3511. It does
not price the signed shifted-correlation or first-moment errors.
The original labels are all (c,d)>=0 with s=3^c+5^d<=2X. Use
both physical endpoints X<n<=2X and retain every label occurrence.

## Bound with exact same-value removal

Let E consist of labels with X<s<=2X and B=|E|, including
multiplicity. A label enters a cell a at the normalized before-entry
position t_s^a=#{n in the cell: n<s}/N_a. The continuous
position is t_s=(s-X)/X for s in E. Both before-entry counts
use strict n<s, so a target at n=s includes the zero residual.
The before-entry and whole-cell progressions differ from their
respective length/Q estimates by at most one. Thus, on a
nonempty cell, |t_s^a-t_s|<=2/N_a.

Group E into three sets. In group 3 the power 3^c lies in
(X,2X], in group 5 the power 5^d lies there, and both powers are
at most X in group 0. The high power P_i is unique when it exists.
The anchors are h_i=(P_i-X)/X for i=3,5 and h_0=0. The two high
groups are disjoint in label space, although they can share a
numerical shift. Define B_i as the group counts and m_{i,s} as
the number of occurrences of s in group i. Put
m_s=sum_i m_{i,s}, C_ij=sum_s m_{i,s}m_{j,s},
D=sum over labels lambda in E of |t_s-h_group(lambda)|.

The entry kernel is K(u,v)=min(u,v)-uv. It is nonnegative and
one-Lipschitz in either argument, by the two slopes 1-v,-v.
Therefore the normalized (1/N, before the common M_X^-2 factor)
distinct-value height contribution at modulus Q is at most

    F_Q * [sum_ij (B_i B_j-C_ij) K(h_i,h_j)
           + 2 sum_lambda (B-m_s)|t_s-h_group(lambda)|
           + (4/Nmin)(B^2-sum_s m_s^2)],

where Nmin is the minimum nonempty physical cell size. In the
whole window take F_Q=(Q max_a N_a/N)*||nu_Q||^2_(unif Q).
Use the exact N=floor(2X)-floor(X). In a fixed target slice and a
refining modulus, one can take
F_Q=(max_a N_a/N)*max_s sum_{a in slice} nu_Q(a-s)^2 with the
actual slice denominator. Cauchy bounds the product of two
kernel columns by this same prefactor. Terms with a fully
present or absent label vanish before applying the bound.
The C_ij refunds include matches between different groups.
One may use the weaker C_ij>=1_{i=j} B_i for a closed upper
estimate without a collision ledger; no match is declared
absent. The linear term is at most 2(B-1)_+ D.

## Closed counts and growth budget

Write L_b(Y)=#{b^j<=Y:j>=0} and G_b(Y)=(b^L_b(Y)-1)/(b-1),
with L=0 for Y<1. For each present high power P_i, with other
base b, add L_b(2X-P_i) to B and G_b(2X-P_i)/X to D.

For the spill group 0 at least one power lies in (X/2,X];
there is at most one such A_i per base. For each present A_i
add k=L_b(X)-L_b(X-A_i) to B, and add
[(A_i-X)k+G_b(X)-G_b(X-A_i)]/X to D. When both A_3 and A_5
exist subtract their single double-counted pair, including its
distance (A_3+A_5-X)/X. These formulas give the exact B and D
without enumerating a full label rectangle.

For a high anchor the distance is the other power divided by X.
For a spill label the distance is (s-X)/X, bounded by the
smaller power divided by X because both powers are at most X.
Each candidate contributes at most b/(b-1) from its geometric
sum. There is at most one high and one spill candidate per
base. Consequently D<=2*(3/2+5/4)=11/2. The linear error is
therefore at most 11(B-1)_+. For Q<=X/2 the exact whole-window
floor error in the bracket is at most 8 Q B(B-1)/X.
If neither base has a power in (X,2X], the anchor term is zero.
In particular with Q<=sqrt(X) the bracket is O(log X), and the
M_X^-2 normalized relative height budget is O(log^-3 X) times
the displayed Gaussian kernel prefactor. Neither estimate is
a bound on the signed shifted covariance.

## Explicit windows and uniform obstruction

For 3^30<=X<5^21/2 neither base has a high power. The only
spill candidate is 3^30, because 5^20<X/2 and 3^29<X/2.
At X=3^30+1/2 and Q=1, all 21 entering labels and the two
literal integer endpoints give a priced unnormalized height
less than 24. The plain B(B-1)/4 ceiling is 105.

On the subinterval 3^30+5^19<=X<5^21/2 the only entering
label is 3^30+5^20. Consequently the distinct-value height
term is exactly zero, for every profile modulus, by #3511.
This includes the left equality, where the shift 3^30+5^19
is already fully present. The control at X=61/4 separately
checks that 28 occurs once in each of the high groups:
27+1 and 3+25 give C_35=C_53=1.

A uniform linear-in-B bound for the unscaled height term is
false. Take Q=1, X=2*3^(k-1) and c=k. Keep all labels
3^k+5^d with 5^d<=X/8. Their exact discrete before-entry
fractions are 1/2+(5^d-1)/X in [1/2,5/8]. For each ordered
distinct pair K>=3/16, and the other contributions are
nonnegative. If J=L_5(X/8), the height is at least
3 J(J-1)/16. Here J grows like log X and B=O(log X), so the
quadratic scale is genuinely needed on this family of real
windows. There is no statement about the sign or size of
the actual shifted-correlation remainder on those windows.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

Optional --source-dir DIR checks the pinned inputs under the
ANCHORS.json replay_filename names. The checker enumerates only
labels attached to at most four candidate powers in each native
control. It computes physical cell counts by floors and never
enumerates the large physical window. No former census or new
#367 finite-onset assertion is required.
