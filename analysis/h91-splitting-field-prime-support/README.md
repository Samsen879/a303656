The H91 splitting field gives two exact results. It excludes an entire nonsplit order class before any index test. It also shows that taking the full Galois norm of a singleton’s root equation repeats the **same odd valuation four times**. The known full-residual singleton at \(p=20278919\) exhibits that multiplicity exactly.

### Prime support and the norm obstruction

Write \(d=\sqrt{-11}\), \(n=E+S(b+Bj)\), \(y=\gamma^{2n}\), and \(W=100Z_n^4+36Z_n^2+5\). The quadratic norm identity is
\[
25W=N_{\mathbb Q(d)/\mathbb Q}(50Z_n^2+9+2d).
\]
At any prime \(r\notin\{2,3,5,11,23\}\) dividing \(W\), exactly one prime above \(r\) divides the displayed element, with valuation \(v_r(W)\). Indeed \(r\) must split in \(\mathbb Q(d)\), and the two factors differ by \(4d\), a unit at \(r\). In particular, an entire row class \(r=cD-1\) with \(11\mid c\) cannot hit, since \((-11/r)=(r/11)=-1\).

There is a finer index-free condition. For one **common** choice of sign, both
\[
A_\pm=(-9\pm2d)/50,\qquad B_\pm=-44\pm10d
\]
must be squares modulo \(r\), because they equal \(Z_n^2\) and \(X_n^2\), respectively. The four square classes over \(\mathbb Q(d)\) are independent. The two \(A\)’s have odd valuation at opposite primes above \(5\), and the two \(B\)’s at opposite primes above \(23\). Appending \(-1\) and \(10\) still gives independence: \(A_+A_-=1/20\) has class \(5\), and \(2,-1,-2\) are nonsquares in \(\mathbb Q(d)\). After fixing Gaussian inertia and the Pell character \((250/r)\), seven of the sixteen remaining sign vectors allow a branch, with exactly one allowing both. This gives relative density \(7/16\) for the square test **among rational primes split in \(\mathbb Q(d)\) with those two specified characters**. It supplies no such density in the variable-product order classes. [Chebotarev’s density theorem](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0095?tify=%7B%22pages%22%3A%5B195%5D%7D)

For the full norm, let \(L_0\) split
\[
F(T)=T^4+356T^3+49286T^2+356T+1,\qquad F(y)=10000y^2W.
\]
Its two reciprocal pairs have traces \(a_\pm=-89\pm20d\). The radicands \(a_\pm^2-1\) have odd valuations at opposite primes above \(23\). Their product is \(200^2\cdot3795\). Thus the two inverse-pair flips are independent, and conjugation exchanges them, giving a group of order eight. Its quadratic subfields have square classes \(-11,3795,-345\). In particular, the Pell field \(\mathbb Q(\sqrt{10})\) is disjoint from \(L_0\).

Put \(L=L_0(\sqrt{10})\). At a prime \(\mathfrak P\) above a good hit prime, let \(\alpha\) be the unique root reducing to \(y\), and set \(u=y/\alpha\). If a conjugate \(\sigma(u)\) also reduces to one at **that same prime**, then \(\sigma(y)=y^\epsilon\) for \(\epsilon=\pm1\). The four roots have distinct reductions, so \(\sigma(\alpha)=\alpha^\epsilon\) and \(\sigma(u)=u^\epsilon\) exactly. These conjugates provide just the original congruence and its inverse. Globally, each root occurs twice for each sign, giving
\[
N_{L/\mathbb Q}(u-1)=F(y)^2F(y^{-1})^2=(10000W)^4.
\]
The fourth power therefore cannot certify even valuation of \(W\).

### Frozen controls

| Ordinary row | Exact order | Outcome on the frozen orbit |
|---|---:|---|
| \(20278919=22(457\cdot2017)+1\) | \(921769\) | At \(j=53566\), the full-residual singleton has \(v_p(W)=1\); the full norm has \(v_p=4\). |
| \(64523831=70(457\cdot2017)+1\) | \(921769\) | One branch passes both square tests, but neither root belongs to the frozen phase coset. The row has no hit. |
| \(3969943=88(197\cdot229)-1\) | \(45113\) | Genuine ordinary nonsplit row excluded by the \(11\mid c\) test. |

The same-period negative control is exact. Its two square-admissible roots \(36521107,15576775\) give respective values \(34091365,56945431\) for \((\alpha/C)^D\), where \(C=\gamma^{2(E+Sb)}\). Both values differ from one.


Run `python3 -I -B check.py` for independently replayed split/non-split actual controls and the fourth-power valuation. Chebotarev fraction concerns the fixed field, not moving order classes. No tenth H91 item.
