**Changing the starting index or period on the old Pell model cannot evade the four small-prime tests. Changing the torus can.** I constructed a distinct integral Pell progression that removes all four named valuation obstructions, preserves the original 47 negative gates and the exact \(e=73\) residue, and has seven proved positive offsets \(\{0,5,16,17,18,26,29\}\). The construction leaves \(+4\) and the four candidate offsets uncertified on the new progression.

### A criterion for changing the phase or the torus

Write the effective conic as \(Y^2=1+\lambda Z^2\), with \(t(Z)=500Z^4+180Z^2\). At an odd prime \(p\nmid10\) where the torus has good reduction, let \(U\bmod p^2\) be a witness with \(v_p(t(U)+e)=1\). For a translated power chart \(u=Bv^{2^j}\), it suffices to check whether \(U/B\bmod p\) belongs to the image of the \(2^j\)-power map. A root modulo \(p\) lifts modulo \(p^2\) because the reduction kernel has order \(p\). Rational conic parameters in the resulting class supply valuation-one witnesses while avoiding any finitely many poles.

For the old model \(\lambda=125\), the four tests use \(p=11,31,179\). At all three primes, \(5\) is square and \(p\equiv3\bmod4\). The split torus modulo \(p^2\) has order \(p(p-1)\), with 2-part exactly 2. Thus one of \(U/B\) and \(-U/B\) lies in its odd-order subgroup, for **every integral base phase \(B\)**. The sign changes \(Z\) to \(-Z\) and preserves \(t\). Hence all four tests survive every such phase change and every \(2\)-power chart. The odd-degree norm descent from the preceding result extends this to all power degrees with an integral base point.

For a different \(\lambda\) that is a \(p\)-unit, a stronger escape is available. If every root of \(t(z)+e=0\bmod p\) has \(1+\lambda z^2\) nonsquare modulo \(p\), there is no positive valuation anywhere on the conic at that prime. At a pole of \(Z\) the valuation is \(4v_p(Z)\), so it is even. The new progression uses:

| \(p\) | Offsets tested | \(\lambda\bmod p\) | Values of \(1+\lambda z^2\bmod p\) at the tested roots |
|---:|---|---:|---|
| 11 | 2, 10 | 1 | 2, 10 |
| 31 | 9 | 17 | 13, 30 |
| 179 | 25 | 97 | 104, 128 |

All entries in the last column are nonsquares. At 31, \(17\) is nonsquare and \(5\) is square, so the new torus has a different quadratic field from the old one.

### Integral construction retaining \(+16\)

The key is to first construct one integral point
\[
a^2+b^2=1+5z^2
\]
with the old \(z\)-residues at the gate primes and with \((a^2-1)/z^2\) in the three prescribed classes. Use the old \(z\) modulo \(p^2\), with precision \(p^3\) at 11 and 31, where \(v_p(z)=1\). At each of the three test primes, choose local roots
\[
a^2=1+\lambda_p z^2,\qquad b=z\sqrt{5-\lambda_p}.
\]
The needed unit roots exist modulo \(p\) and lift. At the other gate primes the old \(+16\) factor already supplies local coordinates for \(1+5z^2\).

Here is the integral lift. Write
\[
E=5z-2a-b,\qquad \tau=a-2b.
\]
The equation is equivalent to \(10Ez=E^2+\tau^2-5\). In each odd local row choose signs of \(a,b\) so \(E\) is a unit. If both coordinates vanish modulo \(p\), then \(z\) is a unit and \(E=5z\bmod p\) already works. Choose \(u,v\) locally with \(u^2-5v^2=E\); the norm on units is surjective modulo \(p\) and a unit derivative gives the required lift. At modulus 200 use \(E=-1,\tau=-2,(u,v)=(2,1)\).

Combine those residues modulo \(Q\). Make \(v>0\), choose \(u\) coprime to \(v\) by requiring \(u\equiv1\) on the part of \(v\) coprime to \(Q\), and take \(u>3v\). Then \(E=u^2-5v^2>0\) is coprime to \(vQ\). Lift \(\tau\) by CRT with \(\tau\equiv u/v\bmod E\), so \(\tau^2\equiv5\bmod E\). The formulas
\[
z=\frac{E^2+\tau^2-5}{10E},\qquad
a=\frac{2(5z-E)+\tau}{5},\qquad
b=\frac{5z-E-2\tau}{5}
\]
are integral and recover the prescribed rows. The modulus 200 gives \(20\mid z\). Taking \(\tau\) sufficiently large in its class gives \(a>1\).

Now set \(D=a^2-1\) and
\[
Y_n+W_n\sqrt D=(a+\sqrt D)^n,\qquad Z_n=zW_n.
\]
Take \(n=1+Lk\), where \(L\) is the lcm of \(p^2(p^2-1)\) over the old odd gate primes. This exponent kills the unit modulo each \(p^2\): modulo \(p\), the split and field cases are killed by \(p^2-1\), and a factor \(p\) also kills any nilpotent part. A further factor \(p\) kills the kernel modulo \(p^2\). Thus \(W_n\equiv1\) at all gate moduli, preserving every old odd residue, including \(2t+73\equiv17108403\bmod4259^2\). The dyadic gates follow from \(20\mid Z_n\).

Finally,
\[
Y_n^2+(bW_n)^2=1+5Z_n^2,\qquad
t(Z_n)+16=4(1+5Z_n^2)(4+25Z_n^2).
\]
The product gives literal integer norm coordinates for \(+16\). The other six offsets retain their polynomial identities. The replay constructs a 3064-bit \(z\), checks all gates, and verifies that \(D/z^2\) has the three prescribed residues.



## Replay

Run `python new_torus.py`. Avoiding selected small-prime vetoes is not a positive norm result at any additional offset.
