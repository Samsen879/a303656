# Fixed-U D=13 mixed qp3 with f[20] in the known allocation

The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
Fix receiver U with tag 1694572635 and the exact positive-trace,
negative-L, high-t bridge with blocks 34 and 36 absent from k.
Let R_stock denote the residual stock, to distinguish it from the
signed trace R. The pinned preceding certificate specifies N, H, g,
sigma, A and the ordinary-height endpoints for e and k:

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k,
    R=g*k-13*H*e, L^2=sigma-R^2, M^2=L^2+52*A.

Keep only the genuine mixed qp3 sector with q*p3 dividing e, with
q=797493430081 and p3=55432752090077377. The known stock P is
coprime to R_stock. The additional restriction of this certificate
is f[20] | gcd(e,P), where f[20]=56227703611393 is a single copy
in P.

**Result.** In this sector there is no e giving both exact integer
squares. The reduction below uses only integer factor budgets,
literal linear addresses and the two signed square reads. The other
qp3 sectors and other D=13 representations are outside this result.

## From the true height to a linear address

Use the inherited exact prime floor B=296728550909 for
R'=R_stock/(q*p2*p3), its six block order assignments, and the
proved exclusion of j>=20 for mixed qp3 on this bridge. These
inputs are certified in the embedded archive. A simultaneous p2
factor is also ruled out directly by (q*p3)*f[20]*p2>EU.

Write e=F*f[20]*s0*u, F=q*p3, s0 | P/f[20], u | R'. Since
F*f[20]*B^2>EU, either u=1 or u=ell is a single prime, counting
multiplicity. The equality R*e=g*N-13*H*e^2 and the two checked
inequalities

    0 < g*N-13*H*EU^2,
    (g*N-13*H*EL^2)^2 < sigma*EL^2

ensure R>0 and 0<L^2<M^2 throughout the clipped bridge. The
reader tests squares of the literal integers.

For u=1, enumerate only the following three actual known-stock
divisors s0 in the exact interval [2434890757948401,2487256389136343]:

    2440244389175809 2468001805842641 2468895109643713

The exact quotient N/e and the two signed integer radicands are
recomputed for every one. Both radicands are nonsquares for each.

For u=ell, bound s0 by floor(EU/(F*f[20]*B)). The complete
known-stock menu is

    1 17 97 193 289 577 769 1649 3281 6529.

For each s0 put E=F*f[20]*s0. Intersect
[B,infinity), [ceil(EL/E),floor(EU/E)], the literal finite signed
Hensel phase at each j=1,...,19, and 1 mod M_i for each of the
six real residual blocks. The last condition follows from the
exact order M_i of 3 for every prime of block i. The arithmetic
progression on each intersection is a+b*x, 0<=x<n. If the block
order fixes ell=1 mod 17 or 19, apply the same necessary square
reads already at that fixed residue.

## Selector and independent products

For a small odd selector prime p, compute
T=g*N/(E*ell)-13*H*E*ell modulo the required p-power. Use both
reads sigma-T^2 and sigma+52*A-T^2. All prospective true ell
are units at the selector primes. When 17 divides E, cancel
exactly 17^v17(E) in N/e before reading; if v17(E)=1 the upper
radicand modulo 17^3 is a multiple of 17^2, which is removed
before the residue-square test. The program checks this for
every applicable unit class. At 41, all allowable units modulo
41^2 are checked explicitly; they are precisely the lifts of
the 20 admissible nonzero pairs modulo 41. These gates are
necessary for integer squares, including square value zero
when the relevant residue gate permits it.

Choose the two coprime mask periods P0,Q0 separately on each
lane from (11,41) and (451,47*61). Left and right allowed index
sets have product cardinality 80 and 11520, respectively.
The chosen pair minimizes the certified enumeration bound
sizes_product*(1+ceil(n/(P0*Q0))). Other selector primes are
tested as direct small masks. Set membership, not an estimated
density, decides every visit.

For r mod P0 and s mod Q0 the two constructions start at

    r+P0*(((s-r)/P0) mod Q0),
    s+Q0*(((r-s)/Q0) mod P0),

where divisions in the residues mean modular inversion. Both
are the same least nonnegative CRT class and have the same
inclusive progression cutoff. The forward path reads the
remaining selectors in ell, accumulates balanced integer
products in chunks of at most 8192, and then reduces. The
transpose path converts the remaining masks to index space
and reduces after each factor. In addition to the exact
residue, compare counts and sums of indices. A Python circular
interval calculation independently verifies the number of
visits in each rectangle.

With V the total number of visits and t the number of remaining
small selectors, enumeration takes O(|A||B|+(t+1)*V)
fixed-size operations in either direction, in addition to
integer products. For congruence-only exclusion the working
product storage per lane depends on the chunk size and modulus
size, rather than n. Term localization after a nonunit gcd
is exact; individual terms with a proper gcd would not be prime
witnesses. Here every complete lane has unit gcd, so no actual
prime from its literal block can occupy a selected address.

The exact joint counts are numbers of labelled addresses.
They do not count prime divisors:

    block     CRT visits     factors included in product
    29             16960                           11
    30            200116                          154
    31           4047128                         7298
    32                 0                            0
    33             31325                           22
    35                 0                            0
    total        4295529                         7485

83 labelled lanes contain 474722401 terms before the
multi-prime selector. All 83 products have gcd 1, in both
constructions. Combined with the three direct square checks,
this closes the f[20] sector.

The preceding qp3 control
6065816916062199861209125813070686788456503315399162885777
is a true in-height divisor with both signed integer radicands
nonsquare. Its remainder modulo f[20] is 42965625074454,
so it is an explicit real control outside this narrower claim.
Original witnesses at tags 1694572635 and 337744603 are rerun,
including the two heads, signed Gaussian norms and signed
difference, ordinary height, 49 valuations and 42 inert tests.

## Transfer condition

The selector applies as stated whenever an exact known fixed
part E gives E*B^2>EU and all candidate residual primes carry
certified order assignments and signed phase progressions.
In the rest of qp3, s<=1588372 permits two unknown factors
by height alone. The full congruence E*ell1*ell2 belongs to
their product. It cannot be imposed individually on either
factor without a new conditional projection or a certified
joint product enumeration.
