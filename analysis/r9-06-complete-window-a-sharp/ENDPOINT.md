# Endpoint estimate for A-sharp

Use \(Q,D,M,t\) from [the transfer](PROOF.md). Here \(L\) denotes a
natural-log upper bound for \(Q\), and \(C=\log X\). The fixed
certificate uses
\[
L=\frac{1001}{1000}Z+\frac{167}{500}H_3^2+\frac{49}{100}H_5^2
 =\frac{24843179893882023351}{500},\qquad
 C_0-\bigl[L-(83/500)\lfloor\sqrt Z\rfloor\bigr]=111/250.
\]

## Complete modulus and primitive norm

The full prime-power bound follows from \(\log q_Z=\psi(Z)<1.001Z\)
and \(L_b(H)\mid\prod_{r\le H}\Phi_r(b)\), where
\(L_b(H)=\operatorname{lcm}_{j\le H}(b^j-1)\).
Möbius inversion of coprime pairs and
\(\bigl|\lfloor x\rfloor^2-x^2\bigr|\le2x\) give
\(\sum_{r\le H}\varphi(r)\le3H^2/\pi^2+H\log H+3H/2+1/2\).
The cyclotomic product formula bounds each \(\log\Phi_r(b)\) by
\(\varphi(r)\log b+b/(b-1)^2\). The resulting normalized bound for
\(\log L_b(H)/H^2\) decreases for \(H\ge10^6\) and is below \(167/500\)
for \(b=3\) and \(49/100\) for \(b=5\). The replay checks these constants
using rational log bounds and a Machin-series lower bound for \(\pi\).
The prime bound is from BMOR Corollary 1.7 at \(q=1\).
[BMOR v3](https://arxiv.org/pdf/1802.00085v3)

With \(h=\operatorname{ord}_{Q/3^{v_3(Q)}}3\), reducing the whole eventual
3 cycle modulo \(d\mid Q\) gives the whole orbit of size \(h_d\).
Its projection kernel has size at most \(Q/d\). Convolution with the 5
law gives atoms of mass at most \(1/h_d\). Parseval, \(\varphi(d)\le d\),
and the trivial primitive energy bound therefore yield
\[
\mathcal A_{\alpha,Q}(P_Q)
 \le 2Q^\alpha\sum_{r\mid Q}r^{-\alpha}\min(1,\sqrt{r/h}),
\quad
\mathcal A_{\alpha,Q}(P)=
 \sum_{d\mid Q}\gamma(d)d^{\alpha-1}
 \sqrt{\varphi(d)\!\sum_{(a,d)=1}|\widehat P(a/d)|^2}.
\]
The Gaussian coefficient \(\gamma(d)\) is 1 at odd \(d\), zero at dyadic
depth one, and 2 at larger dyadic depths. Every \(j\le H_3\) divides
\(h\) since \(3^j-1\mid Q\). BMOR at \(H_3>10^6\) then gives
\(\log h\ge\psi(H_3)>\rho\sqrt Z\) with
\(\rho=130055661/130150000\).

Here is the complete divisor estimate used in the leading branch.
Write \(T_\sigma(Q)=\sum_{d\mid Q}d^\sigma\), \(\beta=1-\sigma\), and
\(u=\log L\ge38\), for \(1/2\le\sigma\le2/3\). The decreasing ratio
\(g(x)/\log x\), for \(g(x)=-\log(1-x^{-\sigma})\), gives the bound
\(\log(T_\sigma(Q)/Q^\sigma)\le\sum_{p\le L}g(p)
+(g(L)/\log L)(L-\theta(L))\) from \(\sum_{p\mid Q}\log p\le L\).
Replacing \(g(p)\) by \(p^{-\sigma}\) costs at most \(2(1+u)\). Abel
summation combines its boundary with \(L-\theta(L)\) to a price at most
\(L^\beta/u+2/u\). The remaining integral is
\[
\int_2^L\theta(x)x^{-\sigma-1}
 \left(\frac{\sigma}{\log x}+\frac1{\log^2 x}\right)dx .
\]
Below \(10^6\) the elementary \(\theta(x)\le x\log x\) makes this
less than 4000. Above it, \(\theta(x)<(501/500)x\), and differentiation
of \(x^\beta/\log^2 x\) bounds the integral of
\(x^{-\sigma}/\log^2 x\) by
\(L^\beta/[(\beta-10/69)u^2]\). Thus
\[
\log(T_\sigma(Q)/Q^\sigma)<
4000+2(1+u)+2/u+
 \left(1+\frac{501\sigma}{500\beta}
 +\frac{501}{500\beta(\beta-10/69)u}\right)\frac{L^\beta}{u}.
\]
At \(\sigma=19/36\) the coefficient after absorbing the additive term
is below \(23/10\), and at \(\sigma=1/2\) it is below \(9/4\).
The additive coefficient is a decreasing polynomial of degree two in
\(u\) times \(e^{-\beta u}\) on \(u\ge38\).
Take \(L=\log Q\) in these divisor estimates, using
\(.999Z<\log Q<1.624Z<(51/40)^2Z\). For \(\alpha=2/3\) use
\(\min(1,\sqrt x)\le x^{5/36}\) and the \(19/36\) bound.
For \(\alpha=0\) use \(\min(1,\sqrt x)\le\sqrt x\) and the \(1/2\) bound.
Since \(Z^{-1/36}<7/20\), the exact lower savings in units of \(\sqrt Z\)
are \((5/36)\rho-(23/10)(51/40)(7/20)/38>1/9\) and
\(\rho/2-(9/4)(51/40)/38>2/5\), respectively. Hence
\[
\mathcal A_{2/3,Q}(P_Q)<2Q^{2/3}e^{-\sqrt Z/9},\qquad
\mathcal A_{0,Q}(P_Q)<2\sqrt Qe^{-2\sqrt Z/5}.
\]
The atom argument applies to the eventual law here.

For the signed support, the product of split primes \(p\le Z\) other
than 5 and 17 is coprime to \(D\) and its product with \(D\) divides
\(Q\). BMOR Theorem 1.2 at \(q=4,a=1\) therefore gives
\(\log D<L-(499/1000)Z=L_I\). This retains every original inert
prime, including those above \(Z\). [BMOR v3](https://arxiv.org/pdf/1802.00085v3)

## Six priced branches on the literal window

The pinned Poisson estimate is \(256(d^{2/3}X^{1/3}+\sqrt X)\) per
true conductor \(d\) for the two physical endpoints. Its zero mode uses
the quadratic Gauss square \(G(a,d)^2\). The primitive norm above,
low Fourier \(\ell^1\) cost at most \(t^{-2}\sqrt M\), the coefficient
2 in the square and \(N_X\ge X/2\) give two branches, together bounded by
\[
E_H=2^{10}t^{-2}\left[
 M^{7/6}e^{2(L-C)/3-\sqrt Z/9}
 +\sqrt M e^{(L-C)/2-2\sqrt Z/5}\right].
\]
In the signed \(F\) term use
\(F=ab-\sum_\phi a^2\lambda\kappa b1_\phi S^\phi\).
Each primitive block of the normalized inert survival profile
\(S^\phi\) has \(\ell^1\) mass at most one on its true conductor.
The total low supremum coefficient over the 36 phases and the first
term is at most \(73t^{-2}\). With \(M\mid D\), including the same
coefficient 2 and normalization, the next two branches are
\[
E_S=2^{15}t^{-2}\left[
 M^{7/6}T_{2/3}(D)e^{-2C/3}+\sqrt M\,\tau(D)e^{-C/2}\right],
\]
using \(T_{2/3}(D)<2^{131072}D^{2/3+1/2048}\) and
\(\tau(D)\le2\sqrt D\).
[Pinned two-endpoint Poisson and divisor estimates](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/POISSON_FULL_ENDPOINT.md)

The periodic convolution bound uses
\(K=M^{3/2}\tau(Q)T_Q[1+\log(MQ)]/N_X\) with
\(T_Q=\prod_{p^e\parallel Q}[1+2e(1-1/p)]\le\tau(Q)^2\).
For Fourier envelopes \(C_U/d,C_V/d\), a low multiplier of supremum
\(B\) costs at most \(BC_UC_VK\), retaining full Haar product means.
Here \(C_H=2\) and \(C_{S^\phi}\le C_I<2(1+L)\).
Disjoint chooser indicators give only 36 quadratic parts of \(g^2\).
The three periodic prices for \(g^2,2FH,WH^2\), in units of \(K\), are
at most \(144(t^{-1}C_I+t^{-2}C_I^2)\),
\(4t^{-1}+288t^{-2}C_I\), and \(4t^{-2}\).
Including the signed normalization price from [the transfer](PROOF.md)
and \(\tau(Q)\le2^{262144}Q^{1/16}\) gives the fifth price
\[
E_P=2^{786446}t^{-2}M^{3/2}(1+L)^3e^{3L/16-C}.
\]
The sixth is the inherited weighted-AP endpoint price
\(E_{\rm AP}=2\cdot10^{39}(2M)^4t^{-2}e^{-C/8192}\).
The AP main carries its separate scalar normalization.
[Pinned periodic proof](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/POISSON_FULL_ENDPOINT.md) ·
[Pinned weighted AP](https://github.com/Samsen879/a303656/blob/538f323a0cb45a67421905ebdae3b4b61383e5e6/analysis/actual-weighted-raw-m1-effective-s70/README.md)

At the fixed \(C_0\), the exact replay verifies positive log margins
against \(2^{-223}\) for all six positive branches. The first is at
least \(62936\), using \(\lfloor\sqrt Z\rfloor\), \(M<2^{26000}\),
\(t^{-1}<2^{20}\), and \(\log2<7/10\). The margins increase with
\(C\), and their total error remains below \(2^{-220}\).
