**Two simultaneous block moves can cross the frozen-coordinate boundary, but they obey an exact phase law.** On the ten #2058 plus-boundary anchors, I found 977 height-and-head crossings that touch a frozen block. None passes even the base residue of either large row, \(956353\) or \(5301533\). Of those crossings, 338 pass all 42 inert conditions. The exclusion is for one simultaneous move on two distinct blocks from a pinned anchor. Longer paths and other plus divisors remain open.

### Exact two-coordinate separator

Fix the plus divisor \(d\), and write \(T=d^2+(S/d)^2\). Let \([a_-,a_+]\) be the exact integer height window for the minus divisor \(a\). Write \(\mathcal R\) for the continuous ratio between its endpoints. The original height bound gives \(\mathcal R<4\).

For a signed block move \(x=q^{\pm1}\), choose \(h_x\) in the required modulo-four class so that \(1\le\rho_x=x3^{-h_x}<81\). If the block is frozen, then
\[
\mathcal R<\rho_x<81/\mathcal R.
\]
Consequently, if a pair \(x,y\) touches a frozen block, its only possible physical ratio and phase are
\[
\frac{a'}a=\frac{\rho_x\rho_y}{81},
\qquad
k'=k-h_x-h_y-4.
\]
Indeed, \(\rho_x\rho_y\) is strictly between \(\mathcal R\) and \(81^2/\mathcal R\), so the neighboring phase choices are already outside the ratio window. After checking stock availability, the remaining test is **exactly** \(0<k'<N\) and
\[
\frac{81a_-}{a\rho_x}\le \rho_y\le\frac{81a_+}{a\rho_x}.
\]
Sorting the second moves by \(\rho_y\) makes this a two-boundary query.

The large-row gate can be applied to the same query. At \(p\mid A\), let \(u\) be the surviving unit factor of the anchored minus pair, and let \(\epsilon=1\) when it is \(a\), or \(-1\) when it is \(b=A/a\). The allowable second moves must satisfy
\[
\rho_y^2\equiv
\left((\pm2-T)u^{-2}\right)^\epsilon(81/\rho_x)^2\pmod p .
\]
Indexing the sorted second moves by this residue gives an exact modulus–height intersection. For each of the two large primes separately, every such query was empty on the ten anchors.

### A reachability law across the old components

Assign a positive frozen-block displacement \(-h_q-2\), and retain the previous unique physical displacement for each movable block. Use the negative displacement for a removal. Subtract the resulting linear form in the block exponents from the actual phase to obtain an extended address \(\Psi\).

- A movable single move or a two-frozen move preserves \(\Psi\).
- A feasible pair of movable moves also preserves it. Their normalized product is within \([\mathcal R^{-2},\mathcal R^2]\), and \(\mathcal R^3<81\) eliminates any alternative modulo-four lift.
- A mixed pair, with one frozen and one movable block, changes \(\Psi\) by exactly \(2\) or \(-2\). Thus a path between endpoints whose addresses differ by \(2j\) needs at least \(|j|\) mixed edges.

The 977 crossings consist of 691 two-frozen moves, of which 257 pass all inert checks, and 286 mixed moves, of which 81 pass all inert checks. The following literal controls were reconstructed from the original divisors and checked for ordinary height, both heads, both Gaussian products, seven physical rows and all 42 inert conditions. Block indices are zero-based.

| Anchor | Signed blocks | New phase | \(U\bmod2^{32}\) | Physical rows | Inert failures | \(\Delta\Psi\) |
|---|---|---:|---:|---|---|---:|
| `861144091` | \(27-,28-\) | 1583 | 4085224219 | \(73,29\) | None | 0 |
| `861144091` | \(12+,7+\) | 1466 | 1037596891 | \(29\) | None | \(+2\) |
| `861144091` | \(37-,41-\) | 1739 | 2678587675 | \(29\) | \((11,1),(11,5)\) | 0 |
| `1696183643` | \(19-,15-\) | 62 | 102884699 | \(29\) | None | \(-2\) |

### Offline replay

Run `python3 verify.py` from this directory. Pinned anchor reconstruction and evaluator are bundled; see #2127, #2098 and #2058.
