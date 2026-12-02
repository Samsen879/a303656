# D13 original clip ownership and coverage

The five pinned raw archives for D13 phase j=10, window (1,1), hold
8,472 canonical whole-role receipt records for clip IDs in `[0,8472)`.
The pinned rank window specifies 16,001 IDs for the full window. The same
prefix fails a claim of `[0,16001)`. A second control removes the receipt
for ID 6000 from the exported report while retaining the original plans.

| Owner | Original plan archive and member | Reported IDs |
| --- | --- | --- |
| 0 | first, `evidence/plan.json` | `[0,960)` |
| 1 | next, `evidence/plan.json` | `[960,3840)` |
| 2 | third, `evidence/plan.json` | `[3840,6720)` |
| 3 | fourth, `evidence/optional_plan.json` | `[6720,6888)` |
| 4 | fifth, `evidence/main_plan.json` | `[6888,8328)` |
| 5 | fifth, `evidence/extra_plan.json` | `[8328,8472)` |

The fourth archive resumes the third plan at ID 5312. The 32 fifth-wave
calibration copies are excluded. The numbers in the owner column index the
original plan digests in `SOURCE-PINS.json`.

## Source-backed replay

Use Python 3, POSIX shell, `sha256sum`, and Lean 4.28.0 release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` with its bundled Std.
From the extracted bundle, point the command at the directory containing
the five unchanged `D13_fixed_U_qp3_j10_s1_{first,next,third,fourth,fifth}_raw.zip`
files.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh /path/to/raw-archives
```

With an Elan shim for the pinned `lean-toolchain` on the path, omit
the `LEAN` variable. The standalone proof replay is
`sh replay.sh --lean-only`. The raw archives are supplied separately.

The exporter opens the pinned ZIPs read-only, checks each raw archive
and original plan SHA-256, and regenerates `NativeClips.lean` for a byte
comparison. It derives the expected ID/owner pairs from plan ranges and
the observed pairs from canonical ZIP entries and their receipt metadata.
It checks the filename ID, window key, whole role, original plan digest,
range membership, and global ID uniqueness. It round-trips each set of
pairs through the runs, including the omission control. For the uncompressed
observed mapping, use the following command. The replay compares the TSV
against `CLIP-OWNERS.sha256`.

```sh
python3 -B export_clips.py /path/to/raw-archives --format ids > clip-owners.tsv
sha256sum -c CLIP-OWNERS.sha256
```

The unchanged ledger sources `IntervalChain.lean` and `Ledger.lean`
come from `D13-clip-ledger-lean.zip`, SHA-256
`cbe16d041154a5e608cf78b231c8dd126785b4d99379f873f5ad3044ff057d84`.
`RunExpansion.lean` proves exact expansion of accepted runs.
`NativeProofs.lean` proves that the expanded planned and reported owner
lists agree and that the reported IDs are exactly `List.range 8472`.
Both rejection theorems hold for any proposed manifest. `omission_exact`
establishes that removing ID 6000 preserves every other ID/owner pair.

Lean checks the finite exported run data. The link from archive bytes to
the generated Lean data is checked by the independent Python exporter.
The SHA-256 pins identify the supplied bytes. Source authenticity,
receipt arithmetic, packed stream validity, and actual production
execution remain external. The bundle contains no terminal streams.
