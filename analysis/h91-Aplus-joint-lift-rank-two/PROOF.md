# Rank two of the joint H91 A+ lift curve

Depends on the actual translated secant and norm lift in [#3289](https://github.com/Samsen879/a303656/pull/3289). The rank-two result concerns the auxiliary elliptic curve, not the original frozen integer witness.

The joint \(A_+\) lift curve has **Mordell–Weil rank exactly two**. Its rational points give an exact parametrization of the remaining coupling by two square tests. At \(17\), one entire elliptic reduction fibre fails the product test, while another passes both tests locally.

### Genus-one model and rank

Parametrize \(u^2+11v^2=\ell^2\) by
\[
u=\frac{1+t-\tfrac52t^2}{B},\qquad
v=\frac{t+\tfrac12t^2}{B},\qquad
\ell=\frac{1+t+3t^2}{B}.
\]
Substitution into \(5u^2-44uv-55v^2=5\) gives
\[
B^2=1-\frac{34}{5}t-\frac{141}{5}t^2+\frac85t^3+\frac{29}{2}t^4.
\]
Let \(c_1,c_2,c_3,c_4\) be the four coefficients after the constant. Completing the square with
\[
X_0=\frac{2(B+1)+c_1t}{t^2},\qquad
Z_0=\frac{(X_0^2-4c_4)t-c_1X_0-2c_3}{2}
\]
gives the birational model
\[
\mathcal E:\quad Y^2=X(X^2-208725),\qquad
X=25(X_0+c_2/3),\quad Y=125Z_0.
\]

For the 2-isogeny descent, the companion coefficient is \(834900\). On a curve \(Y^2=X(X^2+b)\), the image of the \(X\)-squareclass map uses squarefree divisors \(d\mid b\), and a class requires a primitive solution of
\[
Z^2=dU^4+(b/d)V^4.
\]
Checking projective primitive pairs modulo the indicated prime powers gives these upper sets.

| Curve coefficient \(b\) | Moduli | Remaining classes |
|---:|---|---|
| \(-208725\) | \(9,125\) | \(1,-69,759,115,-11,-15,165,-1265\) |
| \(834900\) | \(32,9,125\) | \(1,69\) |

Both bounds are attained. On \(\mathcal E\), the 2-torsion point and \((759,16698),(460,-1150)\) give the three independent classes \(-69,759,115\). On the companion curve the 2-torsion point gives \(69\). The dual kernel point has nontrivial squareclass \(69\), so the two isogeny indices give
\[
[\mathcal E(\mathbb Q):2\mathcal E(\mathbb Q)]=8\cdot 2/2=8.
\]
There is exactly one nonzero rational 2-torsion point. Hence the rank is two. The displayed points and torsion generate a subgroup of odd index.

### Exact remaining coupling

For an auxiliary rational point put \(e=-uv/5\). Away from \(e=0\), the two remaining tests are
\[
h^2=1+e,\qquad
\frac{r}{d}\in\mathbb Q^{\times2},\quad
r=\frac{\epsilon\ell^2-h}{e},\qquad
d\in\{1,10,11,110\},\quad \epsilon\in\{\pm1\}.
\]
Keep the original ordinary-point exclusions. There is no further genus-three equation to check after these tests. In fact, \(\ell^4=1-88e+3036e^2\) and \(h+re=\epsilon\ell^2\) imply
\[
2rh+(r^2-3036)h^2=r^2-3125.
\]
Thus \(W=r+h(r^2-3036)\) automatically satisfies \(W^2=D(r^2)\), with the original translated point recovered as \((r^2,rW)-U\).

Two genuine rational auxiliary points distinguish the tests:

| \((u,v,\ell)\) | \(1-uv/5\) | Test at \(17\) |
|---|---:|---|
| \((-25,12,-47)/41\) | \(1741/1681\) | Reduces to \(5\), a nonsquare |
| \((-565,-48,-587)/235\) | \(49801/55225\) | With \(h\equiv4,\ \epsilon=-1\), gives \(r\equiv15=7^2\) |

The second point therefore passes both tests in \(\mathbb Q_{17}\) with \(d=1\), although its first test fails over \(\mathbb Q\). The inverse chart is regular at both reductions. Since \(\#\mathcal E(\mathbb F_{17})=16\), the same outcomes hold throughout the respective cosets of \(16\mathcal E(\mathbb Q)\). This is a restriction on the original fibre coupling, with no new frozen integer witness.

### Replay

    sha256sum -c SHA256SUMS.txt
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
