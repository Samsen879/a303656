# Actual fixed-U D-13, (769,29)

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The covered domain is the original positive-R, negative-L, high-t low
qp2 pair (769,29) and the actual residual block of 1013 bits and order
2448. By original ledger count it is smallest of the three open pairs.
The other counts are 722071857395 for (17,31) and 192573280318 for
(193,30). Under the common seven-prime mask its visit upper bound is
298598400, below the other pairs' lower bounds, 1282867200 and
962150400 respectively.

| j | Side | Start a | Step b | Length n | Original all-depth count |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 519699847680815905 | 14688 | 760951166444 | 99459132502 |
| 2 | 1 | 519699847680840385 | 132192 | 84550129605 | 11051014722 |
| 3 | 1 | 519699847681589473 | 1189728 | 9394458845 | 1227890522 |

The verifier reconstructs all three raw rows and keeps every finite
endpoint in ell=a+b*x, 0<=x<n. With e=F*769*ell, it verifies the original
e interval at the endpoints and the rational bounds
lo*e_max <= N <= hi*e_min. The original signed-real endpoint inequalities
are rerun on the frozen data. The 11/41 gate is maintained exactly,
including nonzero squares at 41. All three original steps are multiples
of 17, with fixed nonzero square signatures there. At 19 the genuine
residual prime is a unit, and the exact original accepted classes are

    1,2,4,5,6,8,9,10,11,13,14,15,17,18 mod 19.

Both original readings are nonzero squares on those classes, so they
retain the full 19-depth gate with no terminal exceptions. The verifier
independently intersects these classes with every original CRT column
and recovers the phase counts above.

The nested CRT uses P=1293017=11*41*47*61 and Q=26381=23*31*37.
The 11520 offsets modulo P are independently checked against the frozen
literal 11/41 CRT searched with the 47/61 square-unit or square-zero
necessary reads. There are 960 offsets modulo Q. Every phase has eight
disjoint slices of 1440 left offsets. The two directions form

    r+P*((t-r)*P^-1 mod Q)
    t+Q*((r-t)*Q^-1 mod P)

and retain the progression x=x0+PQ*h inside its finite original interval.
The forward path reads extra gates at 79,97,89,67 and the original
19 gate on ell, with balanced integer chunk multiplication. The reverse
path uses independently converted index residue sets and reduction
after each literal factor. The raw steps required to be units are
checked exactly, as are the unsigned machine-word bounds under both
paths. A separate sorted cyclic-interval count checks the exact
endpoint visit count for every window.

All 24 full residues, visit and factor counts, index sums and hit
lists agree. The nonunit fixture is additionally checked against
elementary enumeration with exact hits.

| j | Prefilter visits | After four added gates | Factors after original 19 |
|---:|---:|---:|---:|
| 1 | 246709345 | 759455 | 559103 |
| 2 | 27412152 | 84533 | 62408 |
| 3 | 3046061 | 9499 | 6988 |

All 24 individual gcds and the combined gcd against the genuine modulus
are one. The combined residue SHA-256 on canonical lowercase hexadecimal
without prefix/newline is
4961ef787fa6de1afb5089f465b156eba9e1a81a47cd5abd4f8fb5de09c35cbb.
The exact receipt SHA-256 is
92373bf51c861e870f23985522d1d7cd12941fe07bc2cbeb4c45730e72c8d7ab.
The 277167558 visits, 853487 intermediate survivors and 628499 product
factors concern the new mask. The original ledger cut is 111738037746.
The prior 1026383175459 addresses leave 914645137713 over the two
still-open pairs.

A whole-ell hit would be checked by actual e|N, actual k=N/e, original
height bounds and both signed square equations. The predecessor sources
replay the two genuine seven-row anchors 1694572635 and 337744603
with original heights, heads, signed Gaussian norms and difference,
49 exact valuations and 42 inert checks. The literal qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again gives two signed integer nonsquares.
