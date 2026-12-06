# A short independent dual certificate for the signed-band allocation

This proof explains the inherited allocation used after the new three-halves
band substitution.  It also closes the precise all-real-X quantifier without
claiming monotonicity of an exact finite-prefix phase error.

Let there be n bands, nonnegative actual test energies e_i, positive discrepancy
majorants d_i, and nonincreasing tail caps R_0,...,R_n=0 such that

    sum_(k=i)^(n-1) e_k <= R_i.

The signed Cauchy--Schwarz expression to bound is

    2 sum_i sqrt(d_i e_i).

For any nondecreasing positive sequence theta_0,...,theta_(n-1), weighted
AM--GM followed by summation by parts gives the certificate

    2 sum_i sqrt(d_i e_i)
      <= sum_i(theta_i e_i+d_i/theta_i)
      <= theta_0 R_0
          +sum_(i=1)^(n-1)(theta_i-theta_(i-1))R_i
          +sum_i d_i/theta_i.                         (1)

No assumption about which energy tails saturate is made.

Partition the indices into adjacent pools.  For a pool [a,b), set

    M=R_a-R_b, D=sum_(i=a)^(b-1)d_i.

If its slopes M/D are nonincreasing from left to right, take the constant
theta=sqrt(D/M) on each pool.  The sequence is nondecreasing, so (1) applies.
Its telescoping first terms equal the sum of theta*M over pools.  Thus

    signed <= 2 sum_pools sqrt(M D).                 (2)

Pool adjacent increasing slopes to obtain precisely such a partition.  The
producer-independent verifier and the frozen-source replay use different
algorithms to find it, but (1) verifies the output of either.  Zero-mass suffixes
can be removed because their actual energies vanish; equivalently use a limit
theta->infinity there.  In the frozen gates the displayed pools all have
positive mass.

## Entire real half-line

All prime bands, Q, the threshold, and the test caps R_i are fixed.  If c>=c0,
the proven cyclic envelopes, transient terms and final complete-Q_I envelope
give d_i(c)<=d_i(c0).  There are two rigorous ways to reuse the endpoint gate:

1. Keep the old numbers d_i(c0) as valid discrepancy upper bounds for every
   later c, then apply (2) literally unchanged.
2. Keep the actual dual multipliers theta_i(c0), not merely the pool boundaries,
   in (1).  Its only c-dependent sum is sum d_i(c)/theta_i(c0), which decreases.

It is unnecessary, and in general unjustified, to keep only pool boundaries,
recompute theta=sqrt(D(c)/M), and assume the new multipliers remain ordered.
The existing endpoint cap does not need that stronger assertion.  Exact source
phase errors themselves can increase as a length crosses a phase boundary;
only the certified envelopes above are used.
