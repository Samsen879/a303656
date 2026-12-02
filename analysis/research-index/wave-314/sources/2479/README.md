# Exclude the literal (3,3) rational-coordinate identity

## Literal setup and the genus-one and genus-two exclusions

Use
\[
\begin{gathered}
w=145136801226917022041956472894336429954,\\
a_0=11000w^2+35600w-15989,\quad b_0=40000w^2-492800,\quad c_0=-640000,\\
u=b_0-a_0^2/3,\quad v=2a_0^3/27-a_0b_0/3+c_0,\quad f(X)=X^3+uX+v,\\
J=-27v,\qquad T=11(391600w+782401)/3,\qquad D=JT.
\end{gathered}
\]
We consider nonconstant \(x,z\in\mathbf Q(t)\) satisfying \(D f(z)/f(x)\in\mathbf Q(t)^{\times2}\). The normalization of \(JY^2=f(x(t))\) maps to the literal twists \(E_J\) and \(E_T\) with degrees \(\deg x,\deg z\).

The cubic has group \(S_3\), by irreducibility modulo 19 and nonsquare discriminant modulo 7. On a cubic coordinate, each of the four target branch fibers contributes one or three odd points, and the three cubic fibers are conjugate. Thus the possible genera are \(1,2,4,5\).

At the good primes 17 and 59 the two twist traces are \((-5,5)\) and \((4,-4)\). A genus-one common cover would make the twists isogenous. For a genus-two common cover, an optimal elliptic quotient of degree \(n\) has a complement isogenous to the other twist. The two elliptic \(n\)-torsion groups identify by polarized pullback. Subtracting their Frobenius equations shows that the prime-to-17 part of \(n\) divides 10 and the prime-to-59 part divides 8. Therefore \(n\mid2\). A degree-three map from genus two would itself be optimal, since the alternative factorization would require a degree-one map to an elliptic curve. This excludes genus two. [Kani, complementary elliptic subcovers](https://www.queensu.ca/academia/kani/research)

## The \((3,3)\) closure

**Equal pole divisors.** In either remaining genus, equal poles and the common odd branch support give \(f(z)/f(x)=\kappa\) constant of square class \(D\). Indeed, genus four has nine simple finite zeros on both sides and one common rational odd pole, and genus five has twelve simple branch points from which one subtracts the common pole divisor. The plane cubic \(f(Z)=\kappa f(X)\) is smooth. At infinity the leading terms preclude singularities. At a finite singular point the critical values must be drawn from \(v\pm(2u/3)\sqrt{-u/3}\). Their ratio can be rational only if it equals its inverse, hence is \(\pm1\), which would force one of the nonzero terms to vanish. The same-critical-value ratio \(1\) has the wrong square class. Here \(-u/3\) is nonsquare and \(v_{29}(D)=1\). A smooth plane cubic admits no nonconstant rational parametrization.

### Genus four

There are nine simple preimages of the cubic roots and one common rational odd pole. Each pole partition is \(3\) or \(2+1\). Simultaneous \(S_3\) action gives diagonal and off-diagonal counts with \(d+2e=3\). The diagonal-only case would give nine zeros of the numerator of \(x-z\), of degree at most six. Thus every entry of the \(3\times3\) grid occurs once.

The grid implies that \(x,z\) generate the parameter field. Otherwise the prime degree of \(x\) would make \(z\) a function of \(x\). The image has bidegree \((3,3)\), and its affine equation is
\[
 f(X)h(Z)+f(Z)j(X)=0,\qquad \deg h,\deg j\le2.
\]
To obtain it, divide by the two monic cubics. The remainder has bidegree at most \((2,2)\) and vanishes on the grid. The common pole kills the \(X^3Z^3\) term, allowing both factors to be made quadratic or lower. The restriction to \(X=\infty\) records the images of the \(x\)-poles with multiplicity. Thus \(h\) is constant for a triple pole, or proportional to \((Z-z_0)^2\) for a simple and a double pole. The analogous statement holds for \(j\). [Normalization and function fields](https://stacks.math.columbia.edu/tag/0BY1)

- **Triple and double.** Put the common pole at infinity and the double pole of \(z\) at zero. The common zeros give \(f(z)/f(x)=\lambda/t^6\). The image equation makes this proportional to \((x-m)^{-2}\), so \(x=m+\eta t^3\). Write \(z=\beta t+\gamma+\rho/t+\sigma/t^2\), with \(\beta\sigma\ne0\). In \(t^6 f(z)=\lambda f(x)\), coefficients \(8,7,4\) give \(\gamma=0,\ \rho=-u/(3\beta),\ -u\sigma=0\). This is impossible.
- **Double and double.** Put the double poles of \(x,z\) at \(0,\infty\), and the common simple pole at 1. The common zeros and image equation give \(z-z_0=kt^3(x-m)\). At \(t=1\) the leading ratio gives \(f(z)=k^3t^6f(x)\), so \([k]=[D]\). Write
  \[
  x=m+\frac{q}{t^2(t-1)},\qquad
  z=k\left(\ell+\frac{tq}{t-1}\right),\qquad
  q=at^2+bt+c,\quad acq(1)\ne0.
  \]
  The endpoints give \(f(m)=a^3\) and \(f(k\ell)/k^3=-c^3\). Set \(L=3(\ell-m)\), \(U=3\ell^2+u/k^2\), \(V=3m^2+u\). Expanding the identity and dividing by \(t-1\) gives
  \[
  (t^2+t+1)q^3+Lt^2q^2+(Ut-Vt^4)q(t-1)
    +(-c^3-a^3t^6)(t-1)^2=0.
  \]
  Coefficients \(1,7,2\) force \(U=3c(c+b)\), \(V=3a(a+b)\), and \(L=-3(a+b+c)\). Substitution leaves \(b(b^2-3ac)t^3(t-1)^2=0\).

Here is the all-depth 29-adic step for the double/double case. The literal inputs are \(u\equiv22,\ v\equiv0\bmod29\) and \(D\equiv24\cdot29\bmod29^2\).

If \(b=0\), then \(a^2=m^2+u/3\) and \(a^3=f(m)\). The eliminated polynomial \(f(m)^2-(m^2+u/3)^3\) has degree four and unit leading coefficient \(u\), forcing \(m,a\) integral. The residue equations have no solution.

Otherwise use
\[
 c=b^2/(3a),\quad b=(m^2+u/3)/a-a,\quad
 \ell=m-a-b-c,\quad u/k^2=3[c(c+b)-\ell^2].
\]
Write \(\nu=v_{29}\).

- For integral \(m\) and unit \(a\), the 26 residue rows determined by \(a^3=f(m)\) all give \(c(c+b)-\ell^2\ne0\). Thus \(\nu(k)=0\).
- For integral \(m\) and \(\nu(a)=s>0\), the reduced root of \(f\) is simple. Thus \(\nu(b)=-s,\ \nu(c)=-3s\). With \(d=m-a-b\), the right-hand difference is \(c(b+2d)-d^2\), of valuation \(-4s\). Thus \(\nu(k)=2s\).
- For \(\nu(m)=-s<0\), put \(r=a/m-1\). Cubing gives \(\nu(a)=-s,\ \nu(r)=2s\) and \(m^2r=(u+v/m)/(3+3r+r^2)\). This yields \(\nu(b)=s,\ \nu(c)=3s,\ \nu(\ell)\ge2s+1\). The term \(c(c+b)\) of valuation \(4s\) dominates \(\ell^2\), so \(\nu(k)=-2s\).

All three valuations are even, contrary to \([k]=[D]\).

### Genus five

The two pullbacks of the binary branch quartic have the same twelve simple zeros. Unequal poles must be disjoint irreducible cubic divisors with the literal cubic residue field. Indeed, any pole of smaller degree or of a different cubic field would have to be a pole of the other map, forcing agreement of the whole pole divisor.

Each set of poles maps to the three cubic roots under the opposite coordinate, once each. For the six remaining points the simultaneous \(S_3\) counts satisfy \(d+2e=2\). Write \(x=P/A,\ z=Q/B\) in binary cubics and \(g(U,V)=U^3+uUV^2+vV^3\).

- **Two points per diagonal.** The sextic \(S=PB-QA\) has those six zeros. Thus \(g(P,A)=cBS\) and \(g(Q,B)=dAS\). At \(A=0\), \(c=(P/B)^2\), and at \(B=0\), \(-d=(Q/A)^2\). Each is a rational number square in a cubic field, so each is a rational square. The twist ratio has class \(d/c=-1\) modulo squares, excluded at 29.
- **One point per off-diagonal.** With infinity included, the image contains all twelve off-diagonal entries of a four-by-four grid and is birationally parametrized. In the \((3,3)\) Lagrange basis its equation has only \(L_i(X)L_i(Z)\) terms, hence is symmetric. Exchange induces a rational involution \(\sigma\) of the parameter line with \(z=x\circ\sigma\). Represent it by \(M\) with \(M^2=eI\). The pulled-back binary quartic \(F_x=A g(P,A)\) has degree twelve and satisfies \(F_x\circ M=\lambda F_x\), with \([\lambda]=[D]\). At a fixed eigenline the form is nonzero because equal labels occur at none of its zeros. Evaluation there gives \(\lambda=\mu^{12}=e^6\), a rational square. This too is excluded at 29. [Normalization and function fields](https://stacks.math.columbia.edu/tag/0BY1)

## New case \((3,4)\)

The same degree argument leaves genera four and five. For the quartic coordinate, let \(a,b\in\{0,2,4\}\) count odd points in each cubic fiber and the infinity fiber. Genus four requires \(3a+b=10\), hence \((2,4)\). Genus five requires \(3a+b=12\), hence \((4,0)\).

**Genus four is excluded.** The quartic has four simple poles. One is the unique rational odd point of the cubic coordinate, and the other three map under \(x\) to the three cubic roots, each once. The six remaining points have cubic incidence row and column sums two.

The pullback images of the two elliptic 2-torsion groups are orthogonal in the source Jacobian, since the adjoint composite is a homomorphism over \(\mathbf Q\) between the nonisogenous twists. Pairing the classes of the differences between finite labels \(i,j\) and infinity gives intersection parity \(m_{ij}+1+0+1\). In the even-subset description of hyperelliptic 2-torsion, the pullback of each difference uses the odd points of its two fibers, since even multiplicities contribute whole hyperelliptic fibers. Thus every \(m_{ij}\) is even. Equivariance forces two in each diagonal entry. [Hyperelliptic Weil pairing](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70066)

Write \(x=P/A,\ z=Q/B\) with \(A=s a^2,\ B=s b\), where \(s\) is the common odd pole factor, \(a\) is linear, and \(b\) is the irreducible cubic of the other quartic poles. The sextic \(S=Pb-Qa^2\) has the six diagonal zeros. Each quartic cubic fiber has a unique repeated point, in partition \((2,1,1)\) or \((3,1)\); the three repeated points give a rational cubic \(C\). Therefore
\[
g(P,A)=c_1 bS,\qquad g(Q,B)=c_2 C^2S.
\]
At \(a=0\), \(c_1=(P/b)^2\) over \(\mathbf Q\). At \(b=0\), \(-c_2=(Q/(Ca))^2\) in the cubic residue field, hence is a rational square. The quotient \(f(z)/f(x)\) has class \(c_2/c_1\), a negative square, contrary to \(v_{29}(D)=1\).

**Scope.** This excludes all literal rational-function identities of degrees (3,3) and the genus-four normalization in degrees (3,4). The genus-five (3,4) case and isolated rational w1 points remain open. The verification script independently checks the literal cubic, both Frobenius trace pairs, twist valuation and every finite 29-adic control. Run `python3 -B verify.py`.
