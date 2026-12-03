# Proof of the fixed A-sharp transfer

## Physical window and inherited interfaces

Fix \(Z=2^{55}\), \(H_3=13777^2\), \(H_5=7546^2\),
\(C_0=49686359756255167\), \(E=71682264820174295\), and \(w=273/1250\).
Use the complete moduli
\[
Q=\operatorname{lcm}\bigl(\operatorname{lcm}(1,\ldots,Z),
             \operatorname{lcm}_{j\le H_3}(3^j-1),
             \operatorname{lcm}_{j\le H_5}(5^j-1)\bigr),\quad
D=64\cdot27\cdot5\cdot17
 \prod_{\substack{p\mid Q\\p\ge7,\ p\equiv3\ (4)}}p.
\]
The retained depths at 5 and 17 are 23 and 13. The next powers already
exceed \(Z\), and their orders exceed both cutoffs in the actual
unit reservoirs. The base-3 order modulo 5 is 4, both orders
modulo 17 are 16, and the lifts to \(25,17^2\) are nontrivial.
The original low period is \(M=680m_0\mid D\mid Q\), with
\(m_0=216\prod_{7\le p\le35801,\ p\equiv3\ (4)}p\) and \(M<2^{26000}\).

At each real \(X\) use \(C=\log X\), \(c=.99C\), and the literal lengths
\(\ell_j=\lfloor(c-\log4)/\log j\rfloor+1\) for \(j=3,5\). The shifts
\(\sigma=3^u+5^v\), \(0\le u<\ell_3,\ 0\le v<\ell_5\), are a multiset.
Let \(Y_X\) be the sum of \(r_2(n-\sigma)\) over this multiset divided
by \(\pi\ell_3\ell_5\). Keep the first-max choice among the original
36 phases and its tie rule. The eventual law \(P_Q\) and finite law
\(\mu_X\) use one shared exponent per axis across the whole modulus.
With Gaussian density \(\nu_Q(n)=Q^{-1}\#\{x^2+y^2=n\bmod Q\}\), set
\(H=P_Q*\nu_Q\) and \(J=\mu_X*\nu_Q\) using counting convolution.

Write \(k_0=8/225\), \(C_\star=967771/200000\), \(\lambda=k_0/C_\star\)
and \(t=\lambda w=3328/2073795\). With the original low-history quantities
\(\kappa,S_Y,S,A,\beta\), use
\[
z=\max(w/\kappa,AS_Y+\beta),\qquad
a=(\lambda\kappa z)^{-1},\qquad g=1-S/z.
\]
The frozen marker \(b\) satisfies \(bH\ge\lambda\kappa S\), so
\(g+abH\ge1\) everywhere. The zero set of \(Y_X\) includes all original
exceptions.
Put \(\alpha=ab\), \(F=\alpha g\), \(W=\alpha^2\). The pointwise upper
majorant is exactly
\[
[g-\alpha(Y_X-H)]^2
=g^2-2FY_X+2FH+WY_X^2-2WY_XH+WH^2.
\]
The head and adaptive floor, raw second moment, split towers, repeated
label diagonal, finite-prefix raw term, and the original cumulative
signed test-tail theorem are granted by the frozen inputs. The head
value used here is the ceiling of the 216-slice weighted aggregate in
#2060. No physical seed is newly enumerated. [Source pins](PINS.json)

## Signed physical normalization

For \(X=k+r\), \(0\le r<1\), put
\[
N_X=k+\lfloor2r\rfloor,\qquad
\delta_X=X/N_X-1=(r-\lfloor2r\rfloor)/N_X.
\]
At the same integer label \(\sigma\), the two ends are \(X-\sigma\) and
\(2X-\sigma\), with continuous length \(X\) and integer count \(N_X\).
The full Poisson product centers are \((X/N_X)\langle FJ\rangle_Q\) and
\((X/N_X)\langle WJH\rangle_Q\). The complete signed correction is
\[
-2\delta_X(\langle FJ\rangle_Q+\langle WJH\rangle_Q).
\]
The \(-2\) occurs twice in the square. All resonances remain in the Haar
product means. Their sum is \(\langle\alpha J(g+\alpha H)\rangle_Q\ge0\),
so the correction can increase the average at \(r\ge1/2\).
Since \(|\delta_X|\le1/(2N_X)\), \(|F|\le t^{-1}+t^{-2}H\),
\(W\le t^{-2}\), \(\langle J\rangle_Q=1\), and
\(\langle JH\rangle_Q\le2(1+L)\), where \(L\ge\log Q\), the total absolute
price is at most \(10t^{-2}(1+L)/X\). The endpoint price includes it.
The original weighted-AP main term still carries a separate outer
integer-normalization factor. On the entire half-line,
\(X/N_X\le X/(X-1/2)<1+10^{-18}\). [Endpoint charges](ENDPOINT.md)

## The band transfer

For a centered-17 sector write \(d=q_j5^\epsilon17m\), where \(q_0=8\),
\(q_j=2^{j+3}\) for \(1\le j\le3\), \(\epsilon\in\{0,1\}\), and \(m\)
is the full permitted odd core coprime to 5 and 17. A single exponent's
17 residue determines its dyadic and 5 coordinates since both orders
modulo 17 and 64 are 16, \(\operatorname{ord}_5 3=4\), and the 5 axis
has residue zero modulo 5 after its first term. Thus, for either axis
with that first 5 term isolated, there is at most one supported point
in each fixed \(17m\) fiber.

Let \(K_0=\nu_8=(1,2,2,0,1,2,0,0)\) and
\(K_j=\delta_{q_j/4}-\delta_{3q_j/4}\) for \(j\ge1\), and put
\(h_j(p;s)=q_j^{-1}\sum_x p(x\bmod8)|K_j(x-s)|^2\).
Smoothing a signed axis measure \(R\) only on \(q_j5^\epsilon\) and
leaving \(17m\) fixed gives the exact weighted Haar energy
\[
\frac{(4/25)^\epsilon}{17m}\sum_s |R(s)|^2 h_j(p;s).
\]
The remaining primitive projections on \(17m\) are contractions and
commute with \(p\). Jensen for the entire companion law replaces \(p\)
by its translate average. The eventual 3 companion has equal mass at
1 and 3 modulo 8. For the actual 5 prefix the imbalance between 1 and 5
costs at most \(1+1/\ell_5\). This argument retains the joint clock.

Use \(\mu_3*\mu_5-P_3*P_5=(\mu_3-P_3)*\mu_5+P_3*(\mu_5-P_5)\).
In the forced-5 sectors the second term has a cycling piece of weight
\(1-1/\ell_5\) and the separately paid piece
\(\ell_5^{-1}P_3*(\delta_1-P_5)\).
The 3 preperiod \(e\le3\) is included exactly in its ordinary counting
energy \([r(h-r)/h+e+e^2/h]/\ell_3^2\) when
\(\ell_3-e\equiv r\bmod h\). Here \(h\) is that axis's cycle length.
The contribution \((5/2)\sum_{e=0}^3 3^{-e}(e+e^2)=40/9\) is
already in the 3-axis envelope.

The frozen conductor weights are
\(\rho_{j,\epsilon}=8d_j/(17\,5^\epsilon)\) with
\(d_j=1,1/10,1/20,1/40\). In weighted Cauchy use the actual
positive mod-8 allocation \(p_{j,\epsilon}\). Its first squared factor
is at most \(C_2(p)\|V_B\|^2\), where \(C_2(p)\) is the maximum over
all eligible original histories of
\(\sum_i\rho_i E_i/p_i\) using the eight orthogonal selector energies.
The second factor is bounded by applying the weighted axis identity and
Jensen in each actual conductor and then direct-sum Minkowski. The
axis coefficients \(\Gamma_3,\Gamma_5\) are the sector sums of
\((4/5)^\epsilon/a_j\) times the maximum of \(h_j\) on the two source
parities with the averaged companion weight, where \(a_0=5/2\) and
\(a_j=4/q_j\) otherwise. The sector clock comparison uses the inherited
\(h(8x)\le8h(x)\), with
\(h(x)=\max(\min(x/4,171573/10^6),1-1/x)\).

The replay verifies \(\Gamma_3<3/4,\Gamma_5=3/4\).
For \(b_0=.621c\ge10^{10}\) a safe squared loss for parity and shortening
is \(f=(1+1/b_0)(b_0/(b_0-1))^6\). Indeed the cyclic envelope has log
slope at most 5, and its reciprocal-length prefactor contributes one
more power. The actual allocation satisfies \(C_2(p)f<q_{\rm new}^2\)
with \(q_{\rm new}=31823253/2500000000\). This gives
\[
e_B=\min\{q_{\rm old}^2d_B,\,
    q_{\rm new}^2(3/4)(\sqrt{E_{3,B}}+\sqrt{E_{5,B}})^2\},\quad B<61,
\]
where \(q_{\rm old}=81565607/5000000000\), \(d_B\) is the old full
budget, and each \(E_{j,B}\) is an unminimized positive axis envelope.
Row 61 uses \(q_{\rm old}^2d_{61}\) for the complete terminal conductor
mass. The mean-marker channel and both 5 transients retain their old
prices. The old marker's own shortening factor is verified at this
\(C_0\) using \(C_{\rm old}^2((.6c)/(.6c-1))^6<q_{\rm old}^2\).

A whole band's chosen Cauchy factors can be rescaled so the first
squared factor divided by \(q_{\rm old}^2\) is at most \(\|V_B\|^2\).
The band's contribution is consequently at most
\(2\sqrt{e_B x_B}\) for \(x_B\le\|V_B\|^2\). The original tails
\(\sum_{B\ge j}x_B\le R_j\) still apply. For any nondecreasing positive
\(\alpha_B\), Young's inequality and these tails give
\[
2\sum_B\sqrt{e_Bx_B}\le
\sum_B\bigl[\alpha_B(R_B-R_{B+1})+e_B/\alpha_B\bigr].
\]
The replay checks the slopes of a feasible pooled dual for both the
centered and the old mean-marker charge. It uses a direct rational
square-root upper bound for each pooled price.

## Half-line and ledger

The fixed envelopes are admissible for every \(C\ge C_0\). The rational
log bounds imply \(\ell_3>.91c+4,\ \ell_5>.621c+4\) and
\((.91c-3)/(.621c)>35/24\). The initial length factors decrease thereafter.
The axis envelopes are positive sums of decreasing terms of the form
\(h(K/(.91c-3))/c,\ h(K/.621c)/c,\ 1/c^2\), with fixed bucket masses,
including overflow. The old minima and the terminal are also decreasing.
The Minkowski price is increasing in its positive axis arguments, so
each chosen budget is still valid with its onset value and frozen dual.
The other raw and signed envelopes have the monotonicity proved in
sections 2–6 of the pinned R8 transfer. In particular the subtractive
high-smooth term has both the positive value and negative derivative
there proved. The exact prefix counts and endpoints may jump.
[Pinned monotonicity proof](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/ALL_REAL_X_MONOTONICITY.md)

At \(C_0\) the endpoint proof gives all six branches below \(2^{-223}\)
each, and the aggregate below \(2^{-220}\). Rational \(\log 2\) bounds
certify \((E-1)\log2<C_0<E\log2\). Thus the same envelopes cover every
real \(X\ge2^E\).

In the table each row is shown with its outward ceiling in units of
\(10^{-18}\).

| Charge | Ceiling |
|---|---:|
| Adaptive floor | 1122620320 |
| Complete marked mixed raw tail | 36777963517 |
| Low/deep raw remainder | 1 |
| Repeated-label diagonal | 4082511372 |
| Finite-prefix raw discrepancy | 2095013304 |
| Signed mean, centered channel and both 5 transients | 9055056791 |
| Endpoint reserve | 1 |

The exact seven upper bounds sum to a quantity with ceiling
\(53133165302\), while the seven displayed integers sum to \(53133165306\).
The head \(224201493278458\), the former total and two retained ticks
give the strict numerator \(224254626443762\). [Exact ledger](RECEIPT.json)
