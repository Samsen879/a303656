# A303656 independent audit · Wave 144

## #1690 · Tenth rational reduced degree excluded

**Verified.** This concerns actual rational reduced Mumford representatives of the fixed Kummer class \(s_*=[-F_0/d]\), where \(F=Jg\), \(F_0=F(0)\) and the curve is \(y^2=-dF\). In the odd-degree chart \(x=-F_0/d\), the point \(d=0\) is the basepoint and the original infinities form a removable conjugate pair. The only possible branch factor in the support of degree ten is \(J\) of degree six, since the other rational branch degree is 27.

### Unified sign and the whole mod-4 algebra

For a monic near factor \(U\) of degree \(m\), write \(q=UH\) and \(\ell=F/(d-\rho_0)\). The root-product formula is
\[
\operatorname{Nm}_{U}(-dF)=(-1)^m U(0)U(\rho_0)\operatorname{Nm}_{U}(\ell).
\]
The signs in the products of \(d\) and \(d-\rho_0\) cancel, leaving the factor from the curve. At even support degree, dividing the norm by \(-F_0\rho_0 q(\rho_0)/q(0)\) gives \((-1)^m\ell(0)\operatorname{Nm}_U(\ell)H(0)/H(\rho_0)\) up to squares, since \(-F_0\rho_0=\rho_0^2\ell(0)\). At odd support degree the divisor comparison is \(-q(\rho_0)/q(0)\), giving \((-1)^{m+1}\operatorname{Nm}_U(\ell)H(0)/H(\rho_0)\). If the first odd coefficient is at \(m\) and \(d^m\mid q\bmod4\), Hensel factorization gives \(U=d^m\bmod4\). The norm of \(\ell\) modulo 4 is then its triangular multiplication determinant \(\ell(0)^m\), and \(H(0)/H(\rho_0)=1\bmod4\). Both formulas yield 3 mod 4 when the support and near-group degrees have opposite parity. This gives the corrected octic and unchanged nonic tests already checked in Wave 143. At the far branch, the signs from the negative linear factor and the root product cancel. [Hensel factorization](https://stacks.math.columbia.edu/tag/03QD)

A primitive decic evaluates to a unit in the degree-19 unramified component, so \(v_2(q(0))\) is even. Normalize \(q(0)=2^c\). The degree-eight component can be zero modulo 2, and its square root is then zero modulo 2 and has square zero modulo 4. The independent enumeration inverts binary Frobenius over the whole product ring, checking all 2047 masks for \(dq\) with zero constant. Seven nonzero masks hit the degree-eight factor, and none survives. There is no normalized constant-one type and there are 34 normalized constant-zero types. The 16 octic rows are also recovered as a subtable.

### Exhaustive decic outcomes

| Branch | Types | Obstruction |
|---|---:|---|
| First odd coefficient linear | 16 | At \(c=2\), the direct Kummer valuation is odd. At larger \(c\), the simple near root has normalized unit 1 or 5, while an ordinate requires 7 at \(c=4\) or 3 thereafter. |
| Last odd coefficient in degree nine, among the other types | 8 | Write the leading coefficient as \(2^s h\). The degree-nine coefficient is 3 mod 4 and the degree-eight coefficient even, so the simple far root has the same normalized equation as in the corrected octic analysis. |
| Cubic disks | 3 | Each type contains both cubic factors modulo 4, and either disk prevents an ordinate. |
| Odd near group | 7 | The unified opposite-parity norm ratio is 3 mod 4. |

The far cases cover all \(s\ge2\). At 2, the curve forces \(h=B\bmod8\), while the branch test requires \(h=1\). At 3, curve valuation is odd. At 4, retaining the actual root difference gives the ratio class \(-3B\), either 3 or 7 mod 8. At 5, the far branch Kummer unit \(3(B-2h)\) is 3 mod 4. At 6 and higher the curve units are 3 and 7. These comparisons use the reciprocal octic mechanism with the decic exponent changed by an even power in the square class. With unbranched rational support the simple far root cannot coincide with the sextic branch root.

The cubic factors \((1,3,2,1)\), \((3,0,1,1)\) divide all three exceptional rows modulo 4. Their mod-2 polynomials are irreducible, so these disks survive in any actual lift. In the two cubic quotient rings the independent exhaustive search over binary roots gives respectively \((1,0,0)\) and \((2,3,2)\) as the forced squares, whereas the two curve values are \((1,2,2)\) and \((0,3,2)\).

When \(J\) is in the branch support, subtracting its complete two-torsion class leaves a quartic. The comparison on the \(g\) component is by the multiplier \(-[J(0)/4]dJ\) modulo 4. Both remaining degrees there are larger than the quartic, and \(J\) is a unit. The valuation parity is still even and all 496 primitive normalized inputs fail. This avoids evaluating a nonbranch formula on the roots of \(J\).

With the lower-degree audits, a rational trace, if it exists, has reduced degree **11–16**. The #1655 unrestricted dyadic image was replayed and its depth sequence and divisor digest match. Selmer membership, global realization, and literal \(C\) remain open. [Pinned #1690 proof](https://github.com/Samsen879/a303656/blob/fd0887dec2c32414dd7c9dcfd9f5e44b4fd2fd30/analysis/analysis/genus16-decic-kummer-exclusion/README.md)

## #1691 · Batch ancestor reduction and the ten-row exclusion

Take the largest remaining ordinary \(q\), with all earlier remaining ordinary gates insensitive to the two \(q\)-adic exponent coordinates. A specified avoidance row \(r\) reads those coordinates exactly when one of its orders contains \(q\). With no such reader, fixing the other coordinates leaves positive passage at the ordinary gate. At least one axis lifts at depth one, which gives positive conditional mass even on the root class. With \(0<|B_q|<q\), replace its reader rows by avoidance at \(q\). For any external address satisfying this stronger replacement, the ordinary gate at \(q\) now passes for every private lift. Each original reader hits its forbidden class with probability at most \(1/q\): varying the corresponding axis through a fresh digit gives \(q\) distinct residues, even if more digits are free. The union bound gives joint extension mass at least \(1-|B_q|/q>0\). Other retained rows remain fixed. This is a sufficient lifting implication, and does not assert equality of the supports before and after the batch replacement.

Start by specifying avoidance at all active simultaneous Wieferich primes and at active 7 and 11. With at most ten simultaneous rows this gives at most 12 specified rows, and every remaining ordinary prime is at least 19. Each step replaces at least one row by one row, or simply drops a gate with no reader. Thus the batch size remains strictly below \(q\). The terminal capacity bound is \(2/9+3/25+1/15+9(5/81)=217/225\). The three exceptions each can occur at most once, and the other capacities are at most \(5/81\). Independent factoring of \(9^d-1\) at the small odd orders and exact two-axis counts reproduce all six small-order capacities. Larger orders give the required maximum atom bound by fixing the other axis.

With at most nine earlier active simultaneous rows, adding avoidance of **any prescribed** current mod-\(p\) class still starts with at most 12 rows. The old posterior therefore has at least two support points and cannot extinguish there. Thus a first finite extinction requires at least the eleventh active simultaneous row. Combining this positive finite-panel result with #1684 yields almost-sure positivity **for each fixed zero array having at most ten such active rows along the entire path**. The proof covers arbitrarily many ordinary gates and every finite target address. It leaves the unrestricted eleven-or-more case and the true integer zero rate open.

The native \(7,43,431,947\) CRT-cycle check independently found the two forbidden addresses \(k=0,1\) on a common 43-address fiber, with 41 remaining as in the exact batch bound. [Pinned #1691 proof](https://github.com/Samsen879/a303656/blob/01d29ebb02c095a59d8d868257895d7cca05dd7d/analysis/analysis/native-batch-ancestor-no-extinction-ten/README.md)

## #1692 · Actual rank-two control and separate local CRT

Independent exact Gaussian arithmetic reconstructs the integer points, shows the displacement coefficient matrix has rank two, and checks two original-label norm identities and strict ordinary height. Its \(U\bmod2^{32}=514742161\), with heads \(U\bmod3=0,\ U\bmod64=17\). The frozen replay confirms no complete Fano row and the specified inert failures. This is the genuine geometric control.

For the distinct \(r=104,\ s=153\) construction, write \(\Xi=B/s-iA/r=f\bar g\). Expanding \(2Z=(ir-s)g+f\) cancels the \(-2(A+B)=-2b^2\) cross term against the \(2b^2\) in \(2U\), verifying the scalar identity. On the pinned CRT representative the audit recomputes all seven rows at \(p^2\), six inert checks, and both heads from that identity. The minimal nonnegative representative fails \(N(g)\mid N(\Xi)\), and direct Gaussian division has nonintegral components. The 209-bit class therefore supplies simultaneous local data. A compatible actual Gaussian divisor and a sixth genuine Fano row are still open. [Pinned #1692 controls](https://github.com/Samsen879/a303656/blob/c2820c8fe339b29309583dedf2a5bf3ee3d5f98b/analysis/analysis/native-variable-direction-gaussian-divisor-crt/README.md)

## Replay and retained records

Run **python3 -I -B check.py --full** here. The bundle includes the three pinned replays, the #1655 regression, and the independent checker. The original #367, #356, #693 and #765–774 scopes, the #1529 asymptotic record, and the #1629 effective caps carry forward.
