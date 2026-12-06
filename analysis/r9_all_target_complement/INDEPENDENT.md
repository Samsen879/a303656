# Independent replay

Run `python3 verify_independent.py` with Python 3.10 or newer. It starts from the orders of 3 and 5 rather than 9 and 5^18, replays CRT restoration in two group priorities, and computes each phase histogram directly by cyclic bitset intersections instead of using scale-class caching. For all 36 phases at 5,000,000, its integer budget vector agrees with the JavaScript verifier. The stricter checkpoint maxima for 12,251 and 1,000,000 are 460,954,395 and 909,342,383 in units of 10^-9.

The strict inequality in the peeling rule cannot be replaced by "at most q readers." At phase (0,0), with target N=1588845 and y=0, the three candidate x values 0, 35 and 70 form the top ternary digit at fixed lower residues, for the rows 31, 271 and 211. Each of these candidates is forbidden by the correspondingly ordered row, and by neither of the other two. All three choices can therefore be exhausted:

```python
ps = (31, 271, 211)
assert [[p for p in ps if (pow(3, 2*x, p)+1-1588845)%p == 0]
        for x in (0, 35, 70)] == [[31], [271], [211]]
```

This is a counterexample to relaxing the local removal step conditional on the other digits; it is not a counterexample to avoidance in the full panel.
