# The singleton theorem's fixed-divisor caveat is necessary in actual H91 arithmetic

This is an exact countercontrol on a proper infinite subfamily of the ORIGINAL frozen orbit.
It is not a cover of every original t and does not produce a tenth positive.

Set

    p = 1439,
    q = 1169443643,
    A = 144965433896524141501,
    M = 341662012965690463 = 719*406339*q.

For every ordinary integer u>=0 let t=A+M u. Then

    p does not divide u => v_p(V(t))=1,
    p divides u        => v_q(V(t))=1.

Therefore every member of this proper frozen subfamily fails the two-square test for W.
The two-row panel {p,q} has exactly one intrinsic blocker on the induced u-orbit: q.
The p row is a regular fixed divisor (step order1, depth1). Other primes are not classified.

## Short exact proof

All arithmetic below is modulo the stated prime powers. The modular certificate is

    gamma^(SM) = 1+1002p*sqrt10 modp²,
    V(A)       = 0 modp²,
    V(A+M)     = 10p modp²,
    gamma^(SMp)= 1 modq²,
    V(A)       = q*664073386 modq².

The exact higher return is gamma^(SMp)=1+94123658q²*sqrt10 modq³.
The first return has X coordinate1 and nonzero sqrt10 coefficient divisible by p. The
binomial expansion therefore makes V(A+M u) affine in u modulo p²:

    V(A+M u)=10p*u modp²  for EVERY ordinary integer u.

Thus p∤u gives valuation exactly1. If p|u, the q² return identity gives V(A+M u)=V(A)
modq², whose q valuation is exactly1. Both p and q are primes congruent to3mod4.

The classification is certified, not inferred:

- gamma^(SM)=1 modp but not modp², so d'_p=1 and h'_p=1.
- gamma^(SM) is not1 modq, while gamma^(SMp)=1 modq²; since p is prime, d'_q=p.
- gamma^(SMp) has a nonzero sqrt10 coefficient modulo q³ divisible by q², so h'_q=2.
- The q root address u=0 modp has odd carry1 below h'_q=2.

Neither prime alone covers the subfamily. At u=0,

    V(A)=861 p² modp³,

so its p valuation is exactly2. At u=1, q is a unit. Hence this example cannot be replaced
by a disguised single fixed odd prime.

## Why this tests the theorem's exact hypothesis

The singleton-blocker theorem assumes every required row has a nonroot address. The p row
here has none. Requiring its valuation to be even forces the first p-adic u digit to0. The
sole blocker q depends on exactly that digit and has constant odd valuation on the forced
address. This is the precise coupling that the fixed-divisor hypothesis prevents.

It follows that the theorem cannot be strengthened by simply deleting that hypothesis,
even for actual H91 integer indices with the same original positive and negative gates.
The new exponent is still E+S(A+Mu); neither E,S nor the original arithmetic constraints
have been replaced by a local model.

## Provenance of the construction

On the original orbit p=1439 has root address457 modulo719; its p²-root digit is

    t=637 mod1439.

A targeted search for a successor order containing1439 found q=1169443643 with ordinary
step order584721821=1439*406339 and root address255354065, which is637 modulo1439.
CRT fixes the compatible base addresses and freezes a nonzero first q carry. The search is
only how the constants were found. The universal proof uses solely the short modular
certificate above and is reproducible without repeating the search.

All nine positive identities and all47 negative gates apply because every t=A+Mu is an
ordinary frozen parameter. The exact e73 check remains4259*4017 modulo4259². The independent
`verify_frozen_all.py` proves the nine identities symbolically and verifies every negative
period, while `verify_single_blocker_seed_short.py` checks the new cover and its controls.
