# Trace resultants for dual-offset Pell gates

**A shared prime now has an exact trace test and a stronger lift test.** For frozen tame orders $d\le5$, no inert prime $p>5$ can hit both offsets, even at different indices. More generally, a uniformly passing progression cannot retain simple roots of both offsets at one ordinary prime if its induced tame order is at most five. I tested the four primes selected by the tame test. None vetoes $k=205$, whose norm status remains open.

### Trace intersection and the higher-digit restriction

Put $W=\beta^{4(R+Mk)}$ and $V=W+W^{-1}=2+1000Z^2$. The two offset polynomials become
$
2000(t_H+8)=(V+178)^2-16400,\qquad
2000(t_H+9)=(V+58)(V+298).
$
Let $\Psi_0=2,\ \Psi_1=X,\ \Psi_{j+1}=X\Psi_j-\Psi_{j-1}$, so $\Psi_d(W+W^{-1})=W^d+W^{-d}$. This is the parameter-one Dickson recurrence. [Dickson recurrence](https://doi.org/10.1016/j.ffa.2014.08.002)

For $p>5$, let $d=\operatorname{ord}(\beta^{4M}\bmod p)$ in the norm-one group, of order $p-(10/p)$. A trace $v$ of either offset occurs on the frozen orbit **if and only if**:

1. $v$ satisfies its offset polynomial.
2. $v^2-4=0\bmod p$ or $(v^2-4/p)=(10/p)$, so $W^2-vW+1$ has a root in the norm-one group.
3. $\Psi_d(v)=\operatorname{Tr}(\beta^{4Rd})\bmod p$.

For sufficiency, the two roots with trace $v$ are reciprocals. Their $d$-th powers have the prescribed trace, so one equals $\beta^{4Rd}$. Its ratio with $\beta^{4R}$ lies in the unique subgroup of order $d$.

In particular, a shared prime must divide at least one integer
$
R_{d,c}=N_{\mathbb Q(\sqrt{41})/\mathbb Q}
\bigl(\Psi_d(-178+20\sqrt{41})-\Psi_d(c)\bigr),
\qquad c\in\{-58,-298\}.
$
There is a higher-precision restriction. If the two offsets vanish modulo $p^a$ at indices congruent modulo $p^{a-1}$, then **$p^a\mid R_{d,c}$**. Indeed, $\beta^{4Md}\equiv1\bmod p$, so the two $d$-th powers agree modulo $p^a$. Their traces then agree to that precision. At the offset-9 root the corresponding $c$ is determined modulo $p^a$, since the two linear factors differ by the unit $240$.

The complete factor certificates for $d=1,\dots,5$ leave the following inert primes after requiring $d\mid p-(10/p)$.

| $d$ | Eligible primes | Actual frozen orders at those primes |
|---:|---|---|
| 1 | — | — |
| 2 | 307 | 1 |
| 3 | 1847, 14699 | 1, 7 |
| 4 | 23 | 1 |
| 5 | — | — |

Every prime above $5$ in the two resultants for each of these orders has exponent one. Thus the lift restriction also applies to a **subprogression** $k=a+Ln$ with induced order $d'=d/\gcd(L,d)\le5$. If it reaches a simple root and passes uniformly at an ordinary prime, it needs $p^2\mid L$. Otherwise the induced root parameter either stays at valuation one or visits both parity shells. If it reaches simple roots of both offsets, the two $d'$-th powers then agree modulo $p^2$, forcing $p^2\mid R_{d',c}$, which the factor certificates exclude.

### Exact controls

- **Tame compatibility alone can occur.** In the local norm-one group at $14699$, the pairs $(4761,7126)$ and $(14670,7735)$ give offset-8 and offset-9 traces and have the same cube $(5424,10274)$. Their canonical root lifts have $14700$-th powers $(1,18226760)$ and $(1,174727013)\bmod14699^2$. Thus the tame coset can contain both roots while the first lift digits are incompatible. This is a finite-field control. The actual frozen order at this prime is seven.
- **Two actual gates already require branch separation.** At $9887$, the two lifted branches require $k\equiv5094,38\bmod9887$, respectively. At $77171$, they require $k\equiv61906,42985\bmod77171$. A uniformly passing affine progression must therefore have $103\mid L$ and $\gcd(6431,L)>1$, even if it includes the respective $p^2$ factors.
- **The least survivor remains unresolved.** Testing $k=205$ at the four primes in the table gives units for both offsets. No wider prime search was used.


Run `python3 -B replay.py`. The resultant test screens shared roots on stated orders only; neither it nor passage through the seven prior gates settles normhood at k=205.
