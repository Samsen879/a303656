# Odd-prime lifting and simple-root residual isometry

Lean 4.28.0 Std. The only bundled prerequisite is the unchanged
`TerminalParity.lean` from the checked #3705 package for #3693. The replay
needs neither Mathlib nor a separate dependency archive.

`OddPrimeLift.lean` proves a binomial expansion with an explicit
quadratic coefficient and an integral cubic remainder. For positive
initial depth w and odd p >= 2, raising an integer unit to the pth
power gains exactly one digit. A coprime exponent preserves depth.
For an odd prime p the resulting exact power rule is

```text
p^(w+e) divides a^n - 1  iff  p^e divides n,
where a-1 has exact depth w >= 1.
```

Consequently a = 1+p^w*u with p not dividing u gives exact depth
w+s in a^n−1 when n has exact depth s. The proof also gives the
corresponding divisibility test for the difference a^u−a^v at
arbitrary natural exponents.

`ExpResidualLift.lean` proves the normalized isometry when R(t)
is divisible by p^w and R(u)−R(v) is a p-unit times a^u−a^v.
It discharges the unit and divisibility hypotheses for the
integral quadratic R(t) = A(a^t)^2+B(a^t)+C. It suffices that
p^w divides A+B+C and gcd(p,2A+B) is one. The resulting exact
quotient R(t)/p^w satisfies the isometry premise of the
terminal-parity theorem, which supplies a positive parameter
with odd exact residual depth.

The adverse controls are a=3 at p=2, where the square has depth
three from initial depth one, and the quadratic (x−1)^2 along
4^t at p=3. In the latter case the normalized residues at
parameters 0 and 1 collide modulo 3.

## Native p=59 control

The p^2 square-root choice 855 in the original order-29 example
lifts to 115728 modulo p^3. At this lift the scalar cycle
(4+sqrt(15))^58 reduces to 473 = 1+8·59 modulo p^3. The generic
theorem certifies depth two after the 59th power. The reduced
integer check returns 27849 = 1+8·59^2 modulo p^3.

The arithmetic proof concerns integral units and readouts with a
certified unit difference multiplier. The general identification of
the original Pell residual and its algebraic local torus with such
a model, and the p-adic terminal trace identity, remain external.

## Replay

Run `bash replay.sh` for the complete cold replay or
`bash replay.sh --core` for the reusable arithmetic alone.
`LEAN_BIN` can select a direct official Lean binary. The script
checks local hashes, compiles in a fresh directory and compares
the exact declaration-level axiom logs.
