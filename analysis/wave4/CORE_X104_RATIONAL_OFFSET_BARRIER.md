# CORE-X104 — Gaussian offsets near rational multiples

A303656 remains unresolved. Use the signed norm triple from [X101](https://github.com/Samsen879/a303656/pull/3929). The three squared lengths of \(z,z+U,z+V\) are \(r,r+A,r+B>0\), with \(r=n-3^c-5^d\), \(A=3^c-3^e\ne0\), \(B=5^d-5^f\ne0\) and nonnegative exponents. Require \(\det(U,V)\ne0\). All three shifts are legal at the same \(n\).

**Theorem.** For \(X\ge2\), \(H,L\ge1\), the number of targets \(n\le X\) admitting such a triple with
\[
 W=mV-\ell U,\qquad |W|\le H,\qquad
 1\le m\le L,\quad |\ell|\le L,\quad \ell\notin\{0,m\}
\]
is \(O_\epsilon(X^\epsilon L^2 H^2(1+\sqrt X H))\). The exponents and the rational coefficient may depend on \(n\). In particular the selector with \(H=n^\eta,L=n^\lambda\) misses a relative density-one subset of every fixed arithmetic progression when \(\eta,\lambda\ge0\) and \(3\eta+2\lambda<1/2\). Fixed slope sets give the same conclusion for \(\eta<1/6\), with the constant depending on the slopes.

## Exact gap identity and count

Expanding the squared lengths and using \(mV=\ell U+W\) gives
\[
 m^2 B-\ell mA=\ell(\ell-m)|U|^2+2m(z+V)\cdot W-|W|^2 .
\]
At a legal target, \(|z+V|\le\sqrt X\). Hence for fixed exponents, \(\ell,m,W\), the possible integers \(|U|^2\) lie in the interval with center \((m^2B-\ell mA+|W|^2)/(\ell(\ell-m))\) and radius \(2m\sqrt X |W|/|\ell(\ell-m)|\). The ratio \(m/|\ell(\ell-m)|\) is at most 2. For \(0<\ell<m\), the denominator is at least \(m-1\). Outside that range it is at least \(m+1\). Thus there are \(O(1+\sqrt X H)\) squared lengths. Each is a positive integer at most \(4X\) and has at most \(4\tau(|U|^2)=O_\epsilon(X^\epsilon)\) integral vectors by sum-of-two-squares factorization. There are \(O(H^2)\) choices for \(W\), \(O(L^2)\) slope choices, and \(O((1+\log X)^4)\) exponent choices.

## Integral selection and the target check

Reconstruct \(V=(\ell U+W)/m\) and require coordinatewise divisibility by \(m\). Put \(F=A-|U|^2,\ G=m(B-|V|^2)-\ell F\) and \(D=2\det(U,W)=2m\det(U,V)\). For \(D\ne0\) the exact candidate is
\[
 z=\frac{(F W_y-G U_y,\ U_x G-W_x F)}{D}.
\]
Indeed the two projection equations are \(2z\cdot U=F\) and \(2z\cdot W=G\). Require \(D\) to divide both signed numerators. For a prescribed target require \(|z|^2=n-3^c-5^d\) and the three positive residuals. For counting, each candidate yields at most one target, namely \(3^c+5^d+|z|^2\), and must pass those same height checks. The powers are used at their exact signed gaps throughout. No premise of a known norm is needed to test the candidate.

## A true power-gap family outside the small-determinant regime

For odd \(q\ge3\), set \(y=(1-q^2)/2\), \(z=(0,y)\), \(U=(q,1)\), \(V=(2q,4)\), and \(n=y^2+28\). Use \((c,d,e,f)=(1,2,0,1)\), so \(A=2\) and \(B=20\). The norm differences are \(q^2+2y+1=2\) and \(4q^2+8y+16=20\). All three residuals are positive. Here \(V-2U=(0,2)\) and \(\det(U,V)=2q\asymp n^{1/4}\). The Gaussian gcd is an associate of \(1+i\), since it divides \(2i\) and the two coordinates of \(U\) are odd with imaginary coordinate 1. These targets have gaps growing without bound and supply a sparse family rather than a progression.

The identity and both oriented numerators were independently replayed from the original three points in \([-2,2]^2\), deriving the gaps from their squared lengths and using five positive and negative rational slopes. All 64,440 comparisons agreed. The first 500 members of the displayed power-gap family were also checked directly. The theorem leaves triples with no short rational combination of the specified height outside its scope.
