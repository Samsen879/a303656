# D=13 fixed-U bridge: common-order projection and complete whole-block face

The receiver is the original seven-row integer with U mod 2^32 = 1694572635.
The second original control has U mod 2^32 = 337744603. The checker rebuilds
both axes, their Gaussian coordinates in orientation 3−2i, the two exact
products and their difference, ordinary height, both heads, all 49 marked
valuations, and all 42 inert nondivisibilities. The former odd control
K mod 96 = 73 and the separate shallow nondivisor control are replayed.

The exact bridge endpoints lo, hi come from source_data in the embedded
preceding archive. This covers only the inherited R > 0, L < 0, high-t
channel t = g k with g = 3^22610. Write
N0 = S/g, X = 3^23256, C2 = (X+1)/2, D3 = X²−X+1 and sigma = 26(U−B).
Every native point has k | N0, d = N0/k, R = g k−13d and
L² = sigma−R², M² = sigma+52A−R². Set c = gcd(k,C2). The independently
authenticated factor stock f[0] ... f[36] is indexed from zero. Its
entries are pairwise coprime and multiply to N0. No unproved atomicity of
the large entries is assumed.

## Uniform projection even when the low blocks split

The order of 3 at every prime of N0 has 2-part 16. Quadratic reciprocity
gives residue 1 or 17 modulo 96. Explicitly, if p = 1 mod 3, then 3 is a
square and 32 | p−1. If p = 2 mod 3, then 3 is a nonsquare, so v2(p−1)=4.
The primes of D3 have order with 3-adic valuation 3 and hence are 1 mod
864. The r=1 original squares require k = 8 or 19 mod 27 (both reduced
square numerators have residue 9 modulo 27), so c,k = 289 or 305 mod 864.

The exact low factors f[31], f[34], f[35] divide respectively Phi_5168(3),
Phi_15504(3), Phi_46512(3); W=f[36] divides Phi_139536(3).
Each checked factor is coprime to its cyclotomic index. For a prime p
not dividing the index M, the reduction of X^M−1 has simple roots and its
Phi_M roots have exact order M. All prime divisors of these four blocks
are therefore 1 mod 323. Every divisor of f[34], f[35], W is 1 mod 96;
every divisor of f[35] is 1 mod 288; every divisor of W is 1 mod 139536.

Let J be the product of these four blocks and n1=N0/J. For literal
k=uv with u|n1 and v|J, both v and J/v are 1 mod 323. Dividing out v
leaves all the following projected square tests independent of the
otherwise unrestricted splitting of the four blocks.

Put j=v17(u), x=u/17^j mod 17, and y=(n1/17²)/x mod 17. Here n1 has
17-adic valuation 2, n1/17²=1 mod 17, g=9 mod 17, sigma=9 mod 17,
sigma+52A=289 mod 17³. Write Q17 for the set of squares including zero.

* At j=0, use R=9x mod 17. At j=2, use R=−13y mod 17. In either case
  test both original square residues.
* At j=1, use R/17=9x−13y mod 17. The second square requires
  1−(9x−13y)² in Q17. The first unit is 9 mod 17. The second read
  never vanishes: if R/17=±1, then (9x+13y)²=10 mod 17, impossible.
  The passing j=1 states thus give actual local squares in Z_17.
  For j=0 or 2 a zero L² reduction leaves a further local check.
* At 19, put z=u mod 19 and read R=gz−13n1/z. Both original residues
  have constant 8 before subtracting R². Since 8 is a nonsquare, a
  passing reduction is a nonzero square and lifts locally at all depths.

For a shallow point, v is confined to at most two residue classes modulo
864*323=279072, obtained by CRT from v=289/u or 305/u mod 864 and v=1 mod
323. If f[31] is put back in the core u, remove only f[34]f[35]W. Then
v=1 mod 96 and exactly one of these two classes can occur. Within each
CRT class retain the literal integer interval ceil(lo/u) <= v <= floor(hi/u),
as well as v|J. This projection requires no factorization of the four
partly allocated blocks.

## Exact c=289 first complementary branch

Let T=D3/W (8011 bits), h=gcd(k,T), m=T/h and w=gcd(k,W). Then
k=c T w/m. For any c and m, the exact w interval is
[ceil(lo*m/(c*T)), min(W,floor(hi*m/(c*T)))], intersected with 1 mod
139536 and w|W. If w=1, the entire bridge requires
c >= ceil(lo/T), a 29364-bit integer. If the 21911-bit f[35] is absent
from k, any w must be at least ceil(lo*f[35]/(C2*T)), which has 14416
bits. If f[34] is absent too, the analogous lower bound has 21719 bits.

At c=289, the projected 17 and 19 square tests hold if m=1155169
and fail for m=1 and m=16417. The height cutoff below shows that
these are the only literal divisors of T within the needed small band.
Therefore every w at c=289 has at least 29376 bits. Its exact lower
rounded endpoint has SHA
5abbad2de8223dee0f2e29eb2683f41f5f5a59b6229012c37f3b82ded5e9c39a
(hex integer, no 0x prefix).

Let edge be the largest w in the interval for m=1155169 with
w=1 mod 139536. For any w <= edge the true m satisfies
m <= floor(289 T edge/lo) = 1180012. Exact divisibility on the necessary
m=1 mod 864 progression gives precisely 1, 16417 and 1155169 through
this height-derived cap. Hence this entire first stratum has the
single complementary low factor m=1155169, with no factorization
assumption on T or W. The edge hash is
668feeb34c4e288a92d8773c1b5bbd902a01fb5e8f61400e06750517825fee83.
Its lane still has a 29353-bit number of integer addresses. It needs
an actual primitive-order divisor w of W, then both original signed
square tests. Passage of the two local tests is not an integer lift.

## Complete whole-block exclusion in the full literal bridge

Consider arbitrary prime exponent allocations in f[0]...f[17] and
empty/whole allocations in the remaining blocks. W cannot enter whole,
since hi<W. For each remaining whole product p, its allowable small
factor interval is [ceil(lo/p), min(product(f[:18]), floor(hi/p))].
The algorithm eliminates impossible product sizes by exact bit bounds,
then joins two sorted lists of the divisors of the small product.
Each of the first 18 bases is trial-division certified prime and all
stock factors are mutually coprime, so the join is exact and injective.
It returns 58121 actual k divisors in the bridge, of which 6371 have
the shallow phase. The 1542 interval boxes are a separate count.

The remaining necessary joint square readings modulo the fixed wheel
reject all 58121 literal divisors, in every phase of this bridge.
First rejection counts in the chosen wheel order are checked in the
code. The hostile control at 53 is a real divisor in the bridge,
with shallow residue 305 mod 864 and source square readings 46 and 39
mod 53. Its k SHA is
3ed12230f33091dbe59ce6ee1149ccfed0d9e05ffaf30f78376e0edc6f63a379.
Neither this prime-53 square test nor the projected 17/19 checks are
a substitute for the original marked rows. Those rows are separately
checked on the two actual anchors.

Pocklington certificates verify f[18]...f[25] and f[27] as prime.
Thus any native point in the whole bridge must genuinely split at
least one block among f[26], f[28], ..., f[36]. The remaining proper
splits are open. This result does not extend the preceding isolated
64-quotient interval; that interval and the earlier deep-phase or
annulus results keep their original scopes.
