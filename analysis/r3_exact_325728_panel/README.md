# Identical full finite phase panel, first true ranks 1 and 21,281

For each target N consider the positive residuals N - (3^(5+18u) + 5^(200+9v)) for integers u,v >= 0, sorted by increasing label. The standard-library replay constructs two distinct exact 1,233-digit targets so that:

- Their entire ordinary-height phase domains are the same 25,056 distinct labels (not a truncated list).
- For each such label and each inert prime p through 100, the exact valuation of the residual agrees. The 325,728-byte table is reproduced and checked against a fixed SHA-256 digest.
- One first true two-square rank is 1, at (c,d)=(5,200). The other is 21,281, at (2399,200). Both positive certificates provide literal square coordinates, with coordinate gcd 133.
- Every earlier shifted residual of the second target has an odd inert valuation. The first available certificate uses 3, 7, or 19 in 10,640, 9,308, or 1,264 rows respectively. Each of the 68 remaining rows has a valuation-one certificate at its own inert prime greater than 100 (at most 911).

Run `python3 verify.py` without optimization (the script uses assertions). It regenerates the targets from compact CRT data, verifies both square identities and both whole domains, and checks the table and integer hashes. In particular, the CRT conditions alone are not used as proof of the entire table: exact integer valuations are recalculated on both sides.

This compares constructed targets in one genuinely fixed phase family. It does not determine the first rank for the original targets in #90 and does not yield a representation at an arbitrary prescribed n. Results about growing prime cutoffs require separate asymptotic arguments and are not claimed in this draft.
