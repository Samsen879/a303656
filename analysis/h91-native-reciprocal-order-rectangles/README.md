# Three reciprocal-cyclotomic exact-order rectangles for frozen H91

Read `ROOT_REPLAY.txt`; the standalone GMP replay is `c++ -O3 -std=c++17 verify.cpp -lgmpxx -lgmp -o verify && ./verify`. The result is restricted to the original frozen H91 phase and the listed 24 exact orders. It is not a positive witness for rational w1 and is independent of the sizes of the supporting primes.

Write B=W², W=4443+1405 sqrt(10), of norm -1, and x for the rational coordinate. For odd H use L(H,0)=x(W^H); for H=2^a H_odd and 2 <= b <= a use L(H,b)=product over s=b,...,a of x(B^(H/2^(a-s+2))). For pairwise coprime odd axes d_i dividing H, let Q be the inclusion-exclusion product of these L values at H divided by every subset of the axes.

For m>2 put R_m=B^(-phi(m)/2) Phi_m(B), a rational integer: conjugation fixes it. Expanding B^H-1 for odd H together with 2x(W^H)=W^H-W^-H, and expanding B^(2k)+1 in 2x(B^k)=B^-k(B^(2k)+1), shows that Q is exactly the product of R_m for the selected 2-ranks and m|H with m not dividing H/d_i for all axes. The common scalar factors cancel in the nonempty inclusion-exclusion. This also shows exact divisibility of B^H-1 in the quadratic integer ring. Away from H and the bad reduction primes, if ord(B mod p)=m is selected then p|Q. The excluded small primes 7, 37, 41 are evaluated directly. Bonferroni or prime-size approximations are not needed.

For each row, the selected original-order subset and root gcd are:
- H=142065, odd, axes 11,41: 6765, 9471, 15785, 20295, 28413, 47355, 142065; 1,652,783 bits; gcd one.
- H=233100, 2-rank 2, axes 25,37: 6660, 11100, 15540, 25900, 33300, 46620, 77700, 233100; 1,428,004 bits; gcd one. Axis 25 retains both positive 5-adic ranks.
- H=149184, 2-ranks 5,6, axis 37: 7104, 8288, 10656, 16576, 21312, 24864, 49728, 74592, 149184; 1,428,004 bits; gcd one.

Each selected quotient kills B^H-1, each H divides the frozen twice-phase period, and normalized y² is (x((A^j B^n)^2)-1)/20. The root gcd of 4y^4+36y²+125 therefore applies throughout the original phase. An order-99 positive control keeps prime 199, and adding axis 41 removes it; the bare clock and the literal ordinate have different depths, 1 versus 2. Related earlier single quotient: #2660.
