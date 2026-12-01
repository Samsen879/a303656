**The additive address transfers to the #2058 plus-boundary witnesses and excludes a seventh row throughout all ten anchored single-block components.** The minus phase is fixed modulo four. This freezes 16 of the 48 stock blocks and gives an exact monotone height test on the other 32. None of the ten resulting address boxes has a joint base-residue hit at \(956353\) and \(5301533\).

The height test also makes a measurable difference on a live single-row join. At anchor `861144091`, the \(5301533\) base-residue join has **3,218 matches, of which 654 survive exact height and the interior phase test**. Two of those integers were reconstructed and checked against every original gate.

### The modulo-four transfer

Use the original \(ab=A,\ de=S\) representation and fix the literal plus-boundary divisor \(d\). Orient the minus pair by \(v_2(a)=1\), so \(v_2(b)=3\), and write \(a=2f3^k\) with \(f\) odd and prime to \(3\). Set \(T=d^2+e^2\). On the pinned shelves \(T\bmod128\) is \(50\) or \(114\). Since \(b^2\equiv64\bmod128\), the dyadic head becomes
\[
k+c(f)\equiv
\begin{cases}
2\pmod4&T\equiv50\pmod{128},\\
0\pmod4&T\equiv114\pmod{128},
\end{cases}
\qquad 9^{c(f)}\equiv f^2\pmod{32}.
\]
The map \(c\) is additive modulo four.

For a single-block multiplier \(q\), choose \(h\equiv c(q)\pmod4\) with \(1\le q3^{-h}<81\). Put \(H=2V-T\). The ratio of two height-feasible values of \(a\) lies in \([1/\mathcal R,\mathcal R]\), where \(\mathcal R+\mathcal R^{-1}=H/A\). Here \(\mathcal R<4\). Thus the two possible normalized ratios \(q3^{-h}\) and \(q3^{-h-4}\) cannot both be feasible. The test for a candidate \(q/3^j\) is the integer or rational comparison
\[
A(q^2+3^{2j})\le Hq3^j .
\]
If both fail, the block exponent is constant along every feasible single-block path. Otherwise the displacement \(s_q=-j\) is fixed. Every vertex reachable from an anchor therefore has phase \(k_0+\sum_q s_q(n_q-n_{q,0})\). Searching the whole resulting address box is a valid exclusion certificate for the component. The box may also contain disconnected vertices.

### Exact modulus–height join

Reverse the exponent order for each normalized factor below one. Then \(a=a_{\min}xy\), where \(x,y\) are the two half-products of rational factors at least one. Let \([a_-,a_+]\) be the exact integer window from \(a^2+(A/a)^2\le H\).

For each left product \(x\), the row residues specify the required right residue bucket. Sort that bucket by its **exact rational product**. The height-qualified part is the single interval
\[
\frac{a_-}{a_{\min}x}\le y\le\frac{a_+}{a_{\min}x}.
\]
Two binary searches find it by cross multiplication. The same rule prunes a branch before expanding it whenever its minimum and maximum remaining products miss the interval.

On each of the ten anchored boxes, 32 binary blocks remained and the two half-tables had \(65{,}536\) entries each. All four joint base-residue keys missed. The scope keeps the plus divisor fixed and moves one original stock block at a time. It excludes a seventh within those components, including moves in the first twelve blocks that were fixed in the earlier last-36-block search.

For the live single-row control, these are literal results. Both Gaussian products, both heads, ordinary height, all seven physical rows, and all 42 inert conditions were checked on each integer.

| Anchor or address | Phase | \(U\bmod2^{32}\) | Physical rows | Inert failures |
|---|---:|---:|---|---|
| `861144091`, half-addresses `(670,18777)` | 1548 | 744327387 | \(5301533\) | None |
| `861144091`, half-addresses `(81,43908)` | 2134 | 3973596443 | \(5301533\) | labels \(2,3,6,7\) at \(11\); \(1,3,5,7\) at \(19\) |
| `238724187`, one edge multiplying its \(3\)-free part by \(7\) | \(20417\to20415\) | 1526131739 | \(29\) | None |

The last control explicitly moves a block fixed in the old last-36 catalogue. None of these controls is a seventh-row witness.

### Offline replay

Run `python3 verify.py` from this directory. The bundled base evaluator and ten receipts are pinned by SHA-256 in the replay and come from #2098 and #2058.
