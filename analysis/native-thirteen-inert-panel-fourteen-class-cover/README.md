# A sharp fourteen-class cover of the thirteen-prime native panel

**Fourteen live native classes cover every refinement of the slice-179 five-row address at thirteen additional inert primes, at arbitrary fixed depths.** Fourteen is minimal for this unit-remainder cover. I also obtained a construction that extends an eleven-prime part of the panel to arbitrarily many additional primes under an explicit order condition. Both results transfer to true Boolean occupancy in every covered physical address.

### Exact native panel

Use the published address \(n\equiv644012603\bmod695533608\), with winner \((0,8)\bmod(2,18)\). Take
\[
S=\{23,43,47,59,67,79,83,103,107,127,151,163,271\}
\]
and the fourteen exponent anchors
\[
\{(4+2j,8):0\le j\le10\}\ \cup\ \{(8,26),(24,26),(210,26)\}.
\]
All anchors are live on the original five rows. At each \(p\in S\), the fourteen literal shifts \(3^c+5^d\) have **pairwise distinct** residues. Hence each prime can block at most one anchor, and at least one anchor has a unit remainder simultaneously at all thirteen primes, for every physical target residue vector. [#2052, original address and winner](https://github.com/Samsen879/a303656/pull/2052/files)

The lower bound is exact. For any static menu of at most thirteen anchors, assign a distinct prime to each anchor and prescribe equality with its shift modulo that prime. CRT gives one target address defeating every unit test in the menu. If the classes fix shifts modulo the assigned prime squares, prescribe the shift plus \(p\) modulo \(p^2\) instead. Then every menu class has an actual odd-valuation obstruction, \(v_p(n-s)=1\), on that address.

For any chosen depths \(e_p\ge1\), the **same fourteen anchors** suffice. Start with the common original periods \(630\) and \(90\). For each exponent, take the lcm of its original period and the orders of its base modulo the new primes, then multiply by \(\prod_{p\in S}p^{e_p-1}\). These periods freeze the shifts at the full depths. The only nonunit base read on the original modulus is the \(3\)-part, which is already constant for \(c\ge3\). The number of physical refinements is \(\prod p^{e_p}\), but the menu size is independent of the depths.

### A construction for larger prime sets

Let \(H=S\setminus\{151,163\}\). The first twelve anchors form an injective menu on \(H\). Put
\[
L=\operatorname{lcm}\bigl(630,\{\operatorname{ord}_p(3):p\in H\}\bigr)
  =2219785798230.
\]
For any fixed set \(T\) of \(t\) fresh inert primes satisfying
\[
\operatorname{ord}_q(3^L)>t\qquad(q\in T),
\]
replace each of the twelve anchors \((c,d)\) by \((c+jL,d)\), \(0\le j\le t\). This gives a \(12(t+1)\)-class cover of \(H\cup T\). Each target has a surviving type among the twelve original \(H\)-signatures. Within that type, each tail prime blocks at most one of the \(t+1\) descendants. For every fixed \(t\), only finitely many fresh primes fail the order condition, since they divide \(\prod_{j=1}^t(3^{jL}-1)\).

The count \(12(t+1)\) is optimal **within these twelve anchored types**. A smaller menu has a type with at most \(t\) descendants. Assign the eleven head primes to block the other eleven types, then assign distinct tail primes to block the remaining descendants. For \(T=\{151,163\}\), the required orders are \(5,9\). The anchored construction needs \(36\) classes, while changing the head signatures gives the unrestricted fourteen-class certificate above.

### Transport to true occupancy

Fix the panel and its depths before taking \(X\to\infty\). In each refined address, select one surviving class and use its exponent progression in any fixed band \(3^c,5^d\in[X^{b_0},X^{b_1}]\), \(0<b_0<b_1<1/2\). The remainder is \(1\bmod4\) and a unit at every odd prime of the complete fixed address modulus. Thus the fixed-cell Boolean theorem applies with square normalizer \(1\). In every window \(X<n\le X+Y\) with \(X/(\log X)^C\le Y\le X\), a positive fraction of the **actual integers in each refined address** have \(\gg(\log X)^{3/2}\) distinct true labels in the selected class. There are finitely many addresses, so the fraction and threshold can be made common to them for this fixed panel.

The cover removes the local holes caused by the specified panel. It gives no uniform threshold for panels growing with \(X\), no coverage claim for arbitrary finite prime sets outside the stated condition, and no decay estimate for the remaining zero event.

Run `python3 -I -B verify.py` to check exact native unit reads, the static menu lower bound control, the primitive periods, and positive norm coordinates.

This is a reusable finite covering theorem, extending the exact single-prime repair in #2067 and using the fixed-cell Boolean result #2065 for true occupancy. It does not estimate the eventual large-prime residual.
