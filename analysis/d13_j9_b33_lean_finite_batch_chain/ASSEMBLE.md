# Replay the public Lean source delta

Use the preparation steps in [#3002](https://github.com/Samsen879/a303656/pull/3002)
at `5715ca33e901ca4feaa4901f6b3fe546ee7945f3` to assemble its exact
Lean base, previous Lean overlay, and the #2996 compact inputs.
Then copy this directory's seven files (excluding this instruction)
into the assembled directory, and run:

```sh
cd "$assembled"
bash replay_next32.sh "$pinned_next32"
```

`pinned_next32` is a directory containing just the pinned #3001 manifest
and compact JSON named in `NEXT32.md`; the full plain-text #3001 source
directory is also accepted. `NEXT32.md` describes the original alternate
patch-form workflow. No patch or external raw archive is required for
this public workflow. The Lean executable and product-faithfulness
premise are unchanged.
