# Literal H91 marked degree-eleven branch: local Q11 lift and Q7 obstruction

**The literal marked degree-eleven branch is excluded over \(\mathbf Q_7\), hence over \(\mathbf Q\).** The depth-two solution over \(\mathbf Q_{11}\) is a genuine local map. The independent obstruction at 7 rules out a shared rational \((N,M)\), even before applying the conditions at 17, 19, and 43. The rational \(w_1\) Kummer question at other degrees remains open.

The proof is paired with the exact arithmetic verifier in this draft.

## Portable \(\mathbf Q_{11}\) certificate

Use the literal \(f=x^3+ux+v\), \(J=-27v\), \(T=11(391600w+782401)/3\), and \(D=JT\). Write
\[
\begin{aligned}
G&=(xM+N)^3+u(xM+N)M^2+vM^3,\\
Q&=f^2M^4-6xfN^2M^2-8fN^3M-(3x^2+4u)N^4,\\
P&=xQ+4NfG.
\end{aligned}
\]
For \(p=11\), take
\[
M=pA+p^2Bx,\qquad
N=1+(-pA+p^2C)x+(-p^2B+p^4D_*)x^2 .
\]
Put \(Q_h(z)=z^{10}Q(1/z)\), \(F_n(Z)=Q_h(pZ)/p^8\), and \(F_t(W)=Q_h(p^2W)/p^{14}\). The eight scalar equations are
\[
Q(pX)/p=Q'(pX)/p=F_n(Z)=F_n'(Z)=F_t(W)=F_t'(W)=0,
\qquad W=U+V\sqrt2.
\]
The seed for \((A,B,C,D_*,X,Z,U,V)\) is \((6,10,8,7,0,4,0,3)\).

These equations are integral polynomials in the indicated scalings. For the reciprocal equation, put \(A_0=m_1+m_0z\), \(H=A_0+z^2N(1/z)\), \(U_0=uz^2\), and \(V_0=vz^3\). The leading terms of \(Q_h\) are \(H^3(4A_0-3H)+4V_0A_0^4\). The other terms are
\[
(U_0+V_0)^2A_0^4+(4U_0-12V_0)HA_0^3+
(-6U_0+18V_0)H^2A_0^2+(8U_0-8V_0)H^3A_0-4U_0H^4 .
\]
At \(z=p^2W\), the valuations of \(A_0,H,U_0,V_0\) are bounded below by \(2,4,5,6\). Thus the two displayed leading terms give the reduction of \(F_t\), namely \(4B((W^2+CW+D_*)^3+\bar v B^3W^3)\). The neck reduction is \(Z^6(4B+4AZ-3Z^2)\). The main value and derivative reduce to \(-4u/p-8vA\) and \(-6X\). The seed satisfies all equations, and the Jacobian determinant is \(6\bmod 11\). Multivariate Hensel gives an exact solution.

The main and neck double roots and the conjugate tail double roots account for eight degrees of \(Q\). The simple tail residues \(3,6\) lift to two rational roots and account for the other two. The leading coefficients of \(P,Q\) are \((m_1+n_2)^4\) and \((m_1+n_2)^3(m_1-3n_2)\), both nonzero. The root of \(M\) lies in the neck, where \(H/p^2\) is a nonzero square of its scaled inverse coordinate. Also \(N\equiv1\bmod11\) at every cubic root. These give \(\gcd(N,M)=\gcd(f,N)=1\), so the exact branch gcd identity gives \(\gcd(P,Q)=1\).

For \(S\) the monic product of the four doubled factors, \(\delta=DQ/S^2\) has the required branch class and its conic has a point at either simple root. The identities
\[
P-\alpha Q=(x-\alpha)
\bigl(fM^2+2(x^2+u)NM+xN^2+(2xNM+2N^2)\alpha+2NM\alpha^2\bigr)^2
\]
give the ordinate map by multiplication over the three cubic roots. Together with \(\deg(P/Q)=11\), this proves the claimed local morphism.

## Independent obstruction at 7

The exact residues of \(u,v,J,T,D,\operatorname{disc}(f)\) are \((1,3,3,5,1,5)\). The target has good reduction of trace \(-2\), and \(\bar f=(x-5)(x^2+5x+5)\).

An optimal degree-eleven quotient identifies the target’s \(11\)-torsion with the complement’s. A potentially good additive complement would have nontrivial finite inertia of order prime to 11, which cannot disappear modulo 11. A potentially multiplicative complement with unramified \(11\)-torsion would have Frobenius trace \(\pm8\bmod11\), incompatible with \(-2\). Thus the complement has good reduction. Hasse and the trace congruence force its trace to be \(-2\) as well. The Jacobian consequently has good reduction and Weil coefficients \((a_1,a_2)=(-4,18)\). [Serre–Tate, good reduction](https://annals.math.princeton.edu/1968/88-3/p05), [Kani, elliptic subcovers](https://www.queensu.ca/academia/kani/research)

The branch square class forces even common valuation of \(\delta\). Odd common valuation would force its primitive quadratic reduction to vanish at all three cubic branches, which are unramified and distinct. After square normalization, good Jacobian reduction leaves three patterns. [Dokchitser–Dokchitser–Maistret–Morgan, Theorem 10.3(5)](https://link.springer.com/article/10.1007/s00208-021-02319-y)

- **Smooth.** At \(5\), the quadratic value must be nonsquare. At the quadratic cubic branch, it must be a nonzero square in \(\mathbf F_{49}\). The 14 smooth classes passing those tests all miss \((-4,18)\).
- **Triple at infinity.** The primitive quadratic reduces to a nonsquare constant, by its value at \(5\). The main component is the nontrivial twist of the target and has trace \(+2\), incompatible with the required Weil polynomial.
- **Triple at \(5\).** The main component must have trace \(-2\), so it is the target in the same cubic coordinate. The main map fixes the labeled 2-torsion: the two nonrational branches and infinity have their prescribed images, which also determines the image of the node. Both components are nonconstant, since the cubic branch and quadratic branches on the tail have different images. The degrees sum to 11. Writing Frobenius as \(\pi=-1+\sqrt{-6}\), the target’s endomorphism ring is the maximal order \(\mathbf Z[\sqrt{-6}]\), with degree \(a^2+6b^2\). The odd main degrees below 11 are \(1,7,9\). Degree 7 acts as \(\pi\) on the labeled 2-torsion, so only \(1,9\) remain. [Tate, endomorphisms over finite fields](https://paperzz.com/doc/7265251/endomorphisms-of-abelian-varieties-over-finite-fields)

For main degree 1, the reduced abscissa is \(x\). The exact equality \(P-xQ=4NfG\) forces \(\bar N=0\) or \(x+\bar N/\bar M=5\). In the latter case \(\bar Q=(x-5)^2\bar M^4\bar f'(5)^2\), and in the former \(\bar Q=\bar f^2\bar M^4\). Both have order at most 6 at \(5\). The degree-ten tail would contribute ten roots of a generic fiber polynomial specializing to \(5\), a contradiction.

For main degree 9, the abscissa is multiplication by \(3\). Its necessary polynomial identity is
\[
NG\psi_3^2+2KQ=0,
\]
where \(\psi_3=3x^4+6ux^2+12vx-u^2\) and \(K=x^6+5ux^4+20vx^3-5u^2x^2-4uvx-8v^2-u^3\). The projective census with \(\bar M\ne0\) leaves one tuple after evaluation at all seven residues, \((\bar N,\bar M)=(1+3x+3x^2,6+x)\). The coefficient of \(x\) in the identity is **3**, so this tuple fails the polynomial test. The case \(\bar M=0\) has degree at most 3. This excludes the finite cluster at every depth.

An exact scope control at 7 is \(N=1,M=0\). It gives a genuine degree-three map with the same literal target and branch square class. Its conic has a local point by the simple root \(x=1\bmod7\), and its Weil coefficients are \((2,6)\).


## Scope and independent arithmetic

This addresses the stated marked degree-eleven branch with the literal original target and branch class, and the displayed marked rational function normal form. It does not extinguish every degree, a different resultant branch, or the rational Kummer question. The two local fields are deliberately not substituted for one another. The 7-adic exclusion uses the good-Jacobian compact-type reduction assumptions derived in the proof, not just the finite census.

Run `python3 -I -B verify.py` for the independent literal Hensel determinant and two local depth checks, residue counts, compact-type arithmetic tests and finite-field degree-nine polynomial countercheck. The finite verifier supplies the arithmetic inputs; it is not a machine-formalization of the finite-flat or semistable-reduction arguments.
