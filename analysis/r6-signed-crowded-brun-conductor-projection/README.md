# Pay the crowded late-bin signed residual family at all retained frequencies

**A family of polynomially large residual conductors with divergent reciprocal mass can be removed from the signed remainder.** The bound sums every frequency in the family, retains the original Brun signs, and holds on the angular complement at moderate depth.

Let \(\mathcal P_j=\{p\equiv1\bmod4:v^{2^{-j-1}}<p\le v^{2^{-j}}\}\) be the original Brun bins. For \(J\ge1\), take the residual conductors
\[
\mathcal F_J=
\left\{f:\ f\text{ meets }\mathcal P_0
\ \text{and}\ 
\omega(f\cap\mathcal P_j)\ge j\text{ for some }j\ge J\right\},
\]
where \(\omega(f\cap\mathcal P_j)\) counts the prime divisors of \(f\) in that bin. Uniformly in the original critical windows and separately in phases \(73,181\bmod216\), their combined signed contribution satisfies
\[
\boxed{\quad
|E_{\alpha,\mathcal F_J}|
\ll \frac{H}{\log v}\sum_{j\ge J}\frac{C_0^j}{j!}
+O_\epsilon(X^{-1/3+\epsilon}).
\quad} \tag{1}
\]
Here \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), and \(B=H/\log\log X\) is the previous smoothing scale. The bound holds for every real \(Z\in[X/3,X]\) and any common, endpoint-independent selection of top rows with squared norm \(\asymp X\). In particular it applies to the angular complement in the \(X^{4/5}\) strip.

Put \(L=\log\log v\) and take \(J=\lfloor L/(10\log L)\rfloor\). Then (1) saves \((\log v)^{-1/10+o(1)}\) relative to \(H/\log v\), while
\[
\sum_{\substack{f\in\mathcal F_J\\\rho_v(f)\ne0}}\frac1f
\gg(\log v)^{1/20}.
\tag{2}
\]
Every such conductor exceeds \(\sqrt v\). The saving comes from recombining the unrestricted cofactor primes before taking absolute values.


Independent Wave 285 rederived the exact centered Taylor transfer, original sign, complementary CRT gates and all short interval hypotheses. The analytic proof is in proof.md. Run `python3 -I -B verify.py` for the independent modular and true endpoint controls. This result removes the specified family only, even though it is not a sparse weighted-reciprocal tail. Remaining thinly spread or otherwise complementary conductors and the critical every-window Boolean count are open. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d` and the frozen signed Brun, smoothing #2353.
