# Fixed-anchor Gram exclusion: degree 16 with degree-10 determinant roots

Write \(M=\left(\begin{smallmatrix}A&C\\C&B\end{smallmatrix}\right)\), \(D_i=\operatorname{diag}(a_i,b_i)\), with ordered pairs \((1,9),(5,81),(25,1),(125,729)\). Fix \(M(0)=\left(\begin{smallmatrix}450&609\\609&7578\end{smallmatrix}\right)\), and require \(M-D_i=U_i^\mathsf{T}U_i\) for polynomial matrices over \(\mathbb Q\). There is no such \(M\) of degree 16 for which the first three determinant roots have degree 10. The degree-8 half-boundary is not addressed.

## Reduction to one finite gate

The roots satisfy \(y_i^2=(A-a_i)(B-b_i)-C^2\). The first three shifted matrices are positive definite for real \(t\), as \(M-D_3\) is positive semidefinite and \(D_3-D_i\) positive definite for \(i<3\). Choose the first three roots positive on \(\mathbb R\); their constants are \(1740,1722,1688\). If they have degree 10, their signs agree at leading degree and the fourth root likewise has degree 10: the differences of root squares have degree at most 16. Choose the fourth leading sign positive, leaving the two possibilities \(\pm1362\) at zero. Dividing pairwise root-square differences by the root sums bounds every difference \(h_i=y_i-y_0\) by degree six. Thus degrees 7 through 10 agree across all roots.

With \(r=(705,-571,-189,55)\), direct expansion gives \(\sum_i r_i y_i^2=4782240\) and \(\sum_i r_i=0\). Writing \(R=\sum_i r_i y_i\) gives \(2y_0R=4782240-\sum_i r_i h_i^2\), hence \(\deg R\le2\).

It suffices to exclude all nonconstant \(\mathbb Q_{11}[t]\) solutions of these determinant equations with \(\deg A,B,C\le16,\ \deg y_i\le10\), the common layers, the degree bound on \(R\), and either sign at the fourth anchor. For this use the totally ramified extension defined by \(\pi^{2520}=11\). For nonzero root coefficients of positive degree \(j\), the minimum of \(v_\pi(y_{ij})/j\) is an integer by divisibility of 2520. Rescale \(t\) by \(\pi\) to the negative of this minimum. All root coefficients become integral, with at least one nonconstant coefficient a unit. Three rows recover \(A,B,AB-C^2\) with only unit denominators at 11 (determinant up to sign 1512). Then Gauss valuation applied to \(C^2\) proves integrality of \(C\). The reductions therefore give a nonconstant finite-field solution with all the same upper bounds and anchors.

In \(\mathbb F_{11}\), the invertible change \((y_0,y_1,y_2)=X(1,1,1)+Y(3,1,7)+Z(10,8,9)\) rewrites the cofactor identity as \(XY+Z^2=6\). The anchor is \((8,9,0)\), \(Y\equiv R\), and \(\deg(X,Y,Z)\) componentwise is bounded by \((10,2,6)\). For \(Y=9\), the bound on \(X=(6-Z^2)/9\) forces \(\deg Z\le5\). For nonconstant \(Y\), every irreducible factor has even degree since 6 is nonsquare and is congruent to \(Z^2\) modulo that factor. Thus \(Y\) must be an irreducible quadratic with constant 9. Enumerate both roots of 6 modulo \(Y\) and all quotient polynomials of degree at most four with the constant chosen to give \(Z(0)=0\). This gives \(11^6=1771561\) triples. Canonical rescaling \(t\mapsto u t\) for \(u\in\mathbb F_{11}^\times\) gives 177173 distinct orbits.

To complete a triple, put \(P=(y_1^2-y_2^2)/20-19\), \(J=(5y_1^2-y_2^2)/4-500\), and \(U=2A+(P-101)/4\). Subtracting rows gives \(B=P+4A\), \(AB-C^2=J+101A\). Direct substitution then gives
\[
[80(U-C)][80(U+C)]=[(y_1+y_2)^2+1600][(y_1-y_2)^2+1600].
\]
Both factors have degree at most 16. The first has anchored constant 2 modulo 11; the second is its exact complement. Enumerate all eligible divisors of the right side, reconstruct the matrix and test the anchored fourth square, both signs, common layers, and all four identities. With certification enabled, the factorization routine checks each factor's irreducibility and recomposition; random splitting is only a search for candidates, not a correctness assumption. The only output is the constant anchor, contradicting the nonconstant reduction.

## Replay

From a disposable run directory, compile with **g++ -O2 -std=c++17 analysis/r5_gram_s10/r5_gram_s10.cpp -o scan10**, using the source path relative to the repository as appropriate. Run **./scan10 --certify** without disabling assertions; it writes hits10.jsonl. Expected: all=1771561, orbits=177173, hits=1, nonconst=0, e10=0. The checker covers the finite gate; the weighted reduction above is needed for characteristic zero. A fresh full R5 replay and a separate standalone compiled run provide arithmetic checks, not a claim about other anchors, the degree-8 boundary, the earlier root-6 classification, or the original conjecture.
