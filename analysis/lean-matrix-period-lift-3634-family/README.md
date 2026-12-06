# Prime-power matrix periods and the #3634 return family

`MatrixPowerLift.lean` uses only Lean Std. For a 2-by-2 integer matrix T and natural p, u, r, k with r ≥ 1, `Mat2.period_lift_iter` proves that T^u ≡ I modulo p^r implies T^(u·p^k) ≡ I modulo p^(r+k). The one-step form is `Mat2.period_lift`. Entrywise congruence is encoded by the exact equality A = I + mB for an integer matrix B. The proof collects all quadratic and higher terms into an exact multiple of p^(2r), so p need not be prime. The depth-zero control fails even for T = −I at p = 3.

`PellPrimePower.lean` identifies this matrix condition with both returning columns of the verified Pell evaluator. The return at exponent 870 for 29² lifts to exponent 25,230 for 29³. At the unchanged exponent 870, the original height is 16,894 modulo 29³ while the starting height is 74.

## Original family

For every natural a and b,c ≥ 2, put M = 2^a·29^b·47^c. The checked upper period K is 2^max(4,a−2)·3·5·29^(b−1)·47^(c−1). The only component evaluations used for the variable modulus are the full returns (2⁶,16), (29²,870), and (47²,2256).

Let P = 75,483,246,501,861,338,844. The binary evaluator verifies its full return at the lcm of the three marked prime squares. The proof checks gcd(K,P) divides 12 and that 12 divides the archived index J = 19,957,768,089,026,388,943,065,600. The generalized CRT constructs e > 0 with e ≡ 0 modulo K and e ≡ J modulo P. The chosen e is the normalized CRT solution plus lcm(K,P). For every natural r, j = e + lcm(K,P)·r is a full return modulo M and satisfies all six original clock congruences.

The state is T^j(1,1) = (u_j,v_j), with 5u_j²−3v_j² = 2 and n_j = 70u_j²+4 = 42v_j²+32. Each displayed residual n_j−s is positive, has exact valuation one at its indicated prime, and cannot be a sum of two integer squares.

| Original label (c,d) | s | p | Exact residual modulo p² |
| --- | ---: | ---: | ---: |
| (0,0) | 2 | 211 | 92·211 |
| (0,1) | 6 | 97843 | 47538·97843 |
| (2,0) | 10 | 1187 | 236·1187 |

The checked declarations are `PrimePowerFamily3634.all_exponents`, `original_phase`, and `original_equations`. `higher_return` specializes the same theorem to (37,3,4). The modulus may have a shorter return period. The proof concerns the three original labels on these progressions. It leaves the other menu rows outside its scope.

## Replay

With official Lean 4.28.0, run `lean MatrixPowerLift.lean` for the standalone theorem. Run `bash replay.sh UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK` for the complete cold replay. The eight archive filenames and SHA-256 values are in `DEPENDENCIES.sha256`. Set `LEAN_BIN` to an official Lean binary if needed. The script checks the local source and archive hashes, rebuilds from Lean source in a fresh directory, and compares `LEAN_OUTPUT.txt`. The audited axioms are `propext`, `Classical.choice`, and `Quot.sound`.


All eight arguments can be downloaded exact public source directories (see SOURCE_PINS.txt), or the original helper archives with checksums in DEPENDENCIES.sha256. With directory inputs, the helper verifies each source manifest. With archive inputs, it verifies both archive and each extracted manifest.
