# CORE-X39 · A growing two-factor extraction family with disjoint bad witnesses

The exact quotient from [#3867](https://github.com/Samsen879/a303656/pull/3867) motivates checking whether disagreement of odd inert witnesses can force a norm. The following construction works on actual targets and blocks an entire large-balance family, including all positive legal lifts in that family.

Fix real numbers \(1/2<\alpha<1\) and \(0<\beta<(1-\alpha)/2\). For a large real parameter \(L\), define
\[
 K=\lfloor\log_9 L^\alpha\rfloor,\quad J=\lfloor\log_5 L^\alpha\rfloor,
 \qquad A=9^K,\quad B=5^J.
\]
For every sufficiently large \(L\) there exists an integer \(n\in[e^L,2e^L]\), \(n\equiv11\pmod{60}\), with the following properties.

1. Every legal exponent pair \(c\ge 2K,\ d\ge J\) with \(AB\mid R=n-3^c-5^d\) has positive \(R\) and a prime \(q\equiv3\pmod4\), \(q\nmid15\), with \(v_q(R)=1\). Thus all these pairs fail, even after division by any extracted powers of 3 and 5. In particular this covers every balance with \(k\ge K,j\ge J\) obtained by extracting \(9^k5^j\) at exponents \(c\ge2k,d\ge j\).
2. For the particular exact balance \((K,J)\), there are \(\lfloor L^\beta\rfloor\) distinct legal positive residuals with \(v_3(R)=2K\), \(v_5(R)=J\), and pairwise coprime quotients \(R/(AB)\equiv1\pmod4\). Each quotient has at least two distinct primes congruent to 3 modulo 4 with odd valuation.

## Proof

Fix the target residues
\[
 n\equiv2\pmod{3A},\qquad n\equiv1\pmod{5B},\qquad n\equiv3\pmod4.
\]
For every pair in part 1, \(5^d\equiv2\pmod A\) and \(3^c\equiv1\pmod B\). The orders of 5 modulo \(3^s\) and of 3 modulo \(5^s\) are \(2\cdot3^{s-1}\) and \(4\cdot5^{s-1}\), respectively. Indeed each base is primitive modulo the relevant prime, and \(v_3(5^2-1)=v_5(3^4-1)=1\), so successive prime-power lifts multiply the order by that prime. Hence the necessary congruences define one exponent class per axis. Use the full rectangle of nonnegative exponents satisfying those classes and
\[
 c\le\log(2e^L)/\log3,\qquad d\le\log(2e^L)/\log5 .
\]
Write \(N\) for its number of pairs. The axis periods are \(4B/5\) and \(2A/3\), so \(N=O(L^{2-2\alpha})\). This rectangle is fixed before the target is chosen and contains every pair in part 1, including any with zero residual.

For the exact extraction, choose \(c_0\ge 2K+1,d_0\ge J+1\) as the least solutions above those lower bounds of
\[
 3^{c_0}\equiv1-B\pmod{5B},\qquad
 5^{d_0}\equiv2-A\pmod{3A}.
\]
The right sides are units. Set \(U=4B, V=2A\), the periods of these two congruences. Then \(c_0\le 2K+U\) and \(d_0\le J+V\). For \(t=\lfloor L^\beta\rfloor\), take the row \((c_0+iU,d_0)\) for \(0\le i<t\). Every row pair is in the necessary rectangle. All row exponents are \(o(L)\), so all row residuals are positive for every target in the interval. At each row pair, \(R\equiv A\pmod{3A}\) and \(R\equiv B\pmod{5B}\), by the lower bounds on the exponents and the exact congruences. Also \(c_0\equiv0\pmod4\), so \(R\equiv1\pmod4\).

Let \(S\) be the primes outside \(\{2,3,5\}\) dividing
\[
 F=\prod_{h=1}^{t-1}(3^{Uh}-1).
\]
We have \(\log F=O(Ut^2)=O(L^{\alpha+2\beta})=o(L)\). Impose \(n\equiv5^{d_0}\pmod p\) for every \(p\in S\). Every row residual is then a unit at every \(p\in S\). Any prime outside \(\{2,3,5\}\) dividing two row residuals would divide their difference and thus belong to \(S\). The row quotients are units at 2, 3 and 5 by exact extraction and the residue modulo 4, which proves pairwise coprimality.

Assign each pair \((c,d)\) in the full necessary rectangle its own prime \(q\equiv3\pmod4\), \(q\notin S\cup\{2,3,5\}\), from \([L^2,2L^2]\). There are enough primes by the prime number theorem in the fixed progression \(3\bmod4\), since \(|S|=o(L)\) and \(N=O(L^{2-2\alpha})\). Impose
\[
 n\equiv 3^c+5^d+q\pmod{q^2}.
\]
This gives valuation exactly one, and excludes zero, for every pair of the rectangle. The moduli for the target residues, the primes in \(S\), and the allocated prime squares are pairwise coprime. Their total product \(M\) satisfies
\[
 \log M\le O(\log L)+\log F+O(N\log L)=o(L).
\]
The CRT class therefore intersects \([e^L,2e^L]\) for all sufficiently large \(L\). Each row quotient has its allocated odd inert valuation and is 1 modulo 4, so at least one other distinct inert prime has odd valuation. This completes both claims.

## Scope

The power \(\alpha>1/2\) makes the full necessary rectangle small enough for the distinct prime-square conditions within the actual target interval. The proof controls all lifts for all balances above the two thresholds, even if the balance is chosen after seeing the target. Disjoint bad-prime sets can coexist with failure throughout that class, so a repair using witness disagreement needs an additional constraint connecting the quotients. Shifts outside the class can still represent the constructed targets.
