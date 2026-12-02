**The normalized \(h=181\) family has an effectively excluded strip of growing width.** If \(D=362r^2\), then no integer reconstruction exists in
\[
1\le 181r-20Z\le (Z/100000)^{1/3}.
\]
The strip contains a candidate at every point of an explicit protected H91 suborbit. Those candidates pass the square test over \(\mathbb Z_2,\mathbb Z_5,\mathbb Z_{11}\), and \(\mathbb Z_{181}\). The exclusion comes from the real size of the square, with no prime sweep.

The reconstruction correction is \(g^2\zeta=(X^2+11D^2)/4\). Indeed, with \(X=g(2V+B)\) and \(gB=D\), the identity follows from \(4\zeta=(2V+B)^2+11B^2\). Taking norms still gives \(N(\zeta)=25W\).

### Why this slope and why the strip is empty

The normalized real norm descent requires
\[
C^2=F(Z,r)=44h^2r^4+400hZ^2r^2+72hr^2-16,\qquad C=10v.
\]
There is an exact rule for choosing rational slopes \(r\sim aZ/d\) at which the leading coefficient is a rational square. For coprime positive \(a,d\) and an allowed squarefree \(h\), the rule is
\[
d=hd_0,\qquad w^2=100h d_0^2+11a^2
\]
for an integer \(w\). In fact, the leading coefficient is a square exactly when \(h(100d^2+11ha^2)\) is a square. At any prime dividing \(h\) but not \(d\), its valuation would be one. Dividing out \(h^2\) gives the rule. In particular every prime dividing \(h\) must split in \(\mathbb Q(\sqrt{11})\) for such a slope to exist. For \(h=181=15^2-11\cdot2^2\), the choice is \((a,d,w)=(20,181,150)\).

Put \(j=181r-20Z\). Direct expansion gives \(F=S^2+E\), where
\[
S=\frac{6000}{181}Z^2+\frac{1076}{543}jZ+
       \frac{2(6941j^2+733050)}{610875},
\]
\[
E=\left(\frac{176j^3}{10125}+\frac{32j}{5}\right)Z+
       \frac{9416j^4}{11390625}+\frac{1624j^2}{5625}-\frac{544}{25}.
\]
For \(j\ge1\) and \(Z\ge100000j^3\), these formulas give \(0<E<10j^3 Z<2S/610875\). Since \(S\) belongs to \((1/610875)\mathbb Z\), the square root lies strictly between \(S\) and the next point of that lattice. Thus \(F\) is not an integer square.

### Protected control and replay

Use the frozen \(K,T\) and take \(k=K+5Tn\) for \(n\ge0\). For \(j=16759\), \(r=(20Z+j)/181\) is a positive odd integer with \(r\equiv4\pmod5\), so \(D\equiv2\pmod{40}\). The exact residues of \(F/100\) modulo \(8,5,11,181\) are \(1,1,3,65\). These are unit square residues, so they lift at the four respective primes. Yet the strip proof excludes every one of these candidates over the integers. The frozen \(K+Tn\) protections apply on this suborbit, including \(e73\). I reran the separate nine-positive and 47-negative verifier as well. [Frozen orbit and protection verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

The same \(h\) has an exact off-orbit positive control outside the strip. At \(Z=115092,\ r=1,\ v=3096809\), the corrected gcd reconstruction with \(g=19+i\) gives \((-249554927749,159539423112)\).

Run the following beside the pinned orbit verifier. Its SHA256 is `ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd`.

See `check.py`.

The theorem excludes a range of multipliers \(r\) for \(h=181\). Multipliers outside the strip and other squareclasses remain open on the protected orbit. No tenth protected witness was established.

In the square-slope splitting necessity, an allowed h is odd and has only Gaussian split prime factors, so 2 and the ramified prime 11 are excluded. Root independently replayed the literal protected modular controls and verified the entire polynomial identity on an exact grid exceeding its degree.
