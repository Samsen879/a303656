# A factorization-free finite +25 square test and Euclidean reconstruction

For the frozen \(+25\) problem, the auxiliary \(D\)-test reduces to **one integer square test followed by a Gaussian gcd**. On every even \(Z\), the square test forces \(v_2(D)=1\) and rules out every odd prime \(3\bmod4\) in \(D\). In particular, the previously considered squareclass \(D=5r^2\) is impossible throughout the frozen orbit. I obtained a finite reconstruction bound and verified two small positive controls. A protected tenth positive witness remains open.

### Exact finite test

Write \(t=500Z^4+180Z^2\) and \(A=50Z^2+9\). For any even integer \(Z\), \(t+25\) is a sum of two squares **if and only if** there is a \(D\) in the finite range
\[
2\le D\le
\left\lfloor\frac{\sqrt{400(A^2+44)}-2A}{11}\right\rfloor,
\qquad D\equiv2\pmod8,
\]
for which
\[
C^2=D(200Z^2+36+11D)-16
\]
is an integer square. The upper bound is the norm-one unit bound from the integer descent. The new part is that **no search over representations of \(D\)** is needed once the square test passes.

To see why, put \(N=200Z^2+36+11D\). If \(D\) were odd, \(DN-16\equiv7\bmod8\). An odd prime \(p\equiv3\bmod4\) dividing \(D\) would force \(C^2\equiv-16\bmod p\), which is impossible. Thus the odd part of \(D\) is \(1\bmod4\).

For the two-adic classification, \(v_2(C^2+16)\le5\). If \(v_2(D)\ge4\), then \(v_2(N)=2\). If \(v_2(D)=2\), then \(D\equiv4\bmod16\) and \(16\mid N\). Both cases contradict \(DN=C^2+16\). If \(v_2(D)=3\), then \(D/4\equiv2\bmod8\) and \(N/4\equiv7\bmod8\). The equation forces \(C/4\) odd, but dividing by 16 gives \(2\equiv6\bmod8\). The only remaining case is \(v_2(D)=1\), with \(v_2(N)=1\) and \(v_2(C)=1\).

### Integer reconstruction

In \(\mathbb Z[i]\), set \(X=4-iC\) and compute
\[
g=\frac{\gcd_{\mathbb Z[i]}(D,X)}{1+i}.
\]
This is an exact division. For each odd prime power \(p^a\mid D\), the prime splits, and only one Gaussian prime above \(p\) can divide \(X\), since \(X+\bar X=8\). The gcd therefore contributes exactly norm \(p^a\). At 2, the gcd has \(1+i\)-valuation two, so dividing by \(1+i\) gives \(N(g)=D\).

Write \(g=b-id\) and \(X/g=P+iQ\). Both factors have odd real and imaginary parts, since each has \(1+i\)-valuation one. They satisfy the four integer descent conditions:
\[
Pb+Qd=4,\quad P^2+Q^2-11(b^2+d^2)=200Z^2+36,\quad
P\equiv b,\ Q\equiv d\pmod2.
\]
Take \(a=(P-b)/2\), \(c=(Q-d)/2\), \(v=a+ic\), and \(w=b+id\). Then the Gaussian integer \(v^2+vw+3w^2\) has norm \(25W\), where \(W=(t+25)/5\). Dividing by a factor \(2+i\) or \(2-i\) gives the required norm \(t+25\). The reconstruction itself requires only Euclidean gcd and exact division.

### Exact controls and protected scope

| \(Z\) | \(D,C\) | Gaussian gcd after division | Reconstructed \(+25\) coordinates |
|---:|---|---|---|
| 4 | \(58,474\) | \(-3-7i\) | \(99,348\) |
| 12 | \(10,538\) | \(3-i\) | \(3163,624\), up to signs |

These small controls are off the frozen orbit. The second exercises the allowed squareclass \(10\), including the odd split prime 5. As a small negative, \(Z=2\) gives \(t+25=8745\) with \(v_3=1\), so the finite test has no square candidate.

I reran the pinned original verifier and got `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 replay also passed. The native \(e=73\) protection stays
\[
2t+73\equiv4259\cdot4017\pmod{4259^2}
\]
on the entire original progression, including every class where the \(D\)-test is applied. The test does not require a new Pell refinement. [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

The bound is still of order \(Z^2\). It gives a complete per-point certificate with integer reconstruction, but does not justify enumeration at the protected Pell heights.
Run `python -I -B verify.py`. Root independently implemented Gaussian gcd and both exact reconstructions, and excluded every bounded candidate for Z=2. Even-Z condition is essential; the test does not produce a protected tenth witness.
