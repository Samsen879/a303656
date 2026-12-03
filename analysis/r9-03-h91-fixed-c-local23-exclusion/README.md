# H91: one place excludes the original fixed c=85/86 cubic

The original Pell clock has order 24 modulo 23 and the complete
frozen exponents lie in its identity phase. At the simple
place xi=2 mod 23 of the quartic field, the original cubic reduces
to Y^3+13Y+10, with no residue root. Monicity excludes putative
roots with negative local valuation, so this proves irreducibility
over the original quartic field for every original frozen index.
The [proof](PROOF.md) retains the full parameters.

Offline: `sha256sum -c SHA256SUMS` and then
`python3 -I -B replay_mod23.py` (standard library, assertions enabled).
The replay authenticates the [original fixture](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py)
before running the nine positives, 47 negatives, and exact e=73.
A separate mathematical audit also checked the independent support
argument modulo 73; that longer argument is not needed here.

This closes the fixed cubic gate, not the original integer N+25
norm problem. In particular no tenth norm witness follows.
