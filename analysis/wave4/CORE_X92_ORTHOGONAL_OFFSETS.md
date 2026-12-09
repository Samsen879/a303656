# CORE-X92 — Orthogonal Gaussian offsets on the moving frontier

A303656 remains unresolved. This is an obstruction to a two-gap selector. Source context: [X90 #3915](https://github.com/Samsen879/a303656/pull/3915), whose eight parity-row edge failures concern a different selector. Base inspected: wave4/integration at 3612c04a5361603ae46473d7c29506248a33ef7e.

## Selector and signed identity

For target n, work on the actual positive menu R(c,d)=n−3^c−5^d>0. Choose any center (c,d) and any two legal neighbors (e,d), (c,f), with e≠c and f≠d. All choices may depend on n, including the distances from the row ends, parity and depth. Write A=3^c−3^e and B=5^d−5^f for the signed differences of residuals. The differences are nonzero, and no equality of their magnitudes is required.

The selector seeks a Gaussian point z of norm R(c,d), and two offsets along perpendicular directions giving points at the two neighboring norms. Write the offsets as u h and v ih with h primitive, u>0 and v a nonzero signed integer. Indeed, dividing the first offset coordinates by their gcd gives a primitive vector; its primitive integer perpendicular is its quarter-turn, up to sign. Put D=|h|², p=z·h and q=z·ih. Then
    A=u(2p+uD), B=v(2q+vD), DR(c,d)=p²+q².
If the fourth cell is legal, the same offsets produce its norm at z+u h+v ih, by orthogonality. This model permits arbitrary rotation, including balanced directions and coordinates, and arbitrary positive legal widths.

## Divisor obstruction

Set a=A/u and b=B/v. The identity yields
    4D R(c,d)=(a−uD)²+(b−vD)²,
hence D divides a²+b². All signs are retained in the identity. A relaxed selector can try all divisors u of |A|, signed divisors v of |B|, and positive divisors D of a²+b², keeping a candidate only if its predicted target matches n. This relaxation already has a density-zero success set. To recover a genuine norm one also needs a primitive h of norm D and the integrality of z=(p h+q ih)/D, where p=(a−uD)/2 and q=(b−vD)/2.

For n≤X the exponent quadruples number O((log X)^4), since all four powers are less than X. For each quadruple |A|,|B|<X, and 0<a²+b²<2X². The usual divisor estimate τ(m)≪η m^η bounds the number of triples (u,v,D) by Oη(X^(4η)). Each triple fixes at most one target via the displayed identity and the shift 3^c+5^d. Thus for every ε>0 at most Oε(X^ε) targets ≤X match even the relaxed selector, by taking η=ε/8 and absorbing the logarithmic factor. The divisor estimate follows directly from prime factorization: for primes p≥2^(1/η), k+1≤2^k≤p^(ηk), while for each of the finitely many smaller primes the ratio (k+1)/p^(ηk) is bounded. Consequently the selector misses a relative density-one set on n≡1 mod 84, and cannot cover any infinite arithmetic progression. The argument neither estimates correlations nor screens by a finite palette.

## Exact check

At n=169, the complete positive menu has 19 cells. Direct square testing gives precisely the following norm cells (coordinates are given up to sign and order).
    
| (c,d) | Residual | Coordinates |
|---|---:|---|
| (1,3) | 41 | (4,5) |
| (3,1) | 137 | (4,11) |
| (3,2) | 117 | (6,9) |
| (3,3) | 17 | (1,4) |

In particular 169=1²+4²+3³+5³. The only possible center with a norm neighbor in both directions is (3,3). Its signed gap pairs are (24,100) and (24,120). The divisor loop below finds no identity for either gap pair, independently of a Gaussian coordinate search. For a positive control, direct signed-coordinate enumeration finds an orthogonal triple at n=253 centered at (3,0), with neighbors (5,0) and (3,1).

~~~python
from math import isqrt

def divisors(m):
    return {d for i in range(1, isqrt(m)+1) if m%i == 0 for d in (i,m//i)}

for B in (100,120):
    assert not any(
        (24//u-u*D)**2 + (B//v-v*D)**2 == 68*D
        for u in divisors(24)
        for w in divisors(B)
        for v in (w,-w)
        for D in divisors((24//u)**2+(B//v)**2)
    )
~~~

This leaves general nonorthogonal offsets and direct single-cell constructions open. No full-menu counterexample is asserted. Zero residual is impossible on n≡1 mod 84 because every shift is even.
