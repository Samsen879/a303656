# Replay the public source overlay

Copy the exact Lean base of [#2997](https://github.com/Samsen879/a303656/pull/2997),
commit `918e5c086fd3af2feace875ba9c0752688c17d47`, path
`analysis/d13_j9_b33_six_lean_batch` into a clean directory. Overlay
the seven source files from this change, excluding these instructions.
Retain the base toolchain marker. Follow the offline
`replay_transfer3021.sh` instructions and pins in `TRANSFER3021.md`.
The original local patches are unnecessary for this public overlay.
