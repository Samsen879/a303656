# H91 norm obstruction for reciprocal quadratic substitutions

Retain the exact cofactor W/(1621 C^2) for all six allocations of the
original frozen branch in [#3208](https://github.com/Samsen879/a303656/pull/3208),
including its orientation. Let K=Q(sqrt(10)), L=K(sqrt(11)), and
G(T)=T^8+356T^6+49286T^4+356T^2+1, with 10000 T^4 W=G(T).

For all a,b in K nonzero with B=ab a nonzero rational integer, the
cofactor after T=aU+b/U is not a norm from L(U) to K(U). It remains
a nonnorm after precomposing by any odd-degree nonconstant rational
map over K. This does not claim anything about arbitrary integer
cofactors or pointwise specializations.

## Reduction to one square in a quadratic tower

Use the root z of G and its irreducibility over L as in
[#3250](https://github.com/Samsen879/a303656/pull/3250). Write
s=sqrt(-11), alpha=z^2+z^(-2)=-178+40s, M=L(s), N=M(z^2),
and F=L(z). Then M is inside F and has degree two over L.
Over M, z^2 satisfies a quadratic with roots z^2 and z^(-2);
adjoining z after z^2 has degree at most two. Since [F:M]=4,
both steps have degree two. In particular F=N+Nz.

The fiber above z is aU^2-zU+b=0 with discriminant
delta=z^2-4B in N. If delta is square in F, write its square
root as x+yz for x,y in N. Its cross coefficient 2xy vanishes,
so delta or delta/z^2 is square in N. Under N/M both elements
have the same norm because N_{N/M}(z^2)=1. This norm is

    D_B=1-4B alpha+16B^2=(16B^2+712B+1)-160Bs.

If D_B is square in M, its square class in Q(s) belongs to
{1,10,11,110}, by the simultaneous eigenspaces of the biquadratic
extension Q(s)(sqrt(10),sqrt(11)). Its rational norm then must be
a rational square. For integral B it is the integer

    X^2+281600 B^2, where X=16B^2+712B+1.

## Exact finite exclusion for every nonzero integer B

Complete the square to see X>=-7920. For T0=25000 the difference

    (X+T0)^2 - (X^2+281600 B^2)
    = (32 T0-281600) B^2 + 1424 T0 B + T0(T0+2)

has strictly positive leading coefficient and negative
discriminant, so is positive for all real B. Also X+T0>0.
If the original norm is square with positive integer square root
X+t, then 1<=t<T0: it exceeds |X| since B is nonzero. Expanding
the square yields

    (281600-32t)B^2-1424t B-t(t+2)=0.

The exact replay checks each of the 24999 possible t. There are
24639 nonsquare nonnegative discriminants, 359 negative ones, and
the one linear case t=8800 has no integer root. Hence D_B cannot
be square in M, and the original discriminant is not square in F.

The quadratic fiber is therefore irreducible over F. For any root
u, z=au+b/u and u is nonzero, so [L(u):L]=2[F:L]=16.
The degree-16 polynomial U^8 G(aU+b/U) is consequently irreducible
over L. It is fixed by the involution of L/K, and divides neither
U nor aU^2+b. In the original cofactor after substitution it has
valuation one. Every relative norm has even valuation there.

## Odd-degree transfer and exact countercontrols

Let U=h(V) with degree d odd and h defined over K. The induced
extensions K(V)/K(U) and L(V)/L(U) both have degree d, as seen from
the degree of a reduced rational map. If the pulled-back cofactor
is a norm from L(V), taking the norm down to K(U) and using tower
transitivity induces a norm representation of its d-th power
from L(U). Dividing by its (d-1)-st power, itself a norm of a base
element, shows the original cofactor is a norm, a contradiction.
The same argument works for odd-degree substitutions on the original
T-chart before any quadratic map.

For B=1, one genuine simple root modulo 1721 gives a square for
delta even though the global norm test obstructs it. Conversely,
for B=-89/8802 the descended element D_B is a square in Q(s)
but delta reduces to the nonsquare 816 at the same embedding.
This distinguishes the descended necessary test from the genuine
fiber splitting and does not exhibit a split fiber or a witness.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
