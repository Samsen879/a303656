**The small-joint-order branch costs at most 39,745,037 limiting primitive ticks.** This is **13,786,074 ticks below** the 53,531,111-tick allowance. With the inherited payments and the independently audited 72,311,185-tick large-order cap, the \(s=67\) ledger passes. The new estimate covers every mixed cofactor and omitted power in the remaining branch. The whole-window conclusion still depends on the frozen transfer inputs and independent review of the new small-order mathematics and complete inherited physical-window transfer.

The saving comes from controlling the distribution of \(3^h-1\) and \(5^k-1\) across cosets of the **same** joint subgroup. Three simultaneous packing bounds then control the two individual orders and the joint order.

### 1. A coset second-moment bound

Let \(G\subset\mathbb F_p^\times\) have size \(N<p/2^{17}\), and let \(H\subseteq G\) have size \(a\ge52200^2\). For a coset \(\gamma\) of \(G\), let \(n_\gamma\) count \(x\in H\) such that \(x-1\in\gamma\). Then
\[
\boxed{\displaystyle
\sum_\gamma \frac{n_\gamma^2}{a^2}
\le 8\frac{\sqrt N}{a}+13\frac Np .}
\tag{1}
\]

Here is an explicit Stepanov argument. In the case \(a^2/N\ge27\), choose \(J\) cosets with
\[
1\le J\le a^2/N,\qquad 40J(aN)^2\le p^3.
\]
Set
\[
V=(5J(aN)^2)^{1/3},\quad
A=\lceil V/a\rceil,\quad B=\lceil V/N\rceil,\quad
D=\lfloor N/A\rfloor,\quad m=2D .
\]
Use the monomials \(x^{ia+r}(x-1)^{jN}\), with \(i<A,\ j<B,\ r<D\). They are linearly independent. In a putative dependence, take the least nonzero \(j\) and divide out its power of \(x-1\). The resulting first coefficient polynomial would be divisible by \((x-1)^N\). It has at most \(AD\le N\) distinct monomials, all with exponents below \(p\). Its multiplicity at \(1\) is therefore at most \(AD-1\), by the Vandermonde determinant on the exponents. Here \(D\le a\) and \((A-1)a+D-1<V+a<p\).

At a point in one of the chosen cosets, \(x^a=1\) and \((x-1)^N\) is that coset’s constant. Multiplying the derivative of order \(k\) by \(x^k(x-1)^k\) leaves a polynomial of degree at most \(D-1+k\) after substituting these constants. Imposing the first \(m\) derivatives to vanish costs fewer than \(4JD^2\) equations. There are \(DAB>4JD^2\) variables, since \(AB\ge V^2/(aN)\) and \(D\le aN/V\). The resulting nonzero polynomial has degree below \(2V+D\). Also \(a/V<1/2000\) and \(aN/V>800\), so \(D\ge0.99\,aN/V\). The total count in the \(J\) cosets is at most
\[
\frac{2V+D}{2D}<3(aNJ^2)^{1/3}.
\tag{2}
\]
The construction uses the shifted-subgroup auxiliary-polynomial method, with a lacunary independence check and one system of derivative equations for all chosen cosets. [Shkredov–Solodkova–Vyugin, shifted-subgroup method](https://arxiv.org/pdf/1302.3839)

To obtain (1), order the counts decreasingly. Put \(c=3(aN)^{1/3}\) and \(J_*=(a/c)^{3/2}\). Through the range of (2), the prefix sums are bounded by \(\min(a,cJ^{2/3})\). Its successive increments majorize the counts up to that range. The squared sum of those increments is at most
\[
c^2\left(\frac43J_*^{1/3}+\frac19\right)<8a\sqrt N.
\]
Indeed, after the first increment use \(c(j^{2/3}-(j-1)^{2/3})\le(2c/3)(j-1)^{-1/3}\) and sum by integration. If the derivative range stops before \(\lceil J_*\rceil\), it stops at \(J_0=\lfloor p^3/(40(aN)^2)\rfloor\). For \(p^3/(40(aN)^2)\ge2\), the remaining squared counts are at most
\[
a c J_0^{-1/3}\le 3\sqrt[3]{80}\,a^2 N/p<13a^2N/p.
\]
For \(p^3/(40(aN)^2)<2\), character orthogonality on \(\mathbb F_p^\times/G\) gives \(\sum n_\gamma^2/a^2\le N/(p-1)+p/a^2<2N/p\). The nonprincipal character sums here are at most \(\sqrt p\), by expanding the subgroup indicator and using Jacobi sums. Finally \(a^2/N<27\) follows from the trivial bound \(1\). This proves (1) over the full stated range.

### 2. The native active-hit bound and joint packing

Write \(a_3=\operatorname{ord}_p3,\ a_5=\operatorname{ord}_p5\), and \(N=\operatorname{lcm}(a_3,a_5)\). The unretained prime has \(a_3>H_3=57500^2\) and \(a_5>H_5=52200^2\). For an active shift, a hit requires \(3^h-1\) and \(-(5^k-1)\) to occupy the same \(G\)-coset. Given this compatibility, the initial ratio \(3^c5^{-e}\) hits one value out of \(N\). Cauchy–Schwarz on the two coset distributions and (1) give
\[
q_p:=\Pr[p\text{ active and hit}]
\le \frac8{\sqrt{a_3a_5N}}
+\frac{22}{\sqrt{H_5}\,H_3^{1/4}\sqrt p}
+\frac{13}{p}.
\tag{3}
\]
The minus sign permutes the cosets. The ratio law and both shift laws are marginals of the same native exponent torus.

For the joint order, the explicit log-prime packing bound is
\[
\sum_{\substack{p>Z\\N_p\le n}}\log p\le \frac{21}{10}n^{3/2},
\qquad n\ge H_3 .
\tag{4}
\]
To see this, the relation lattice \(3^i5^j=1\bmod p\) has index \(N_p\). On \(\mathbb R^2\), use the norm
\[
\mathcal H(i,j)=\max(i_+\log3+j_+\log5,\ i_-\log3+j_-\log5).
\]
Its ball of radius \(R\) has area \(3R^2/(\log3\log5)\). At \(R=\sqrt{(59/25)n}\) this area exceeds \(4n\), so there is a nonzero lattice relation in the ball. Each relation contributes an integer numerator of logarithm at most \(\mathcal H(i,j)\), with opposite vectors giving the same prime support. Covering the vectors by centered unit squares bounds half their total height by
\[
\frac{(R+d_0)^3+(3d_0/2)(R+d_0)^2}{\log3\log5},
\qquad d_0=(\log3+\log5)/2.
\]
Use \(R+d_0<(1541/1000)\sqrt n\), \(d_0<3/2\), and \(\log3\log5>7/4\) to get (4).

For \(d=p^\nu r\), the relevant active-hit probability is at most \(\min(q_p,1/\operatorname{ord}_r3)\). Sum over the whole cofactor, then over \(\nu\ge1\). This gives \(I_P(1/q_p)/(p-1)\), where \(P\) includes the frozen low primes, \(5\), and \(17\). The map \(q\mapsto I_P(1/q)\) is subadditive, so the three terms of (3) can be paid separately. The inherited \(A(d)\le\beta d\rho(d)\) applies to the whole primitive coefficient. The new payment bounds the disjoint remaining part of that positive majorant, with no claim about the sign of individual primitive shift terms. [Frozen primitive decomposition](https://github.com/Samsen879/a303656/pull/2267)

For the first term of (3), use the three log-prime bounds simultaneously. The individual bounds are \((167/500)a_3^2\) and \((49/100)a_5^2\). For log-prime mass parameter \(t\), the lower quantiles are therefore
\[
x_3(t)=\max(H_3,\sqrt{500t/167}),\quad
x_5(t)=\max(H_5,\sqrt{100t/49}),\quad
n(t)=\max(H_3,(10t/21)^{2/3}).
\]
The prime coordinate has lower quantile \(y(t)=\max(Z,[t+(1-\epsilon)Z]/(1+\epsilon))\), with \(\epsilon=9/100000\). For every lower box, its log-prime mass is at most the minimum of the four cumulative bounds. Applying layer cake to this minimum gives a **single** \(t\)-integral along the displayed quantiles. In detail, for \(q=8/\sqrt{x_3x_5n}\), the cofactor envelope is \(Cq(\alpha\log(1/q)+b)\). Its signed mixed derivative in the three order arguments is positive because \(\alpha\log(1/q)+b>3\alpha\). The fourth factor \(1/[(y-1)\log y]\) is decreasing. Repeated integration of these derivatives proves the lower-box comparison. [Individual order packing](https://github.com/Samsen879/a303656/pull/2219) · [Cofactor envelope](https://github.com/Samsen879/a303656/pull/2284) · [BMOR prime estimate](https://arxiv.org/pdf/1802.00085)

### 3. Exact charge and whole-window check

The outward replay gives the following upper payments before the final ceiling.

| Part | Limiting ticks, rounded here for display |
|---|---:|
| Joint packing integral through \(2^{10}Z\) | 25,630,939.27 |
| Integral tail | 81,039.76 |
| Mixed term in (3) | 14,023,798.53 |
| \(13/p\) term | 9,258.65 |
| **Ceiling of the exact rational sum** | **39,745,037** |

The resulting complete primitive charge is **140,086,283**. After the existing proper-mode multiplier, retained modes, and separate 17 tower, the limiting charge is **156,016,225**. Charging the literal-prefix allowance once yields
\[
\left\lceil(\sqrt{156016225}+\sqrt{59765})^2\right\rceil
=162183137<176391202 .
\]
The cutoffs, adaptive weight, both endpoints of \(X<n\le2X\), and denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) stay in the inherited transfer. No remote writes were made. [Frozen ledger and physical transfer](https://github.com/Samsen879/a303656/pull/2291)


### Independent arithmetic replay and status

`python3 -B verify.py` reconstructs the exact small-order payment 39,745,037 and total physical charge 162,183,137, with all arithmetic outward. Wave 275 independently verified the earlier #2321 payment. This draft is a candidate closure of the s=67 effective onset ledger; it is not yet the independently audited window theorem, and says nothing about the full conjecture. No additional signed variant is charged.
