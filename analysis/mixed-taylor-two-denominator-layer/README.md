# Full Smith law at degree 2p for positive product radii

The degree-\(2p\) Smith law extends to every tuple of positive integer radii. The pair block has an exact reduction that works without interchanging the two axes. Its last two exponents change at equal radii, and its middle exponents can change order when one radius exceeds twice the other.

## Full Smith law

Let \(p\ge3\) be prime and \(L\) be the \(\mathbb Z_p\)-lattice of polynomials of total degree at most \(2p\) that take integral values on \(\mathbb Z_p^d\). Consider restriction by \(x_i=a_i+p^{r_i}z_i\), with \(a_i\in\mathbb Z_p\) and \(r_i\ge1\). Integral translation is a lattice automorphism, so the center does not affect the answer.

Index the blocks by \(z^\alpha\) with \(|\alpha|\le2p\) and all \(\alpha_i<p\). Put \(m=|\alpha|\), \(w=\sum_i r_i\alpha_i\), and \(t=|\operatorname{supp}\alpha|\). The full spectrum is the union of these multisets.

| Low monomial | Smith exponents |
|---|---|
| \(z_i\), radius \(r\) | \(r-1,\ pr,\ (2p-1)r+1\) |
| \(z_i^2\), radius \(r\) | \(2r-2,\ (p+1)r,\ 2pr+2\) |
| \(z_i z_j\), radii \(r\le s\) | \(r+s-2,\ pr+s,\ r+ps,\ e_-,\ \min(e_+,f+1),\ \max(e_+,f+1)+1\) |
| \(3\le m\le p+1\) | \(w-1,\ d_1,\ldots,d_{t-1},d_t+1\), where the \(d_j\) are the sorted values of \(w+(p-1)r_i\) on the support |
| All other low monomials | \(w\) |

For the pair row, \(e_-=(2p-1)r+s\), \(e_+=r+(2p-1)s\), and \(f=p(r+s)\). Sort the listed exponents if an ordered Smith form is needed. For \(r<s\), the three exponents contributed by the reduced matrix are \(e_-,f+1,e_++1\). For \(r=s\), they are \(2pr,2pr,2pr+2\).

## Proof

The saturated basis from the equal-radius case still applies. With \(h_i=(x_i^p-x_i)/p\), use \(x^\beta\prod_i h_i^{q_i}\) for the unique decomposition \(\gamma=\beta+pq\) of each index \(|\gamma|\le2p\) with \(0\le\beta_i<p\). Its leading coefficient is \(p^{-v_p(\gamma!)}\), since \(2p<p^2\). These integer-valued polynomials form a triangular unit change of basis from the tensor binomials. Substitution preserves the prior block supports because each \(h_i\) maps to
\[
p^{pr_i}h_i(z)+A_i p^{r_i-1}z_i,\qquad A_i=p^{(p-1)r_i}-1.
\]
The only single-\(h_i\) columns whose lower term itself contains \(z_i^p\) are the two types with multipliers \(z_i^{p-1}\) and \(z_i^{p-1}z_j\). They attach to the linear and pair blocks, respectively. The two-denominator columns \(h_i^2\) and \(h_i h_j\) attach to the square and pair blocks.

**Pair calculation.** Write \(A=A_i,\ B=A_j\), \(D_i=p^{pr+s},\ D_j=p^{r+ps}\), and \(F=p^f\). Use the basis
\[
L=z_i z_j,\quad H_i=z_jh_i,\quad H_j=z_ih_j,\quad
S_i=z_i^{p-1}H_i,\quad S_j=z_j^{p-1}H_j,\quad P=h_i h_j.
\]
In this order the matrix is
\[
\begin{pmatrix}
p^{r+s}&A p^{r+s-1}&B p^{r+s-1}& A D_i/p&B D_j/p&ABp^{r+s-2}\\
0&D_i&0&A D_i&0&B D_i/p\\
0&0&D_j&0&B D_j&A D_j/p\\
0&0&0&p^{e_-}&0&0\\
0&0&0&0&p^{e_+}&0\\
0&0&0&0&0&F
\end{pmatrix}.
\]
Subtract \(p^{(p-1)r}H_i\) from column \(S_i\) and \(p^{(p-1)s}H_j\) from column \(S_j\). Their top entries become zero and their \(H\)-entries become \(-D_i,-D_j\). Clear the top row and the product column using \(ABp^{r+s-2}\). The two remaining \(H\)-row pivots, in columns \(H_j,H_i\) respectively, are \(-BD_i/A,-AD_j/B\). Each divides every entry in its row and column. Thus each splits off over \(\mathbb Z_p\), even if another entry elsewhere has smaller valuation. The remaining matrix on columns \(L,S_i,S_j\) is exactly
\[
\begin{pmatrix}
0&p^{e_-}&0\\
0&0&p^{e_+}\\
p^{f+2}/(AB)&p^{f+1}/B&p^{f+1}/A
\end{pmatrix}.
\]
Since \(e_-\le f\le e_+\), the minimum entry valuation is \(e_-\). The minimum two-minor valuation is \(e_-+\min(e_+,f+1)\). Both candidates are attained by minors that are single products, so the calculation requires no cancellation assumption at a tie. The determinant has valuation \(e_-+e_++f+2\). Taking successive differences gives the pair row of the table.

**Axis and ordinary blocks.** On a linear axis, subtracting \(p^{(p-1)r}\) times the \(h_i\) column from its spill column leaves diagonal \(p^r,p^{pr},p^{(2p-1)r}\) and superdiagonal \(A_i p^{r-1},-p^{pr}\). The first two determinantal valuations are \(r-1\) and \(r-1+pr\). On a square axis, the matrix is
\[
\begin{pmatrix}
p^{2r}&A_i p^{2r-1}&A_i^2p^{2r-2}\\
0&p^{(p+1)r}&2A_i p^{(p+1)r-1}\\
0&0&p^{2pr}
\end{pmatrix}.
\]
Pivoting on the top entry of the square column leaves a minimum valuation of \((p+1)r\), attained by the corrected middle entry \(-p^{(p+1)r}\). The determinant gives the last exponent. In an ordinary attached block the low row has valuation \(w-1\) in every high column, and the high rows are diagonal with valuations \(d_j\). For each \(1\le j\le t\), the minimum \(j\)-minor uses the low row, the \(j-1\) cheapest high rows, and a spare high column. The full determinant gives the final exponent.

## Full-matrix controls

I ran eight literal tensor-binomial evaluation matrices, up to dimension \(286\), with all exponents matching. For \(p=3,(r,s)=(1,3)\), the pair block has exponents \(2,6,8,10,13,17\), so the first spill exponent \(8\) precedes the second \(H\)-pivot valuation \(10\). The full \(28\times28\) matrix for that case gave

```text
exponent      0  2  3  4  6  7  8  9 10 12 13 14 15 16 17 20
multiplicity  3  2  1  3  3  2  2  2  2  2  1  1  1  1  1  1
```

This standard-library replay constructs each value matrix directly at center \((1,\ldots,d)\). Evaluation at the lower-set Newton nodes is an integral unit-triangular change of target basis.




The scope is the full integer-valued polynomial lattice through total degree \(2p\) on positive-radius product disks.
`verify-mixed.py` checks the mixed cases. `verify.py` and `EQUAL_RADIUS.md` retain the equal-radius derivation and eight separate grid controls.
