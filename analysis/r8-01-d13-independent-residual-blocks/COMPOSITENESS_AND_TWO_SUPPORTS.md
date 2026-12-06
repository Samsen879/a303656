# Actual residual R is composite and has at least two distinct prime supports

## Claim and exact identity

This calculation concerns the literal R from the fixed D=13 receiver whose
low 32-bit label is 1694572635. The complete receiver is reconstructed from
the pinned original `axes.json`, `compact_stock.txt`, and `bridge_case.json`.

    m = 22610, g = 3^m, B = 3^92378
    A = (B-g)/2, S = (B+g)/2
    sigma = L_*^2 + T_*^2 = 26(U-B)
    C = sigma/676
    D7 = 4928280609526098125606605
    R = C/D7

R has 146328 bits. Its SHA256 under unsigned lowercase hexadecimal encoding
without a prefix or newline is:

    a0f276f2c644f57abc3f4a4a918fc44c63fe7c159d55c666268e47ae9146b9e2

The complete integer is supplied in `R.hex`; the trailing newline in the file
is not part of this mathematical-integer fingerprint.

**New, computationally certified claim:** R is composite.

**Inherited, independently reverified claim:** R is not b^k for any integers
b>=2 and k>=2.

**Deduction:** R has at least two distinct rational prime divisors. Since
R is the odd norm of the primitive Gaussian integer gamma_R, all its rational
prime divisors are 1 modulo 4. Therefore gamma_R admits a nontrivial
complementary decomposition alpha beta with coprime norms P,Q>1 and P Q=R.
This proves that two independent residual Gaussian supports really exist.
No numerical values of these proper factors are claimed.

## Fixed base-2 certificate

The computation tried only the prescribed base 2. There was no prime-base
scan, trial division of R, factor API, or attempt to extract a proper factor.

The exact 2-adic exponent is

    R-1 = 16 d, with d odd.

The saved integer `base2_odd_residue.hex` is

    x = 2^d mod R, 0 <= x < R.

Its mathematical hexadecimal SHA256 is

    ac3995e1a7f825df753a03099f77f054a418b84dde152497fcd5c9c64c0a06c3

The residues x, x^2, x^4, x^8 modulo R are all different from both 1 and R-1.
More simply, four squarings give the saved full Fermat residue

    r = 2^(R-1) mod R != 1,

with SHA256

    b31c26e6dc9e9b2c8b77c794ae5315cc752bf1eff1e1c6f2782448b1cdfbc9e6

and complete value in `base2_fermat_residue.hex`.

If R were prime, its oddness would make 2 a unit modulo R. Multiplication by
2 permutes the nonzero residue classes, so cancellation in the product of
those classes gives 2^(R-1)=1 modulo R. The observed exact residue contradicts
this. Thus the certificate is a proof of compositeness, not a probable-prime
conclusion.

## Two arithmetic executions

The first execution called GMP 6.3.0 `mpz_powm` through Python ctypes, using
the odd exponent d and then four Python integer modular squarings. The
prescribed short benchmark used the actual R modulus with a 4096-bit
exponent and took 1.702 seconds; the linear estimate was 60.811 seconds.
The full odd-exponent execution used 61.298 wall seconds and 61.246 process
CPU seconds. The setup and raw-input reconstruction are recorded separately.

The second execution is `replay_base2_binary.c`, an independently written
left-to-right binary algorithm that never calls `mpz_powm`, a primality API,
or a factor API. For each exponent bit it squares modulo R; a one-bit then
requires only doubling and at most one subtraction of R. It used the complete
exponent R-1 and matched the entire saved Fermat residue, not just a hash.
It took 88.341 wall seconds and 88.178 process CPU seconds. The prefix progress
and final comparison are in `binary_replay.log`.

The two exponentiation algorithms are independent, but share GMP's underlying
large-integer multiplication/division. They are **not** claimed to be fully
independent arithmetic stacks.

## Independent inherited nonpower verification

`R_not_perfect_power_certificate.json` is the exact inherited certificate,
377116 bytes, SHA256

    49f14872820394f8f7f6484984f6d10b5c78da5085d7b3ccf74475c1c7b50f22

The new checker `verify_nonpower_independent.py` uses a Sundaram sieve to
enumerate the prime **exponents** through 146327. This is independent of the
producer's Eratosthenes/trial-division enumeration. There are 13537 exponents,
ending at 146323, covered exactly once by 2281 consecutive groups.

For every group from p_min to p_max, the checker verifies the supplied integer
b satisfies

    b^p_max < R < (b+1)^p_min.

Monotonicity then excludes R as a p-th power for each prime p in the group.
If R were a k-th power for any k>=2, a prime divisor of k would appear in the
covered exponent list. Hence no proper power remains.

The independent verification used Python integer arithmetic only and took
3.636 wall seconds, 3.635 CPU seconds. It did not divide R by any trial prime.

## Why this supplies two nonempty coprime supports

If composite R had only one distinct prime divisor p, then R=p^e with e>=2,
contradicting the reverified nonpower result. Thus there are at least two.

The primitive odd norm condition excludes primes congruent to 3 modulo 4:
such a prime dividing a^2+b^2 would divide both a and b. The prime 2 is absent.
Choose any nonempty proper subset of the distinct rational prime divisors of
R, and let P be their entire prime-power contribution, Q=R/P. Then
P,Q>1, gcd(P,Q)=1. In the primitive oriented Gaussian factorization of gamma_R,
take alpha to be the entire factors lying above P and beta the remaining
ones. They satisfy

    gamma_R = alpha beta,
    N(alpha)=P, N(beta)=Q,
    gcd_Z[i](alpha,beta)=1,
    gcd_Z[i](alpha,bar alpha)=gcd_Z[i](beta,bar beta)=1.

This is an existence theorem about the actual residual integer, with no
assumption that R is squarefree. It does not give a computable numeric
factorization, nor does it prove that mixed flips satisfy the original two
integer-square, stock, direction, or height conditions.

## Short replay

From the parent directory containing the Python sources, with the pinned raw
inputs available:

    python base2_compositeness.py --inputs /path/to/fixed_inputs --output-dir replay
    python verify_nonpower_independent.py --inputs /path/to/fixed_inputs --certificate base2_certificate/R_not_perfect_power_certificate.json --output replay/nonpower.json

For the independently coded exponentiation, a C compiler and libgmp are
required:

    cc -O2 -Wall -Wextra -Werror replay_base2_binary.c -lgmp -o replay_base2_binary
    ./replay_base2_binary base2_certificate/R.hex base2_certificate/base2_fermat_residue.hex

The Python source verifies the exact raw-input hashes and original R identity.
The C replay compares full integers. Assertions must remain enabled; do not
use `python -O`.

## Limits

No new complete original bridge axis is produced, no proper R factor value is
produced, and R squarefreeness is not established. Compositeness and nonpower
remove the *vacuity* of a two-support theorem. They do not close its two mixed
integer corners or the original mother problem.
