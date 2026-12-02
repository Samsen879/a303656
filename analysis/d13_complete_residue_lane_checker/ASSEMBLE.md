# Replay this source-only overlay

Copy the pinned public Lean base from [#2997](https://github.com/Samsen879/a303656/pull/2997)
at commit `918e5c086fd3af2feace875ba9c0752688c17d47`,
directory `analysis/d13_j9_b33_six_lean_batch`, to a fresh directory.
Copy the seven source overlay files from here to that directory.
Run `bash replay_complete_lanes.sh /path/to/pinned-3010` there.
The only #3010 public inputs are the manifest and fold listed in
`COMPLETE_LANES.md`. It also documents the alternate original
patch-form workflow. No patch files or binary data are required
for the public overlay.
