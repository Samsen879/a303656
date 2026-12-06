# Factorization-free locked cyclic orbits

The standalone Lean 4.28.0 Std proof models powers of a single ambient
cyclic generator by an exact exponent chart. Equality of two chart
entries means divisibility of the exponent difference by N. The chart
is an explicit hypothesis and the proofs require no enumeration or
factorization of N.

For N = n·d, the exterior test eta^n = 1 is exactly d dividing the
coordinate of eta. The inner locked-address test is one gcd condition.
Given the exact inner step order H, it is equivalently the projected
power test with exponent H/gcd(H,F). The theorem
`LockedOrbit.locked_power_criterion` characterizes existence of a
positive simultaneous index with the inside phase and both zero locks.
The powered exterior obstruction rules out all indices paying the
exterior when the exterior test fails.

`EvenCofinal3682.cofinal_witness` specializes the join to arbitrary
3, 11 and 53 depths, even orders divisible by 3 and avoiding 9, 11 and
53, and the old zero digits at 211 and 1187. It checks that the
overlap divides 3 and is paid by address 20514. A coprime exterior zero
cannot increase the overlap. The resulting positive index keeps the
two literal old phases 56 modulo 106 and 21 modulo 297, along with
the full-return divisibility and both retained zero digits.

## Pinned #3682 case

The native verifier checks the supplied split place and scalar
power readings at p = 65967792067. The projected generator has
exact order 47223, proved using only its three supported prime
drops. The inside test passes, but the two exterior readings are
59546265497 and 40606047864. Both differ from 1.

At the literal positive CRT index 2653350205575810265335659678911410,
the native modulus has exact return order 17794482 and the chosen
scalar phase works. The original prime-square units at shifts 2, 6
and 10 are 92, 78060293 and 236. Lean checks exact depth-one
divisibility for each. Adjoining y_698471 gives exact full order
12428929637022 without expanding that Pell modulus. Every full return
at the larger order rules out both literal scalar orientations.

The native computations use the supplied modulus p and the literal
scalar targets. Primality of p, the original algebraic-field
reduction to those targets, the general terminal valuation argument,
and the finite-menu replacement basis remain external.

## Cold replay

Run `bash replay.sh --core` for the standalone cyclic and cofinal
lemmas. It needs only the bundled Std sources. Run
`bash replay.sh UNIFORM NESTED CLASSIFICATION NORM FRESHNESS CLOCK FAMILY NATIVE LCM` for the native part as well.
The script verifies the input and source hashes, builds from scratch
and compares the declaration audit logs. `LEAN_BIN` can select the
official Lean binary. The native modular-power declarations are reused
from #3676, with their three lemmas made accessible to this module.

Each full-mode input is the exact public source directory pinned in SOURCE_PINS.txt or its authenticated original ZIP.
