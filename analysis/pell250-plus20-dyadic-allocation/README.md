# A valuation barrier on dyadic shared-coordinate allocations for +20

**For \(+20\), a common-coordinate construction on the frozen Pell-250 orbit is obstructed unless the index lies in one class modulo \(2^{99}\).** This applies to the chart that redistributes powers of two between the two Pell coordinates. The first redistribution that passes both 3 and 7 is \(2^{105}\). I verified those two local passes on a literal frozen index, but obtained no tenth norm.

The scope is distinct from the earlier results. [#214](https://github.com/Samsen879/a303656/pull/214) concerns low-degree polynomial identities. [#547](https://github.com/Samsen879/a303656/pull/547) concerns uniform fixed-cover identities on the separate eight-positive Pell-5 progression. [#551](https://github.com/Samsen879/a303656/pull/551) changes the torus and retains seven positives. The obstruction here applies to integer coordinate allocations at individual points of [#213](https://github.com/Samsen879/a303656/pull/213).

### The divisor chart

Write \(y+w\sqrt{250}=\beta^{R+Mk}\), \(Z=2yw\), and \(t=500Z^4+180Z^2\), using the original \(R,M,\beta\). Then
\[
t+20=20F_+F_-,\qquad F_\pm=5Z^2+1\pm Z.
\]
The factors are odd and coprime, since their difference is \(2Z\) and each is \(1\bmod Z\). Consequently \(t+20\) is a two-square norm exactly when both factors are two-square norms.

If the two representations share an integer coordinate \(a\), the other coordinates have the same parity and can be written \(U+V,U-V\). The complete integer test **within that chart** is
\[
UV=yw,\qquad a^2=20y^2w^2+1-U^2-V^2.
\]
Take the dyadic allocation \(U=2^j y,\ V=w/2^j\). Since \(y\) is odd, the admissible exponents are \(0\le j\le v_2(w)\). Put \(h=4^j-1\). The required square is
\[
a^2=-h+w^2\bigl(20y^2-250\cdot4^j-4^{-j}\bigr).
\]

### Exact obstruction at 3 and 7

The frozen orbit gives \(v_3(w)=3\) and \(7^2\mid w\). The bracket is \(3\bmod9\), using \(y^2=1+250w^2\) and \(h\equiv0\bmod3\). The second term therefore has valuation exactly 7 at 3 and at least 4 at 7. In particular \(j=0\) gives an odd valuation at 3. The canonical allocation is even excluded over \(\mathbb Q_3\) for nonzero \(w\): it would require \((a/w)^2-5000w^2=-231\), impossible by parity of valuations because \(5000\) is a nonsquare unit at 3.

For \(1\le j\le105\), the first term decides the 3-adic square test. The binomial expansion gives
\[
v_3(h)=1+v_3(j),\qquad h/3^{v_3(h)}\equiv j/3^{v_3(j)}\pmod3.
\]
A pass therefore requires \(3\mid j\). For such \(j\), expanding \((4^3)^{j/3}=64^{j/3}\) gives
\[
v_7(h)=1+v_7(j),\qquad h/7^{v_7(h)}\equiv3j/7^{v_7(j)}\pmod7.
\]
At this height \(v_7(h)<4\), so a pass requires \(v_7(j)=1\). Among the multiples of 21 through 105, the 3-adic test leaves 42 and 105. At 7 the normalized units of \(-h\) are respectively 3 and 4, so **105 is the first joint pass**.

Since \(v_2(w)=1+v_2(R+Mk)\) and \(v_2(R)=v_2(M)=5\), any successful dyadic allocation requires
\[
k\equiv97609437682704055324309562771\pmod{2^{99}}.
\]
At that representative plus \(2^{99}\), \(v_2(w)=105\) exactly. For \(j=105\) the proposed square is \(9\bmod27\) and \(196\bmod343\), so it is a square at both places. The original index progression gives all 47 negative gates, including \(2t+73\equiv17108403\bmod4259^2\).

Two off-orbit controls mark the scope. At \(Z=1836\), \(U=3,V=306,a=4094\) give a true shared-coordinate witness. At \(Z=12\), the factors \(733=2^2+27^2\) and \(709=15^2+22^2\) give a true norm, and their complete coordinate sets are disjoint. Thus the shared-coordinate test leaves other \(+20\) representations open, even on excluded index classes.

Run `python3 verify.py`. It checks the exact dyadic cutoff, the literal frozen progression and all 47 negative rows, plus both off-orbit controls. Local square passes at 3 and 7 are not an integer norm or a tenth positive offset.
