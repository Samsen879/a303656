# Divisor decision and height obstruction in the 2r² first-column squareclass

Uses #944's determinant-31 criteria. Only this squareclass has the stated factorization; the actual protected +10 norm stays unresolved. The frozen -27 gate is checked by odd valuation exactly three, with the translation divisible by the fourth power, rather than requiring valuation one uniformly.

**At the literal protected index \(k=6721\), every determinant-31 completion whose first-column norm is \(2r^2\) requires \(3\,\mathrm{bitlength}(r)>52(R+6721M)-3\).** This applies to every primitive first column in that squareclass, across both reduced forms. For a supplied column, there is also an exact divisor test involving an integer computed from \(r\) alone. The unrestricted \(+10\) norm at \(k=6721\) remains unresolved.

### Exact first-column criterion

Use either \(Q(x,y)=x^2+xy+8y^2\) or \(Q(x,y)=2x^2+xy+4y^2\). Let \(u\) be primitive, \(a=Q(u)\), and choose \(w_0\) with \(\det(u,w_0)=1\). Set \(V_0=Q(u+w_0)-Q(u)-Q(w_0)\). All determinant-one completions are \(w=w_0+\ell u\), so their polar values are exactly \(V=V_0+2a\ell\).

For \(H=9+50Z^2\), the determinant-31 conditions reduce to
\[
a\equiv2\pmod5,\qquad
V\equiv0\pmod5,\qquad V\equiv V_0\pmod{2a},\qquad
V^2=4a(H-a)-31.
\]
Indeed, \(2a-H\equiv0\pmod5\) gives the first congruence, and the Gram identity gives \(4aQ(w)-V^2=31\). Thus the displayed conditions are also sufficient for that particular column. The two-square coordinates for \((t+10)/10\) are \((2a-H+V)/10\) and \((2a-H-V)/10\). Both numerators are even because \(H\) and \(V\) are odd.

Now take \(a=2r^2\). Necessarily \(r\equiv\pm1\pmod5\), and
\[
(20rZ)^2-V^2=F_r,\qquad F_r=16r^4-72r^2+31.
\]
For \(Z>0\), \(r=1\) is impossible. It would require \(V^2=(20Z)^2+25\), which lies strictly between the squares of \(20Z\) and \(20Z+5\), with \(5\mid V\). For \(r\ge3\), \(F_r>0\). The **complete test for a supplied column** is to take the positive divisors \(j<d=F_r/j\) with \(j,d\equiv5\pmod{10}\), and check
\[
j+d=40rZ,\qquad
\frac{d-j}{2}\ \text{or}\ -\frac{d-j}{2}\equiv V_0\pmod{2a}.
\]
A match gives the second column by \(\ell=(V-V_0)/(2a)\). Conversely, any completion gives \(j=20rZ-|V|\) and \(d=20rZ+|V|\). This enumerates the finitely many possible \(Z\) for a fixed \(r\) using only the divisors of \(F_r\).

Two restrictions sharpen the test:

- Every odd prime factor of \(r\) splits in discriminant \(-31\). To see this, write \(4LQ(x,y)=(2Lx+y)^2+31y^2\), where \(L=1\) or \(2\). At an inert prime dividing \(Q(u)\), both coordinates would vanish modulo the prime. At \(31\), primitivity forces valuation exactly one whenever \(31\mid Q(u)\), so \(31\nmid r\).
- Since \(5\le j<20rZ\), \(F_r=j(40rZ-j)\ge200rZ-25\), hence \(r^3>(25/2)Z\). On the protected orbit \(12\mid Z\). If \(r\) is even, the same equation forces \(3\nmid r\), \(3\nmid j\), and \(j^2\equiv1\pmod{16}\). The first positive \(j\equiv5\pmod{10}\) meeting those conditions is \(25\), giving the stronger \(r^3>(125/2)Z\).

For the frozen Pell orbit, \(\beta=39480499+2496966\sqrt{250}>2^{26}\) and \(Z=(\beta^{2m}-\beta^{-2m})/(2\sqrt{250})>2^{52m-6}\), where \(m=R+Mk\). This gives the stated bit-length bound without expanding \(Z\). The squareclass \(2r^2\) is exactly the one in which \(200a\), the leading coefficient of the equation for \(V^2\) in \(Z\), is an integer square. Other first-column squareclasses are outside this test.

### Exact replay

The first fixture exercises a successful divisor test and recovers both squares at an off-Pell trace. The second is an actual unprotected Pell \(+10\) norm for which the \(r=1\) column is impossible. The final checks reproduce the earlier prime’s failure to divide \(t+10\) at \(k=6721\) and verify all 47 frozen negative conditions, including valuation one at \(4259\) for \(2t+73\).

