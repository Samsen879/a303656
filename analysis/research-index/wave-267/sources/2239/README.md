# Lean interface for the native seven-row incidence certificate

This follows the literal fixed D=1 certificate in #2208. In Lean 4.28.0 with `Std` alone, the Sol certificate run verified the incidence identity M²=2(I+J), the trivial rational kernel, and a theorem transferring the kernel to any externally supplied natural-number matrix whose 49 entries match. The run used a fresh extraction and a negative test changing diagonal 4 to 3; Lean rejected the mutation. The Lean axiom audit reported `propext`, `Classical.choice`, and `Quot.sound` across the theorems.

Replay the formal and arithmetic checks independently:

```sh
lean Incidence.lean     # Lean 4.28.0
python3 -I -B check.py
```

The Python replay, independently rerun by the coordinator from the exact archive, verifies all 49 actual marked valuations and both products with the proposed inverse; it rejects a duplicate row, a lift changing an exact valuation-one entry, and substitution of 5302369 for 5301533. It reproduces SHA256(hex(U)) = `6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3`.

For rational dependence among the seven log(K_j), clear denominators to get a multiplicative relation with integer exponents. Each valuation gives one row of Mx=0. Triviality of its rational kernel forces all exponents to vanish. Lean checks the linear-algebra step, not this full link or the 88,152-digit integer arithmetic; the latter is supplied by the separate arithmetic replay. This verifies the fixed certificate, not the pointwise conjecture.
