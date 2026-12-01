# Correct the native packet resonance for actual low progressions

The simultaneous resonance survives the native low progressions. Expressed in the coordinates that actually enumerate those progressions, the line is **\(G=0,\ B=\Delta\)** for the base divisor term. The apparent restriction \(M\mid k_0\) from the unscaled frequency coordinates disappears. I verified a native packet hit with a nonzero completed coefficient on this line and \(k_0\not\equiv0\bmod M\).

The line can nevertheless be bounded below main order. With smooth cutoffs inside the original direction box, both original packet bands, and the same physical endpoint weight, I obtain the following bounds for the part of the exact coprimality expansion with progression multipliers at most \(X^{.01}\), uniformly over \(2\le f\le X^{.19}\):

| Completed terms | Absolute bound |
|---|---:|
| Simultaneous resonance | \(O_\epsilon(X^{.880+\epsilon})\) |
| Two one-resonance terms | \(O_\epsilon(X^{.860+\epsilon})\) |
| Term from both unit exclusions | \(O_\epsilon(X^{.840+\epsilon})\) |

These bounds concern signed sums of the completed terms. They give a power saving against \(Y/\log X\) in the original window range. The remaining coprimality terms prevent a bound for the full conductor interval.

### Progression-aware resonance

Write \(a=fg\), \(k=gk_0\), \(D=pq\) and \(A=aM\), with \((k_0,f)=1\). Keep \(p\in(X^{.27},X^{.28}]\), \(q\in(X^{.28},X^{.29}]\), and \((D,fMJ)=1\). The determinant phase in \(b\) has conductor \(f\). The mixed packet frequencies \(0<i<p,\ 0<j<q\) give
\[
\Delta=fM(iq+jp)-k_0 D,\qquad
\xi=\frac{k_0}{fM}-\frac{i}{p}-\frac{j}{q}
    =-\frac{\Delta}{fMD}.
\]

Keep \(g\) a unit modulo \(D\), \(b\) a unit modulo \(f\), and both shifted packet unit exclusions. The other coprimality restrictions expand exactly using \(e\mid(g,b)\), \((e,fD)=1\), and \(d\mid(g,J)\), with coefficient \(\mu(e)\mu(d)\). Put \(j_0=[e,d]\). Each compatible term and original low class can be written as
\[
g=g_*+Mj_0 x,\qquad b=b_*+Me y.
\]
The steps are coprime to \(fD\). Complete \(x\bmod D\) and \(y\bmod fD\), and write \(G,B\) for their respective additive frequencies with positive sign.

At each packet prime, changing variables to the shifted inverse denominator gives the exact multiplier \(\ell I_\ell-1\), where \(I_\ell\) is its resonance indicator. The two \(-1\) terms come from retaining \(g\ne0\bmod\ell\). In the rescaled coordinates the two resonance conditions together are
\[
\Delta\equiv B/e+\omega G/j_0\pmod D,
\qquad
D\mid(\Delta e j_0-Bj_0)^2+(Ge)^2.
\]
This follows by converting the two dual frequencies back to the \(g,b\) coordinates, which multiplies them by \(\overline{Mj_0},\overline{Me}\), respectively, before applying the local resonance condition. The progression translates contribute phases of modulus one.

In the small dual rectangle
\[
|\Delta|\ll T,\qquad |G|\ll Tj_0,\qquad |B|\ll Te,
\qquad T=X^\delta fD/\sqrt X,
\]
the sum of squares is less than \(D\) if \(Tej_0\ll\sqrt D\) with a power margin. Thus simultaneous resonance forces \(G=0,\ B=e\Delta\). For \(f\le X^{.19}\), \(e,j_0\le X^{.01}\), \(D\le X^{.57}\), this margin holds for sufficiently small fixed \(\delta>0\). There is no extra divisibility condition on \(k_0\).

### Bounds with the conductor dependence retained

Choose nonnegative smooth direction cutoffs supported inside the original comparable-axis box. Keep the previous convolution weight \(W_{a,b}\) supported inside the literal inverse image of the physical window under \(m(v)\). Its width is \(H\asymp aY/X\). On fixing \(f,k_0,i,j\), the transform argument \(\xi\) is independent of \(x,y\). On the retained physical strip \(|\xi|\ll(\log X)/\inf H\), derivatives of \(\widehat W_{a,b}(\xi)/A\) in the scaled direction coordinates are bounded by powers of \(\log X\). This follows by differentiating its translation and dilation formula. The endpoint center varies on scale \(\sqrt X\) and the width varies on scale \(H\). Repeated differences in \(x,y\) then give arbitrary power decay outside the displayed dual rectangle, with \(\delta\) fixed. Inside it the transform is bounded by \(X^\epsilon V\), where \(V\asymp X/(fej_0)\) is the product of the two progression lengths.

The three Kloosterman factors have unit inverse coefficients, so their combined bound is \(X^\epsilon\sqrt{fD}\). After the two completion normalizations and the packet factor \(1/D\), the bound per frequency, before the resonance multipliers, is \(X^\epsilon V/(\sqrt f D^{5/2})\). [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

There are \(O(X^\epsilon T\varphi(f)/f)\) retained triples \(k_0,i,j\), since \(k_0\) ranges over \(O_M(1)\) periods of \(f\) and \(iq+jp\) is injective for the given indices. Expand the packet multiplier as \(pqI_pI_q-pI_p-qI_q+1\). For each triple:

- The simultaneous term has at most one \((G,B)\) and multiplier \(D\).
- For a single line at \(\ell\), fixing \(G\) fixes \(B\bmod\ell\). The count times the multiplier is \(O(X^\epsilon(\ell Tj_0+T^2ej_0))\).
- The constant term has \(O(X^\epsilon T^2ej_0)\) pairs.

Consequently, for any conductor set \(\mathcal F\) in the stated region, the three bounds, including both one-line terms, are respectively
\[
\begin{aligned}
&X^{.785+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{f^{3/2}},\\
&X^{.575+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{\sqrt f}
 +X^{.355+\epsilon}E\sum_{f\in\mathcal F}\sqrt f\,\varphi(f),\\
&X^{.355+\epsilon}E\sum_{f\in\mathcal F}\sqrt f\,\varphi(f),
\end{aligned}
\]
where \(e,j_0\le E\). Here \(\tau(J)\) and \(\sum_{e\le E}1/e\) enter \(X^\epsilon\). The packet sums used are \(\sum D^{-1/2}\ll X^{.285}\), \(\sum(p+q)/\sqrt D\ll X^{.575}\), and \(\sum\sqrt D\ll X^{.855}\), over the original bands. Substitution of \(E=X^{.01}\) and \(\mathcal F=[2,X^{.19}]\) gives the table.

Bounded packet weights constant in the two direction coordinates preserve these estimates. The nonzero local control below also rules out an identity annihilating the line for all factorable packet weights, since such weights can select a single packet. It does not determine the sign of the full weighted average. The earlier sparse-conductor bound \(X^{171/200+\epsilon}\sum_{f\in\mathcal F}\varphi(f)/\sqrt f\) remains available with the full coprimality conditions. No Boolean pair or zero-rate improvement follows here.


### Replay

Run `python3 -I -B replay.py`. Progression scaling removes an apparent condition M|k0. Literal native control shows nonzero simultaneous resonance at Delta=B=1,G=0. Proposed signed power bounds only for small coprimality multipliers; independent analytic audit pending. Not a Boolean lower bound.
