# Post-fixed stationary observer certificates

`StationaryObserver.lean` extends the unchanged Std powerset observer.
One finite pool of reference/target endpoint-set pairs is checked for
initial membership, absence of bad pairs, and closure under each
allowed letter of a single stationary layer. `language_inclusion`
then proves inclusion for all finite observation lengths. Its
alphabet and prefix acceptance convention are those of the earlier
observer.

The `discover` producer gathers finite reachable pools. A fuel limit
only affects production, and the final pool is independently checked.
Every listed pair from this producer is reachable, and an accepted
discovery pool is exactly the reachable set. The checker itself also
allows safe overapproximations.

The certificate never stores paths. The separate `recover` routine
can find one concrete path on demand for an included reference word.
`included_word_recoverable` proves its success and correctness.
Recovery uses search on the original finite graph and does not
assert uniqueness or an efficient worst-case runtime.

## Original D=13 chart

The pinned [#3314 source at 80fe0fad4245ba826a2c35a123bbd7e44c68dff3](https://github.com/Samsen879/a303656/blob/80fe0fad4245ba826a2c35a123bbd7e44c68dff3/analysis/d13-j1-owner31-55969-17-tile/SHA256SUMS.txt)
preserves the original j=1 signed (55969,1) singleton lane in class
62017. The receipt SHA-256 is
`8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835`.
The [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
and F34 data fix the original physical height, receiver and numerator.

Intersect the original stride-279072 lane with u = 1317 mod 1430.
The inclusive projected endpoints are 2446145470957900382749537 and
2498753150027727818703937. The new step is 199536480 and the
address count is 263649429266406. The phase is 1. Under e=E*u and
the literal quotient e*k=N, the trace g*k-13*F*G*e is 874 mod 1430.
At the first projected address the quotient digit is 659 mod 1430
and the original remainder is nonzero.

At precision 5 the complete joint projected root table consists of
(102,102), (102,128), (128,102), and (128,128). The stationary
observer repeatedly queries either signed root modulo 5 while
retaining the same underlying pair. Its reference uses the four
residue pairs from {2,3}² with the same fixed-pair semantics.
The 14 reachable endpoint-set pairs form a certified closed pool.
The fuel-1 pool fails closure. A test recovers the concrete projected
path for querying lower residue 2 and then upper residue 2.

The same two-letter word becomes missing when the second transition
instead refines precision 5 to precision 55. Even with the same
observation alphabet, the actual refined root table is empty: the
lower radicand is 2 mod 11 and Lean proves it is not a square.
The stationary certificate therefore applies to repetitions of the
frozen precision only. It cannot be reused for that changing
precision schedule. The exact quotient-to-root transfer is proved
at both precisions, and no stock computation or witness inference
is used.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum.

```sh
sh replay.sh Q6cObservationPowerset-Std.zip Q6cJointReceiverCut-Std.zip \
  Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

Replay checks the input digests, regenerates the exact native data,
rebuilds from fresh sources and audits 25 declarations. The allowed
axioms are `propext`, `Classical.choice` and `Quot.sound`.
