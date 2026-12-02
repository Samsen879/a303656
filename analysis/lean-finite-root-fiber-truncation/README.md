# Finite periodic truncation on certified root fibers

This Lean 4.28.0 Std bundle extends the finite valuation-shell counter to a union of root fibers. The shared width is `W > 0`, the radix is `p > 1`, and the truncation depth is `D`. Each active canonical row `a < W` supplies `RootClass` certificates for the actual integer clock on `a + W*k` through depth `D`. The certificates prove a unique canonical quotient root at every depth and identify it with the relevant divisibility threshold. Base exponents may vary by row. Inactive rows contribute zero.

`RootFiberUnion.lower` accepts the selected exact shells below the cap. `RootFiberUnion.cap` recognizes the single unresolved residue in each active row. Both are executable periodic tests of period `P = W*p^D`. The full test can vary within the cap. The only comparison assumptions on the finite input window are that the actual test accepts all lower hits, and that each other actual hit lies in the cap. `policySandwich` proves both implications for a full gate that selects exact shell exponents and specifies separately whether to accept zero.

## Finite bound

Let `[L,U)` be the window and `q = U/P - L/P` the integer quotient difference. Let `A` be the lower count in one period, `K` the number of active rows, and `C` the actual count in the window. At an endpoint `x`, let `R_B(x)` count lower hits in `[0,x%P)`. Let `R_K(x)` count active rows whose canonical cap address `a + W*digit(a,D)` is less than `x%P`.

```text
C + R_B(L) = q*A + R_B(U) + extra
0 <= extra <= q*K + R_K(U) - R_K(L)
```

The bound on `extra` is exactly the count of cap addresses in the window. `capPrefix_exact` and `capWindow` prove the endpoint and window formulas. `shellCount` reuses the prior finite shell-count theorem for each genuine quotient row.

`scaledTruncationBound` clears the period denominator to express the same finite error around the periodic reference `(U-L)*A/P`. With `E(x) = P*R_B(x) - (x%P)*A`, it proves

```text
P*C - (U-L)*A = E(U) - E(L) + P*extra
```

This is an exact finite identity and bound. The bundle contains no natural-density or infinite-grid theorem.

## Controls and replay

The synthetic example uses `W=4`, `p=3`, `D=2`, and active rows 1 and 3. Its cap residues are 9 and 35 modulo 36. Both rows have genuine root certificates for their affine quotient clocks. The rule accepts the selected exact exponent two and accepts zero.

- On `[12,45)` the lower, actual and cap counts are 3, 4 and 1. The accepted zero at address 35 attains the cap error bound.
- The left and right remainder pairs for the lower and cap tests are `(1,1)` and `(0,0)`. The signed scaled error is 12. Extending the right endpoint to 46 raises the cap count to 2.
- The windows `[12,35)` and `[12,36)` have actual counts 3 and 4, respectively. The former excludes the zero at its upper endpoint.

Use Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Run `LEAN=/path/to/lean ./replay.sh`, or leave `LEAN` unset if the pinned executable is on PATH. The script checks source hashes, builds from source in an empty temporary directory, audits the theorem dependencies, and separately runs the executable controls. The closed proof controls use kernel reduction.
