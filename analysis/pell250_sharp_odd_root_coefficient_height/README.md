**The odd-core obstruction now has a sharp coefficient exponent.** Even if a formula \(r=A/B\) is chosen after seeing the protected index, its reduced coefficients must grow at least as the \(16\)th root of the core. For large prime cores, that exponent is attainable if the modular root is already known. This measures how much arithmetic information the coefficients must carry. It does not produce the missing root.

### Quantified obstruction

Write \(t+2=2d^2w\), and use the integral generator \(T=50Z\), so \(T^2=10(Y^2-1)\). Reduce \(A,B\) to the basis \(Y^iT^j\), \(0\le i<4,\ 0\le j<2\), with integer coefficients of magnitude at most \(H\). If \(B\) is a unit modulo \(w\) and \((A/B)^2=-1\bmod w\), then
\[
\boxed{w\le(2C)^8H^{16}},\qquad
C=105\cdot34441=3616305.
\]
If each of \(A,B\) has definite parity under \((Y,T)\mapsto(-Y,-T)\), the stronger bound is
\[
\boxed{w\le(2C)^4H^8}.
\]

The trace algebra is the degree-eight field defined by
\[
Y^4+88Y^2+161=0,\qquad T^2=10(Y^2-1).
\]
It has no \(i\): over \(\mathbb Q(\sqrt{71})\), the two radicands for \(Y,T\) have independent rational norm square classes \(161,10\). Thus \(A^2+B^2\) has nonzero integral norm, and evaluation modulo \(w\) forces \(w\) to divide it. At four embeddings, \(|Y|<2,\ |T|<6\), giving the evaluation bound \(105H\). At the other four, \(|Y|<10,\ |T|<30\), giving \(34441H\). Multiplying the bounds for \(A^2+B^2\) gives the exponent \(16\). In the parity case, \(A^2+B^2\) lies in the degree-four fixed subfield, with two embeddings of each size, giving the exponent \(8\).

### Sharpness with a supplied root

If \(w=p>C^8\) is prime and a root \(r\) is supplied, take \(H=\lfloor p^{1/16}\rfloor\). There are \((H+1)^{16}>p\) coefficient vectors in \([0,H]^{16}\). Two have the same value of \(A-rB\bmod p\), so their difference gives a formula of height at most \(H\). Its denominator cannot vanish: a nonzero polynomial of that height has field norm at most \(C^4H^8<p\). If the denominator polynomial were zero, the same argument would rule out the numerator. Hence the lower exponent is sharp in this setting. The collision search uses the supplied root as input.

At the actual protected index \(k=23\), the replay compresses the known partial root \(4553\bmod73^2\) to height one:
\[
4553\equiv
\frac{-Y^3-T-YT+Y^2T-Y^3T}{Y-1}\pmod{73^2}.
\]
The numerator and denominator evaluate to \(3515\) and \(4521\), respectively. That modulus is the exact \(73^2\) block of \(t+2\). The remaining odd core, and therefore the full protected norm, remain unresolved.

I reran the complete 47-negative verifier on the unchanged progression. The standalone replay checks the compression and the exact \(e=73\) residue. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The sharpness assertion uses an already supplied root at a large prime core; it is not an algorithm for finding that root. The actual protected control compresses only the previously established partial 73² block.
