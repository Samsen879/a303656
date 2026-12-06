# Inert singular conic counts and an actual 823-adic index exclusion

**The frozen H91 \(+25\) target at \(k=42\) has no primitive square direction.** At the inert prime \(823\), its Gram determinant has valuation exactly one. The conic has a primitive solution modulo \(823\), but none modulo \(823^2\). On the same index progression, \(k=81412\) has determinant valuation exactly two and admits a primitive \(\mathbb Z_{823}\) solution. The latter is a local positive control. [Frozen #1400 plane and Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Exact singular lifting law

For the frozen form, put
\[
A=4Z^2+1,\qquad W=100Z^4+36Z^2+5,\qquad X=Aa-3Zb.
\]
The Gram determinant is \(W\), and
\[
A Q_Z(a,b)=X^2+Wb^2.
\]
Suppose \(p\equiv3\pmod4\) and \(p\mid W\). The identity \(W=(10Z^2+1)^2+4A\) shows that \(-A\) is a square modulo \(p\). In fact \(A\) is a unit. If \(A\) and \(W\) both vanished, \(4Z^2+1\) and \(10Z^2+1\) would both vanish, forcing \(p=3\). At \(p=3\), \(4Z^2+1\) is always nonzero. Thus \(A\) is a nonsquare unit at every inert prime under consideration.

The equation \(Q_Z(a,b)=H^2\) becomes \(X^2-AH^2=-Wb^2\). Reduction modulo \(p\) forces \(X=H=0\), so a primitive pair \((a,b)\) has \(b\) a unit. Normalize to \(b=1\). Anisotropy gives the exact valuation
\[
v_p(X^2-AH^2)=2\min(v_p(X),v_p(H)).
\]
It follows that **a primitive \(\mathbb Z_p\) solution exists exactly when \(d=v_p(W)\) is even**. For sufficiency, if \(d=2m\), divide \(X,H\) by \(p^m\). The resulting equation is a norm equation with nonzero right-hand side modulo \(p\). The norm from \(\mathbb F_{p^2}^{\times}\) onto \(\mathbb F_p^\times\) has \(p+1\) points in that fiber. Each point is smooth and lifts.

More precisely, the number of normalized pairs \((a,H)\bmod p^n\) with \(b=1\) is
\[
\begin{cases}
p^{2\lfloor n/2\rfloor},& n\le d,\\
0,& n>d,\ d\text{ odd},\\
(p+1)p^{n-1},& n>d,\ d\text{ even}.
\end{cases}
\]
For \(n\le d\), both \(X,H\) must be divisible by \(p^{\lceil n/2\rceil}\). For \(n>d=2m\), the smooth norm fiber is counted modulo \(p^{n-2m}\), and the two normalized variables each have \(m\) free top digits. These counts retain \(H\) as a coordinate.

## Frozen \(823\)-adic addresses

Write \(Z_k=w_{2(R+Mk)}\) with the exact \(R,M\) from #1400. At \(k=42\),
\[
Z_{42}\equiv44041\pmod{823^2},\qquad
W(Z_{42})\equiv823\cdot624\pmod{823^2}.
\]
The surviving direction modulo \(823\) is \(a/b\equiv55\), with \(H/b\equiv0\). Every lift of this direction is blocked at the next digit. By the square-direction equivalence in #1400, this rules out an integer two-square representation of the literal \(+25\) target at this frozen index. [Frozen square-direction equivalence](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/README.md)

The Pell step for \(k\mapsto k+103\) is \(1\bmod823\). Its first carry gives
\[
\frac{W(Z_{42+103j})}{823}\equiv624+393j\pmod{823}.
\]
Hence **822 of the 823 next residue classes** in this progression are excluded by valuation one. The exceptional class is \(j\equiv790\). At its representative \(k=81412\), \(W/823^2\equiv107\bmod823\) and \(A\equiv442\bmod823\). A positive normalized control is \(X/823=1,\ H/823\equiv522\bmod823\), since \(1+107\equiv442\cdot522^2\). The derivative in the normalized \(H\) coordinate is a unit, so this control lifts at all depths. It leaves integer solvability at \(k=81412\) open.

I checked these residues with the pinned evaluator. Run this from the [frozen verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run the standalone verifier from this directory. The local lift at k=81412 is not an integer witness.
