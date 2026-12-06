**Exactly 462 mod-\(121\) parents of the frozen index-22 seed reach \(11^4\).** They yield **\(822{,}268{,}234{,}700{,}902=262\cdot11^{12}\)** original-coordinate fourth-layer roots. A cubic row-29 carry cuts each component to one line in its two nonradical coordinates. On each line a second carry distinguishes the rank-two and rank-three cases. No grid of third-layer children is needed.

### Exact fourth-layer gate

Put \(p=11\). Keep twist \(1\), gauge \(x_0=1\), and zero-based original row indices. On the two previously identified components, let \(s,t\) be the coordinates along their common two-plane and \((a,b)\) the nonradical coordinates. In the table, the **line** gives the exact integer section used for computing carries.

| Component | Required line modulo \(p\) | Rank-two point on that line | Further condition |
|---|---|---|---|
| \(v=0,\ (a,b)=u\) | \(b=a+8\) | \((8,5)\) | \(t=0\) if \(a\ne8\) |
| \(u=0,\ (a,b)=v\) | \(b=2-2a\) | \((7,10)\) | \(t=0\) if \(a\ne7\) |

Here \(s\) is always free, and at each rank-two point \(t\) is free. The intersection of the two components has row-29 carry \(9\) and contributes no parents.

To see why these conditions are sufficient, let \(C\) be the eight remaining graph rows evaluated at the **unreduced** integer section, divided by \(p^3\) and read modulo \(p\). A third free digit \(w\) extends precisely when
\[
DQ(z)w=-C.
\]
This follows by shifting the argument of the integral divided graph by \(pw\) and reducing modulo \(p^2\). The next free digit is unrestricted.

On either component, write \(d=b-b_{\rm line}(a)\), and take \((\kappa,a_0)=(4,8)\) or \((3,7)\), respectively. The checked original-row carries are
\[
C_{29}=\kappa d^3,\qquad C_{30}=C_{31}=0.
\]
On \(d=0\) they satisfy
\[
C_{15}=-\kappa(a-a_0)^2t,\qquad C_{28}=0.
\]
Rows 15 and 28–31 have zero divided derivative there. The two restricted derivatives of rows 26 and 27 are independent off the intersection. Row 14 adds the independent normal derivative when \(a\ne a_0\). At \(a=a_0\), that derivative vanishes and the replay verifies \(C_{14}=0\) identically in \(s,t\). This leaves a compatible linear system in every parent listed in the table.

| Divided gate rank | Fourth-capable parents | Extendible mod-\(p^3\) roots per parent | Mod-\(p^4\) roots per parent |
|---|---:|---:|---:|
| 1 | 0 | — | — |
| 2 | \(2p^2=242\) | \(p^5\) | \(p^{12}\) |
| 3 | \(2p(p-1)=220\) | \(p^4\) | \(p^{11}\) |

The cubic identities use \(35+20+10\) Newton nodes per component. The original unit graph is integral, and each chart increment has a factor \(p\), so degree-four terms vanish modulo \(p^4\). On each affine section the cubic Newton checks therefore certify coefficients. The original-coordinate controls include a fourth-layer root and a nonextendible third-layer root **above the same mod-\(121\) parent**, for both live ranks on both components.


### Replay

Run `python3 -B index22_full_fourth.py`. Full coverage is for this frozen seed at level four; no fifth-layer or integer claim is made.
