**The low-image shifts can retain a positive signed average after every primitive-denominator subtraction.** On an explicit native conductor in the unpaid branch, I proved this for **1,446,681,600 distinct matched coset blocks**, with both exponent increments free within each block. The average includes the shifts that miss at the omitted prime. This rules out a uniform nonpositive bound obtained by averaging within matched blocks. It gives no new tick deduction. **The allowance remains 125,842,296 ticks, and \(s=67\) remains open.**

### The signed calculation on a matched block

Let \(d=pr\) be squarefree and coprime to \(30\), let \(G=\langle3,5\rangle\bmod d\), and write \(H=\ker(G\to\Gamma_r)\) as a subgroup of \(\mathbb F_p^\times\). Consider a block of shifts \((h,-k)\) such that \(3^h\) and \(5^k\) have the same fixed nonidentity value at every prime of \(r\). At \(p\), let \(y=3^h\) and \(x=5^k\) vary independently and uniformly in the same coset \(B=x_0H\), with \(1\notin B\). The native construction below verifies both lift freedoms.

For each shift, the ratio \(3^c5^{-e}\) is uniform in \(G\). Translate it by the group element \(5^{-k}\). The translated ratio \(v\) must be \(1\) at every cofactor prime and \((x-1)/(y-1)\) at \(p\). The **normalized primitive** kernel is therefore the expectation of
\[
\left(\mathbf1_{v_p=(x-1)/(y-1)}-\frac1p\right)
W_r(v),\qquad
W_r(v)=\prod_{q\mid r}\left(\mathbf1_{v_q=1}-\frac1q\right).
\]
This uses the squarefree Ramanujan factor at every prime of \(d\). In particular, \(W_r\) retains all the alternating proper-divisor terms.

For a multiplicative character \(\chi\bmod p\), put
\[
V_r(\chi)=\mathbb E_{v\in G}\chi(v_p)W_r(v).
\]
Every \(V_r(\chi)\) is real and nonnegative. Indeed, on \(\mathbb F_q^\times\), the constant Fourier coefficient of \(\mathbf1_{v_q=1}-1/q\) is \(1/[q(q-1)]\), and every nonconstant coefficient is \(1/(q-1)\). In the product expansion, averaging a character over \(G\) gives either zero or one. Averaging over the two native increment lifts now gives the exact identity
\[
\mathcal P_d(B)=
\frac{V_r(1)}{p(p-1)}
+\frac1{p-1}\sum_{\chi\ne1}
 V_r(\chi)\left|\mathbb E_{x\in B}\chi(x-1)\right|^2.
\]
Thus the proper-divisor subtractions preserve a positive quadratic form on this block. The proof uses a single joint ratio group throughout.

### Native obstruction in the unpaid region

Take
\[
\begin{aligned}
p&=106457917692154146119,\\
r&=353\cdot72077\cdot64781\cdot86861\cdot143257\cdot30529,\\
M&=11\cdot37\cdot41\cdot43\cdot47\cdot53=1787394631.
\end{aligned}
\]
At \(p\), both base orders equal \(N=(p-1)/2\). Each cofactor prime \(q\) shares one distinct clock prime \(\ell_q\) with \(N\), and its two native ratio forms agree with the form at \(p\) modulo \(\ell_q\). For every \(e\mid r\),
\[
|\ker(\Gamma_{pe}\to\Gamma_e)|=\frac{N}{\prod_{q\mid e}\ell_q}.
\]
In particular \(u=|H|=29780193989<p/2^{16}\). Both earlier conditional-product tests miss, the largest shared clock prime is \(53\), and the cofactor primes are retained. The construction below produces a simultaneous \(3^h=5^k\ne1\) at every prime of \(d\). Taking powers indexed by \((\mathbb Z/M)^\times\) gives the claimed distinct matched blocks. After fixing either cofactor increment and its phase, the corresponding \(p\)-lift has size \(u\).

For characters trivial on \(H\), the divisors \(e\) contributing to \(V_r(\chi)\) are precisely the multiples of the cofactor primes required by the order of \(\chi\). In the expansion of \(W_r\), this replaces those local factors \(\mathbf1_{v_q=1}-1/q\) by \(\mathbf1_{v_q=1}\). Fourier positivity proves \(V_r(\chi)\ge V_r(1)\) on this character set. The exact value is
\[
|\Gamma_r|V_r(1)=
\frac{166688055179313671305689360}{626141243265310348891346413}
=0.26621478\ldots .
\]

There are \(s_p=(p-1)/u=3574789262\) cosets of \(H\) in \(\mathbb F_p^\times\). The \(u\) values \(x-1\) from a block occupy them with integer multiplicities. Their squared occupancies are minimized by distributing them as evenly as possible. Here \(u=8s_p+1181879893\). Using the characters trivial on \(H\) in the exact formula gives
\[
\mathcal P_d(B)\ \ge\
 V_r(1)\left(
 \frac{(s_p-1181879893)8^2+1181879893\cdot9^2}{u^3}
 -\frac1p\right).
\]
The expression in parentheses exceeds \(0.0031889/p\).


### Independent replay and scope

`python3 -B verify.py` recomputes all native multiplicative group orders through a 2×2-minor lattice certificate and checks the exact occupancy lower bound. This draft asserts positivity for the signed primitive-denominator kernel. It does not independently certify the separately proposed phase-centered multiplier application, which is left to a later audit. It makes no claim about the weighted mass across distinct blocks and conductors, the literal-prefix transfer, or a new tick payment. The remaining #2299 target is unchanged.
