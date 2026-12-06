**The original \(C\) remains UNKNOWN.** An order-free partition does detect hidden inert parity on a control, including through a composite saturated block. On \(C\), the original witness and its two denominator-3 neighbors instead give **three disjoint orbits of size 24 modulo every prime \(p\mid C\)**. All primes therefore stay in the same block. A matched pair of controls shows that this exact orbit signature can occur for both a norm and a nonnorm.

### Partition by the size of the norm-one orbit

Let \(m\) be odd and \(v=(x,y,z)\) satisfy \(x^2+y^2+z^2=m\) and \(\gcd(m,xyz)=1\). Each signed permutation \(\gamma v=(x_\gamma,y_\gamma,z_\gamma)\) gives a norm-\(-1\) element \(u_\gamma=(x_\gamma+iy_\gamma)/z_\gamma\bmod m\). Relative to \(u_v\), the ratios \(u_\gamma/u_v\) have norm one. Modulo a prime \(p\mid m\), two ratios coincide exactly when their underlying projective points coincide. Thus we can count the distinct norm-one translations supplied by the signed permutations without computing any multiplicative orders.

The group of signed permutations modulo the common sign has order 24. Write \((a,b,c)=(x^2,y^2,z^2)\), so \(a+b+c=0\bmod p\). A permutation fixes the projective witness after a sign choice precisely when it sends \((a,b,c)\) to a scalar multiple of itself. That scalar is a square, since it is a ratio of two nonzero squares. The signs are then unique up to their common sign.

- A transposition must have scalar \(1\), since it fixes one coordinate. Its condition is equality of the other two squares.
- A 3-cycle has scalar \(\mu=b/a\) in a chosen cycle direction. Since \(a+b+c=0\), its condition is \(a^2+ab+b^2=0\). At \(p\ne3\), this means \(\mu\) is a primitive cube root and the three squares are distinct.
- At \(p=3\), all three unit squares coincide. Away from 3, the three transposition conditions and the 3-cycle condition are pairwise disjoint.

The resulting orbit sizes are \(4\) at 3, \(12\) on a repeated-square block, \(8\) on the 3-cycle block, and \(24\) on the complement.

Take gcds of \(m\) with \(a-b,a-c,b-c,a^2+ab+b^2\), and saturate each by iterating \(d\mapsto\gcd(m,d^2)\) until stable. This includes every detected prime to its full exponent in \(m\). Separate the 3-primary block and use the remaining four divisors and their complement. These are pairwise coprime and give the exact partition without factoring. A block \(D\equiv3\bmod4\) certifies nonnorm: its inert exponents have odd sum, and saturation makes those exponents equal to the corresponding exponents in \(m\).

For example, \(2093=2^2+8^2+45^2\) gives the coprime blocks **91 and 23**, both \(3\bmod4\), although \(2093\equiv1\bmod4\). The composite block 91 alone certifies nonnorm without identifying its inert prime. In contrast, \(49=2^2+3^2+6^2\) puts the full block 49 in the 3-cycle class. Its inert exponent is even, and \(49=7^2+0^2\).

### Result on the frozen cofactor

I used the same exact three-square witness \(v=(x,y,2370)\) and the two reflections \(v_\pm\) from [#209](https://github.com/Samsen879/a303656/pull/209). All coordinates are units modulo \(C\). For each witness, all four defining gcds are 1, so every prime of \(C\) sees an orbit of size 24.

The orbits are also disjoint at every prime. For squared triples \((a,b,c)\), \((A,B,D)\), a collision after a specified permutation of the second triple would require
\[
aB-bA=aD-cA=0\pmod p.
\]
For each witness pair and each of the six permutations, the gcd of \(C\) and these two minors is 1. This gives the claimed \(72\) distinct projective points over every \(p\mid C\). The conic has \(p+1\) points, as follows by counting in the affine norm-\(-1\) chart and adding the points at infinity, so in particular \(p\ge71\). This structural bound uses no prime scan.

The limitation is exact. The replay gives three actual witnesses each for the norm \(5041=71^2\) and the nonnorm \(11857=71\cdot167\). Both numbers are \(1\bmod8\). Both triples have three disjoint generic 24-orbits at every prime of their respective modulus, and every partition and cross-collision gcd is a unit. Thus even the strengthened orbit signature does not distinguish even inert valuation from cancellation between two odd inert valuations. The native calculation gives no proper saturated block and no new certificate for \(C\).

### Standalone replay

Run `python orbit_parity.py`. The orbit-size signature can certify a nonnorm in favorable cases, but does not settle the specified cofactor.
