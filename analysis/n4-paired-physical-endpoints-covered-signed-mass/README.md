The full-support switch raises the covered share of the native signed CRT leading mass from **41.521396% to 76.876735%**. Keeping the two physical endpoints together in the Fourier estimate raises the published-input share to **76.910454%** and proves a new near-balanced box. Using Pascadi’s preprint in the same argument raises the share to **77.098040%**.

These are limiting shares reached by fixed compact exhaustion. The remaining percentages describe signed CRT mass. They do not measure a physical discrepancy or a Boolean exception rate.

### Exact mass accounting

Use the original cell \(W=695533608,\ a=644012603\), labels \(s=3^{10}+5^8,\ t=3^{12}+5^8\), and any fixed \(C>0\) with \(X/(\log X)^C\le Y\le X\). The term here is the signed \(d=e=1\) contribution on \(X<N\le X+Y,\ N\equiv a\bmod W\), with \(f=\mu_-\) on exact inert squarefree support. Both remainders are units modulo \(W\) and their difference is \(8\cdot3^{10}\), so every physical pair of divisors satisfies \((uv,W)=1\) and \((u,v)=1\). The normalized CRT density on \(0<\alpha,\beta<1,\ \alpha+\beta>1\) is \(d\alpha\,d\beta/[4(\alpha\beta)^{3/2}]\). [Native CRT density and prior regions](https://github.com/Samsen879/a303656/pull/2164/files) · [Full-support switch](https://github.com/Samsen879/a303656/pull/2190/files)

| Region | Exact fraction of the full leading mass | Percentage |
|---|---:|---:|
| Earlier published-input union | \(\sqrt2+\tfrac14-\tfrac{\sqrt{39}}5\) | 41.521396% |
| Switch alone, including its reflection | \(1/\sqrt2\) | 70.710678% |
| Earlier published-input union and switch | \(\tfrac{5\sqrt2}{4}+\tfrac14-\tfrac{\sqrt{39}}5\) | 76.876735% |
| Also using the earlier padded preprint region | \(\tfrac{5\sqrt2}{4}+\tfrac{11}{12}-\tfrac{\sqrt{33}}3\) | 76.957940% |
| Switch and strengthened published-input union | \(\tfrac{5\sqrt2}{4}+\tfrac5{17}-\tfrac{\sqrt{483}}{17}\) | **76.910454%** |
| Switch and strengthened union including the preprint | \(\tfrac{5\sqrt2}{4}+\tfrac{29}{23}-\tfrac{3\sqrt{10}}4+\tfrac{7\sqrt{182}}{828}\) | **77.098040%** |

The switch adds exactly \(\sqrt2/4\) of the whole mass after overlap with the earlier published union. For the literal one-sided region \(\beta>2\alpha\), the raw share is \(\sqrt2/4\) and the increment after overlap is \(\sqrt2/8\). Reflection is valid by interchanging the physical labels and reversing the determinant.

### New exact-support estimate near the diagonal

For a fixed compact exponent box in the long-product triangle, sort the exponents so \(\alpha\le\beta\). The new published-input sufficient conditions are
\[
\alpha+2\beta<2,\qquad 14\alpha+19\beta<17.
\]
They give the physical asymptotic with a power-saving discrepancy on, for example, \((.512,.513]\times(.515,.516]\). This box is outside both earlier published-input polygons and the switch. The preprint gives the additional sufficient conditions
\[
2\alpha+13\beta<8,\quad
64\alpha+325\beta<207,\quad
271\alpha+896\beta<621,\quad
\alpha+\beta<\tfrac32.
\]
In particular, \((.529,.530]\times(.531,.532]\) is covered with exact support. Both results compare the physical count to the literal CRT term
\[
\frac{Y}{W}
\sum_{\substack{u,v\ \text{in the box}\\(uv,W)=1,\ (u,v)=1}}\frac{f(u)f(v)}{uv}.
\]
[Bettin–Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769) · [Pascadi, Corollary 4.10, preprint](https://arxiv.org/pdf/2611.34917)

**Proof of the gain.** On a dyadic block \(u\asymp U,\ v\asymp V\), split into fixed \(u,v\bmod W\) classes and put \(j_0=(a-s)u^{-1}\bmod W\). The physical count is \(\lfloor x_{X+Y}\rfloor-\lfloor x_X\rfloor\), where, up to a common integer,
\[
x_T=\frac{T-t}{Wuv}+\frac{(t-s)\overline v}{Wu}
       -\frac{j_0\overline v}{W}.
\]
Indeed \((N-s)/u=j_0+Wk\) puts \(k\) in a single residue modulo \(v\), and reciprocity yields the displayed phase. The last term is constant on each pair of classes. In particular \(x_{X+Y}-x_X=Y/(Wuv)\), including at the half-open endpoints. [Native reciprocal floor identity](https://github.com/Samsen879/a303656/pull/2157/files)

Let \(L=UV/X\) and \(H=\lceil L X^\eta\rceil\) for small fixed \(\eta>0\). Apply the **same** Vaaler polynomial to the sawtooth at both endpoints. Its coefficient at \(h\ne0\) is \(O(1/|h|)\). At frequencies \(|h|\asymp A\le L\), use the exact identity
\[
\frac{e(hx_{X+Y})-e(hx_X)}h
=\frac{2\pi i}{Wuv}\int_X^{X+Y} e(hx_T)\,dT .
\]
The factors \(U/u,\ V/v\) are bounded separated weights. Thus the frequency coefficient norm, after the normalized \(T\)-integration, is \(O(\sqrt A\,\min(A^{-1},L^{-1}))\). For \(A>L\), estimate the two endpoints individually. The nonnegative Fejér majorants for the polynomial error use \(|f(u)f(v)|\), frequency coefficients \(O(1/H)\), and zero-frequency cost \(O(UV/H)\). The majorants apply at integers as well by continuity and one-sided limits. [Vaaler, periodic approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

For completeness, the smooth phase separates jointly in the three variables. On a dyadic frequency block it is a function of \(\log(|h|/A)-\log(u/U)-\log(v/V)\). After inserting a fixed smooth cutoff on this bounded log interval, its Fourier transform has \(L^1\)-norm \(O((1+AX/(UV))^{1/2})\). This follows from Plancherel, using the function and its first derivative on the two sides of a frequency cutoff at \(1+AX/(UV)\). Fourier inversion leaves three separate unit-modulus twists and costs \(O(X^{\eta/2})\).

Bettin–Chandee with modulus index \(Wu\), numerator index \(v\), and fixed multiplier \(t-s\) now gives, up to \(X^{O(\eta)+o(1)}\), the two block bounds
\[
(UV)^{17/20}V^{1/4}L^{-3/20},
\qquad U^{7/8}V.
\]
Here the first uses \(A^{-3/20}\min(1,A/L)\), maximized at \(A=L\). Their exponents are \((14\alpha+19\beta+3)/20\) and \(7\alpha/8+\beta\). In the sorted triangle \(\beta>1/2\), and \(14\alpha+19\beta<17\) implies \(7\alpha/8+\beta<(17-3\beta)/16<31/32\). The same published region therefore survives the corrected second term. For Pascadi’s Corollary 4.10, put the frequency sequence on multiples of the fixed integer \(t-s\), keep the numerator multiplier at one, and pad the two divisor indices to \(O_W(V)\). The four factors in the corollary, with the paired endpoint coefficient norm, give
\[
(UV)^{1/2}V
\left(V^{-1/12}L^{-1/3}
+V^{-25/286}L^{-79/286}
+V^{-3/28}L^{-79/700}
+V^{-1}L^{1/2}\right)
\]
up to the same small power loss. Each exponent is strictly below one in the corresponding box. Choose \(\eta\) inside its fixed margins and sum the dyadic blocks. In both arguments the zero-frequency term is the original CRT term and the squarefree support remains in the divisor weights throughout.

### Integral replay

In the sorted half, doubling for reflection and integrating vertically gives the integrand
\[
\alpha^{-3/2}\bigl(l(\alpha)^{-1/2}-t(\alpha)^{-1/2}\bigr)
\]
for a band from \(l\) to \(t\). With the switch included, every union in the table fills the vertical slice for \(\alpha<2/5\). For \(2/5<\alpha<1/2\) the switch contributes the **disjoint** upper band \((2\alpha,1)\). The lower band starts at \(\max(\alpha,1-\alpha)\). Its upper boundaries, in order, are below. Each list ends where its last line reaches the diagonal.

| Union | Lower-band upper boundaries for \(\alpha>2/5\) |
|---|---|
| Earlier published | \(2-3\alpha\) to \(24/49\), then \((20-17\alpha)/22\) to \(20/39\) |
| Earlier padded preprint | \(2-3\alpha\) to \(22/45\), then \((12-6\alpha)/17\) to \(12/23\) |
| Strengthened published | \(2-3\alpha\) to \(21/43\), then \((17-14\alpha)/19\) to \(17/33\) |
| Strengthened preprint | \(2-3\alpha\) to \(18/37\), then \((8-2\alpha)/13\) to \(1/2\), then \((207-64\alpha)/325\) to \(207/389\) |

The boundaries follow by comparing affine functions. In the last row, the \(271\alpha+896\beta<621\) constraint meets the active cap at its final endpoint and lies above the active cap on the displayed open bands. The \(\alpha+\beta<3/2\) constraint is slack there. This standalone replay uses the closed antiderivative, with exact rational breakpoints and no numerical quadrature.



### Remaining near-balanced estimate

The fixed box \((.550,.551]\times(.552,.553]\) still lies outside every union above and carries positive leading CRT mass. Even at its lower corner, the second paired preprint bound has exponent \(293.6/286>1\). A sufficient missing input there is a uniform \(O(X^{1-\delta})\) bound, for some \(\delta>0\), on the signed trilinear blocks with the literal phase \(e(hx_T(u,v))\) and frequency size \(|h|\asymp A\le H\), after weighting by \(\min(A^{-1},L^{-1})\). It must cover the exact \(f\)-weighted endpoint difference and the \(|f|\)-weighted approximation errors. The exponent calculation identifies a gap in the available estimate. It gives no lower bound on the actual error in that box.

Run `python3 verify.py` for the exact affine-band integration check. The 76.910454% uses only the published inputs plus #2190; 77.098040% is explicitly preprint-dependent. These are normalized signed CRT masses approached by fixed compact physical exhaustions on one native cell, not progress percentages for pointwise Sun or full Boolean correlation.
