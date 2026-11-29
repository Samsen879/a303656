# Cubic veto and exact tenth-layer count in a native surviving parent

**The single index-1 parent \((a,b)=(5,0)\) has exactly \(10\cdot11^{27}\) original-coordinate roots modulo \(11^{10}\).** The cubic row-29 carry excludes the entire regular ninth-layer stratum. The singular stratum contributes \(8\cdot11^{27}\) roots from simple transverse roots and \(2\cdot11^{27}\) from double roots. I checked a full tenth-layer root from each surviving stratum and verified that the previous regular ninth-layer witness has no tenth-layer child.

### Cubic obstruction and surviving counts

The scope is twist \(1\), gauge \(x_2=1\), and the parent with free coordinates \((477,968,1009,1001,1254)\) modulo \(1331\). The free coordinates are \(x_{27},\ldots,x_{31}\), with zero-based indices. All carries below use the unreduced chart
\[
h=(3139,6292,1009,1001,2585)+p^3u,\qquad p=11.
\]
The regular unit minor leaves six original rows \(14,15,28,29,30,31\) on its unique graph. At precision \(p^{10}\), the graph residuals in \(u\) have degree at most three. A degree-\(d\) term before division carries \(p^{3d}\). The 56 cubic Newton nodes recover the full two head polynomials \(H=F_{14}/p^6,\ B=F_{15}/p^6\) modulo \(p^4\) and the four tail carries modulo \(p\) after division by \(p^9\).

Use the previous first-digit coordinates
\[
u_0=(X,Y,0,0,0)+rK+sE+tW,
\quad K=(2,7,1,0,0),\quad E=(7,4,0,1,0),\quad W=(1,1,0,0,1).
\]
On the seventh-layer line \(Y=2X+9\bmod p\), put \(z=X+r+7t\). The two identities controlling the regular stratum are
\[
\frac{B(u_0)}p\equiv4z^2-(Y+1)^2,\qquad
\frac{F_{29}(h_*+p^3u)}{p^9}\equiv z^3\pmod p
\quad(u\equiv u_0\bmod p).
\]
Here \(F_{29}\) is evaluated on the original-coordinate graph. Thus every regular eighth-layer root has \(z\ne0\) and a nonzero row-29 carry at layer ten. On the singular eighth-layer locus \((X,Y)=(6,10)\), \(t=(3r+7)\bmod p\), all four tail carries vanish. The verifier checks row 28 as well as rows 29–31 on that locus.

For the singular locus write \(u=u_0+pv+p^2w+\cdots\). At fixed \(u_0\), the ninth-layer heads as functions of \(v\) are quadratic modulo \(p\). Their \(B\)-equation is \(8\lambda^2+\beta\lambda+\gamma=0\), with \(\lambda=X(v)+5Y(v)\) and discriminant \(r^2+7\). For every \(\lambda\)-root, \(r\ne0\), and the \(H\)-equation fixes the \(K\)-coordinate of \(v\). This leaves three coordinates \((q,j,l)\), which the replay places along \((6,1,0,0,0),E,W\) before the \(K\)-correction.

- **Simple \(\lambda\).** There are eight \((r,\lambda)\) choices per \(s\), counting roots at their corresponding \(r\). The derivative of the ninth-layer heads in \(v\) has rank two. Its \(K\)-column is \((r,0)\), and the \(B\)-derivative in the \(x\)-direction is nonzero. The tenth layer therefore gives \(p^3\) choices for \(w\) at every compatible \(v\). Including the \(p^3\) choices for \(v\), the free \(s\), and \(p^{20}\) top digits gives \(8p^{27}\).
- **Double \(\lambda\).** These occur at \(r=2,9\). The derivative has rank one and the \(B\)-row is zero. After the ninth-layer \(K\)-correction, the **actual tenth-layer \(B\)-carry** is independent of \(j\) and equals its value at \(l=0\) plus \(5l\) at \(r=2\), or minus \(5l\) at \(r=9\). This fixes one \(l\) for each \((q,j)\). The \(H\)-equation then gives \(p^4\) choices for \(w\). Including the free \(s\) and top digits gives \(2p^{27}\).

For the double-root check, the tenth-layer \(B\)-carry before the \(K\)-correction has degree at most two on the affine \(\lambda\)-slice. Substituting the quadratic ninth-layer \(K\)-correction gives degree at most four in \((q,j,l)\). Reducing the correction modulo \(p\) preserves this carry because the \(B\)-derivative vanishes at the double root. The 35 degree-four Newton nodes consequently prove the asserted slopes coefficientwise. The count uses these ranks and slopes without enumerating top digits.

### Replay

Run `python3 -B verify.py FROZEN_DIR` with `ramified.py` and `final_cpp_canonical.json` from the pinned catalog directory. I ran the check against the locally frozen files. [Pinned evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
