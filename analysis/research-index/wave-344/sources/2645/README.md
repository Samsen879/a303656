# All-depth arithmetic for a simple H91 clock

Standalone Lean Std source increment for Samsen879/a303656 frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The exact 199 clock is the
j=99, n=35101060+S*t progression in
[draft #2613](https://github.com/Samsen879/a303656/pull/2613), with
S=157081129293072600000. The eight inherited source files come from
A303656-H91-odd-valuation.zip, SHA-256
d4cd47da18ad2a91f908eb26c4ff7abed2d092892641dbc1b54614abf2aa3e2a.

## Finite-depth theorem

ClockTower.lean takes an integer-valued function F on natural addresses,
an integer base p>1, a shift s>=0, a depth D, and integers c and u with
c*u ≡ 1 (mod p). For each 0<=e<D the supplied Taylor row must satisfy

    F(r+p^e*k) ≡ F(r)+p^(s+e)*c*k (mod p^(s+e+1))

for all natural r,k. The base condition is p^s | F(t) at every t. For
D>0 it follows from the single condition p^s | F(0) and the Taylor row
at e=0.

The theorem rootClassThrough proves that at each e<=D exactly one
canonical residue r_e in [0,p^e) has the property

    p^(s+e) | F(t)  iff  t % p^e = r_e.

The one-step theorem RootClass.lift needs the Taylor row only at the
current canonical r_e. If F(r_e) ≡ p^(s+e)*a (mod p^(s+e+1)), the next
digit is (-u*a) mod p. The canonical classes are compatible. Passing a
parent and missing its next digit proves exact divisibility at the
parent exponent. The abstract proof uses an explicit modular inverse
and applies to composite bases too.

## Quadratic clocks

QuadraticClockLift.lean proves the Taylor rows for an even quartic
evaluated on the second coefficient of a quadratic clock. For an odd p
and a stride g congruent to (1+p*r,p*c) modulo p², the proved
second-order expansion propagates

    g^(p^e) ≡ (1+p^(e+1)*r, p^(e+1)*c) (mod p^(e+2))

for every e. Integer quartic expansion then gives the Taylor law with
s=1. The derivative residue is independent of the address because
every clock state agrees with the base state modulo p. The arithmetic
in this module is independent of the oriented power-of-31 theorem.

## Actual 199 clock

H91Depth199.lean starts from the exact Pell operands of #2613 and the
checked stride (1,197*199) modulo 199². It proves every Taylor row for
F(t)=625*V(t) with slope 178 and inverse 180 modulo 199. The factor 625
is coprime to every 199-power. Thus the theorem actualRootClass states
the same classes for V itself. The file also proves V(t)>0.

DepthControls.lean certifies the following rows using proved binary
modular powering linked to the exact Pell powers:

| Required divisor of V(t) | Address modulus | Canonical t |
| --- | --- | ---: |
| 199² | 199 | 165 |
| 199³ | 199² | 12105 |
| 199⁴ | 199³ | 2229761 |
| 199⁵ | 199⁴ | 569632889 |

At t=165 the valuation is exactly 2, as in the original even control.
At t=2229761 it is exactly 4. At t=2269362, the preceding two digits
survive and the third digit is 57 in place of 56. Its valuation is
exactly 3. Since 199 is inert for the norm with coefficient 11,
Lean rules out all rational H91 offsets at that address and throughout
the same wrong-third-digit class after passing the parent. The even
controls pass this particular valuation gate.

This increment proves arithmetic on a single clock. Joint CRT density
is outside its scope.

## Replay

Use official Lean Std 4.28.0, x86_64 Linux, commit
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b:

    LEAN=/absolute/path/to/lean bash replay.sh

The script checks source hashes, builds into an empty temporary
directory, and audits the finished theorems. The proofs and closed
controls are kernel-checked.
