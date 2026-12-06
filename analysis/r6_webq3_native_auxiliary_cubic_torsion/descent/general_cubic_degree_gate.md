# General cubic: the first possible elliptic covering degree is at least four

> **Status update for the literal M:** the lower-degree gate below has now been closed for all cubic polynomial basechanges by `all_cubic_ramified_torsion_gate.md`, using the two ramified primes1327 and2287. This file remains a valid general-m intermediate theorem; its former open-gate language in §4 must not be read as the final literal-M status. The first unexcluded polynomial degree is now4.

## Exact scope

Let \(m\in\mathbb Q^\times\), let \(r(t)\in\mathbb Q[t]\) have degree three, and suppose \(r(t)^2+m\) is squarefree. Put

\[
S:z^2=m(r(t)^2+m).
\]

This is a smooth genus-two curve. The following statements concern actual morphisms over Q from S to an elliptic curve in the certified Q-isogeny class of

\[
J_0:y^2=x(x+1)(x+9).
\]

They do not exclude all such morphisms. They identify a lower degree gate for a genuinely non-odd cubic basechange.

## 1. The infinity difference is an exact Galois-stable 3-torsion class

For the literal positive M and a depressed cubic \(r(t)=At^3+Bt+c\), smoothness has an exact test:

\[
\operatorname{Disc}_t(r(t)^2+M)=-64A^8M^3\left[(4B^3+27A(c^2-M))^2+2916A^2c^2M\right].
\]

For M>0 this vanishes exactly when \(c=0\) and \(4B^3=27AM\). Therefore every genuinely non-odd cubic with \(c\ne0\) has a smooth genus-two untwisting curve; no additional genus-drop case is omitted.

The two points at infinity \(P_+,P_-\) are defined over \(\mathbb Q(\sqrt m)\), with the two signs of \(z\sim\sqrt m\,r(t)\). The constant norm identity

\[
(z-\sqrt m\,r(t))(z+\sqrt m\,r(t))=m^2
\]

gives

\[
\operatorname{div}(z-\sqrt m\,r(t))=3(P_+-P_-)
\]

up to switching the labels. The difference \(\delta=[P_+-P_-]\) is nonzero: otherwise a function with divisor \(P_+-P_-\) would give a degree-one map from a genus-two curve to the projective line. Thus it has exact order three. Its line is Galois-stable, with the quadratic character of m (trivial when m is a square).

Each elliptic curve E in the certified J0 isogeny class has irreducible 3-torsion representation: the Frobenius polynomial at 5 has discriminant \(-16\equiv2\pmod3\), and every isogeny connecting the six models has degree two. Therefore every Q-morphism \(f:S\to E\) kills \(\delta\). In particular

\[
f(P_+)=f(P_-)=Q.
\]

The common point Q is rational, since Galois only exchanges the two infinity points. This remains valid if the target was initially a genus-one torsor with Jacobian in the same isogeny class: equality of the images gives a rational point Q on that torsor, identifying it with its Jacobian.

## 2. Degree two is impossible

Suppose f has degree two. Translate the common image Q to the elliptic origin O. Then

\[
f^*(O)=P_++P_-.
\]

The hyperelliptic involution \(\iota(t,z)=(t,-z)\) becomes negation under f. Indeed every divisor \(P+\iota(P)\) is linearly equivalent to \(P_++P_-\); pushing forward and using the group law gives \(f(\iota(P))=-f(P)\).

Use a monic Weierstrass cubic \(E:y^2=f_E(x)=x^3+ax^2+bx+c\). Its pulled-back x-coordinate is invariant under iota, has no finite poles, and has a pole of order two at both infinity points. Consequently

\[
x\circ f=\alpha t^2+\beta t+\gamma,\qquad \alpha\ne0.
\]

The pulled-back y-coordinate is anti-invariant, has no finite poles, and has pole order three at both infinities. Hence it is exactly \(kz\), \(k\in\mathbb Q^\times\). To see there is no denominator gap, write it as \(z h(t)\). A pole of h at a branch point has even order on S, which cannot be canceled by the simple zero of z; other finite poles cannot be canceled either. Thus h is a polynomial, and the infinity bound makes it constant.

The curve equation now gives a nonconstant rational parameterization

\[
r(t)^2=\lambda f_E(\alpha t^2+\beta t+\gamma)-m,
\qquad \lambda=1/(k^2m).
\]

But every model in the certified J0 isogeny class has nonsquare c4. Write \(d=a^2-3b=c_4/16\), a nonzero rational nonsquare. The two critical values of f_E are

\[
\frac{2a^3-9ab+27c}{27}\ \pm\ \frac{2d\sqrt d}{27},
\]

which are both irrational. Therefore \(\lambda f_E(x)-m\) cannot have a multiple root for rational nonzero lambda and rational m: a multiple root would require one of those critical values to equal \(m/\lambda\in\mathbb Q\). The curve

\[
v^2=\lambda f_E(x)-m
\]

is a smooth genus-one curve. A nonconstant rational parameterization from the projective line contradicts Riemann–Hurwitz. Thus no degree-two elliptic quotient in this isogeny class exists.

## 3. Optimal covering degree is prime to three

There is no rational-base-point assumption hidden in optimal factorization. For an actual map to J0, quotient its induced Jacobian homomorphism by the connected component of its kernel, obtaining a quotient \(\pi:\operatorname{Jac}(S)\to E_0\) and an isogeny \(E_0\to J_0\). The irreducible 3-torsion representation of \(E_0\) forces \(\pi(\delta)=0\). Define over the quadratic infinity field

\[
F_0(P)=\pi([P-P_+]).
\]

A Galois change of the base point displaces it by 0 or \(\pm\delta\), which is killed by pi. Thus \(F_0\) is Q-defined even if \(S(\mathbb Q)\) is empty. After translating the original common infinity image, the original map factors as an isogeny composed with \(F_0\). This justifies using an optimal elliptic cover below without replacing a genus-one torsor by an elliptic curve without proof.

Let \(f:S\to E\) be optimal: its induced homomorphism

\[
f_*:\operatorname{Jac}(S)\to E
\]

has connected kernel \(E'\), an elliptic curve. The pullback \(f^*:E\to\operatorname{Jac}(S)\) is then injective, and

\[
f_*f^*=[\deg f].
\]

The exact 3-torsion class delta lies in E', so E'[3] has a Galois-stable line. If 3 divided \(\deg f\), the injective image \(f^*(E[3])\) would lie in E'[3]. Both have order nine, so they would be equal as Galois modules. This contradicts irreducibility of E[3]. Hence

\[
\boxed{3\nmid\deg f\quad\text{for every optimal cover into this isogeny class}.}
\]

Degree one is impossible by the genus difference, and degree two was excluded above. Therefore the smallest possible optimal degree is at least four and is prime to three.

Care is needed with nonoptimal maps: composing any map with multiplication by three multiplies its degree by nine. It would be wrong to claim that all map degrees are prime to three. The exact statement is that the 3-adic valuation of the degree of an arbitrary isogeny within this class is even: if a kernel contains any 3-torsion, irreducibility forces it to contain all 3-torsion, allowing multiplication by three to be removed. Thus every arbitrary map has even \(v_3\) of its degree, whereas a minimal-degree map to J0 may be taken with degree prime to three.

## 4. Remaining mathematical gate

For a general depressed cubic \(At^3+Bt+c\), \(c\ne0\), the explicit odd involution no longer splits the Jacobian into the two quotients used in the odd-cubic exclusion. A successful new polynomial construction must provide an actual elliptic quotient in the J0 isogeny class of optimal degree at least four, prime to three, and then an actual specialization at the literal anchor. Neither the existence nor the absence of such a quotient has been proved here. This is the precise unclosed gate, not a verdict on C.
