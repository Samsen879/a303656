# New exact residual-prime and known-limb exclusions on the fixed D=13 bridge

## Scope

The original receiver is tag 1694572635 at fixed U on the positive-R,
negative-L high-t bridge, in the 192-bit complement sector with f[34]
and f[36] out of k. The original notation is

    H=f[34]f[36], N=N0/H, e=N/k, d=He, t=gk.

The integer height endpoints [E0,E1] are replayed from the frozen source.
All inventory indices are zero-based. Let P denote the previous certified
prime-power stock of N, and F_res the product of the six previous reduced
blocks 29,30,31,32,33,35. They are coprime. The prime block 28 exceeds
E1, so every literal e in height has the split e=s r with s|P, r|F_res.
The predecessor covers r=1 and j>=50. This package works in j=1,...,49
and reuses the existing unique signed-axis recovery.

Both original anchors are rebuilt with all original conditions:
ordinary height, both heads, the original signed Gaussian products and
their difference, 49 exact marked valuations and 42 inert checks.

## New factor, certified by a fixed elliptic-curve computation

The raw reduced block F_29 has the new prime q=797493430081, occurring
once. Its exact order of 3 is 2448. The portable checker proves
primality by trial division, exact divisibility and multiplicity
directly, and the order by removing each prime of 2448.

The independent extraction uses the stored Suyama Montgomery parameter
on F_29. The first scalar is lcm(1,...,6000), which has 8640 bits.
The projective Z-coordinate after this scalar is a unit modulo F_29.
One further multiplication by 8641 gives GCD(Z,F_29)=q. The
companion test at scalar 8999 gives unit GCD. These are literal
projective integer calculations over the original reduced block. This
replays one fixed curve with one positive extraction and one negative
control, with no dependency on the discovery software or a prime
search panel. The scalar ladders need 8639, 13 and 13 differential
addition steps respectively, plus their doubling steps.

## Closure when the entire residual multiplier is q

For e=s q the physical interval becomes

    ceil(E0/q) <= s <= floor(E1/q).

All such s|P are joined by two fixed lists of prime-power products.
The lists have 78428 and 481 entries through the exact cap. They use
the native exponents, and pairwise coprimality gives one address per
s. Exactly 1622 actual divisors e in ordinary height occur, and the
checker verifies gcd(e,F_res)=q on each one.

The exact cut table, in order, is

    actual e in height                  1622
    exact ternary square phase            212
    both original squares at f[25]        56
    unique signed axis in height            5
    exact axis divisibility and quartic     0

For the f[25] check the original k is used, with f[25]|k, so the
radicands reduce to sigma-(13He)^2 and sigma+52A-(13He)^2 mod f[25].
For each field survivor the predecessor's inverse-square relation
determines at most one signed deep-axis value w. All five whose
restored axis lies in the signed height range independently fail
w|13A/g and the correlated f[25] unit-axis quartic. No full high
trace computation is used to exclude the 1622-divisor class.

The literal e
6171786074026104821148274869221093214129258578226949286593
contains the new residual factor, has k=305 mod 864, j=1, and
isolates the a axis. Both original radicands are squares locally
at all of 2,3,13,17,19,f[25]. The reconstructed w fails the
literal division and the correlated quartic modulo f[25] has the
nonzero value
54480703506930591259658467160042276874038912828703904308.
The verifier also tests both original radicands directly as integer
nonsquares. This is a genuine divisor local positive and signed
axis negative, within the new residual class.

## Independent high-phase exclusion with a large known prime

A second exact argument covers any residual product when an actual
e contains one of known prime blocks f[22], f[23], f[24] and
j is in 22,...,49. It does not assume r is a prime.

For each such known prime F write e=F u. At exact j the original
two squares require

    sigma-(13H e)^2 = 3^(2j) mod 3^(2j+1).

The two roots are obtained by unit Hensel lifting. Intersect with
the 1 or 17 mod 96 order classes. Since F is coprime to the
modulus, division by F gives two exact quotient progressions
for u, clipped at ceil(E0/F) and floor(E1/F).
Because gcd(F,F_res)=1, any live residual factor of e also divides u.

The checker takes exact products of consecutive quotient terms
in batches of 64 and checks their GCD with F_res. Every GCD is
one. By source limb, the exact counts of quotient terms and
batches are

    f[22]: 1598165   24983
    f[23]: 1563248   24434
    f[24]:  749110   11715

This covers 3910523 quotient-term checks and 61132 batches across
the three limbs. The absence of any residual prime in these terms,
combined with the inherited r=1 exclusion, closes that entire
structural subclass in the stated phase range.

No new native witness is claimed. The remaining large residual
parts of blocks 29,30,31,32,33,35 still need treatment. In particular
the first closure concerns r=q alone, so r involving q together
with another residual factor remains open outside the second
closure. All statements are for the frozen fixed-U bridge.
