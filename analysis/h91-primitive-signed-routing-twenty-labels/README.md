# Route primitive H91 sector-9 rows without expanding the full period

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The exact finite result covers the 20 stated order labels at the frozen origin. The older 12-label component has uniform-in-origin unit certificates; the extra signed diagonal controls are frozen-origin, not automatically uniform over origins. No whole G_9, H_B or tenth witness. Build with `g++ -std=c++17 -O2 replay.cpp -lgmpxx -lgmp -o replay`, and run `./replay`.

### Propagation rule

For a known primitive row norm $M_r=\operatorname{Norm}(\Psi_{3r})$, compute $B_r=\gcd(M_r,V_C)$, where $V_m=T_{3gm}+1$. Every $p\mid B_r$ has a unique physical cofactor $s$ with order $9s$, and $p\mid V_d$ exactly when $s\mid d$. For each $q^a\Vert C$, the first hit among $V_{C/q^a},\ldots,V_C$ determines $v_q(s)$. Saturated gcds split the row into exact physical and signed buckets without factoring $B_r$. A balanced tree shares the complement powers, using $O(\log g+\log C(1+\log k))$ modular Dickson steps for the probes, where $k$ is the number of distinct primes dividing $C$.

The **native contribution is the diagonal bucket** $s=r$, intersected with $F(T_E)$. At an actual hit $T_{3E}$ has reciprocal order $3s$, so the matching primitive factor vanishes to the full native depth. Distinct diagonal labels have disjoint physical prime support, which lets their certified contributions compose exactly.

The literal test covered all $r\mid11803=11\cdot29\cdot37$, plus $r=167$. The whole-row period gcds were units except $B_{167}=189377$ and $B_{1073}=173827$. Both routed to their own plus diagonals and were rejected by the frozen phase. The router also retained $163^2$ in an actual period-only control, where an ordinary gcd with the deletion probe would have kept only $163$.

A further uniform pruning rule applies to the minus period. An inert minus prime must satisfy $p\equiv127\pmod{256}$, which forces $(5/p)=-1$. Its physical cofactor therefore cannot contain $5$, since that would require $p\equiv-1\pmod5$. The actual minus-period controls $1378943$ and $5702401$ verify the inert and split branches respectively. The split control has cofactor $5$. Both are period controls.

The routing rule still requires an initial primitive row modulus. It gives neither a uniform small bound on those moduli nor a full $G_9$ computation. The original nine positives, 47 negative gates, and $e=73$ replayed unchanged.


**The inert-minus part of the raw sector-9 envelope has a single spectral label per prime.** This gives an exact gcd propagation rule on that signed part. It also extends the cofactor obstruction to $11$ on the raw diagonal. The inline GMP checker below passed the prior 20-label union, the $173827$ join control, and preservation of the saturated $163^2$ bucket. Full $G_9$ and $H_B$ remain unresolved.

## Inert-minus exclusion and propagation

Let $p\mid V_C^-=2X_{3L}-1$ with $(10/p)=-1$, and write its physical order as $9r_p$. The native period forces $p\equiv127\pmod{256}$, so $(5/p)=-1$. In particular $5\nmid r_p$.

The raw spectral row $M_r=\operatorname{Norm}(\Psi_{3r}(U))$ can also be read as the norm of $\Psi_{9r}(T)$ in the original $F$-ring, by $\Psi_{3r}(D_3(T))=\Psi_{9r}(T)$. Here $p\nmid C$, since the exact check $\gcd(C,V_C)=163$ leaves only a plus-period prime.

- **No raw spectral label contains $5$.** A reciprocal root of a trace root of $F$ has order dividing $p^2-1$ or $p^2+1$. An eligible order $9r$ must divide $p^2-1$, since $3\nmid p^2+1$. But $p\equiv\pm2\pmod5$ makes $p^2-1$ prime to $5$.
- **At most one raw spectral label occurs.** If $F$ is irreducible, its two conjugate roots have the same reciprocal order. If $F$ splits, an eligible reciprocal root of odd order $9r$ must lie in the inert torus, because $p\equiv-1\pmod9$. Choose its square root $z$ inside its own odd-order subgroup. Then $T-2=(z-z^{-1})^2$ is a nonsquare in $\mathbb F_p$. The two values of $T-2$ have product $F(2)=50000$, also a nonsquare. Exactly one of the two trace roots can therefore contribute.
- **If $11\mid r_p$, all spectral rows $r\mid r_p$ are excluded.** The native order gives $p\equiv-1\pmod{11}$, so $(-11/p)=-1$ and $F$ is irreducible. A spectral order dividing $p+1$ would have its trace in $\mathbb F_p$. Any contributing row must therefore contain an odd prime of $p-1$ absent from $r_p$. This excludes the raw diagonal before any origin read.

Consequently each contributing prime has one trigger $\ell_p=\operatorname{lcm}(r_p,r)$, with fixed depth once $\ell_p\mid m$ by LTE. If $A_m^{I}$ is the inert-minus part of the raw envelope, then for all $m,n\mid C$,
$
\boxed{\gcd(A_m^{I},A_n^{I})=A_{\gcd(m,n)}^{I}.}
$
This is an intersection rule. A join can still introduce a trigger absent from either input.

Two actual depth-one minus-period controls delimit the result. At $1254527$, the physical order is $99$, so the $11$-obstruction is spectral. In fact every raw row is absent at this prime. The maximal spectral cofactor is $\gcd(C,p^2-1)=985699$, and the norm of $D_{3\cdot985699}(T)+1$ is $870149\bmod p$. At $1067903$, the physical order is $927$. The trace root $490621$ passes both quadratic signs, but has reciprocal order $29664=32\cdot927$. Thus the signs alone cannot certify odd spectral order.

## Self-contained replay

Compile with `g++ -std=c++17 -O2 check.cpp -lgmpxx -lgmp -o check` and run `./check`. The code checks the four labels inherited from $55367$, the eight added primitive rows, and the nine whole-period rows with one overlap. It uses ordinary gcd and then saturation on the same $163^2\cdot173827$ fixture to verify the difference in depth.


Dependencies: #2400, #2403, #2420, #2438.
