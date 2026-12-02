# Exact quadratic-root chart and a rank-two saving for ordinary triples

Let \(r(k)\) count integer pairs \(0\le x\le y\) of squared norm \(k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Original exponent labels \((c,d)\) have shifts \(3^c+5^d\). For a triple with distinct numerical shifts write \(s<u<t\) in numerical order, with \(h_1=t-u,\ h_2=t-s\). The witness map retains all six original label orders. The count is on either original integer window or any real cut \((L,U]\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

This proof concerns the rank-two sector. Put \(T^2=\lfloor U\rfloor-s\) whenever \(\lfloor U\rfloor\ge t\), since otherwise the count is empty. Write the first difference as \(D_1=g w\) with signed primitive \(w\), \(g>0\), and let \(b=\det(w,D_2)\ne0\) be the primitive determinant. The count in the dyadic sector \(R\le\|w\|<2R,\ B\le |b|<2B\), for \(R,B\ge1\), is
\[
 \ll_\epsilon T^\epsilon\bigl(R^2B+\sqrt{RBT}\bigr).
\]
In particular \(\|w\|\le T^{1/2},\ |b|\le T^{3/4}\) gives \(O_\epsilon(T^{7/4+\epsilon})\), and \(\|w\|\le T^{1/3-\delta}\) gives \(O_\epsilon(T^{2-3\delta+\epsilon})\) for the whole available \(b\) range when \(0<\delta<1/3\). For fixed gaps the first sector reaches \(|\det(D_1,D_2)|\) on the scale \(T^{3/4}\). This is beyond the small-determinant saving obtained from the earlier \(B^2T\) bound. These estimates use an exact root-count majorant and a pointwise band bound.

## The polynomial, with the actual cut and parity

Take the canonical base \(V\) of norm \(n-t\), with the other vectors \(U_i=V+D_i\). Then \(2V\cdot D_i=h_i-\|D_i\|^2\). Fix \(w,g\), and put
\[
 A=\|w\|^2,\qquad L_1=h_1/g-gA,\qquad u_0=L_1/2.
\]
Require \(g\mid h_1\) and \(u_0\in\mathbb Z\). Choose an integral companion \(q\) with \(\det(w,q)=1\), and put \(C=w\cdot q,\ D=\|q\|^2\). Then \(AD-C^2=1\). With \(D_2=a w+b q\), the full compatibility equation is
\[
 2b(V\cdot q)=h_2-Aa^2-(L_1+2bC)a-b^2D.
\]
Modulo \(m=|b|\) the active congruence has the requested coefficients
\[
 f(a)=Aa^2+L_1a-h_2\equiv0\pmod m,\qquad
 \mathfrak D=L_1^2+4Ah_2.
\]
Check the full polynomial modulo \(2m\) after enforcing this active congruence. That last check preserves the parity condition on the common integer base. After the check, the two dot products \(V\cdot w=u_0\) and \(V\cdot q\) recover one integral vector by unimodularity. The final conditions apply the three canonical wedges to the recovered integral vectors.

The available squared norms of \(V\) are
\[
 K_-=\max(0,\lfloor L\rfloor-t+1),\qquad K_+=\lfloor U\rfloor-t.
\]
With \(\eta=Aa+bC\) and \(d_V=\det(w,V)\), the exact identities are
\[
 A\|D_2\|^2=\eta^2+b^2,\qquad
 A\|V\|^2=u_0^2+d_V^2,\qquad
 2b\,d_V=Ah_2+u_0^2-b^2-(\eta+u_0)^2 .
\]
In particular the relaxed difference disk \(\|D_2\|\le2T\) has center \(-bC/A\) in \(a\). The base-cut band has the different center \(-(bC+u_0)/A\). The chart uses both centers explicitly.

For an integral compatible base \(d_V\) is integral. Clip \(|d_V|\) between \(\lceil\sqrt{(A K_--u_0^2)_+}\rceil\) and \(\lfloor\sqrt{A K_+-u_0^2}\rfloor\), with an empty band if the upper radicand is negative. Each sign band for \(d_V\) maps under \(Z-2b d_V\), \(Z=Ah_2+u_0^2-b^2\), to a squared interval for \(Aa+bC+u_0\). Take exact integer square roots, allow both signs of this last coordinate, and divide through by \(A\) with the correct shift of center. The result is at most four integer intervals, further clipped by the difference disk. The chart intersects these intervals with compressed root progressions. In particular the atom \(K_-=K_+=0\) is treated like any other cut, and is absent when \(n=t\) is the open endpoint.

The corresponding real upper-cut bands have total length at most
\[
 O\!\left(\frac{\sqrt{|b|\,Q}}{A}\right)
 \ \ll\ \sqrt{\frac{|b|\,T}{\|w\|^3}},
 \qquad Q=\sqrt{(A K_+-u_0^2)_+}.
\]
Indeed \((\eta+u_0)^2\) ranges in an interval of length \(4|b|Q\), and taking its square root increases the length by at most its square root. The sign split costs a constant and division by \(A\) gives the stated bound. The lower cut and disk only shorten the integer intervals. This estimate keeps the exact upper-cut geometry even where the intervals are much shorter than one period.

## Content, ramified primes, and compressed roots

Let \(c_0=\gcd(A,L_1,h_2)\), let \(f_0=f/c_0\) be primitive, and put \(\mathfrak D_0=\mathfrak D/c_0^2>0\). For \(d=\gcd(c_0,m)\), solving \(f\bmod m\) reduces exactly to solving \(f_0\bmod m/d\). If \(\rho_f(m)\) counts roots modulo \(m\), then \(\rho_f(m)=d\,\rho_{f_0}(m/d)\). The algorithm leaves the \(d\) identical lifts compressed in progressions.

Write \(A_0,L_0,H_0\) for \(A,L_1,h_2\) divided by \(c_0\). A prime dividing \(A_0\) gives a unique linear root and unit derivative if \(L_0\) is a unit. If both coefficients vanish, primitivity forces a unit constant and there is no root. This separates the leading-coefficient primes without inverting a nonunit. For odd \(p\nmid A_0\), use \(x=2A_0a+L_0\) and solve \(x^2=\mathfrak D_0\bmod p^e\). At odd primes outside the discriminant there are zero or two roots, each lifting uniquely. At a ramified prime the following exact rules apply.

- If \(v_p(\mathfrak D_0)\ge e\), the square root is the single progression \(x\equiv0\bmod p^{\lceil e/2\rceil}\).
- If \(v_p(\mathfrak D_0)=2v<e\), solve the unit square after division by \(p^{2v}\) modulo \(p^{e-2v}\). Each unit root \(y\) gives the progression \(x\equiv p^v y\bmod p^{e-v}\).
- An odd valuation below \(e\) gives no square roots.

At \(2\), a unit leading coefficient and odd linear coefficient allow direct simple-root lifting of the mod-\(2\) roots. For a unit leading coefficient and even linear coefficient, use \(x=A_0a+L_0/2\) and \(x^2=\mathfrak D_0/4\); apply the same valuation rules with at most four unit roots modulo a power of \(2\). The latter bound follows because, for odd \(x,y\), exactly one of \(x-y,x+y\) is \(2\bmod4\). The code keeps exact roots by digit lifts, including the initial small powers. CRT combines the local progressions into disjoint classes, so their intersections with integer bands use a first point by ceiling division and a fixed step.

For prime moduli the code uses the deterministic Tonelli–Shanks update on an odd prime with unit square input. In the update \(r^2\equiv nt\), and \(t\) has smaller order than the current \(2\)-power order of the auxiliary element \(c\). Multiplication by the selected power of \(c\) strictly reduces the \(2\)-power order bound until \(t=1\). A unit derivative then allows one modular correction for each further digit. The included factorization uses trial division for the modest replay moduli. Candidate counts below measure filtering after factorization. Factoring cost remains separate.

## Averaging the ramified weights and saving in a dyadic sector

The prime-power cases imply
\[
 \rho_f(m)\ll_\epsilon m^\epsilon
        d\sqrt{\gcd(m/d,\mathfrak D_0)},\qquad d=\gcd(c_0,m).
\]
For odd leading-unit primes this is the square-root progression count. At \(2\) the factor is at most a constant times the same square root, since using \(\mathfrak D_0/4\) can only reduce the bound. Linear and simple-root branches cost at most two. The product of the bounded per-prime constants is absorbed by \(m^\epsilon\).

For each \(d\mid c_0\), write \(m=dn\) and drop the restriction that \(\gcd(c_0,m)=d\) after applying the upper bound. For any integer \(E>0\),
\[
 \sum_{n\le X}\sqrt{\gcd(n,E)}
 \le X\sum_{v\mid E}v^{-1/2},
\]
by majorizing the summand with \(\sum_{v\mid(n,E)}\sqrt v\) and counting multiples. Therefore
\[
 \sum_{m\le 2B}\rho_f(m)
 \ll_\epsilon B^{1+\epsilon}\tau(c_0)\sum_{v\mid\mathfrak D_0}v^{-1/2}.
\]
This sum controls ramification uniformly, even if some individual moduli admit large compressed fibers. In any nonempty geometric sector, \(h_i\le T^2\), \(g\|w\|\le2T\), and \(|b|\le 2T\|w\|\le4T^2\). Thus \(c_0\ll T^2,\ \mathfrak D_0\ll T^4\). The two divisor factors are \(O_\epsilon(T^\epsilon)\) after adjusting \(\epsilon\).

For a fixed \(w,g,b\), a union of at most four intervals of length sum \(\mathcal L\) contains at most \(O(\rho_f(m)(1+\mathcal L/m))\) candidate integers before the parity and wedge tests. The exact band estimate gives \(\mathcal L\ll\sqrt{mT/\|w\|^3}\). The bound on the averaged root counts yields
\[
 \#\{\text{candidates at fixed }w,g,\ B\le |b|<2B\}
 \ll_\epsilon T^\epsilon\left(B+\sqrt{\frac{BT}{\|w\|^3}}\right).
\]
Summing over \(O(R^2)\) primitive pivots and \(g\mid h_1\) gives \(O_\epsilon(T^\epsilon(R^2B+\sqrt{RBT}))\). Dyadic decompositions have only powers of logarithms, absorbed in \(\epsilon\). In the sector \(\|w\|\le T^{1/2}, |b|\le T^{3/4}\), the two exponents are at most \(7/4\) and \(9/8\). In the shorter sector \(\|w\|\le T^{1/3-\delta}\) use \(B\ll TR\), which gives the second stated saving. On both original windows \(T\le\sqrt U\), so the first sector contributes \(O_\epsilon(U^{7/8+\epsilon}N^3)\) when summed over \(N^3\) eligible ordered distinct-numerical-shift label triples. This is \(o(WN^3)\) for small \(\epsilon\) when \(W\asymp U\).

The unrestricted rank-two sector with \(\|w\|\asymp T\) and \(|b|\asymp T^2\) remains open by this method. The bound on the sum of complete-period root counts there still allows \(O(T^4)\) pivot and modulus pairs. A saving at the window scale would require an averaged discrepancy for the roots in these particular translated bands. The modulus and the band center share the same pivot data.

## Native controls and deterministic replay

For the original labels \((0,0),(0,2),(1,2)\), with shifts \(2,26,28\), take \(w=(-1,1),g=1\). On \((20001/4,20001/2]\) and \(16\le |b|\le100\), the two exact geometric tests give 3,936 band integers before the root filter and 104 modular candidates after it. Full parity and wedge checks give three triples in agreement with direct canonical enumeration. At \(b=-79\), the polynomial has roots \(31,48\bmod79\), but the admissible base-cut intervals \([-23,-10]\) and \([89,102]\) contain neither progression. This is a native failure of complete-period counts as a local surrogate for the band count.

The replay checks compressed roots against full residue enumeration for content, leading-coefficient, discriminant and dyadic cases. On the original cuts from \(X=107/4\), it checks every feasible primitive pivot and all label orders against direct canonical enumeration. It separately checks the atom \(n=28\) and the open endpoint for both \((1,2)\) and \((3,0)\) at that same shift. It performs only rank-two counting and filters the independent enumerator by nonzero determinant.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The reusable entry point is `pivot_points` in `quadratic_chart.py`.
