# Stronger unbounded parameter range for the actual two-sign family

The original condition \(M^8\le2^n\) remains a valid sufficient condition.
The same proof gives the following strictly larger range.

For every even \(n\ge152\), every nonzero integer pair \((a,b)\), and
\(M=\max(|a|,|b|)\), assume

\[
\boxed{M^4\le2^{n-21}.}
\tag{1}
\]

Set \(r=a^2+10b^2\), \(w=100ab\). Then

\[
R_+=rX_n+wZ_n+2-a^2
\]

is an actual positive integer with \(R_+\equiv2\pmod {10}\) and
\(9R_+^2\le50W(Z_n)-16\), but no rational \(J\) satisfies its positive
signed-square equation. If also \(12\mid n\), the same statements hold for

\[
R_-=(200/11)Z_n^2+rX_n+wZ_n+8-a^2
\]

with residue \(8\pmod {10}\) and the negative signed-square equation.
Parameters may vary with \(n\); no bound independent of the index is imposed.

## Exact constant comparison

The positive linear coefficient height is at most \(100M^2\). The negative
chart, reflected with its true denominator 11, has positive-sign coefficient
height at most \(1100M^2\). Therefore both fit the common bound

\[
H'^2\le1210000M^4<2^{21}M^4\le2^n.
\]

The previously proved zero-leading theorem applies unchanged because
\(n\) is even and at least 152. Its nonzero leading squares remain
\([10000(a+b\sqrt{10})]^2\) and
\([110000(a+b\sqrt{10})]^2\), respectively.

The physical estimates are unchanged. Their height
\(H_0\le100M^2\) satisfies
\(H_0^2\le10000M^4<2^{n-7}<2^n\). The Pell lower bound implies
\(Z_n>H_0^2\) and \(Z_n>22H_0\), hence

\[
0<R_+<Z_n^2,
\qquad (200/11)Z_n^2<R_-<19Z_n^2.
\]

Integrality and residues use only the same parity and \(12\mid n\)
hypotheses; they do not depend on the previous coefficient range.

## Distinct actual values and the exact count

Let \(m_n\) be the largest integer with \(m_n^4\le2^{n-21}\), equivalently
\(m_n=\lfloor2^{(n-21)/4}\rfloor\). In the box
\(|a|,|b|\le m_n\), the injectivity proof in
`two_parameter_injectivity.md` still applies, now using

\[
70772m_n^4<2^{17}2^{n-21}=2^{n-4}<Z_n.
\]

Thus only simultaneous sign reversal gives a repeated actual value. Each
sign has exactly \(2m_n(m_n+1)\) distinct actual physical \(R\) values.
At a frozen index both signs apply and their ranges are disjoint, so the
union contains \(4m_n(m_n+1)\) distinct excluded physical parameter integers.
These are not target integers or norm witnesses.

For every frozen \(n=E+St\), a simple fixed subfamily is

\[
\boxed{|a|,|b|\le10^{\,3\cdot10^{228}},\qquad(a,b)\ne(0,0).}
\]

Indeed \(2^{10}=1024>10^3\) gives \(\log_2 10<10/3\), so
\(4\log_2 M<4\cdot10^{229}<E-21\le n-21\); the strict final margin is
checked against the literal frozen \(E\). It is excluded for the entire
frozen progression. The earlier fixed bound
\(M\le10^{10^{228}}\) remains true as a weaker corollary.

The old growing condition also implies (1) for every \(n\ge152\):
\(M^8\le2^n\) gives \(M^4\le2^{n/2}\le2^{n-21}\).

The companion checker tests exact constants and actual original Pell points
at indices 152 through 176. It uses coefficient choices close to the new
boundary, including choices which fail the previous \(M^8\le2^n\) condition.
Finite controls confirm concrete examples; the universal exclusion is the
proved height theorem and the comparisons above.
