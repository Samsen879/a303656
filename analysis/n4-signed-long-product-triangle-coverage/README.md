On the fixed native cell, the **whole signed CRT triangle has an explicit leading term**. The published reciprocal and Bettin–Chandee estimates cover **41.521396%** of its limiting signed mass. The omitted **58.478604%** is a positive, main-order CRT contribution. I also obtained a two-sided divisor-switch obstruction: replacing exact inert squarefree support by any fixed finite odd-prime screen makes the switched physical sum power-small on every fixed interior box. Thus such screens lose the leading term on boxes where the exact-support physical asymptotic is proved.

### The whole signed triangle

Use \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), with \(X/\log^C X\le Y\le X\). Both remainders are units modulo \(W\) and are \(1\bmod4\). Since \(t-s=2^3 3^{10}\), they are coprime at every physical point in the cell. In particular, divisors allocated to the two remainders are automatically coprime. Write \(f=\mu_-\) for Möbius on inert squarefree support, zero elsewhere.

For \(1\le u,v\le X,\ uv>X\), the signed CRT sum is
\[
 \frac YW
 \sum_{\substack{u,v\le X,\ uv>X\\(uv,W)=1,\ (u,v)=1}}
 \frac{f(u)f(v)}{uv}
 \sim \frac{Y}{W\log X}\,c_-^2 A_W^2 P_W ,
\]
with the same constants as in the rectangle calculation.

The new step is to collapse the complementary region \(uv\le X\) **before** estimating it. For each product \(r\), the coprime signed coefficient is \(f(r)2^{\omega(r)}\). Its prime mean is \(-1\), so every Selberg–Delange coefficient vanishes through the factors \(1/\Gamma(-1-j)\). Its harmonic prefix is \(O_A((\log X)^{-A})\) for every fixed \(A\). Indeed, the ordinary partial sums have arbitrary log-power savings, and the convergent harmonic sum has Abel limit zero by the Euler product. The unrestricted square \(u,v\le X\) gives the displayed main term by exact coprimality inversion and the signed harmonic prefix. This evaluates the full triangle without estimating the two corners by absolute values. [Granville–Koukoulopoulos, *Beyond the LSD method for the partial sums of multiplicative functions*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

In exponent coordinates \(\alpha=\log_Xu,\ \beta=\log_Xv\), the normalized signed CRT density is
\[
 \frac{d\alpha\,d\beta}{4(\alpha\beta)^{3/2}},
 \qquad 0<\alpha,\beta\le1,\quad \alpha+\beta>1.
\]
It integrates to one. For the polygon calculation, apply the signed harmonic expansion to the inner interval between its two exponent boundaries, then apply signed partial summation in the outer variable. Keeping two harmonic terms makes the remaining inner error summable even against the absolute outer coefficients. At the corner \(\alpha\le\epsilon\), the two inner boundaries differ by \(O(\alpha)\). Their leading harmonic difference is a smooth function vanishing at \(\alpha=0\), and outer signed partial summation bounds the corner by \(O(\sqrt\epsilon/\log X)\). The same argument handles the reflected corner. In the gcd inversion one can cut at \(k=(\log X)^6\). Below the cutoff the harmonic expansions with exclusions \(Wk\) follow by the supported-prime convolution. The normalized \(k^{-2}(A_{Wk}/A_W)^2\) weights are summable. Above the cutoff the trivial harmonic bound gives \(O((\log X)^{-4})\).

### Coverage and the remaining signed mass

By symmetry, take \(\alpha\le\beta\). The lower boundary is \(l=\max(\alpha,1-\alpha)\). The union of the two published bounds has upper boundary
\[
 t(\alpha)=
 \begin{cases}
  1-\alpha/2,&0<\alpha\le2/5,\\
  2-3\alpha,&2/5<\alpha\le24/49,\\
  (20-17\alpha)/22,&24/49<\alpha<20/39 .
 \end{cases}
\]
Integrating the density between \(l\) and \(t\), and reflecting, gives the following fractions of the whole signed CRT triangle.

| Analytic range | Signed CRT fraction |
|---|---:|
| Squarefree reciprocal completion | \(\sqrt2-1=41.421356\%\) |
| Union with published Bettin–Chandee | \(\sqrt2+\tfrac14-\tfrac{\sqrt{39}}5=41.521396\%\) |
| Outside that published union | \(\tfrac34-\sqrt2+\tfrac{\sqrt{39}}5=58.478604\%\) |
| Union also using the padded Pascadi estimate | \(\sqrt2-1+\tfrac{23}{12}-\tfrac{\sqrt{33}}3=41.602601\%\) |

The last line uses the preprint, via \(6\alpha+17\beta<12\). The other lines use the published bound and the squarefree completion proved in the preceding turns. [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*](https://arxiv.org/abs/1502.00769) · [Pascadi, *Sums of Kloosterman fractions and applications*, preprint](https://arxiv.org/abs/2611.34917)

**Compact interior polygons admit physical discrepancy estimates directly.** The gcd-averaged completion proof has the \(\ell^2\) form
\[
 |S_\ell|\ll X^{o(1)}(U+\sqrt V)\|\alpha_u\|_2\|\beta_v\|_2 .
\]
To see this, at fixed \(h\) use Cauchy–Schwarz on the sum over \(b=u/h\) with frequency weight \(\sqrt{(\ell,b)}\). Its squared weight sum is \(O((U/h)\tau(|\ell|))\). After completion the remaining sums of the squared coefficient norms over \(h\), with or without \(1/h\), are bounded by \(X^{o(1)}\|\alpha_u\|_2^2\) by the divisor bound.

In a dyadic box, decompose each variable cutoff in \(v\) into binary intervals. At a fixed depth the interval supports in \(v\) are disjoint, and each \(u\) selects at most one interval per prefix. Cauchy–Schwarz therefore sums the separated bounds at that depth with no power loss. This keeps the exact polygon and the moving endpoint phases, with only logarithmic overhead. Consequently every fixed compact polygon inside the strict published region has the corresponding physical signed asymptotic. Fixed compact exhaustions approach the published percentage above. The percentage does not assert uniform physical estimates right up to the boundary, and the omitted percentage describes the CRT ledger.

### What the support-preserving switch must estimate

Put \(r_1=(N-s)/u,\ r_2=(N-t)/v\) on each actual hit. The exact switched weight is
\[
 \chi_4(r_1)\chi_4(r_2)
 \left|f\!\left((N-s)/r_1\right)\right|
 \left|f\!\left((N-t)/r_2\right)\right|.
\]
Both support factors are still evaluated on the literal quotients. There is no extra shared gcd to model on this cell.

For comparison, replace the two support factors by any bounded functions of \(u,v\) respectively, periodic modulo a **fixed odd** \(Q\). This includes imposing any fixed collection of split-prime exclusions and prime-square tests on both divisors. On a dyadic \(U,V\) box the resulting physical signed sum is
\[
 O_Q\!\left(X^{o(1)}
        \left(\frac{X^2}{UV}+\min(U,V)\right)\right).
\]
For the proof, split by the residues of \(u,v,r_1,r_2\bmod Q\). At fixed \(r_1,r_2\), the compatible physical progression has period \(\operatorname{lcm}(W,Q)r_1r_2\). The exact window is the intersection of \((X,X+Y]\), \((s+r_1U,s+2r_1U]\), and \((t+r_2V,t+2r_2V]\). Its two endpoint errors cost \(O_Q(1)\) per pair, and there are \(O(X^2/(UV))\) pairs. In the main term, partial sums of \(\chi_4(r_2)\) on the selected odd-modulus progression with \((r_2,Wr_1)=1\) are \(O(\tau(Wr_1))\) by inclusion–exclusion. The clipped window length divided by \(r_2\) has variation \(O(V)\). Interchanging the two sides gives the minimum.

On every fixed interior box with \(\alpha+\beta>1\) and \(\alpha,\beta<1\), this finite-screen sum is power-small. On a covered box the true support carries a positive term of order \(Y/(W\log X)\). Hence every fixed odd-prime screen misses the entire leading term there, even though the switch transfers the signs exactly. Extending the physical estimate through the omitted region requires an estimate for the actual quotient support, or another source of cancellation. The full Boolean correlation remains open.

Run `python3 verify.py` for the breakpoints and the published-union fraction. The primitive used after integrating in β is `−2√((a+bα)/α)/a` for an affine boundary `a+bα` with `a>0`; for zero intercept it is `−1/(√b·α)`. The percentage is for normalized signed CRT mass and compact physical exhaustion in a fixed native cell, not a percentage of the conjecture. The analytic estimates used are in #2154, #2157 and #2160.
