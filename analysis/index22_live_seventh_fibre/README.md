**A different literal index-22 parent has exactly \(11^{18}\) roots modulo \(11^7\).** The row-29 obstruction from the earlier sibling disappears on this parent’s sixth-layer plane. The next filtered row instead imposes one independent linear condition in every one of its 121 mod-\(11^3\) children.

The calculation uses twist \(1\), gauge \(x_0=1\), and the frozen original 33-equation evaluator. The new parent is
```text
(1,1,4,49,58,26,0,0,74,89,15,83,1,82,110,0,
 16,89,79,81,37,64,44,0,119,76,82,115,23,13,44,0) mod 121.
```
The earlier comparator has coordinate \(x_3=27\), whereas this parent has \(x_3=49\). The seed agrees with `final_cpp_canonical.json[22][0]` after dropping the initial entry of each block. [Frozen native catalog and evaluator](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

| Layer | Mod-\(11^3\) children that reach it | Original-coordinate roots over the new parent |
|---|---:|---:|
| \(11^4\) | \(11^4\) | \(11^{11}\) |
| \(11^5\) | \(11^3\) | \(11^{14}\) |
| \(11^6\) | \(11^2\) | \(11^{16}\) |
| \(11^7\) | \(11^2\) | \(11^{18}\) |

Exactly \(11^{11}\) of the actual sixth-layer roots extend, each with \(11^7\) seventh-layer children. The replay constructs a seventh-layer root and a sixth-layer root with the same mod-\(11^3\) ancestor. The latter has original row-28 carry \(9\), and the entire row-28 Jacobian vanishes modulo 11, so it has no seventh-layer child.

### Filtered row test

Let \(F_j\) be the original rows pulled back to a literal integral chart. Suppose \(F_j\) is coefficientwise divisible by \(p^{\lambda_j}\) there. At target precision \(p^E\), a normalized combination with coefficients \(u_j\) integral on the chart is represented by the raw row
\[
F_i+\sum_j p^{E-1-\lambda_j}u_jF_j
\]
when \(\lambda_i=E-1\) and all \(\lambda_j\le E-1\). The operation is reversible while retaining the added rows and excluding \(i\) from the sum. To compare branches, check the raw identity on each literal chart at its stated precision. A change of section by a multiple of \(p\) must be accompanied by the corresponding higher-digit translation.

If the normalized head equations for a free digit are \(DT=-g\), an additional row \(wT=-c\) has two exact possibilities. When \(w\) annihilates \(\ker D\), its value is constant on the head solution space and one head solution tests compatibility. When \(w\) is nonzero on \(\ker D\), every compatible head fibre has exactly a fraction \(1/p\) of its free digits satisfying the row. This test allows the row combination and the head to vary by branch.

### Application to the new parent

Put \(p=11\) and use zero-based original row IDs. A 25-variable unit block, including the gauge, gives a unique graph over seven free coordinates. The fourth layer gives three independent linear equations on the first free digit, leaving parameters \(a,b,c,d\). The fifth layer gives the exact section \(d=7+9a+2b+8c\). On this section the sixth layer satisfies
\[
\frac{F_{28}+5pF_{27}}{p^5}
 \equiv4+4a+7b+6c\pmod p.
\]
Thus the live plane has \(c=3+3a+8b\). These two section formulas are used as integers in the replay.

On that plane,
\[
F_{29}-3p^2F_{27}\equiv F_{30}\equiv F_{31}\equiv0\pmod {p^7}.
\]
For comparison, the earlier sibling’s \(\ell=1\) chart has \(F_{29}\equiv4p^6\bmod p^7\). The new seventh-layer condition is
\[
\frac{F_{28}+5pF_{27}}{p^6}
 \equiv 9+5a+b+a^2+8ab+b^2
       +(W_0+aW_1+bD_{27})T\pmod p.
\]
The four head rows are \(F_{14},F_{26},F_{27}\) divided by \(p^4\), and \(F_{15}\) divided by \(p^5\). Their digit matrix has rank four. The vector \(V=(1,10,3,5,0,0,1)\) lies in its kernel and evaluates to \(9\) under \(W_0+aW_1+bD_{27}\) for every \(a,b\). The leading seventh-layer digit therefore has \(p^2\) choices. The next two digits use the unchanged rank-four and rank-three head matrices, giving \(p^3\) and \(p^4\) choices, and the top digit has \(p^7\) choices. This gives \(p^{16}\) roots per live mod-\(p^3\) child. At level six the corresponding weights are \(p^3,p^4,p^7\).

For the coefficient checks, the unit graph has an integral formal expansion in the free coordinate increments. Inputs of weights 2 and 3 give every Taylor monomial at least its weighted degree in \(p\)-valuation. At level \(E\), terms of weight \(\ge E\) vanish. On the remaining weighted lower set, Newton interpolation is triangular with unit factorials, so the node checks certify the raw congruences coefficientwise. The same integrality implies that changing \(T\) by \(p^j U\) changes the relevant divided head by \(p^j D U\bmod p^{j+1}\). This justifies using its digit matrix at the higher normal steps.


### Replay

Run `python3 -B index22_live_seventh.py`. This parent is distinct from #456; the result applies to its fixed original mod-121 coordinates only.
