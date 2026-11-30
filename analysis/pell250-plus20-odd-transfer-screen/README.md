# Reusable odd-transfer local tests and a sharp Pell-250 exclusion

**The odd transfers give an exact obstruction on an infinite subprogression of #213.** For \(k\equiv172\bmod264952226\), every transfer with \(d<383\) that splits the six protected odd primes between the two coordinates fails. The sharp control uses \(d=127\). It passes at 2, at 127, and at all six protected primes, then fails at 4259 while the original \(e=73\) gate holds exactly. [Frozen Pell-250 progression](https://github.com/Samsen879/a303656/pull/213)

### The transfer and its local test

Write \(y+w\sqrt{250}=\beta^{R+Mk}\), \(Z=2yw\), and \(t(Z)=500Z^4+180Z^2\). The common-coordinate chart for \(t+20\) asks for
\[
5Z^2+1\pm Z=a^2+(U\pm V)^2,\qquad
U=Ay/d,\quad V=dw/A .
\]
Take coprime positive odd \(A,d\) with \(A\mid w\) and \(d\mid y\). These divisibilities give integer \(U,V\), and \(UV=yw\). The required square obeys
\[
d^2a^2=\Delta+w^2 C,\qquad
\Delta=d^2-A^2,\qquad C=20d^2y^2-250A^2-d^4/A^2 .
\]

This gives a reusable 2-adic test. For \(s=v_2(w)\), the correction \(w^2C\) is \(2^{2s}\) times a unit congruent to 1 modulo 8. If \(v=v_2(\Delta)<2s\), the test is exactly
\[
v\ \text{even},\qquad \Delta/2^v+2^{2s-v}\equiv1\pmod8.
\]
For \(v>2s\), the test passes exactly when \(v\ge2s+3\), including \(\Delta=0\). At equality one must test the square class after adding the two normalized terms. At an odd prime, if \(U,V\) are both divisible by that prime, the required square is \(1\) modulo the prime and lifts.

### Why the small denominators are exactly \(1,127\)

For even \(k\), \(v_2(R+Mk)=5\) and \(v_2(w)=6\). If an odd prime \(p\) divides \(y\), it is coprime to 10 and \(\beta^{2(R+Mk)}=-1\bmod p\) in the quadratic algebra. Hence \(v_2(\operatorname{ord}_p\beta)=7\).

Use \(\beta=(3+\sqrt{10})^{10}\). At a split prime the component is a square, so \(p\equiv1\bmod256\). At an inert prime \(3+\sqrt{10}\) has norm \(-1\), giving \(v_2(\operatorname{ord}_p\beta)=v_2(p+1)\) and hence \(p\equiv127\bmod256\). The only possibilities below 383 are 127 and 257, and 257 is inert, so it cannot occupy the split class. Moreover \(\beta^{32}\equiv(0,64)\bmod127\) and \(R\equiv M\equiv96\bmod128\), so 127 really divides \(y\) at every even \(k\).

At depth two, for \(k=2b\),
\[
(-1)^b y/127\equiv51+57b\pmod{127}.
\]
Thus \(127^2\mid y\) precisely at \(k\equiv172\bmod254\) among the even indices. The pure denominator transfer \(A=1,d=127\) already fails at 2: \(\Delta=2^8\cdot63\) has normalized unit 7 modulo 8.

### An exactly exhausted family

Let \(S=\{3,7,11,19,23,31\}\). At every \(k\equiv172\bmod264952226\), one has \(127^2\mid y\), \(v_3(w)=3\), and \(v_p(w)=2\) for the other five primes of \(S\). If \(A\) is supported on \(S\) and \(0<v_p(A)<v_p(w)\) for every \(p\in S\), then the only choices are
\[
A_0=3129357,\qquad A_1=9388071=3A_0.
\]
The four possibilities with \(d<383\) are all excluded:

| Numerator | Denominator | Exact obstruction |
|---|---:|---|
| \(A_0\) | 1 or 127 | \(v_2(d^2a^2)=3\) |
| \(A_1\) | 1 | Required \(a^2\equiv1563\bmod2467\), a nonsquare |
| \(A_1\) | 127 | Required \(a^2\equiv2232\bmod4259\), a nonsquare |

For \(A_1,d=127\), the 2-adic profile is valuation 4 with unit 1 modulo 8. At every prime of \(S\cup\{127\}\), both \(U,V\) are divisible by the prime, so the square test passes. The obstruction at 4259 is fixed on the original orbit, where \(2t+73\equiv17108403\bmod4259^2\). The companion \(d=1\) passes the square test at 4259 but fails at 2467. This classifies the stated divisor family. Other shared-coordinate allocations and the full two-square status of \(t+20\) remain open.

Run `python3 verify.py`. The full local control includes the 127-affine lift and all original negative rows. It excludes the stated supported four allocations on the infinite subprogression, not all shared-coordinate solutions or the +20 norm itself.
