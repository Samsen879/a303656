**The only integral trace is \(Z=0\).** More strongly, every nonzero rational solution of
\[
A^2=1+125Z^2,\qquad B^2=1+250Z^2
\]
gives nonintegral \(Z\) and nonintegral \(t=500Z^4+180Z^2\). This closes the integer question for this common-trace model, with or without the frozen condition \(v_7(t)\ge4\). The proof uses neither a height bound nor a Mordell–Weil generator.

The frozen condition forces the double coset **after a rational 2-torsion translation**. It does not force the original point to be a double. For example, \([2]P+(0,0)\) has \(x=7200/2401\), which is not a rational square, and has the same \(t\) as \([2]P\), with \(v_7(t)=4\).

### 1. Normalize the two square-class branches

For \(Z\ne0\), put
\[
s=\frac{5Z}{A+1},\qquad v=B(1-5s^2),\qquad
x=\frac{v+1}{2s^2}+\frac{15}{2},\qquad y=\frac{x}{s}.
\]
Then \(v^2=25s^4+30s^2+1\), so \(s^2(x-5)(x-10)=x\). This gives a point on \(E:y^2=x(x-5)(x-10)\), with \(x\notin\{0,5,10\}\) and
\[
Z=\frac{2y}{5V(x)},\qquad V(x)=x^2-20x+50.
\]

For \(a=0,5,10\), translation by \(T_a=(a,0)\) sends
\[
(x,y)\longmapsto
\left(a+\frac{\beta}{x-a},-\frac{\beta y}{(x-a)^2}\right),
\qquad \beta=\prod_{b\ne a}(a-b).
\]
Direct substitution gives \(V(x(T_a+Q))(x-a)^2=V(a)V(x(Q))\). Thus translation changes \(Z\) by the signs \(-,-,+\), respectively, and preserves \(t\).

The square class of \(x\) is one of \(1,2,5,10\). Indeed \(x>0\), its negative valuations are even by the monic cubic equation, and its positive valuations outside 2 and 5 are even because \(x-5,x-10\) are then units. The three translations multiply the square class of \(x\) by \(2,5,10\), respectively. For example, at \(a=5\), the new \(x\) divided by the old \(x\) is \(5((x-10)/y)^2\). We may therefore arrange that \(x\) is a rational square while preserving \(Z^2\).

In this normalization \((x-5)(x-10)\) is a square. At every prime other than 5, the two factors have even valuations: if \(x\) has a pole both inherit its even valuation, and otherwise at most one factor can vanish modulo the prime. At 5, positive valuation of \(x\) would be at least two and
\[
\frac{(x-5)(x-10)}{25}\equiv2\pmod5,
\]
which is impossible for a square. Thus both factors have even valuations at 5 as well. The normalized square classes of \((x,x-5,x-10)\) are exactly
\[
(1,1,1)\quad\text{or}\quad(1,-1,-1).
\]

These are the cosets of \(O\) and \(P=(1,6)\) modulo \(2E(\mathbb Q)\). For the usual square-class maps \(x-a\), use the value \(\prod_{b\ne a}(a-b)\) at \(T_a\) and \(1\) at \(O\). Evaluating the cubic of intersection with a line at \(a\) proves multiplicativity, including the exceptional value by dividing out \(X-a\) first. The common kernel is \(2E(\mathbb Q)\). Explicitly, if \(r_i^2=x-a_i\) and \(r_1r_2r_3=-y\), a half has coordinates \((x+M,-y-SM)\), where \(S=\sum r_i\) and \(M=\sum_{i<j}r_ir_j\). The line \(L(X)=-y-S(X-x)\) satisfies
\[
X(X-5)(X-10)-L(X)^2=(X-x-M)^2(X-x),
\]
as is seen by checking the two monic cubics at \(a_i=0,5,10\). This proves the halving claim. The four translates of each branch account for all eight cosets. [Bekker and Zarhin, *Division by 2 of rational points on elliptic curves*](https://doi.org/10.1090/spmj/1512)

In the normalized negative branch \((1,-1,-1)\), \(x\) cannot have a pole at 7. Otherwise \((x-5)/x\equiv1\bmod7\) would be a square in \(\mathbb Q_7\), contrary to its class \(-1\). For integral \(x\) at 7, the three square-class residue conditions force \(x\equiv1\bmod7\). Consequently \(Z\equiv\pm2\bmod7\) and \(t\equiv5\bmod7\). This is why the frozen condition selects the normalized double branch.

### 2. Exclude integer traces on both branches

Write the normalized point as \(x=m/d^2,\ y=k/d^3\), with \(\gcd(m,d)=1\) and \(d>0\). Here \(m\) is a square and \(5\nmid m\). Put
\[
C=m^2-20md^2+50d^4,\qquad Z=\frac{2kd}{5C}.
\]

In the all-square branch the simultaneous residues of \(x,x-5,x-10\) modulo 8 exclude integral \(x\) at 2. Hence \(d\) is even, \(m\) odd, and \(C\equiv1\bmod8\).

In the negative branch, a pole at 2 would give even \(d\) and odd square \(m\). Then the numerator \(m-5d^2\) of \(x-5\) would be \(1\) or \(5\bmod8\), whereas a negative odd square is \(7\bmod8\). Thus \(d\) is odd. The three residue conditions now force \(x\equiv1\bmod8\), so \(m\) is odd and \(C\equiv7\bmod8\).

In either branch \(\gcd(C,10d)=1\). A prime dividing \(C\) and \(k\) would, by
\[
k^2=m(m-5d^2)(m-10d^2),
\]
force \(V(m/d^2)=0\) modulo that prime at one of \(0,5,10\). The values there are \(50,-25,-50\), so such a prime would divide 10, a contradiction. Hence **every prime of \(C\) survives in the reduced denominator of \(Z\)**.

- **Negative branch.** Since \(m\) is a square prime to 5, \(C\equiv m^2\equiv1\bmod5\). Together with \(C\equiv7\bmod8\), this excludes both \(C=1\) and \(C=-1\).
- **Double branch.** The only possible unit is \(C=1\), which gives \(U^2-50d^4=1\), \(U=|m-10d^2|\). Write \(d=2b\). The adjacent coprime halves of \(U\pm1\) have product \(200b^4\). If the odd half contains 5, the even half is \(8w^4\), prime to 5 and congruent to \(3\bmod5\), impossible for a neighbor of a multiple of 5. Otherwise the odd half is \(a^4\) and the even half is \(200w^4\). Modulo 16, adjacency forces \(a^4-200w^4=1\). The coprime halves of \(a^2\pm1\) then have product \(2(5w^2)^2\), and the even half \((a^2-1)/2\) must be twice a square. This would give \(a^2-4j^2=1\) with \(j>0\), impossible by factoring.

Thus \(|C|>1\) in both branches. At any prime \(\ell\mid C\), the leading term of \(t\) dominates and gives \(v_\ell(t)=-4v_\ell(C)<0\), since \(\ell\nmid10\). The same applies to \(2t+e\) for any integer \(e\). Translation preserves this conclusion. At \(Z=0\) the only triples are \((0,\pm1,\pm1)\), with \(t=0\). The result makes no claim about other H91 models.



## Replay

Run `python integral_trace_veto.py`. The proof classifies integrality for the exact stated common-trace model only.
