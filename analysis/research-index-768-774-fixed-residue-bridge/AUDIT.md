# Same-target factor-support and floor bridge for #768 to #774

The exact **unrefined #768 positive-at-23 point** and the fixed **refined valuation-two-at-47 point** retain their own periods and floor-selected representatives. The underlying actual targets have not been substituted. The original label source, ordinary height source and integer-factor source are byte-pinned in DEPENDENCIES.json. The old odd-valuation control plays no role here.

Let delta=(H−h1)/G, T=(h1−h2)/G and write L=ell+B*u, Y=eta+B*v, where ell and eta are the least nonnegative CRT representatives. Let 2X=T−1−L²+Y². With the original signs and G=2S², define A=−(X+1), J=delta+T−L². Then
```
m = (n-H)/G = X²+Y²-delta = A²-J.
```
Here J>0 and J=2 mod 3 on both original clocks. In particular the two rational factors A±sqrt(J) are unavailable. This says nothing against the signed integer factor-pair construction of #774 by itself.

For an odd prime p not dividing J, p can divide m only if J is a nonzero square modulo p. If p divides m, the root of J congruent to A modulo p lifts uniquely and the other factor is a p-adic unit. The exact valuation is the order of contact of A with that root. Primes dividing J have to be checked separately. The two-square condition for n−H is the same as for m since G=2S², so exactly the inert primes with odd valuation matter. This criterion removes 3 from the support of m and does not remove any of the three unresolved reserve primes, where J is a nonzero square. The already frozen reads also give v2(m)=4, m/16=1 mod 4, and units at 23 and 127. The refined point has v47(m)=2.

## Finite next digits on the same physical representatives

For p=103,131,151, the mark on n−H requires p|m. The extra depth remains necessary because p=3 mod 4 and v_p(G)=2. Taylor expansion in the two CRT multiples modulo p² gives
```
m/p = c + a*u + b*v  (mod p),
(c,a,b) = (m(ell,eta)/p, -2 X ell * (B/p), 2 eta (X+1) * (B/p)) mod p.
```
Here the first entry uses the least residue of m(ell,eta) modulo p², before dividing. Since B/p is a unit and each replayed coefficient b is nonzero, there is a genuine next-digit condition. These are the recovered triples by increasing prime:
```
unrefined: (39,8,65)  (110,18,26) (74,108,16)
refined:   (80,95,38) (68,99,12)  (70,77,17)
```
Thus if the actual unrefined value of v−49u modulo 103 differs from 20, it excludes the unrefined third norm. For the refined value the required residue is 25. The three tests can be joined as one read: v−1732303*u modulo 2037443 must equal 1627832 on the original clock or 909309 on the refined clock. A mismatch alone excludes that **same** integer target. Equality only says that the three valuations are at least two. The verifier has three different 103-adic depth readings with the same refined low digits, illustrating this logical distinction. They are modular tests, not values of the floor-selected target. If the joined test passes, dividing m by the squares of all three marked primes reduces the remaining exact factor-support question without deciding it.

## Floors with no endpoint ambiguity

Keep L0=sqrt(T−1+2 sqrt(delta)) and the original half-open interval L0+B≤L<L0+2B. Let
```
a = isqrt(T-1+isqrt(4*delta))
z = a*a - T + 1
c = a if z>=0 and z*z==4*delta else a+1
u = 1 - ((ell-c)//B)
L = ell+B*u
```
Composition of floor with square root gives a=floor(L0). The sign and square test detects equality exactly, including an integral L0. Thus the left atom is included and the right atom is excluded.

Set J=delta+T−L². The first positive Y root has square L²−1−T−sqrt(4J). For integer y the condition y²< L²−1−T−sqrt(4J) is equivalent to y²≤L²−1−T−isqrt(4J)−1, in both the square and nonsquare cases. Therefore
```
ymax = isqrt(L*L-1-T-isqrt(4*J)-1)
v = (ymax-eta)//B
Y = eta+B*v
```
is the original strict Y selection. The short-power guards rechecked for both periods give sqrt(T)>100B, d=sqrt(delta)>1000 B sqrt(T), and T>100d, by the same explicit power bounds checked on the previous edge. They give B sqrt(T)<e<3 B sqrt(T) for e=(L²+1−T)/2−d. In particular J>0 and the first root lies between sqrt(2e) and sqrt(4e). Since 0<Y*−Y≤B, the derivative bound gives 0<m<10d B^(3/2) T^(1/4)<d². Hence both selected targets remain strictly H<n<2H, with both early norms and the original six markers.

The smallest pending exclusion query is the one modulo 103 using these actual quotient digits. The definitions and the short-power proof give finite exact selectors but the verifier does not compute their remote real-root digits at the original exponents. Those exponents are of order 10^22, so direct expansion is outside the replay. There is no global certificate or exclusion for either selected residual in this delta.

## Replay

`python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Optional file arguments, in dependency order, verify the immutable #736, #768, and #774 proof blobs. The exact floor routine is exercised on both equality branches of a small arithmetic fixture. The local tests use only original exponents and modular arithmetic.
