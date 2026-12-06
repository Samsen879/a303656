# R7-02 a large odd-prime local obstruction on the actual E2 line

The receiver is 1694572635, with the original signed coordinates
(L,T,M,V). The two siblings pinned in replay.py provide the actual
five-quotient identity, the original stock/height controls, and the
odd index on the known rational plane. This increment remains in
that scope.

**Result.** None of 101, 131, 139 and 244843 divides either saturation
index q2 or q4 on the two known elliptic lines, nor the index
[S_J:Lambda] on the known Jacobian plane. The verification uses two
factor-driven gcds, followed by four specified local checks. It includes
a whole-class ordinate criterion and a local depth criterion applicable
uniformly for all primes at least 11000, with the exact finite reduction
order as input.

## Exact local gate

Let E be the integral shifted cubic y²=x(x-a)(x+b). Let E_1 be the
formal subgroup at the origin at an odd place p. Assume the finite
quotient G=E(Q_p)/E_1 has order prime to p. If n is the order of the
image of a non-torsion P in G, define lambda(P)=v_p(z([n]P)),
where z=-x/y is the parameter at infinity. Then for every j>=0,

    P in [p^j] E(Q_p)  iff  lambda(P)>=j+1.

Indeed the formal power series for [p] starts with pz and has integral
coefficients. Since inversion sends z to -z on this model, it contains
only odd powers of z. For s>=1 the series [p](p^s w)/p^(s+1) has the
form w+p times an integral convergent series, giving a bijection on Z_p
by Hensel's lemma. Thus [p] maps formal depth at least s bijectively
onto depth at least s+1. If P=[p^j]R, the two reduction orders are
equal, so [n]R is formal. Conversely, if [n]P=[p^j]A in the formal group,
take integers u,v with un+v p^j=1. Then P=[p^j](uA+vP).

At a prime p>=7 of good reduction, E has four distinct rational
2-torsion points after reduction. Hasse's bound gives #E(F_p)<2p.
Its order is a positive multiple of four, so p does not divide it.
Thus the prime-to-p premise holds without counting the finite group.

For the actual E2 and E4 models this premise holds at every prime
p>=11000, including at bad reduction. Indeed gcd(a,b_2)=52,
gcd(a,b_4)=52*17², and 11000^11000 exceeds every a,b_i,a+b_i.
If p>=11000 divides the discriminant, exactly one of a,b_i,a+b_i
vanishes. The invariant c4=16(a²+ab+b²) is a unit. This gives minimal
multiplicative reduction I_{2e}, where e is the valuation of the
vanishing factor and 0<e<p. The rational component order divides 2e,
and the smooth part has order p-1 or p+1. Both are prime to p.
This extension uses the usual local multiplicative-reduction formulas,
also used for the actual prime-3 type I_45220 in the source R7-02
height contract.

Let q_i be the index of the known elliptic line in its rational
saturation. The rational torsion is killed by two. Thus every odd
p^j dividing q_i would give a rational division P_i=[p^j]R after
absorbing the torsion term. In particular

    v_p(q_i) <= lambda(P_i)-1

whenever the local gate applies. Local divisibility does not certify
rational divisibility. The gate is a pointwise condition; it does not
assert lambda=1 at all good or all sufficiently large places.

## The entire native ordinate class and four actual exclusions

The shifted anchor points are

    P2=(-T²,LTV),       b_2=beta,
    P4=(-T²,MTV),       b_4=alpha+beta,
    a=52S.

For good p>=7 with p|y(P), the reduction has exact order two.
The tangent derivative is a unit at that simple root, so
v_p(x([2]P))=-2v_p(y(P)). The formal parameter has valuation
lambda(P)=v_p(y(P)). More generally if the reduction order is an
even n, the same tangent calculation on [(n/2)]P gives
lambda(P)=v_p(y([(n/2)]P)).

For this receiver the exact integer packets are

    L_g=|L|/2,
    T_g=T/(4*3^3124*17*29),
    V_g=V/(2*3^3124*17*19).

The replay verifies that L_g T_g V_g is coprime to the E2
bad support 2 a b_2(a+b_2). It verifies that T_g V_g is
coprime to the corresponding E4 support and that its components
are disjoint from L*M and from each other. Therefore, for every
prime p>31 dividing L_g T_g V_g,

    v_p(q2) <= v_p(L_g T_g V_g)-1.

For every prime p>31 dividing T_g V_g the stronger paired statement is

    max(v_p(q2),v_p(q4)) <= v_p(T_g V_g)-1.

In particular a simple factor gives a complete exclusion for the
indicated line or the entire known plane. The proof uses the entire
packets and makes no assumption about their undiscovered factorizations.

To obtain concrete positive tests of the criterion without walking
through potential saturation primes, set K=lcm(1,...,128).
Compute gcd(2^K-1,L_g) and gcd(2^K-1,T_g) using modular powers.
They are 244843 and 1839109=101*131*139, respectively. Only these
four exposed integers require primality certificates by trial division.
Each has valuation one in its original packet. Thus 101, 131 and
139 are excluded simultaneously on E2 and E4. The L factor 244843
is excluded immediately on E2.

For 244843 on E4, the ordinate is a unit. A baby-step/giant-step
calculation on the actual reduced point gives exact order
122140=2²*5*31*197. Exact order is also certified by [122140]P=O
and the four prime-factor removals. The affine chain at precision p²
reaches the half-order point

    (46892688201, 23315664361) (mod p²).

All intermediate slopes in that chain have unit denominators.
The terminal ordinate divided by p is 95227 modulo p.
Hence lambda(P4)=1 by the tangent rule. An independent division
polynomial computation uses the p-unit short chart
(X,Y)=(9x+3(b-a),27y), giving
(psi_n,phi_n)=(8703923807,35603279953) modulo p².
The first has valuation one and the second is a unit.
This excludes 244843 on both lines. The known-plane isomorphism from
the predecessor transfers all four exclusions to S_J/Lambda.
It makes no claim about the ambient ranks.

The actual bad-prime control at 17 explains why good reduction
cannot be dropped from the ordinate shortcut.
Here v_17(y(P2))=2, while the numerator and denominator of the
homogeneous duplication formula both have valuation four.
Thus x([2]P2) has valuation zero and [2]P2 is not formal.
At the actual good seed 244843, [2]P2 is formal of depth one and
[p]([2]P2) has depth two. The latter is an exact positive local
division control specified in compressed scalar form.

## Original signed boundary

Both original L and t endpoint pairs replay by exact integer rounding.
The inherited f34 and f36 real controls use respectively k=23229617
and e=5410369. Each retains the original signed roots, integer
k=N/e, e*k=N, actual stock and phase, and both cuts. The two original
radicands remain nonsquares, with residues (11,29) mod 31 and
(2,2) mod 37. Neither is an integer-axis witness. The fixed modulus
37 here only checks the inherited square-negative control.
No conclusion about the bridge, the remaining odd primes,
or a rank upper bound follows from the four local exclusions.

## Replay

Stage [#3407 at its pinned commit](https://github.com/Samsen879/a303656/tree/e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2/analysis/r7-02-synchronized-integral-chamber) and [#3412 at its pinned commit](https://github.com/Samsen879/a303656/tree/086fe10c84594bcff53a1f1a035a562a93330561/analysis/r7-02-synchronized-rational-span-odd-index) as sibling directories with their named analysis directory names, then run:

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py .. | cmp receipt.json -

No external package or remote operation is required.
