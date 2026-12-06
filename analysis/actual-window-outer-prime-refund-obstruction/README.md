**Outer primes alone cannot supply the refund needed by the tested \(s=75\) allocation.** At the proposed onset, the entire block with cofactors from \(\operatorname{lcm}(1,\ldots,10^6)\) and all remaining prime factors above \(Z\) contributes less than **\(4.124\times10^{-16}\)**. This includes mixed products and arbitrary powers of those outer primes. The allocation needs about \(4.7039041\times10^{-16}\). With cofactors restricted to the full native low-history modulus, the bound drops below **\(5.861\times10^{-17}\)**.

### The block and its exact weighted energy

Put \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), \(M=\operatorname{lcm}(1,\ldots,10^6)\), and \(T_0=2^{2^{68}}\). Let \(r\mid M\) be the full low-history modulus from N1. Take any subfamily of the previous projection layers indexed by \(ed\), where \(e\mid M/r\), \(1<d\le T_0\), and every prime factor of \(d\) exceeds \(Z\). Here \(ed\) is the multiplier in the original projection relative to \(r\).

The weight is the original \(b=1-t^2/T^2\), with \(0\le b\le1\). Since \(b\) is measurable modulo \(r\), the layers for different \(e\) are orthogonal under this weight. Filling in all \(e\mid M/r\) can only increase the energy, and their sum for fixed \(d\) is the single projection
\[
F_d^{(M)}=\sum_{f\mid d}\mu(d/f)J_{Mf},
\]
where \(\mu\) is the Möbius function. All \(J_{Mf}\) use the same literal finite prefixes. This regrouping is exact because the resulting projection retains precisely the characters whose conductor has least common multiple \(Md\) with \(M\).

Write \(\mathbb E_{s,t}\) for averaging over the two independently selected **label indices** from the actual finite rectangle, retaining repetitions. Define
\[
K_{M,b}(s,t)=
\mathbb E_{n\bmod M} b(n)\nu_M(n-s)\nu_M(n-t).
\]
At an odd prime power, the primitive Gaussian multiplier gives the Ramanujan kernel
\[
A_{p,j}(h)=\frac{c_{p^j}(h)}{p^{2j}}
 =p^{-j}{\bf1}_{p^j\mid h}-p^{-j-1}{\bf1}_{p^{j-1}\mid h}.
\]
Therefore the actual weighted energy is
\[
\left\langle b(F_d^{(M)})^2\right\rangle
=\mathbb E_{s,t} K_{M,b}(s,t)\prod_{p^j\parallel d}A_{p,j}(s-t).
\]
The CRT factorization here is of the **target kernel**. The label phases remain shared. Cauchy–Schwarz gives \(0\le K_{M,b}(s,t)\le B_M:=\|\nu_M\|_2^2<38\). The last inequality follows from the Gaussian divisor weights and the ordinary Mertens bound at \(10^6\). For \(M=r\), direct factorization gives \(B_r<27/5\).

### Uniform bound near onset

For \(h\ne0\), summing the absolute primitive kernels over all depths at \(p\) costs at most \(1/p\) if \(p\mid h\), and exactly \(1/p^2\) otherwise. Thus the sum over all allowed \(d>1\), including mixed products, is bounded by
\[
\exp\!\left(W(h)+1/Z\right)-1,\qquad
W(h)=\sum_{\substack{p>Z\\p\mid h}}\frac1p.
\]
Put \(C=\log X\), \(C_+=(25/36)2^{75}\). Throughout
\[
2^{2^{75}}\le X\le \exp(2C_+)
\]
the literal displacement satisfies \(|h|\le X/2\), hence \(W(h)\le C/(Z\log Z)\). This gives \(W(h)+1/Z<1/11\). The exponential bound is consequently at most \(\tfrac{11}{10}(W(h)+1/Z)\).

The main saving is in the average of \(W\). The staged two-base collision bound and reciprocal order-packing estimate give
\[
\sum_{p>Z}\frac{\rho(p)}p
 <\frac{14 Z^{-3/4}}{\log Z}+\frac2Z .
\]
Here \(\rho(p)\) is the actual complete-orbit collision probability. To obtain the bound, integrate the two order terms against \((3/2)u^{-5/2}\), using the packing bound for \(\sum_{p>Z,\ \operatorname{ord}_p(a)\le u}(p-1)^{-1}\). The integral contributes \(\pi\sqrt2 D_a^{3/4}\) for each packing constant \(D_a\). The \(p^{-1}\) term in \(\rho(p)\) costs at most \(2/Z\). This calculation pays for the outer-prime block directly, without multiplying each prime by an unrestricted cofactor sum. N1 two-base collision and order-packing estimates

For \(Z<p\le C^2\), replace \(\rho(p)\) by the literal finite-prefix collision. The exact cyclic remainder and Young’s inequality bound it by \((101/100)\rho(p)+101\cdot50/(9C)\). Sum the second term with \(\sum_{p\le C^2}1/p\le1+2\log C\). For \(p>C^2\) and each nonzero \(h\), the product of its distinct prime divisors gives \(\sum_{p>C^2,\ p\mid h}1/p\le1/C\). The resulting bound on \(\mathbb E_{s,t}[{\bf1}_{s\ne t}W(s-t)]\) is \(9.866\times10^{-18}\).

Equal numerical labels have probability at most \(3/(L_3L_5)\): for each pair of positive exponent differences, the \(3\)- and \(5\)-valuations determine the two starting exponents. For \(h=0\) the absolute primitive kernels sum to \(1/p\) at each prime. Their full product costs at most \(\prod_{p\le T_0}(1-1/p)^{-1}<2\log T_0\). This includes all equal-label pairs, not just identical exponent indices.

The following rational replay checks the finite upper bounds. The prime cutoff \(T_0\) is used only symbolically.

Run `python3 verify.py` for the exact rational constants.

As a finite native check, at \(X=10^6\) the literal rectangle has lengths \(12,8\). With base modulus \(1512\) and target \(179\bmod1512\), the conditional energy of the mixed \(11^2\cdot13\) component is exactly \(42971/3571131564\), before multiplying by the low-history weight on that cell. Thus the block can have positive energy. Its aggregate ceiling is the obstruction.

For the stated allocation, an adequate refund has to reach conductors with other cofactors, such as retained factors above \(10^6\), or omitted depths at primes \(\le Z\). The upper bound holds even if the tested block is granted free physical endpoint transfer. It neither certifies \(s=75\) nor rules out a different allocation. No GitHub changes were made.
