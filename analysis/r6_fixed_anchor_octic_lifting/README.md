# Fixed-anchor D16/e8: the 66 frozen octic residues do not lift

Take the four identities (A−a_i)(B−b_i)−C²=y_i², where
a=(1,5,25,125), b=(9,81,1,729), (A,B,C)(0)=(450,7578,609),
and y(0)=(1740,1722,1688,1362). All matrix polynomial degrees are at most
16 and all four root degrees are at most 8. Negating the last root is an
exact symmetry, so the negative anchor has the same result.

For every degree-8 residue in the supplied list of 97 mod-11 orbits
(with simultaneous unit scaling of the polynomial parameter), there is
no lift to a solution mod 11³ of the full system. Exactly 51 fail already
mod 11²; the other 15 have mod-11² lifts but no mod-11³ lift.

Run `python replay.py` from this directory (standard library only).
The replay checks the list hash and orbit degree counts, verifies the
reconstructed matrices against the frozen representatives, retains all
32 root coefficients, and recomputes the two coefficientwise Hensel
gates. It writes intermediate certificates into a temporary directory.

For the elimination, put q_i=y_i²−a_i b_i and K=AB−C². The last three
rows uniquely recover A,B,K since their coefficient determinant is a
unit (up to sign, 22560). The coefficient of degree j in C² equals
1218 C_j plus already known products; thus C with constant term 609 is
determined recursively through degree 16. The remaining constraints are
the nonconstant coefficients of sum_i (705,−571,−189,55)_i y_i² and the
degree 17–32 coefficients of AB−K−C². The constants hold at the anchors.
This gives the entire system, not a truncation of higher constraints.
A first nonzero root coefficient in degree j∈[1,8] can be fixed to its
chosen lift by scaling the parameter by a principal unit: j is a unit
mod 11, so this does not omit any modular solution. Both remaining
digits are tested by the full normalized Jacobian; when the first digit
has solutions all of its affine cells are checked.

The frozen source came from two completed finite-census implementations
(C++ and FLINT), whose recorded complete root/matrix-set digest was
`760f5a9e1ddfb0d659b0c2488e4fbe3c9bdca3de7f56fb3a249f0ae23190e40b`.
Their archived outputs were revalidated, and the full lift gate was
recomputed. This compact replay does not rerun either finite-field
enumerator, and its claim about the lift gate is restricted to the given
list. It does not exclude lower-degree residue classes, prove closure of
D16/e8, or force degrees 7–8 of an exact lift to vanish. It is not a real
or integral representation claim.
