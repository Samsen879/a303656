# Recover a rank-7 factor or Gaussian coordinates from an odd order multiple

An exact Jacobi/squaring-chain argument turns an available odd part of the order of base 3 into a proper divisor or integer two-square coordinates. Exact all-prime-divisor transfer from C²−1 fails; no scalar witness, factor, or C/T decision. Root positive, proper-factor and strict false controls passed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I obtained a scalar certificate that needs neither the Pell cycle nor the exact order of a unit. For any odd \(C\equiv1\bmod4\) and any \(a\) with Jacobi symbol \((a/C)=-1\), an odd multiple of the odd part of \(\operatorname{ord}_C(a)\) suffices to recover **a proper factor or actual two-square coordinates**. The literal base \(a=3\) qualifies. One exact computation ruled out the candidate exponent from \(C^2-1\), including transfer through every individual prime divisor of \(C\).

### The certificate

Given an odd exponent \(E\), form \(z_j=a^{E2^j}\bmod C\) and check \(\gcd(z_j-1,C)\) along the squaring chain. A proper gcd is a factor. If the first nontrivial gcd is all of \(C\) at index \(j\), the preceding value is \(-1\bmod C\): it squares to \(1\) and is not \(1\) at any prime divisor, so it is \(-1\) at each full prime power.

The Jacobi hypothesis rules out \(j=0,1\). At \(j=0\) every local order of \(a\) is odd, so all Legendre symbols are positive. At \(j=1\) every local order has 2-part exactly \(2\). Then the Legendre symbol is negative precisely at primes \(p\equiv3\bmod4\), making the aggregate symbol \((-1/C)=1\). Thus \(z_{j-2}^2\equiv-1\bmod C\). The Gaussian gcd of \(C\) and \(z_{j-2}+i\) has norm \(C\), giving actual integer coordinates.

### Literal obstruction

For the literal \(C\), \(C\equiv17\bmod24\), so \((3/C)=-1\). Take \(E\) to be the odd part of \(C^2-1\). The verified endpoint is
\[
\gcd\bigl(3^{E2^{831}}-1,C\bigr)=1.
\]
The power \(2^{831}\) covers every local 2-part. Thus **for every prime \(p\mid C\), the odd part of \(\operatorname{ord}_p(3)\) does not divide \(E\)**. Equivalently, writing \(d=C/p\), it does not divide \(d^2-1\), since \(p\equiv1\) modulo that odd order. This rules out the whole \(C^2-1\) order-transfer route for base \(3\). An independently certified exponent remains the missing input.

The controls recover \(485=14^2+17^2\) from a base of exact order \(12\) using only \(E=3\), and recover the odd-inert factor \(11\) of \(33\). Dropping the Jacobi hypothesis gives a strict failure: \(-1\bmod33\) has uniform order two and yields neither certificate.

Run `python3 -I -B check.py` in this directory.
