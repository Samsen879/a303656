**The four \(-71\) forms give an exact primitive-core certificate in both directions.** They also force an explicit, arbitrarily large common divisor of the form coordinates on named protected subprogressions. The remaining gap is finding a modular square root on the residual odd part. No protected \(+2\) witness was found.

### What the form certificate requires

Put \(N=t+2\) and \(S=Y^2+44\). For any \(d>0\) with \(d^2\mid N\), set \(n=N/d^2=2w\). A voucher in one of the four forms with **coordinate gcd exactly \(d\)** exists if and only if
\[
r^2\equiv-1\pmod w
\]
has a solution.

The forward map is the previous Gaussian recovery formula. For the reverse map, \(S^2\equiv25\cdot71\pmod w\), so \(Sr/5\) is a square root of \(-71\bmod w\). Lift it by CRT to a coefficient \(b\equiv1\pmod8\). Then
\[
\left(n,b,\frac{b^2+71}{4n}\right)
\]
is an integral positive definite form of discriminant \(-71\), with primitive voucher \((1,0)\) for \(n\). Integral basis reduction carries this voucher to one of the four reduced forms. Multiplying the coordinates by \(d\) finishes the construction. These conversions require no factorization of \(N\).

This also identifies exactly what a voucher must absorb into its gcd. If \(N\) is a norm, the gcd contains \(p^{v_p(N)/2}\) for every \(p\equiv3\bmod4\) dividing \(N\). After these factors have been removed, the odd primitive core must admit the modular square root. The form list alone does not supply that root.

### A forced divisor on the actual frozen progression

On the existing \(1319\) branch \(k=52+659j\), the normalized derivative of the scaled norm \(125N\) is \(182\bmod1319\). Successive lifts give the first three digits \(1002,1021,593\). At
\[
k\equiv680764116918\pmod{1994640334162739}
\]
the raw norm has **exact valuation four**:
\[
N\equiv496\cdot1319^4\pmod{1319^5}.
\]
Every voucher therefore has both coordinates divisible by \(1319^2=1739761\). Dividing by this known square factor shrinks the coordinate search by \(1739761\) without factoring \(N\). The same simple-root lift gives a protected class with exact valuation \(2h\) for every \(h\ge1\), forcing a coordinate divisor \(1319^h\). It leaves the modular-root problem on the remaining odd core open.

The replay converts an off-orbit Gaussian voucher back to the reduced form \((2,1,9)\) with coordinates \((1721819,-11995280)\), gcd \(11\), and checks the round trip up to conjugation. I also reran the complete 47-negative verifier on the unchanged progression. The standalone code checks the exact \(e=73\) residue on the new class. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The exact prescribed gcd criterion is equivalent to finding the square root on the odd core, not a way to conjure it. The forced divisor holds for every claimed voucher on the exact protected valuation classes.
