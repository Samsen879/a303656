# Make H91 same-kernel spacing effective with a quadratic cutoff

**An explicit cutoff is \(N(R)=800(6R+5)^2\).** For every integer \(R\ge1\), if \(n\ge N(R)\) and \(n\le\ell\le Rn\), then \(W_n\) and \(W_{n+\ell}\) have different squarefree kernels. A rational upper slope can use its ceiling.

Combined with the earlier exclusion for \(0<\ell<n\), this gives a **diverging effective spacing factor** on the frozen orbit. Define
\[
 R_*(n)=\left\lfloor
 \frac{\left\lfloor\sqrt{\lfloor n/800\rfloor}\right\rfloor-5}{6}
 \right\rfloor .
\]
If two frozen indices \(t<t'\) share a kernel, then
\[
 S(t'-t)>(E+St)R_*(E+St).
\]
Thus the required Pell-exponent gap grows at least on the order of \(n^{3/2}\). Already \(R_*(E)>10^{112}\).

### Bounds that give the quadratic cutoff

Use the original integer determinant \(G\) for equal kernels, \(q=\gamma^2>10^{15}\), \(u=q^{-n}\), \(h=q^{-\ell}\), and \(h^2G/550^2=F(u,h)\). The previous bidisk bound \(|F|<4\) at radius \(10^{-3}\) applies. One simplification is that the **full** Taylor series of \(F\) is integral. With \(Q(z)=1+178z+z^2\), write the square root in its definition as \(1+2w(z)\), where
\[
 w+w^2=4400z^2/Q(z)^2,\qquad w(0)=0.
\]
The coefficient recursion gives \(w\in\mathbb Z[[z]]\), and the remaining inverses in \(F\) have constant coefficient one. Also \(F(0,h)=0\). [Original determinant, #1895](https://github.com/Samsen879/a303656/pull/1895)

Set \(L=6R+5\). Truncating at total degree \(L\), with the \(550^2\) factor included, gives a retained absolute coefficient sum below \(q^{2L+1}\) and an error after division by \(h^2\) below
\[
 q^{2L+3}q^{-(L+1-2R)n}.
\]
These follow by summing \(4\cdot1000^{i+j}\) over the retained and omitted degrees. There is a nonzero pure coefficient \(u^{i_*}\) with \(2R<i_*\le4R+4\). To see this, put \(P=Q^2+17600u^2\) and \(f=F(u,0)=1-4/(Q+\sqrt P)^2\). For the Taylor polynomial \(T_d\) of degree \(d=2R\), rationalization shows that \(u^4(f-T_d)\) times its radical conjugate is a nonzero polynomial of degree at most \(2d+8\). Thus the first omitted nonzero coefficient occurs by degree \(2d+4\). In particular \(L+1-2R\ge i_*+2\).

Subtract the integer Pell traces of the retained growing powers and the exponent-zero terms. Set \(K=2L+3\). Outside the lines where a source exponent or a signed pair difference has magnitude \(<K\), the residual exponents are separated by at least \(K\). The normalized sum after the first term has magnitude below \(q^{-2}\), and the selected pure coefficient bounds the first exponent by \(i_*n\). The Taylor tail is therefore smaller still at the asserted cutoff. The nonzero leading coefficient is an integer, while the entire unnormalized residual has magnitude below one.

### Uniform bound on every exceptional line

Each exceptional line has the form \(a n+b\ell=d\), with \(|a|,|b|\le2L\) and \(|d|<K\le3L\). A vertical line or one with slope outside \([1,R]\) can meet the band only for \(n\le3L\). For the others, write
\[
 n=n_0+rk,\qquad \ell=\ell_0+pk,\qquad
 0\le n_0<r,\quad 1\le r\le p\le2L.
\]
Then \(\ell_0=(p/r)n_0+\delta\), with \(|\delta|<3L/r\). Choose
\[
 B=2+\left\lceil\frac{3L}{rp}\right\rceil .
\]
On the circle \(|x|=q^{-B}\), \(x=q^{-k}\), both \(u=q^{-n_0}x^r\) and \(h=q^{-\ell_0}x^p\) are inside the analytic bidisk, in both embeddings of \(\mathbb Q(q)\). Crucially, **both \(rB\) and \(pB\) are at most \(9L\)**.

Let \(I(x)\) be the trace subtraction selected for large \(k\). A growing or constant source power has slope exponent \(e'=ir+(j-2)p\le0\), so \(j\le1\) and \(|e'|\le2p\). Its constant exponent is
\[
 e_0=(n_0/r)e'+(j-2)\delta,\qquad |e_0|\le10L.
\]
The choice of traces stabilizes for eligible points once \(k>6L/r\). Bounding \(G\) by \(4\cdot550^2|h|^{-2}\) and bounding \(I\) by the retained coefficient sum gives
\[
 |G-I|<q^{A},\qquad A=31L,
\]
on the circle, in both embeddings. The principal parts cancel. The resulting Taylor coefficients \(c_j\) of \(G-I\) are algebraic integers and satisfy \(|c_j|,|\bar c_j|\le q^{A+Bj}\).

If \(c_0\) is noninteger, the norm of its difference from a nearest integer gives distance \(>q^{-(A+1)}\). If \(c_0\) is an integer, the previous nonsquare-radical argument bounds the first nonzero degree after subtracting it by \(J=6(2r+p)\le36L\). The norm gives \(|c_j|\ge q^{-(A+Bj)}\) at that degree. A geometric tail bound in either case suffices once
\[
 k\ge 2A+B(2J+1)+3.
\]
In the integer-limit case it makes the residual strictly nonzero and smaller than one in magnitude. Translating this sufficient threshold back to \(n\) costs at most
\[
 n_0+r\bigl(2A+B(2J+1)+3\bigr)
 \le 772L^2+17L<800L^2.
\]
The dominant dependency is the product of the possible first nonzero degree \(J=O(L)\) with the weighted disk radius \(rB=O(L)\). Keeping the weight \(r\) with \(B\) is what gives the quadratic bound.


### Replay

Run `python3 -I -B replay.py protected.py`. Proposed uniform N(R)=800(6R+5)^2 implies growing spacing on the actual frozen Pell orbit, with initial effective factor >10^112 if the analytic proof passes independent audit. Exact integer cutoff, nontrivial original-W modular control, and protected 9/47/e73 all replayed. No tenth witness.
