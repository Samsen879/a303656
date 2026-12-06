# Exact prime-to-D order component on the native H91 complementary factor

Extends #2578. The complementary factor is not factored here; there is no posterior density claim.

**The remaining $K$ factor has a nontrivial clock coprime to the $15552907$ clock and to all five other known prime clocks.** This separation is certified without factoring the remaining factor. On one fixed prime fibre, all four residual Jacobi sign pairs occur at actual addresses that pass the old five Jacobi gates, the true $41$-adic square gate, and the local gate at $3803$.

### Exact separation of the clocks

Write $K=3pc$, with $p=15552907$ and $c$ the unresolved 227-bit factor. Let $H=(3+\sqrt{10})^{2L}$. The known prime periods, including $1901$ from the $3803$ gate, have least common multiple
$
D=13^2\cdot17\cdot23\cdot137\cdot19\cdot136429\cdot1901
=44609406249510973.
$
The norm-one group modulo $c$ has order at most $\sigma(c)\le c(1+\log c)<2^{235}$. For each prime $q\mid D$, let $E_q$ be the largest power of $q$ strictly below $2^{235}$. Put $E=\prod_{q\mid D}E_q$ and $U=H^E\bmod c$.

If $\operatorname{ord}_c(H)=ab$, where $a$ contains exactly the prime factors supported on $D$, then $a\mid E$ and $\operatorname{ord}_c(U)=b$, with $\gcd(b,D)=1$. Thus $U$ generates the **whole prime-to-$D$ component**. The exact check $\gcd(c,\operatorname{Re}U-1)=1$ proves that this component is nontrivial modulo every prime dividing $c$. Its numerical order remains unknown.

The true Chebyshev permutation $t\mapsto333444-5t\bmod2592151$ now lifts by CRT to the quotient $(t\bmod D,U^t)$. It acts on the $15552907$ address and fixes the other known prime addresses and $U^t$. The lift can still change the shared primary part of the full $c$-state.

### Actual controls on one fixed fibre

Put $S=E/E_{1901}$ and $t_0=4491+214S$. The following rows all have the old five signs $+++++$ and the original $F\bmod41^3=31\cdot41^2$.

| Address $t=t_0+kE$ | Residual pair at $c$ | Pair at $K$ |
|---:|:---:|:---:|
| $k=0$ | $--$ | $--$ |
| $k=52$ | $++$ | $++$ |
| $k=147$ | $-+$ | $-+$ |
| $k=202$ | $+-$ | $+-$ |

The pairs at $3$ and $15552907$ are $++$ throughout. The six residues of the original quartic at $79,677,5303,6301,15552907,3803$ are $52,640,4104,2151,12522779,898$ throughout, all nonzero squares. Each row recurs on a full congruence class after freezing the finite $AB$ and residual periods. The known prime fibre and old five signs therefore do not determine either residual sign. The posterior proportions remain uncomputed.

The fully passing row $k=0$ is a countercontrol for the original ordinate. Both $(F(1,1)/(a-b))$ and $(F(-1,1)/(a+b))$ are $-1$. The denominators are coprime, so they give **two distinct odd-valuation prime witnesses** where the original $F$ is a nonsquare unit. The isolated rational $w_1$ question remains open.



Replay: `python3 -I -B check.py`. The checker verifies all four genuine residual sign pairs in the same known-prime fibre and both true quartic obstruction signs at its passing point.
