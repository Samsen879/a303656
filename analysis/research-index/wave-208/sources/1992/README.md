# Strengthen H91 same-kernel separation to a factor of three

**The factor-three spacing holds.** For every pair of positive Pell exponents \(n,n+\ell\) with \(3n/2<\ell\le2n\), the two original H91 values have different squarefree kernels. The proof includes the tie \(3\ell=5n\) and the endpoint \(\ell=2n\). Combined with [#1939](https://github.com/Samsen879/a303656/pull/1939) and [#1895](https://github.com/Samsen879/a303656/pull/1895), equal kernels require \(\ell>2n\). On the frozen orbit \(n=E+St\), this gives the slightly stronger statement \(t'>3t+2E/S\).

### Independent derivation

Put \(q=\gamma^2\), where \(\gamma=39480499+2496966\sqrt{250}\). Write \(\gamma^j=X_j+Z_j\sqrt{250}\) and \(W_j=100Z_j^4+36Z_j^2+5\). Set
\[
 A_0=X_n^2+44,\quad B_0=X_{n+\ell}^2+44,\quad
 U=A_0^2+1100=625W_n,\quad V=B_0^2+1100=625W_{n+\ell}.
\]
If the kernels coincide, \(UV\) is a square and the following determinant expression is an integer:
\[
 G=1100^2\cdot250 Z_{2\ell}^2-B_0^2U-A_0^2V
       +2A_0B_0\sqrt{UV}.
\]

Let \(u=q^{-n}\), \(h=q^{-\ell}\), \(v=h/u\), and define
\[
 Q(z)=1+178z+z^2,\qquad r=\frac{Q(uh)}{Q(u)},\qquad
 a(z)=\frac{17600z^2}{Q(z)^2},\qquad
 s=\frac{2}{\sqrt{1+a(u)}+\sqrt{1+a(uh)}}.
\]
Rationalizing \(B_0\sqrt U-A_0\sqrt V\) gives the exact identity
\[
 \frac{h^2G}{550^2}
 =F(u,v)=1-r^2s^2+2h^2(s^2-1)+h^4(1-s^2/r^2).
\]
At fixed \(v\), expanding the two factors gives
\[
 r^2=1-356u+(95050+356v)u^2+(-22557964-126736v)u^3+O(u^4),
 \qquad
 s^2=1-8800u^2+3132800u^3+O(u^4).
\]
Consequently,
\[
 F(u,v)=356u-(86250+356v)u^2+(16292340+126736v)u^3+R.
\]
For \(|u|\le10^{-3}\), \(|v|\le1\), the denominators are nonzero, \(|r|<1.22\), \(|1/r|<1.18\), \(|a(u)|<.027\), and \(|a(uh)|<10^{-6}\). The principal roots give \(|s^2|<1.03\) and hence \(|F|<4\) on this disk. Cauchy's bound and a geometric sum give \(|R|<5\cdot10^{12}u^4\) at the Pell inputs, since \(u<10^{-15}\).

**Interior \(3n/2<\ell<2n\).** Put \(C,A,D,M=550^2(356,86250,16292340,126736)\) respectively, and let \(\tau(j)=q^j+q^{-j}=2X_{2j}\). Subtract the integer
\[
 I=C\tau(2\ell-n)-C\tau(\ell-n)-A\tau(2\ell-2n)+D\tau(2\ell-3n).
\]
For \(a_*=2n-\ell\) and \(b_*=2\ell-3n\), the result is
\[
 G-I=Mq^{-a_*}-Dq^{-b_*}+\mathcal E,\qquad
 |\mathcal E|<\frac{M}{100}q^{-a_*}.
\]
Indeed the Taylor tail is bounded by \(550^2\cdot5\cdot10^{12}q^{-2a_*}\), and the other three conjugate terms together by \((2C+A)q^{-a_*-1}\), since \(\ell-n=a_*+b_*\). Both exponents are positive integers. Using \(q>10^{15}\), the sign is **positive** when \(3\ell>5n\), and **negative** when \(3\ell\le5n\). At the tie, the coefficient is \(M-D<0\). In all cases \(|G-I|<(D+2M)/q<1\).

**Endpoint \(\ell=2n\).** Here \(h=u^2\) and \(v=u\). The independent one-variable expansion is
\[
 F(u,u)=356u-86250u^2+16291984u^3
        -2327515539u^4+182813292304u^5+R_6,
 \qquad |R_6|<5\cdot10^{18}u^6.
\]
The same disk bound justifies the remainder. Subtract
\[
 I=C\tau(3n)-A\tau(2n)+(D-C)\tau(n)-550^2\cdot2327515539.
\]
Then
\[
 G-I=55296092596800000\,u+\mathcal E_2,\qquad
 |\mathcal E_2|<2\cdot10^{24}u^2.
\]
For \(n\ge2\), this is strictly between zero and one. At \(n=1,\ell=2\), a direct integer square-root test gives \(UV\) nonsquare. Both exact lines \(3\ell=5n\) and \(\ell=2n\) are absent on the frozen progression because \(S\nmid5E\) and \(S\nmid2E\). The proof nevertheless handles them on the full Pell sequence.


### Replay

Run `python3 -I -B replay.py protected.py`. The adjacent protected input is an exact copy of the pinned #1885 verifier. Extends #1939 and #1895 through the open cubic range, tie, and zero-width endpoint. If the original H91 values at n<n' have the same squarefree kernel, n'>3n. On the frozen orbit this yields t'>3t+2E/S. Independent derivation and root exact replay passed, including all nine positives, 47 negatives, and e=73. No tenth protected positive.
