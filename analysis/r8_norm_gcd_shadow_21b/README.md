# Separate norm-gcd minima from raw kernel capture through 21 billion

The input is the exact ascending [2483 frozen P1 holes from #165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/combined_21b_P1_holes.txt).
On these holes strict norm-gcd G1 and F have the same minimum for
every target, with sharp common cap 7858. Raw capture, which only
checks support capture for a norm source, has cap 894 and differs
on 19 targets. Both exponents change and 1<h<min(r,R); the partner
R need not be a norm. Strict norm-gcd means h is a norm and r/h
is P1, while F also asks for h to be P1.

Let K be the odd split support of a norm source, excluding 5.
Every such source on this list has |K|≥2. Its cheapest abstract
proper norm-gcd divisor outside F, if one exists, is the product
of K for rank two and the product of K without its largest prime
for larger ranks, times 2 for even n. To see this, the odd support
of the quotient can toggle at most one prime; rank two cannot
drop a prime because the gcd would then be F. Higher rank can
drop at most one and dropping the largest minimizes price. All
r and R are even for even n, so h must be even. The resulting
divisor is admissible in this abstract sense exactly if it is
strictly less than r. An actual partner is an additional condition.
The minimum abstract price over all sources is strictly above
the actual F minimum at every frozen target; 914 targets still
have some actual non-F norm-gcd edge at a higher price.

Run `python replay.py combined_21b_P1_holes.txt > result.csv`.
The input SHA is checked. The output SHA-256 is
`c6e0c55b5074cb81f36177da7820d65e318e5a9345af6d7ec1955c158f68370d`.
This replays every actual directed pair without bounding h. It
does not rerun or extend the P1 census, nor claim equality for
every target outside the verified list.
