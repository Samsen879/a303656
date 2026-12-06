A finite panel has an exact cover test, and any failure to cover leaves an infinite arithmetic progression of common survivors. For two locally nonuniform primes \(p<q\), the H91 quartic reduces complete coverage to two specific patterns. On the literal even clock, one of those patterns can only occur at tame order two.

### Exact combination law

Write \(w(u)=(A^jB^{n+Hu})^2\), so \(10000w(u)^2Q(u)=P(w(u))\), where
\[
P(X)=X^4+356X^3+49286X^2+356X+1.
\]
Use a finite panel of primes outside \(\{2,3,5,11,23,31\}\). For each prime \(r\), set \(\ell_r=\operatorname{ord}_r(B^{2H})\) and keep the actual hit classes \(a\bmod\ell_r\) of the anchor orbit. Each nonhit class has valuation zero. On a hit class the oriented test, with clock \(H\ell_r\), either gives a constant depth below the cap \(s_r=v_r(B^{2H\ell_r}-1)\), or gives
\[
v_r(Q(u))=s_r+v_r(u-z_{r,a})
\]
for a unique zero \(z_{r,a}\in\mathbb Z_r\) expressed in the original \(u\)-coordinate. Indeed, on the hit class the exact depth of \(Q(u)-Q(u')\) is \(s_r+v_r(u-u')\). The clock gives that depth for \(w(u)-w(u')\), and the simple-root derivative preserves it. After division by \(r^{s_r}\), this gives a bijection at each successive digit. The shift to the hit-class anchor preserves \(n\bmod r^{v_r(H)}\), since \(r\nmid\ell_r\).

Let \(L=\operatorname{lcm}_r\ell_r\). For each \(t\bmod L\), apply these rules:

- A constant odd hit rejects \(t\).
- On a variable hit, put \(e=v_r(L)\). If \(t\not\equiv z_{r,a}\bmod r^e\), the first differing digit gives the exact parity and may reject \(t\).
- If the first \(e\) digits match, choose the first difference at depth \(e\) or \(e+1\), whichever gives even valuation. Those choices are independent across the primes by CRT.

**The panel covers the clock exactly when every \(t\bmod L\) is rejected.** Otherwise the free choices certify a survivor progression with modulus dividing \(L\prod_{\text{free }r}r^2\). The first-difference classes also give a disjoint, countable congruence partition of all \(u\ge0\) on which the whole parity vector is constant. Here \(Q(u)>0\), so an actual clock point never equals its matched zero. In the presence of a variable hit, a finite congruence partition of the whole parity vector is impossible. Any proposed common period fixes only finitely many digits at that prime, leaving a class containing both parities.

### When two primes can cover

Suppose \(p<q\) are unpeeled primes \(3\bmod4\), and each vetoes some clock positions and passes others. Complete coverage occurs **exactly** in one of these two cases:

1. **Equal tame orders.** \(\ell_p=\ell_q\in[2,8]\), and their constant-odd hit masks together cover every label modulo that order.
2. **One digit pinned by the larger prime.** \(\ell_p=1,\ \ell_q=p\). The smaller prime has a variable hit with odd \(s_p\), and the larger prime has a constant-odd hit at \(z_p\bmod p\).

The arithmetic input beyond CRT is that **no full subgroup coset of size greater than one can consist of roots of \(P\bmod r\)** at these primes. Such a coset would give a factor \(X^d-c\). For \(d=2\), coefficient comparison forces \(r\mid356\cdot49284\), whose only prime \(3\bmod4\) is the excluded prime \(3\). For \(d=3\), it forces \(r\mid\gcd(49286,356^2-1)=1\). For \(d=4\), it forces \(r\mid\gcd(356,49286)=2\). Higher \(d\) exceed the degree.

Since \(\ell_p\mid(p-(10/p))/2\), the larger prime \(q\) cannot divide \(\ell_p\). If \(p\nmid\ell_q\), both valuation tails remain free on any compatible pair of tame labels. For each residue modulo \(\gcd(\ell_p,\ell_q)\), a cover therefore requires one side’s entire compatible fiber to be constant odd. The coset obstruction rules this out for any fiber of size greater than one. With unequal orders, the side with singleton fibers would have to veto every label, contrary to local nonuniformity. Equal orders give case 1, with the bound eight coming from the four roots per prime.

If \(p\mid\ell_q\) and \(\ell_p>1\), choose a nonhit label for \(p\). Its compatible \(q\)-fiber has at least \(p>4\) labels, so a joint nonhit exists. If \(\ell_p=1\), put \(e=v_p(\ell_q)\). Even \(s_p\) leaves at least \(p-1\) viable low-digit labels. Odd \(s_p\) and \(e\ge2\) leave at least \(p\), counting the depth-one exits and the free center prefix. Each exceeds the four available \(q\)-hits. The remaining case has \(e=1\), odd \(s_p\), and just one viable low digit \(z_p\bmod p\). Its compatible \(q\)-fiber has size \(\ell_q/p\), which must be one by the coset obstruction. This gives case 2.

**Literal even clock.** Case 1 reduces further to \(\ell_p=\ell_q=2\). To cover any common order from three through eight, one prime must hit two distinct roots. Their ratio has order \(d\in[2,8]\). The trace of a ratio of two roots is a root of one of
\[
G_1(T)=T^2-28164T+49284^2-56332,\qquad
G_2(T)=T^2-49284T+28164.
\]
These follow by grouping the four roots into reciprocal pairs with traces \(t_1,t_2\), using \(t_1+t_2=-356\) and \(t_1t_2=49284\). The seven small trace resultants in the replay exhaust that support. Every eligible factor has literal clock order one or greater than eight. This calculation imposes no new prime cutoff. Neither remaining cover pattern is certified to occur on the literal even clock.

### Archived cross-prime control

On the fixed-\(j\) release of the archived anchor with step \(S\), the orders at \(199,6367\) are \(1,199\). The \(199\)-row passes only on \(u\equiv0\bmod199\) at the first digit. That class hits \(6367\), but its \(6367\)-depth is variable. At \(u=0\) the depths are \((2,1)\). At \(u=94525\) both are exactly two, and both remain two on the progression of modulus \(199^2\,6367^2\). This control uses the archived release step \(S\). The resultant check uses the literal even step \(H\).

Run `python3 -B verify.py` for the exact controls.

The survivor progression certifies even valuations at those two primes. The full two-square criterion remains open.

The exact orientation and cap test is in [#2939](https://github.com/Samsen879/a303656/pull/2939).
