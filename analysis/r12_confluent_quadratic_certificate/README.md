# Confluent coefficient certificates at nonunit-separated quadratic slices

Two slice values can miss a certificate obstruction when the roots coincide modulo \(p\). Over \(\mathbb Z/3^6\mathbb Z\), I found two original norm-difference systems with identical values at **every physical root of the quadratic**. Their first nonzero constant certificates are \(3^4\) and \(3^5\), respectively. The missing information is the coefficient in the nilpotent direction.

### Confluent certificate

Write \(S=(\mathbb Z/p^k\mathbb Z)[Z]\) and \(Q=(U-a)(U-b)\). Set \(V=U-a\), \(\delta=b-a\), and \(v=\min(k,v_p(\delta))\). Modulo \(Q\), the coefficient ring is free on \(1,V\), with \(V^2=\delta V\). Evaluation at the two slices sends
\[
c_0+c_1V\longmapsto(c_0,c_0+\delta c_1).
\]
Its image consists of pairs whose difference is divisible by \(\delta\). Its kernel is \(p^{k-v}S\,V\). At a double root, the entire \(V\)-coefficient is invisible to evaluation.

Write \(H\equiv h_0+h_1V\pmod Q\). For any constant \(c\), a coefficient certificate \(AQ+BH=c\) exists exactly when
\[
h_0 b_0=c,\qquad h_1b_0+(h_0+\delta h_1)b_1=0
\]
has a solution in \(S\). The multiplier \(B\) can then be taken as \(b_0+b_1V\), with \(A=(c-BH)/Q\). The required second coordinate is the **integral divided difference**, computed directly from the Hasse coefficients of \(H\) at \(a\):
\[
h_1=\sum_{j\ge1}\delta^{j-1}H_j(a,Z).
\]
At a double root this is \(H'_U(a,Z)\). For a cubic, the three contributing jets need precisions \(p^k,\ p^{\max(k-v,0)},\ p^{\max(k-2v,0)}\), respectively. Ordinary slice values modulo \(p^k\) recover only \(h_1\bmod p^{k-v}\).

When \(h_0,h_1\) are scalars, the first exponent \(t\) for a constant \(p^t\) is explicit:
\[
t=\min\!\left(k,\ v_p(h_0)+
\max\{0,v_p(h_0+\delta h_1)-v_p(h_1)\}\right).
\]
All valuations are clipped at \(k\), and \(t=k\) denotes the zero ideal of constants. The first equation fixes the valuation of \(b_0\) for a nonzero target. The second tests whether the resulting \(h_1b_0\) is divisible by \(h_0+\delta h_1\).

The two-by-two test also works when a repeated root modulo \(p\) has no split lift. Write \(Q=V^2-\delta V-\epsilon\), with \(\delta,\epsilon\in pR\). The multiplication matrix of \(H\) becomes
\[
\begin{pmatrix}h_0&\epsilon h_1\\ h_1&h_0+\delta h_1\end{pmatrix}.
\]
Solve it against \((c,0)^\mathsf T\). This requires no choice of roots over the working ring.

### Sharp original-equation obstruction

Take \(p=3,\ k=6\), and
\[
Q=U(U-27),\qquad H_0=81,\qquad H_1=81+27U.
\]
The physical roots of \(Q\bmod729\) are exactly the 27 multiples of \(27\). Both second rows take the value \(81\) at all of them. The coefficient threshold is nevertheless \(4\) for \(H_0\) and \(5\) for \(H_1\). For \(H_1\), a certificate for \(81\) would force \(b_0\equiv1\pmod9\) and \(27b_0+81b_1=0\pmod{729}\), which is impossible. At the next valuation, \(B=3-U\) works:
\[
Q+(3-U)H_1\equiv243\pmod{729}.
\]

For the original realization, let \(D(x,y)=(x+y)^2-(x-y)^2\), fix \(x_0\equiv1,\ X\equiv0\pmod9\), and impose the gauge \(x_0-1=0\). Use the original rows
\[
D(X,X-243x_0),\qquad D(9x_0,729x_0+sX),\qquad s\in\{0,27\}.
\]
After \(X=9U\) and the gauge, these are \(4\cdot3^4 Q\) and \(4\cdot3^4 H_i\). Both original systems have exact counts \(81,0,0\) modulo \(3^8,3^9,3^{10}\) in that parent. Thus the physical counts and slice values agree, while coefficient ideal membership differs at the fixed working precision.

### Exact degree law

For \(Q=U(U-\delta)\), \(H=1+UZ\), and \(1\le v\le k\), the minimum total multiplier degree for a **coefficient identity** is
\[
\boxed{1+\lceil k/v\rceil}.
\]
Put \(J=\lceil k/v\rceil\) and \(T=\sum_{j=0}^{J-1}(-\delta Z)^j\). Then \(A=Z^2T,\ B=1-UZT\) give \(AQ+BH=1\). The reduced multiplier \(B\bmod Q\) is unique, and its term \(UZ^J\) has nonzero coefficient. Reduction by this monic \(Q\) cannot raise total degree, giving the matching lower bound. The exact double root has \(v=k\) and degree two. These are original norm-difference rows after the same gauge and scaling, using \(D(X,X-9\delta x_0)\) and \((X+T_0)^2+(18x_0)^2-(X-T_0)^2\), with \(T_0=9Z\).

At \(p=3,k=3,\delta=3\), the coefficient minimum is four, but the minimum for **equality on physical residues** is three. The polynomial \(g(Z)=24Z^2+10Z\) satisfies \((1+3Z)g(Z)=Z\bmod27\) at every integer \(Z\). Use \(A=Zg,\ B=1-Ug\). Conversely, the values of \(B\) at \(U=0,3\) imply that \((B(3,Z)-B(0,Z))/3\) represents \(-Z/(1+3Z)\bmod9\). Its second finite difference is nonzero modulo \(9\), so \(B\) must have total degree at least three.

I ran this standard-library replay for the scalar obstruction and the physical degree control:


Run `python3 -B verify.py` for the exact norm-difference examples and an independent exhaustive check of the scalar threshold over all coefficient pairs for \(\delta=0,3,9\bmod27\). The hidden coordinate is an integral Hasse divided difference, not a choice of a quotient of approximate slice values. These are local coefficient and physical-residue statements at the stated precisions, no global or integer lifting assertion.
