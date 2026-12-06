# R7-02 coupling the three required signed losses

This proof uses the frozen D=13 receiver 1694572635 and the
11305 residue phase from the signed-loss certificate. It concerns
saturation of the two known rational elliptic lines and their
known Jacobian plane. It does not claim an ambient rank,
a native integer-axis witness, or an exhaustive factor result.
The prior prime cutoff is unchanged.

## Three local fields and one exact integer

Write a=52S, b_2=beta, b_4=alpha+beta and work on the chosen
E_i:y²=x(x-a)(x+b_i). Write W=|L| for E2 and W=M for E4.
The actual signed roots T,V,W satisfy V²-T²=a and T²+W²=b_i.
Use the three pairwise coprime good factors W_g,T_g,V_g
from the predecessor. Let m=ell^j be a hypothetical odd
division with ell>=37 and m=±1 mod 11305. The 11305 theorem
requires a loss in all three factors. In the regime
ell>floor sqrt(max(W_g,T_g,V_g)), each can lose exactly one
simple prime and all three are different from ell. Denote them
p_W,p_T,p_V. In particular each p_k<ell².

For a specified prime triple, let d_k be the retained quotient
of the corresponding packet by p_k, and D=d_W d_T d_V.
The common nonzero integer difference of the three squared
roots can be written

    Delta = r_T²-T² = r_V²-V² = W²-r_W² = C D² h,
    C = 2^7*17²*3^6249*19³ = 114*(8*17*3^3124*19)².

Every factor of C is coprime to the three good factors on these
actual coefficients. The wrapped integer is in the exact interval

    ceil((1-T²)/(C D²)) <= h <= floor((W²-1)/(C D²)),
    h != 0.

The statement does not assume the division point is in the
original stock bridge. For a point inside the original signed
bridge, use its tighter bounds
L_*²-L0² <= Delta <= L_*²-L1² and retain both original t cuts.

## Exact reduction sets at the lost places

The nonidentity two-torsion labels are tau_T=(0,0), tau_V=(a,0)
and tau_W=(-b_i,0). At p_k the anchor reduces to tau_k.
Hasse gives #E_i(F_p)<2p for p>=7. For p=3,5 the same
inequality follows from Hasse and divisibility by 4. Thus the
order is below 4ell² and divisible by 4, which rules out ell²
as a divisor. If ell divides the order, the ell-subgroup is
cyclic of order ell. The solutions to [m]R=tau_k in that finite group are
exactly tau_k+Q for Q in E_i(F_p)[ell]. A lost place has Q!=0:
if the reduction were the same two-torsion point, the formal
p-unit multiplication would preserve its selected ordinate
valuation, contrary to the loss.

Let e_k=x(tau_k) and let d(e_k) be the product of its two
differences from the other branch roots. The exact allowed
local residues of h are

    h = -d(e_k) / ((x(Q)-e_k) C D²) mod p_k,
    0 != Q in E_i(F_{p_k})[ell].

This is the two-torsion translation formula
x(tau_k+Q)=e_k+d(e_k)/(x(Q)-e_k) with Delta=e_k-x(tau_k+Q).
All denominators here are units. There are exactly (ell-1)/2
residues at each place when the reduction order is eligible,
since Q and -Q share the same x and the displayed map is
injective on x. A proposed h can be tested by constructing
x=e_k-C D² h, extracting a finite-field ordinate, translating
by tau_k and testing nonidentity ell-torsion. This avoids
listing the whole local set when testing one h.

The finite fields themselves impose no compatibility across
distinct places once their individual nonemptiness conditions
hold. For any stipulated triple of local residue choices, each
finite point lifts to an exact local solution of [m]R=P_i
by the p-unit differential of [m] at good p. The lift preserves
the nonzero reductions. The three values therefore coexist in
the product of local rings, or in simultaneous congruences of
every finite precision. This is a local statement. It gives
no common rational point and supplies no guarantee of a common
integer h in the signed height interval.

There is an exact integer coupling on the actual inputs.
For any choices at T,V the pair fixes h modulo p_T p_V, and

    C D² p_T p_V
      = C T_g V_g d_W² d_T d_V >= C T_g V_g > b_i-1.

In fact floor(C T_g V_g/(b_i-1)) is 162 on E2 and 46 on E4.
Thus an ordered pair of local residues determines at most one
h in the full signed height interval. The W residue has to
accept that same integer. Equivalently, for pair residue r
in [0,p_T p_V), take
h_min + ((r-h_min) mod (p_T p_V)) and reject if it exceeds h_max
or is zero. No alternative translate can repair the W test.
This gives a necessary and sufficient finite-residue/height
join for specified local sets and a specified prime triple.
If the join passes, the global square conditions and the
global multiplication identity still have to be proved.

## Reciprocal conditions on actual cofactors

Each nonzero Q in the ell-subgroup is a double. Its three
nonzero root differences are therefore squares. At p_T,
-d(e_T)=a b_i is a square since a=V², b_i=W² modulo p_T.
At p_V, -d(e_V)=-a(a+b_i) is a square by a=-T²,
a+b_i=W². At p_W, d(e_W)=b_i(a+b_i) is a square because
b_i=T² and a+b_i=V². As C has square class 114, the same h
must satisfy the three Legendre equations

    (-114 h | p_W) = (114 h | p_T) = (114 h | p_V) = 1.

These are exact reciprocal tests on the native factors.
For any prospective cofactor d|A in one packet, set p=A/d.
If a numerator n meets p, reject. Otherwise set u to the
full primary part of A supported on primes of n. It is
gcd(A,n^bit_length(A)), computed with modular powering.
Then u divides d and
(n|p)=Jacobi(n,A/u)*Jacobi(n,d/u). No factorization is needed
to supply the left and right symbols once the cofactor is given.

Here are two complete native subfamilies ruled out by this.
In the large-ell regime the previously certified factors
244843 in L_g and 101*131*139 in T_g cannot be lost
(Hasse at those places). Thus write d_W=244843*d'_W on E2,
and d_W=d'_W on E4, and d_T=1839109*d'_T on both.

- If Delta is a positive square, both T,V sign tests pass.
  The W sign test requires p_W=1 mod 4. But the exact
  original quotient L_g/244843 is 3 mod 4 and M_g is 3 mod 4.
  Thus d'_W must be 3 mod 4. In particular the entire
  d'_W=1 mod 4 subfamily is excluded on either curve.
- If Delta is a negative square, the W sign passes and T,V
  require p_T=p_V=1 mod 4. The actual quotient T_g/1839109
  is 3 mod 4 and V_g is 1 mod 4. Thus d'_T must be 3 mod 4
  and d_V must be 1 mod 4. In particular the entire
  d'_T=1 mod 4 subfamily is excluded.

In the normalized integer variable these signed square
classes are h=+114 s² and h=-114 s². These conditions still
leave arbitrary square classes of h and other cofactor
residues open.

## An independent Hasse-address restriction via the labeled roots

Let s=(-1|p) at a loss place and let q be the character of the
one coefficient not already forced by the labeled root:
a+b_i at T, b_i at V, and a at W.
A nonzero two-torsion point is a double exactly when its two
differences from the other branch roots are squares. Therefore:

- At T and V, 8 does not divide #E exactly when s=q=-1.
  Otherwise 8 divides #E.
- At W, 8 always divides #E. If s=1 the W root has a half.
  If s=-1, precisely one of T,V has a half, determined by q.
- At any of these places s=q=1 gives full rational four-torsion
  and therefore 16 divides #E.

Thus in the large-ell range the only candidate multiple of
4ell in the Hasse interval must have its quotient even at W,
must have the stated parity at T,V, and must be 0 mod 4 when
s=q=1. This constraint is additional to Jacobi compatibility
of the common h. Both s and q can be calculated as Jacobi
quotients from the entire native factor and its prescribed
cofactor. The whole-factor pairs (s,q), in order W,T,V, are
(1,1),(-1,-1),(1,1) for E2 and (-1,1),(-1,1),(1,1) for E4.
They are input values for quotient calculations, rather than
claims about the unknown lost primes themselves.

The fixed-field control at the already exposed W place 244843
on E2 has only the V root halvable, although the W root is the
anchor reduction. The point (168677,179406) doubles to V there.
At the fixed T place 131 there are no halvable roots on E2 and
the V root is halvable on E4. At the fixed raw V place 19 no
root is halvable on either curve. These are checks of the new
2-primary conditions, not new prime-saturation exclusions.

## Native signed boundary controls

The pinned f34 and f36 stock controls preserve k=N/e, both
original physical cuts, the signed T,V roots, and their common
integer Delta. At the complete native W,T,V factors their
Jacobi character triples are

| Actual control | E2 | E4 |
|---|---|---|
| f34, k=23229617 | (+,+,+) | (-,+,+) |
| f36, e=5410369 | (-,+,+) | (-,+,+) |

Thus the T,V tests can agree for the very same original Delta
and the W test can still differ. Passing all three Jacobi tests
also fails to enforce a global square, as the f34 E2 row shows.
These exact stock controls fail other original squares and the
phase factor C. They are not odd-division or integer witnesses.

Integer CRT boundary controls use the actual signed bridge
interval and the quotient products after the fixed named locks.
They check the top endpoint, reject its immediate successor, and
reject a changed third residue when the pair is unchanged.
Those moduli are whole quotient products, with no primality or
ell-torsion assertion. The true unknown large prime triple is
not supplied by this replay.

## Replay

Run from the package with the pinned R7-02 siblings in its parent.

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py .. | cmp receipt.json -

No new prime scan, residue census, numerical cutoff change,
R8-02 argument, or GitHub write is included.

The first four pinned sibling input directories are listed with immutable
links in [#3429 replay instructions](https://github.com/Samsen879/a303656/blob/df1215b1c801ea99c90993869759e8dfc6e9c8c8/analysis/d13-phase-11305-signed-loss/README.md).
Place [the #3429 receipt](https://github.com/Samsen879/a303656/blob/df1215b1c801ea99c90993869759e8dfc6e9c8c8/analysis/d13-phase-11305-signed-loss/receipt.json)
in a sibling directory named `a303656-r7-02-phase-11305-signed-loss`.
