# Public source replay

Start with [#3005](https://github.com/Samsen879/a303656/pull/3005)
at `8934961850d926c0b0122057460d22a07e966184`, following its assembly
instructions to collect the exact #2997 base, #3002 overlay, and pinned
round-24 numerical inputs. Overlay the files from [#3009](https://github.com/Samsen879/a303656/pull/3009)
at `d16bfe2bc299562719929dcbf45771b9fe371147`, the seven source files from
[#3012](https://github.com/Samsen879/a303656/pull/3012)
at `1c7cf761ce9e30f6c2a3d39b59010738eab191d5`, and the six
source files in this directory, excluding this assembly note.
Keep the base toolchain marker. Run the exact offline replay in
`FINAL33.md` with the five pinned compact numerical input directories.
No local patch archives are needed for this public overlay.
