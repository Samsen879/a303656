# An actual counterexample to independent local Fricke signs

Use the original frozen H91 signed ordinate and assigned trace at p=8566145281. The native exponents are read modulo p(p−1) for evaluation modulo p². At the three retained readings 29, 37 and 9, the word H^(−2401)xy admits respectively the unique relative signs (+,+), (−,−) and (−,−).

For every local reading the literal projected four-sign product has gcd p with p². The full product has gcd one, on both the assigned and swapped traces. The three local signs cannot be chosen independently: an actual global assignment needs one sign pair that satisfies every reading. No whole-stock rank or counting claim is made.

Run `python3 -IB verify.py | diff -u ROOT_REPLAY.txt -`. The replay checks the frozen traces, the exact signed depth, orientations, and all five gcds with integer arithmetic.
