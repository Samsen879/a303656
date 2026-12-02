# Actual denominator-pair averaging at the earlier whole-window onset

See [proof and exact scaler](DENOMINATOR_PAIRS.md) and [root replay](DENOMINATOR_PAIRS_ROOT_REPLAY.txt). The independent replay exited successfully with both outward ceilings. The comparison preserves the actual integer window denominator, the full Gaussian moduli and original label counts; it is not a proof of the conjecture or an improvement to the later, stricter caps.

Dependencies: previous transfers in #2653 and #2646. Run `python replay_denominator_pairs.py REPLAY_ROOT` with the pinned prior replay scripts in `REPLAY_ROOT/a303656-stage-L20-ranked`. The entry point checks the parent script hash before evaluating it; earlier scripts pin their own inputs.
