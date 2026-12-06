# Force positive sextic sign from the actual dyadic ordinate cluster

**The case \(v_2(D)=2\) is excluded. In fact every genuine septic support has \(16\mid D\) and the positive global sextic sign.** The new obstruction comes from the actual ordinate on the support cluster reducing to \(X=1\) at \(2\). It applies at arbitrary high denominator depth. It rules out the negative-sign depth-eight branch at \(7\) and the six-nonintegral-root branch at \(31\).

The preceding denominator-\(20\) control passes the \(G\)-field square and both rational sextic places at \(2\). Its ordinate norm on this cluster has valuation \(8\) and unit \(3\bmod8\), so it fails. **The original \(T\) and \(C\) remain UNKNOWN.**

### The cluster obstruction at arbitrary depth

The preceding dyadic \(G\)-field calculation and odd-denominator exclusion give
\[
P\equiv-U^2\pmod4,
\qquad U\in\{0,1\}[X],\quad U\ne0,\quad U(1)\equiv0\pmod2.
\]
Let \(\beta_0=t+d\) be the literal rational sextic root with \(d\equiv108\bmod128\). In particular, \(\beta_0\equiv t\pmod4\). Write
\[
H(X)=(t-X)(X-\beta_0)K(X),\qquad
K(X)=G(X)\frac{J(X-t)}{X-\beta_0}.
\]
The coefficients of \(K\) are \(2\)-integral and \(K\) is a unit at every root reducing to \(1\). This follows from \(G(1)\) odd and \(J'(d)\) odd.

Let \(B\) be the monic factor containing all support roots reducing to \(1\), and write \(P=BR\) with \(R\in\mathbb Z_2[X]\). The reduction of \(B\) is \((X-1)^{2k}\), where \(k=v_{X-1}(\bar U)>0\). Let \(V\) be the monic factor of \(U\) lifting \((X-1)^k\). Then
\[
B\equiv V^2\pmod4.
\]
For this step, write \(B\equiv V^2+2E\pmod4\), with \(\deg E<2k\). Comparing \(BR\) with \(-U^2\) and dividing by \(2\) shows \(\bar V^2\mid\bar E\bar R\). Since \(\bar R\) is coprime to \(\bar V\), this forces \(\bar E=0\). This argument works even when the leading coefficient of \(P\) is highly divisible by \(2\).

Consequently
\[
N_B(K)=\operatorname{Res}(B,K)
\equiv\operatorname{Res}(V,K)^2\equiv1\pmod4.
\]
Also \(R(\beta_0)/R(t)\equiv1\bmod4\), since \(R(t)\) is odd and \(\beta_0-t\in4\mathbb Z_2\). If the global sextic sign were negative, the ratio \(P(\beta_0)/P(t)\) would be negative square. The normalized odd unit of \(B(\beta_0)/B(t)\) would then be \(3\bmod4\).

But the actual ordinate gives a square norm on the cluster:
\[
N_B(H)=B(t)B(\beta_0)N_B(K),
\]
where the sign from \(t-X\) cancels in even degree. Its normalized unit would be \(3\bmod4\), a contradiction. This proves that the global sextic sign must be positive.

The other rational sextic place, \(\beta_\infty\), forces negative sign when \(v_2(D)=2\), as the preceding reciprocal calculation showed. Thus \(v_2(D)=2\) is impossible. Combining this with the earlier exclusions of \(v_2(D)=0,1,3\) gives \(v_2(D)\ge4\).


### Replay

Run `python3 -B replay.py`. All-depth dyadic cluster norm forces global positive sextic sign on any genuine support, eliminating v2(D)=2 and giving 16|D. Exact denominator-20 negative and rational paired positive controls; original C/T remain open.
