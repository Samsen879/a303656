# One cofactor-aware criterion for all six original D13 stocks

Let b run through owners (29,30,31,32,33,35). The native pairs (b,n), where n is the corresponding primitive order, are (29,2448), (30,2736), (31,5168), (32,7344), (33,8208), (35,46512). Set m=n/16 and let M be the literal original stock of that owner. The exact cofactor K=Phi_n(3)/M is listed and independently derived from the archived bytes in check.py.

For every positive integer u,
u divides M if and only if 3^(n/2) is -1 modulo u and gcd(u,K*R)=1, where R is the product of 3^(n/(2*l))+1 over primes l dividing m. Equivalently, use the modulus K*u and test gcd(K*u,R)=1. The second version does not need K and M coprime.

For odd m, 3^(8m)+1 is the product of Phi_(16d)(3) over d|m. Each proper divisor d is in some m/l, so the product of the lower factors has exactly the prime support of R. A prime shared by the top with a lower factor would make 3 a repeated root of X^(8m)+1, leaving only 2, 3, 17 and 19 for these six orders. At 3 the sum is a unit. At 19 the even power of 3 belongs to an odd-order subgroup, hence is not -1. At 2 the exact valuation of the sum is one, already in Phi_16(3). Where 17 divides m, its exponent in m is one and m>17: LTE gives valuation two, already absorbed by Phi_16(3)*Phi_272(3)=3^136+1 among the proper factors. This proves coprimality of the top and lower product. Removing the authenticated cofactor proves both assertions.

For native primes p>=296728550909 the exact criterion is ord_p(3)=n and p does not divide K. One may omit the cofactor guard for owners 30,31,33,35 because their K lie below the floor. It is essential for 29 and 32: the archived removed primes 689735055169 and 1069228162081 have genuine orders 2448 and 7344 respectively, yet are absent from the corresponding native stocks. See the removed factor arithmetic at [#2554](https://github.com/Samsen879/a303656/pull/2554).

The actual M29 has the negative half-power sign of owner 32, because 7344=3*2448, while gcd(M29,M32)=1. Neither a half-power sign nor another owner's gcd test determines ownership. This establishes arithmetic ownership only; the physical cut, exact quotient and both original squares still apply.

Run python3 -I -B check.py STOCKS_JSON with the exact native input from the overlay described in [#3203](https://github.com/Samsen879/a303656/pull/3203).
