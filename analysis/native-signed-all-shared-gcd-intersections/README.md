The signed discrepancy now sums over **all compatible shared gcds**, with a power saving even after taking the absolute value of each gcd chamber’s signed error. The result also handles inert squarefree divisors that share primes with the small square-root cell. The published Bettin–Chandee bound gives the result through \(D\le X^{0.51}\). Pascadi’s preprint gives the separate extension through \(D\le X^{0.52}\).

### All-gcd physical estimate

Let \(I=(X,X+Y]\), with \(X/\log^C X\le Y\le X\), and keep distinct native shifts \(s,t\) whose constituent powers are at most \(X^{b_1}\), for fixed \(b_1<1/2\). Let \(n\equiv a_*\pmod W\) be the physical cell, where \(W\le(\log X)^K\). Write \(\Delta=t-s\).

For \(\sqrt X\le D\), take \(u\in(U,2U]\) and \(v\in(V,2V]\), with \(D/(\log X)^K\le U,V\le D\), and initially impose \((uv,W)=1\). Let \(N(u,v)\) count the integers in \(I\) in the cell with \(u\mid n-s\) and \(v\mid n-t\). For each \(h\), allow separate bounded weights \(|\alpha_{h,u}|,|\beta_{h,v}|\le1\). On a compatible chamber define
\[
 E_h=\sum_{\substack{(u,v)=h\\(uv,W)=1}}
 \alpha_{h,u}\beta_{h,v}
 \left(N(u,v)-\frac{Yh}{Wuv}\right).
\]
If \(h\nmid\Delta\), the chamber is physically empty and its CRT term is zero. Then
\[
 \boxed{\displaystyle \sum_{h\mid |\Delta|}|E_h|
       \ll X^{1-1/500}.}
\]
This is absolute summation **across gcd chambers**. Within each chamber the arithmetic weights retain their signs.

### Rescale the chamber and its frequency cutoff together

For \(h\mid\Delta\), write \(u=hm,\ v=hn\), with \((m,n)=1\), and use the integer variable \(z=(N-s)/h\) for the physical integer \(N\). Its exact interval and cell are
\[
 \frac{X-s}{h}<z\le\frac{X+Y-s}{h},\qquad
 z\equiv(a_*-s)h^{-1}\pmod W.
\]
The two congruences become \(m\mid z\) and \(n\mid z-\Delta/h\). At a physical endpoint \(T\), the reciprocal floor phase is therefore
\[
 \frac{T-s}{Whmn}
 -\frac{(\Delta/h)\overline{Wm}}n
 -\frac{j_0\overline n}{W},
\]
where \(j_0\) is fixed on the chosen \(m\bmod W\) class. Subtracting the two linear terms gives exactly \(Yh/(Wuv)\). The transformed endpoints stay rational throughout the floor calculation.

Put \(\kappa=1/400\) and \(G=D^2X^{-1+\kappa}\). For \(h\le G\), use the chamber-dependent cutoff
\[
 H_h=\max(2,\lceil G/h\rceil).
\]
The number of modulus pairs is \(O((D/h)^2)\), so the first Erdős–Turán charge is \(O(X^{1-\kappa}/h)\). Also, for \(\ell\le H_h\), the moving real phase has parameter \(O(\ell Xh/(WUV))\), which is at most \(X^\kappa\) times a polylogarithmic factor. The previous Fourier separation of the endpoint factor thus costs at most \(X^{\kappa/2}\) times a polylogarithmic factor.

The reciprocal numerator satisfies
\[
 |\ell\Delta/h|\ll (D/h)^2 X^{-1+\kappa}|\Delta|.
\]
This is within the published singleton-numerator bound at the rescaled lengths, including their polylogarithmic ratio. It is also \(o((D/h)^{4/3})\) in the preprint range. The resulting fraction bounds, after splitting the physical residue classes, are \((D/h)^{2-\delta+\varepsilon}\) times polylogarithmic factors, with \(\delta=1/20\) for Bettin–Chandee and \(\delta=1/12\) for Pascadi. [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1](https://arxiv.org/pdf/1502.00769) · [Pascadi, *Sums of Kloosterman fractions and applications*, Theorem 1.1, preprint](https://arxiv.org/pdf/2611.34917)

Summing the small-gcd bounds uses \(\sum_{h\le G}h^{-1}\ll\log X\) and \(\sum_h h^{-2+\delta-\varepsilon}<\infty\). For \(h>G\), each physical progression has endpoint discrepancy at most one, and the number of pairs is \(O((D/h)^2)\). Even summing over every integer \(h>G\) costs \(O(D^2/G)=O(X^{1-\kappa})\). The combined bound is
\[
 X^{1-\kappa}(\log X)^{O(1)}
 +D^{2-\delta+\varepsilon}X^{\kappa/2}(\log X)^{O(1)}.
\]
At the two stated upper ranges, the second exponent before \(\varepsilon\) is \(0.99575\) and \(0.9979166\ldots\), respectively. Both leave room for the claimed \(X^{1-1/500}\) bound.

### Primes already present in a square-root cell

For the actual inert Möbius coefficients, start with the original physical progression and the guards \(d^2\mid N-s,\ e^2\mid N-t\), where \(d,e\) are polylogarithmic. Call their combined modulus \(W\). The required tests are \(u\mid(N-s)/d^2\) and \(v\mid(N-t)/e^2\).

On squarefree support write \(u=u_0u_1,\ v=v_0v_1\), where \(u_0=(u,\operatorname{rad}W)\) and \(v_0=(v,\operatorname{rad}W)\). For each fixed \(u_0,v_0\), absorb the exact congruences
\[
 N\equiv s\pmod{d^2u_0},\qquad N\equiv t\pmod{e^2v_0}
\]
into the physical cell. Their consistency is an ordinary CRT test. The resulting modulus \(W'\) is polylogarithmic and has the same prime support as \(W\). The remaining \(u_1,v_1\) are units modulo \(W'\), so their quotient-divisibility tests reduce to \(u_1\mid N-s,\ v_1\mid N-t\). Their dyadic scales are \(D/u_0,D/v_0\), and the original gcd is exactly \((u_0,v_0)(u_1,v_1)\).

There are only polylogarithmically many such partitions and small-root pairs. They can be summed within the same power-saving bound by using the exponent slack above. This retains the literal CRT period \(\operatorname{lcm}(W,d^2u,e^2v)\) on every compatible pair. It covers the full shared-gcd partition of these near-root divisor blocks. Other modulus ranges and the full Boolean pair estimate remain open.

### Exact replay

The control uses actual shifts \(754=3^6+5^2\), \(449674=3^{10}+5^8\), and \(244199674=3^{10}+5^{12}\). It checks a free shared gcd \(67\), an incompatible case at that gcd, and a shared prime \(43\) inside the square-root cell. Both live cases check the moving reciprocal floors at exact CRT endpoints.

Run `python3 verify.py` to replay the exact CRT endpoint control.
