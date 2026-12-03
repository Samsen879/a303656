# Two genus-three point classifications and an everywhere-local obstruction

On the smooth projective models of
```
C1:  W² =     3036 q⁸ −   6160 q⁴ + 3125
C11: W² = 44450076 q⁸ − 745360 q⁴ + 3125,
```
the rational points of C1 are the four points (±1,±1), with independent signs. C11 has a point over each completion of Q but no rational point. Global emptiness and complete local solubility are separate arguments.

- [FORCED_FIELD_SQUARE.md](FORCED_FIELD_SQUARE.md) proves the element-square condition for the exact original quartic.
- [prym_rank_one_gate.md](prym_rank_one_gate.md) uses the [separately certified rank-one input](https://github.com/Samsen879/a303656/blob/dd20c3bd6a0d21eb36480159da9064786d356d42/analysis/r7-03-cassels-tate-rank-one/README.md) to prove the saturation-safe seven-adic ratio theorem, including endpoints.
- [GENUS3_COROLLARY.md](GENUS3_COROLLARY.md) derives the two point classifications. [GENUS3_HASSE_COUNTEREXAMPLE.md](GENUS3_HASSE_COUNTEREXAMPLE.md) treats every local completion and the good-prime tail.
- [NORM_CLASS_LEMMA.md](NORM_CLASS_LEMMA.md) and [BRIDGE_AUDIT.md](BRIDGE_AUDIT.md) connect the exact original δ=11 Laurent plus test to the two norm branches and check both signed endpoints. The original entrance is pinned at [#3330](https://github.com/Samsen879/a303656/blob/651db035e06136ac4a80bd686e03343bfccd04d9/analysis/h91-B-dyadic-obstruction-and-genus-one/PROOF.md).

Run the following exact arithmetic checks. Their proof files explain the global quantifiers; the scripts alone are not a kernel certificate.
```sh
python3 -I -B norm_class_lemma.py
python3 -I -B verify_forced_field_square.py
python3 -I -B prym_rank_one_gate.py
python3 -I -B genus3_hasse_verify.py
```

The Laurent exclusion covers the same specified reciprocal function-field class as #3333 by an independent route. It neither rules out arbitrary specialized integer cofactors nor certifies a tenth H91 witness or the A303656 conjecture.

[Independent checklist and recomputation](INDEPENDENT_AUDIT.md) (Chinese).
