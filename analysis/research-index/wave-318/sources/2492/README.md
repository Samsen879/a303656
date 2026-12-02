# Frozen H91 relative-order eliminant

This unit slice retains the native signed depth and all physical labels. It can intersect the all-top label, but **does not** certify the complete all-top block or full stock.

Use the frozen E,S, g=gcd(E,S), C=S/(657g), d=C/275, e0=15gd, and lambda=(3+sqrt(10))^2. The signed reads are V_d^-=D_(e0)(38)-1 and V_C^-=D_(275e0)(38)-1. The matched spectral orders are 9*5^a*r and 99*s, a=1,2, r,s|d. The existing signed bad-prime guard excludes primes dividing 2*3*5*7*11*19*23*31*C; the verifier replays this guard (and does not factor the signed numbers).

Let alpha_1,alpha_2 be the two spectral eigenvalues. Their traces t_1,t_2 satisfy t_1+t_2=-356 and t_1*t_2=49284. For w=alpha_1*alpha_2 and w'=alpha_1/alpha_2, the sum of the two relative traces is t_1*t_2 and their product is t_1^2+t_2^2-4=28164. Thus the relative traces are the roots of G(Y)=Y^2-49284Y+28164.

Let D_n be the Dickson trace (D_0=2, D_1=Y, D_(n+1)=Y D_n-D_(n-1)). For odd n define K_n as the absolute quadratic norm modulo G of 1+sum_(j=1)^((n-1)/2) D_j(Y). Equivalently K_n^2=|Res(G,D_n-2)|/70400, because G(2)=-70400. Set
     
    J_h = K_(2475h) K_(9h) / (K_(225h) K_(99h)),  h|d.

For odd m>1, the real-cyclotomic trace factor Psi_m satisfies Phi_m(z)=z^(phi(m)/2) Psi_m(z+z^(-1)). Factoring (z^n-1)/(z-1) proves that K_n is the product of the absolute norms of Psi_m for m|n, m>1. Inclusion-exclusion shows the quotient J_h is exactly the integer product for m|2475h with both 5 and 11 dividing m. The sum of phi(m) on the retained set is (225-9)(11-1)h=2160h. Each trace-factor root lies in [-2,2], and the two roots of G lie in (0,1) and (2,49284). Thus each pair of distances has product below 3*49286<2^18, giving log_2 J_h < 19440h.

At a genuine matched prime with depth k, the original spectral powers are unity to depth k in the same unramified residue extension. Thus each relative direction raised to 2475h is unity to depth k if its residue order divides 2475h: its residue order is prime to p, and t^M-1 and t^m-1 have equal valuations at a root of order m|M whenever p does not divide M. More explicitly, the spectral exponents imply both relative powers to lcm(9*5^a*r,99*s) are unity modulo p^k, and both this lcm and 2475h are prime to the matched prime by the guard. Bezout combines the two residue order divisibilities, or equivalently the Teichmueller split removes the prime-to-p multiplicity. In both relative directions, the exclusive 5^a and 11 parts survive, since d is coprime to 330. For a direction whose order m divides 2475h, Phi_m(w) has that full valuation: all the factors for proper divisors are units. The valuation transfers without loss to Psi_m and then to its integral quadratic norm. The exact integer product retains this factor even if other retained factors overlap; nothing has to be inferred from a finite local scan.

The independently replayed results are:

| h | Bits of J_h | gcd(J_h,V_d^-) | gcd(J_h,V_C^-) |
|---:|---:|---:|---:|
| 1 | 16838 | 1 | 1 |
| 13 | 218865 | 1 | 1 |

At h=13 this eliminates any matched phase for which all relative-direction stock primes other than 13 cancel in either one direction. It does not assert that one of the two directions necessarily has this cancellation. No result for the remaining all-top phases, full G_9 or H_B is implied. See [#2488](https://github.com/Samsen879/a303656/pull/2488) for the independent principal-anchor antichains, not used as substitutes for this relative product.

Replay: `g++ -O2 verify.cpp -lgmpxx -lgmp -o verify && ./verify`.
