# An all-target certificate for the complementary local panel

Use phase exponents `c=c0+2i`, `d=d0+18j`, where `c0=0,1` and `0<=d0<18`, and `i,j` are nonnegative integers. For each prime `p>=5` the modulus is `p` if inert and `p²` if split. The second summand at 5 is the constant 0 modulo 25 for d>=2; in fact row 5 is in the omitted wing because ord_25(9)=10. Let a,b be the orders of 9 and 5^18 on the respective unit axes, with period one for a constant axis. Define L as the largest prime divisor of lcm(a,b), or 1 if both orders are one. Take the rows with p<=5,000,000 and p>=L².

**Exact finite statement.** For each of the 36 phases and every independent assignment of one forbidden target residue per selected row, there exists a single pair (i,j) such that 3^(c0+2i)+5^(d0+18j) avoids every forbidden residue. This does not assert avoidance jointly with any row from the omitted p<L² wing. Nor does it assert two-square representability or any pointwise result for the original conjecture.

## Proof and verifier

1. Compute actual row periods. A unit's order modulo p² is its order modulo p or p times that order. The former case holds exactly when its (p-1)st power is 1 modulo p²: the quotient (p-1)/ord_p is prime to p. If either order lifts, L=p and the row is outside this panel. The verifier uses BigInt for the lifted test. It checks that no split row survives selection at these cutoffs. All other products in the verifier are integers below 2^53.
2. For one axis at a prime q, consider the top remaining q-power digit of its common period. If k<q rows read this digit, remove them. Once the other rows are satisfied, vary that digit keeping all other digits fixed. The k rows each forbid at most one choice because their values in that axis are distinct along the q digit; untouched rows do not read it. Thus a solution after the removal extends back. For an entire round, fix the top positions and original reader lists, process them sequentially, and drop their surviving members only. Earlier removals only shrink subsequent lists. Reverse this operation history to restore all rows. All congruence choices can be represented by nonnegative exponents.
3. With i and j uniform on the reduced panel's full CRT periods, a row forbids mass at most 1/max(a,b), whatever its target. At p<=6000 use the exact maximum bin of the sum of the two actual cosets instead. Divide by ab. Round each probability upward to an integer budget in units of 10^-9 before summing. For the histogram, scale by 3^-c0 and put s=5^d0/3^c0. The invariant key is s^lcm(a,b): equality means the ratio is in H_a H_b, so scaling the entire sum by a member of H_a and reparametrizing H_b merely permutes the histogram bins. The literal verifier scans all residues, using membership queries on the second coset.
4. At five million the coarse sum for the reduced core is 1,081,137,075 units. The smallest exact saving is 83,979,532, attained for phase (1,0). The resulting union bound is 997,157,543 units. Every phase and every vector on the core therefore leave mass at least 2,842,457/10^9. Reverse the removals. The mass statement is only for the core; the restored panel statement is existence.

Run `node verify.js` with Node 18 or later; no dependencies. It checks the all-phase budget vector, histogram count, and removal counts, including these controls:

| prime cutoff | complementary rows | reduced rows | coarse upper budget (units) |
|---:|---:|---:|---:|
| 12,250 | 244 | 0 | 0 |
| 12,251 | 245 | 51 | 492,108,312 |
| 12,343 | 247 | 51 | 492,108,312 |
| 1,000,000 | 12,204 | 5,075 | 993,321,915 |
| 5,000,000 | 53,474 | 23,793 | 1,081,137,075 |

Related: [#190](https://github.com/Samsen879/a303656/pull/190) counts two fixed targets on the 51-row cutoff. This certificate is target-uniform on the complementary panel only.

An [independent Python replay and strictness control](INDEPENDENT.md) confirm the same certificate.
