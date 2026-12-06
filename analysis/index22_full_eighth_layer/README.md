**Exactly 66 of the 77 seventh-capable parents reach \(11^8\)** in the frozen index-22 seed. They give
\[
22\cdot11^{25}+22\cdot11^{19}+264\cdot11^{20}
=\boxed{2{,}383{,}814{,}259{,}044{,}093{,}945{,}882{,}712{,}988}
\]
original-coordinate roots modulo \(11^8\). The original row-30 carry is uniformly \(4\) on the entire \(v=0,\ a=2\) family. This extends the earlier obstruction for the single \(x_3=49\) parent to all 11 parents in that family.

| Seventh-layer stratum | Parents | \(11^8\) roots per parent |
|---|---:|---:|
| Rank two, \(t=8\) on \(v=0\) or \(t=6\) on \(u=0\) | 22 | \(11^{25}\) |
| Rank three, \(a=5\) on \(v=0\) or \(a=0\) on \(u=0\) | 22 | \(11^{19}\) |
| Rank three, \(a=6\) on \(v=0\) or \(a=9\) on \(u=0\), nonzero central carry | 18 | \(10\cdot11^{20}\) |
| Same two families, zero central carry | 4 | \(21\cdot11^{20}\) |
| Rank three, \(a=2\) on \(v=0\) | 11 | 0 |

The four zero-central parents have \(s=5,9\) on \(v=0\) and \(s=4,5\) on \(u=0\).

### Eighth-layer certificate

The replay starts from the certified seventh-layer parent ledger and reconstructs the live sections in the original evaluator. On the rank-two section, projection of the old five-plane onto the weight-2 coordinates has rank one. Choosing one low coordinate and four pure weight-3 directions preserves the filtration. On rank three, the old row-28 condition can be solved in a weight-3 digit whenever it is active.

After solving the head rows coefficientwise, let \(x,y,k,j\) denote the free parameters at weights \(2,3,4,5\). Modulo \(p^8\), the nonhead packet needs only
\[
x^{\le5},\quad x^{\le3}y,\quad x^{\le1}y^2,\quad
x^{\le2}k,\quad yk,\quad x^{\le1}j .
\]
These are obtained by multiplying the polynomial sections of the four increments in the integral unit graph and discarding terms of valuation at least 8. The replay uses signed Newton evaluation, so negative section coordinates retain their true carries.

- **Rank two:** Row 15 has an anisotropic binary quotient with central value zero. Its zero set in \((x,y)\) is an affine three-plane. Row 14 vanishes there for all \(k,j\), and rows 28–31 vanish throughout. The remaining dimensions are \(3+5+5\), followed by five head-kernel digits and seven top digits.
- **Rank three with active row 29:** Row 29 removes one weight-2 direction. Row 28 then removes one direction among the weight-3 and weight-4 digits, and row 15 removes one weight-5 direction. The remaining count is \(p^{19}\).
- **Rank three with row 29 identically zero:** Row 28 has a split binary quotient in five variables. Its binary equation has \(p-1\) roots at nonzero level and \(2p-1\) at zero. The radical contributes \(p^3\). Row 15 still removes one weight-5 direction, giving the weights in the table.

The replay checks matched original-coordinate eighth-layer roots and nonextendible seventh-layer roots on both components at both old ranks. It also checks the row-30 veto directly against the full original Jacobian. [Frozen evaluator and native catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)


### Replay

Run `python3 -B index22_full_eighth.py`. The exact parent count is for the fixed index-22 seed; no ninth-layer or integer claim is made.
