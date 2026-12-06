# Private-coordinate elimination and exact finite H91 hit histograms

The six original rows from [#3189](https://github.com/Samsen879/a303656/pull/3189) can be compressed exactly before evaluating the complete-period CRT count. For each prime coordinate, take A and B to be the largest and second-largest digit depths read by distinct rows, padding with zero. Fix only the B shared digits. If A>B exactly one row owns the remaining digits; a row term reading e digits retains its shared condition at depth min(e,B), with exactly p^(A−max(e,B)) completions when it owns the private block. These private digits are disjoint across different owners, so first summing over them and then coalescing equal signed shared terms preserves the exact count. The technique also counts intersections and mixed hit/no-hit masks via conditional completion counts.

The actual frozen incidence graph reduces to stars at 10079 and 197 plus a scalar row after removing private-coordinate leaves. The two shared prime exponents are one independent of positive finite valuation cap. The remaining distinct tests are four individual residues at 10079 and five at 197; their complements give 11 shared atom states in total. The six rows use 15 merged signed terms. This is a count of state entries after projection, not a bit-complexity or speed claim; exact integer weights have lengths that grow with the period. A width-one decomposition of the whole incidence forest is given by taking the endpoint pair of each edge as a bag.

For a fixed shared atom, each row contributes the polynomial S+(P−S)x, where S private completions pass and P is its full number of private completions. Multiplying these polynomials, summing over shared atom multiplicities and convolving the disjoint components gives the number of t values for each hit count. The 10079/161263 component supports all four hit patterns by the strict native overlap and complementary counts; the 1523 component has two; the three mutually disjoint root sets on 197 jointly have four. These facts hold at each positive finite odd cap, so precisely 32 patterns occur and at most four rows can hit simultaneously. The literal t=5827041445994061471712285 with exact reads (1,1,1,1,0,0) attains that upper bound. At the cap-one full period there are exactly 319543634864615217001920 four-hit positions.

The Python source checks complete histograms at caps one, three and a mixed assignment, including agreement with the exact inherited forest count. The independent root control uses full small CRT periods with private/shared exponents and checks mixed-cap analytic positivity. No all-inert-prime density, clipped interval count, or new frozen norm witness is claimed.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_private_digits_hit_histogram.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
