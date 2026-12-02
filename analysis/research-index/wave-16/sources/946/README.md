# An exact empty bottom strip for the native three-label height window

All six literal marks retained. The first genuine H-remainder in the strip is vetoed at the same integer target by an exact inert prime in the h1-remainder. The next shell and the rest of the window remain outside the result.

**There is an exact empty height strip at the bottom of the native ordinary window.** Under the original six marks, no target with
\[
0<n-H<16G(103\cdot131\cdot151)^2\cdot32045
\]
has all three required two-square remainders. This applies to the complementary branch at every pole depth. The obstruction uses one inert prime on the first candidate whose \(H\)-remainder is a genuine norm. It needs no quotient lift or native digit extraction.

### Proof

Put \(Q=103\cdot131\cdot151\) and \(N=(n-H)/G\), as in the marked chart. If \(n-H\) is a sum of two squares, then \(N\) is a sum of two squares as well. Indeed \(G=72P^2\) has even valuation at every prime congruent to \(3\bmod4\).

The three zero marks at \(103,131,151\) force each coordinate of a representation of \(N\) to be divisible by \(Q\). The mark \(N\equiv16\bmod64\) forces both coordinates to be divisible by \(4\), by two successive applications of the square residues modulo \(4\). Therefore
\[
N=16Q^2\mu,\qquad \mu\ \text{a positive sum of two squares}.
\]
The remaining marks at \(64,27,127\) give, by CRT,
\[
\mu\equiv4613\pmod{13716}.
\]
Below \(32045\) the only positive possibilities are \(4613\) and \(18329\). The former has \(v_7(4613)=1\).

The second is a genuine comparison: **\(18329=52^2+125^2\)**, so \(N=(4Q\cdot52)^2+(4Q\cdot125)^2\) satisfies all six original marks and has actual integer coordinates. But for \(p=19427\), a prime congruent to \(3\bmod4\), modular exponentiation of the original labels gives
\[
\delta=\frac{H-h_1}{G}\equiv186188897\pmod{p^2},
\qquad
16Q^2\cdot18329+\delta\equiv p\cdot13773\pmod{p^2}.
\]
Thus \(n-h_1=G(N+\delta)\) has \(v_p=1\) and cannot be a sum of two squares. This is a failure at the **same target** whose \(H\)-remainder already passed all six marks.

The same prime excludes an exact class of heights farther into the ordinary window. If \(\mu=18329+19427j\), then \(n-h_1\) has valuation one at \(19427\) whenever \(j\not\equiv13535\bmod19427\). The exceptional lift is undecided by this check. No claim is made at the next shell \(\mu=32045\) or about the rest of the ordinary window.

### Standalone replay

