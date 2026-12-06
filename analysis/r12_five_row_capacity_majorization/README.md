# Five-row shared projection with phase-dependent capacity majorization

For the actual integer exceptions in X < n <= 2X, the fraction has limit superior at most 224919250630854/10^18 (below 224.920 ppm), and at most 227614963118998/10^18 (below 227.615 ppm) normalized within each fixed mod-216 slice. The worst slices are 23 and 131. This is not an effective finite threshold, a density-zero result, or a pointwise proof.

## Certified inverse-moment bound

Use the real five-row seed and phase selector of [#238](https://github.com/Samsen879/a303656/pull/238). For the five subsequent frozen-order rows 43,127,211,631,883, the joint exponent grid is (u,v) mod (315,35), extending the seed grid (315,5) by the same extra v mod 7. If k seed cells survive, t=7k cells survive on the joint grid.

For any nonempty projection onto a subset of the five new rows, sort its unconditional label capacities a_i in decreasing order. Every seed-conditional cell count x_i is between zero and a_i, and sums to t. The maximizer of sum x_i^2 fills the largest capacities up to t, then any leftover in the next capacity. For each q, the sum of the q largest actual counts is at most min(t, sum_{i<=q} a_i); this is the exact top-q sum of the filled vector, so majorization proves the claim. After dividing by t^2 this bounds the projection collision probability. This is sharp given just the capacities and total mass, not necessarily for any actual seed.

Use these positive-coefficient projection bounds in the exact second moment from [#337](https://github.com/Samsen879/a303656/pull/337). If m=k/1575 and mu_i is the true phase's unconditional maximum atom, each new conditional target removes at most b_i=min(1/7,mu_i/m) from the seed mass fraction. The cap 1/7 follows from the common-fibre structure, not from multiplying independently. The normalized block mass R therefore has mean one and lower bound ell=(1-sum b_i)/delta_5>0. The exact identity 1/R=1-(R-1)+(R-1)^2/R gives the certified reciprocal factor U5=1+(E_upper R^2-1)/ell.

In applying U5 remove all five corresponding original factors from the frozen seed inverse product K. The comparison with [#336](https://github.com/Samsen879/a303656/pull/336) independently removes only the first two original factors from K. One must not use both replacements cumulatively. As a separate proof of strict per-seed gain, whenever m>=3/5 the rough cap certificate gives U5 <= 10591485333211286803026209/10572110451808215137856000, which is strictly below L5/L2=13852241092240425/13821177237631009 for the original five- and two-row products. Here the verified actual minimum m is 1095/1575. Thus the new factor K*U5/L5 beats even K/L2, before the two original replacement factors of #336 (each >=1).

## Replay and transfer

Run `OPENBLAS_NUM_THREADS=1 python3 replay.py` with NumPy. The program recomputes phase capacities and the entire native seed selector in all 216 slices, with exact integer counts and only upward rational ceilings. It outputs both the frozen and [#327](https://github.com/Samsen879/a303656/pull/327) fresh-row tail cases against matching #336 controls. It inherits the fixed-slice integer transfer with o(1) from [#208](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390) and [#212](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60).
