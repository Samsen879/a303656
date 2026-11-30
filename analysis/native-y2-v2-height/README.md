# Original native cubic: a finite-height obstruction for a square denominator in the v² slice

This result concerns the native integer evaluation, not merely the sign of the formal x² coefficient in #1298. It does not cover R not divisible by v², larger coefficient boxes, or arbitrary denominators.

Use \(E=20186395111860173428050,\ U=696150,\ W=156026934144900,\ K=E-U(127\cdot103\cdot131\cdot151+1)/2\). The six native inputs are
\[
(x,y,u,z,v,w)=(3^{E/2},5^{E/2},3^{(K+U)/2},5^{U/2},3^{K/2},5^{(U+W)/2}).
\]
Suppose the three homogeneous cubic \(F_i\) have Gaussian integer coefficients, each real and imaginary part bounded by \(B=2^{18981}\). They have \(y\)-degree at most two and their \(y^2\) coefficients belong to the span of \(z,w\). Suppose both full identities hold formally:
\[
N(F_i)-N(F_0)=v^2D\Delta_i,\qquad
(\Delta_1,\Delta_2)=(x^2+y^2-u^2-z^2,\ x^2+y^2-v^2-w^2).
\]
Then there is no nonzero integer \(c\) with \(v^2D_{\rm nat}=(cT)^2\) for \(T=t_y y+t_z z+t_w w\), \(t_y\ne0\), and \(\max |t_i|\le2^{21130}\).

Indeed the coefficient of \(y^4\) on the left is independent of formal \(v\) and must be divisible by \(v^2\), so it vanishes. The \(y^3,y^2\) coefficients determine the two coefficients in \(D=D_1y+D_0\) integrally by stripping \(v^2\); \(D_1\in(z,w)\) follows from the \(y^2\) coefficients of the cubics. A homogeneous cubic in six variables has at most 56 monomials. The sum of absolute values of coefficients of the difference of norms, and hence of \(D\), is at most \(2(112B)^2<2^{15}B^2\). Every monomial in \(D\) evaluates at most \(x^2\): \(u,v,z,w\le x\), and any occurrence of \(y\) is accompanied by \(z\) or \(w\); \(yw<x^2\) follows from \(5^3<3^5\) and \(5(U+W)<E\). For \(D_{\rm nat}>0\), then \(\sqrt{D_{\rm nat}}<2^{18989}x\).

The attached exact lattice calculation excludes divisibility by \(3^{40000}\) of \(T/5^{U/2}\). It verifies the lattice determinant, all basis congruences and three exact orthogonalized squared lengths greater than \(3\cdot2^{42260}\); these exclude every nonzero vector in the stated coefficient box. Also \(|T|>y/2\), since the two lower terms have sum at most \(2^{21131}w<y/2\). Thus \(|T|/\gcd(T,v)>y/(2\cdot3^{40000})>2^{18989}x\), using \(y/x>2^{E/4}\). If equality in the asserted square relation held, then \(cT/v\) would be a nonzero integer divisible by \(T/\gcd(T,v)\) and of absolute value \(\sqrt{D_{\rm nat}}\), a contradiction.

Replay: `g++ -O3 check.cc -lgmpxx -lgmp -o check && ./check`. Independently reproduced: `42264 42266 42268 PASS`.
