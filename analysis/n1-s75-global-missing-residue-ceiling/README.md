A missing set of size \(m\) transports exactly \(m/[p^2(p-m)]\) of the retained weighted energy. A large set can improve on the one-hole \(p^{-3}\) scale. But for the tested N1 allocation, **all globally missing-residue contrasts together contribute less than \(9\times10^{-17}\)**. This ceiling allows every retained cofactor of \(q\) and every squarefree combination of outer primes in the fixed projection range. It is below the \(4.704\times10^{-16}\) refund needed by that allocation. At one explicitly certified omitted prime, the literal prefixes omit exactly one residue for every \(X\) in the required half-line.

### Exact transport for a missing set

Let \(B_p\subset\mathbb F_p\) be the set of residues missed by the literal labels, \(m=|B_p|\), and \(z_p={\bf1}_{B_p}-m/p\). Take an outer prime \(p\nmid q\). For any retained projection layer \(V\), let \(V_p\) denote its extension with primitive \(p\)-coordinate. On every \(u\in B_p\), the centered norm kernel has the same value for every label. Thus, with all retained target coordinates fixed,
\[
V_p(u)=-\frac{\chi_p(-1)}{p}V,\qquad \mathbb E_u V_p(u)=0.
\]
Because \(\|z_p\|_2^2=(m/p)(1-m/p)\), projection onto \(z_p\) has exactly the weighted energy
\[
a_p\langle bV^2\rangle,\qquad a_p=\frac{m}{p^2(p-m)}.
\]
The same identity holds with any subset of the missing residues. The coefficient increases with \(m\), so using the entire missing set is optimal within this class. For example, \(m\asymp p^\gamma\) with \(0<\gamma<1\) gives a gain of order \(p^\gamma\) over a single hole. Tensoring the contrasts over distinct outer primes multiplies the factors \(a_p\). These identities keep the original \(b=1-t^2/T^2\) and the shared literal labels. The orthogonality is on the target coordinates.

### Ceiling for the whole missing-set calculation

Let \(\rho_X(p)\) be the collision probability of the actual finite label multiset modulo \(p\). Cauchy–Schwarz on its support gives \(\rho_X(p)\ge1/(p-m)\), hence
\[
a_p\le\frac{\rho_X(p)-1/p}{p}.
\]
Now keep \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), and \(T_0=2^{2^{68}}\). Uniformly for all real \(X\ge2^{2^{75}}\),
\[
\sum_{Z<p\le T_0}\frac{\rho_X(p)}p
\le S<9.866\times10^{-18}.
\]

For \(p\le(\log X)^2\), use the complete-orbit estimate \(\sum_{p>Z}\rho(p)/p<14Z^{-3/4}/\log Z+2/Z\), then replace \(\rho(p)\) by the literal finite-prefix bound \((101/100)\rho(p)+101\cdot50/(9\log X)\). For larger primes, a nonzero literal label difference \(h\) contributes at most \(1/\log X\) by counting the prime divisors of \(|h|\le X/2\). Equal numerical labels, including repeated values from distinct exponent pairs, have probability at most \(3/(L_3L_5)\). They cost at most \(3\cdot2^{68}/(L_3L_5)\) in the truncated reciprocal sum. The complete-orbit and finite-prefix inputs are in `agent_tail/ENERGY_COMPLETE_TAIL.md` in the replay archive attached to [#2138](https://github.com/Samsen879/a303656/pull/2138).

All retained layers can be included since their weighted energies sum to \(\langle bJ_q^2\rangle\le\|J_q\|_2^2<9\). Summing over every nonempty squarefree outer-prime set gives at most
\[
9\left[\prod_{Z<p\le T_0}(1+a_p)-1\right]
\le \frac{9S}{1-S}
<9\times10^{-17}.
\]
This already grants the contrasts free physical endpoint transfer. The ceiling is for contrasts from **global** absences. A residue that is absent only after fixing a retained target cell, or a joint omission invisible in the individual prime marginals, can supply a different contrast.

### Exact one-hole obstruction

Take
\[
p=12396212017532818687319=Z+1367.
\]
Both \(3\) and \(5\) have order \((p-1)/2\), and both literal prefix lengths exceed that order throughout \(X\ge2^{2^{75}}\). Their residue sets are therefore the full nonzero squares. Since \(p\equiv3\bmod4\), zero is absent. Every nonzero target has \(p+1\) ordered square representations modulo \(p\), of which at most four use a zero coordinate. Thus every nonzero target is occupied, and the exact transport factor is \(1/[p^2(p-1)]\). Even with the full retained profile, the contrast at this prime contributes less than \(4.725\times10^{-66}\).



Run `python3 verify.py` for the standalone exact arithmetic replay.
