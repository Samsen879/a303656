# A sparse exact finite CRT count for frozen H91 valuation rows

For any finite family of selected odd valuation shells on the original t progression, express a shell as one residue ball minus its uniquely lifted child (as in [#3182](https://github.com/Samsen879/a303656/pull/3182) and the two-row treatment [#3184](https://github.com/Samsen879/a303656/pull/3184)). Thus each row's hit or no-hit indicator is a finite signed list. Multiply these row indicators and sum over one complete common modulus. This is a CRT integer count, not a limiting density or a count over arbitrary clipped intervals.

Split the CRT coordinates by prime power. Within one prime coordinate the residue balls requested by rows are disjoint or nested. Partition them into weighted atoms by subtracting the maximal proper sub-balls; the atom weight is its exact number of residues in the full coordinate domain. Every selected signed term reads a union of atoms and therefore has a binary compatibility with each atom. A finite signed contraction, with selectors at row nodes and weighted atom states at prime-coordinate nodes, is now exactly the CRT integer count. Multiplying the row indicators after fixing all coordinates gives a second derivation of this equality.

The implementation handles forests in the row/coordinate incidence graph. If a row has T_i terms and a coordinate has A_l nonempty atoms, edge messages use O(sum over edges of T_i A_l plus sum of state-space sizes) arithmetic operations after atom construction; the supplied laminar preprocessing is quadratic in the number of observed balls. A supplied bounded-width bag decomposition would also work with separator assignments, but is not implemented by the forest routine, which rejects cyclic graphs. As a dual option when the row-sharing graph has low width, eliminate a prime by keeping the most restrictive compatible ball and its exact weight. The proof is a finite weighted sum and does not require independence between adjacent rows.

Six actual frozen rows are checked at depth caps one and three. At cap one, the exact complete-period pass count is 72879224468447307093604280028355641 out of 74659465538634288313127744741168383, also verified by direct signed CRT. At depth cap three the program visits 636 row/coordinate edge state pairs; direct expansion has 295245 selector tuples. These are different work units, not a timed speedup. The three native rows 3547,13003,66587 share the same tame coordinate 197 and have disjoint read root sets, so their row-sharing graph has a triangle while their incidence subgraph is a tree. The exact complement to their three exclusions is 1−a−b−c; a pairwise tree approximation obtained by deleting the edge between the first and third instead adds ac/(1−b)>0. Literal valuations and original 9/47/e=73 controls are checked. No additional frozen witness follows.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_finite_crt_tree.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
