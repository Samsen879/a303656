# Moving-offset norm certificates

Independent source increment for frozen Samsen879/a303656 main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The H91 specialization and controls
come from [draft #2605 at 9424aa4](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md).
The source directory can be copied under analysis/h91-norm-checker or replayed on its own.

## Exact equivalence

Given rational coefficients A, B, C, s, d, put u = s + dw, F(w) = Au² + 2Bu + C,
and N = B² − AC. For all coefficients the identity is

    (Au + B)² − A y² − N = A(F(w) − y²).

For A and d both nonzero, the rational solution pairs y² = F(w) and
x² − Ay² = N are in bijection:

    (w, y) ↦ (A(s + dw) + B, y)
    (x, y) ↦ (((x − B)/A − s)/d, y).

The sign of the ordinate is preserved, as is y = 0. Offsets may have
either sign. Integrality is an additional condition on the decoded
witness, or is checked directly by the integral certificate tag.

- The equivalence applies at every sign of N. A > 0 and C < 0 imply N > 0.
- At N = 0, a rational square A = r² gives the two lines x = ±ry.
  For nonsquare A the only rational point is (0,0).
- If d = 0, all offsets have the same F. A supplied ordinate is checked
  at any offset. The norm tag requires a moving, invertible offset.
- For d ≠ 0, A = 0 and B ≠ 0, each rational y has the unique offset
  ((y² − C)/(2B) − s)/d. If A = B = 0, the condition is simply y² = C.

For H91, d = a² − 250b², A = 11, B = H = 100b² + 18d, C = −16d²,
and s = ab. The target N is 100V where V = 100b⁴ + 36db² + 5d².
The normalized witness (g,h) has g² − 11h² = V and corresponds to
x = 10g, y = 10h. The inverse is w = (10g − H − 11ab)/(11d), y = 10h.
Lean also checks the identity V = (H/10)² + 11(2d/5)² and V > 0 for d ≠ 0.

## Replay and checking an input

Use official Lean 4.28.0, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b,
and Python 3.9+ for the independent fixture replay. The bundle imports only
Lean Std and runs offline after the toolchain is installed.

    sha256sum -c SHA256SUMS
    LEAN=/absolute/path/to/lean bash replay.sh
    LEAN=/absolute/path/to/lean bash replay.sh check h91 7969 504 integral 1995589395946 6360495053733130
    LEAN=/absolute/path/to/lean bash replay.sh check conic -2 1 15/8 3/2 -3 norm 1/2 3/2

The norm command takes unscaled coordinates for target N. In the h91 command
supply (10g,10h) for a normalized witness (g,h). The offset tag takes a rational
offset and ordinate. The integral tag takes two integers. Exit 0 accepts a
witness, 1 rejects a well-formed witness, and 2 signals invalid input. A
rejected witness does not rule out other witnesses.

Reusable Lean interface:

- MovingOffset.lean proves both maps and their inverses, the edge branches,
  and soundness and completeness of the witness checker.
- LocalObstruction.lean proves denominator clearing and descent. Inert.lean
  gives the exact-one rejection interface rejectInert. Supply primality,
  nonsquareness of A modulo p, and p ∣ N, p² ∤ N for the integer target
  in the norm equation. It rules out all rational points of that conic.
- H91.lean connects the generic checker to the original ordinate, including
  scaling. Controls.lean gives literal certificate examples and H91 rejection
  theorems for the fixture residue classes.

The original integral control has (a,b) = (7969,504), d = 31², gcd(a,b) = 1,
a ≡ 8b (mod 31), w = 1995589395946, and y = 6360495053733130.
The unit mutation y+1 is rejected. The fixed-offset, linear, zero-target, and
unrelated rational conic controls exercise the other branches.

At the original k = T fixture, the replay reconstructs the Pell residues.
For p = 1954987 it obtains V ≡ 777518p (mod p²). The exact trial-divisor
check establishes primality. The residue check establishes that 11 is a
nonsquare modulo p. The inert rejection therefore rules out every rational
offset on this residue class. For the same fixture modulo 121 it obtains
V ≡ 55. The separate ramified-prime argument rules out every rational
offset on that residue class using finite checks modulo 11.

The generic theorems, rational witness checks, large-prime trial divisors,
and ramified-prime rejection are kernel-checked. The large finite
nonsquare scan and the closed Pell fixture equality use Lean native
evaluation. The printed axiom audit therefore reports Lean.ofReduceBool
and Lean.trustCompiler on those specific composed results.
verify_fixture.py independently recomputes both native inputs with exact
integer arithmetic, including every square residue up to sign modulo p.
It reconstructs n = 35100037 + L(t0 + DT) from the pinned replay constants.

The paper proof in #2605 still supplies the global criterion equating
rational offset existence with V being a sum of two integer squares and
its oriented 31-power upgrade to an integer offset. This includes the
global prime-valuation reasoning, ideal-class and sign argument, and local
unit generation and congruence matching. The paper also supplies the
passage from the Pell period to the entire j = 100 progression. This
bundle proves the algebraic reduction and rejection on the supplied
residue classes and replays the original k = T fixture.
