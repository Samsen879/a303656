# Build an all-depth conditional CRT filter for actual H91 valuations

The lifted-period obstruction extends to an **exact conditional CRT filter**. For the frozen H91 primes \(65267\) and \(20493839\), it gives an all-depth incompatibility and an exact finite-window count. I reran the pinned protection verifier for the nine known positives, all 47 negatives, and \(e=73\). The new calculation produces no tenth integer witness.

### Conditional CRT filter

Write \(V(t)=W(Z_{E+St})\), where \(W(Z)=100Z^4+36Z^2+5\). Fix finitely many distinct odd primes \(p_i\). For each prime, verify an undoubled Pell period \(d_i\) by checking \(\gamma^{S d_i}\equiv1\bmod p_i\), and find the complete set of root classes \(r\bmod d_i\). On each root class to which the theorem is applied, require
\[
s_{i,r}=\frac{V(r+d_i)-V(r)}{p_i}\not\equiv0\pmod{p_i}.
\]
Then there is a unique \(\xi_{i,r}\in\mathbb Z_{p_i}\) such that
\[
v_{p_i}\bigl(V(r+d_i j)\bigr)=1+v_{p_i}(j-\xi_{i,r}).
\]

To prove this, write \(\gamma^{S d_i}=1+p_i A\bmod p_i^2\). If \(j-j'=p_i^b u\) with \(p_i\nmid u\), the binomial expansion gives
\[
(\gamma^{S d_i})^{j-j'}=1+p_i^{b+1}uA\bmod p_i^{b+2}.
\]
The Pell coordinates throughout the branch agree modulo \(p_i\). Applying the first derivative of the original \(W\) therefore gives
\[
\frac{V(r+d_i j)-V(r+d_i j')}{p_i^{b+1}}\equiv u s_{i,r}\pmod{p_i}.
\]
Distinct next digits have distinct images, which gives the unique center and the valuation formula by successive lifting.

Now condition on \(t=a\bmod L\), where \(L\) is any multiple of all the \(d_i\). A nonroot base class has valuation zero. On a root class set \(j_0=(a-r)/d_i\) and \(h_i=v_{p_i}(L/d_i)\).

- If \(j_0\) misses \(\xi_{i,r}\bmod p_i^{h_i}\), the valuation is fixed at \(1+v_{p_i}(j_0-\xi_{i,r})\).
- If it matches, the remaining valuation has the law \(1+h_i+K_i\), with \(\Pr(K_i=k)=(p_i-1)/p_i^{k+1}\).

The remaining \(K_i\) are independent **within that fixed base class**. Indeed, on writing \(t=a+Ls\), the residual conditions are congruences on \(s\) at distinct prime powers. Finite CRT proves the truncated formulas, and the uncounted mass with \(K_i\ge B\) is at most \(\sum_i p_i^{-B}\). This gives natural densities for the finite panel. The same evaluator can impose an exact valuation instead of parity. For example, a two-square \(V(t)\) with squarefree kernel \(V(t)/m^2\) requires \(v_{p_i}(V(t))=2v_{p_i}(m)\) at every \(p_i\equiv3\bmod4\).

### Frozen H91 application

Let \(p=65267\) and \(q=20493839\). The verified periods and complete base roots are

| Prime | Period | Root addresses |
|---|---:|---|
| \(p\) | \(D=32633\) | \(8118,24010\) |
| \(q\) | \(F=10246919=157p\) | \(2925984,4478217\) |

The two \(p^2\)-root classes project modulo \(p\) to \(\{43679,50618\}\). The two \(q\)-root classes project to \(\{40061,54236\}\). All four branches have unit divided slope. Since \(D\) is coprime to \(Fq\), for every \(i,j\ge1\),
\[
\operatorname{dens}\{v_p(V)\ge i,\ v_q(V)\ge j\}
=
\begin{cases}
4/(DFq^{j-1}), & i=1,\\
0, & i\ge2.
\end{cases}
\]
In particular, **at every positive exact \(q\)-valuation**, the two \(p\)-root addresses have \(p\)-valuation exactly one. A candidate with \(q\mid m\) must avoid both entire \(p\)-root addresses. A candidate with \(pq\mid m\) is impossible on the frozen orbit.

With \(a=2/D,\ b=2/F,\ w_p=p/(p+1),\ w_q=q/(q+1)\), the density passing both parity tests is
\[
1-aw_p-bw_q+ab w_q
=\frac{18635283603070306597349}{18636429405846950618760}.
\]
The independent product of the two unconditional pass rates is smaller by \(ab w_q/(p+1)\). For the finite window \(0\le t<10^{18}\), exact cylinder counts give **\(999938518116765191\)** passes of these two tests.

The following controls have the same exact \(q^2\) carry, \(V/q^2\equiv13841146\bmod q\), and opposite \(p\)-parity.

| Frozen parameter \(t\) | \(v_p(V)\) | \(v_q(V)\) |
|---:|---:|---:|
| \(146563283902348\) | 0 | 2 |
| \(16590685308084518545665493\) | 1 | 2 |


### Replay

Run `python3 -I -B replay.py protected.py`. Unit divided slopes give exact p-adic centers, with independence only after fixing the true common base class. Exact two-prime finite count at 10^18 and opposite native parity controls replayed, as did protected 9/47/e73. Not a full two-square count or tenth positive.
