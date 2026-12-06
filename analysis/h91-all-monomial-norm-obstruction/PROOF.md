# H91 relative norm obstruction after every monomial base change

Let K = Q(sqrt(10)), L = K(sqrt(11)), and

    G(T) = T^8 + 356 T^6 + 49286 T^4 + 356 T^2 + 1.

For every positive integer m, G(U^m) is irreducible over L. In particular,
on the exact frozen branch in [#3208](https://github.com/Samsen879/a303656/pull/3208),
none of the six original split allocations can be supplied by a
rational-function relative norm after T = U^m. The original cofactor
is W/(1621 C^2), with C = 10079 * 1439 * 90227 and
10000 T^4 W = G(T), as there. No orientation is changed.

## 1. Root field and height

Put s = sqrt(-11), a = -178 + 40s, M = L(s). If an element of Q(s) is
square in M, its square class belongs to {1,10,11,110}: the two
involutions of the biquadratic extension act on a square root by
signs, and each common eigenspace is the base field times one of the
four corresponding radicals. Its norm to Q is then a rational square.
The norms of a+2 and a-2 are 48576 and 50000, neither a square, and
their product is not a square either. Thus adjoining their two square
roots to M gives degree four. Write z for the half-sum of the roots.
Their half-difference is z^(-1) since the radicands differ by 4.
The relation z^2 + z^(-2) = a recovers s, and z +/- z^(-1)
recover both square roots. Therefore [L(z):L]=8 and z has minimal
polynomial G over L and also over Q. The field F=L(z) has degree
32 over Q and contains i=s/sqrt(11).

For every complex root z' of G, z'^2 + z'^(-2) is one of the two
non-real conjugates of a, both of modulus 222. Inversion preserves
the roots, none lies on the unit circle, and four are outside it.
For each outside root, |z'|^2 < 223 by the triangle inequality.
The monic polynomial is integral, so the logarithmic height is
h(z) < log(223)/4 < 1.36. In particular z is not a root of unity,
since z^2 + z^(-2) is non-real.

## 2. It suffices to check prime powers up to 4000

If y^ell=z for a prime ell and y in F, Q(z) lies inside Q(y) inside F,
so the degree d of y over Q is 8, 16, or 32. For a non-torsion
algebraic number of degree d >= 2, [Voutier's height bound](https://arxiv.org/pdf/1211.3110)
is h(y) > (log(log(d))/log(d))^3/(4d). For these three degrees the
right-hand side exceeds 0.00035. verify.py proves the numerical
inequalities using rational Taylor enclosures, not floating point.
Since h(y)=h(z)/ell, any exponent ell in question is below 4000.

For each prime ell in that range the witness table gives a prime p
with ell | p-1, roots for 10 and 11, and a nonzero simple root r
of G modulo p with r^((p-1)/ell) != 1. All three roots lift by
Hensel. The first two give an embedding of L into Q_p, and the last
extends it to F since G is the minimal polynomial over L. The
image of z is a p-adic unit; any ell-th root of it would also
be a p-adic unit. Reduction would contradict the finite-field
nonpower test. Thus z is not a prime power in F for any exponent.

## 3. Induction and the norm obstruction

If b is not an ell-th power in a characteristic-zero field and ell
is prime, U^ell-b is irreducible. An irreducible factor of proper
degree j would give a root whose norm has ell-th power b^j.
Since gcd(j,ell)=1, Bezout would force b to be an ell-th power.

Suppose B^m=z and U^m-z is irreducible over F, as for m=1.
The norm of B to F equals (-1)^(m+1) z. That norm is not an
ell-th power for any prime ell: a negative sign is an ell-th power
when ell is odd, and i is in F if ell is 2. Therefore B is not a
prime power in F(B). Adjoining an ell-th root of B has degree ell,
so U^(m ell)-z is irreducible over F. Induction gives degree m,
and over L the root generates F and has degree 8m. This proves
irreducibility of G(U^m) over L.

The involution of L/K fixes G(U^m). At this irreducible factor every
relative norm from L(U) to K(U) has even valuation. The literal
cofactor G(U^m)/(10000 * 1621 * C^2 * U^(4m)) has valuation one.
This excludes rational-function norm identities on the monomial
charts, not arbitrary integer cofactors or pointwise specializations
with unbounded complexity. A tenth original frozen witness is not
constructed or excluded by this result.

## Replay

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B generate.py | cmp witnesses.txt -
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The independent verifier uses a sieve rather than trial division,
checks all 550 exponents and 1,650 first Hensel lifts, and rejects
omission and duplicate controls, as well as two actual simple
polynomial roots that are powers in their respective finite fields.
