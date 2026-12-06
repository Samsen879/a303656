**Endpoint-conditioned grouping saves a factor of \(\sqrt{\log\log H}\)** over the private-prime construction. Fix a residue class \(a_0\bmod A_0\). For every sufficiently large literal shift \(H=3^c+5^d\) such that \(a_0-H\) is a sum of two squares modulo \(A_0\), there is a refinement modulo \(M\) with
\[
\#\{\text{new inert primes}\}
 =O_{A_0}\!\left(\frac{(\log H)^2}{\sqrt{\log\log H}}\right),
\qquad
\log M,\ \log n
 =O_{A_0}\!\left((\log H)^2\sqrt{\log\log H}\right).
\]
The refined class uniformly excludes lower shifts. The constructed \(n\) has **true minimum \(H\)**. The saving is in the \(\log\log H\) exponent.

### Why the grouping bound holds

For an inert \(p\), choose \(a\bmod p^2\) uniformly among the \(p^2-p+1\) residues where \(a-H\) is a norm. These are the unit remainders and the zero remainder. A unit norm modulo \(p\) lifts using a nonzero coordinate. We kill \(h<H\) when \(v_p(a-h)=1\). The exact number of killing choices is

| Endpoint difference | Killing choices |
|---|---:|
| \(p\nmid H-h\) | \(p-1\) |
| \(p\parallel H-h\) | \(1\), namely \(a=H\bmod p^2\) |
| \(p^2\mid H-h\) | \(0\) |

Write \(\lambda_p=(p^2-2p+2)/(p^2-p+1)\) for the first case’s survival probability. The other survival probabilities are \(\lambda_p(1+\delta_p(h))\), with \(\delta_p(h)\) respectively \((p-2)/(p^2-2p+2)\) and \((p-1)/(p^2-2p+2)\).

Take all inert \(p\le Y\) coprime to \(3A_0\) in the grouped stage. The unconditional estimate for \(\theta(x;4,3)\), by partial summation, gives \(\sum_{p\le Y,\ p\equiv3\bmod4}1/p=\frac12\log\log Y+O(1)\). Consequently
\[
\Lambda=\prod_p\lambda_p\asymp_{A_0}(\log Y)^{-1/2}.
\]
It also gives the prime supply used to finish the certificate. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

The potential loss comes from shifts \(h\) sharing low digits with \(H\). Expand \(\prod_p(1+\delta_p(h))\) over squarefree divisors \(q\mid H-h\), with coefficient bounded by
\[
w(q)=\prod_{p\mid q}\frac{p-1}{p^2-2p+2}.
\]
The Euler product gives \(\sum_{q\le X}w(q)\ll\sqrt{\log(2X)}\). In the full exponent box of lengths \(C=1+\lfloor\log_3 H\rfloor\), \(D=1+\lfloor\log_5 H\rfloor\), fix \(d\). A congruence \(3^c=H-5^d\bmod q\) has at most \(C/\operatorname{ord}_q(3)+1\) solutions. Since \(\operatorname{ord}_q(3)\ge\log_3(q+1)\), the **normalized** expected residual has a squarefree-divisor tail beyond \(T\) bounded by
\[
O\!\left(D\left(\frac{C}{\sqrt{\log(2T)}}+\sqrt{\log(2H)}\right)\right).
\]
This follows by partial summation of \(w(q)/\log(q+1)\) and counting the interval endpoints separately. It is uniform in the genuine endpoint and in the base-class filter. Taking \(T=1\) bounds the normalized total by \(O((\log H)^2)\). This is the step that uses the actual powers rather than an assumed random shift distribution.

Set \(Y=\max(7,\lfloor\log H\rfloor)\). Conditional expectation chooses the grouped residues with at most \(K=O_{A_0}((\log H)^2/\sqrt{\log\log H})\) survivors. For each survivor \(h\), choose a private inert \(q>\max(Y,2K)\), distinct from the others and coprime to \(A_0(H-h)\). The primes can all be chosen with \(\log q=O_{A_0}(\log\log H)\). Lock the grouped rows into a base modulus \(A\), where \(\log A=O_{A_0}(\log H)\), and use the R91 flexible-digit lift on the private rows. Each private prime forbids one digit class. At most \(2K\) of the \(2K+1\) trial parameters can be forbidden. This gives \(M=A\prod q^2\) and \(n-H=O(AM(K+1)^2)\), proving both bounds.

**Scope of the gain.** The exponent \(1/2\) is sharp for the *expected-cost* argument with a full cutoff of independent uniform legal rows followed by private primes. Each shift survives with probability at least \(\Lambda\). In the unfiltered class there are \(\gg(\log H)^2\) distinct lower shifts, by taking \(H^{1/2}\le3^c\le H/3\) and \(5^d\le H^{1/2}/2\) in disjoint \(c\)-intervals. Locking the cutoff costs \(\gg Y\), and \(K\) distinct private primes cost \(\gg K\log(2+K)\) in log modulus. Jensen’s inequality gives the claimed lower scale for expected cost. This leaves open better deterministic grouping.

### Exact control

For \(H=9686=3^8+5^5\), the replay closes all **52 distinct** lower shifts. There are 24 after the guard \(126\bmod128\). Eight grouped rows leave exactly **106, 628, 634**, compared with an exact initial expectation of about **16.05**. Private primes \(67,71,79\) close those three. The resulting true witness is
\[
9686+331422541285873928229320064262^2
    +148044261484997121641478061442^2.
\]
The \(p=7\) control separately checks lower shifts \(2,26,82\), giving exactly \(6,1,0\) killing choices. Shift 26 can be killed at 7 only by using the zero endpoint remainder modulo \(49\). The full witness is a constructed target. All lower shifts are excluded uniformly on its final class, and the endpoint is realized on the square-coordinate subsequence.


### Replay

Run `python3 group92.py`. The exact normalized divisor expansion and complete lower-shift fixture are checked. The asymptotic bound concerns constructing a target with a prescribed first shift within a fixed admissible class, not finding a representation for an arbitrary fixed target.
