# A stronger linear lower bound for free-phase covering cost

Let P be the primes p>3, p=3 mod 4. Select any finite subset of P, with one arbitrary residue class per selected prime. For all sufficiently large integer J, if the classes cover J consecutive integers, then
```
log product of distinct selected primes ≥ 2.964697 J > 59 J/20.
```
There is no numerical J0 in this certificate. The phases are arbitrary and the lower bound is uniform. A single class modulo K forcing a positive odd p-adic valuation at each of the J positions, some p in a fixed finite panel of P for every representative, likewise needs log K ≥ 5.929394 J > 59 J/10 when the position step is coprime to the panel. These are not lower bounds on finite-address depth or a conclusion about an independently fixed target n.

## The support and calibration

Use the even-prefix lower weights of [#183](https://github.com/Samsen879/a303656/pull/183) at D=tJ, t=9/2. For descending squarefree d, retain it if every even prefix product times the prime at its end is strictly <D, with sign given by the parity. The least-prime pairing gives Boolean lower sieve weights. Before calibrating, include every eligible prime ≤sqrt(D), with arbitrary phases in the covered interval. This costs o(J) by the prime number theorem in progressions and cannot harm coverage.

On 0<n<D, n=7 or 11 mod 12, the lower weights are exact for the ordinary divisibility sieve with these selected primes. To see this, pair at the least participating q. An unmatched negative term d, if any, would have dq²≥D. The factor of n after removing dq is 3 mod 4 and coprime to 3, so has an eligible prime r. If r≥q, the size is at least dq², impossible. If r<q it is missing, then r>sqrt D and q>sqrt D, again impossible. Empty participation contributes 1 exactly. The small-prime completion is essential: D=1602 and n=7·11·19 with only 11 and 19 participating give signed value −1 and actual value 0. The analogous least-prime pairing for odd-prefix upper weights, on 1,5 mod 12, rules out an unmatched positive with the same cofactor argument; the odd-prefix upper calibration is used below for bounded cofactors containing all their eligible primes.

Let C_+, C_− count the positive integers strictly below their argument in 7,11 and 1,5 mod 12. For x≥1/t put
```
h_+(x)=floor(x)−(4/3) C_+(tx)
h_−(x)=(4/3) C_−(tx)−ceil(x).
```
They bound from below the interval-count minus calibrated-count discrepancy with each sign. For d=1 the discrepancy is O(1). If m is a descending squarefree product, let R be its largest prime and A(m) the maximum of its odd prefix products times the prime at that prefix's end. Its supported completion pm has largest prime p precisely when R<p<D/A(m); the empty m is allowed for all p<D.

For fixed epsilon>0 and p∈[epsilon J,D), x=J/p, all eligible primes in potential cofactors m, or in a calibration cofactor smaller than tx, have been included for large J. Let W(x) sum h_{−(−1)^omega(m)}(x/m) over supported cofactors, including the empty m. By the odd-prefix upper-sieve identity and its calibration,
```
W(x) = (4/3) tau(tx) − G(x),
```
where tau counts the 1,5 classes with no eligible prime factor and G adds ceil(x/m) with positive sign for even parity and subtracts floor(x/m) for odd parity. For x≥1, G is at least the upper sieve count on 1..floor(x), hence at least 1. For 1/t<x<1 only the empty term contributes and G=1. So a missing p contributes at least (4/3)tau(tx)≥1+W(x) in the calibrated survivor budget, since the tau(tx) possible integers pk are disjoint for different missing p. For a selected p, charge its own unit plus W(x). In the original covering, each survivor under the selected p<D requires a separate prime ≥D, because such a prime hits at most one position. Dividing all charged prime costs by log(epsilon J) bounds their count below by the selected/missing comparison just obtained. Small largest primes can be discarded with a vanishing normalized error as proved next; this does not assume independently chosen CRT phases.

## Summability, strict integration and constants

A weighted majorant is (log(A/R)+1)/(A log R). To see summability independently of any numerical sigma bound, if y≥A/m set w_y(m)=log(ym/R)/(m log R). The two-prepended-prime recurrence is A(mpq)=max(pq A(m),q²) for R<p<q. For sufficiently large starting u, the fixed-progressions PNT and partial summation bound the reciprocal-log sum over u<p≤Y, Y≥2u, by (3/5)(1/log u−1/log Y). Applying twice gives the child bound (9/25)log(ym)/(m log R)≤(18/25)w_y(m), since ym≥A≥R². Integrating dy/y² gives the claimed weight contraction. One- and two-prime roots are summable by the same PNT. Finitely many smaller nodes have finite outgoing weight. This also dominates the full support count divided by J/log J because log J≤log(D/A)+log A+O(1) and D/A>R for any completion. For fixed m the normalized support tends to t/(2A), with the empty-m term t/2. Ending below epsilon J has a vanishing limit as epsilon→0 by the same summable domination. Add twice the full support count to each signed term before using nonnegative Fatou; subtract its convergent full-support total afterwards. This controls the infinite signed limit, not merely its finite truncations.

The resulting lower constant is
```
t/2 + I_−(1/t)/2 + (1/2) Σ_{m nonempty} I_{−(−1)^omega(m)}(A(m)/(tm))/m
I_s(a) = integral from a to infinity of h_s(x) dx/x².
```
Both 8-periodic h have mean 1/6 and the centered primitive has oscillation 14/27. Integration by parts gives I_s(b)≥1/(6b)−14/(27b²). The rational replay checks each piecewise monotonic endpoint up to 16, proving positivity for h_+ tails starting ≥14/9 and h_− tails starting ≥2/9. These cover all nonempty m. Direct lower bounds for sixteen seed gains plus the empty-m baseline give a rational result strictly greater than 2964697/10^6, with all displayed millionths rounded downward.

For the modulus claim, if no eligible prime in the finite panel supplied a stable odd valuation for one position, choose compatible even valuations at the panel primes and combine them by CRT, contradicting this position's certificate. Each stable positive odd valuation requires at least p² dividing K. Distinct stable primes give a covering by a residue class per prime, since the position step is invertible at p. Double the log-product bound. This does not establish the stronger separately proposed numerical estimate sigma<49/200.

Run `python3 verify.py` with assertions enabled (standard library). It checks strict endpoint conventions, both infinite tail sign bounds, sixteen rational gains and the calibration negative control.
