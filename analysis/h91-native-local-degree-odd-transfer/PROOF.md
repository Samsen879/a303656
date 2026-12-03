# H91: the local degree gate for one actual fixed value

Freeze main at 21ca85cc4eb2058ea165ceedabeb60425532a54d. The [original inputs](https://github.com/Samsen879/a303656/tree/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction) are on the separately pinned #3208 head. Let \(n_u=E+S(t_0+T_0u)\), \(u\ge0\), and \((X,Z)\) be the coefficients of \((39480499+2496966\sqrt{250})^{n_u}\).
Put \(A=50Z^2+9\), \(W=100Z^4+36Z^2+5\), \(V=W/Q_0\), \(Q_0=1621C_0^2\), \(C_0=10079\cdot1439\cdot90227\). Retain \(N+25=5Q_0V\) and \(A^2+44=25W\). See [#3538](https://github.com/Samsen879/a303656/blob/55e3e3cc500edd7ac2386ce7993df203b491d323/analysis/r10-03-native-h91-four-integer-norm/PROOF.md) for the original nine positive and 47 negative shifts. The cold check below inherits those scopes and confirms the original \(e=73\) gate by exact modular powers.

## Exact local gate

Let \(\mathcal B=\{p:p\equiv3\pmod4,\ v_p(V)\text{ odd}\}\) for this actual \(u\).
For every number field \(F\),
\[
r^2-11s^2=V\text{ over }F
\quad\Longleftrightarrow\quad
[F_w:\mathbb Q_p]\text{ is even for every }p\in\mathcal B,\ w\mid p.
\]

The exact original clock gives \(\gamma^{ST_0}=1\bmod 30360Q_0\) and \(W(Z_{n_0})\equiv11801Q_0\bmod30360Q_0\). So \(V\) is a positive integer congruent to 11801 modulo 30360. In particular \(V\) is a square unit in \(\mathbb Q_2\) and \(\mathbb Q_{11}\), positive at the real place, and a unit at every prime dividing \(30360=2^3\cdot3\cdot5\cdot11\cdot23\). For other \(p\mid V\), \((A/2)^2\equiv-11\bmod p\). This gives \((11/p)=(-1/p)\). A bad prime is therefore an unramified nonsplit norm condition over \(\mathbb Q_p\). In \(F_w\), even residue degree \(f\) makes 11 square, while odd \(f\) leaves the quadratic extension unramified and requires \(e\,v_p(V)\) even, by surjectivity of the unramified norm on units. The combined obstruction is precisely odd \(ef\). At other primes the original local points exist, including units in the unramified quadratic case, and persist after base change. Hasse–Minkowski for \(x^2-11y^2-Vz^2\) gives an affine point if \(\sqrt{11}\notin F\) since then an isotropic nonzero triple cannot have \(z=0\); the split case is immediate by factorization.

Each bad prime splits in \(H=\mathbb Q(\sqrt{-11})\), so \(H\) retains every bad prime obstruction. An odd-degree extension \(F/H\) cannot remove it: at least one local degree above an \(H\)-place over \(p\in\mathcal B\) is odd. There is also an explicit descent for a supplied true point. Put \(h=\sqrt{-11}\), \(d=[F:H]\) odd, and regard \(r+sih\) as an element of \(F(i)\) with relative norm \(V\) to \(F\). Then
\[
\eta=N_{F(i)/H(i)}(r+sih)/V^{(d-1)/2}
\]
has relative norm \(V\) to \(H\), by tower commutativity. A resulting \(H\)-point forces \(\mathcal B=\varnothing\), and the two-square theorem writes \(V=x^2+y^2\). The integer Gaussian product \(C_0(19+88i)(x+iy)\) has norm \(5Q_0V\), recovering the original numerator without dropping any factor. No genuine positive point is supplied here.

## Native examples and two-field complement

For \(p=1907\), \(u=7\bmod1817371\) gives \(V\equiv1376p\bmod p^2\), so this entire original progression is negative over \(\mathbb Q\), \(H\), and every odd-degree extension of \(H\). The separate literal \(u=1128359\) gives \(V\equiv1553p^2\bmod p^3\) and shows that reducing only modulo \(p\) would lose the depth. The explicit \(\mathbb Q(i)\) point with coordinates \((64A-330i)/(8105C_0),(-15A+128i)/(8105C_0)\) satisfies the norm equation by expansion, exhibiting removal of the obstruction by an even extension.

For \(B_0\) defined by \(P(Y)=Y^4+356Y^3+49286Y^2+356Y+1\), write \(P(Y)/Y^2=Q(Y+Y^{-1})\), \(Q(t)=t^2+356t+49284\). At every \(p\mid V\), \(t_1=2+1000Z^2\) is a root since \(Q(t_1)=10000W\). The two roots are distinct as the discriminant of \(Q\) is \(-70400\). The discriminants of the two reciprocal quadratics have product \(400^2\cdot15180\), and \(t_1^2-4=16\cdot250X^2Z^2\), a nonzero class 10 at \(p\), since the product is a unit. The second class is therefore 1518. The quartic is irreducible modulo 19, by checking linear roots and the monic quadratic factor equations (in the replay). The quartic discriminant is the product of the two discriminants times \(\operatorname{disc}(Q)^2\), a unit for actual \(p\mid V\). Hence the four rows for these two signs are \(1111,112,112,22\) as \(+,+;\ +,-;\ -,+;\ -,-\). The last is the only row hiding a bad prime over \(B_0\), and that is exactly the row in which the complementary \(\mathbb Q(\sqrt{3795})\) is split, since \(10\cdot1518=4\cdot3795\). Simultaneous norm points in the two fields for the **same** \(V\) are therefore equivalent to a norm point over \(\mathbb Q\). No two-Gaussian-gcd procedure or coefficient-height statement is included.

## Cold replay

Place the two files named in replay.py under its inputs directory, using the pinned #3208 head above. The verifier reads their literal constants only and checks Git blob and SHA-256. Run `python3 -I -B replay.py | cmp - REPLAY.txt` without `-O`.
