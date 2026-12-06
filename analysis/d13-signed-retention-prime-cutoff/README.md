# R7-02 signed factors retained under hypothetical odd division

The receiver is 1694572635 and the frozen source main is
21ca85cc4eb2058ea165ceedabeb60425532a54d. The three local predecessor
proofs and receipts are byte-pinned in replay.py. This increment gives
a cutoff on the *prime divisors* of the two odd saturation indices
q2,q4 on the known rational lines. It also gives a signed omission
condition for every surviving prime. It does not require factoring
the large ordinate factors, counting any new finite group orders,
or walking possible primes.

## The original factors

Let P2=(-T²,LTV) and P4=(-T²,MTV) in the shifted models
E_i:y²=x(x-a)(x+b_i), where a=52S, b2=beta, b4=beta+alpha.
For curve i put W=|L| or M, respectively, so that the exact
positive roots obey T²+W²=b_i and V²-T²=a.

At the actual anchor, gcd(t,13d)=H0=17*3^3124. The coprime positive
integers u=t/H0, v=13d/H0 satisfy

    u-v=116 T_g,          u+v=38 V_g,
    T_g=T/(116 H0),       V_g=V/(38 H0).

In particular 19 V_g-58 T_g has exact 3-adic valuation 16362.
Put L_g=|L|/2 and M_g=M/34. The three factors
(W_g,T_g,V_g), with W_g=L_g or M_g, are pairwise coprime, odd,
and coprime to the corresponding bad support 2a b_i(a+b_i).
All statements are checked on the actual integers.

## Preservation at a prime of good reduction

Suppose an odd prime power ell^j divides q_i. Since the rational
torsion is killed by two, absorb its translate to get a rational
point R with [ell^j]R=P_i. The formal group at all denominator
places shows that R is integral because P_i is integral. Indeed a
negative x-valuation puts R at positive formal depth, and integer
multiplication cannot decrease that depth on an integral model.
Odd multiplication also preserves the actual elliptic Kummer class,
so the three root differences of R have the forms
-r_T²,-r_V²,+r_W², with positive integer r_T,r_V,r_W. They satisfy

    r_V²-r_T²=a,          r_T²+r_W²=b_i.

Take a prime p dividing one of the good factors X_g. Here X is W,
T or V with corresponding hidden root r_X. The anchor reduces
to the non-identity two-torsion point labeled by X. If p!=ell and
ell does not divide #E_i(F_p), the unique reduction preimage of
that root under odd [ell^j] is the same root. Both [2]R and [2]P_i
are formal, and multiplication by the p-unit ell preserves their
depth. The exact good-reduction tangent rule identifies this depth
with the valuation of the selected root in each point. Hence

    v_p(r_X)=v_p(X_g).

If p=ell, the reduction group is prime to p for p>=7, by Hasse
and full rational two-torsion. The root label is again unchanged.
The preceding local depth theorem gives the exact decrease by j,
so v_p(r_X)=v_p(X_g)-j >=1. In particular an ell of multiplicity
one in any good factor immediately excludes ell. For all other p
we allow the loss of its entire power as a conservative bound.

This leaves an exact necessary description without factor search.
For X=W,T,V define O_X by removing from X_g the p-power part at
each p!=ell with 4ell dividing #E_i(F_p), and by removing ell^j
when ell divides X_g (with the preceding depth gate). More precisely
O_X is the product of the powers removed. Then D_X=X_g/O_X
divides r_X. The factor 4 comes from the full rational two-torsion.
A cofactor that the description permits removing need not actually
be absent from a root.

## Common square difference and omitted mass

Put H_i=floor sqrt(b_i-1). The same nonzero integer satisfies

    Delta=r_T²-T²=r_V²-V²=-(r_W²-W²),       |Delta|<=b_i-1.

If Delta were zero, R would be P_i or -P_i, contradicting non-torsion.
The pairwise coprime factors D_W,D_T,D_V give
(D_W D_T D_V)² | Delta. Consequently an odd division needs

    D_W D_T D_V <= H_i,
    O_W O_T O_V >= ceil(W_g T_g V_g / H_i).

The exact lower bounds on the required product of omitted factors
have bit lengths 136494 for E2 and 136489 for E4. Any two of the
three full original factors already have product greater than H_i.
Thus losses are necessary in at least two factors. One must be
W_g: at E2 the factor 19 of V is always retained for ell>=37
by good reduction and the Hasse bound at 19. At E4 the known simple
factor 101 of T_g is always retained for any possible ell>=37.
At ell=101 it already supplies the exact depth-one obstruction;
otherwise Hasse at 101 makes the reduction order prime to ell.
The exact inequalities are 19 L_g>H_2 and 101 M_g>H_4.
In particular at least one of T_g,V_g must lose a factor as well.

There is a sharper description in the range
ell>floor sqrt(max(W_g,T_g,V_g)). In that range ell itself, if a
packet prime, would be simple and is excluded. A distinct good
prime p whose power can be lost must be larger than ell. Indeed
for p<=ell, Hasse gives #E_i(F_p)<=ell+1+floor(2sqrt(ell))<4ell.
Consequently at most one such prime can occur in each of the
three factors, and it has multiplicity one. Moreover the Hasse
interval for that p contains at most one multiple of 4ell,
because p<ell². Any omitted prime must have this unique multiple
as the actual reduction order. If exactly two factors lose primes
and T_g is retained, the product of the two residual cofactors is
at most floor(H_i/T_g). If V_g is retained, replace T_g by V_g.
These bounds have 4965 and 4961 bits for E2 and 4966 and 4961
bits for E4, respectively. These statements restrict the remaining
large-prime configurations without asserting that any such primes
or divisibility occur.

## Unconditional upper bound on prime divisors

Let B0=max(T_g,V_g), and put

    K=max(floor sqrt(B0), floor((B0+1+floor(2sqrt(B0)))/4)).

Suppose ell>K divided either q2 or q4. If ell divides T_g or V_g,
it is simple and its good local depth-one obstruction applies.
Otherwise every prime p in either factor is distinct from ell
and its good reduction order is <=B0+1+floor(2sqrt(B0))<4ell.
Both full factors are then retained. Their product is strictly
greater than either H_i, which contradicts the determinant bound.

Thus every prime dividing q2 or q4 is <=K. The exact K has
68248 bits and SHA-256
63e4a6876ea65ea178251d7369420b677c79a22c09449d96471b56b57efa08db
when encoded as a lowercase hexadecimal integer. By the actual
odd index product from the predecessor, the same cutoff applies
to prime divisors of [S_J:Lambda] on the known rational plane.
The inherited 73218-bit bound on a prime-power order and the
bound on the total index remain separate. No rank assumption
enters this cutoff, and ambient Mordell-Weil coverage remains
a separate question.

## Genuine stock countercontrols

The fixed f34 and f36 controls use k=23229617 and e=5410369,
respectively. They keep both original endpoint pairs, the signs
and ternary phase, and the exact integer identities k=N/e and dt=S.
Their genuine integral T',V' satisfy V'²-T'²=52S with T'² different
from the anchor T². In both controls gcd(T',T_g)=gcd(V',V_g)=1.
Thus original stock and both physical cuts allow complete loss of
the two signed factors. Their two other original radicands are
still nonsquares, so these are adverse stock controls rather than
integer-axis or rational division witnesses.

## Replay

The predecessors must be siblings of this directory.

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py .. | cmp receipt.json -

The optional --wide prints the exact integer cutoffs and mass bounds
in hexadecimal. No cofactor scan, new local saturation panel, or
remote operation is used.
