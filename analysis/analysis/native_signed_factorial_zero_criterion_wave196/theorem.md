The growing-order upper bound does not, by itself, control the true Boolean zero event. I obtained an exact signed factorial-moment criterion for that event and a finite obstruction to using moment data alone. The obstruction matches **every joint hit probability through order \(\lfloor(\log X)^{1/6}\rfloor\)**, respects the native count scale and support cap, and still has different zero probabilities. It is an information obstruction, with separate exact controls on the native arithmetic.

## A signed criterion on the physical window

Let \(W(n)=\sum_s b_2(n-s)\) for the native labels on either \(71\) or \(179\bmod216\), with the original open-left, closed-right short window. Partition the actual targets into cells \(C\). In a cell choose a positive reference \(\lambda_C\), set \(p_C=t/\lambda_C\le1\), and define
\[
 m_j(C)=\mathbb E_C(W)_j,\qquad
 D_K(C;t)=\sum_{j=1}^{K}\frac{(-p_C)^j}{j!}
                     \bigl(m_j(C)-\lambda_C^j\bigr).
\]
For every even \(K\),
\[
 \boxed{\quad
 \Pr_C(W=0)\le e^{-t}+\frac{t^{K+1}}{(K+1)!}+D_K(C;t).
 \quad} \tag{1}
\]
Indeed, \(1_{\{W=0\}}\le(1-p_C)^W\). The even Taylor polynomial of \((1-p)^w\) at \(p=0\) bounds it above for every integer \(w\ge0\) and \(0\le p\le1\). Averaging its coefficients gives the actual factorial moments. Subtracting the Taylor polynomial of \(e^{-t}\) gives (1). Taking \(\lambda_C=\mathbb E_C W\) removes the first-order error. With a computable reference profile, that error can instead be retained explicitly.

One may average the **signed** \(D_K\) across the cells before bounding it. Thus a sufficient arithmetic input is a one-sided \(o(1)\) bound on this average with \(t\to\infty\), \(K\) even and \(K\ge4et\), and \(o(1)\) physical mass in cells with \(\lambda_C<t\). The criterion also bounds \(\Pr_C(W\le a\lambda_C)\) by multiplying the right side of (1) by \((1-p_C)^{-a\lambda_C}\). For \(p_C\le1/2\) this factor is at most \(\exp(a(t+t^2/\lambda_C))\).

This identifies the missing direction of the arithmetic estimates. An upper certificate uses upper bounds for even orders and **lower bounds for odd orders**, or a direct bound for their signed combination. The uniform Selberg estimate supplies absolute upper bounds. Even on the natural cell scale, inserting those bounds term by term gives a majorant of order \((Ct\,j^{3/2})^j\) after division by \(j!\). It supplies no useful remainder when \(t\) grows.

## Finite obstruction at the native scales

Write \(L=\log X\), and take \(N\asymp L^2\). For all sufficiently large \(L\), there are two laws of \(N\) Boolean hit variables with all of the following properties.

- The laws agree on every joint hit probability involving at most \(J=\lfloor L^{1/6}\rfloor\) distinct labels.
- Their total counts have mean \(\asymp L^{3/2}\), obey \(\|W\|_j\ll j^{5/2}L^{3/2}\) for every \(j\ge1\), and are supported on \(\{0,\ldots,N\}\).
- One law has a zero atom bounded below by an absolute positive constant. The other has \(W\ge\lfloor L^{3/2}\rfloor\) everywhere.

Here is a construction. Let \(\rho\) be the law of a sum of independent uniforms on \([-a_m,a_m]\), with \(a_m=m^{-5/4}/16\). The series converges absolutely and \(\sum a_m<1/2\). On the circle, \(\phi=1_{[-1,1]}*\rho\) equals one near zero and has support strictly inside \((-\pi,\pi)\). Its real, even Fourier coefficients are
\[
 g_0=1/\pi,\qquad
 g_n=\frac{\sin n}{\pi n}\prod_{m\ge1}\frac{\sin(na_m)}{na_m}\quad(n\ne0).
\]
There are \(\gg |n|^{4/5}\) indices with \(|n|a_m\ge2\). Each contributes a factor of absolute value at most \(1/2\), so \(|g_n|\ll e^{-c|n|^{4/5}}\). The Fourier series can therefore be differentiated to every order. Since \(\phi\) is constant near zero, the signed measure
\[
 \sigma=\delta_0-\sum_{n\in\mathbb Z} g_n\,\delta_{n^2}
\]
has every moment zero, including total mass. Its atom at zero is \(1-1/\pi>0\).

For the finite version, cut the measure at \(n^2\le M^2\), where \(M=\lfloor c_0L^{1/4}\rfloor\) and \(c_0>0\) is small enough that \(M^2\lfloor L^{3/2}\rfloor\le N\). Replace the deleted tail by its signed Lagrange interpolation weights on the \(J+1\) positive nodes \(1^2,\ldots,(J+1)^2\). This preserves exactly the moments of orders \(0,\ldots,J\). Each interpolation polynomial at \(n^2>M^2\) has magnitude at most \((2n^2)^J\), since its node differences are nonzero integers. The total variation of the correction is \(O(e^{-c'M^{4/5}})\) because \(J\log M=o(M^{4/5})\).

Normalize the positive and negative parts of the resulting finite signed measure by their common mass, then multiply the support by \(\lfloor L^{3/2}\rfloor\). The atom at zero survives in the positive part only. The common mass stays bounded above and below, and the means are bounded below on the unscaled lattice because the negative part is supported on positive squares. The bound \(\sum_{n\ge1}n^{2j}e^{-c n^{4/5}}\ll(Cj^{5/2})^j\) gives the stated moment growth, including for the correction since it is supported below \(M^2\). To realize either count as Boolean hit variables, condition on the count and choose a uniform subset of that size among the \(N\) labels. The probability that a specified \(k\)-set hits is \(\mathbb E(W)_k/(N)_k\), proving exact agreement through \(J\).

These laws do not claim arithmetic realizability. They show that an argument using those moments and their growth bounds alone cannot force the zero probability to vanish. Even an order-of-magnitude lower bound for every pair is compatible with the obstruction, since the common pair probability here is \(\asymp L^{-1}\). The needed additional information is a quantitative arithmetic constraint, such as the signed bound in (1).

## Author’s recheck of the uniform Selberg proof

I rechecked the three places where growing the moment order could invalidate the argument.

- **Collision expansion.** The lower retained band \(e^{Dj^2}<p\le L^{1/(D_1j^2)}\) can be active only when \(j^2\ll\sqrt{\log L}\). In that range the shared-index endpoint contribution, \(L^{-1}\exp(O(j^2\log(2\log L)))\), is uniformly \(o(1)\). The order-shell estimate is uniform because its lower prime cutoff has logarithm \(Dj^2\), offsetting the \(O(j^2)\) coefficient introduced by Hölder.
- **Selberg support and floors.** On the actual progression \(216v^2\), the forbidden-root error for a pair of supported sieve divisors \(e,f\le R\) is at most \(k^{\omega([e,f])}\le[e,f]\), since every retained prime exceeds \(2j+3\). The error is at most \(R^4\) for each square-divisor assignment. With \(R=X^{1/100}\), assignments contribute at most \(X^{1/100}\) per tuple. The total remains a power saving after the \(O(L^2)^j\) tuple budget and normalization by the short-window size. [Selberg upper sieve, Theorem 30 and the square-weight bound](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)
- **Square-divisor cutoff.** The absolute exceptional-target bound remains \(O(e^{-cL/j})\) after charging the maximum count to the \(j\)-th power. The marked \(H^{-1/2}\) factor pays the **main term** for the part of the square root supported on primes above \(e^{Dj^2}\). The endpoint and exceptional-target errors must be added separately. It gives no such uniform marked estimate for the full inert square root at arbitrary \(H\).

I found no change needed to the stated growing-order upper-tail bound. It supplies neither the odd-order lower estimates in (1) nor a new bound for the actual zero event.

## Exact replay

The native control uses \(s=3^8+5^8\) and \(s'=3^{16}+5^8\) and counts true norms on \((61900000,62000000]\). It checks the signed second-order adjustment with \(p=1/2\) and exact endpoint averaging. The last block is a small rational interpolation control for equal moments with unequal zero mass.

Run `python3 -I -B check.py` for exact finite arithmetic and interpolation controls. The information obstruction is not an arithmetic counterexample. Independent audit pending.
