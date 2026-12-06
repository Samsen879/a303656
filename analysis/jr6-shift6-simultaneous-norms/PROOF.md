# Shift 6: simultaneous norms, a genuine incompatibility, and the remaining integral condition

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Put
\[
 W=\frac{n_j-6}{4}=\frac{35u_j^2-1}{2}=\frac{21v_j^2+13}{2}.
\]
The residual is positive, so the ordinary two-square theorem identifies
failure with an odd valuation at some rational \(p=3\bmod4\). Such
valuations in \(W\) are exactly the valuations in \(n_j-6\).

Set \(D=273\), \(F=\mathbb Q(\sqrt D)\), \(G=\mathbb Q(i)\),
\(L=\mathbb Q(\sqrt{-D})\), and \(E=F G\). Define \(B=13+v_j\sqrt{-D}\)
and \(N=26W=169+Dv_j^2=N_{L/\mathbb Q}(B)\).
The previously established single-norm equivalence for \(B\) motivates
prescribing a second norm \(g\in\mathbb Z[i]\) of absolute norm \(N\).
The result here is about that genuinely joint prescription and the
remaining maximal-order integrality condition.

## 1. Exact criterion for a pair of prescribed field norms

Let \(g=x+iy\) satisfy \(x^2+y^2=N\). Then
\[
\begin{gathered}
 \exists\,\alpha\in E^\times:\quad
 N_{E/L}(\alpha)=B,\quad N_{E/G}(\alpha)=g\\
 \Longleftrightarrow\quad
 \frac{N}{26+2x}\in N_{F/\mathbb Q}(F^\times).
\end{gathered}
\tag{1}
\]
Let \(\rho\) fix \(G\), \(\sigma\) fix \(L\) and \(\tau=\rho\sigma\)
fix \(F\). For \(z=\rho(\alpha)\), the equations imply
\(z\rho(z)=g\) and \(\tau(z)/z=B/g\). Conversely those equations on
\(z\) imply both prescribed norms for \(\rho(z)\).
Set \(z_0=1+g/B\). Since \(\tau(B)=\overline B\),
\(\tau(g)=\overline g\) and \(B\overline B=g\overline g=N\), it satisfies
\(\tau(z_0)/z_0=B/g\). All solutions to this last quotient equation are
\(z_0t\) with \(t\in F^\times\), since the quotient of two solutions
is fixed by \(\tau\). Now
\[
 z_0\rho(z_0)=g(26+2x)/N,
 \qquad (z_0t)\rho(z_0t)= g(26+2x)N_{F/\mathbb Q}(t)/N .
\]
Here \(B\ne-g\) since \(v_j\ge1\) and \(\sqrt D\) is irrational.
Also \(26+2x\ne0\) since \(x=-13\) would give \(y^2=Dv_j^2\).
This proves (1).

## 2. All local costs of the second norm, and how to correct them

Assume \(W\) is a sum of two integer squares. First, \(N\) is a norm
from \(F\). For an odd \(p\nmid D\) dividing \(W\), the original identity
\(2W=21v_j^2+13\) implies \((-D/p)=1\). If \(p=1\bmod4\) this makes
\(p\) split in \(F\). Otherwise \(v_p(W)\) is even by the two-square
criterion, so it causes no norm defect at an inert prime of \(F\).
The prime 2 splits in \(F\) since \(D=1\bmod8\). At 3 and 7, \(N\)
is a unit congruent to the square 169. At 13, if \(13\nmid v_j\),
divide \(N\) by \(N_{F/\mathbb Q}(\sqrt D)=-D\), giving a unit whose
residue is \(-v_j^2\), a square modulo 13. If \(13\mid v_j\), divide
by the norm \(13^2\), giving a unit congruent to 1. These calculations
and the cyclic Hasse norm theorem prove the claim. Thus in (1) it
suffices to test \(\ell=26+2x\) for membership in the real norm group.

That last test reduces exactly to 3 and 7. Indeed, put
\(\ell'=26-2x\), which is also nonzero. Then
\[
 \ell\ell'=4(y^2-Dv_j^2)=N_{F/\mathbb Q}(2(y+v_j\sqrt D)).
\]
At every unramified odd inert \(p\) of \(F\), \(p\nmid52=\ell+\ell'\).
The product relation makes the valuation of \(\ell\) even at such a
prime. Split places, including 2 and the real place, impose no test.
Only the ramified primes \(3,7,13\) remain. If the tests at 3 and 7
pass then the test at 13 passes by Hilbert reciprocity, since every
other local symbol is \(+1\). This argument also proves that either
of the tests at 3 or 7 can rule out a prescribed pair.

For \(p=3,7\), reduce \(g\) in the Gaussian residue field
\(\mathbb F_{p^2}\). Its norm is \(169\bmod p\), so \(g\) is a square
in that field. Let \(\epsilon_p(g)\) be \(N_{\mathbb F_{p^2}/\mathbb F_p}
(\sqrt g)/13\), which takes values \(1,-1\). The sign of the chosen
square root is immaterial. If \(\sqrt{g}=a+ib\) in this field, then
\(x=a^2-b^2\) and \(a^2+b^2=13\epsilon_p(g)\). When the sign is positive,
\(\ell,\ell'\) reduce to \(4a^2,4b^2\). When negative, they reduce to
\(-4b^2,-4a^2\). At least one is nonzero and both have the same
local norm class by the product identity. A unit is a norm from
the ramified quadratic local field precisely when its residue is a
square. Thus the two signs are exactly the tests at 3 and 7, even
when \(\ell\) itself vanishes modulo one of those primes.

It is always possible to choose the Gaussian factor orientation so
that both signs are \(+1\). Start with any \(g\in\mathbb Z[i]\) of norm
\(26W\), which exists by the assumption on \(W\). Since \(W=3\bmod7\),
\((W/7)=-1\). The odd-depth inert primes are absent by hypothesis, so
some odd prime \(q=1\bmod4\) occurs to odd valuation in \(W\) and has
\((q/7)=-1\). Gaussian factorization of \(g\) includes a factor
\(\pi\) of norm \(q\), choosing one of the two conjugates. If
\(\epsilon_7(g)=-1\), replace that one factor by \(\overline\pi\).
The ratio \(\overline\pi/\pi\) reduces to \(\pi^6\) in
\(\mathbb F_{49}\), and the norm of its square root \(\pi^3\) is
\((q/7)=-1\). The replacement preserves integral \(g\) and \(N\),
and flips the required sign at 7. Next multiply \(g\) by \(i\) if
needed at 3. A square root of \(i\) has order 8 in each residue
field, so its norm, obtained by raising to the \(p+1\) power,
is \(-1\) at 3 and \(+1\) at 7. Both signs now pass.

Thus a rational two-square representation of the original residual
always extends to simultaneous prescribed norms in the field \(E\),
for a suitable integral Gaussian target \(g\). An arbitrarily chosen
Gaussian representation can fail sharply. The construction does not
change the index or its full matrix return and uses no distribution
hypothesis.

## 3. The genuinely remaining maximal-integral test

For a fixed compatible \(g\), (1) still leaves an exact integrality
constraint. Define the fractional ideal of \(F\)
\[
 \mathfrak a_g=\{t\in F:z_0t\in\mathcal O_E\}.
\]
At a prime \(\mathfrak p\) of \(F\) its exponent is
\[
 v_{\mathfrak p}(\mathfrak a_g)=
 \max_{\mathfrak P\mid\mathfrak p}
 \left\lceil\frac{-v_{\mathfrak P}(z_0)}{e(\mathfrak P/\mathfrak p)}
 \right\rceil .
\]
Indeed \(\alpha=\rho(z_0t)\) is integral exactly when all the
valuations of \(z_0t\) are nonnegative. Set \(r=N/\ell\) and let
\(\mathcal N\) denote positive ideal norm. There is an integral solution
for the pair if and only if \(n=|r|/\mathcal N(\mathfrak a_g)\) is a
positive integer and some integral ideal \(\mathfrak b\) of norm \(n\)
makes \(\mathfrak a_g\mathfrak b\) principal with a generator whose
field norm has sign \(\operatorname{sgn}(r)\). This follows by writing
\((t)=\mathfrak a_g\mathfrak b\). In this field all units have norm
\(1\), since norm \(-1\) would imply \(a^2-273b^2=-4\) in the
usual half-integral coordinates, impossible modulo 7. Thus the sign
condition cannot be removed by a unit. For one \(j\) the possible
Gaussian targets and the ideals of specified norm are finite.

One must use the maximal order of \(E\) here. In the smaller order
\(\mathcal O_L[i]\), an integral norm would write \(B\) as two squares
of elements of \(\mathcal O_L=\mathbb Z[\sqrt{-D}]\). Their
\(\sqrt{-D}\) coefficients are even, while \(v_j\) is odd. The
following actual example shows why this smaller-order obstruction
cannot exclude an original two-square residual.

## 4. Native incompatibility and repair

At \(j=2\), a positive complete return modulo 2 of full order 2, the
original values are \(u=55,v=71,W=52937=64^2+221^2\) and \(N=1376362\).
Let \(\omega=(1+\sqrt D)/2\). The integral elements
\[
 \alpha_+=(-35-131i)+(-4-17i)\omega,\qquad
 \alpha_-=(-3-53i)+(-1+6i)\omega
\]
give the following direct norm computations.

| Element | Norm to \(L\) | Norm to \(G\) |
|---|---|---|
| \(\alpha_+\) | \(B\) | \(541+1041i\) |
| \(\alpha_-\) | \(-B\) | \(-99+1169i\) |

Thus \(B\) and \(g_-=-99+1169i\) are individually integral norms and
have matching rational norms. Their pair cannot be realized even
in the field, since \(26+2\Re g_-=-172=3\bmod7\) is a unit
nonsquare in the ramified norm test. The factorization
\(g_-=(-5+i)(64-221i)\) has \(N(64-221i)=52937\equiv3\bmod7\).
Conjugating just that factor yields \(-541-1041i\), compatible
with \(B\) and realized integrally by \(i\alpha_+\).
The example witnesses both the joint obstruction and its repair.

## 5. Original return scope

The reduction applies at the actual \(j\) in any original full
matrix return. In particular it applies on the six-seed-silent family
\(M=23^{a_1}59^{a_2}67^{a_3}107^{a_4}139^{a_5}479^{a_6}\), all
exponents positive. The exact prime-level full orders are
\(24,58,33,54,140,239\), so prime-power lifting gives \(v_2(k)=3\) and
\(53\nmid k\), where \(k=\operatorname{ord}_M(T)\). On full returns
\(n_j-6=68\) at each of those primes modulo that prime, so all six miss.
One can still impose \(j=8\bmod16\), \(j=56\bmod106\), and \(j=0\bmod211\)
inside the full return class. These give the known exact depth one
for shift 2 at 211 and the odd inert parity for shift 10. The replay
retains both at the native \(j=3770114400360\) modulo \(647722139473\).

A fresh odd inert prime for shift 6 on this family remains open here.
The Gaussian orientation can always eliminate the field-level
two-norm incompatibility if the original shift-6 residual is a sum
of squares. Any stronger integral-norm argument would have to
address the fractional ideal and sign condition, with a justified
relation back to the original two-square property.

Run `python3 -I -B -O replay.py` for the native arithmetic controls.

Read-only sources:
- J. S. Milne, *Class Field Theory*, Hilbert reciprocity and the Hasse norm theorem. https://www.jmilne.org/math/CourseNotes/CFT.pdf
- Pinned draft #3544 for the native 211 witness. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
