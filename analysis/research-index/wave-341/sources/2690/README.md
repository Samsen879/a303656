# Reprice actual retained prefix ranks with the completed-cycle cap

Run `python3 -I -B replay_rank_prefix_reprice.py REPLAY_ROOT full hex`. This reuses the exact directed cumulative increments on both axes, paying exactly one rebate per increment, not stacking an independent discount. The previous short-conductor rebate lies below Z and is disjoint. Both literal retained-conductor countercontrols, original endpoints and full weighted square are retained.

At the same onset as #2676, the cold root safe result is under 66.582%, with tighter later caps unchanged. The improvement is a finite sufficient bound rather than a resolution of the conjecture.
