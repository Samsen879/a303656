**The frozen \(C\) remains UNKNOWN.** I obtained two limits on the tangent-lattice method. First, the fixed divisor \(b\mid2370\) gives no uniform height bound \(o(C^{1/4})\) for the numerator \(a\), even on represented integers with primitive three-square witnesses. The same obstruction applies to neighborhoods of any fixed finite list of rational rotations of the witness. Second, on the frozen \(C\), a whole-circle real cover by at most 16 projection strips presents at least \(2^{390}\) raw lines even with the Gaussian chart spacing.

### An exact family that defeats small neighborhoods

Fix \(s=2370\), \(A=1+s^2\), \(B=1+16s^2\), \(K=sAB\), and \(M_k=11^k\). Hensel-lift \(r_1=5\) to the least nonnegative roots \(r_k\bmod M_k\) of
\[
F(r)=17r^2+2r+B.
\]
The root modulo 11 is simple, and \(F\) has no rational root.

Choose the least nonnegative \(y\) satisfying
\[
 y\equiv s/2\pmod s,\qquad y\equiv1\pmod A,\qquad
 y\equiv0\pmod B,\qquad 4y-1\equiv r_k\pmod{M_k}.
\]
The moduli are pairwise coprime. Define
\[
 T=\frac{17y^2-8y+A}{2},\quad
 w=(T-1+4y)+i(4T-y),\quad C_k=17T^2.
\]
Here \(y\) and \(T\) are odd, and \(16(17y^2-8y+A)=F(4y-1)\) gives \(M_k\mid T\). The exact identities are
\[
N(w)+s^2=C_k,\qquad N\bigl(T(1+4i)\bigr)=C_k.
\]
For the first, subtract \((1-4y,y)\) from \(T(1,4)\). Their dot product before scaling the first vector by \(T\) is 1.

These are nonsquare integers \(C_k\equiv1\bmod8\), with all three witness coordinates units modulo \(C_k\). Indeed, the congruence modulo \(s\) gives \(\gcd(T,s)=1\). A prime dividing \(T\) and \(\Re w\) would divide \(4y-1\), hence \(B\), contrary to \(y\equiv0\bmod B\). A prime dividing \(T\) and \(\Im w\) would divide \(y\) and \(A\), contrary to \(y\equiv1\bmod A\). At the remaining prime 17, the two coordinates of \(w\) reduce to 7 and 15.

Every integer \(\gamma\) of norm \(C_k\) lies in \(M_k\mathbb Z[i]\), by repeated descent at the inert prime 11. Meanwhile \(\Re w\equiv r_k\bmod M_k\). This separates **all** integer norm pairs from the witness at the lifts described next.

#### Simultaneous separation from finitely many centers

Fix any finite list of rational orthogonal transformations \(U_j/Q_j\), with \(U_j\) integral and \(U_j^{\mathsf T}U_j=Q_j^2 I\). Put \(L=\operatorname{lcm}_j Q_j\) and \(\delta=1/(12L)\). There are infinitely many \(k\) for which \(r_k/M_k\) has distance at least \(\delta\) from every fraction \(a/Q_j\) in \([0,1]\).

Otherwise choose a nearby fraction \(u_k\) at each sufficiently large \(k\). Write \(r_{k+1}=r_k+M_k d_k\). Then
\[
 |11u_{k+1}-u_k-d_k|<12\delta=1/L.
\]
The expression is a multiple of \(1/L\), hence zero. It follows that \(r_k-M_k u_k\) is one fixed rational number \(c/L\). Therefore \(Lr_k\equiv c\bmod M_k\) for all large \(k\), forcing the fixed positive integer \(17c^2+2Lc+BL^2\) to be divisible by arbitrarily large powers of 11. This is impossible.

On those lifts, for each center \(U_jw/Q_j\) and every integer norm pair \(\gamma\),
\[
 \left|\gamma-\frac{U_jw}{Q_j}\right|
 =\frac{|U_j^{\mathsf T}\gamma-Q_jw|}{Q_j}
 \ge \frac{\operatorname{dist}(Q_jr_k,M_k\mathbb Z)}{Q_j}
 \ge \delta M_k.
\]
Since \(y<KM_k\), we have \(T\le9K^2M_k^2\), so \(C_k^{1/4}<9KM_k\). Thus the separation is at least a fixed constant times \(C_k^{1/4}\). Taking the identity among the transformations, every normalized Hermitian column with \(d=s/b\) has
\[
 |a|=\frac{|\gamma-w|}{|d|}\ \ge\ \frac{\delta}{9Ks}\,C_k^{1/4}.
\]
This applies in particular to a fixed list using the previous rotations with denominators 1 and 5. The claim concerns fixed rational transformations of the witness. It leaves adaptive centers chosen by other arithmetic information open.

### Whole-circle line budget on the frozen \(C\)

Let a projection interval have width \(W_i\) along an integer normal \(v_i\ne0\), and let the real norm circle have radius \(R=\sqrt C\). On either monotone half of the cosine, an angular interval of length \(\Delta\) has cosine width at least \(2(\Delta/\pi)^2\). Thus the total angular measure admitted by this strip is at most
\[
 2\pi\sqrt{W_i/(2R|v_i|)}.
\]
If \(J\) strips cover the real circle, summing and applying Cauchy–Schwarz gives \(\sum_i W_i\ge 2R/J\).

For a primitive normal \((p_i,q_i)\) and Gaussian chart modulus \(d=a+bi\), the projection step is
\[
h_i=\gcd(p_i a+q_i b,\ q_i a-p_i b)\mid N(d).
\]
The divisibility follows by taking the two integer combinations giving \(p_iN(d)\) and \(q_iN(d)\). Thus \(h_i\le2370^2\). An interval of width \(W_i\) contains at least \(W_i/h_i-1\) lines of its projection progression. Consequently the raw line budget, counted with multiplicity, is at least
\[
 \frac{2\sqrt C}{J\cdot2370^2}-J.
\]
For the frozen \(C\) and \(J=16\), this exceeds \(2^{390}\). With step 1 it exceeds \(2^{412}\). These bounds concern real coverage before arithmetic sieving. They give no lower bound on a certificate that excludes uncovered arcs by separate arithmetic arguments. No coordinates or inert certificate for the frozen \(C\) were obtained.



## Replay

Run `python tangent_limits.py`. This bounds a specified real-cover method before arithmetic, not the mathematical complexity of deciding C.
