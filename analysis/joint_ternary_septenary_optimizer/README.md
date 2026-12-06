An exact two-row optimizer beats both greedy orderings on the genuine endpoint \(H=244=3^5+1\), even when each ordering may choose its best tie. The same fixture has a suboptimal pair that is optimal against either one-row change. Separately, I proved a uniform bound on the cost of truncating both rows and a phase-dependent lower bound on the normalized survivor coefficient for the \(3,7\) pair.

## Exact joint optimization

Let \(S\) be any finite set of shifts with nonnegative weights \(w_h\). A row \(a\bmod p^e\) kills \(h\) when \(a-h\) has odd valuation strictly below \(e\). A zero residue survives. A row is legal when it preserves the endpoint \(H\). For distinct inert primes \(p,q\) and depths \(e,f\), the optimizer below maximizes the weight of the **union** killed by two legal rows, evaluated on the same shifts.

Use a trie ordered by least significant digit, with \(S\cup\{H\}\) as the occupied points. At an occupied node, keep every occupied legal child and one legal empty child if available. All legal completions under an empty child have the same first differing digit against each point, so one completion suffices. At an odd digit of a prefix still matching \(H\), only the endpoint’s next digit is legal. This retains every attainable kill pattern and gives \(O((|S|+1)(e+1))\) representatives for the first row, and the corresponding bound with \(f\) for the second.

A shift’s kill pattern in this ordering is a union of at most \(2\lfloor e/2\rfloor\) intervals. At each odd digit, subtract its own child’s interval from its parent’s interval. Sweep the first menu’s interval endpoints. When a shift enters or leaves the first kill set, subtract or restore its weight on its second-menu intervals. A range-add maximum tree gives the best second-row gain on the points still uncovered. The sweep takes \(O(|S|ef\log(2+|S|f))\) arithmetic operations plus menu construction and traversal. It neither enumerates the full row moduli nor forms the Cartesian product of the compressed menus. The bound counts arithmetic operations on exact weights and residues.

For the 19 distinct shifts below \(244\), I used the endpoint-conditioned weights of the outer rows \(11,19,23,31,43\), scaled to a common integer denominator. The exact results at \((3^4,7^2)\) were:

| Method | Killed weight |
|---|---:|
| Joint optimum, attained by \((59,0)\) | **312085959959050** |
| Best continuation after any optimal 3-row | 286768742375925 |
| Best continuation after any optimal 7-row | 262547734213925 |

The pair \((56,48)\) attains the second line and is a strict counterexample to the sufficiency of coordinatewise optimality. At depths \(80,90\) the same fixture has menus of 1,132 and 1,561 representatives and the same optimum. As a guard mutation, at the genuine endpoint \(206=3^4+5^3\), dropping endpoint legality raises the optimum from \(256831142452625\) to \(280745383100000\). The latter admits row \(59\bmod81\), which kills the endpoint itself.

There is also a complete integer control. The script certifies that
\[
32474545901368303662257107607292773848316
=244+121644776351551975306^2+132955234149503136294^2
\]
has **exact minimum shift \(244\)**. Every lower shift except \(10\) is excluded by the two selected rows and five outer rows. The remaining shift has valuation one at \(47\).

## Uniform depth bound and a phase-dependent floor

Let \(S=\{3^c+5^d<H\}\) consist of distinct shifts, and let \(C,D\) count powers of 3 and 5 at most \(H\). Let \(P\) be any finite set of outer inert primes disjoint from the two selected primes. Define \(K_{e,f}(H)\) to be the minimum expected survivor mass with two deterministic legal rows and independent uniform legal rows modulo \(\ell^2\) for \(\ell\in P\), divided by the common baseline \(\Lambda=\prod_{\ell\in P}(\ell^2-2\ell+2)/(\ell^2-\ell+1)\).

For any \(E\ge e,\ F\ge f\), uniformly over \(H,P,E,F\),
\[
0\le \frac{K_{e,f}(H)-K_{E,F}(H)}{CD}
\ll p^{-(e-s_p)_+}+q^{-(f-s_q)_+}+\frac1{\sqrt{\log(2H)}}.
\]
Here one can take \(b=5\) for both primes and \(s_p=v_p(b^{\operatorname{ord}_p b}-1)\), with the analogous definition for \(q\). More generally one can choose either base at a selected prime provided it is a unit there and at every outer prime.

**Proof.** At an outer prime \(\ell\), the normalized factor is \(1+\delta_\ell\). The correction is zero for \(\ell\nmid H-h\), is \((\ell-2)/(\ell^2-2\ell+2)\) at valuation one, and is \((\ell-1)/(\ell^2-2\ell+2)\) at valuation at least two. Thus the weight is bounded by the divisor expansion with squarefree weights \(w(m)=\prod_{\ell\mid m}(\ell-1)/(\ell^2-2\ell+2)\) on the outer support. Write \(O_m=\operatorname{ord}_m b\), with \(O_1=1\), and \(A=\operatorname{ord}_{p^e}b\). For each fixed exponent of the other base, the simultaneous conditions \(h\equiv a\bmod p^e\) and \(m\mid H-h\) hit at most one \(b\)-exponent class modulo \(\operatorname{lcm}(A,O_m)\). This uses the actual periods and allows incompatible conditions. The \(+1\) from counting a class in an interval contributes \(O(1/\sqrt{\log(2H)})\) after normalization, since \(m<H\) and \(\sum_{m\le x}w(m)\ll\sqrt{\log(2x)}\). The last bound follows by the Euler-product majorant and prime Mertens in the class \(3\bmod4\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

For the main term, \(O_m\le t\) implies \(m\le b^t\). If \(p^j\mid O_m\) for \(j\ge1\), some prime \(\ell\mid m\) is \(1\bmod p^j\). Brun–Titchmarsh and partial summation give
\[
\sum_{\ell\le b^t,\ \ell\equiv1\bmod p^j} w(\ell)
\ll \frac{1+\log(2t)}{p^j}.
\]
Indeed below \(2p^j\) there is at most one term, and above it one integrates \(1/(x\log(x/p^j))\). Marking that prime in the divisor sum gives \(\sum_{O_m\le t,\ p^j\mid O_m}w(m)\ll\sqrt t(1+\log(2t))/p^j\). A second partial summation starting at \(t=p^j\) yields
\[
\sum_{p^j\mid O_m}\frac{w(m)}{O_m}
\ll (1+\log(2p^j))p^{-3j/2}.
\]
The unrestricted sum with \(j=0\) converges by the same argument without the marked prime. [Montgomery–Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

Set \(B=\operatorname{ord}_p b\). Then \(A=Bp^{(e-s_p)_+}\) by lifting, and \(\gcd(A,O_m)\le B\sum_{0\le j\le v_p(A),\,p^j\mid O_m}p^j\). Consequently \(\sum_m w(m)/\operatorname{lcm}(A,O_m)\ll B/A\). This bounds the normalized mass in **every** residue \(a\bmod p^e\). Truncating a deeper optimizer can lose kills only in its matching prefix at either prime, so the two mass bounds add. The implied constants are independent of the outer cutoff. For \(3,7\) one has \(s_3=s_7=1\) using bases 5 and 3 respectively. Depths of order \(\tfrac12\log_p\log H\) suffice to reach the finite-box error of the estimate.

**A floor for the \(3,7\) pair.** If \(11\in P\), then for all genuine endpoints \(H\to\infty\), uniformly in both depths and the rest of \(P\),
\[
\frac{K_{e,f}(H)}{CD}\ \ge\
\frac{205}{384}\left(1+\frac{4m_H}{1111}\right)-o(1),
\qquad
m_H=\begin{cases}2&H\bmod11\in\{1,3,4,5,9\},\\3&\text{otherwise}.\end{cases}
\]
This floor is sharp for the limiting coefficient with **only** outer row 11 and unrestricted depths. It gives a limitation of improving the two deterministic rows alone.

At fixed depths the bulk has \(3^c=0\bmod3^e\). Powers of 5 run through the 3-adic unit residues, so the 3-row can kill a fraction \(\kappa_3(e)=\sum_{1\le j<e,\ j\ {\rm odd}}3^{-j}\) using a legal unit row. For each surviving \(d\), powers of 3 run through the units modulo \(7^f\). The 7-row kills at most \(\kappa_7(f)\) of those \(c\), with equality for every \(d\) using a legal row with low digit zero. Thus the exact unweighted periodic minimum is \((1-\kappa_3(e))(1-\kappa_7(f))\), tending to \(205/384\). The orders modulo \(121\) are 5 and 55, coprime to the periods of the two special filters on their respective axes. So the \(\delta_{11}\) factor separates by **exact exponent CRT**. In the \(5\times55\) orbit there are \(11m_H\) hits modulo 11 and \(m_H\) modulo 121. The mean correction is \((9\cdot11m_H+m_H)/(101\cdot275)=4m_H/1111\). Both classes occur with growing exponents, for example \(3^{5t}+5^{5t}\) and \(3^{5t+1}+5^{5t}\).

To pass from fixed periods to distinct shifts, the rectangle loses only \(O(C+D)\) labels at the upper boundary. For any fixed small \(\epsilon>0\), only \(O_\epsilon(C+D)\) labels have comparable summands outside the two dominance regions \(5^d\le\epsilon3^c\) and \(3^c\le\epsilon5^d\). Each dominance region is injective by disjoint short intervals around its dominant powers. A collision between the regions requires \(c\log_5 3\) to be within \(\log_5(1+\epsilon)\) of an integer. For any fixed block length, irrationality and sufficiently small \(\epsilon\) allow at most one such \(c\) per block. This gives \(o(CD)\) duplicate loss for the bounded one-factor weight. The uniform depth bound then permits arbitrary depths by first taking \(H\) large and then taking the fixed truncation depths large. All other outer factors are at least one.

These statements concern normalized survivor costs and a constructed exact-minimum target. A survivor alone gives no two-square witness for a prescribed \(n\).


## Replay

Run `python joint94.py`. The finite solver uses exact weights; the analytic floor concerns normalized survivor mass, not an upper bound for representation at an arbitrary prescribed target.
