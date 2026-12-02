# Chunked exact paired replay of the original low-s D=13 qp3 j=13 subset

This certificate uses the original fixed-U receiver 1694572635
on main 21ca85cc4eb2058ea165ceedabeb60425532a54d. The positive
R, negative L, high t branch retains blocks 34 and 36 outside k.
With F=q*p3 and E=F*s, the original closed height and square
conditions are

    ceil(EL/E) <= u <= floor(EU/E), e=E*u, e*k=N,
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

The originally proved lower bound B=296728550909 and the exact
low-s restriction s<=1588372 give F*B^3>EU and E<EL. Any
genuine residual divisor u has one or two prime factors counting
multiplicity. The residual stock tested is the original
R1=R_stock/(q*p2*p3), and the joint square panel is

    7 11 13 17 19 23 31 37 41 47 61 79 89.

At 17 the exact original valuation normalization is applied.
At 41 the previously verified unit square mask modulo 41^2
is used. Both radicands are tested on the same address.

## Predeclared whole-window subset and exact budget

Use all 36 known low-s stock multipliers satisfying s>1, in
both signs, before any terminal computation. This specifies
72 complete closed native signed windows. The two omitted
keys are (1,1) and (1,17). They would alone require 597709686585
projected addresses after the 17/19 gate. In contrast this
subset has 155080606821 projected addresses at that stage.

An independent preflight builds both order and square-prefix
projections and counts 44618596205 actual visits to the terminal
selector, within the explicit limit 45000000000. It emits the
full predeclared key, native length, chunk count and visit ledger
before starting the expensive stage. The five previously empty
windows (193,17),(577,1),(577,17),(6529,17),(55777,17) are
rechecked inside the selected subset. Every native interval
is u=a+b*x with b=32*3^27 and 0<=x<n. The verifier checks both
physical endpoints and the adjacent indices outside their
closed bounds.

## Segment intervals and two independent exact paths

Every selected native window is partitioned into inclusive
index intervals of width 2^35, except possibly the last.
For example, index endpoints [0,34359738367] and
[34359738368,68719476735] are adjacent inclusive segments.
The receipt exposes each actual index [lo,hi], both u endpoints,
and both e endpoints. The implementation checks that the
next segment starts at hi+1 and that its first u is exactly
one native stride after the preceding last u.

The baseline uses all 27 original order allocations, two
generalized CRTs, forward prefix offsets and the C++ scalar
selector. The transferred path uses the six-rule common bands,
recorded six-bit atom memberships, reverse prefix CRT and
Python exact packed square masks. Both use the same native
height and all 13 original square gates. They clip every
projected step class to the segment by independent formulas.
The baseline uses an integer ceiling from the original first
address; the transferred path uses the segment's first CRT
residue and its lower onset gate. The resulting 17/19 and
7/11/13 starts are compared exactly.

For every segment both methods compare the complete ordered
terminal indices, exact (u, six-bit-mask) lists, every exact
atom count and modular residue, and all 64 intersection and
64 union count/product queries. In the six-rule path, sparse
terminal addresses of each atom are multiplied in chunks of
width 32. The baseline reduces each factor individually.
Both paths check each mask against the six literal floor and
congruence tests and its union membership against all 27
rules. The canonical point hash is generated only after
the full exact list comparison.

## Count and product conservation across all segments

Let c_(t,S) and P_(t,S) be the count and product for exact
nonempty rule mask t within segment S. Disjointness of the
literal intervals gives exact full-window identities

    c_t = sum_S c_(t,S),
    P_t = product_S P_(t,S) mod R1.

The window intersections and unions can be formed after
these per-mask merges, or formed in each segment and then
multiplied across segments. The verifier compares both ways,
including their integer counts, for every possible query.
The 17/19 and early-prefix counts summed over the segments
must recover the independently measured full-window counts.
An exact window receipt is emitted only after all segments
match and these conservation checks are complete.

The segment ledger stores the actual numeric residue of
every nonempty atom, not just its digest. The small
verify_segment_conservation.py tool uses direct mask selection
and a streaming read of those numbers to replay these
endpoint, count and product checks without repeating the
terminal point scan. The separate complete paired solver
recreates those atoms from the addresses.

## Exact result and resources

    complete signed windows                   72
    inherited empty windows rechecked          5
    literal inclusive segments               122
    projected addresses after 17/19 155080606821
    after 7/11/13                    44618596205
    terminal distinct signed addresses  1991189
    terminal six-rule labels            2170694
    largest terminal segment             153559
    nonunit window gcds                        0
    actual square hits                         0

The full union product for each selected complete window has
unit gcd with the actual residual stock. All 67 previously
outstanding selected windows close; the five inherited
empty windows are also confirmed. Both s=1 windows remain
outside this certificate. There is no whole-j13 closure claim.

At most one compiled worker is live. A 256 MiB address-space
hard cap is inherited by each of the Python parent and the
worker. The recorded sum of the Linux per-role peak RSS
values is a conservative upper bound on simultaneous usage.
A 590-second alarm and a 600-second outer timeout bound the
paired calculation. Segment data is emitted as it completes;
only one exact ordered terminal list per path per segment
is retained, and released before the next segment. No large
raw address list is materialized. Timing reports sum the
same-window evaluations for the scalar and packed paths and
report the complete paired wall time separately. The fresh-worker
measurement was 164.09 s baseline, 49.14 s transferred evaluation,
and 240.96 s for the complete paired run including preparation.
The separate peak RSS values summed to 188904 KiB (184.48 MiB).
The observed measurement is saved as OBSERVED_METRICS.json.

The pinned setup independently reconstructs both original
seven-row anchors 1694572635 and 337744603, checking both
oriented Gaussian norms and their difference, both heads,
ordinary heights, all 49 exact valuations and 42 inert
conditions. The true original in-height qp3 divisor control
replays two closed-endpoint, overlapping fragments. Its
intersection has gcd p3=55432752090077377 with the original
R_stock/q, while its two original signed integer radicands
remain nonsquares.
