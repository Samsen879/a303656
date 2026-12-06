The five-prime density is **\(185219030023/525546455040\)**, about **35.24313%**. I independently recovered the four-prime baseline \(8030773/22809600\). The gain is \(10194120929/28905055027200\), about **0.03527 percentage points**. These are exact densities for the stated vetoes in exponent rectangles as both sides tend to infinity. The original work in PRs #2616 and #2656 certifies a particular residue class. [Four-prime baseline](https://github.com/Samsen879/a303656/pull/2613/files) · [Original coupled cover](https://github.com/Samsen879/a303656/pull/2616/files) · [Lean verification](https://github.com/Samsen879/a303656/pull/2656)

### Coupling and lifts

Put \(p=199,\ q=6367,\ L=42333984\) and write \((j,n)=(j_0+Lr,n_0+Ls)\). The complete \(q\)-root labels for \(549j+n\bmod6368\) are \(671,2513,3855,5697\). Their residues modulo \(32\) are distinct. Completeness follows because the two possible \(z\)-values are \(6353,523\), and \(25\cdot523\) is a nonsquare modulo \(q\). The first value allows at most four norm-one pairs \((x,y)\), all realized by the four labels.

On a \(p\)-root base cell, \(Q/p\bmod p\) is affine in \(r,s\), with row a nonzero multiple of \((17,37)\). This follows from \(A^{99}\equiv1+45p\sqrt{10}\), \(B^{99}\equiv1+16p\sqrt{10}\pmod{p^2}\), and \(L/99\). On an eligible \(q\)-base cell, hitting its unique root label modulo \(6368=32p\) imposes an affine equation modulo \(p\) with row \((549,1)\). The determinant is \(17-37\cdot549\equiv2\pmod p\).

**Affine-rank lemma.** On a fixed base cell, \(k\) affine reads of rank \(k\) in the free first digits are jointly uniform. Once those digits are fixed, subsequent valuation conditions at distinct physical primes factor by coordinatewise CRT if each has a unit lifting derivative. A unit derivative gives one continuation per successive digit, so the tail beyond depth \(a\) decays geometrically. Counting finite truncations first and then letting \(a\to\infty\) gives the valuation-parity densities for any sequence of rectangles with both sides growing.

Here the tangent derivative is \(2xy(200z+36)/25\), a unit at every root for \(47,p,q\). In particular,
\[
B^{6368}\equiv1+1307q\sqrt{10},\qquad
B^{Lp}\equiv1+5203q\sqrt{10}\pmod{q^2}.
\]
The second step preserves the first \(p\)-digits. Binomial lifting preserves the unit coefficient at every higher level. Thus on a \(p\)-root base cell the odd-valuation probability is \(p/(p+1)\). On an eligible \(q\)-base cell the probability is \(q/[p(q+1)]\), including the \(1/p\) cost of hitting the full label. When both are eligible, the two probabilities multiply. The \(47\)-lift uses its own CRT digits.

The fixed-\(j\) controls show why both free digits matter. At base \((3,178)\), the two first-digit equations are \(150+81r-11s=0\) and \(549r+s=45\bmod199\). At \(r=62\) both select \(s=36\), giving \((v_{199},v_{6367})=(2,1)\). At \(r=0\) they select \(86\) and \(45\), respectively, and \((0,86)\) gives \((2,0)\).

### Exact count and replay

The \(11\) and \(23\) root cells have valuation exactly one, since \(625Q=x^4+88x^2+3036\) and \(x=0\bmod\ell\) there. For the dual \(\sqrt{11}\)-norm formulation, \(23,47,199,6367\) are inert. At the ramified prime \(11\), \(100Q=(100z+18)^2+176\) gives leading residue \(100Q/11\equiv16\bmod11\). A norm \(U^2-11V^2\) of valuation one has a negative-square leading residue, which excludes this case too.

Over the \(96^2\) base cells, the \(199\)-root fraction is \(2/33\) when \(3\nmid n\) and zero otherwise. Indeed \(45j+n\bmod99\) is uniform over the 33 labels of its fixed residue modulo \(3\), and two labels in each nonzero class are roots. The exact average four-gate survival weight restricted to eligible \(q\)-cells is \(1601087/22809600\). Multiplying that weight by \(q/[p(q+1)]\) gives the gain.


The attached exact Python replay checks the five-prime calculation. No eight-prime conclusion is made here.
