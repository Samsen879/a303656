The second frozen rank-two parent, \(u=0,\ t_{\mathrm{parent}}=6,\ s=0\), has exactly
\[
N_{10}=12\cdot11^{30}=209392827226636887822705645045612
\]
original 32-coordinate roots modulo \(11^{10}\). Exactly \(12\cdot11^{23}\) of its ninth-layer roots extend, each with \(11^7\) children. The literal parent modulo \(121\) is
```text
(1,45,81,16,3,81,0,11,85,56,15,61,100,60,0,44,
 71,56,35,103,15,97,0,55,20,87,82,60,34,46,44,66)
```

### What transports

The same weighted support calculation gives **122 nodes for the ninth-head correction and 217 nodes for the tenth residual** on each of the twelve branches. The physical section needs a sign change. In raw coordinates \((x,y_1,y_2)\), the centered ninth-layer row 15 is
\[
5+2e+10e^2+2T^2,\qquad e=x+y_2.
\]
Here \(T\) is the centered conic coordinate, separate from \(t_{\mathrm{parent}}\). I used the literal integer section \((x,y_1,y_2)=(e-X,Y,X)\) with \(e-10\le X\le e\). This gives the canonical \(x\) digit. Copying the old plus-sign section at \(e=0,T=4,X=2,Y=0\) produces a genuine eighth-layer root whose original row-15 ninth carry is \(3\).

The two \(p\)-step translations of \(y_1,y_2\), expressed in the centered weight-four basis, still give \((0,9,5,1,0)\) and \((0,3,6,0,1)\). These translations follow from the triangular free-coordinate section modulo \(p^5\): below weight four the \(y\)-dependence is linear at weight three, and adding \(p\) to a \(y\)-variable leaves the weight-four polynomial unchanged modulo \(p\). Both translations preserve \(T\). All twelve branches solve row 14 in \(Y\), with a nonzero constant slope. The replay checks that the four-coordinate part \(M=(9,5,1,0)\) of the \(y_1\)-translation annihilates the row-14 Hessian and all its radical linear coefficients. The literal section for \(Y\) therefore depends only on the three radical coordinates modulo \(M\).

This gives the physical count. If two labels have the same free coordinates modulo \(p^5\), their canonical \(x\) agrees, as do their \(y\)-digits modulo \(p\). Thus \(e\) agrees, and \(y_2=X\) agrees as an integer. The weight-four coordinates agree up to the \(y_1\) carry along \(M\), so \(T\) and the three quotient coordinates agree. They determine the **same integer** \(Y\), leaving the fourth radical coordinate uniquely determined. The \(12p^5\) lower labels are therefore distinct. The successive five-, five-, five-, and seven-dimensional digit choices recover the certified \(12p^{27}\) ninth roots of this parent, which proves coverage.

For the coefficient check, expand the integral unit-graph residual in Hasse coefficients around a fixed free-coordinate center. For an output modulo \(p^L\), a Taylor term can survive only if the sum of the valuations of its increments is below \(L\). Push the exponent sets through the literal sections by Minkowski addition and take their downward closure. The inherited free-coordinate supports at weights 2 through 6 are encoded in `old` below. At weight 7 the replay uses the actual Newton support of the computed head section, plus its free kernel. Every Newton index is below \(p\) in each coordinate, so the node checks recover coefficients.

### Tenth-layer certificate and counts

After the two head rows are solved, only original rows **14 and 15** remain in the tenth carry, using zero-based row IDs. They are affine in the five weight-five digits \(J\). Row 15 has slope \(b=T(9,8,8,6,5)\). If \(a\) denotes the slope of row 14, the first two columns give a constant determinant on each branch. The checker tests the cancellation of **every nonconstant coefficient** of \(a_0b_1-a_1b_0\).

| \((e,T)\) | Determinant mod 11 |
|---|---:|
| \((0,4),(0,7),(2,4),(2,7)\) | \(6,3,3,6\) |
| \((5,1),(5,10),(6,5),(6,6)\) | \(6,9,9,3\) |
| \((7,5),(7,6),(8,1),(8,10)\) | \(3,9,9,6\) |

Thus each branch has \(p^5\) lower labels, \(p^3\) choices of \(J\), \(p^{10}\) choices at weights six and seven, \(p^5\) choices in the last head kernel, and \(p^7\) choices in the top digit. This gives \(p^{30}\) per branch. The original evaluator checks matched positive and negative controls at \((0,4)\) and \((8,10)\). The rejected ninth roots share the respective positive root’s mod-\(p^5\) prefix. Their original row-15 carries are \(3\) and \(2\), with zero row-15 ambient Jacobian in both cases.

Together with the first frozen \(v=0\) parent, this settles two of the 22 ninth-capable rank-two parents at layer ten. The other 20 rank-two and 14 rank-three ninth-capable parents remain outside this count. The result concerns finite congruence roots in the stated gauge.



## Pinned replay

Save the [ninth-layer replay](https://raw.githubusercontent.com/Samsen879/a303656/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py) as `round9.py`, then run `python3 -B other10.py round9.py`. The packet ledger is `f0fdba1e69aefbf47aa2953a12bf5f3acf5e4c854d76d63cb43bd48dbfc82305`.
