# No finite inert-prime cover of the protected Pell +10 progression through 100,000,000

Scope: (k=20487+27532j), original protected Pell-250 orbit. A finite panel that has no permanent odd phase always leaves an escape by [#1201](https://github.com/Samsen879/a303656/pull/1201), regardless of shared activation periods. [#1203](https://github.com/Samsen879/a303656/pull/1203) certifies that every inert divisor of the progression multiplier V is always a unit on this orbit; for good p not dividing V, a permanent odd phase requires the native torus Wieferich condition. The excluded bad primes 3, 31 and 43 are among those verified inert divisors; 2 and 5 are not Gaussian inert.

Sieve through 100,000,000 inclusive. Filter by p≡3 mod 4 and (31/p)=1, and omit the three handled bad primes. Every remaining p is coprime to 20. Write D=19+6√10 and B=p−(10/p). The native base is D^20. Both the original unit and D satisfy the norm-one torus relation modulo p. Thus (D^20)^B≡1 modulo p² if and only if D^B≡1 modulo p². The program tests this via direct quadratic-ring exponentiation and an independent Lucas recurrence U_(n+1)=38 U_n−U_(n−1), checking agreement at every retained prime, as well as the mod-p unit relation. The only hit is **643**, which is a guaranteed unit for t+10: its frozen original negative gate is 2t+29, so the residue of t+10 is 317 modulo 643.

Run `g++ -std=c++17 -O3 -Wno-narrowing verify.cpp -o verify && ./verify` with a compiler supporting unsigned 128-bit intermediates. Expected:
```
166256 151332 146726 143927 142004 140403 139064 137690 136904 136163 total 1440469 only 643
```

Any finite panel covering this entire protected progression must therefore use a suitable permanent odd phase at an inert prime **strictly greater than 100,000,000**. It is not shown that such a prime exists or that surviving indices are actual norms. No new positive shift is claimed.
