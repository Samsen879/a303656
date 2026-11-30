# A determinant-31 trace test for isolated Pell +10 witnesses

An exact two-class decision interface once a finite column search is possible. The genuine nonzero positive control is not in the protected progression; neither the escape phase nor a tenth protected positive is certified.

**An isolated \(+10\) witness is equivalent to a constrained trace in one of two fixed determinant-\(31\) lattice classes.** This gives a finite exact test and coordinate recovery without factoring the target. It also gives a short, genuine Pell positive control. At the protected index \(k=6721\), the test still has no certified solution, and no tenth protected positive is claimed.

### The determinant-\(31\) test

Write
\[
D=50Z^4+18Z^2+1,\qquad H=9+50Z^2.
\]
Then \(t+10=10D\) and \(H^2-31=50D\). Since \(10=1^2+3^2\), \(t+10\) is a two-square norm exactly when \(D\) is.

For even \(Z\), any witness \(D=x^2+y^2\) has \(x,y\) of opposite parity. Put \(U=5(x+y)\), \(V=5(x-y)\). The matrix
\[
\begin{pmatrix}H+U&V\\V&H-U\end{pmatrix}
\]
is positive definite, has even diagonal, and has determinant exactly \(31\). Conversely, such a matrix of trace \(2H\) gives a witness if \(5\mid U,V\), by taking \(x=(U+V)/10,\ y=(U-V)/10\). Both quotients are integral because \(U,V\) are odd.

Gauss reduction of an even integral Gram matrix \((a,b,c)\) gives \(|2b|\le a\le c\) and \(ac-b^2=31\), hence \(a^2\le124/3\). The only reduced possibilities are \((2,\pm1,16)\) and \((4,\pm1,8)\). Allowing either orientation, the exact test is therefore this:

For one of
\[
q(r,s)=r^2+rs+8s^2,\qquad q(r,s)=2r^2+rs+4s^2,
\]
find integer columns \(u,w\) of determinant \(1\) such that
\[
q(u)+q(w)=H,\qquad
q(u)-q(w)\equiv q(u+w)-q(u)-q(w)\equiv0\pmod5.
\]
These conditions recover \(U,V\) above. A finite test needs only a search over the first primitive column. For a given \(u\), find \(w_0\) with \(\det(u,w_0)=1\) by Bézout. Every second column is \(w_0+ju\). With \(a=q(u)\), the only possible polar values \(V\) are
\[
V=\pm\sqrt{4a(H-a)-31}.
\]
An integer root gives the required second column exactly when it lies in the residue class of \(q(u+w_0)-q(u)-q(w_0)\) modulo \(2a\) and satisfies the two tests modulo \(5\).

### Actual controls and the remaining cost

There is a nonzero **integral Pell positive control** at exponent \(1\), outside the protected progression. For \(Y=39480499,\ Z=2496966\), the construction reduces to \((2,-1,16)\) and gives
\[
t+10=53193779594459^2+128868272936097^2.
\]
The protected control \(k=0\) still has exact valuation one at \(302851\). The protected \(k=6721\) escapes that prime, without a norm claim. The standalone replay checks \(e=73\) at both protected indices.

The fixed determinant makes the list of forms small. The columns are still large: if their largest absolute entry is \(B\), then \(H\le20B^2\), so \(B>Z\). For the protected exponent \(m=R+Mk\), the literal \(Z\) exceeds \(2^{52m-6}\). Thus even writing an ordinary integer matrix witness would be enormous. The remaining step is a succinct construction of the required columns, or an exact odd inert divisor. I did not extend a blind search.

### Inline replay

