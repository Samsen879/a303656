# Exact primality of the rank-7 companion N

The exact companion N=C−2370², not C itself, is an 832-bit prime. This standalone bundle contains a readable 38-row ECPP certificate and standard-library verifier. Run `python3 -I -B verify.py`. The last subproblem is proved by Pocklington, and each elliptic-curve step checks nonzero discriminant, affine inverses and a finite nonzero point of certified prime order; Hasse's bound excludes any factor at most sqrt(n) at that step.

This confirms the prime input in the original-order class-group approach. It does not supply a new 2-torsion class, a factor of C, a two-square verdict for C, or a decision of T.
