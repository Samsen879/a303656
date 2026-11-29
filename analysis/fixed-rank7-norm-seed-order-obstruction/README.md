**The fixed 832-bit cofactor \(C\) remains UNKNOWN.** I obtained an exact reduction from its known three-square witness that distinguishes split Gaussian factors from possible odd inert valuations. On the original witness and both denominator-3 neighbors, it rules out an entire family of power probes at once. It yields neither coordinates nor an odd inert prime for \(C\).

### Reduction using a norm-\(-1\) seed

Let \(m>1\) be odd and let \(m=x^2+y^2+z^2\) with \(\gcd(z,m)=1\). In \((\mathbb Z/m\mathbb Z)[i]\) put
\[
u=(x+iy)/z,\qquad g=u^2.
\]
Then \(N(u)=-1\) and \(N(g)=1\). For odd \(L\), take the ordinary gcd of \(m\) with both coordinates of \(g^{2^jL}-1\). Saturate this gcd by \(d\mapsto\gcd(m,d^2)\) until stable, so every detected prime is included to its full exponent in \(m\). Call the saturated divisor \(S_j\). The block \(B_j=S_j/S_{j-1}\), with \(S_{-1}=1\), contains exactly the primes whose odd order part divides \(L\) and whose first successful stage is \(j\).

For a split prime \(p\mid m\), the two components of \(u\) have product \(-1\). Thus the components of \(g\) are \((a^2,a^{-2})\), and \(\operatorname{ord}_p(g)\mid(p-1)/2\). At an inert prime, \(u^{p+1}=-1\), so \(g^{(p+1)/2}=-1\). Therefore \(\operatorname{ord}_p(g)\) has the **full** 2-part of \(p+1\). This uses the same \(p\pm1\) order mechanism as Williams factoring, with an extra constraint from the specified norm-\(-1\) seed. [Williams, *A \(p+1\) Method of Factoring*](https://doi.org/10.1090/S0025-5718-1982-0658227-7)

Two consequences are exact.

- **Stages 0 and 1 yield Gaussian coordinates without factoring.** Write \(u^L=a+bi\). Since \(a^2+b^2=-1\bmod m\), the identities \(g^L-1=2au^L\) and \(g^L+1=2biu^L\) identify the two stages with the vanishing of \(a\) and \(b\), respectively. The other coordinate is a square root of \(-1\) modulo the raw gcd. Lift it to the saturated divisor \(D\) by Newton updates on moduli \(d\mapsto\gcd(D,d^2)\). Then \(\gcd_{\mathbb Z[i]}(D,r+i)\) has norm \(D\), since the ideal \((D,r+i)\) has quotient \(\mathbb Z/D\mathbb Z\) via \(i\mapsto-r\).
- **A later stage retains a parity signature.** If \(p\mid B_j\) and \(j\ge2\), then \(p\equiv1\bmod2^{j+1}\) when split and \(p\equiv2^j-1\bmod2^{j+1}\) when inert. Thus \(B_j\equiv2^j-1\) exactly when the sum of its inert exponents is odd. If the signature is odd, the saturated block is a coprime factor congruent to 3 modulo 4 and certifies that the original integer is not a norm, even without locating a specific prime. The signature can miss two odd inert exponents in the same block. It also does not identify an inert prime by itself.

This is separate from the small compression tests, arbitrary Gaussian gcd interface, and local kernel isometry in the prior reports. [#209](https://github.com/Samsen879/a303656/pull/209), [#210](https://github.com/Samsen879/a303656/pull/210), [#211](https://github.com/Samsen879/a303656/pull/211)

### Exact obstruction on the fixed cofactor

Set \(m_0=C-2370^2\), and let \(L\) be the lcm of the odd parts of
\[
540,\ 270,\ 113,\ 200,\ 2370,\ 441,\ 39929,\ C-1,\ C+1,\ m_0-1,\ m_0+1.
\]
For each of the three named witnesses and each choice of distinguished coordinate \(z\), the replay gives
\[
\gcd\bigl(C,\Re(g^{2^{832}L})-1,\Im(g^{2^{832}L})\bigr)=1.
\]
The exponent 832 covers the 2-part of every possible \(p\pm1\) for \(p\mid C\). So **no prime of \(C\) has the odd part of its order dividing \(L\)** for any of these seeds. Signed permutations are covered too, since they replace \(g\) by \(\pm g^{\pm1}\) after choosing the distinguished coordinate, and preserve the odd part of its order.

This excludes every exponent \(d=2^jL'\) with \(j\ge0\) and \(L'\mid L\), for either coordinate gcd of \(u^d\) and for \(\gcd(C,N(u^d-\varepsilon))\) with any Gaussian unit \(\varepsilon\). If a coordinate vanished modulo a prime, \(N(u^d)=(-1)^d\) would imply \((u^d)^4=1\). For the norm gcd, an inert prime would require \(u^d=\varepsilon\). At a split prime, one component would equal a fourth root of unity and the other would also be a fourth root, since their product is \((-1)^d\). In all cases \(g^{2d}=1\) modulo that prime, contradicting the computed gcd. The obstruction concerns this specified family. It leaves other exponents, other probes, and the norm status of \(C\) open.

### Standalone replay

The controls include recovery of \(125=11^2+2^2\) from a raw gcd of 5, exact odd inert valuations at 7 and 11 for \(385\), and the two different outcomes \(9\) and \(33\) with the same stage-2 residue \(1\bmod8\).

Run `python norm_seed.py`. The original fixed cofactor remains UNKNOWN.
