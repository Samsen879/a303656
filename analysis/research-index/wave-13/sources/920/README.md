# Inverse cycle occupancy and the unique possible central native target

Extends #915 and uses the depth-two signed uniqueness of #902. This yields an exact candidate cap and a narrow resource bound for explicit integers, not the evaluation of a candidate and not a general complexity lower bound. The smaller literal fixture verifies the exact filtering mechanism, not a native hit frequency. Run `python3 -I -S -B verify.py`.

**In the native near-turning chart, each full residue cycle can contribute at most one candidate.** This follows from the actual affine coefficient. No residue-distribution assumption is needed. A still smaller region,
\[
V^2T\le 10^6g^3,
\]
contains **at most one ordinary-height target across both critical disks and all six cofactors combined**. Neither result decides native existence. The away-from-turning sectors still use #912, and the two possible small-\(k\) candidates remain separate.

### One candidate per inverse residue cycle

Fix a cofactor, a critical disk, a sign of \(s\), and one literal non-\(5\) pair cell modulo \(M\). Put
\[
b=\lfloor\nu/10\rfloor+1,\qquad \lambda=M5^b,\qquad P=M5^{3b}.
\]
In #915 the inverse affine relation is \(s\equiv s_0+c_1^{-1}(\kappa-u)\bmod5^{3b}\), with \(c_1\) a unit. As \(\kappa\) advances by \(\lambda\) in the paired cell, the slope residue advances by \(\lambda\) times a unit modulo \(5^{2b}\). Hence each block of \(5^{2b}\) consecutive indices visits every residue modulo \(P\) in its fixed slope class modulo \(\lambda\) exactly once.

Meanwhile, the inverse real ribbon center of #915 satisfies
\[
|\mathcal I_\tau'(\kappa)|
\le S(625S/g)\frac{2\cdot10^{-5}}{50}<S^2/g,
\qquad S=T/g.
\]
Across a full cycle the \(\kappa\)-span is less than \(P\). The union of the slope ribbons therefore fits in an interval of width at most
\[
100+P S^2/g<\lambda .
\]
The last inequality follows from \(S<5^{3\nu/8}\), \(2b+2<\nu/4\), and \(\lambda>400\). That interval contains at most one slope in the fixed class modulo \(\lambda\), and its residue modulo \(P\) selects at most one index in the cycle. The same argument covers a partial cycle.

Thus an endpoint enclosure and one modular inversion replace a scan of \(5^{2b}\) indices. In the full necessary box \(|\kappa|<126g/S\), there are at most \(2+252g/(SP)\) such tests per signed cell. This saves work **within** a cycle and does not make the number or size of native cycles feasible. A surviving pair must still pass the actual quotient, full cancellation, all six marks, ordinary-height bound, and rotation.

### A single possible target at the center

For \(|V|/g=|v|\le1000/\sqrt S\), the #915 estimate \(|s-Sh(v)|<11\) gives
\[
\left||s|-\frac{S}{2\sqrt\Delta}\right|
<11+\frac{S v^2}{4\Delta^{3/2}}<12,\qquad \Delta=\delta/g^2.
\]
The two critical disks reduce to \(43,82\bmod125\), and taking absolute values preserves this union. Its minimum spacing is \(39\). The interval of width \(24\) therefore contains at most one slope magnitude.

At depth two that magnitude gives at most one ordinary marked target across all signed cofactors. Distinct cancellation lifts are separated by \(g/25\), beyond the real \(k\)-interval. The only signed-cofactor coincidences modulo \(25\), between \(46\) and reflected \(104\), are excluded by the literal zero mark at \(103\), whose slope sets are disjoint after reflection. This gives a one-target certificate interface for the central region. I did not determine the actual slope magnitude in the interval.

### Exact resource stop

For a floor-sum implementation that explicitly stores its binary moduli and ordinary slope integers, the following are certified lower bounds in bits. They use \(5^{1000}>2^{2320}\) and \(|s|>S/280>5^{9\nu/25}\).

| Explicit object | Minimum bits |
|---|---:|
| Critical disk modulus \(5^b\) | 2,341,621,832,975,780,117,651 |
| Root ribbon modulus \(P\) | 7,024,865,498,927,340,352,951 |
| One complementary ordinary slope \(|s|\) | 8,429,838,598,712,808,423,541 |
| Modulus \(g\) for the full \(k\)-lift | 23,416,218,329,757,801,176,501 |

Any budget below the corresponding bound blocks that explicit operation, including the endpoint and residue operations needed to finish the center test. This is a representation bound for the stated implementation. It leaves symbolic methods open.

### Standalone exact control

The smaller actual \(3,5\) comparison uses one full 25-index cycle in each sign. Its depth-two inverse is a bijection on the 20 unit slots. The swept interval leaves one trial on the negative side and zero on the positive side. An independent exhaustive check agrees under the same six marks and strict turning cut.

