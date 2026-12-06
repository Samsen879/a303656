# Exact bounded observation closure certificates

`ObservationClosure.lean` extends the unchanged Std-only powerset
observer. A certificate is a pool of reference/target endpoint-set
pairs at each depth, including depth zero and the requested bound.
The checker verifies the initial singleton, both inclusions against
the next pool under every allowed letter, and the absence of a
nonempty-reference/empty-target pair. It rejects missing and spurious
states, truncation and out-of-range claims. No word or predecessor
history is required.

`exact_readback` proves that each accepted pool is exactly the
reachable pool as a set. `verify_sound` certifies that there is no
missing reference word up to and including the bound.
`certificate_exists_iff` proves the converse for in-range bounds
by constructing the exact visited pools. An accepted certificate
also forces the earlier word search to return `none` on that prefix
(`verified_seek_none`). The absence claim comes from the certificate
and does not rely on an unaccompanied search result.

`verified_language_inclusion` guarantees existence of a target path
for each driven word admitting a reference path. The endpoint sets
contain no choice of concrete path or predecessor. Multiple concrete
paths can realize the same word.

## Original D=13 control

The state-58 chart of the original j=1 key (279089,17) comes from
[#3296 at 290c034ea5a4ad49fbd3e0c8aee84af51458bab9](https://github.com/Samsen879/a303656/blob/290c034ea5a4ad49fbd3e0c8aee84af51458bab9/analysis/d13-j1-279089-17-owner31/SHA256SUMS.txt).
The receipt SHA-256 is
`c7fedb4c89248a55cd55208669d61e85b1f1b3fac698ce1d1f85904dcef26e73`.
The exporter derives the chart's u residue 107617 modulo 279072
from the pinned owner orders. It intersects that chart with
the receipt's projected address class u = 321 modulo 520.
The original height, denominator and receiver are additionally
pinned by the #3016 handoff and the frozen F34 input.

The inclusive slice runs from 490554324477291225018721 to
501104361167591335124161 with step 18139680 and 581599933973484
projected addresses. Under the literal complementary quotient
e*k=N with e=E*u, its trace g*k-13*F*G*e is 476 modulo 520.
The receipt's projected anchor belongs to the slice. Its modular
quotient is 193 modulo 520, while the original remainder N mod e is
nonzero. Lean preserves the exact physical endpoints and phase 17.

The complete signed joint shortlists at precisions 5 and 20 contain
4 and 16 root pairs. The next-layer relation reduces both roots
along 130 | 520. The two observations are L mod 5 and M mod 5;
the reference allows independent choices from {2,3} at each step.
An independently generated certificate has pools of sizes 1, 2 and 4.
All four two-letter words are admitted by the target. Word [2,2]
has distinct projected endpoints (142,142) and (402,402).

Deleting the reachable [3,3] terminal pair is rejected even though
that pair is safe. Inserting a harmless unreachable pair or dropping
the final row also fails. An actual changed observation, reading
(M-L)/26 mod 5 at depth two, gives a reference word [2,4] with no
target path, although 4 is locally available at the second layer.
Lean proves no certificate can pass for that altered plan.

`original_roots_project` proves that original signed roots would
enter the observer under the exact quotient and physical premises.
The two-layer absence result concerns projected observations. The
original stock exclusion in #3296 is independent and is not replayed.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum.

```sh
sh replay.sh Q6cObservationPowerset-Std.zip Q6cJointReceiverCut-Std.zip \
  Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script checks input bytes, regenerates the chart, shortlists and
closure rows, rebuilds from source and audits 25 declarations.
The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.
