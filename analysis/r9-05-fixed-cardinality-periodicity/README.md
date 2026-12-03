# Eventual periodicity at fixed failure-prime support size

For each fixed K, the candidate integers admitting a complete
failure certificate using Q4 and at most K distinct inert primes
are effectively eventually periodic. The primes need not be
preselected or bounded, and may vary with the integer. Every
progression in the resulting finite residue union also supplies
genuine exceptions at its members n>1 below the general onset.

See [the proof](FIXED_CARDINALITY_THEOREM.md). Its reusable steps
are a finite-conductor transport with the exact repeat period
(not merely the length of a bounded lift), and a finitely branching
factor tree for palettes whose prime values can vary. All rows
refer to the same integer, the actual active menu is used, zero is
success, and both original labels of shift 28 remain present.

Offline exact arithmetic controls (Python standard library):

    python3 -B -O reduced_conductor.py
    python3 -B -O k2_tree_replay.py

The tree replay regenerates the adjacent results JSON. It finds
the empty six-node eventual union for K=2. The proof, not the
finite test, gives the general fixed-K conclusion. There is no
uniform support bound, no general emptiness result, and no proof
of the original conjecture. An independent theorem audit checked
the high-depth lift (including carries), Q4, initial nonunit
powers of 3, the exact repeating period, and finite branching.
