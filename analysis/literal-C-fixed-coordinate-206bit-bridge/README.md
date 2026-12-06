The **206-bit optimum is verified for the fixed first coordinate and upper-\(\sqrt K\) family**, with the integral primitive normalization below. The signed bridge and the **252-bit denominator floor in the stated sector** also check out. There is one important donor distinction. The \(3\)-adic obstruction applies to the raw-\(r\) donor with right-hand side \(CW^2\). With right-hand side \(nW^2\), that donor has a nonzero point over \(\mathbb Q_3\). **Literal \(C\) remains UNKNOWN.**

### Scope of the 206-bit optimum

I independently reproduced
\[
r=57060988540703536218700858905188565947106192011274759592013889,
\]
with \(r\) of 206 bits and \(n,L=n+r\) both of 882 bits. The literal \(C\) matches the supplied SHA-256.

Fix the first coordinate at \(A_0=3^{270}\). Write the second as a reduced fraction \(P/Q\ge\sqrt K\), and divide the integer coordinates \((QA_0,P)\) by \(G=\gcd(QA_0,P)\). Requiring the resulting target \(Q^2M_0C/G^2\) to be integral forces \(G\in\{1,3\}\). Indeed, \(G\) is a power of 3, and if \(G>1\), then \(3\nmid Q\) and \(v_3(M_0C)=2\).

- For \(Q\le25000\), a distinct fraction below \(b/25000\) is at distance at least \(1/(25000Q)\). The verified inequality \(2bq-1>q^2\delta\) puts \(b/q-\sqrt K<1/q^2\), so such a fraction cannot also be above \(\sqrt K\).
- For \(Q>25000\), the unnormalized residual satisfies \(P^2-DQ^2\ge EQ^2>R_2\), using \(\delta<E(2q+1)\).

Thus the normalized residual is at least \(R_2/9=r\), with equality at \(b/25000\). Separately, the continued-fraction replay confirms the same minimum **through \(Q_\star\) inclusive** for positive residuals with \(P\ge0\), even without the upper-\(\sqrt K\) condition. A competing residual at most \(r\) would force \(|P^2-DQ^2|\le R_2\), hence a convergent by Legendre’s criterion. The five checked denominators are \(1,2,12499,25000,Q_\star\), and only \(25000\) qualifies.

The inline evidence gives finite inequalities for a two-coordinate Taylor argument but does not specify its entire family and normalization. I verified a precise version independently. For the two ordinary binomial truncations of \(\sqrt H,\sqrt K\), with least common denominator \(Q\) and normalization restricted to \(G^2\mid M_0\), the same positive-residual minimum holds. If the first truncation order is positive, real spacing gives \(Q>3^{157}\), and \(G^2\le441\). Second-coordinate orders 0 through 2 give an excess greater than 1 before denominator clearing, so their normalized residual exceeds \(r\). At order 3 and higher the two squared truncation excesses sum to less than 1, so the signed residual is negative. First-coordinate order zero is the fixed-coordinate theorem above.

### Signed bridge and donor checks

The identity and inverse are correct with the coefficient \(L\). Substituting the inverse recovers \((x,y,z)=(1,2,1)\) in the \(n=5,a=b=2\) control. I also independently verified primitive controls with \(k=1,2,13\), obtained from \((a,b)=(2,2),(2,3),(3,5)\). Their bridge triples are \((1,-2,-2),(3,-1,-5),(8,-1,-21)\). The primitive Gaussian decoder is valid. Each odd prime power of \(k\) is selected in exactly one Gaussian orientation, and the ramified factor over 2 contributes exactly its required norm.

- **Old residual \(R_1\).** Trial division certifies \(22106431\) prime. It divides \(R_1\) exactly once, is coprime to \(C\), and \(C\) is nonsquare modulo it. The multiplier \(4M_0\) is square modulo the same prime, so the obstruction survives that scaling.
- **New residual \(r\).** Here \(v_3(r)=1\) and \(C\equiv2\pmod3\), which obstructs \(U^2+rV^2=CW^2\). But \(n\equiv1\pmod3\), so \((\sqrt n,0,1)\) is a point on \(U^2+rV^2=nW^2\) over \(\mathbb Q_3\).
- **Correct bridge, \(k=1\).** The \(7\)-adic veto checks out. In a primitive local solution, \(v_7(n)=2\) forces \(U,V\) divisible by 7, and \(W\) a unit. Since \(r\equiv3\pmod7\), the equation forces \((k/7)=-1\). I independently checked the separate integer square-gap inequality \(4(n-\lfloor\sqrt n\rfloor^2)>r^2\).

Neither donor prime divides \(C\), and \(\gcd(r,C)=1\). The donor tests therefore furnish no inert obstruction to the literal cofactor.

### Denominator floor

The floor \(Q\ge6\cdot3^{157}+1\) is proved for the stated sector \(\alpha\ge\sqrt H,\ \beta\ge\sqrt K\). Minimality of \(Q\) and \(v_3(M_0C)=2\) force \(3\nmid Q\) and both numerators divisible by 3. Consequently the positive gap \(QA_0-P\) is at least 3. Combining this with \((A_0-1)^2<H\) gives \(Q>6\cdot3^{157}-3^{-112}\), and the \(3\)-adic unit condition removes the integer endpoint. This bound has **no application to rational points outside the specified sector**.

Run `python3 -I -B verify.py` for the short exact arithmetic. The fixed-coordinate theorem and sector denominator floor do not decide literal C.
