**The literal rank-two parent \((v=0,t=8,s=0)\) has exactly \(12\cdot11^{30}\) original-coordinate roots modulo \(11^{10}\).** All twelve ninth-layer conic branches contribute \(11^{30}\) each. Exactly \(12\cdot11^{23}\) ninth-layer roots extend, and each has \(11^7\) tenth-layer children.

The parent, in the frozen twist-1, gauge-\(x_0=1\) system, is
```text
(1,34,26,93,14,70,11,55,8,34,37,28,45,60,44,99,
 49,1,46,37,103,108,55,33,119,109,104,38,111,2,44,88) mod 121.
```

### Transferable precision contract

Let \(R\) be the integral residual map on a unit graph, and write the actual nested section as \(h=h_*+\Delta\). If the \(i\)-th component of \(\Delta\) is divisible coefficientwise by \(p^{w_i}\), the Hasse coefficient \(R_\alpha(h_*)\) is needed modulo \(p^{E-\sum_i w_i\alpha_i}\) whenever that exponent is positive. In particular, at \(E=10\) with all \(w_i\ge2\), the sufficient moduli for Hasse degrees \(0,1,2,3,4\) are \(p^{10},p^8,p^6,p^4,p^2\). Each is sharp for general scalar input, as shown by \(p^{9-2d}X^d\) at \(X=p^2\).

For the **support** after substitution, tag each section monomial by its guaranteed coefficient valuation. Multiply by adding the tags and the exponent vectors, combine by taking the minimum tag, and discard tags at least \(E\). Take the downward closure of the remaining exponents for Newton interpolation. If every coordinate exponent is less than \(p\), the factorials are units, so these checks certify coefficients. The replay applies this rule twice, first to the ninth-layer head carry and then with its chosen integer polynomial section included at weight 7. The ten low-direction branches use 122 head nodes and 217 tenth-layer nodes apiece. The two high-direction branches use 76 and 146.

### Carry and multiplicity check

On the low-direction branches, solving the weight-3 coordinate \(y_1\) uses higher digits. The replay measures the two physical carry translations \(y_i\mapsto y_i+11\) in the centered weight-4 basis. They are \((0,9,5,1,0)\) and \((0,3,6,0,1)\). Both preserve the scalar conic label. The first translation is an exact free direction of the reparametrized chart, and the unreduced \(y_1\) section is chosen independently of that direction.

For counting, the old weight-2 coordinate \(e+X\) is canonical. Once \(e,X\) are fixed, the carry from the second weight-3 coordinate is fixed. On a low-direction branch, equality of two outputs modulo \(11^5\) first fixes the transverse weight-4 coordinates modulo the first translation, then fixes the integer \(y_1\) section and its carry. The remaining translation parameter is therefore unique. On a high-direction branch the two weight-3 representatives are already determined by \(e,X,Y\). This gives disjoint physical parametrizations of the twelve branches.

At layer ten, rows 28–31 vanish. Rows 14 and 15 are affine in the five weight-5 digits, and their slope matrix has rank two at **every** setting of the five earlier free digits. The replay certifies this by projecting the row-14 slope into the kernel of the constant row-15 slope and checking an inconsistent affine system in the weight-4 coordinates. The count per branch is \(p^5p^3p^{10}p^5p^7=p^{30}\). Two original-coordinate controls exercise negative \(X\) representatives and share their mod-\(11^5\) prefixes with rejected ninth-layer siblings.



## Incremental replay

Save the [pinned ninth-layer replay](https://raw.githubusercontent.com/Samsen879/a303656/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py) as `round9.py`. Run `python3 -B round10.py round9.py`. The dependency and original coefficient packets are checked, and an independent run gave `branches 12 p10 roots 209392827226636887822705645045612 extendible p9 10745162919062848466958372`. Only this parent is classified.
