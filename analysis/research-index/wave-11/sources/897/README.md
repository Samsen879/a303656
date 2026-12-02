**The complementary chart admits a power-saving target count.** Put \(S=T/g\), with the original \(g=5^\nu\). Across all six cofactors, both slope signs, and all positive pole depths, the number of distinct ordinary-height targets in \(|k|>g^3/(1000T^2)\) is at most
\[
\boxed{\frac{S}{60000}\,5^{-\nu/100}.}
\]
The saving comes from a cubic coefficient of the actual quotient congruence. At each of a range of \(5\)-adic levels, at most three of five slope classes can contain any candidate. The bound leaves native candidates unresolved.

### Four occupied classes are impossible

The complementary real bounds give
\[
|s|<S/100,\qquad |k|<16R^2/T,\qquad R<70g,\qquad m<3C/8<\nu-5.
\]
The positive pole has \(F=pq\) with \(v_5(F)=\nu-m\). Since \(\delta\equiv1875\) and \(T\equiv704\bmod3125\), this forces \(v_5(k)=4\) and \(k\equiv1875\bmod3125\). Set \(\kappa=k/625\) and \(A=1+s^2\). For depths \(m\le\lfloor\nu/50\rfloor\), every candidate therefore satisfies the **same** congruence
\[
\delta/625+(T-A)\kappa+625A\kappa^2\equiv0
\pmod{5^L},\qquad L=\nu-\lfloor\nu/50\rfloor-4.
\]
Only the vanishing part of the quotient condition is needed for this bound. Its exact cancellation digit remains required for a witness.

On each slope phase \(s\equiv\pm2\bmod5\), the derivative in \(\kappa\) is a unit. The unique root is an integral \(5\)-adic power series in \(s-s_0\) about any \(s_0\) in that phase. This follows by solving its coefficients successively with the same unit derivative. Modulo \(5\) the series reduces to
\[
-\frac3{3-(s_0+x)^2}.
\]
Its coefficient of \(x^3\) is \(2\) on the phase \(s_0\equiv2\) and \(3\) on the phase \(s_0\equiv3\).

Set \(a_0=\lceil7\nu/24\rceil\) and \(a_1=\lfloor13\nu/40\rfloor\). Suppose four candidates in one class modulo \(5^a\), for \(a_0\le a<a_1\), occupy distinct classes modulo \(5^{a+1}\). Write \(s_i=s_0+5^a u_i\). In the determinant with rows \((1,s_i,s_i^2,\kappa_i)\), the second and third columns contribute \(5^{3a}\) after subtracting lower-degree terms. The remaining last column is \(5^{3a}\) times a unit times \(u_i^3\) modulo \(5^{3a+1}\). Here \(L>3a\), so the actual integer \(\kappa_i\) have sufficient precision. The Vandermonde in the distinct \(u_i\bmod5\) is a unit. The determinant therefore has valuation **exactly \(6a\)**.

But the native scales satisfy \(5^{\nu/3}<S<5^{3\nu/8}\). Since \(|\kappa|<126g/S\), the ordinary absolute value of that determinant is less than
\[
24(S/100)^3(126g/S)<gS^2<g^{7/4}\le5^{6a}.
\]
That contradicts its exact valuation. Thus each occupied class has at most three occupied children.

### Count with the literal six reads

For cofactor \(r\), let \(M_r\) be the product of the non-\(5\) read moduli, including extra divisibility at \(7,11,23,13\) when required. Let \(L_r\) count the allowed slope residues. Each local slope is retained only when **some \(k\) in the same local cell** gives the literal quotient and marked norm. In particular, the three inert zero marks impose \(q=p\) and \(W_0=0\) locally, giving the actual lattice \(V\in(103\cdot131\cdot151)/5^m\,\mathbb Z\). No independent \(k\)-axis count is used.

The replay computes
\[
\sum_r L_r/M_r=\frac{94178}{53562339027},\qquad M_r<5^{30}.
\]
At depths at most \(\lfloor\nu/50\rfloor\), there are at most \(5^{a_0}3^{a_1-a_0}\) surviving classes modulo \(5^{a_1}\). Intersecting each with the \(L_r\) finite slope classes and the actual interval \(|s|<S/100\) gives at most
\[
2(L_r/M_r)S(3/5)^{a_1-a_0}
\]
slopes, using \(M_r5^{a_1}<S\). At higher depths, \(s^2\equiv-1\bmod5^{\lfloor\nu/50\rfloor+1}\) leaves two classes and contributes at most \(3(L_r/M_r)S5^{-\nu/50}\). Since \(a_1-a_0\ge\nu/30-2\) and \(3^{10}<5^7\), the sum is less than \(9(L_r/M_r)S5^{-\nu/100}\).

Each surviving slope fixes the depth and gives at most one \(k\) under the full cancellation congruence, since it fixes \(k\bmod g\) and the real interval lies within \((-g/2,g/2)\). The actual \(q=F/p\) then fixes the target. Reflecting \(p,s\) simultaneously preserves that target, so positive \(r\) suffice. Finally \(9\sum_r L_r/M_r<1/60000\).

### Replay

This checks all six native projections, both cubic coefficients, and the determinant valuation on four distinct child classes at three reduced precisions.


Run `python -I -S check.py`. The six finite count tables and determinant valuation controls are exact. The proof bounds actual ordinary-height targets across the complementary chart and is not a claim of uniform pointwise representation or of no remaining target.
