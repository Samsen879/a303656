**The frozen-seed projection removes at most 0.0721% of the squared hinge energy.** This follows from the continuation moments themselves, with no bound on the raw variance of \(H\). For onset \(s=98\), a different input would close the whole-window gate: the negative discrepancy energy **on the active hinge** must be at most \(0.9\%\) of the current global variance allowance. I verified that budget exactly. I also constructed a control preserving the literal low-modulus profiles that shows why the existing moment budgets alone cannot give this localized estimate.

### Hinge energy on the frozen seed

Use the actual finite label multiset \(3^c+5^d\), with both exponent ranges starting at zero and ending at \(L_a-1\), where
\[
L_a=1+\left\lfloor\frac{\log(X/4)}{\log a}\right\rfloor,\qquad a=3,5.
\]
Keep repetitions, the original window \(X<n\le 2X\), and its normalization \(X^{-1}\). On the reference residue grid modulo \(Q\), let \(J\) be the finite label law convolved with the normalized two-square kernel and \(H\) the corresponding whole-period profile. The common exponent coordinates are shared across the prime-power factors of \(Q\). Use uniform probability on that grid for all norms and inner products below.

Let \(D=216\cdot3220063\) be the frozen seed modulus and \(P_d\) conditional expectation on the target modulo \(d\). For the \(s=98\) allocation put
\[
z=\tfrac{23}{4}\beta,\qquad
t_*=\frac{8z}{225(123/10)},\qquad
g_t=(1-H/t)_+,\quad 0<t\le t_*.
\]
The staged low-head proof supplies, conditional on each frozen seed and its selected phase,
\[
H\ge \frac{8\kappa_\phi}{225 C_{\rm sp}}S_A,\quad
\kappa_\phi\ge1,\quad C_{\rm sp}\le 123/10,\qquad
\mathbb E[S_A\mid S_Y]=S_Y,\quad
\operatorname{Var}(S_A\mid S_Y)\le\alpha S_Y^2+\beta S_Y.
\]
Here \(u=S_Y/m\) has mean one and inverse mean at most \(a_*\), with \(m\ge m_0=(1095/1575)/(2268000/3220063)\). The exact source inputs are in the staged low-head continuation proof used in #2057/#2109.

Take \(r=1/140\). Since \(\mathbb E[(1-u)^2/u]\le a_*-1\), the probability of \(u\le r\) is at most \((a_*-1)r/(1-r)^2\). On \(u>r\), \(H<t\) requires \(S_A\le z\), and \(S_Y>rm_0>z\). Conditional Chebyshev, followed by the inverse-mean bound, gives
\[
P_D{\bf1}_{H<t}
\le
\frac{(a_*-1)r}{(1-r)^2}
+\frac{\alpha+\beta a_*/m_0}{(1-z/(rm_0))^2}
<\eta,\qquad \eta=\frac{721}{10^6}.
\]
For every \(d\mid D\), the tower property and conditional Cauchy–Schwarz now give
\[
\|P_d g_t\|_2^2\le\eta\|g_t\|_2^2,\qquad
\|(1-P_d)g_t\|_2^2\ge(1-\eta)\|g_t\|_2^2.
\]
Thus even an exact hinge projection onto the entire frozen seed leaves at least \(99.9279\%\) of its squared energy in the complement. This limits a strategy that improves the finite gate by reducing the hinge norm alone. It leaves open cancellation between that complement and \(J-H\).

### A signed input that would close \(s=98\)

At \(t=t_*\), define
\[
\mathcal L_-(X)=\mathbb E_Q\!\left[(H-J)_+^2{\bf1}_{H<t_*}\right].
\]
The sign required for the existing soft test satisfies
\[
-\langle J-H,g_{t_*}\rangle_Q
\le \|g_{t_*}\|_2\sqrt{\mathcal L_-(X)}.
\]
The replayed \(s=98\) gate charges **830,839,303** ticks to the quadratic term and has **45,320,038** ticks left for the signed term. Its current signed charge is **469,470,048** ticks. With the same physical endpoint allowance, \(\mathcal L_-\le(9/1000)\bar\Phi_Q\) fits strictly. Here \(\bar\Phi_Q\) is the existing allowance for \(\|J-H\|_2^2\). The exact break-even ratio for this test is about \(0.0093189021\). The replay uses the original real-\(X\) prefix endpoints and denominator. The fixed-ledger gate replay is in #2113.

A sufficient alternative is
\[
\mathbb E_Q[(H-J)_+^6]\le\bar\Phi_Q^3.
\]
Hölder gives \(\mathcal L_-\le\eta^{2/3}\bar\Phi_Q<(9/1000)\bar\Phi_Q\). Either input would need to hold **uniformly for the actual profiles for every real \(X\ge2^{2^{98}}\)** under the same \(s=98\) allocation. Neither input is established here.

### Exact obstruction for the available residue moments

The obstruction survives conditioning on the **whole seed plus mod \(13\)**. Put \(q_1=13D\) and use the genuine \(h=H_{q_1}\), \(j=J_{X,q_1}\) for each real \(X\) in the gate. On the full reference grid, the event \(A=\{n\bmod 2^{14}<8\}\) has mass \(p=1/2048\) in every \(q_1\)-cell. Define an auxiliary pair by
\[
\widetilde H=
\begin{cases}
t_*/3 & \text{on }A,\\
(h-pt_*/3)/(1-p)&\text{off }A,
\end{cases}
\qquad
\widetilde J-\widetilde H=j-h-\delta({\bf1}_A-p),
\qquad \delta=3\cdot2^{-40}.
\]
The native admissible phase gives \(h\ge(12/13)\cdot1095/(27\cdot1575)>t_*\). This uses its mod \(8\) and mod \(27\) factors, the \(1095\) surviving lifts, and the minimum split-\(13\) kernel \(12/13\). Also \(\|j-h\|_\infty\le30q_1/C_0\), where \(C_0=(2/3)2^{98}\). Indeed, each base’s prefix differs in \(\ell^1\) from its final orbit law by at most \((2e+k/2)/L_a\), with transient length \(e\) and orbit length \(k\). The \(k/2\) comes from counting the final incomplete orbit. Using \(2e+k/2\le q_1\), the actual lower bounds on \(L_a\), and \(\|\nu_{q_1}\|_\infty<10\) gives the stated bound.

Both auxiliary profiles are nonnegative and preserve the exact conditional means \(h,j\). Their difference meets \(\bar\Phi_Q\), their hinge meets the head squared-norm budget, and its active mass in each seed is below \(\eta\). Yet the signed cost, even before endpoint allowance, exceeds **394 million ticks**. Reversing the sign of \(\delta\) reverses that cost while preserving the same budgets. This is a counterexample for inference from those projected profiles and moment inequalities. The auxiliary pair does not impose the full orbit convolution or the joint continuation law of the actual \(H,J\).

The following standard-library replay verifies the rational inequalities and the kernel bounds used in the control.

Run `python3 verify.py` for the exact finite controls and inequalities.

The remaining finite-scale problem is to prove an arithmetic estimate for \(\mathcal L_-(X)\), or the equivalent signed pairing at the stated budget, on the true active event. No new onset or exception-rate bound follows unconditionally.
