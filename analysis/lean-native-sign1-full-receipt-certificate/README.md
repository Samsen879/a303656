# Full original D13 j=10 (1,1) receipt fold and conditional exclusion

The ten raw ZIPs are pinned in `SOURCE-PINS.json`. The final archive has
SHA-256 `561980df1369213be47b0fc08639d4e6e7f2265804d5af40b9b82f26327230cc`.
The final `range_certificate.json` has SHA-256
`9086fe8aed56c48c61fd215066151a2ea68c85c3b3b647aeca796f01bf803e2f`.
The supplied omission certificate is pinned separately.

## Archive checks

The independent standard-library exporter reads all 16,001 authoritative
receipt JSON records from the exact ten archives. It checks their self
hashes, original plan hashes, rank and stock pins, exact native index
and signed endpoints, mask residues, and modular product and gcd.
The 72 retained calibration copies match the authoritative bytes and
each original clip contributes only once.

It recomputes the certificate's 18 source-directory hashes and the
full product by clip, by mask, and by contiguous original plan owner.
The 14 grouped factors preserve the modular product. The owner runs
expand to the same ordered `(ID, owner)` pairs as the original plans.
For per-clip identities the exporter also regenerates a TSV with the
clip ID, original plan SHA-256, and exact receipt SHA-256. The replay
checks its hash in `CLIP-RECEIPTS.sha256`. The TSV is generated on
demand and left out of this source bundle.

The omission is a separate fold with clip 16000 removed. The last
short clip has 213,650,946,233 positions. Its original physical
endpoint and index remain part of the pinned full window. The omitted
report covers `[0,16000)`, has a different covered residue with gcd 1,
and its whole gcd is null.

## Lean checks and scope

Lean binds the full receipt modulus to the exact block 31 in the
checked route and primewise order sources. It checks the original
stock cover, the order 5168 at every prime dividing the block, the
full grouped fold, exact `[0,16001)` ownership coverage, and whole
gcd 1. The actual whole-unit reporter accepts the full report.
It rejects the omission for any proposed manifest or residue.

`D13FullProofs.actual_conditional_exclusion` instantiates the previous
conditional theorem with that actual accepted report. The external
propositions are `CandidateAllocationComplete`, `NativeTerminalComplete`,
and `AuthenticReceiptProducts` in `Composition.lean`. The last premise
relates receipt residues to the true terminal lists, beyond recomputing
the values from archived JSON. The replay leaves native classification,
terminal completeness, and native terminal generation outside the proof.

The unchanged `PublishedData.lean` supplies frozen rank constants to
the prior composition. The whole result uses `FinalData.lean` generated
from the ten raw archives. Source bundle hashes are in `SOURCE-PINS.json`.

## Replay

From the extracted bundle, run with Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3. Point replay
to the directory containing the ten
`D13_fixed_U_qp3_j10_s1_{first,next,third,fourth,fifth,sixth,seventh,eighth,ninth,tenth}_raw.zip`
files.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh /path/to/raw-archives
```

The archives are supplied separately. `sh replay.sh --lean-only`
checks the bundled exact groups. A pinned Elan shim works without
setting `LEAN`. The replay verifies source hashes, builds fresh Lean
modules, audits 102 declarations, and runs the whole and omission controls.
