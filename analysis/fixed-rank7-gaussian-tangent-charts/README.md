**The fixed cofactor \(C\) remains UNKNOWN.** I obtained an exact reduction to **48 Gaussian denominator charts** and a tangent-line certificate that excludes **16 disjoint radius-\(2^{150}\) disks** on the integer norm circle. The native replay checks 376,416 projection lines in total. Each line requires at most one square test and two coordinate reconstructions.

### Exact charts with \(b\mid2370\)

Use the frozen witness \(C=N(w)+s^2\) with \(w=x+iy\) and \(s=2370\). The Hermitian equation satisfies
\[
sH(a,b)=N(sa+wb)-C N(b).
\]
For a Gaussian divisor \(b\mid s\), set \(d=s/b\). The null-column equation becomes the exact integer test
\[
\gamma=w+da,\qquad N(\gamma)=C,\qquad \gamma\equiv w\pmod d.
\]
Every integer norm pair appears in one primitive chart up to unit associates: take \(d=\gcd_{\mathbb Z[i]}(s,\gamma-w)\), \(a=(\gamma-w)/d\), and \(b=s/d\). Conversely, a primitive column in this chart has that gcd, since \(\gcd_{\mathbb Z[i]}(a,b)=1\). The factorization of \(2370\) in \(\mathbb Z[i]\), up to units, is \((1+i)^2\cdot3\cdot(2+i)(2-i)\cdot79\), giving \(3\cdot2^4=48\) charts.

### Tangent-line certificate

For a rational center \(c=W/m\) with \(m>0\) and \(W_y>0\), test the closed disk \(|\gamma-c|\le R\). Choose a primitive projection direction \((p,q)\), \(q>0\), and put
\[
k=p\gamma_x+q\gamma_y,\quad
v=m\gamma-W,\quad E=m^2C-N(W),\quad e=pW_y-qW_x.
\]
The norm condition gives \(N(v)+2W\cdot v=E\), and hence
\[
2W_y\bigl(mk-pW_x-qW_y\bigr)=q(E-N(v))+2e v_x .
\]
Using \(0\le N(v)\le(mR)^2\) and \(|v_x|\le mR\) gives an inclusive integer interval for \(k\). In a prescribed Gaussian coset \(w+d\mathbb Z[i]\), the projection is restricted further to
\[
k\equiv p w_x+q w_y
\pmod{\gcd(p d_x+q d_y,\ q d_x-p d_y)}.
\]

For each surviving line, set \(D=C(p^2+q^2)-k^2\). A point requires \(D=\ell^2\), where \(\ell=p\gamma_y-q\gamma_x\). The only candidates are recovered from
\[
\gamma_x=\frac{pk-q\ell}{p^2+q^2},\qquad
\gamma_y=\frac{qk+p\ell}{p^2+q^2},\qquad \ell=\pm\sqrt D.
\]
The final tests are integer divisibility, disk membership, and the Gaussian coset.

The interval width is at most \(qR^2/(2c_y)+2R|e|/W_y\). Continued fractions of \(W_x/W_y\) provide \(q\le Q_0\) and \(|e|\le W_y/Q_0\), by taking the last denominator at most \(Q_0\) or the exact fraction if its denominator is smaller. For \(0<R\le c_y\), taking \(Q_0\) near \(\sqrt{c_y/R}\) gives \(O(1+R^{3/2}/\sqrt{c_y})\) projection lines. The replay chooses the convergent with the fewest lines in the exact interval. This is a regional certificate whose cost depends on the chosen disks.

### Native coverage and controls

At \(R=2^{150}\), the two base disks give:

| Center | Lines checked | Square discriminants |
|---|---:|---:|
| \(w\) | 219,477 | 0 |
| \((3+4i)w/5\) | 156,939 | 0 |

Integer sign changes and coordinate swaps give 16 disks in total. The replay checks that they are pairwise disjoint. In every normalized \(b\) chart, the excluded \(a\)-region is exactly the preimage of these disks under \(a\mapsto w+(s/b)a\). In particular it includes \(|a|\le 2^{150}|b|/2370\) around zero. The complement of the reported region remains open. No integer pair or odd inert-valuation certificate was produced for \(C\).

On the small control \(49=2^2+3^2+6^2\), the \(b=1\) chart has no hit, while \(b=s\) recovers all four norm pairs. The replay also checks a hit at equality on a rational disk boundary and compares the slicing algorithm with a literal small oracle on 36 disk-and-coset cases.



## Replay

Run `python tangent_charts.py`. Coverage is precisely the stated disks and their symmetries, not the full norm circle.
