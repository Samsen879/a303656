# Endpoint-sensitive finite signed cutoff for true gap-24 windows

The original signed Brun sum admits a **finite, endpoint-dependent frequency cutoff** with error \(O(B/\log v)\) in every critical window and separately in both original phases. At a turning endpoint the cutoff drops from order \(X/B\) to order \(\sqrt{X/B}\). Taking \(B=H/\log\log X\) makes the replacement error \(o(H/\log v)\). The signed estimate within the remaining frequency band is open.

## Exact cutoff

Fix \(C>0\), \(0<\beta<1/87\), and \(0<\eta<2/3\). Put \(H=CX^{2/3}\), \(v=X^\beta\), and take \(X^\eta\le B\le H\). The bounds below are uniform for real \(Z\in[X/3,X]\) and \(\alpha\in\{73,181\}\), for sufficiently large \(X\).

In the canonical determinant-six row, write
\[
N=\begin{pmatrix}gs&gt\\c&b\end{pmatrix},\quad
n=6/g,\quad A=s^2+t^2,\quad x=(sc+tb)/A .
\]
Here \(g\in\{1,3\}\), \(s\) is odd, \(t,c,b\) are even, and \(sb-tc=n\). The physical integer is
\[
m(x)=a_0+Ax^2,\qquad a_0=g^2A+n^2/A-12.
\]
The row coordinate \(x\) runs through a translate of \(\mathbb Z\). For each endpoint \(Y=Z,Z+H\) with \(R_Y=Y-a_0\ge0\), set
\[
F_Y=\sqrt{R_Y/A},\qquad
\lambda_Y=\sqrt{A/B}\bigl(1+\sqrt{R_Y/B}\bigr).
\]
An endpoint with \(R_Y<0\) contributes zero.

Use \(\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)\), \(D_L(u)=L\operatorname{sinc}^2(Lu)\), and the even signed kernel
\[
J_\lambda(u)=\bigl(2D_{16\lambda}(u)-D_{8\lambda}(u)\bigr)
                 \operatorname{sinc}^{8}(\lambda u).
\]
Replace each closed disk \(\mathbf1_{[-F_Y,F_Y]}\) by its convolution with \(J_{\lambda_Y}\), then subtract the lower endpoint from the upper endpoint. Use the original phase gate and original coefficients \(\rho_v(d)y(d)\) in this replacement.

With Fourier convention \(e(-u\xi)\), \(\widehat D_L(\xi)=(1-|\xi|/L)_+\). The transform of the eighth power of sinc is the probability density of the sum of eight uniforms on \([-\lambda/2,\lambda/2]\). Hence
\[
0\le\widehat J_\lambda\le1,\qquad
\widehat J_\lambda(\xi)=1\ \ (|\xi|\le4\lambda),\qquad
\widehat J_\lambda(\xi)=0\ \ (|\xi|\ge20\lambda).
\]
In particular each endpoint’s zero mode is exactly preserved. At \(q=108d\), row Poisson summation now gives a finite sum with \(|h|/q<20\lambda_Y\) for that endpoint. The multiplier is independent of \(\alpha\). Indeed, translation by \(q/2\) in the row parameter preserves the split-divisor and mod-27 gates, and toggles \(m\bmod 8\) by four, since \(c\) changes by \(2\bmod4\) and \(b\) by \(0\bmod4\). The two phase coefficients therefore still differ by \((-1)^h\), including on shared-prime rows.

### Why the boundary error has no logarithmic loss

The kernel has mass one and
\[
\int_{|u|\ge r}|J_\lambda(u)|\,du\ll(1+\lambda r)^{-8}.
\]
For \(r=||x|-F_Y|\), the convolved disk differs from the literal closed disk by at most this tail. This includes exact endpoint atoms and the singleton at \(F_Y=0\). Also,
\[
\frac{|m(x)-Y|}{B}
\le 2\lambda_Y r+(\lambda_Yr)^2 .
\]
Thus the error per representation at either endpoint is
\[
O\bigl((1+|m-Y|/B)^{-4}\bigr).
\]
Subtracting the two closed disks gives the original half-open window exactly.

The arithmetic input is a short-interval upper bound for the **absolute signed weight**. For \(I\subset[X/6,4X]\) of length at least \(X^\eta\),
\[
\sum_{m\in I}r_2(m)r_2(m+24)\,|w_v(m(m+24))|
\ll_\eta \frac{|I|}{\log v}.
\tag{1}
\]
To prove it, let \(t_p=y_p\mathbf1_{p\mid m(m+24)}\), \(y_p=(p+1)/(2p-1)\), and use the original Brun bins and cutoffs \(m_j=13+2j\). Write
\[
P_j=\prod_{p\in P_j^{\rm bin}}(1-t_p),\qquad
U_j=\sum_{r<m_j}(-1)^re_r(t),\qquad V_j=e_{m_j}(t).
\]
Bonferroni gives \(P_j\le U_j\le P_j+V_j\), so the original signed polynomial \(L\) satisfies
\[
|L|\le
\sum_S(1+|S|)\prod_{j\notin S}P_j\prod_{j\in S}V_j,\qquad
V_j\le 2^{-m_j}\prod_{p\in P_j^{\rm bin}}(1+2t_p).
\]
For fixed \(S\), split primes cannot divide both \(m\) and \(m+24\). After extracting \(\prod_{j\in S}2^{-m_j}\), the summand times \(r_2(m)r_2(m+24)\) is 16 times a product of two nonnegative multiplicative weights on the two linear forms. Their prime-power values are bounded by \(3(e+1)\), uniformly in the bin choices. Apply Nair–Tenenbaum Corollary 3 with the fixed forms \(m,m+24\), which have no fixed prime divisor, and choose its short-interval exponent below \(\eta\). [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

The Euler upper bound for \(S=\varnothing\) is \(O(|I|/\log v)\). At split primes the first-power value of either weight is at most one below \(v\) and is two above \(v\). Inert primes have zero first-power value, and higher powers contribute a uniformly bounded Euler factor. Activating a bin increases the logarithm of the upper bound by at most \(12\sum_{p\text{ in bin}}y_p/p\le12\), using the original \(\sum 2/p\le3\) bin bound. The sum over \(S\) converges uniformly since \(\sum_j e^{12}2^{-13-2j}<\infty\). [Original Brun construction and bin bounds](https://github.com/Samsen879/a303656/pull/2276)

Apply (1) to dyadic distance shells around each endpoint. Their total charge is \(O(B/\log v)\). Outside \([X/6,4X]\), the divisor bound and the fourth-power decay give \(O_\epsilon(X^{1+\epsilon}(B/X)^4)=o(B/\log v)\). This proves the replacement estimate for the **combined original signed sum**, without a separate boundary charge for each \(d\).


For B=H/log log X this comparison costs o(H/log v). The estimate is for replacing the original signed sum by its finite endpoint-dependent smoothing, not for the magnitude or sign of the remaining frequencies. It is also not a claim about individually bounding the sharp Fourier tail of each divisor. The short-sum theorem used above has been checked against [the authors' Corollary 3, printed page 7](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7); the weights are a product of nonnegative multiplicative functions bounded on prime powers by 3(e+1), so the required class constants are uniform and the short-interval exponent may be chosen below η.

Run `python3 -I -B verify.py` for exact multiplier, turning endpoint, shared-prime phase and literal negative-weight controls. This does not establish the every-window Boolean main order. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Related controls and original Brun setup: #2276, #2341, #2346.
