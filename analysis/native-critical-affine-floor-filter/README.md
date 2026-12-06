# Exact affine floor-sum filter inside critical slope cells

Depends on #900 and #902. `python3 -I -S -B verify.py` replays the smaller actual 3/5 fixture against exhaustive verification, not the full native target. At a surviving index, test every full-precision representative in the certified real quotient interval before rejecting the cell.

I obtained an **exact interval-residue filter for the two depth-two critical disks**. It uses the vanishing quadratic coefficient to count entire boxes by floor sums, while keeping the slope and quotient in the same physical cell. A smaller actual \(3,5\) case agrees with an independent exhaustive check. I did not exhaust the native disks or find a native ordinary-height target.

### Compare the disk spacing with the real height first

Write \(S=T/g\), \(g=5^\nu\), and let \(b=\lfloor\nu/10\rfloor+1\) be the critical-disk precision. In the complementary ordinary chart,
\[
S/280<|s|<S/100,\qquad |\kappa|<126g/S,\qquad \kappa=k/625.
\]
The even slopes in one critical disk have spacing \(2\cdot5^b\). In either signed real interval their number, before the other marks, differs from \(9S/(2800\cdot5^b)\) by at most one. Since \(S>5^{30+9\nu/25}\), this is still more than \(5^{13\nu/50}\) slopes per disk and sign. The disk restriction alone is far from isolating a slope.

### Exact filter on a critical subinterval

Fix the cofactor, a slope class inside one critical disk, and a non-\(5\) physical cell. The cell specifies **both** \(s\bmod M\) and \(\kappa\bmod M\) from the same allowed local pairs. Take a slope class \(s=s_0+5^a t\) with \(a\ge b\), and let \(L=\nu-4\). The full depth-two cancellation is
\[
\delta/625+(T-A)\kappa+625A\kappa^2
\equiv
2r(T-A)s(A/25)^{-1}5^{\nu-6}
\pmod{5^L},\qquad A=1+s^2 .
\]
The inverse on the right is taken modulo \(25\). On the native disks \(a\ge4\), so the right side is constant on the class. The root for this constant right side and the root for right side zero have Taylor coefficients congruent modulo \(5^{\nu-6}\), by coefficient-by-coefficient lifting with the unit derivative. Thus its quadratic coefficient still vanishes modulo \(5^b\). The cubic and higher terms are divisible by \(5^{3a}\). It follows that the exact root satisfies
\[
\kappa\equiv u+v t\pmod{5^\ell},
\qquad
\ell=\min(L,2a+b),
\]
because \(3a\ge2a+b\). The coefficients \(u,v\) can be obtained from the full cancellation lifts at \(s_0\) and \(s_0+5^a\).

The physical slope cell restricts \(t\) to one class modulo \(M\). Substitute that class and join the affine root with the **same cell's** \(\kappa\)-residue. This yields an affine residue \(A_0+A_1j\bmod P\), with \(P=M5^\ell\), for consecutive integer indices \(j\). In any certified real box \(K_-\le\kappa\le K_+\), the exact count over a prefix of length \(n\) is
\[
\sum_{j<n}\left(
\left\lfloor\frac{K_+-A_0-A_1j}{P}\right\rfloor
-\left\lfloor\frac{K_--1-A_0-A_1j}{P}\right\rfloor
\right).
\]
Euclidean floor sums compute this without visiting the individual slopes. A zero rejects the whole box. Prefix differences isolate nonempty indices. At those indices, lift to the full precision, reconstruct \(F,pq,V,X,Y\), and check the six marks, the norm window, and the integer rotation. Enumerating a complete cover of physical cells and real boxes makes the procedure exact.

The native root disk only gives about \(0.3\nu\) digits of affine precision, while the real \(\kappa\)-box is much wider than that modulus. At subdepth \(a=\lceil7\nu/25\rceil\), the precision exceeds the width of the real box, so the filter can avoid scanning slopes inside a subbox. Reaching all such subboxes remains an unresolved resource cost.

### Checked actual comparison

The smaller comparison uses
\[
(H,h_1,h_2)=(3^{12}+5^{16},\ 3^{12}+5^4,\ 3^9+5^2),
\quad G=2,\quad r=12,\quad \nu=8 .
\]
Its critical classes are \(32,93\bmod125\), both at exact depth two. The six comparison marks are \((9,5,36,105,1,46)\) at the original six moduli. These are the smaller fixture's marks.

The independent oracle tests every slope and every possible \(k=625\kappa\) in each stated box. The floor-sum method sends just 19 candidates per signed interval to the exact quotient check:

| Slope interval | Exact marked result |
|---|---|
| \([-12000,-32]\) | \(s=-32,\ k=-142500,\ n=302288487620\) |
| \([32,12000]\) | Empty |

The positive target satisfies \(H<n\le2H\). The three rotated normalized pairs are \((-183499,-202924),(-100999,-375424),(-101030,-375416)\).

