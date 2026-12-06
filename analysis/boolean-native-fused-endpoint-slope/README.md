**The \(d=1\) CRT slope cancels explicitly after summing the divisor projections.** This gives an exact physical formula for the small-cofactor bottleneck, with a negligible net slope. It also exposes a barrier to estimating the resulting physical terms separately: on genuine inert-prime support, the \(\gcd(u,N-s)=1\) term alone has size proportional to \(Y\) on the full boxes. The signed aggregate remains open.

### The exact slope and physical term

Keep \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), the original boxes \((X^{.550},X^{.551}]\), \((X^{.552},X^{.553}]\), and \(X/(\log X)^C\le Y\le X\) for fixed \(C\). Work after the squarefree support reduction, with bounded separated weights on \(W\)-units. In either orientation write \(u=dq,\ j=db\) and restrict to \(q>X^{.481},\ (b,q)=1,\ (d,k)=1\). The previous central, projection-grid and rational-center exceptions stay in force.

For each \(u,v,d\), define \(w=(q,v)\). On physical integers \(X<N\le X+Y,\ N\equiv a\bmod W,\ v\mid N-t\), put
\[
z=(N-t)/v,\qquad g=(q,N-s),\qquad m=q/g.
\]
The contribution of the signed primitive endpoint difference is, up to \(O_{C,W}(X^{.9995})\) **after summing the full boxes**, the sum of the following physical weights minus the following slopes, with the original separated weights still evaluated at \(u,v\):
\[
\boxed{\quad
\frac{\mu(d)c_d(z)}{d^2}\,
\frac{\mu(m)\varphi(g)}{q}\,1_{(q,z)=1},
\qquad
1_{d=1}\frac{Y\,\mu(w)\varphi(w)}{Wq^2v}.
\quad}
\tag{1}
\]
The slope is subtracted once per \(u,v,d\). Its total absolute size is \(O_W(YX^{-.550}(\log X)^3)\), since \(\varphi(w)\le w\) and the mean gcd on each dyadic rectangle is \(O(\log X)\).

Here is the derivation. Restore all reduced numerators \(b\bmod q\) temporarily. The earlier estimates allow the extra \((u,d,k)\) restrictions, so restoring the discarded windows costs at most \(O_W(X^{.9995})\). The primitive projection inserts \(\mu(r)c_r(k)/r\) for \(r\mid q\), with inverse modulus \(Q=q/r\) and compatibility \((Q,v)=1\). Write \(l=dr,\ P=WQv\), let \(R\bmod P\) be the exact CRT root for \(a,s,t\), and put \(B=(t-R)/v\). The common endpoint phase is
\[
\Phi_T\equiv\frac{T-t}{Wuv}+\frac{B\bar l}{WQ}
       \equiv\frac{T-R}{lP}+\frac c l\pmod1,
\qquad c\equiv-B\overline{WQ}\pmod l.
\]
In particular \(B\equiv(t-s)\bar v\bmod Q\), so this keeps the native determinant, including its sign in the reverse orientation.

For \(\psi(x)=\{x\}-1/2\) with its right-hand value at integers, the multiplier \(1_{(k,d)=1}c_r(k)\) gives
\[
\sum_{y\bmod r}^{*}\ \sum_{h\mid d}\frac{\mu(h)}h
    \psi\big(h(\Phi_T+y/r)\big).
\]
Its jumps between the two endpoints count the stated physical integers. The \(r\)-congruence selects one unit \(y\) exactly when \((z,r)=1\), while the \(d/h\)-congruence is \(d/h\mid z\). Thus the jump weight, including \(\mu(d)\mu(r)/(dr)\), is
\[
\frac{\mu(d)\mu(r)}{d^2r}\,1_{(z,r)=1}c_d(z).
\]
The linear slope has the factor \(\sum_{h\mid d}\mu(h)\). It vanishes for \(d>1\). At \(d=1\), the exact slope before summing \(r\) is \(\mu(r)\varphi(r)Y/(r^2WQv)\). Summing the compatible \(r\), which are precisely \(w\mid r\mid q\), gives the slope in (1) by
\[
\sum_{w\mid r\mid q}\frac{\mu(r)\varphi(r)}r
=\frac{\mu(w)\varphi(w)}q.
\]
For the physical term the admissible divisors are \(m\mid r\mid q\). Every prime of \(g\) is coprime to both \(v\) and \(z\), since the common prime factors of the two remainders divide the determinant and all determinant primes divide \(W\). Thus the physical divisor sum is \(1_{(q,z)=1}\mu(m)\varphi(g)/q\). This proves (1) at the exact half-open endpoints.

### Why all divisors \(r\) can be restored

This extends the previous switch, which only evaluated the physical side for \(r\le X^{.12}\). Use the original dyadic \(H=\lceil(UV/X)X^{.001}\rceil\). For \(r\le H\), \(Q\gg X^{.376}\). The positive approximation errors on the shifted sawtooths can be completed with unweighted inner coefficients modulo \(Q\). Including smooth endpoint variation, the worst nonzero exponent is
\[
.553+.553-.376/2+.001=.919.
\]
The zero modes cost \(UV/H\), up to divisor factors.

For \(r>H\), use positivity **before** splitting the error polynomial into modes. The complete \(r\)-point shift grid of a nonnegative polynomial of degree \(H\) sums to exactly \(r\) times its constant coefficient. It dominates the sum on unit shifts, uniformly after any additional shift from \(h\mid d\). With the prefactor \(1/(dr)\), this costs \(O(\tau(d)/(dH))\) per pair and \(r\). This proves the all-\(r\) passage with \(O(X^{.999+o(1)})\) error. The \(r>H\) terms can also be discarded **as complete discrepancies**, since their finite Fourier contribution satisfies the same bound by \(\sum_{1\le |k|\le H}|c_r(k)|/|k|\ll\tau(r)\log(2H)\). The separate full positive Vaaler majorant remains \(O_W(X^{.999+o(1)})\). [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2), [Composite Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

In particular, on outer support whose prime factors all exceed \(H\), the \(d=1\) primitive sum agrees with the **original physical-minus-CRT discrepancy** up to \(O(X^{.9995})\). Only \(r=1\) remains after discarding complete \(r>H\) discrepancies. The CRT term in that \(r=1\) expression is the ordinary \(Y/(Wuv)\) for compatible pairs.

### A genuine support-conditioned obstruction

Restrict both weights to genuine inert primes in their original boxes. At these primes the inert Möbius weights are both \(-1\). Let \(A_I,A_J\) be the sums of reciprocal inert primes in the two full power boxes. The \(d=1,\ g=1\) physical term of (1) has sign negative and equals
\[
-\frac{Y}{W}A_I A_J + O_W(X^{.553}+YX^{-.550}).
\tag{2}
\]
Indeed, for each literal \(N,v\) there is at most one outer prime dividing \(N-s\), since the product of two exceeds \(2X\). Also \(z<u\) for large \(X\). Thus the sum of allowed \(1/u\) is \(A_I+O(X^{-.550})\) on every such incidence. For each inner prime \(v\), the exact number of incidences is \(Y/(Wv)+O(1)\). The limits of \(A_I,A_J\) are \(\tfrac12\log(.551/.550)\) and \(\tfrac12\log(.553/.552)\). The same asymptotic holds for the restrictions of the actual centered weights to these prime supports. The preceding cell-mean bound gives \(h(p)=-1+o(1)\) uniformly outside the clipped bins, whose reciprocal mass is \(o(1)\). [Williams, Mertens in arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

Thus one cannot estimate the **all-\(r\) physical expression** one gcd class at a time by absolute values at scale \(Y/\log X\). In this prime control the term in (2) comes from \(r=u>H\); its separate slope is also of order \(Y\). Discarding their **difference** is valid. The example gives no lower bound for the signed primitive sum or for the remaining \(r\le H\) discrepancy.


Run `python3 -I -B small.py` for four independently replayed finite native controls. Analytic estimates remain subject to independent review. The stated separate-term obstruction is not a lower bound on the signed primitive sum or the actual covariance. Small d, remaining resonant slices, and the aggregate remain open.
