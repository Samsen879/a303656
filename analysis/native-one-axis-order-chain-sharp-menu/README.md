# Divisibility-chain classification of exact one-axis native panels

**For a fixed live exponent progression with one moving axis, the shared orders give an exact compatibility theorem when they form a divisibility chain.** The criterion is that the sum of their reciprocals is less than one. For two distinct orders in a chain, the minimum menu size also has an exact formula. On the original slice-179 address, this gives a four-prime panel whose minimum menu has **nine** classes, and a different three-prime panel that blocks the entire progression at valuation one even though every proper subpanel is compatible.

### The shared-order criterion

Start with a live progression \(c=c_*+Lk,\ d=d_*+Dj\) in a fixed physical address. For a finite panel \(S\) of fresh inert primes, choose \(D\) so that the \(5\)-power read is constant modulo every \(p\in S\). Write
\[
t_p=\operatorname{ord}_p(3^L).
\]
As \(k\) varies, the shift takes exactly \(t_p\) distinct residues at \(p\). A physical target residue therefore blocks either no \(k\), or one complete class modulo \(t_p\). Conversely, every such blocking class can be prescribed independently as a physical target residue by CRT in the distinct primes \(p\). Thus the question on this progression is exactly whether one residue class per order can cover the common cyclic period.

**Divisibility-chain theorem.** If the distinct orders can be arranged as \(m_1\mid\cdots\mid m_\ell\), every physical target address has a unit survivor if and only if
\[
\sum_{p\in S}\frac1{t_p}<1.
\]
The sufficient direction is the union bound on the common period. For necessity, use rows in increasing order, each time selecting a residue class disjoint from those already selected. At a refinement step, all previously covered classes split into whole classes at the new modulus. If the reciprocal sum reaches one, this process fills the entire period by that step.

This gives an exact criterion also when the orders split into groups with pairwise coprime lcms and each group is a chain. Every group must pass its own reciprocal test, and CRT joins their survivors on the **same** exponent \(k\). For arbitrary order patterns, \(\sum_p1/t_p<1\) still suffices. In that case the consecutive menu \(k=0,\ldots,K-1\) works whenever \(\sum_p\lceil K/t_p\rceil<K\). No factorization into independent physical label choices is used.

**Sharp two-order menu.** Suppose there are \(r\) rows of order \(u\) and \(s\) rows of order \(v\), with \(u\mid v\), \(u<v\), and \(r<u\). A \(K\)-class menu can be chosen if and only if \(K\le v\) and
\[
K-r\lfloor K/u\rfloor-\min(r,K\bmod u)>s.
\]
Indeed, the order-\(u\) rows can delete the \(r\) largest buckets of the menu modulo \(u\). The order-\(v\) rows can then delete any \(s\) individual remaining classes. Balancing the bucket sizes minimizes the sum of the largest \(r\), and gives the displayed expression. Repeated representatives modulo \(v\) cannot help.

### Native exact cases

Use the published address \(n\equiv644012603\bmod695533608\) and the live anchor \((c_*,d_*)=(10,8)\) in its winning phase \((0,8)\bmod(2,18)\). The replay below constructs common steps \(L,D\) and verifies the orders at the prime squares as well as at the primes. [#2052, physical address and winner](https://github.com/Samsen879/a303656/pull/2052/files)

| Panel | Reduced orders | Exact result on this progression |
|---|---|---|
| \(379,1567,163,811\) | \(3,3,9,9\) | Every address is covered. The minimum menu has **nine** classes. |
| \(379,1567,1783\) | \(3,3,3\) | Every proper subpanel is covered. The full panel has an address that kills all classes. |

In the first panel, the two coarse rows can leave only the smallest of three buckets. To survive the two fine rows, each bucket needs all three of its classes. In the second panel, assign the three primes to \(k\bmod3=0,1,2\), respectively. Prescribing the corresponding shift plus \(p\bmod p^2\) gives an actual target class with \(v_p(n-3^c-5^d)=1\) for the assigned prime. This is a true-norm obstruction to the whole specified progression.

Run `python3 -I -B verify.py` to replay the prime-square physical obstructions, genuine norm control, and independently check all 512 native menus.

For any covered panel at arbitrary fixed depths, refine the selected class by the additional prime-power periods. Its \(p\)-unit reads persist. The fixed-cell Boolean theorem then yields a positive fraction of actual integers with \(\gg(\log X)^{3/2}\) true labels in each refined address, in the previously stated below-\(\sqrt X\) label band and near-linear windows. The three-prime obstruction is scoped to the specified progression. The compatibility theorem gives neither a cover for every unrestricted two-axis panel nor a zero-rate bound for panels growing with \(X\).

The exposed conditions and the exact native obstruction concern one fixed exponent progression. For comparison, the unrestricted finite menu reported in #2071 uses both axes. Neither the chain classification nor #2071 solves the actual global exception rate.