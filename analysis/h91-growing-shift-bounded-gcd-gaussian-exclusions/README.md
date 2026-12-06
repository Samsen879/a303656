# Construct a growing bounded-gcd family of protected shifted Pell exclusions

**The shifted Pell construction now gives a growing family at every target of the protected suborbit.** It produces at least
\[
\frac{Z^{29/192}}{8\cdot10^{60}B C_*},
\qquad B=331270909200,\quad C_*=10^3\,3^{\,3^{96}},
\]
distinct, primitive Gaussian-supported \(D\)'s. Every retained pair has \(\gcd(p,q)=203\), so \(q_{\rm red}=Z/15631+O(\sqrt Z)\). All the candidates pass the same four local square tests, and all are excluded over the integers by one uniform real certificate.

The center error has an exact leading term \(500b^2\xi^2\). Thus this shift family gives a growing count with a controlled error, while **a fixed center-error bound can retain only finitely many shifts** in the family.

### Parametric shift and joint sieve

Use the shifted Pell model with
\[
\begin{gathered}
U^2-250V^2=1,\quad Z=2UV,\quad
(a,b,s)=(2977540,595508,780987795287),\\
t_0=53/12,\quad A=-120435875/72,\quad
\lambda=-9686810/3,\quad\mu=5455555,\quad L=77.
\end{gathered}
\]
Vary the shift by \(\xi=4019400+Bn\), \(n\ge0\), and retain
\[
1+\xi\le10^{-60}U^{1/3}.
\]
The formulas are
\[
\begin{aligned}
W&=V(2U+\lambda)+\mu\xi,&
P&=t_0W+A(V+\xi),&
(p,q)&=(P/L,W/L),\\
X&=24Z/7+a(V+\xi),&
Y_*&=bU+s,&
D&=2(X^2+Y_*^2).
\end{aligned}
\]
Here \(B=2\cdot4019400\cdot203^2\). Thus \(p,q,X,Y_*\) are integral, \(D\equiv2\bmod40\), and the residues of \(F/100\) modulo \(8,5,11,29\) are \(1,1,5,7\), where \(F=D(200Z^2+36+11D)-16\). These residue assertions hold before sieving.

At fixed \(U,V\), write \(p=p_0+p_1n,\ q=q_0+q_1n\). A new common prime of \(p,q\) divides
\[
\Delta=p_0q_1-q_0p_1=\frac{AB}{L^2}V(\mu-\lambda-2U)\ne0.
\]
Outside \(2,7,29\), it forbids at most one residue of \(n\). If both slopes vanish modulo that prime, the base gcd \(203\) rules out a forced obstruction. A new common prime of \(X,Y_*\) divides \(Y_*\) and forbids at most one more residue. The step \(B\) preserves the exact valuations at \(7,29\), and parity is fixed. Thus inclusion–exclusion over primes of \(|\Delta Y_*|\) gives a lower bound of \(N3^{-\omega}-3^\omega\) among \(N\) consecutive offsets.

Here \(|\Delta Y_*|\le10^{100}U^3\), so \(3^\omega\le C_*U^{1/32}\) by separating primes below \(3^{96}\). The allowed range contains at least \(U^{1/3}/(4\cdot10^{60}B)\) offsets. At all frozen heights the inclusion–exclusion error is at most half the main lower bound, since \(\log_2 U>2^{200}\). Also \(Z<U^2\), giving the stated count. The norms are distinct because \(X>0\) strictly increases with \(n\).

### Uniform residual and square obstruction

Put \(N_0=P^2-11W^2\), \(K_Z=200Z^2+36\), and \(J=N_0D-K_ZW^2\). The exact leading terms after reducing by \(V^2=(U^2-1)/250\) give
\[
\frac{J}{N_0}
=500b^2\xi^2
+\frac{\beta\xi}{\sqrt{250}}+\gamma
+O\!\left(10^{140}(1+\xi)^2/U\right),
\]
where
\[
\beta=\frac{1097447623981350878600/27}{49/360},
\qquad
\gamma=-\frac{35401728032391830449580317631/81000}{49/360}.
\]
The error tends uniformly to zero in the stated shift range. In particular, allowing \(\xi\) to grow cannot keep \(D\) a bounded distance from its rational center.

For the square test, set
\[
S=\frac{(P^2+11W^2)D+K_ZW^2}{2PW}.
\]
Then \(F=S^2-16-(J/(2PW))^2\). The coefficient certificate below gives
\[
S=P_e(U,\xi)+VP_o(U,\xi)+c(\xi)V/U+
O\!\left(10^{103}(1+\xi)^2/U\right),
\quad c(\xi)=-241795015783550468750\,\xi/9 .
\]
The rational part lies on the \(1/23373000\) grid. On this progression \(c(\xi)\) is a nonzero integer. Replacing \(V/U\) by \(1/\sqrt{250}\) and taking a quadratic norm gives distance from every integer greater than \(10^{-50}/(1+\xi)\). The combined error in approximating \(\sqrt F\) is less than \(10^{104}(1+\xi)^2/U\), which is smaller under the shift cutoff. This excludes every retained shift. It uses real arithmetic beyond the four local tests.

### Replay

I reran the frozen controls, including the nine positive identities and all 47 negative blocks. The suborbit is the same one defined in the preceding shifted construction by the order of the step at exponent \(MT\) modulo `mod` below. It inherits \(e73\). At the finite exact Pell exponent \(144\), offsets \(0,2,3\) all give primitive pairs, the same four local passes, and nonsquare \(F\). Offset \(1\) has gcd \(87\) instead of the base gcd \(29\), an exact control for the need to sieve. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the exact bundled frozen verifier.

This is an absolute count per protected target. It establishes neither a density statement for all Gaussian-supported \(D\) nor a tenth protected positive.
