# A303656 audit · Wave 105

## #1471 · Exact finite H91 exclusion union

**Exactly 119,394,004,187 indices** in \(0\le k<10^{12}\) are excluded by at least one Gaussian-inert prime in the fixed panel through 65,000. Here the event is an odd valuation of the literal H91 determinant \(W(Z_k)=100Z_k^4+36Z_k^2+5\) at a panel prime. The panel has **3,257 primes**, of which **103** have root addresses. The maximum number of obstructing components is **8**, uniquely attained at \(k=648098657296\). [Pinned #1471](https://github.com/Samsen879/a303656/tree/cc6181ade68fb9237674a7408a985adf3510f2aa/analysis/h91-exact-finite-panel-union-cover)

These are finite counts on the original frozen progression. They give no bound for primes beyond 65,000 or an eventual index-density statement. Survival through the panel leaves the integer \(+25\) question open.

### Dependencies and terminal cylinders

Both frozen #1471 replays executed the pinned #1463 and #1466 inputs. Their dependency stdout prefix matched the pinned #1466 transcript byte for byte. The #1463 evaluator is byte-identical to the original #1400 input. The independent implementation reconstructed \(R,M\) from #213, recovered the actual order \(T_p\) by prime-factor reduction of \(p-(10/p)\), and scanned each orbit in the \(\sqrt{10}\) model with the polynomial \(2500W=(r-1)^2+180(r-1)+12500\) in the doubled real trace \(r\). This yielded all 221 roots and the same first-lift hash. [Pinned #1463](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window) · [Pinned #1466](https://github.com/Samsen879/a303656/tree/9959032c076ba07d869c5467e8a0f8cfc20c8b8c/analysis/h91-component-third-moment-exclusion-window) · [Pinned #1400 evaluator](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

At a root address the independent discrete forward carry gave one next digit at every reached depth. Each positive-negative cylinder pair detects one odd valuation stratum. The first omitted prefixes were outside the integer window at depths \(2,3,4\) for 130, 82 and 9 root addresses, respectively. Thus the finite sum of **624 prime-level signed terms** is exact, with zero unresolved mass. The terminal ledger hash and all five split/nonsplit weighted totals from #1463 were reproduced.

The prime graph joins \(p,q\) when \(\gcd(pT_p,qT_q)>1\). The independently regenerated **92 components** have coprime supports across components. Within each component, \(U_C=1-\prod_{p\in C}(1-B_p)\) is the exact union indicator. Signed CRT multiplication and deletion of empty-window intersections give **558 signed terms**, at most 21 in one component, and reproduce the pinned component ledger hash. The same enumeration recovered 59,156 nonempty cross-component pair terms and the first three moments. Here \(t(k)=\sum_C U_C(k)\).

| Moment | Exact integer value |
|---|---:|
| \(S_1=\sum_k t(k)\) | 126,540,713,949 |
| \(S_2=\sum_k\binom{t(k)}2\) | 7,408,503,009 |
| \(S_3=\sum_k\binom{t(k)}3\) | 268,463,815 |
| \(S_4=\sum_k\binom{t(k)}4\) | **6,797,767** |

### Two complete fourth-order routes

**Signed calculation.** The frozen Python run and independent C++ CRT run each computed \(S_4=6797767\). For a canonical class \(a\bmod m\), there is a single point in the window exactly when \(a<H\le a+m\), \(H=10^{12}\). A signed pair singleton contributes its coefficient times \(\binom{h}{2}\) for the number \(h\) of later obstructing components at that point. A signed triple singleton contributes its coefficient times the later obstruction count. Only a live triple with multiple points reaches a fourth CRT join. The independent run reproduced **10,975 pair singletons, 377,551 triple singletons and 1,184,337 multi-point triples** in the fourth-order loop. All signed intercomponent inverses exist by disjoint prime-power supports. In the independent code only classes of modulus less than \(H\) need a nonsingleton merge, with intermediate modulus bounded by \(H^2\), handled by 128-bit arithmetic.

**Positive root cover.** If \(t(k)\ge4\), choose four obstructing components in increasing order. Each supplies an actual prime root address hit by \(k\), so that four-root CRT intersection contains \(k\). The frozen pair-pair algorithm and the independent nested CRT traversal both covered every such choice. Pruning when a partial canonical residue is at least \(H\) is valid because every subsequent intersection is contained in that progression. Counting occurrences before deduplication gave **6,809,847**, and sorting and deduplicating gave **6,308,807** distinct indices and the same SHA-256. Some covered points have \(t<4\) because a root address is necessary and valuation parity decides actual obstruction. Conversely, every point outside the cover has \(t\le3\).

The independent positive pass saw 1,885,052 singleton CRT classes and 597,432 multi-point classes before enumerating their points. The largest actual period is **32,033**, so \(32033^4=1052908071417121921<2^{63}\). This bounds the original NumPy CRT products and their canonical residues. The pair-level inverse products and inner multipliers are also bounded by powers of this period. The count \(\lfloor(H-1-a)/m\rfloor+1\) is valid for \(a<H\), including endpoints and singleton classes.

### Exact histogram and direct witness

The positive cover supplied all the \(t\ge4\) counts. Substitution in the first three moments, then \(S_0=H\), reconstructs all of the lower counts.

| \(t\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Indices | 880605995813 | 112502542419 | 6642635569 | 242526031 | 6180347 | 118039 | 1759 | 22 | 1 |

At \(k=648098657296\), the audit recomputed the literal \(\sqrt{250}\) Pell coordinates at every panel prime, raising the precision until the first nonzero determinant digit. The odd valuations are precisely one at **823, 3547, 6163, 15139, 23059, 45307, 53359 and 62639**, in eight distinct components. Exact residues mod \(p^2\) are in `window-ledger.json`. No covered point exceeds \(t=8\), and none outside can reach 4, proving the exact global maximum on this finite window.

The third inclusion–exclusion sum is 119,400,674,755. Its excess over the exact union is \(\sum_{t\ge4}\binom{t-1}{3}N_t=6670568\), giving **119,394,004,187**. The independent residue shortest-path calculation also verified the sharp moment-only interval **[119393876988, 119397275863]**. The lower endpoint uses only \(t=4\) for \(S_4\); for the upper endpoint the minimum cost of \(2D-S_4\) in residue 67 mod 70 is 17. Both extremizers have nonnegative lower counts after triangular substitution.

## Retained priority and replay

The priority #367, #356, #693 and #765–774 evidence retains its earlier scope. The separate #1464 true-integer window limsup caps are still \(224883760290295/10^{18}\) overall and \(227576254883171/10^{18}\) for each fixed mod-216 slice.

Run `python3 -I -B check.py` to check source pins, receipt hashes and exact ledger arithmetic. Add `--full` to rerun the three archived jobs, including the approximately 99-second signed Python replay. The positive frozen replay needs NumPy, and the independent replay needs a C++17 compiler with 128-bit integers. Files and receipts stayed local.
