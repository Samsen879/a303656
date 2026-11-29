# Two integral witnesses of the same C change its bounded compression spectrum

Use the original rank-7 cofactor and original primitive witness v=(x,y,2370) as pinned in the checker by exact integer identity and SHA-256. For n_±=(1,−1,±1), the reflections v_±=((3I−2 n_± n_±ᵀ)v)/3 are integral because n_±·v is divisible by 3. They have the same norm C and are both primitive. The checker builds saturated orthogonal lattices independently from a Bezout basis and proves their reduced shortest lengths are all different. For the spectral discriminant (A+B)²−4C of the reduced binary Gram, original and minus witness have residues (1,2) mod 3 and (3,0) mod 5 respectively. Their ratio is therefore not a rational square, even though the binary-lattice determinant stays C.

## Transferable bounded spectral test

Write T as at most two active rows plus rows P orthogonal to the witness. As in [#199](https://github.com/Samsen879/a303656/pull/199), simultaneous TᵀT=kI and at most two active rows force PᵀP to have eigenvalue k. Fix the original threshold K=A_original+B_original+2D_original. In rank one the primitive direction of P must have integer square norm below K, by the cross-product argument of #199.

For rank two, enumerate all primitive directions (i,j) of Q(i,j)<K in the saturated basis, modulo sign. The bounds i²≤B(K−1)/C, j²≤A(K−1)/C follow by completion of the square (or the dual-basis norm). Group all rows of a direction, summing their squared integral contents to a nonnegative multiplicity c_d. Trace t=Σ c_d Q(d) is <2K if k<K. With J=Σ c_d c_e det(d,e)² over unordered distinct directions, Cauchy–Binet gives the product of nonzero eigenvalues C J. Thus t²−4CJ must be an integer square when J>0. The finite enumeration uses the exact trace bound, and can safely allow all integer multiplicities even when some are not realized by a particular T.

The original, plus, and minus witnesses have 3, 3, and 4 short directions respectively. All short directions are non-square; all 31, 20, 37 rank-two templates are excluded by explicit modular square tests. For both new witnesses this proves k≥K directly, rather than inheriting a weaker bound through a denominator-3 transformation. There is no lower bound for all other representations of C. The original rank-7 cofactor remains UNKNOWN. A non-square discriminant for this bounded test is not an odd inert factor certificate.

Run `python3 verify.py` with assertions enabled. All inputs and operations are exact.
