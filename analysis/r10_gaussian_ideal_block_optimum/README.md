# Optimal Gaussian ideal-block norm reduction without integer factoring

Let m>0 and z_1,…,z_r be nonzero Gaussian integers, each with m dividing its norm. Define tau_m(z)=gcd(m, Re z, Im z, Nz/m) when z is such a valid input. Let h=gcd in Z[i] of m,z_1,…,z_r, D=Nh, g=gcd(m,D), and mu=D/g. Among **all** nonzero z in the ideal (h) with m|Nz, the smallest tau is mu, in ordinary order and divisibility. No assumption m|D is needed. The algorithm constructs an actual Gaussian divisor delta of m with N(delta)=m mu and generates a norm certificate for m/mu. Thus m is a two-square norm if and only if mu is.

## Proof and construction

The one-input identity from [#181](https://github.com/Samsen879/a303656/pull/181) is
```
N(gcd_Z[i](m,z))=m tau_m(z).
```
It follows prime by prime: for a split prime with both Gaussian valuations s,t and rational exponent e in m, the left exponent is min(s,e)+min(t,e) and the right exponent is e+min(e,s,t,s+t−e). At an inert prime the exponent is 2 min(e,s)=e+min(e,s,2s−e). At the ramified prime 2 it is min(2e,s)=e+min(e,floor(s/2),s−e). These identities use the input condition m|Nz.

For valid z in (h), let gamma=gcd(m,z). Because h|gamma, D divides m tau_m(z), so mu divides tau_m(z). To attain it, put q=m/g and w_j=z_j/h. Since h divides both m and D, Bezout gives h|g; hence q divides m/h as a Gaussian integer. Then q|Nw_j and gcd_Z[i](q,w_1,…,w_r) is a unit (already true with m/h in place of q). In particular gcd_j tau_q(w_j)=1, because a rational prime dividing all tau would divide q and all w_j. The one-input identity provides beta_j=q/gcd(q,w_j) with norm q/tau_q(w_j); these integer norms have lcm q.

To merge any two Gaussian norm certificates a,b without integer factorization, let d_1=gcd(a,b), d_2=gcd(a/d_1,conj(b/d_1)). The norm of d_1 d_2 is gcd(Na,Nb): the first gcd accounts for identical prime orientations, and after their removal only opposite orientations of split primes can still contribute to a rational norm gcd. The product (a/(d_1 d_2)) b gives the lcm. Merging all beta_j yields beta with N(beta)=q, and beta|q by conjugation. Thus delta=h beta divides m and attains the lower bound.

The attainable values are exactly mu u, with u a norm dividing m/mu. For necessity, gamma/h is an integer of norm q(tau/mu), so tau/mu is an integer quotient of two norms and is itself a norm; tau|m. For sufficiency, take a certificate for u and apply the same two-orientation gcd to it and m/delta. This constructs a divisor alpha of m/delta with norm u. Using z=delta alpha attains mu u. None of these steps assert that an arbitrary parameter family attains its ideal closure optimum.

## Controls and scope

For m=125 and z=15±20i, the common gcd has norm 25 and mu=1, so the block certifies all of 125. For m=1875 and z=30±165i, the common gcd has norm 225 and mu=3, correctly leaving the inert obstruction. Both cases violate m|D. The invalid inputs 1+4i and 4 at m=33 have joint unit ideal but norms 17 and 16; they are rejected, not used to certify this non-norm. Run `python3 verify.py` with assertions enabled. It replays these cases and 160 independently selected smaller blocks with direct tests on the Gaussian ideal. Applying this method to the original rank 7 still requires valid inputs with C|Nz_j; the coordinates of an arbitrary three-square decomposition are not such a block.
