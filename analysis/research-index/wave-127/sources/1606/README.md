# Break the moving Pell gcd while preserving the half-index cancellation

**The fixed shift breaks the half-index common factor on an infinite protected suborbit.** The shifted pair has \(\gcd(p,q)=203\) throughout that suborbit, so
\[
q_{\rm red}=\frac{Z}{15631}+O(\sqrt Z).
\]
Its displacement from \(53/12\) is still of order \(Z^{-1/2}\), and the center error stays bounded. The Gaussian pair is primitive and passes the four local square tests at \(2,5,11,29\). A separate real irrationality certificate proves nonsquareness at every target in the suborbit.

### Shift and gcd

Let \((U,V)\) be the frozen Pell pair at exponent \(R+Mk\), so \(U^2-250V^2=1\) and \(Z=2UV\). Use
\[
\begin{gathered}
a=2977540,\quad b=595508,\quad s=780987795287,\quad \xi=4019400,\\
t_0=53/12,\quad A=-120435875/72,\quad
\lambda=-9686810/3,\quad \mu=5455555,\\
W=V(2U+\lambda)+\mu\xi,\qquad P=t_0W+A(V+\xi),\\
p=P/77,\quad q=W/77,\qquad
X=24Z/7+a(V+\xi),\quad Y_*=bU+s,\quad D=2(X^2+Y_*^2).
\end{gathered}
\]
The shifts of \(p,q\) from their unshifted values are the integers \(1170462195875\) and \(284779971000\). The radial shift \(a\xi\) and denominator shift \(\mu\xi\) are coupled. With \(f(t)=200/(t^2-11)\), the relation \(\mu=\lambda+1000b^2/(f'(t_0)A)\) matches the added term linear in \(V\). The previous transverse shift still cancels the growing term in \(U\).

Here is an exact gcd bound. Set \(C_1=12\cdot72A\). If \(g=\gcd(p,q)\), clearing denominators gives
\[
g\mid C_1(V+\xi),\qquad
g\mid 3C_1\xi\bigl((\mu-\lambda)-2U\bigr).
\]
Eliminating \(U,V\) with the Pell equation gives \(g\mid G\), where
\[
G=\left|(6C_1\xi)^2(1+250\xi^2)-(3C_1\xi(\mu-\lambda))^2\right|\ne0 .
\]
This bound is independent of height. For Gaussian primitivity, any common prime of \(X,Y_*\) divides
\[
\mathcal R=(7ab-48s)^2(s^2-b^2)-250b^2(7ab\xi)^2.
\]
This follows by eliminating \(U\) using \(bU\equiv-s\), then eliminating \(V^2\) with the Pell equation.

Define \(m_*=\operatorname{lcm}(7\cdot1276000,\,7|\mathcal R|,\,864\cdot77G)\). Let \(\ell\) be the order of the Pell step at exponent \(MT\) modulo \(m_*\). It exists because the step is a unit. On \(k=K+\ell Tj\), \(j\ge0\), all the required residues are fixed. The replay checks \(\gcd(p,q,G)=203\), \(\gcd(X,Y_*,|\mathcal R|)=1\), \(D\equiv2\bmod40\), and residues \(1,1,5,7\) for \(F/100\) modulo \(8,5,11,29\), where \(F=D(200Z^2+36+11D)-16\).

### Bounded center error and integer exclusion

Put
\[
N=P^2-11W^2,\quad J=ND-(200Z^2+36)W^2,\quad
S=\frac{(P^2+11W^2)D+(200Z^2+36)W^2}{2PW}.
\]
Reduction by \(V^2=(U^2-1)/250\) gives \(J=J_e(U)+VJ_o(U)\) with degrees at most \(4,3\). The coefficient checks below give \(|J|<10^{100}U^4\) and \(N>U^4/100\) for \(U\ge10^{300}\), so the center error \(|J/N|\) is less than \(10^{102}\). Every frozen height exceeds this threshold. This proof uses a bounded center error of its own and does not require the previous narrow interval certificate.

There is an exact square identity \(F=S^2-16-(J/(2PW))^2\). Rationalizing \(S\) in the two-dimensional ring spanned by \(1,V\) gives
\[
S=P_e(U)+VP_o(U)+c\,V/U+O(10^{123}/U),
\qquad c=-107985654048933639343750000.
\]
The rational polynomial part takes values on the \(1/23373000\) grid. Since \(V/U=1/\sqrt{250}+O(U^{-2})\), the quadratic norm bounds the distance of \(P_e(U)+VP_o(U)+c/\sqrt{250}\) from every integer from below by \(10^{-50}\). The error in replacing it by \(\sqrt F\) is smaller for \(U\ge10^{300}\). Thus no integer square occurs anywhere on the suborbit.

### Exact replay

I checked the polynomial remainders, the protected residue, and a finite Pell control at exponent \(144\). That control has \(\gcd(p,q)=29\), a primitive Gaussian pair, the same four local passes, and an exact nonsquare \(F\). I also reran the nine positive identities and all 47 negative blocks. The new suborbit inherits \(e73\) from \(K+Tj\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

This gives one bounded-gcd, bounded-center-error exclusion at every target of the stated suborbit. A growing count of such shifted candidates per target and a tenth protected integer-coordinate positive remain open.
