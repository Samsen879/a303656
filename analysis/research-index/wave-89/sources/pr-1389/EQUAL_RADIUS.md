# Full equal-radius Smith law at the two-denominator boundary

At total degree \(2p\), the products \(h_i h_j\), including \(h_i^2\), give exactly the new basis elements with denominator \(p^2\). Under restriction to an equal-radius-one disk, \(h_i^2\) creates a three-dimensional block on its axis. For \(i\ne j\), \(h_i h_j\) joins two spill directions into a six-dimensional block.

## Exact Smith law

Let \(p\ge3\) be prime, \(d\ge1\), and let \(L\) be the lattice of polynomials of total degree at most \(2p\) over \(\mathbb Q_p\) that take values in \(\mathbb Z_p\) on \(\mathbb Z_p^d\). Consider \(f(x)\mapsto f(a+pz)\) as a map \(L\to L\). Integral translation is an automorphism of \(L\), so its Smith exponents are independent of \(a\in\mathbb Z_p^d\).

Index the blocks by the monomials \(z^\alpha\) with every \(\alpha_i<p\). Write \(m=|\alpha|\) and \(t=|\operatorname{supp}\alpha|\). The following blocks give the full multiset of exponents.

| Low monomial | Smith exponents |
|---|---|
| \(z_i\) | \(0,p,2p\) |
| \(z_i^2\) | \(0,p+1,2p+2\) |
| \(z_i z_j,\ i<j\) | \(0,p+1,p+1,2p,2p,2p+2\) |
| \(3\le m\le p+1\) | \(m-1,\ p+m-1\) repeated \(t-1\) times, \(p+m\) |
| All other low monomials | \(m\) |

In particular, the largest exponent is \(2p+2\). There are \(1+2d+\binom d2\) unit factors.

### Saturated basis

Put \(h_i=(x_i^p-x_i)/p\). For each multi-index \(\gamma\) of degree at most \(2p\), take
\[
b_\gamma
=x^{\,\gamma-p\lfloor\gamma/p\rfloor}
 \prod_i h_i^{\lfloor\gamma_i/p\rfloor},
\]
where the floor is componentwise. These polynomials are integer-valued. Their top monomials have coefficients \(p^{-v_p(\gamma!)}\), since \(\gamma_i\le2p<p^2\) and hence \(v_p(\gamma!)=\sum_i\lfloor\gamma_i/p\rfloor\).

The tensor binomials \(\prod_i\binom{x_i}{\gamma_i}\) form a basis of \(L\) by finite differences. The change of basis from the \(b_\gamma\) to the tensor binomials lies in \(\mathbb Z_p\), is triangular in total degree, and has diagonal entries \(\gamma!/p^{v_p(\gamma!)}\), all units. This proves saturation. The only two-denominator indices are \(2p e_i\) and \(p e_i+p e_j\), giving \(h_i^2\) and \(h_i h_j\).

### Where the coupling occurs

Set \(A=p^{p-1}-1\). At center zero the single-\(h_i\) columns satisfy
\[
(x^\beta h_i)(pz)=p^{p+|\beta|}z^\beta h_i(z)
                   +A p^{|\beta|}z^{\beta+e_i}.
\]
Here \(|\beta|\le p\), and \(\beta=p e_j\) is excluded because that leading monomial belongs to a product basis element. The only remaining nonlow lower terms occur at \(\beta=(p-1)e_i\) and \(\beta=(p-1)e_i+e_j\) with \(j\ne i\). Substituting \(z_i^p=z_i+ph_i(z)\) assigns these to the linear and pair blocks respectively. The product columns enter only the pure-square and pair blocks, because they are products of the factors \(p^p h_i(z)+A z_i\). This accounts for every column.

- **Linear block.** In the basis \(z_i,h_i,z_i^{p-1}h_i\), subtract \(p^{p-1}\) times column two from column three. The resulting upper-triangular matrix has diagonal \(p,p^p,p^{2p-1}\) and entries \(A,-p^p\) immediately above it. The minimum entry and two-minor valuations are \(0,p\), and the determinant valuation is \(3p\).
- **Pure-square block.** In the basis \(z_i^2,z_i h_i,h_i^2\), the matrix is
  \[
  \begin{pmatrix}
  p^2&pA&A^2\\
  0&p^{p+1}&2A p^p\\
  0&0&p^{2p}
  \end{pmatrix}.
  \]
  After pivoting on \(A^2\), the minimum valuation in the remaining matrix is \(p+1\), attained by the entry \(p^{p+1}-2p^{p+1}\). The determinant valuation is \(3p+3\).
- **Pair block.** Use \(z_i z_j\), the two directions \(H_i=z_j h_i,\ H_j=z_i h_j\), the two spill directions \(S_i=z_i^{p-1}z_j h_i,\ S_j=z_j^{p-1}z_i h_j\), and \(h_i h_j\). Sums and differences give an integral change of basis because \(2\) is a unit. The antisymmetric block has diagonal \(p^{p+1},p^{2p}\) and upper entry \(A p^{p+1}\), so its exponents are \(p+1,2p\). The symmetric block, using the two sums, is
  \[
  \begin{pmatrix}
  p^2&2pA&2p^p A&A^2\\
  0&p^{p+1}&A p^{p+1}&A p^p\\
  0&0&p^{2p}&0\\
  0&0&0&p^{2p}
  \end{pmatrix}.
  \]
  Pivot first on \(A^2\), then on the resulting entry \(-p^{p+1}\) in the \(H_i+H_j\) row and column. The remaining two rows on the first and third columns are
  \[
  \begin{pmatrix}
  0&p^{2p}\\
  p^{2p+2}/A^2&2p^{3p}/A-2p^{2p+1}
  \end{pmatrix}.
  \]
  Their exponents are \(2p,2p+2\), giving the six exponents in the table.
- **Other attached monomials.** In degree \(m\), each of the \(t\) high columns has the common low entry \(A p^{m-1}\) and its own diagonal entry \(p^{p+m-1}\). The low diagonal is \(p^m\). For \(1\le j\le t\), a \(j\)-minor needs at least \(j-1\) high-row entries, and one using the low row and \(j-1\) high rows attains valuation \(m-1+(j-1)(p+m-1)\). The determinant supplies the last exponent.

## Independent matrix control

I checked eight full tensor-binomial evaluation matrices at center \((1,\ldots,d)\), using \(p=3,5\) with \(d=1,2,3\) and \(p=7\) with \(d=1,2\). Every exponent matched. For \(p=5,d=3\), the \(286\times286\) matrix gave

```text
exponent       0  2  3  4  5  6  7  8  9 10 11 12
multiplicity  10 10 15 18 22  9 26 40 49 62 19  6
```

The standard-library replay constructs the value matrix directly. Passing from these values to target Newton coefficients is a unit-triangular basis change.




The theorem covers the full integer-valued lattice at degree \(2p\) and equal radius one. Higher degrees and mixed radii are outside this computation.
Extends #1383. Run `python3 -I -B verify.py`.
