The width reduction comes from **enforcing \(E_2\) once, then subtracting the union of the odd-depth defects**. Each depth-four row reports only its \(E_3\) points on the common \(E_2\) locus. The same affine expression decides \(E_4\) at each reported point. This replaces the Cartesian product of signed shell menus by a sum of individual reporting jobs.

On the native \((4,4,2)\) panel at \(7,11,19\), the method reproduces **209,028** survivors on the same clipped rectangle. It uses **529 baseline counts and 1,680 higher-shell sheets**, compared with 16,219 signed branch tuples in the previous expansion. There are 654 odd-depth reports but only 653 rejected labels. The replay identifies the actual label reported by both deep rows.

## Exact compression

In a fixed lower-order cell, write a row’s remainder as
\[
R_p(s,t)=a-Xg^s-Yh^t,\qquad g,h\equiv1\pmod p.
\]
A low hit at either depth two or depth four requires \(E_2\). Enforce all these conditions together, using one affine congruence modulo \(p\) per active row. Constant conditions are allowed. Call the resulting finite set of labels \(B\).

For each depth-four row define
\[
D_p=\{(s,t)\in B:p^3\mid R_p(s,t),\quad p^4\nmid R_p(s,t)\}.
\]
The exact answer on the cell is
\[
|B|-\left|\bigcup_{p:\,e_p=4}D_p\right|.
\]

The prefix needed for reporting \(D_p\) is smaller than the general-purpose shell expansion.

- **Both first coefficients are units.** The row’s \(E_2\) equation gives a bijection between the two first digits. Enumerate the visible digits on the shorter clipped axis and recover the opposite digit. There are at most \(\min(p,|I|,|J|)\) sheets.
- **Exactly one first coefficient is a unit.** The row’s \(E_2\) equation fixes the digit on that axis. Leave the other axis entirely unsplit, since its repeat increment is already divisible by \(p^2\). This takes one sheet.
- **Both first coefficients vanish.** The \(E_2\) condition is constant. If it holds, neither axis needs a prefix.

On a sheet write \(s=s_0+P_xu,\ t=t_0+P_yv\), with \(P_x,P_y\in\{1,p\}\). Both repeat increments are divisible by \(p^2\), so reducing modulo \(p^4\) gives one affine expression \(L(u,v)\) for the residual divided by \(p^2\), up to an overall sign. Report solutions of \(L=0\bmod p\), with the other rows’ \(E_2\) constraints still enforced. At each reported point, mark a defect precisely when \(L\ne0\bmod p^2\). This reuses the same coefficients and intercept for both shells.

For each reporting job, CRT puts the affine conditions in the form
\[
u=r+Nk,\qquad v=Ak+B\pmod M .
\]
Two floor sums count solutions in any clipped interval of \(k\). Bisect that interval, discard zero-count halves, and list the resulting \(v\)-progression when only one column remains. If a job has \(W\) possible columns and \(C\) occupied columns, this uses at most \(1+C\lceil\log_2 W\rceil\) range-count queries plus one step per point emitted. A set on the current lower cell deduplicates the defects.

Thus the number of initial jobs on a cell is at most
\[
1+\sum_{\text{active depth-four }p}
\begin{cases}
\min(p,|I|,|J|),&\text{both first coefficients are units},\\
1,&\text{otherwise}.
\end{cases}
\]
The reporting work is output-sensitive. Dense \(E_3\) sets can make reporting more expensive than signed counting.

## Native results

The rows use residue \(2\) at \(7,11,19\). The lower periods are \((45,45)\), and 529 lower cells are active. At \(11\), the orders of \(9\) modulo \(11,121\) are both \(5\), whereas those of \(25\) are \(5,55\). Thus the depth-four \(11\)-row needs only a prefix on the second axis.

| Depths at \(7,11,19\) | \(I\times J\) | Common \(E_2\) count | Raw defect reports | Distinct defects | Final survivors |
|---|---|---:|---:|---:|---:|
| \(4,2,2\) | \([17,2314)\times[29,1197)\) | 2,046,252 | 4,174 | 4,174 | **2,042,078** |
| \(4,4,2\) | \([0,601)\times[13,470)\) | 209,681 | 654 | 653 | **209,028** |
| \(4,4,2\) | \([0,123)\times[5069250,5069502)\) | 23,621 | 76 | 75 | **23,546** |

On the middle fixture, the new join makes 2,981 reporting range-count queries in addition to its 529 baseline counts. It stores at most six defect labels in any cell. Of its 1,680 higher-shell sheets, 231 are at \(11\). On the first fixture the reporting work takes more range-count queries than the old signed join took terminal affine calls. The benefit is the smaller initial width and the avoidance of multiplying menus. The comparison gives no uniform speedup.

The middle rectangle contains the overlap \((i,j)=(396,129)\). Its residuals at \(7^4,11^4,19^2\) are \(1029,9317,51\), giving exact valuations \(3,3,0\). The last rectangle contains a separate overlap at \((0,5069295)\), with residuals \(1029,13310,0\). Counting marks with multiplicity would undercount each rectangle by one.

For actual labels, let \(L\) be the lcm of the unstripped orders at the specified prime powers. For each fixture take \(m=4Lr\), \(r\ge1\), \(H_m=9^m+25^m\), and \(h=9^{m+i}+25^j\). The endpoint is \(2\) at every row modulus, so all chosen residues are legal. Both index endpoints are below \(L\). The inequalities \(9^5<25^4\) and \(5<9\) give \(h<H_m\), and the gap between successive first summands exceeds the range of the second. Thus there is no numerical-shift duplication. The counts concern these finite panels.



## Replay

Run `python odd_defect_union.py`. The method trades signed branch products for output-sensitive reporting and exact deduplication; it need not be faster on dense panels.
