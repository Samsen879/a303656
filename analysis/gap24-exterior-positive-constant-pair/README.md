# Pairing one exterior top positive with the constant branch

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The unmerged inputs are pinned below. The argument uses the reduced-class Shiu method of #3546 with the actual two-square weight. It does not use the pending two-form correlation estimate.

- [#3539, 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)
- [#3546, 9b8df23f62a2b172e35c97fa64afad0a18fb6490](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md)
- [#3555, 3aed8070832c5965667485c36eb87c009539628b](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md)
- [#3567, acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58](https://github.com/Samsen879/a303656/blob/acf47bcd0b766f8e5f88ac2d4206cb37f1ff5c58/analysis/gap24-positive-dyad-low-pool/README.md)

## Word sets and conclusion

Use the original \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), \(\ell=1+\operatorname{bitlength}(v)\), \(B_{\log}=\ell^7\), \(H=CX^{2/3}\), \(T=X/H\), and \(\delta=\epsilon/T\). Let \(L\) be the exact #3555 prefix, with product \(P_L\le2(\ell-1)\). Let \(\mathcal R\) be the singleton outside-negative family from the zero-top grouping:
\[
 Y=\ell(1+\operatorname{bitlength}(\ell)),\qquad
 \mathcal R=\{r\ {\rm split}:Y\le r\le\lfloor\ell^6/2\rfloor\}.
\]
Take any set \(\mathcal V\) of split primes in \((v/2,v]\), including the whole dyad. For every \(r\in\mathcal R\) allow every original direction on \(L\), require the full negative direction at \(r\), and use one of the following exterior patterns:
- the constant direction at every other prime;
- exactly one positive direction at some \(q\in\mathcal V\), with constants elsewhere.

The constant branch occurs **once per \(r\)**, jointly with the sum over all \(q\). The prefix can include both kinds of active support. Every word has \(b\le P_L r\le B_{\log}\) and \(ab\le P_L r v\le D\) for large \(v\), so both bounds allow the entire grouping. The identity at \(216\) is retained.

For fixed \(C>0\) and \(0<\epsilon\le1/100\), all sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each original phase \(\alpha=73,181\bmod216\) separately, the paired grouped real-discrete net is at least
\[
 -O_{C,\epsilon}\!\left(\frac{Ha_v}{1+\log\ell}\right).
 \tag{1}
\]
The same calculation also gives a bound for the genuinely additional one-positive family by itself:
\[
 \left|\mathcal D_{\alpha,\mathrm{add}}(X,Z)\right|
    \ll_{C,\epsilon}\frac{Ha_v}{\ell(1+\log\ell)} .
 \tag{2}
\]
The original endpoint multiplier is \(\widehat j_{\delta/4}(t)^4[b_{R(Z+H)}(t)-b_{R(Z)}(t)]\), \(R(s)=\operatorname{arcosh}(1+s/12)\), on \(X^{1/6}<t<X^{3/8}\). The source is combined by full eigenspace at each eigenvalue. Formula (1) replaces the matching singleton constant-branch budget when the two branches are paired. Formula (2) can instead be added to an existing base payment.

## 1. Exact original Brun coefficients and a top-box comparison

Let \(x_p=2/p\) on background, and use \(\partial_r,\partial_{rq}\) for literal multilinear derivatives. Write
\[
 c_r=-\partial_r W_v(x)/a_v,\qquad c_{rq}=\partial_{rq}W_v(x)/a_v.
\]
These are the original coefficient factors, since \(B_d=y(d)\partial_d W_v(x)\). For sufficiently large \(v\), every \(r\in\mathcal R\) is in a box \(j\ne0\) whose index tends to infinity uniformly. Every \(q\in\mathcal V\) lies in box zero, whose cutoff is 12.

For fixed \(r\), put \(L_r=-\partial_r U_j(x)>0\), \(M_r=\partial_r V_j(x)\ge0\), and \(P=\prod_{i\ne j,0}U_i(x)\). Positivity of \(L_r\) holds uniformly since the odd shifted truncation in its box differs from the local full product by at most \(3^{K_j}/K_j!\). Fixed #3539 gives local full products at least \(e^{-5}\) and total overflow ratio below \(1/2\). Thus \(L_r/U_j\asymp1\), \(M_r/U_j=O(1)\), and \(c_r\asymp1>0\). With \(\Sigma=\sum_{i\ne j,0} V_i/U_i\), put \(\lambda_r=1+M_r/L_r-\Sigma\ge1/2\). The exact derivative in the top variables is
\[
 -\partial_r W_v= L_rP(\lambda_r U_0-V_0).
\]
At the background point this is at least \(L_r P U_0/2\), because \(\Sigma+V_0/U_0<1/2\).

For fixed top \(q\), \(-\partial_q U_0=U_{11}^{(q)}\ge e^{-5}-3^{12}/12!>0\) by Bonferroni. Therefore \(c_{rq}>0\). At \(x_q=1\) the literal box polynomials telescope to \(U_0=e_{12}^{(q)}\), \(V_0=e_{12}^{(q)}+e_{13}^{(q)}\), with the marked variable omitted. Consequently
\[
 \begin{split}
 (1-x_q)c_{rq}-c_r
   &=a_v^{-1}\partial_r W_v(x^{q=1}),\\
 \frac{\partial_r W_v(x^{q=1})}{-\partial_r W_v(x)}
   &\le\frac{2e_{13}^{(q)}+e_{12}^{(q)}}{U_0}
     \le150\!\left(\frac{2\cdot3^{13}}{13!}+\frac{3^{12}}{12!}\right)<\frac14 .
 \end{split}
 \tag{3}
\]
The second inequality uses \(U_0\ge e^{-5}>1/150\). This is a finite-box comparison, including the overflow. It implies \(0<c_{rq}/c_r\le3/2\) for \(q\ge13\).

Write \(z_q=y_q k_q^+(M)\), \(g_r=-y_r k_r^-(M)\), \(r_p(M)=1-y_pD_p(M)\), and \(\mathcal A_L=\prod_{p\in L}(1-2/p)^{-1}\ll1+\log\ell\). The original box polynomial factors exactly over \(L\) by the #3555 selector. Grouping all prefix directions, then grouping the constant branch and the whole exactly-one-positive sum, gives the following exact normalized source:
\[
 \frac{F(M)}{a_v}
   =\mathcal A_L\prod_{p\in L}r_p(M)\sum_{r\in\mathcal R}c_r g_r(M)B_r(M),
 \qquad
 B_r(M)=1-\sum_{q\in\mathcal V}(c_{rq}/c_r)z_q(M).
 \tag{4}
\]
There is no division or replication of an original \(B_d\). Equation (4) does not introduce an all-constant atom, because the same full negative direction at \(r\) occurs in both branches.

## 2. A rare-event lower bound for the grouped factor

The three exact states at top \(q\) give \(z_q<0\) at \(S_q=0\), \(0<z_q\le1/2\) at \(S_q=1\), and \(0<z_q\le1\) at \(S_q=2\). Equation (3) implies \(B_r\ge1/4\) when there is at most one state 1 and no state 2 across \(\mathcal V\). On the actual kernel support \(m\asymp X\), at most \(O(1)\) top primes can divide \(m(m+24)\), since each exceeds \(v/2\). The state-zero factors cost \(O(\sum_{\mathcal V}1/q)\). Thus \(|B_r|\ll1\) everywhere on that support. Its negative part is bounded by an absolute constant times
\[
 {\bf1}_{\exists q:S_q=2}+{\bf1}_{\exists q\ne q':S_q=S_{q'}=1}.
 \tag{5}
\]
The first class requires \(q^2\mid m(m+24)\). The second requires divisibility by two distinct top primes. Together with the exact signs of \(g_r\), (4) gives a negative part controlled by the adverse \(g_r\) states and the two events in (5). For the adverse states, \(|g_r|\le1/r\) and \(r\mid m(m+24)\); hence
\[
 \mathcal A_L\sum_{g_r<0}|g_r|
     \ll \mathcal A_L\frac{\log X}{Y\log Y}\ll (1+\log\ell)^{-1}
\]
pointwise. The unweighted kernel count is \(O_{C,\epsilon}(H)\) by fixed #3555.

Here are the exact arithmetic inputs for the remaining window estimates. Define \(f_2=r_2/4\), with local split value \(e+1\) on \(p^e\), inert value \({\bf1}_{2\mid e}\), and value one at powers of two. For each root assignment with relatively prime split-supported forced factors \(U\mid m\), \(V\mid m+24\), \(UV\le D^2\), one has
\[
 \sum_{\substack{m\in I,\ m\equiv\alpha\ (216)\\ U\mid m,\ V\mid m+24}}
 f_2(m)f_2(m+24)\ll
 \frac{H(1+\log X)}{UV}\tau(U)\tau(V).
 \tag{6}
\]
Here \(I\) is any interval of length \(O(H)\) in \(m\asymp X\). To see (6), use the forced-factor Cauchy–Schwarz proof from fixed #3546 with \(f_2^2\) in place of \(F_3^2\). The quotient variables are in reduced progressions modulo \(216V\) and \(216U\), and the Shiu length and modulus exponents \(1/3,3/4\) have margins \(1/32,3/64\). The nonnegative multiplicative \(f_2^2\) has prime value 4 at split primes, 0 at inert primes and 1 at 2, and satisfies the prime-power and small-power growth conditions. Its Shiu exponent is \(4/2-1=1\). The exclusions of forced split primes in the exponential dominate their totient factors, since \((p/(p-1))^{1/2}e^{-2/p}\le1\). Factoring the split parts costs \(\tau(U)\tau(V)\) and leaves inert parity intact. No per-root endpoint error is added.

On the smoothed support, at most \(16 f_2(m)f_2(m+24)\) native matrices belong to a given \(m\). Expand
\[
 |g_r|\le 3/r^2+(2/r){\bf1}_{r\mid m(m+24)}+{\bf1}_{r^2\mid m(m+24)}.
\]
With (6), the total local factor is at most \(17/r^2\), including both roots. For the two events in (5), the corresponding factors are \(6/q^2\) and \(16/(qq')\). The complete forced modulus is at most \(r^2v^2\ll D^2\). The union in (5) can be estimated at fixed \(Z\), giving the geometric rare contribution
\[
 O\!\left(
 Ha_v\mathcal A_L(1+\log X)
 \left(\sum_{r\in\mathcal R}17/r^2\right)
 \left(\sum_{q\in\mathcal V}6/q^2+
              \sum_{q<q'\in\mathcal V}16/(qq')\right)
 \right)
 \ll \frac{Ha_v}{\ell^2(1+\log\ell)} .
\]
Here \(\sum_{r\ge Y}1/r^2\ll 1/(Y\log Y)\) by the prime upper bound, and the dyadic reciprocal mass is \(O(1/\ell)\). This proves the geometric version of (1), with both literal physical endpoints retained.

For the positive-only addition, remove the 1 in \(B_r\). The same nonnegative majorant via (6), now with \(|z_q|\le2/q+{\bf1}_{q\mid m(m+24)}\), assigns \(6/q\) to the single exterior positive. Its geometric absolute mass is \(O(Ha_v/(\ell(1+\log\ell)))\). This is a separate absolute geometric estimate. It does not rely on subtracting two one-sided bounds.

## 3. Same-projection spectral subtraction and scope

Apply the unchanged #3539 absolute bounds for the other spectral pieces to each of these original word selections. Their constant term is exactly zero because of the mandatory active negative \(r\). The spectral errors have fixed power savings relative to \(H\), including the far margin \(1/384\); the lower frequency endpoint belongs to the middle and the upper endpoint to the far piece. Together with \(a_v\gg(1+\log v)^{-1}\), these errors are negligible for both (1) and (2). This proves the asserted full original open-band net bounds after merging equal eigenvalues. The kernel support estimate did not move either defining radius.

The families include the whole one-positive top dyad for each allowed \(r\), with arbitrary original prefix choices. The exterior negative \(r\) is not in the exact prefix, and the top primes belong to box zero. The estimates leave the remaining one-top-positive words with unrestricted outside directions, as well as the rest of the low pool, open. They do not give spectral total variation or a Boolean bound.

## Replay

Run python3 -I -B replay.py. It checks literal Brun values through the specialization \(x_q=1\), the derivative ratio, both signs of the grouped factor on a three-top-prime subalphabet, and the original words on two native phases with fractional physical starts. The finite subalphabet is a check of the identities. Uniformity over the whole dyad follows from the proof.
