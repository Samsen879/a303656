# Certify joint-order isolation for the original rank-7 cofactor

For the original N0=3^540+5^270+7986363 and rank-7
residual at (113,200), write C=(N0−3^113−5^200)/(441*39929).
Exact integer GCD tests isolate C from all 199530 other positive
residuals. Also, for every prime p dividing C, all 199629 values
9^i 25^j mod p, 0≤i≤540 and 0≤j≤368, are distinct. Indeed any
collision reduces to a nonzero difference of exponents and either
9^a 25^b=1 or 9^a=25^b (after choosing signs and inverting units).
The corresponding integers are proved coprime to C. In particular
the lcm of the two multiplicative orders is at least 199629.

Run `python replay.py`. It checks the exact rectangle plus the
c=540 positive edge, and independently verifies two composite
controls with the same concrete coprimality and order tests, unit
phase mod 8, no prime factor ≤1e9, and opposite two-square status.
The controls test structural criteria and are not substitute targets.
The original rank 7 remains unknown; no factorization or verdict
is claimed here.
