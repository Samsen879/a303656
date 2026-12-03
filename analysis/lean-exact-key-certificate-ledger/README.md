# Exact-key certificate ledgers

A ledger partitions a fixed finite list of native keys into inherited,
proved, and residual lists. The checker tests that the native keys are
unique and the concatenated ledger is a permutation of that exact
list. Both directions are proved. The checked categories are disjoint,
and their counts and any nonnegative keyed weights add to the original
total.

A promotion keeps the inherited list and appends the fresh proof keys
to the existing proved list. It is accepted exactly when the fresh
keys and the proposed next residual list partition the old residual.
The residual count drops by exactly the number of fresh keys. A
previously retired key cannot be promoted again.

The proof-provenance interface takes an external exclusion reason for
each inherited or proved key. Under those hypotheses every witness on
the source list belongs to the residual list. If the residual list is
empty, the source list is excluded under the same hypotheses.

The small fixture uses four independent synthetic keys. It checks a
valid promotion, a repeated key with the same total count, a duplicate
in the original source, and a foreign key with the same displayed tag
and row number. The foreign key's scope is incomparable with the
expected scope in the fixture's componentwise order.

## Replay

Use Lean 4.28.0 from this directory.

~~~sh
sha256sum -c SHA256SUMS.txt
lean --version
lean CertificateLedger.lean
~~~

The file imports only Std and prints a declaration-level axiom audit.
