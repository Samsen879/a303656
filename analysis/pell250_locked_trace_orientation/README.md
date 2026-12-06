**The locked orders \(13,17,29\) are completely excluded as sources of a raw \(+2\) veto on the frozen Pell-250 progression.** Their trace resultants have genuine inert prime factors, but every such factor fails either the Pell group-size test or the trace test for the unique locked orientation. These are complete factorizations for the three orders. They leave the raw \(+2\) norm question open.

### A test for the unique locked orientation

Let \(m=R+Mk\), \(g=\beta^4\), and \(f(X)=X^2+356X+3284\), so \(f(\operatorname{tr}g^m)=2000(t+2)\). Suppose \(\ell\mid M\), \(\ell\nmid R\), and a prime \(p\equiv3\bmod4\) divides the order-\(\ell\) trace resultant. Put
\[
\chi=(10/p),\qquad p-\chi=\ell^a C,\quad \ell\nmid C.
\]
The norm-one group has order \(p-\chi\). If \(g^m\) has order \(\ell\), then \(a>0\) and \(g^C\) must have exact order \(\ell\), because \(m\) is an \(\ell\)-adic unit. Moreover, the **only** possible order-\(\ell\) element on the whole frozen progression is
\[
u=(g^C)^{\,RC^{-1}\bmod\ell}.
\]
Indeed \((g^m)^C=(g^C)^m\), and \(m\equiv R\bmod\ell\). A nonzero value of \(f(\operatorname{tr}u)\bmod p\) therefore excludes the prime at this order for every \(k\), without factoring the Pell group order or finding a discrete log. A zero would still require the remaining subgroup and valuation checks.

| Locked order | All inert prime factors of its resultant | Exact outcome |
|---:|---|---|
| 13 | \(89051,\ 75164790479\) | Neither Pell group size is divisible by \(13\). |
| 17 | \(67,\ 166144301587458992636592427\) | The first fails the group-size test. The second has the right order, but its locked trace gives a nonzero residue. |
| 29 | \(1131463,\ 28560503330886262811\) | The first gives locked trace residue \(557286\). The second fails the group-size test. |

Two original negative gates provide further controls. The inert factors \(283\) at order \(47\) and \(211\) at order \(53\) have the right locked order, yet their trace residues are \(108\) and \(24\). This agrees with the frozen gates \(t+41\) and \(2t+85\) respectively, which already force \(t+2\) to be a unit at those primes. These are checks on the named factors, not complete factorizations of the \(47\) and \(53\) resultants.

Thus an inert factor of a locked resultant can fail even when its Pell order is correct. The missing information is the actual locked orientation, followed by subgroup membership and odd valuation. No new \(+2\) norm was certified.

I reran the complete 47-negative verifier on the unchanged progression. The standalone replay below certifies the three complete factorizations and checks \(e=73\). Its large-prime certificates use known factors of \(p-1\) with product exceeding \(\sqrt p\): the order tests force every prime divisor of \(p\) to be \(1\) modulo that product. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. The full finite inert factor inventory is proved only for orders 13, 17, and 29; the two larger orders are named-factor controls. No conclusion for all locked orders or for raw norm existence.
