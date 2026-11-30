# Sparse mixed-depth CRT separator contraction on a genuine frozen triple

The frozen primes \(11027,30119,42403\) form a genuine three-factor component with separator \(k\bmod37^2\). Their periods are \(37\cdot149,\ 37^2,\ 37\cdot191\). The sparse trie contracts this separator using **nine nodes instead of 1,369 residue entries** and gives exact joint passing density
\[
\boxed{\frac{5704197376126235521}{5716239301363655940}}.
\]
The product of the three marginal densities overestimates this by \(98212662498794917/93906379242802139782320\). [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Sparse contraction at mixed depths

For a separator \(t\bmod\ell^D\), suppose each message has a default plus finitely many rational corrections on cylinders \(t\equiv r\pmod{\ell^a}\), with \(a\le D\). Insert the cylinder prefixes in a trie, reading the least significant digit first. At a node \(v\) of depth \(a\), apply its corrections to the inherited factor values and let \(P_v\) be their product. If \(v\) has \(c_v\) listed children, its direct contribution is
\[
(\ell-c_v)\ell^{-(a+1)}P_v.
\]
Then recurse on the listed children. Each missing child represents a cylinder with no further correction, so these contributions partition the whole separator and give its exact uniform average.

A useful case is a valuation-parity factor whose root matches the first \(a\) separator digits along one path. If the first mismatch is at digit \(r<a\), its value depends only on \(r\). At full agreement it takes the conditional tail probability. Encode the factor by its value on a mismatch at digit zero, followed by successive differences along the root path. One path and at most \(a\) updates represent the factor, including the alternating parity cases.

For \(m\) factors, \(E\) correction records, and \(N\) stored nodes, traversal uses \(O(m+E+N)\) rational operations. Maintain the product of nonzero factors and a zero count, updating only the factors that change at each node. Direct construction takes at most the sum of the listed prefix lengths in digit operations, and a nested root path can be inserted once. These are arithmetic-operation bounds. Rational bit sizes and the number of distinct prefixes produced by eliminating other variables remain costs.

## Native three-factor check

All six root addresses have a transverse first carry. For \(T_p=37^{a_p}m_p\), the private moduli \(m_p p\) are pairwise coprime and prime to \(37\). After integrating the private variables, each root address contributes a decrement \(p/[m_p(p+1)]\) on its separator prefix.

| Prime | Actual period | Determinant-root addresses | Separator prefixes |
|---:|---:|---|---|
| 11027 | 5513 | \(2276,4583\) | \(19,32\bmod37\) |
| 30119 | 1369 | \(1164,1366\) | \(1164,1366\bmod1369\) |
| 42403 | 7067 | \(2571,2993\) | \(18,33\bmod37\) |

The two depth-two addresses begin with digits \(17,34\), so the six cylinders are disjoint. That makes all three obstruction events mutually exclusive, despite the different period lengths. The trie has one root, six first-digit nodes, and two second-digit nodes. I checked its result against dense averaging over all \(37^2\) residues. I also checked a synthetic nested case with overlapping corrections and a factor that goes to zero and then becomes nonzero again.

The component isolation was verified for the active inert-prime panel through \(42403\). This density concerns the three local tests. It does not decide integer square directions.

## Replay

Run from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run the standalone verifier in this directory. Exact local finite component only.
