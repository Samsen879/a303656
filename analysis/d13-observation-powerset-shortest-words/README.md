# Shortest missing observation words by bounded powersets

`ObservationPowerset.lean` imports only Std. It takes a finite sequence of
layers, an allowed alphabet at each layer, and finite reference and
target transition tables. Every vertex is accepting at its current
depth. A word is missing when the reference has a path and the target
has none. This can compare two projected protocols, or compare a target
with a reference that permits independent choices from the marginals.

After reading a word, the state contains only the reference and target
sets of possible endpoints. These lists use the fixed ordering of the
current input rows. `follow_iff` and `bad_is_concrete` prove their exact
relation to path existence, and `frontier_iff` proves that discarding
duplicate endpoint-set pairs at each depth preserves the available
states. There is no comparison across different depths.

`seek` searches one observation word per endpoint-set pair. It returns
only the word and only when `check` accepts it. `check_iff` characterizes
accepted certificates exactly as shortest missing words, including
rejection of malformed or out-of-alphabet words. `seek_sound` certifies
every emitted word. There is no general theorem about a `none` result
of the producer in this increment. The number of different subsets
can still grow exponentially. Search ordering breaks ties without
a lexicographic guarantee.

No concrete predecessor history is stored. The endpoint-set theorem
certifies existence, while recovering a particular path would need
the original graph and a separate traversal or predecessor records.
A word can have more than one concrete realization.

## Original D=13 chart

The source is the j=1 key (222241,1), state 20, from the pinned
[#3295 manifest at 895eab3f17f023df3f940202e61ae6d57802c492](https://github.com/Samsen879/a303656/blob/895eab3f17f023df3f940202e61ae6d57802c492/analysis/d13-j1-222241-1-eight-bands/SHA256SUMS.txt).
The original receipt SHA-256 is
`d0bee6fdd1b731995d029639be2c663807009c84f93269bf232ecc633650a5c8`.
The [pinned #3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
and the pinned F34 source give the original physical e cut, quotient
numerator and receiver. The original chart carries singleton owners
30 and 33 as source metadata.

Intersect the original signed band with u = 657 mod 728. The exact
inclusive projected endpoints are 616035366399731492037025 and
629284043240904670655329. The step is 25395552 and the count is
521692808298603 projected addresses. Under the exact quotient e*k=N
with e=E*u, the trace g*k-13*F*G*e is 172 mod 728. The first address
has quotient digit 633 mod 728 and nonzero original N mod e.

The complete signed joint shortlists at precisions 7, 14 and 28 have
4, 4 and 16 rows. Edges reduce both signed root residues along
182 | 364 | 728. The observations are L mod 7, M mod 7, and the
literal inverse digit a=(M-L)/26 mod 7. Their marginal alphabets are
{1,6}, {1,6} and {0,1,6}. Lean verifies the two doubled norms, the
inverse divisibility and the observation transfer for any original
signed roots satisfying the literal quotient. All four two-letter
words are feasible. The checker accepts [1,1,1] as shortest missing;
the search emits the also shortest [6,1,0]. The three-letter word
[1,1,0] is reachable and has two different native projected endpoint
pairs (50,50) and (414,414). The powerset pair frontiers contain
1, 2, 4 and 7 states at the respective depths despite 12 complete
words in the reference.

The theorem `original_forbidden_word` excludes the first missing
observation on the slice under the literal quotient and original
root obligations. The result does not decide stock membership,
count stock-admitted addresses, or supply an original witness.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum.

```sh
sh replay.sh Q6cJointReceiverCut-Std.zip Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script checks input bytes, regenerates the chart and its shortlists,
rebuilds from a fresh directory and audits 27 declarations. The allowed
axioms are `propext`, `Classical.choice` and `Quot.sound`.
