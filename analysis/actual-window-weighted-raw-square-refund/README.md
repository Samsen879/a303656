I derived a **weighted raw-square refund** using only the existing one-point lattice estimate. It applies before the real-integer denominator conversion, keeps the exact adaptive \(a^2\), and can include mixed conductors absent from the reference modulus. For one explicit \(s=75\) allocation, a uniform refund of \(4.704\times10^{-16}\) would close the old #2057 target. I did not prove that much refund on the full native history.

### Weighted projection on the physical window

Use the frozen \(Y_X,J_q,H_q,T\), put \(E=Y_X-H_q\), and set
\[
b(n)=1-\frac{t^2}{T(n)^2}.
\]
Thus \(0\le b\le1\) and \(a^2=t^{-2}(1-b)\). The weight \(b\) reads the full low target history, but no continuation targets. It is measurable modulo
\[
r=216\prod_{\substack{7\le p\le35801\\p\equiv3\ (4)}}p,\qquad r\mid q.
\]
In particular, the modulus needed for the raw-square weight is smaller than the modulus of the signed test \(ag\). N1 definitions and transfer

For a finite set \(\mathcal D\) of integers \(d\nmid q/r\), define
\[
U_d=\sum_{e\mid d}\mu(d/e)P_{re},\qquad
F_d=U_dJ_{rd},\qquad F=\sum_{d\in\mathcal D}F_d .
\]
Here \(P_m\) is target averaging modulo \(m\), and \(J_{rd}\) uses the **literal two finite exponent prefixes**, including their multiplicities. The operator \(U_d\) selects the characters whose conductor \(k\) satisfies \(\operatorname{lcm}(k,r)=rd\). This also allows \(d\) to increase a prime power already in \(r\).

On the uniform grid of a common modulus, \(U_dH_q=0\) because \(d\nmid q/r\). The \(U_d\) are mutually orthogonal and commute with multiplication by \(b\). That commutation follows directly from \(r\mid re\) for each projection in \(U_d\). Consequently,
\[
\langle bF_d,H_q\rangle=0,\qquad
\langle bF_d,J_{rd}\rangle=\langle bF_d^2\rangle,\qquad
\langle bF_d,F_e\rangle=0\quad(d\ne e).
\]
These identities use the actual label law in every projection. No exponent clocks are resampled.

Write \(A_XG=X^{-1}\sum_{X<n\le2X}G(n)\). Completing the square on the **physical integers** gives
\[
\begin{aligned}
t^2 A_X(a^2E^2)
 &=A_X(E^2)-A_X(bE^2)\\
 &\le A_X(E^2)-2A_X(bEF)+A_X(bF^2)\\
 &\le A_X(E^2)-\mathcal E_b(X)+\epsilon_{\mathcal D}(X),\\
\mathcal E_b(X)&=\sum_{d\in\mathcal D}\langle bF_d^2\rangle .
\end{aligned}
\]
This refunds a lower bound on the actual squared error carried by the complementary weight \(b\). Since the family lies outside \(q\), it does not spend any of the already-paid \(\|J_q-H_q\|_2^2\) energy.

The physical error can be paid **term by term**, even when the common modulus used to state orthogonality is too large to transfer. With \(B_d=\|F_d\|_\infty\), a sufficient error is
\[
\epsilon_{\mathcal D}(X)=
2\sum_d B_d\left(\frac{4rd}{\sqrt X}+\frac{(rd)^2}{X}+\frac{qd}{X}\right)
+\sum_{d,e}B_dB_e\frac{r[d,e]}{X}.
\]
For \(Y_XbF_d\), use the shaped lattice estimate at modulus \(rd\) and \(\langle J_{rd},1\rangle=1\). For \(H_qbF_d\), use the period \(\operatorname{lcm}(q,rd)\le qd\), the residue-count error of at most one per class, and \(\langle H_q,1\rangle=1\). For \(bF_dF_e\), use period \(r[d,e]\). All three steps preserve the half-open physical window. Inherited shaped lattice estimate

For scale, take **every** \(d\le2^{2^{68}}\) with \(d\nmid q/r\). Even the crude bounds \(B_d\le rd^2\), \(\log_2r<2^{20}\), and \(q<X^{3/5}\) give \(\epsilon_{\mathcal D}<2^{-220}\) for all real \(X\ge2^{2^{75}}\). Indeed, writing \(K=2^{68}\), the three error groups are bounded by
\[
10\,2^{2\cdot2^{20}+4K-2^{74}},\qquad
2\,2^{2^{20}+4K-2^{75}/3},\qquad
2^{3\cdot2^{20}+8K-2^{75}}.
\]
This is an admissible spectral range. It does not require constructing its common modulus or enumerating the entire range.

### What would close the gate

For \(Z=21\cdot2^{69}\), \(w=17/100\), \(c_*=111/20\), and the proved \(K_{11}<15/2\), I recomputed the \(s=75\) budget with the **full** prefix norm in the signed test, so this comparison does not rely on extending the \(s=76\) inert short-mass estimate to a smaller \(Z\). Using \(50<\log Z<51\) and including the extra endpoint tick-scale error before division by \(t^2\), the unrefunded payment is below **1,181,012,152 ticks**, against **784,431,391** available. The corresponding raw-square refund threshold is below \(4.704\times10^{-16}\), about **52.6%** of the complete raw bound \(R\) in this allocation.

Thus a sufficient arithmetic input is
\[
\inf_{X\ge2^{2^{75}}}\ \sum_{d\in\mathcal D}
    \langle (1-t^2/T^2)(U_dJ_{rd})^2\rangle
\ \ge\ 4.704\times10^{-16}.
\]
The sum is nonnegative and uses the full low history. An unweighted spectral energy estimate alone does not give this lower bound. This is where the new mechanism can escape the fixed \(s\le75\) budget obstruction, and where it still needs arithmetic input.

### Exact native control

In a reduced projection with \(r=q=1512\), take the actual \(X=10^6\) label rectangle of lengths \(12,8\) and target address \(179\bmod1512\). The conditional energies of the \(11\), \(13\), and **mixed \(143\)** components are respectively \(305/213444,\ 218/51597,\ 245/1656369\). All cross terms vanish exactly. Any positive value of the low-history weight \(b\) on that cell multiplies each energy by that same value. This checks that a mixed component supplies a separate weighted refund on genuine labels. It makes no numerical claim about the full N1 refund.

Run `python3 verify.py` for the exact finite native control.

The projection and endpoint estimates are unconditional. The uniform weighted energy lower bound, and hence \(s=75\), remain open.
