The eight-prime candidate is **confirmed**. The exact veto density in exponent rectangles is
\[
\boxed{\frac{11377435322322697696459}{30030946904083739443200}}
=37.8857029006\ldots\%.
\]
The same count recovers the five-prime density \(185219030023/525546455040\). The gain is **2.642571062 percentage points**.

### Local arithmetic and joint lifting

For each added prime \(\ell\), both \(A\) and \(B\) have order \(t_\ell=\ell+1\). The root labels below are the complete set of \(h\) for which \(Q(B^h)=0\bmod\ell\). The last column is \(c_\ell\) in \(B^L\equiv1+\ell c_\ell\sqrt{10}\pmod{\ell^2}\), with \(L=42333984\).

| \(\ell\) | \(t_\ell\) | \(A=B^e\bmod\ell\) | Root labels | \(c_\ell\) |
|---:|---:|---:|:---|---:|
| 223 | 224 | \(e=123\) | \(31,81,143,193\) | 222 |
| 331 | 332 | \(e=201\) | \(14,152,180,318\) | 171 |
| 367 | 368 | \(e=243\) | \(62,122,246,306\) | 107 |

The tangent derivative \(2xy(200z+36)/25\) is a unit at every listed root. Multiplication by \(B^{L\ell^a}\) therefore gives one continuation at each successive \(\ell\)-digit. Conditional on a root modulo \(\ell\), the odd-valuation fraction is
\[
(1-\ell^{-1})\sum_{a\ge0}\ell^{-2a}=\frac{\ell}{\ell+1}.
\]

The common base clock is \(L=\operatorname{lcm}(12,24,48,99,32,224,332,368)\). The \(6367\) label uses its remaining factor \(199\) in the first lift digits of the two exponents. For increments \(Lr,Ls\), the \(199\)-lift and the full \(6367\)-label test have rows proportional to \((17,37)\) and \((549,1)\) over \(\mathbb F_{199}\). Their determinant is \(2\). If both rows are active, their affine reads are jointly uniform. Fixing those two first digits leaves increments of \(199L\). At \(6367\), \(B^{199L}\equiv 1+5203\cdot6367\sqrt{10}\pmod{6367^2}\). At \(47,223,331,367\), multiplying the \(L\)-step by \(199\) preserves the unit derivative. The higher \(199\)-digits and the digits at all these distinct physical primes separate by CRT. The \(23\) in the new base clock causes no lift conflict, since the \(23\)-gate has valuation exactly one on its root cells.

For a fixed \((j,n)\bmod96\), the four extra base moduli in the \(96\)-step digits are \(33,7,83,23\), respectively for \(199,223,331,367\). They are pairwise coprime. With \(j\bmod L\) held fixed, each label is uniform among its compatible classes as \(n\) runs through its refinements. The new conditional veto weights are therefore

\[
\begin{array}{c|l|c}
\ell & \text{base condition} & \text{veto weight when active}\\ \hline
223 & (123j+n)\bmod32\in\{1,15,17,31\} & 223/(7\cdot224)\\
331 & j+n\equiv0\bmod2 & 2\cdot331/(83\cdot332)\\
367 & 243j+n\equiv2\bmod4 & 367/(23\cdot368).
\end{array}
\]

These **base conditions** are counted jointly. In particular, the \(223\) and \(6367\) base masks overlap on \(1/32\) of the cells, while the \(367\) mask is contained in the \(331\) mask. The replay averages the product of the conditional survival weights over \(96^2\) cells.

For any fixed valuation depth, the conditions are periodic in both exponents. Their frequencies converge to the finite residue proportions along every sequence of rectangles with both sides growing. The uncounted deeper lifts have geometrically vanishing upper density by the unit derivatives, so the finite-depth limits give the stated parity density. The fixed-\(j\) controls below certify exact valuations only. Each isolates one new veto while all five old gates pass.

### Standalone exact replay

The code in `verify.py` is the standalone replay. Scope is the union of these arithmetic vetoes on the exponent grid, not a physical solution count or a fixed-j density. The five-prime dependency is [#2887](https://github.com/Samsen879/a303656/pull/2887).
