**The \(5/10/25\) family extends to a quartic family with four simultaneous integer norms at offsets \(5,10,20,25\).** It keeps the same witnesses for all 47 negative requirements and the exact residue \(2t+73\equiv4259\cdot4017\bmod4259^2\). On this quartic, these are exactly the offsets in \(0,\ldots,29\) that admit rational-function two-square identities.

### Nonlinear lift with the same CRT class

Start with \(t=5(n^2-1)\) and the certified class \(n\equiv n_0\bmod L\) from the three-positive family. The extra identity comes from
\[
n=\frac{a^2+d^2-3}{2d},\qquad n^2+3=(n-d)^2+a^2.
\]
If \(a,d,n\) are integers, multiplying the latter norm by \(5\) gives integer coordinates for \(t+20\).

Here is a factorization-free way to impose integrality and keep every generated parameter in the **old CRT class**. Put \(Q=2L\). At each prime power dividing \(Q\), choose residues \(a,d\), with \(d\) a unit, such that
\[
(n_0-d)^2+a^2=n_0^2+3.
\]
At 2 use \(a=34,d=1\bmod256\). At the six small guard primes use \(a=2,d=1\). At each of the 24 other primes, \(n_0^2+3\) is a unit. Its norm circle has \(p+1\) points modulo \(p\), so one can choose the first coordinate different from both \(0\) and \(n_0\) and lift it modulo \(p^2\). This gives a unit \(d\).

Next realize the resulting class of \(d\) by \(d=u^2-3v^2\) with \(\gcd(u,v)=1\). At 2 and the small guards use \((u,v)=(1,0)\). At the other primes, the split or nonsplit norm map gives the desired unit, with a unit first coordinate for lifting. CRT gives a primitive pair modulo \(Q\). To lift it globally, fix a nonzero \(v\) in its class and require \(u\equiv1\) modulo the part of \(|v|\) coprime to \(Q\). Taking \(u>2v>0\) gives \(d>0\), with \(\gcd(v,d)=\gcd(d,Q)=1\).

Now impose \(a\equiv u/v\bmod d\) and the chosen \(a\bmod Q\). The first makes \(a^2\equiv3\bmod d\); the second makes the numerator even and congruent to \(2dn_0\bmod 2L\). Thus every \(a=a_*+Qd\,j\) gives an integer \(n\equiv n_0\bmod L\). The three old identities and all negative certificates persist. The fourth coordinates are
\[
\bigl(n-d-2a,\ 2(n-d)+a\bigr).
\]
The replay constructs a 365-digit \(d\) without factoring it. The targets are quartic in \(j\) and have \(v_2(t)=7\), so they are outside the integral Pell polynomial. The old quadratic in \(n\) cannot supply offset 20 by rational functions, since its determinant is \(5\cdot15=75\).

### Exact limit on this quartic

Write \(S=d^2-3\). Up to the Gaussian norm factor \(5/(4d^2)\), the offset polynomial is
\[
P_o(a)=(a^2+S)^2+\frac{4d^2(o-5)}5.
\]
If a monic quartic is a Gaussian norm of rational functions, it is the norm of a monic quadratic in \(\mathbb Q(i)[a]\). This follows by assigning its conjugate irreducible factors in pairs and halving the multiplicities of the fixed factors.

Write that monic quadratic as \(a^2+iz\,a+u+iv\) with \(z,u,v\in\mathbb Q\). Comparing coefficients gives \(zv=0\).

- If \(z=0\), the constant \(4d^2(o-5)/5\) must be a rational square. In \(0\le o\le29\) this gives \(5,10,25\).
- If \(v=0\), then \(u^2=S^2+4d^2(o-5)/5\). Multiplying by 25 gives
  \[
  (5d^2+2o-25)^2+225-(2o-25)^2.
  \]
  For \(d\ge11\), the last term in absolute value is smaller than the gap to either adjacent square. It must vanish, giving \(o=5,20\).

The four explicit identities attain the whole list. This classifies rational-function identities on this quartic, including its affine reparameterizations. It leaves isolated integer values, further nonlinear substitutions, and the frozen Pell problem open.


### Replay

Run `python replay.py` with Python 3.8+. The 47 witness conditions persist across the parameter progression by the displayed congruences. The four-offset classification is for rational-function identities on this fixed quartic, not isolated integers or further covers.
