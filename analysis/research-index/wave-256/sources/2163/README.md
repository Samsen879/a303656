# Physical refund ceiling with retained depths and the far tail

Run `python3 verify_middle.py && python3 verify_far.py` for the two exact arithmetic replays. The ceiling starts with the same shell as #2156 and uses the unchanged literal allocation of #2139. It does not give an s=75 onset.

The next outer-prime sector contributes **less than \(1.25\times10^{-18}\)**, even including its mixed products with the previously bounded shell and retained-depth layers. This gives a combined physical refund below **\(4.700\times10^{-16}\)** on the original window, still more than \(3.9\times10^{-19}\) short of the tested allocation’s required refund. The new bound holds uniformly for every real \(X\ge2^{2^{75}}\).

### The new sector

Keep \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), \(C=\log X\), and the unchanged adaptive weight \(b\). Put \(Y=4Z/3\). Admit every prime \(Y<p\le Z^2\) satisfying either
\[
\max(k_3(p),k_5(p))\ge p^{5/6},
\qquad\text{or}\qquad
\min(k_3(p),k_5(p))\ge p^{2/3},
\]
where \(k_a(p)=\operatorname{ord}_p(a)\). Allow every depth of those primes, all retained cofactors, and all mixed products with the previous family. The physical multiplier cutoff remains \(d\le2^{2^{64}}\).

Write \(\rho_X(p)\) for the collision probability of the **literal finite label multiset**. In the first class, fixing the other three exponents bounds the collision probability by \(p^{-5/6}+5/(3C)\). In the second class, the complete collision probability is at most \(2/p\): the nonzero Fourier contribution is bounded by \(p/(k_3^2k_5)\), using the subgroup Gauss bound on the first axis and Parseval on the second. The finite-prefix comparison \(\rho_X(p)\le2\rho(p)+2\|\mu_{X,p}-P_p\|_2^2\) then gives \(4/p+100/(9C)\). Neither calculation separates the exponent clocks across primes.

For \(s=5/6\), partial summation with \((49/50)x\le\theta(x)\le(51/50)x\) gives
\[
\sum_{p>Y}p^{-1-s}
\le \frac{(51/50)/s+2/50}{Y^s\log Y}.
\]
In detail, replace \(1/\log p\) by \(1/\log Y\) and integrate \(\sum_{p>Y}(\log p)p^{-1-s}\). Its lower boundary is \(-\theta(Y)Y^{-1-s}\), which gives the subtraction responsible for the displayed constant. Also,
\[
\sum_{Y<p\le Z^2}\frac1p
\le \frac{51}{50}\left(\log\frac{\log Z^2}{\log Y}+\frac1{\log Y}\right)
<0.7344.
\]
This follows by partial summation with \(1/(x\log x)\), dropping the negative lower boundary. [Staged explicit prime bounds](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

For every actual label difference \(h\), the absolute primitive kernel mass at an outer prime is at most \({\bf1}_{p\mid h}/p+{\bf1}_{p\nmid h}/p^2\), including \(h=0\). Let \(U(h)\) sum these masses over the new sector. Its pointwise ceiling is \(0.7344<3/4\), and its mean is bounded by
\[
\mathbb E U(h)
\le \frac{(51/50)/(5/6)+2/50}{50Y^{5/6}}
       +\frac5Y+\frac{100}{9C_0}(0.7344)
<8.334\times10^{-21},
\quad C_0=\frac{693147}{10^6}2^{75}.
\]
The \(5/Y\) pays both the \(4/p\) collision term and the inactive-prime kernel term.

In the pair expansion, the product over old active coordinates is bounded pointwise by \(1/(1-P-D_{\max})<1.01\), using the previous shell and retained-depth masses. The new product minus one is bounded by \(e^{U(h)}-1\le(3/2)U(h)\). Thus **all layers using at least one new prime**, including their mixed terms, cost at most
\[
\frac{99}{1-P-D_{\max}}\frac32\,\mathbb E U(h)
<1.25\times10^{-18}.
\]
Here \(99\) bounds \(\|\nu_q\|_2^2\). The actual weight \(b\) preserves orthogonality of the layers, and \(b\le1\) is used only for the energy upper bound.

Adding the previous periodic bound gives less than \(4.699\times10^{-16}\). The physical transfer uses the same periods \(qd\) and \(q[d,e]\), with the same multiplier cutoff. Its linear and quadratic endpoint charges remain at most \(2^{-300}\|G\|_b\) and \(2^{-300}\|G\|_b^2\) for any test \(G\) in the enlarged subspace. Completing the square therefore gives the stated \(4.700\times10^{-16}\) bound on \(X<n\le2X\). [Physical lattice and endpoint transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)

### Audit trail for the retained-depth replay

Here is the map from its rational terms to the analytic bounds. Let \(W_*=\sqrt Z\), \(A_*=Z^{1/3}\), \(W=\lfloor W_*\rfloor\), and \(A=23{,}000{,}000<A_*\). At a retained prime with \(a=v_p(q)\), the absolute depth tail is bounded by the positive term \(p^{-a-1}{\bf1}_{p^{a+1}\mid h}\) plus the negative boundary’s magnitude \(p^{-a-2}{\bf1}_{p^a\mid h}\).

For primes with both \(p^\gamma\mid3^{k_3(p)}-1\) and \(p^\gamma\mid5^{k_5(p)}-1\), write \(T_\gamma(y)=\sum_{p>y}\rho(p)/(p-1)\) over that set. The order-LCM bound divides its packing constants \(D_3,D_5\) by \(\gamma\). The integral
\[
\frac32\int_0^\infty u^{-5/2}\log(1+D u^2)\,du
=\pi\sqrt2\,D^{3/4}
\]
then gives \(31\gamma^{-3/4}y^{-3/4}/\log y\) for the two order terms. The ordinary \(1/p\) collision term gives \(\sum_{p>y}1/[p(p-1)]\le2/y\). Thus the leading coefficients can be rounded up to \(19\) at \(\gamma=2\) and \(11\) at \(\gamma=4\). [N1 collision coefficients and log-LCM inputs](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

| Prior replay term | Analytic source |
|---|---|
| \(19/(25r_{78})+2/Z\) | Above \(W_*\), \(a=1\). The exceptional-prime sum with weight \(p^{-2}\) is at most \(T_2(W_*)/W_*\). Here \(r_{78}=\lfloor Z^{7/8}\rfloor\), and \(\log W_*>25\). |
| \(19/(16A^2r_{34})+2/A^3\) | Between \(A_*\) and \(W_*\), \(a=2\). The \(p^{-3}\)-weighted sum is at most \(T_2(A)/A^2\), with \(r_{34}=\lfloor A^{3/4}\rfloor\) and \(\log A>16\). |
| \(((22/5)70+36)/Z\) | Below \(A_*\), exceptional primes belong to the depth-four set. The finite check excludes them through \(y_0=40000\). The exact summation formula is \(B(x)=(y_0-1)T_4(y_0)-(x-1)T_4(x)+\int_{y_0}^x T_4(t)\,dt\), with \(B(x)=\sum_{y_0<p\le x}\rho(p)\) on that set. Using \(T_4(t)<(11/10)t^{-3/4}+2/t\) gives \(B(A_*)<(22/5)A_*^{1/4}+2+2\log A_*\). Now \(A_*^{1/4}<70\), \(\log A_*<17\), and each coefficient is below \(1/Z\). |
| \(53/Z+1/W^2\) | For primes with a lift, the positive term costs at most \(p^{-a-2}\); the negative term has the same bound for every prime. Sum the two bounds below \(W_*\) using \(2(1+\log W_*)<53\), and above it using \(2\sum_{n>W} n^{-3}\le1/W^2\). |
| \(6/Z\) | Direct payment for \(2,3,5\), with the dyadic factor four. |
| \(2\cdot101\cdot50( W/Z+1/W)/(9C_0)\) | The finite-prefix error at **both** powers. The sum of \(p^{-a-1}\) is at most \(W/Z+1/W\), and \(p^{-a-2}\le p^{-a-1}\). |
| \(D_{\max}=(W+6)/Z+1/W\) | Pointwise bound after summing all absolute depths, using at most \(p^{-a-1}\) per odd prime and paying the small primes directly. |

### Exact replay



The remaining outer region includes primes between \(4Z/3\) and \(Z^2\) that fail both order conditions, and primes above \(Z^2\). This bound does not settle their weighted refund. No onset change or GitHub write was made.

---

**The entire sector above \(Z^2\) costs less than \(1.07\times10^{-20}\)** in periodic refund energy, including mixed products with every previously bounded layer. After physical endpoint transfer, the enlarged family still has refund below \(4.700\times10^{-16}\). The unchanged allocation requires \(4.703904064473635\ldots\times10^{-16}\), leaving a strict gap of more than **\(3.90\times10^{-19}\)**.

The prime-power audit also passes. The finite-prefix **collision** comparison holds at every prime-power depth. The proof for powers of \(3\) and \(5\) uses the opposite, unit base and avoids an incorrect transient-free norm estimate.

### All primes above \(Z^2\)

Keep \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), \(K=2^{64}\), and the fixed multiplier cutoff \(d\le2^K\). The new sector admits every prime \(p>Z^2\), at any depth allowed by that cutoff. It includes every retained cofactor and mixed products with the shell, retained-depth, and long-order sectors already bounded.

Write \(C=\log X\), \(Y=Z^2\), \(L=\log Y>100\), and \(R=2\log C/L\). The actual weight \(b=1-t^2/T^2\) is measurable modulo \(q\), so it preserves orthogonality of the relative-conductor layers. For the energy upper bound, use \(b\le1\) after that decomposition. For a literal label difference \(h\), the sum of absolute primitive kernels over the depths at \(p\) is bounded by
\[
x_p(h)=\frac{{\bf1}_{p\mid h}}p+\frac1{p^2}.
\]
The sum is also at most \(1/p\), including for \(h=0\).

**Primes \(Y<p\le C^2\).** Expand the product minus one by its largest active prime. Partial summation with \(\theta(x)<(51/50)x\) bounds the product of the preceding far-prime factors by
\[
\prod_{Y<\ell<p}(1+1/\ell)
\le \frac{51}{50}\left(\frac{\log p}{L}\right)^2.
\]
Putting \(f(x)=(\log x/L)^2\), the existing two-base order bound gives \(T_\rho(y)=\sum_{p>y}\rho(p)/(p-1)<14y^{-3/4}/\log y+2/y\). The weighted sum is controlled by the explicit integration
\[
\begin{aligned}
\sum_{p>Y} f(p)\frac{\rho(p)}{p-1}
&=T_\rho(Y)+\int_Y^\infty f'(x)T_\rho(x)\,dx\\
&\le \left(\frac{14}{L}+\frac{112}{3L^2}\right)Y^{-3/4}
 +\left(2+\frac{4(L+1)}{L^2}\right)Y^{-1}\\
&<Y^{-3/4}+3/Y.
\end{aligned}
\]
Use \(\rho_X(p)\le2\rho(p)+100/(9C)\) for the literal prefixes. Also \(\sum_{p>Y}f(p)/p^2<2/Y\) by comparison with the integral over all integers. For the prefix term, \(\sum_{Y<p\le C^2}1/p\le(51/50)(\log R+1/L)\). Writing \(u=\log(C/C_0)\), with \(C_0=(693147/10^6)2^{75}\), gives \(R\le53/50+u/50\). The replay bounds the resulting polynomial times \(e^{-u}\) exactly. [N1 two-base order and prefix inputs](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive)

**Primes \(p>C^2\).** For \(h\ne0\), counting actual prime divisors of \(|h|\le X/2\) gives \(\sum_{p>C^2}x_p(h)<1/(99C)\). The product over these primes minus one is at most \(2/(99C)\). Multiplication by the earlier far-prime product costs at most \((51/50)R^2\), giving a joint cost below \(1/(40C_0)\). Equal numerical labels have probability at most \(3/(L_3L_5)\); the full far-prime product on those pairs is below \(2\log(2^K)<2K\). This accounts for repetitions of a label value as well as identical exponent pairs.

The product of all previously admitted active kernels is pointwise below \(9/4\). The retained kernel costs less than \(99\). Multiplying the new bounds by these two factors pays **every mixed layer with at least one prime above \(Z^2\)**. The resulting increment is less than \(1.07\times10^{-20}\). The endpoint proof uses the same periods \(qd\) and \(q[d,e]\) as before, so its linear and quadratic charges remain \(2^{-300}\|G\|_b\) and \(2^{-300}\|G\|_b^2\). Completing the square gives the physical ceiling on the actual \(X<n\le2X\) window. [Shaped lattice transfer](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached archive)

### Prime-power prefix audit

For a unit base modulo \(p^j\), let the prefix length be \(L_a\), the order be \(k\), and \(r_a=L_a\bmod k\). Directly counting the \(r_a\) exceptional slots in the cycle gives
\[
\|\mu_{a,p^j}-P_{a,p^j}\|_2^2
=\frac{r_a(1-r_a/k)}{L_a^2}\le\frac1{L_a}.
\]
Here the norm is the counting norm of the probability vector. This is uniform in \(j\) and \(k\), including \(k>L_a\). Young’s inequality for the two label distributions now gives \(\|\mu_{X,p^j}-P_{p^j}\|_2^2\le50/(9C)\) when both bases are units. Thus at every retained depth used for \(p\ge7\),
\[
\rho_X(p^j)\le\frac{101}{100}\rho(p^j)+\frac{101\cdot50}{9C}.
\]

At \(p=3\) or \(5\), the nonunit base eventually vanishes and the opposite base has period \(k\). Thus \(\rho(p^j)=1/k\). Fixing the other three exponents in the literal collision gives \(\rho_X(p^j)\le1/k+1/L_{\rm unit}\), which implies the same collision comparison. The unit-base **norm** argument itself does require care here: a prefix entirely before the transient ends can have squared distance \(1+1/L_a\) from the eventual point mass. The retained-depth budget paid \(2,3,5\) directly, so it requires no correction.

### Exact arithmetic replay



Within the fixed projection range, the remaining outer-prime question is now concentrated on \(4Z/3<p\le Z^2\) where **both** prior order criteria fail. The bound allows all primes above \(Z^2\), and leaves those lower-order middle primes unresolved. No onset change is certified.