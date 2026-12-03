# Exact original block-30 divisibility by two modular reads

Let x=3^24, C=Phi_2736(3)=Phi_114(x), a=651169, and M=C/a, the actual owner-30 stock pinned in [#3206](https://github.com/Samsen879/a303656/commit/ee92b993a1db9dccd5a33b3b933a72e28e727619). For every positive integer u, with no primality hypothesis, u divides M if and only if both conditions hold:

1. 3^1368 is congruent to -1 modulo a*u.
2. gcd(a*u, (3^72+1)(3^456+1)) = 1.

Put D=(x^3+1)(x^19+1). The cyclotomic identity gives x^57+1 = C*D/(x+1). The polynomial x+1 divides D/(x+1). If a prime divided both C and D, it would also divide D/(x+1) evaluated at the same integer: use divisibility by x+1 if that vanishes, or cancel the unit otherwise. Then x would be a repeated root of X^57+1 modulo that prime. Only 3 and 19 can occur. At 3 the denominator is a unit; at 19 x=7 and numerator and denominator in the defining quotient for C are both 16, yielding C=1. Thus gcd(C,D)=1. Any v divides C exactly when v divides x^57+1 and gcd(v,D)=1. Set v=a*u.

For genuine prime p at or above the native floor 296728550909, the equivalent shorter condition is that the multiplicative order of 3 modulo p is 2736: p cannot divide either a or 2736, so distinct cyclotomic factors have disjoint root sets. The pinned authentic stock then implies e=E*p divides N. Both original square equalities must still be tested on the literal quotient; this criterion is not a new window exclusion.

In actual j=5 state 267, u=619905070305084409208929 passes the square sieve and shares 651169 with C, but is coprime to the original stock. The native proof retains the failed original N mod (E*u). Thus a nontrivial gcd against the complete cyclotomic is not an ownership certificate.

Replay the illustrative scalar controls with python3 -I -B check.py; the exact universal equivalence is the elementary proof above.
