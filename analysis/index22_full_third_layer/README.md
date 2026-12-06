**The full seven-digit variety for the frozen index-22 seed is the union of two affine four-planes meeting in an affine two-plane.** Exactly \(29{,}161\) of the \(11^7=19{,}487{,}171\) mod-\(121\) parents reach \(11^3\). Each has exactly \(11^7\) original-coordinate children, for a total of **\(568{,}265{,}393{,}531\)** roots modulo \(11^3\). A 36-node coefficient packet and a binary determinant give the count without a seven-digit grid scan.

### Parametrization and rank strata

Use \(p=11\), twist \(1\), gauge \(x_0=1\), and zero-based original row indices. The rank-25 unit graph has free coordinates \(x_{25},\ldots,x_{31}\). Write their mod-\(p^2\) values as
\[
h_X+pz,\qquad h_X=(76,82,115,23,13,44,0),\qquad z\in\mathbf F_{11}^7.
\]
The eight remaining rows divided by \(p^2\) give four quadratic rows \(Q_{14},Q_{15},Q_{26},Q_{27}\) and four zero rows. In particular,
\[
Q_{14}=LH,\qquad Q_{15}=8L^2,
\]
where
\[
L=(1,2,6,4,9,0,7)\cdot z,\qquad
H=3+(2,3,9,8,0,1,9)\cdot z.
\]

On \(L=0\), use \(y=(z_1,\ldots,z_6)\). The replay verifies an invertible affine change \(y=E+Rs+Uu+Vv\), with \(s,u,v\in\mathbf F_{11}^2\), under which
\[
(Q_{26},Q_{27})=
2\left(
u^\mathsf{T}\begin{pmatrix}7&8\\7&5\end{pmatrix}v,\ 
u^\mathsf{T}\begin{pmatrix}7&4\\6&0\end{pmatrix}v
\right).
\]
For fixed \(u\), the determinant of the two equations in \(v\), after removing the common factor \(2\), is \(5u_1^2+3u_2^2\). It vanishes only at \(u=0\), since \(-3/5=6\) is a nonsquare in \(\mathbf F_{11}\). Thus the entire variety is \(u=0\) or \(v=0\), with both copies of the \(s\)-plane identified at the intersection. This gives \(2p^4-p^2\) parents. The same criterion applies to any pair of mixed bilinear rows whose determinant is anisotropic.

The ranks below are those of the **divided quadratic gate** in the seven parent digits. On the intersection the two restricted bilinear derivatives vanish and \(H=3\), giving rank one. Off the intersection the two restricted derivatives are independent. The normal row \(dQ_{14}=H\,dL\) adds one to their rank exactly when \(H\ne0\). On the two components, \(H=3+(9,7)\cdot u+(6,1)\cdot v\), so its zero set has \(p^3\) points on each component and misses the intersection.

| Gate Jacobian rank | Lifting parents | Original roots modulo \(11^3\) |
|---|---:|---:|
| 1 | \(p^2=121\) | \(121p^7\) |
| 2 | \(2p^3=2{,}662\) | \(2{,}662p^7\) |
| 3 | \(2(p^4-p^3-p^2)=26{,}378\) | \(26{,}378p^7\) |

The unit graph is an integral power series in its free-coordinate increment. On increments \(pz\), all terms of degree at least three vanish modulo \(p^3\), so the 36 degree-two Newton nodes recover the coefficients. The residual graph derivative is zero modulo \(p\), by the rank of the original Jacobian. Thus adding \(p^2w\) to the free coordinates has no effect on the gate, and all \(p^7\) choices of \(w\) yield distinct original children at each compatible parent.


### Replay

Run `python3 -B index22_full_third.py`. Full coverage is for this frozen seed at level three; later-layer statements from smaller parent charts do not prove closure of this entire variety.
