# Constructive optimal literal-grid point evaluations at degree 2p

An optimal design is available in closed form. Assign each literal grid index \(\gamma\) an activation exponent \(\tau(\gamma)\) by the rules below. To recover the restricted polynomial function modulo \(p^k\), query exactly
\[
\boxed{\quad f(a+p^R\gamma)\quad\text{for}\quad |\gamma|\le 2p,\ \tau(\gamma)<k.\quad}
\]
Here \(p\) is odd, \(R=(r_1,\ldots,r_d)\) has positive integer entries, and \(p^R\gamma\) denotes componentwise scaling. The design is nested in \(k\) and is optimal even against adaptive point queries.

## Literal node rule

Write \(m=|\gamma|\) and \(w=R\cdot\gamma\). Call coordinate \(i\) high when \(\gamma_i\ge p\).

| Grid index \(\gamma\) | Activation exponent \(\tau(\gamma)\) |
|---|---:|
| No high coordinate, \(m=1\) or \(3\le m\le p+1\) | \(w-1\) |
| No high coordinate, \(m=2\) | \(w-2\) |
| All other indices without a high coordinate | \(w\) |
| \(2p e_i\) | \(w+2\) |
| \((2p-1)e_i\) | \(w+1\) |
| \((2p-1)e_i+e_j,\ i\ne j\) | \(w+\mathbf 1_{r_i>r_j}\) |
| \(p e_i+p e_j,\ i\ne j\) | \(w+1+\mathbf 1_{r_i=r_j}\) |

Every remaining index has a unique high coordinate \(i\). Set \(\alpha=\gamma-(p-1)e_i\). If \(|\alpha|\le2\), use \(\tau=w\). Otherwise let \(j_*\) be the **largest coordinate index** among those of maximal radius in \(\operatorname{supp}\alpha\). Use
\[
\tau(\gamma)=w+\mathbf 1_{i=j_*}.
\]
The tie convention corresponds to ordinary lexicographic order on grid indices.

## Why the rule works

Let \(A\) be the image lattice under restriction inside the target integer-valued lattice \(L\). Both lattices have total degree bound \(2p\). Use the saturated target basis \(b_\gamma=z^\beta\prod_i h_i^{q_i}\), with \(h_i=(z_i^p-z_i)/p\) and \(\gamma=\beta+pq\), \(0\le\beta_i<p\). To test injectivity at precision \(p^k\), it suffices to test the subgroup killed by \(p\) in \((A+p^kL)/p^kL\). After dividing by \(p^{k-1}\) and reducing modulo \(p\), this subgroup has a basis with distinct **leading indices** \(\gamma\) precisely at the nodes \(\tau(\gamma)<k\).

Here is how the leading indices follow from the block reductions.

- **Linear and square axes.** The pivots occur in the basis rows with indices \(e_i,p e_i,(2p-1)e_i\) and \(2e_i,(p+1)e_i,2p e_i\), respectively. The ratios used to clear other rows are divisible by \(p\). Thus the pivot directions reduce to the individual basis rows, with their respective Smith exponents.
- **Pair block.** The low pivot and the two single-\(h\) pivots likewise give their individual rows modulo \(p\). On the two spill rows and the product row, the exact remaining matrix is
  \[
  \begin{pmatrix}
  0&p^{e_-}&0\\
  0&0&p^{e_+}\\
  p^{f+2}/(AB)&p^{f+1}/B&p^{f+1}/A
  \end{pmatrix},
  \]
  where \(r\le s\), \(e_-=(2p-1)r+s,\ e_+=r+(2p-1)s,\ f=p(r+s)\), and \(A,B\) are units. The first spill pivots at \(e_-\). At equal radii the second spill pivots at \(f\), leaving the product at \(f+2\). At unequal radii \(e_+\ge f+2\), so the product pivots at \(f+1\), leaving the slower spill at \(e_++1\). All cross-row clearing ratios here are divisible by \(p\). This identifies the actual rows even when their activation order differs from the order of the original pivots.
- **Ordinary attached block.** Clear the low row using the high column indexed by \(j_*\). Write \(d_i=R\cdot(\alpha+(p-1)e_i)\). After splitting off the low pivot, each other high direction has the form \(p^{d_i}(b_{\gamma_i}+c_i b_{\gamma_{j_*}})\), where \(v_p(c_i)=d_{j_*}-d_i\). The last direction is a unit times \(p^{d_{j_*}+1}b_{\gamma_{j_*}}\). At a tie, \(\gamma_{j_*}\) is lexicographically smaller than every other tied index, so each surviving combination has leading index \(\gamma_i\).

The selected index set \(J_k\) is coordinatewise downward closed. For a single-high index, the activation time is either its weight or its weight plus one, and any single-high predecessor loses at least one in weight. A low predecessor has activation time at most its weight. The two-denominator indices activate at least one above their weight, which covers all their immediate predecessors. Among low indices, the only adjacent degree step where the discount increases is from degree one to degree two, and the added coordinate has radius at least one.

Every \(b_\gamma\) has tensor Newton expansion supported on indices coordinatewise at most \(\gamma\), with unit coefficient at \(\gamma\). The leading-index basis therefore has an invertible triangular Newton coefficient matrix on \(J_k\). A Newton basis function indexed outside \(J_k\) vanishes at every node in \(J_k\), by downward closure. Evaluation at the selected nodes is consequently injective on the subgroup killed by \(p\), hence on the whole finite module.

For optimality, that subgroup has \(\mathbb F_p\)-dimension \(|J_k|\). Each point evaluation contributes at most one \(\mathbb F_p\) constraint there. For an adaptive algorithm, follow the transcript of the zero function. With fewer than \(|J_k|\) evaluations, a nonzero element killed by \(p\) produces that same transcript.

## Mixed-radius control

I checked the selected rows by modular Smith elimination on literal tensor-binomial value matrices. For \(p=3,\ R=(1,3)\), all precisions \(1\) through \(20\) matched the full-grid image. At \(k=14\) the design uses **23 of 28 nodes**, and both images have order \(3^{180}\). The selected rows are
\[
\begin{array}{c|ccccc}
\gamma_2&0&1&2&3&4\\
\max\gamma_1&6&5&4&3&0
\end{array}
\]
with each row starting at \(\gamma_1=0\). The pair-product node \((3,3)\) is selected, while the slower spill \((1,5)\) is absent. I also checked \(p=3,\ R=(1,2,2)\) at four precisions and \(p=5,\ R=(2,1)\) at four precisions.

This standalone check uses the literal 23-node list and compares it with the full grid. The center is \((1,2)\).




The design concerns degree at most \(2p\) on positive-radius product disks. It makes no assertion about native charts.
Uses the exact mixed-radii pivot blocks of #1389. Run `python3 -I -B verify.py`.
