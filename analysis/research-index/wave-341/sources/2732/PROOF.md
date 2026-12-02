# A bounded divisor-factor average on the original A303656 shift labels

For \(X\ge5\) let
\[
\mathcal L_X=\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d\le X\},\qquad
s_\lambda=3^c+5^d\quad(\lambda=(c,d)),\qquad N_X=|\mathcal L_X|.
\]
For a positive integer \(h\) put \(\sigma_{-1}(h)=\sum_{m\mid h}m^{-1}\). The multiplicity-weighted average
\[
\frac{\mathcal A(X)}{N_X^2},
\qquad
\mathcal A(X)=
\sum_{\substack{\lambda,\mu\in\mathcal L_X\\s_\lambda\ne s_\mu}}
      \sigma_{-1}(|s_\lambda-s_\mu|)
\]
is uniformly bounded and converges to a finite local-series constant defined below. The normalization by the number of ordered pairs with distinct shifts gives the same limit. Applied to the original witness count \(a(n)\), this removes the \(\log\log X\) loss and gives a positive lower density of represented inputs. [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

## Divisor expansion with the original multiplicities

Let \(m_s\) count the labels of shift \(s\), and let \(E=\sum_s m_s^2\). For an integer \(m\ge1\) write
\[
Q_m(X)=\#\{(\lambda,\mu)\in\mathcal L_X^2:s_\lambda\equiv s_\mu\bmod m\}.
\]
For unequal numerical shifts the difference is a nonzero integer of absolute value at most \(X\). Expanding its divisor factor gives the exact finite identity
\[
\mathcal A(X)=\sum_{m\le X}\frac{Q_m(X)-E}{m}.
\]
An equality of numerical shifts contributes to every congruence and is subtracted in \(E\) at each modulus. Both labelled copies of a repeated shift still contribute separately to comparisons with other shifts. For example the labels \((3,0),(1,2)\) for shift \(28\) are both retained.

Write \(m=3^j q\) with \((q,3)=1\), and let \(\ell(q)=\operatorname{ord}_q(3)\), with \(\ell(1)=1\). Put \(C=\lfloor\log_3 X\rfloor,\ D=\lfloor\log_5 X\rfloor\) and \(B=D+1\). Fix one full label \(\mu\) and fix \(d\) in the other label. Congruence modulo \(m\) implies
\[
3^c\equiv s_\mu-5^d\pmod q.
\]
The solutions in \(c\) are empty or lie in a single class modulo \(\ell(q)\), since the left side runs through a cyclic orbit of that length. The feasible \(c\)'s for this \(d\) are a prefix. If its length is \(N_d\), the number of solutions is at most \(N_d/\ell(q)+1\). Summing first over \(d\) and then over \(\mu\) gives
\[
Q_m(X)\le \frac{N_X^2}{\ell(q)}+N_XB. \tag{1}
\]
This uses no factorization of correlation probabilities between clocks.

## A convergent order-weighted divisor sum

For \(U\ge1\) an integer, every \(q\) coprime to \(3\) with \(\ell(q)\le U\) divides
\[
P_U=\prod_{i=1}^{U}(3^i-1).
\]
Thus \(\sum_{\ell(q)\le U}1/q\le\sigma_{-1}(P_U)\), including \(q=1\). Here is an elementary explicit bound for this reciprocal divisor sum.

For an integer \(P\ge1\) set \(y=\max(2,\log P)\) and \(s=1+1/\log y\). For primes \(p\le y\), \(1/p\le e\,p^{-s}<3p^{-s}\), and the geometric expansion of the finite Euler product gives
\[
\sum_{p\le y}p^{-s}\le
 \log\prod_{p\le y}(1-p^{-s})^{-1}
 \le \log\sum_{n\ge1}n^{-s}
 \le \log(1+\log y).
\]
Also \(-\log(1-1/p)\le 1/p+2/p^2\) and \(\sum_{n\ge2}n^{-2}\le3/4\) by the first term and the integral from \(2\). The large prime divisors \(p>y\) of \(P\) contribute at most \(2\log P/(y\log y)<4\) to the logarithm of \(\prod_{p\mid P}(1-1/p)^{-1}\). Indeed they number at most \(\log P/\log y\) and each log factor is at most \(2/p\). Together these estimates imply
\[
\sigma_{-1}(P)\le e^6(1+\log y)^3 .
\]
Since \(\log P_U\le(\log3)U(U+1)/2\le U(U+1)\), this bounds the order-restricted mass by \(e^6(1+2\log(U+1))^3\).

Group the orders in \(2^i\le\ell(q)<2^{i+1}\). The preceding bound at \(U=2^{i+1}\), and \(\log(2^{i+1}+1)\le i+2\), give
\[
K_3:=\sum_{(q,3)=1}\frac1{q\ell(q)}
 \le e^6\sum_{i\ge0}2^{-i}(2i+5)^3=1118e^6.
\]
The last equality follows by differentiating the geometric series through degree three. The same grouping beyond a threshold gives
\[
\sum_{\ell(q)>U}\frac1{q\ell(q)}
 \ll \frac{(1+\log U)^3}{U}\qquad(U\ge2).
\]
Because \(q\le3^{\ell(q)}-1\) for \(q>1\), it follows that
\[
\sum_{m>T}\frac1{m\ell(q)}
 \ll T^{-1/2}+\frac{(1+\log\log T)^3}{\log T},\qquad q=m/3^{v_3(m)},
 \tag{2}
\]
for large \(T\). To see this, either \(3^j>\sqrt T\), in which case the omitted geometric \(3^{-j}\) weight is \(O(T^{-1/2})\), or \(q>\sqrt T\), which forces \(\ell(q)>(\log T)/(2\log3)\).

The finite identity and (1) now yield
\[
\mathcal A(X)\le \tfrac32 K_3 N_X^2+N_XB(1+\log X).
\]
The full exponent rectangle \(0\le c<C,\ 0\le d<D\) fits because its shifts are at most \(X/3+X/5\). Hence \(N_X\ge CD\), \(B/N_X\le2/C\), and \(B(1+\log X)/N_X<10\) for \(X\ge5\), since \(\log X<(C+1)\log3\) and \(C,D\ge1\). Using \(e<3\), we may record the fully effective bound
\[
\mathcal A(X)\le1{,}300{,}000\,N_X^2. \tag{3}
\]

## The limiting mean and its joint local probabilities

For each fixed \(m\), put \(a_m=v_3(m)\), \(b_m=v_5(m)\),
\[
u_m=\operatorname{ord}_{m/3^{a_m}}(3),\qquad
v_m=\operatorname{ord}_{m/5^{b_m}}(5),
\]
using order one at modulus one. Let \(\nu_m(r)\) denote the fraction of pairs
\(0\le i<u_m,\ 0\le j<v_m\) satisfying
\[
3^{a_m+i}+5^{b_m+j}\equiv r\pmod m .
\]
These are the two eventual cycles in the original exponents, combined by exact counting of their sums. Define \(\kappa_m=\sum_{r\bmod m}\nu_m(r)^2\).

For any fixed \(m\), the empirical shift law on \(\mathcal L_X\) tends to \(\nu_m\). Indeed the feasible rectangle differs from the full exponent rectangle \(0\le c\le C,\ 0\le d\le D\) only in its top row and column. The initial indices \(c<a_m\) or \(d<b_m\) are negligible for fixed \(m\). On the remaining rectangle both periodic coordinates become uniform over their cycles. More quantitatively, for \(m\le\sqrt{\log X}\) the total variation difference is \(O(m/\log X)\). The top row and column cost \(O(1/\log X)\), the initial cutoffs cost \(O((1+\log m)/\log X)\), and the incomplete cycles cost \(O((u_m+v_m)/\log X)\) since each order is at most \(m\). The total variation error for the pair of coordinates is at most the sum of the two marginal errors, and passing to the sum residue can only decrease it. For two probability vectors \(p,r\), the collision probabilities differ by at most \(2\sum_i|p_i-r_i|\). Also \(E/N_X^2\le B/N_X=O(1/\log X)\), since each numerical shift has at most one \(c\) for each \(d\). Thus
\[
\frac{Q_m(X)-E}{N_X^2}=\kappa_m+O(m/\log X)
\quad\text{for }m\le\sqrt{\log X}.
\]
Taking the fixed-\(m\) limit in (1) shows \(\kappa_m\le1/\ell(q)\), so \(\sum_m\kappa_m/m\) converges.

The tail is uniform in \(X\). Put \(L=\log X\), \(T=\lfloor\sqrt L\rfloor\), and \(Z=\exp(6L/\log L)\) for large \(X\). For \(1\le h\le X\) the ordinary divisor count satisfies \(\log\tau(h)\le3L/\log L\) for sufficiently large \(X\). Indeed the primes at most \(\sqrt L\) contribute at most \(\sqrt L\log(1+L/\log2)=o(L/\log L)\), and at larger primes use \(\log(e+1)\le e\log2\) and \(\sum e\log p\le L\). Consequently
\[
\sum_{\substack{m\mid h\\m>Z}}\frac1m
 \le \frac{\tau(h)}{Z}\le e^{-3L/\log L}.
\]
This bound applies pointwise to every distinct-shift pair. For \(T<m\le Z\), use (1). The complete-cycle contributions are bounded by (2), while the prefix errors sum to at most \((B/N_X)(1+\log Z)=O(1/\log L)\) after normalization. The small moduli \(m\le T\) have total weighted approximation error \(O(T/L)\). These bounds give
\[
\boxed{\displaystyle
\frac{\mathcal A(X)}{N_X^2}
 = \sum_{m\ge1}\frac{\kappa_m}{m}
 + O\!\left(\frac{(1+\log\log\log X)^3}{\log\log X}\right).}
\]
Since \(E/N_X^2\to0\), the same limit holds when averaging only over the ordered pairs with distinct numerical shifts.

The local terms use joint residue counts. They do not form a product of independent modular probabilities. As a control, \(\kappa_3=1/2\), \(\kappa_7=31/216\), and \(\kappa_{21}=2/27\ne31/432=\kappa_3\kappa_7\). Modulo 7 both base cycles run over all nonzero residues, giving multiplicities 6 at zero and 5 at each nonzero sum. Modulo 21 the \(5\)-cycle links its sign modulo 3 to two sets of three nonzero residues modulo 7. For each of the two signs the seven sum multiplicities are three copies of 2 and four copies of 3. This gives \(96/36^2=2/27\) directly.

## Second moment and an effective positive lower density

Write \(r(t)\) for the number of original square pairs \(0\le u\le v\) with \(u^2+v^2=t\), with \(r(t)=0\) for \(t<0\). Thus \(a(n)=\sum_{\lambda}r(n-s_\lambda)\) on \(n\le X\). The correlation for shifts \(s,t\) counts canonical vectors \(U,V\) with \(\|U\|^2+s=\|V\|^2+t\le X\). For completeness, the correlation bounds can be proved directly from these counts.

If \(U\ne V\), write \(U-V=g(a,b)\) for \(g>0\), \(\gcd(a,b)=1\), and \(q_0=\max(|a|,|b|)\). Each coordinate is between 0 and \(\sqrt X\), so \(g q_0\le\sqrt X\). The sums \(U+V\) satisfy \((a,b)\cdot(U+V)=(t-s)/g\). If there are any integral solutions, they form a progression of step \((-b,a)\), giving at most \(1+2\sqrt X/q_0\le3\sqrt X/q_0\) in the sum box. There are at most \(8q_0\) directions on the shell of size \(q_0\). With \(s\ne t\) only \(g\mid |t-s|\) occur, giving at most \(24X/g\) possibilities for each such \(g\) after summing \(q_0\). This proves the \(24X\sigma_{-1}(|s-t|)\) majorant.

If \(s=t\), the diagonal \(U=V\) contributes at most \(4X\); otherwise sum \(g\le\sqrt X/q_0\) independently. This gives the upper bound
\[
\sum_{0\le j\le X}r(j)^2\le4X+24X\sum_{1\le q_0\le\sqrt X}1/q_0
 \le X(28+12\log X).
\]
The entire equal-shift contribution is bounded by \(E X(28+12\log X)\). Since \(E\le N_X B\), its bound is \(160 XN_X^2\) for \(X\ge5\), using \(B/N_X\le2/C\) and \(\log X<2C\log3\). Combining with (3) for the distinct shifts gives
\[
\sum_{n\le X}a(n)^2\le32{,}000{,}000\, X N_X^2 .
\]

For a lower bound on the first moment, the \(CD\) interior labels above have shifts at most \(8X/15\). Each allows all square pairs \(0\le u\le v\le\lfloor\sqrt{7X/30}\rfloor\), at least \(7X/60\) pairs. As \(N_X\le(C+1)(D+1)\le4CD\), there are at least \((7/240) X N_X\) witnesses in the first moment. Cauchy–Schwarz gives, for every \(X\ge5\),
\[
\#\{1\le n\le X:a(n)>0\}
 \ \ge\ \frac{49}{1{,}843{,}200{,}000{,}000}X.
\]
It also gives the matching order \(\sum a(n)^2\asymp X(\log X)^4\), since the support is at most \(X\) and \(N_X\asymp(\log X)^2\). The support estimate proves a positive lower density. Existence of a natural density, almost-everywhere positivity, and pointwise positivity are separate questions.

## Exact replay

The standalone Python verifier compares divisor expansion against direct ordered pairs with all literal labels, verifying the repeated shift \(28\) and a loss from deduplication. It checks the one-axis bounds, the linked local counts at \(3,7,21\), the bounded-order divisor grouping, the effective bound arithmetic, and finite original witness correlations.

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
