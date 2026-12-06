# Degree-independent literal rank-7 rational Gaussian ansatz obstruction

**The literal 832-bit \(C\) remains UNKNOWN.** I excluded a new family of Gaussian rational constructions with **arbitrary degree in \(3^{270}\)** and a potentially nonconstant denominator. The proof uses ten exact scale comparisons, regardless of degree. The coefficient energy bound is tighter than the earlier integer-linear box. The extension is in degree and denominator structure.

### Excluded family

Set
\[
A=3^{270},\quad B=5^{135},\quad S=3^{113},\quad T=5^{100},\quad
N=A^2+B^2-T^2-S+7986363.
\]
Thus \(C=N/(441\cdot39929)\). Consider
\[
\gamma=\frac{P_0(A)+B P_B(A)+S P_S(A)+T P_T(A)}
 {21(100+173i)\,Q(A)},
\]
where all five polynomials have Gaussian integer coefficients, their degrees are unrestricted, and \(Q(A)\ne0\). Write \(P\) for the numerator and \(\mathcal E\) for the sum of squared Gaussian coefficient magnitudes of a polynomial. Then
\[
\boxed{\mathcal E(P)+4\mathcal E(Q)\le100000
\quad\Longrightarrow\quad \gamma\bar\gamma\ne C.}
\]
For degree \(r=\deg Q\), this hypothesis gives the explicit bound \(|Q(A)|<225A^r\).

### Why leading cancellation cannot work

Put \(N_0=A^2+B^2-T^2-S\) and form the discrepancy polynomial
\[
F=P\bar P-N_0Q\bar Q,
\]
where conjugation acts on coefficients. A witness would require \(F(A,B,S,T)=7986363\,|Q(A)|^2\).

The coefficient of \(T^2\), viewed as a polynomial in \(A\), is \(P_T\overline{P_T}+Q\bar Q\). Its leading coefficient is strictly positive. If \(s=\max(\deg P_T,\deg Q)\), the largest evaluated monomial with nonzero coefficient in \(F\) therefore has weight \(L\ge A^{2s}T^2\).

Every monomial in \(F\) has weight \(A^k w\), where \(w\) is one of the ten pair products from \(\{1,B,S,T\}\). Divide each \(w\) by a power of \(A\) to put it in \([1,A)\). The exact replay checks that the resulting weights are distinct and that every adjacent ratio, including the wrap to the next power of \(A\), is at least \(102573\). This comparison covers all degrees at once.

By Cauchy–Schwarz, the absolute value of each coefficient of \(F\) is at most \(\mathcal E(P)+4\mathcal E(Q)\). Its largest term has magnitude at least \(L\), while the sum of all smaller terms and the literal constant correction is bounded by
\[
L\left(\frac{100000}{102573-1}
+\frac{2\cdot7986363\cdot25000}{T^2}\right)<L.
\]
Thus no choice of leading cancellations can produce the required equality.

### Exact controls and replay

The positive control uses
\[
Z_+=(A-2S-12)+i(B+S-32).
\]
It is exactly divisible by \(21(100+173i)\), and the quotient gives integer coordinates for an 832-bit comparison norm. Multiplying \(Z_+\) by \((A+i)/(A-i)\) preserves the norm and gives a member of the bounded family with a genuinely nonconstant denominator. The numerator does not vanish at \(A=i\), so this denominator cannot be canceled as a polynomial. The prior raw negative control \(C+188\) retains \(v_7=1\).


Run `python -I -B verify.py` for exact cyclic scale gaps and both original-size controls. Root verified exit 0. No conclusion on arbitrary coordinates for C.
