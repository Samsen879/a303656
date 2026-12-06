**All eleven rank-zero \(m=7\) parents from #427 reach \(11^{10}\).** All twelve norm pairs survive in each parent. There are **\(12\cdot11^{28}\) tenth-layer roots per parent and \(12\cdot11^{29}\) across the line**. Exactly \(12\cdot11^{23}\) of the \(12\cdot11^{25}\) ninth-layer roots per parent extend.

### Exact tenth-layer split

Set \(p=11\). Use the original index-7 evaluator, twist \(1\), gauge \(x_1=1\), and zero-based row indices. Keep the integer sections from #427, including the unreduced inverse representatives. Its ninth-layer conditions use
\[
r=R+f(s,W),\qquad z=V+g(s,W),\qquad 7r^2+8z^2=1\bmod p.
\]
Fix the canonical representatives \((r,z)\) of one of the twelve norm pairs. Write
\[
R=r-f+pK,\qquad V=z-g+pN,\qquad I=I_0+pM,
\]
where the exact integer section for \(I_0\) is
\[
I_0=-[r^{-1}]_p\bigl(r\alpha+z(J+\beta)+4r^2-(s+1)rz+(5-4s)z^2+s+5\bigr).
\]
The functions \(f,g,\alpha,\beta\) are reproduced below. [Ninth-layer result #427](https://github.com/Samsen879/a303656/pull/427) · [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Let \((b_{14},b_{15})\) be the two original divided carries \(F_i/p^9\bmod p\) on the regular graph at \(M=K=N=0\). Define
\[
\kappa=I_0+\alpha+8r-(s+1)z,\qquad
\nu=J+\beta-(s+1)r+2(5-4s)z.
\]
Then the full tenth-layer carry is
\[
\boxed{
C_{14}=b_{14}+rM+\kappa K+\nu N,\quad
C_{15}=b_{15}+14rK+16zN,\quad
C_{28}=C_{29}=C_{30}=C_{31}=0.
}
\]

**Coefficient proof.** On the base section, the integral unit graph has weighted degree at most nine mod \(p^{10}\), with weights \((1,2,4)\) on \((s,W,J)\). The 44 lower Newton nodes per pair certify coefficientwise divisibility by \(p^9\) and vanishing of the four divided tail rows. The replay checks all 528 nodes. For transport off the base, apply the first-order polynomial difference formula to \(F_{\rm out}/p^8\) on the #427 chart. The \(p\)-shifts in \(I,R,V\) contribute the derivatives of the ninth-layer coefficient identities, giving the displayed slopes. The four tail derivatives vanish.

Every pair has \(r\ne0\). For every \(N\), row 15 fixes \(K\bmod p\) and row 14 fixes \(M\bmod p\). At level ten, \(W,J,M,K,N\) run mod \(p^8,p^6,p^5,p^5,p^6\), respectively. Two fixed digits leave \(p^{28}\) points per pair. The original rank-27 Jacobian gives \(p^5\) children per extendible ninth-layer point.

### Matched original controls

At \((r,z,s,W,J,N)=(2,3,0,0,0,0)\), the three controls share their original residue mod \(11^5\). The solved point reaches \(11^{10}\). Shifting \(M\) alone leaves sole raw carry \(2\) in row 14. Shifting \(K\) and compensating \(M\) leaves sole raw carry \(6\) in row 15. Both original Jacobian rows are zero mod \(p\). The replay also verifies a genuine tenth-layer root for every one of the **132 parent–pair combinations**.


### Replay

Run `python -B index7_m7_tenth.py`. The embedded evaluator is hash-checked, and the embedded index-7 seed was independently compared to the pinned catalog. Counts refer only to this finite precision and scope.
