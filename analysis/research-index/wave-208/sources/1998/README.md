# Strengthen H91 same-kernel spacing to a factor of four

**Same-kernel spacing improves from three to four.** On the original Pell sequence I verified that the squarefree kernels of \(W_n\) and \(W_{n+\ell}\) differ whenever \(2n<\ell\le3n\), including both new endpoints \(2\ell=5n\) and \(\ell=3n\). Combined with the factor-three proof, a repeated kernel requires \(\ell>3n\). On the frozen orbit this gives
\[
\boxed{t'>4t+3E/S.}
\]
The new interval contains a genuine change in the integer enclosure. When a particular quintic term has exponent \(-1\), the determinant residual lies in \((8,9)\) or \((-9,-8)\). The enclosure next to zero used at the previous stage would miss these cases.

### Proof

Let \(\gamma=39480499+2496966\sqrt{250}\), \(q=\gamma^2\), and write \(\gamma^j=X_j+Z_j\sqrt{250}\). In the original determinant set
\[
 A=X_n^2+44,\quad B=X_{n+\ell}^2+44,\quad U=A^2+1100,\quad V=B^2+1100,
\]
\[
 G=1100^2\cdot250 Z_{2\ell}^2-B^2U-A^2V+2AB\sqrt{UV}.
\]
Since \(U=625W_n\) and \(V=625W_{n+\ell}\), a shared kernel makes \(G\) an integer. This is the determinant used in the earlier spacing results. [Original determinant, #1895](https://github.com/Samsen879/a303656/pull/1895), [factor-five-halves extension, #1939](https://github.com/Samsen879/a303656/pull/1939)

Write \(u=q^{-n}\), \(h=q^{-\ell}\), \(\sigma=550^2\), and regard \(u,h\) as independent variables in the previous exact expression \(h^2G/\sigma=F(u,h)\):
\[
 F=1-r^2s^2+2h^2(s^2-1)+h^4(1-s^2/r^2),\qquad
 r=\frac{1+178uh+(uh)^2}{1+178u+u^2},
\]
where \(s=2/(\sqrt{1+a(u)}+\sqrt{1+a(uh)})\) and \(a(z)=17600z^2/(1+178z+z^2)^2\). Set \(f(u)=F(u,0)\) and \(g(u)=\partial_h F(u,0)\). Direct differentiation gives \(g(u)=-356u(1-f(u))\). The exact coefficients used here are
\[
\begin{aligned}
(f_1,\ldots,f_7)&=(356,-86250,16292340,-2327642275,182843997304,\\[-2pt]
&\hspace{116pt}23345453158636,-13893037770166600),\\
(g_1,\ldots,g_4)&=(-356,126736,-30705000,5800073040).
\end{aligned}
\]

On the complex bidisk \(|u|,|h|\le10^{-3}\), the estimates \(|r|<1.22\), \(|1/r|<1.18\), \(|a(u)|<.027\), and \(|a(uh)|<10^{-6}\) give \(|F|<4\). Also \(F(0,h)=0\) and \(F_u(0,h)=356(1-h)(1-h^4)\). Thus, after subtracting \(f+hg\), all terms are divisible by \(u^2h^2\) except \(-356uh^4+356uh^5\). Bounding the first group by the two geometric series from Cauchy's coefficient estimate yields, at these Pell inputs,
\[
 G/\sigma=h^{-2}f(u)+h^{-1}g(u)+\mathcal E,
 \qquad |\mathcal E|<6\cdot10^{12}u^2 .
\]
Here \(h\le u^2\) handles the two exceptional terms after division by \(h^2\). The separate univariate tails of \(f,g\) after degree \(k\) are each bounded by \(5\cdot10^{3(k+1)}u^{k+1}\), using \(|f|<4,\ |g|<2\) on \(|u|=10^{-3}\).

To form the integer \(I\), take the terms \(f_jq^{2\ell-jn}\) and \(g_jq^{\ell-jn}\) with nonnegative exponents, multiply by \(\sigma\), and replace each \(q^j\) with \(q^j+q^{-j}=2X_{2j}\) for \(j>0\). Keep terms at exponent zero unchanged. Subtracting \(I\) gives the following enclosures.

| Range | Leading terms of \((G-I)/\sigma\) | Absolute error bound |
|---|---|---|
| \(2n<\ell<5n/2\), \(a=5n-2\ell,\ b=\ell-2n\) | \(f_5q^{-a}-g_2q^{-b}\) | \((f_5q^{-a}+g_2q^{-b})/100\) |
| \(\ell=5n/2\) | \((g_3-g_2)q^{-n/2}\) | \(6\cdot10^{18}u\) |
| \(5n/2<\ell<3n\), \(d=3n-\ell,\ e=2\ell-5n\) | \(g_3q^{-d}-f_5q^{-e}\) | \((|g_3|q^{-d}+f_5q^{-e})/100\) |
| \(\ell=3n\) | \((f_7+g_4-f_5-g_2)u\) | \(6\cdot10^{24}u^2\) |

For example, in the first open range the pure Taylor tail is at most \(5\cdot10^{18}u q^{-a}\). The mixed tail, remaining trace conjugates, and bidisk error sum to less than \(7\cdot10^{12}q^{-b-1}\), since \(3n-\ell=a+b\). In the second open range the pure tail is at most \(5\cdot10^{18}q^{-2d}\), the mixed tail is at most \(5\cdot10^{12}q^{-n-d}\), and the remaining trace conjugates are below \(4\cdot10^9q^{-e-1}\). These give the displayed one-percent bounds. At the two exact endpoints the next exponents give the displayed powers of \(u\).

The first open range has positive residual for \(a\le b\), including the tie \(3\ell=7n\), and negative residual for \(a>b\). The second open range has negative residual throughout. The exact bound
\[
6234839205156001<q<6234839205156002
\]
gives \(8.8<\sigma f_5/q<8.9\). If \(a=1\) or \(e=1\), the error and the other leading term combined have magnitude below \(0.1\), proving the claimed enclosures away from zero. For \(a\ge2\) or \(e\ge2\), the residual has magnitude less than one. At \(\ell=5n/2\) it lies in \((-1,0)\). At \(\ell=3n\) the leading coefficient is \(-13893214814217600\) before scaling by \(\sigma\), which gives the same enclosure for \(n\ge2\). At \(n=1,\ell=3\), the integer \(UV\) is directly nonsquare. Thus \(G\) cannot be an integer anywhere in the new interval.


### Replay

Run `python3 -I -B replay.py protected.py`. Extends #1992 to 2n<ell<=3n, with determinant gaps in (8,9) and (-9,-8) if the quintic exponent is -1. Same squarefree kernel requires n'>4n and frozen t'>4t+3E/S. Root exact replay includes protected 9/47/e73; no tenth witness. Independent proof audit pending.
