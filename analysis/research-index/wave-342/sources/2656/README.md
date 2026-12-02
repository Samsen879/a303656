# Coupled 199 and 6367 H91 cover

Standalone Lean Std source increment for frozen Samsen879/a303656 main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The exact class, fixed offset, and
coarse escape come from [draft #2616](https://github.com/Samsen879/a303656/pull/2616).
The nine inherited core modules come from A303656-H91-all-depth-lift.zip,
SHA-256 5e0a6501604df57fa9cd3cd0085e4db63cc5d905a37c883a47de755d75833ecd.

## Marked class

Set p=199, q=6367, L=4760034221002200000,
S=lcm(L,99)=157081129293072600000 and J=13*S. For natural j,n the statement is

    j % (p*q*J) = 136817663614266234600099
    n % (q*S)   = 10995679050515117110960.

The anchors are exactly j*=99+67*J and n*=35110960+70*S. The source
checks the displayed CRT anchor equations modulo p, determinant 90,
and the label (549*j*+n*) mod (q+1)=671. Native coordinates are the
integer coefficients of (7969+2520√10)^j (39480499+12484830√10)^n,
with the second coefficient divided exactly by 5.

For every j=j*+p*q*J*u and n=n*+q*S*t with u,t natural, Lean proves:

- t mod p nonzero gives v_p(V)=1 and v_q(V)=0.
- t mod p zero gives p² | V and v_q(V)=1.

Here V is the original unnormalized H91 target computed from the exact
native pair. The p row uses V ≡ 150*p*t (mod p²). The q zero row freezes
the n-clock modulo q² and changes the j-clock by an invertible scalar,
whose fourth power preserves the exact cap. The q nonzero row uses a
kernel-checked table of the 199 reachable states modulo q, together
with proved periodicity. Primality and nonsquareness of 11 at both
primes are checked in the kernel. The existing inert-prime theorem
thus excludes every rational offset at every marked address.

The main theorem is H91Coupled2616.completeMarked. The reusable
CoupledClocks.cover takes an affine vanishing digit, a modular inverse
for its slope, and a frozen second residue on that digit. It returns
the two exact valuation caps for arbitrary supplied powers. The
H91 application uses odd caps equal to one.

## Earlier panel and coarse control

The proof verifies the exact original fixed offset
145136801226917022041956472894336429954. The earlier 11, 23, and 47
valuations of V are zero. The fixed-offset value is 36 modulo 128
and 1846 modulo 3125, which yields the stated 2-adic unit class and
nonzero square class modulo 5. For each of the original odd moduli

    3, 7, 11, 13, 19, 31, 41, 43, 59, 103, 9438893953

the proof supplies a modular square root and a multiplicative inverse.
These square-unit certificates imply the original odd square-class
gates. Modulo 5*m the j-clock is checked on the anchor eigenline,
including at m=31, so the proof does not divide by a nonunit at 31.
The beta period is checked for the coarse step S itself for these
earlier gates and the fixed-offset panel. This establishes the
preservation on the marked q*S subprogression as well.

At the anchor the valuations are (2,1). At t=1 they are (1,0).
The actual coarse address is

    n' = n* + 475*p*S = 14859089425478202632110960.

At (j*,n') the residues are 182*p² modulo p³ and 687*q² modulo q³.
The resulting valuations are exactly (2,2). This address lies on
the coarse step S and outside the marked q*S progression, and it
also retains the earlier panel. It passes these two parity gates.
The theorem is confined to this marked class and these controls.
Joint density and a statement about every coarse escape are outside
the scope of this increment.

## Replay

Use official Lean Std 4.28.0, x86_64 Linux, commit
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b.

    LEAN=/absolute/path/to/lean bash replay.sh

Replay checks all source hashes, builds into a clean temporary
directory, and audits the finished theorems. Both finite computations
and general proofs are kernel-checked.
