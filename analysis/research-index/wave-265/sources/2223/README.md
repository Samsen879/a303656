# Exact rational-center primitive slices of the native dual sum

A single additive large-sieve average over the perturbed rational centers gives a **new primitive slice** with power-saving error. It applies to the two actual centered weights in \((.550,.551]\times(.552,.553]\), for the original \(W,a,s,t\) and \(X/(\log X)^C\le Y\le X\). The estimate also holds for bounded weights without centering.

After the earlier cuts, write the additive dual frequency \(j/u=b/q\) in lowest terms, with \(q>X^{.481}\). The new slice consists of fractions admitting a reduced center \(a_0/r\), \(1\le a_0<r\), for which
\[
m=rb-a_0q\ne0,\qquad
r|m|\le
\begin{cases}
X^{.444},&X^{.481}<q\le X^{.500},\\
X^{.340},&q>X^{.500}.
\end{cases}
\]
Its contribution is \(O_W(X^{.9995})\) to the signed endpoint approximants. The same bound holds separately for the nonzero-frequency terms of each nonnegative remainder majorant, where the divisor weights are absolute values.

### Off-diagonal estimate

Use the literal endpoint phase
\[
x_T=\frac{T-t}{Wuv}+\frac{(t-s)\overline v}{Wu}
    -\frac{j_0\overline v}{W},\qquad T=X,\ X+Y.
\]
After splitting ordered \(W\)-classes, the inverse multiplier at endpoint frequency \(k\ne0\) is \(A=k(t-s)\bar W\bmod u\). The reduced-denominator identity groups the exact terms into coefficients \(C_{q,b}\) multiplying the unchanged Fourier samples \(\widehat B(b/q)\). In that identity \(u=d_0d_1q\), \(d_0\) is coprime to \(q\), and all primes of \(d_1\) divide \(q\). The summand vanishes unless \(d_1\mid k\). Otherwise it uses the exact factor
\[
\frac{c_{d_0}(k)}{d_0q}
S\big((k/d_1)(t-s)\bar W\bar d_0,-b;q\big).
\]
The unit second argument, the dyadic Ramanujan sum over \(d_0\), and the divisor sum over \(d_1\mid k\) give \(|C_{q,b}|\ll X^{o(1)}q^{-1/2}\). Any earlier mask on \((u,j,k)\) can be imposed before grouping. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

Fix a dyadic block \(q\asymp Q,\ r\asymp R,\ |m|\asymp D\) and one \(m\ne0\). The sampling points and the modulus condition are
\[
\theta=\frac{a_0}{r}+\frac{m}{rq},\qquad
q\equiv-m\overline{a_0}\pmod r .
\]
Within a center the progression step \(r\) gives spacing \(\gg |m|/Q^2\). Between distinct centers the spacing starts at \(1/(rr')\) and the two shifts together are at most \(|m|(r+r')/(rr'Q)\). Since \(RD\ll Q\) in both bands, **all** sampling points at fixed \(m\) form one separated set at spacing \(\gg |m|/Q^2\). The squared coefficient mass is \(X^{o(1)}O(R)\), since each of the \(O(R^2)\) centers has \(O(Q/R+1)\) admissible moduli. Cauchy–Schwarz and a single large-sieve application, followed by the \(m\)-sum, give
\[
X^{o(1)}\bigl(\sqrt R\,VD+Q\sqrt{VRD}\bigr).
\]
This is the saving from averaging across centers before bounding their contributions. A fixed witness assignment prevents duplication between dyadic pieces. [Montgomery–Vaughan, *The large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

With \(H=\lceil(UV/X)X^{.001}\rceil\), separating the exact smooth endpoint costs \(X^{.0005}\). The larger exponent in each band is at most \(.999\) before logarithmic factors. Vaaler’s approximation and its separate positive majorants retain the original half-open ends. [Vaaler, periodic approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

### Strict newness and replay

On a prime outer row \(u\), the choices \(j=\bar r\bmod u\), \(2\le r\le X^{.340}\), give distinct primitive modes with \(m=1\). The old central cut removes at most \(X^{.130+o(1)}\) of them by counting divisor pairs in \(rj=a_0u+1\) or \(r(u-j)=bu-1\). The old projection-grid cut removes \(O(X^{.300})\) since \(Mj\bmod u\) is a permutation. Thus \(\asymp X^{.340}\) modes on such a row are genuinely new.


Run `python3 -I verify.py` for the original native fixture. This is a finite control; the saved analytic proof is the argument above. The signed and positive remainder estimates both only apply to their explicitly restricted nonzero frequencies. The complementary full centered covariance remains open.
