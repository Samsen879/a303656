# Approximate the full native Gram on actual short physical windows

A sparse conductor sum preserves shared exponent phases, original label openness and literal short-window endpoints without building a common modulus. Gives a fixed-cell O(log log X/log X) physical Gram error and a separate arithmetic average rate. Independent analytic audit queued; does not estimate true Boolean covariance or change the global zero-rate bound.

I obtain a quantitative **full Gram approximation on the literal short window**. A sparse sum over squarefree conductors \(d\le D\) suffices. It keeps the shared exponent phases and the actual cell endpoints, without forming the least common multiple of the conductors. For fixed \(Q\), taking \(D=\lfloor\exp(16(\log\log X)^2)\rfloor\) gives error \(O_Q(\log\log X/\log X)\). The genuine Boolean covariance remains a separate term.

### Full Gram and physical-window estimates

Use the original two native rectangles, and let \(N\) be the shortest of the four exponent-index intervals, so \(N\asymp\log X\). Let \(C\) be the actual cell \(n\equiv a_C\bmod M\), \(M=216Q\), where \(Q\) is supported on inert primes at least \(7\). Write \(T=|I\cap C|\) for the literal count in \(I=(x,x+Y]\). A label \(s\) is open when \((a_C-s,Q)=1\). Put
\[
R_Q=\max\!\left(
 \operatorname{ord}_{\operatorname{rad}Q}(3^8),
 \operatorname{ord}_{\operatorname{rad}Q}(5^{216})\right),
\]
with order \(1\) at modulus \(1\). The radical suffices because openness only reads prime residues.

For inert \(p\nmid M\), define \(g_{p,s}(n)=\mathbf1_{n\not\equiv s\bmod p}/(1-1/p)\). For either family \(\mathcal L_i\), form the real polynomial
\[
F_{i,D}(n)=\frac{b_Q}{|\mathcal L_i|}
 \sum_{\substack{s\in\mathcal L_i\\s\ {\rm open}}}
 \ \sum_{\substack{d\le D\\d\ {\rm squarefree}\\
                    p\mid d\Rightarrow p\ {\rm inert},\ p\nmid M}}
 \prod_{p\mid d}\bigl(g_{p,s}(n)-1\bigr),
\]
where \(b_Q\) is the original conditional first-moment constant. Keep all labels in the denominator. Then
\[
\left|
\frac1T\sum_{n\in I\cap C}F_{i,D}(n)F_{j,D}(n)
-\mathcal G_{ij}(C)
\right|
\ll b_Q^2\left[
e^{-\sqrt{(\log D)/2}}
+\frac{R_Q\sqrt{\log(2D)}}N
+\frac{D^2\log(2D)}T
 \left(1+\frac{R_Q\sqrt{\log(2D)}}N\right)\right].
\tag{1}
\]
Here \(\mathcal G_{ij}(C)\) is the full limiting native Gram, using the shared exponent cycles and all inert interaction orders. In addition, the **arithmetic pair average** of the full kernel over the actual finite exponent rectangles differs from this limiting Gram by \(O_Q(\sqrt{\log\log X}/\log X)\). The arithmetic estimate and the physical-window estimate address different errors.

### Proof

**A congruence event has a smaller phase error than a general residue test.** For squarefree inert \(e\) coprime to \(Q\), let \(\rho_X(e)\) be the probability in the finite rectangles that both labels are open and \(e\mid(t-s)\). Let \(\rho(e)\) be the same probability on the complete shared exponent cycles. Put \(r_e=\max(\operatorname{ord}_e(3^8),\operatorname{ord}_e(5^{216}))\). Fixing the other three indices, the collision condition reads at most one class of the index with order \(r_e\). Thus
\[
\rho(e)\le 1/r_e,\qquad
\rho_X(e)\le 1/r_e+1/N.
\]
If \(R_Qr_e\le N/2\), each finite residue density differs *relatively* from its complete-cycle density by \(O(R_Qr_e/N)\). On the collision event, multiplication by \(\rho(e)\) cancels the factor \(r_e\). If \(R_Qr_e>N/2\), the two absolute root bounds already suffice. Consequently
\[
|\rho_X(e)-\rho(e)|\ll R_Q/N
\tag{2}
\]
uniformly in \(e\). This argument preserves the common index on every prime in \(eQ\). When excluding identical numerical labels in a within-family arithmetic pair sum, add \(O(N^{-2})\), since the original rectangles are injective. [Native rectangle and collision setup, #1823](https://github.com/Samsen879/a303656/pull/1823)

**An order-shell bound controls every interaction depth at once.** The following estimate works for any nonnegative squarefree weights \(w(e)=\prod_{p\mid e}w(p)\) on the inert support, with \(w(p)=1/p+O(p^{-2})\):
\[
\sum_{e>Z} w(e)\rho(e)\ll e^{-\sqrt{\log Z}},\qquad
\sum_{\substack{e:\,\exists p\mid e,\ p>z}} w(e)\rho(e)\ll z^{-1/2}.
\tag{3}
\]
Use dyadic shells \(U\le\operatorname{ord}_e(3^8)<2U\). All prime factors of such \(e\) divide
\[
\Pi_U=\prod_{1\le j<2U}(3^{8j}-1),\qquad \log\Pi_U=O(U^2).
\]
The total divisor weight on this support is \(O(\sqrt{\log(4U)})\): use inert Mertens up to \((4U)^4\), and the bound on \(\log\Pi_U\) above it. The same bound holds for the weight tilted by \(e^\tau\), \(\tau=1/\log(4U)\). Indeed, below \((4U)^4\) the extra logarithm of the Euler product is \(O(\tau\sum_{p\le(4U)^4}\log p/p)=O(1)\). Above it, sum \(p^{\tau-1}\) using \(\log\Pi_U\). Since \(\rho(e)\le1/U\), Rankin gives a shell bound
\[
\ll \frac{\sqrt{\log(4U)}}U\exp\!\left(-\frac{\log Z}{\log(4U)}\right).
\]
Summing proves the first claim in (3). For the prime tail, the fraction of the divisor weight using a prime \(>z\) is at most \(\min(1,O(U^2/(z\log z)))\). Sum the resulting shell bounds on either side of \(U=\sqrt{z\log z}\) to get \(O(z^{-1/2})\). This is a mixed-divisor estimate and does not use independent prime phases.

For example, the arithmetic kernel factors as
\[
k_p(t-s)=k_p(1)\left(1+\frac{\mathbf1_{p\mid(t-s)}}{p-2}\right).
\]
Truncate the primes at \(z=L^4\), \(L=\log X\). The finite-window label discrepancy sums by (2) against an Euler product of size \(O(\sqrt{\log z})\). For nonzero \(t-s\) in the actual rectangles, the omitted collision reciprocal sum is \(O(L/(z\log z))\), by the product of its distinct prime factors. The limiting omitted contribution is \(O(z^{-1/2})\) by (3), and the baseline product has tail \(O(1/z)\). This proves the stated arithmetic-pair rate.

**Use the primitive frequencies to retain the physical endpoints.** In Haar averaging, distinct conductors of \(F_{i,D}\) are orthogonal. For a common conductor \(d\), the kernel is
\[
\prod_{p\mid d}\frac{p\mathbf1_{p\mid(t-s)}-1}{(p-1)^2}.
\tag{4}
\]
Expand (4) as a signed sum over \(e\mid d\), using weights \(p/(p-1)^2\) on \(e\) and absolute weights \(1/(p-1)^2\) on \(d/e\). For \(d>D\), either \(e>\sqrt D\) or \(d/e>\sqrt D\). The first case is bounded by (3); the second is \(O(D^{-1/4})\) by a half-power moment of the absolute weights. This proves absolute convergence of the limiting conductor Gram. Replacing limiting phase coefficients by finite ones for \(d\le D\) costs \(O(R_Q\sqrt{\log(2D)}/N)\) by (2), since the sum of absolute expansion coefficients is bounded by \(\prod_{p\le D}(1+(p+1)/(p-1)^2)\) over the inert support.

On the literal progression \(n=a_C+Mj\), each primitive frequency \(v/d\) becomes \(Mv/d\) with the same reduced denominator. Distinct frequencies are separated on the circle by at least \(D^{-2}\). The geometric sum over the **actual** \(T\) consecutive indices has each off-diagonal row sum \(O(D^2\log(2D)/T)\), by sorting the distances from its frequency. The diagonal coefficient energies are \(O(b_Q^2(1+R_Q\sqrt{\log(2D)}/N))\) by the preceding estimates. Applying the row-sum bound to the two coefficient vectors completes (1).

For fixed \(Q\) and \(Y\ge X/(\log X)^A\), the stated choice of \(D\) makes the conductor tail \(O((\log X)^{-2})\), the endpoint term negligible, and the finite phase term \(O_Q(\log\log X/\log X)\). To identify the **actual** \(\kappa\) covariance using this proxy would still require controlling its mixed moments with the true Boolean counts on that conductor range. Equation (1) supplies the full Gram budget and no sign for the actual residual.

### Exact physical-window replay

This checks a mixed \(19\cdot31\) conductor in an actual \(71\bmod216,\ 0\bmod7\) cell with literal native exponent boxes. It verifies the shared-label formula (4) against target-side averages, and evaluates the physical endpoint error by quotient and remainder counts. The values omit the common factor \(b_7^2\). The Gram is \(529511/524880\), and \(T\) times the physical discrepancy is \(-419957/874800\).

Run `python3 -I -B check.py` in this directory.
