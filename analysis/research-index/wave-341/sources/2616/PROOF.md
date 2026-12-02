**The \(199\) and \(6367\) valuation gates jointly cover an entire native residue class.** Let \(p=199\), \(q=6367\), \(S=\operatorname{lcm}(L,99)=157081129293072600000\), and \(J=13S\). The covered class is
\[
j\equiv136817663614266234600099\pmod{pqJ},\qquad
n\equiv10995679050515117110960\pmod{qS}.
\]
Every address in this class passes the earlier \(11,23,47\) valuation gates and the retained fixed-\(w_1\) local panel. The two new arms exclude every address for every rational offset.

Write \(n=n_*+qSt\), where \(n_*\) is the displayed representative.

| Exponent digit | \(v_{199}(V)\) | \(v_{6367}(V)\) |
|---|---:|---:|
| \(t\not\equiv0\pmod{199}\) | \(1\) | \(0\) |
| \(t\equiv0\pmod{199}\) | \(\ge2\) | \(1\) |

Both arms are essential. At the representative, the valuations are exactly \(2,1\). At \(t=1\), they are \(1,0\).

### Why the two gates cover the class

Use \(A=\gamma/31\), \(B=\beta\), and \(V/d^2=\Phi(z)=100z^2+36z+5\) on \(A^jB^n=x+y\sqrt{10}\), with \(z=(y/5)^2\). Modulo \(p\), \(B\) has order \(99\) and \(A=B^{45}\). Modulo \(q\), \(B\) has order \(6368=32p\) and \(A=B^{549}\). The \(q\)-root labels are \(671,2513,3855,5697\), with distinct residues \(31,17,15,1\bmod32\). These labels are complete: of the two roots \(6353,523\) of \(\Phi\) modulo \(q\), the second gives nonsquare \(25z\); the first allows at most four pairs \((x,y)\), and the four labels realize them.

Starting at \((j_0,n_0)=(99,35110960)\), shifts \(Jr,Ss\) preserve the base \(p\)-root and the \(q\)-label modulo \(32\). Asking for \(p^2\mid V\) and the full \(q\)-label \(671\) gives
\[
\begin{pmatrix}101&197\\160&112\end{pmatrix}
\binom rs=\binom{60}{53}\pmod{199}.
\]
The determinant is \(90\bmod199\). The solution \(r=67,s=70\) gives the displayed representative, where
\[
V\equiv190p^2\pmod{p^3},\qquad V\equiv3904q\pmod{q^2}.
\]

The reusable coupling is that \(B^S\) has a unit first lifting coefficient at the simple \(p\)-root, while \(B^{pS}\equiv1\pmod q\). Thus the \(qS\)-step gives valuation one at \(p\) for every nonzero \(p\)-digit. The zero digit instead applies a multiple of \(pqS\), which freezes the anchor modulo \(q^2\), preserving valuation one there. The \(j\)-step \(pqJ\) freezes \(A\) modulo both \(p^2\) and \(q^2\). The distinct \(q\)-root labels modulo \(32\) give the unit claim in the first row of the table.

The refinement is necessary for this cover. On the coarser progression \(n_*+St\), the address \(n'=n_*+475pS\) satisfies
\[
V\equiv182p^2\pmod{p^3},\qquad V\equiv687q^2\pmod{q^3}.
\]
Both parity gates pass there. More generally, on \(n_*+pSk\), fixing \(k\equiv0\pmod p\) preserves valuation two at \(p\), while the simple \(q\)-root allows a \(q\)-digit and a next digit giving valuation exactly two there. CRT supplies infinitely many such escapes on the coarser class.

The original \(j=99\) odd and even controls, the oriented integer-offset control, and the nine positives, 47 negatives, and \(e=73\) safeguard replayed. The repository stayed at `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Other rational \(w_1\) branches remain open.



Independent panel check: the n-step is exactly the identity modulo 5m for each panel modulus m. The j-step acts by a unit scalar on the native pair. For 31, where gamma has nonunit norm, the nonnegative addresses have j≥1 and gamma itself lies on the eigenline of the j-step; the eigenvalue is a unit. Elsewhere the j-step is a unit scalar in the ring. The actual F is homogeneous of degree four, so all odd-prime square classes are preserved; its residue modulo 128 and its nonzero square class modulo 5 are unchanged.
