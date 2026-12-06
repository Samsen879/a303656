**The frozen Pell-250 family has exactly nine rational-function norm shifts in \([0,44]\).** Its doubling map adds exactly one shift, \(13\), to the eight on the auxiliary Pell-250 conic. The Pell-75 conic has seven. The decision below works for any rational Pell parameter \(D\ne0\), shift, and positive integer power of the conic parametrization.

| Conic used to form \(Z\) | Shifts with a rational-function sum of two squares |
|---|---|
| Pell-75, direct | \(0,5,8,17,18,26,29\) |
| Pell-250, direct | \(0,1,5,16,17,18,26,29\) |
| Pell-250, doubled as in the frozen family | \(0,1,5,13,16,17,18,26,29\) |

### Exact norm decision

Let
\[
\Phi(Z)=AZ^4+BZ^2+o,\qquad
Y+W\sqrt D=\frac{1+Ds^2+2s\sqrt D}{1-Ds^2}.
\]
Take \(Z\) to be the \(\sqrt D\)-coefficient of \((Y+W\sqrt D)^n\), with \(n\ge1\). Write \(Z=N/H\), using \(H=(1-Ds^2)^n\), and form
\[
F=A N^4+B N^2H^2+oH^4.
\]
For nonzero \(\Phi\), the two tests are necessary and sufficient:

1. In the monic irreducible factorization of \(F\) over \(\mathbb Q(i)\), every factor fixed by conjugation has even exponent.
2. The first nonzero member of \((o,B,A)\) is a sum of two rational squares.

For the first test, \(H^4\) is itself a square, and in a product \(G\overline G\) each self-conjugate factor occurs to even order. Conversely, use half the exponent of each such factor and one member of every conjugate pair to get \(F=dG\overline G\), \(d\in\mathbb Q^\times\). Since \(Z=2ns+O(s^3)\) and \(H(0)=1\), the first nonzero coefficient of \(F\) at zero is the coefficient in test 2 times a rational square. It is also \(d\) times the Gaussian norm of the first nonzero coefficient of \(G\). Thus test 2 decides exactly the remaining scalar. It is independent of the divisor test, as \(3(1+Z^2)^2\) shows.

### Why doubling adds 13

A lower-degree version of the test explains this gain without factoring a degree-16 polynomial. At an odd-multiplicity root \(\theta\) of \(\Phi\), use \(K=\mathbb Q(\theta)\) and \(V^2=1+D\theta^2\). A zero right-hand side doubles the order by ramification. Otherwise, each field component of the resulting quadratic algebra must contain \(i\) on the direct conic. On the doubled conic, the next algebra adjoins \(y\) with \(y^2=(1+V)/2\), and \(w=\theta/(2y)\). Here \(\theta=0\) already has even order. For a component \(E\) lacking \(i\) and a nonzero radicand \(a\), this last step succeeds exactly when \(-a\) is square in \(E\). This includes the split case, which leaves two copies of \(E\).

For shift \(13\),
\[
\Phi(Z)=(10Z^2+1)(50Z^2+13).
\]
At the first factor \(K=\mathbb Q(\sqrt{-10})\) and \(V^2=-24\). The direct test fails because \(24\) is nonsquare in \(K\). The doubling test passes because
\[
(1-V/4)^2=-(1+V)/2.
\]
At the second factor \(V^2=-64\), so \(i\) is already present. As an independent negative control, the direct Pell-250 specialization \(s=1\) gives \(t+13\equiv28\bmod49\).

For the **literal** frozen orbit, \(y+w\sqrt{250}=(39480499+2496966\sqrt{250})^{R+Mk}\) and \(Z=2yw\). The integral witness at \(13\) is the Gaussian product
\[
\left(\frac{-6y^2+16y+15}{25}+i\frac{-8y^2-12y+20}{25}\right)
\left(200w^2+2+i(-100w^2+3)\right).
\]
Its two factors have norms \(1+10Z^2\) and \(13+50Z^2\). Even exponents ensure \(y\equiv1\bmod25\). The replay verifies all 47 frozen negative gates and \(2t+73\equiv17108403\bmod4259^2\). The table classifies rational formulas, so it also excludes a fixed rational formula working at infinitely many frozen points for a missing shift. It leaves individual extra representations unresolved.


### Replay

Run `python pell_norm_decision.py` with SymPy. The classification is of uniform rational-function identities for the stated power maps, not of all isolated integer values on their progressions. The nine-positive frozen family itself is not a new construction.
