# No transport from the #771 coefficient census to #772's norm-one conic

The pinned [#771 source](https://github.com/Samsen879/a303656/blob/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts/README.md) concerns 32 original coefficient coordinates and 33 equations, with gauge x[1]=2. Its published depth-14 census is on the index-12 parent balls alpha=(8,5+2j,j,0) for j=0,1,6. It gives 4*11^29 roots per parent modulo 11^14. This audit inherits those counts and does not repeat the separate depth-15 obstruction for its published positive control.

The pinned [#772 proof](https://github.com/Samsen879/a303656/blob/6eea0e8bcfcd3b7d58ae5cabb1b32c7721d5520d/analysis/r12-pell-direct-fourth-positive-rank-zero-obstruction/README.md) continues [#770](https://github.com/Samsen879/a303656/blob/bb5e809b506b05692852c142f88338d964804f4b/analysis/r12-pell29-third-offset-obstructions-and-second-phase/README.md), using the rational direct parameter criterion of [#766](https://github.com/Samsen879/a303656/blob/f7270c4fe73f4cde7fa0902069ec9ec3fd63cdfb/analysis/r12-pell29-eight-positive-genus-one-selection/README.md). Its rational function field is that of Y²=1+lambda Z² with t=500Z^4+180Z². The scalar x, with lambda=(30−x²)/9, is constrained by 0<x²<30 and the rational squares x²+15, x²+120. The two rank-zero quotients exclude additional uniform +4 and +13 under these hypotheses. This audit carries those rank-zero results without rerunning the enumeration. The integer part of #772 transports the second protected Pell-29 progression from #770 and gives its exact valuation-one controls for t+1 and t+20. Isolated protected values t+4 and t+13 remain outside that conclusion.

No identification of a #771 root or parent ball with any of these parameters is supplied by either source. In particular the #771 gauge x[1]=2 used as the scalar x would give x²+15=19=8 mod 11, a nonsquare. More generally, no integral scalar mod 11 meets even the three square tests x²+15, x²+120, x²+60 of the stated direct +13 conditions. The interface mismatch concerns these literal inputs and does not claim the impossibility of all other algebraic maps.

## A direct-parameter control with the two base norms over Q

On E: V²=X(X+15)(X+120), start at (1,44). The exact group-law formulas in verify.py give X=x² for [6](1,44), where
```
x = 182474397681687851811779132999 / 42034264643268630632933383944 .
```
The executable also computes exact rational square roots of X+15 and X+120 and verifies 0<X<30. Thus lambda is a genuine rational parameter for both base norms, even though x has valuation −1 at 11. The identities follow by factoring t+9 as 9(1+(10/3)Z²)(1+(50/3)Z²) and t+16 as 4(1+5Z²)(4+25Z²). For each factor 1+cZ² with c−lambda a square, substitute Y²+(c−lambda)Z², and use the norm of 2+5iZ for the remaining factor of t+16.

Over Q_11, both normalized radicands (10−lambda)/(x/3)²=1+60/X and (50/13−lambda)/(x/3)²=1+(60/13)/X lie in 1+121 Z_11. Their square roots congruent to 1 lift uniquely to all depths because the derivative is a unit. Using those roots in
```
t+13 = 13(1+10Z²)(1+(50/13)Z²)
```
gives a uniform Gaussian norm on this conic over Q_11. The factor 13 itself is the norm of 3+2i. The finite replay prints the normalized root residues modulo 11^14 and the simple Hensel condition proves the all-depth local statement. These are scalar conditions on the direct conic, entirely separate from the original Gram-coordinate roots.

For the same rational lambda, 10−lambda is a unit of residue 2 modulo 13, so is not a rational square. This is a test of a rational square, not a test of Gaussian norms over Q_13. To see the global obstruction directly, a zero of 1+10Z² has residue field Q(sqrt(-10),sqrt(1−lambda/10)). The second radicand is positive and nonzero. This field contains i exactly when 10−lambda is a rational square: for a nonsquare positive second radicand the two imaginary quadratic subfields have square classes −10 and −10(1−lambda/10), and for a square second radicand the field is just Q(sqrt(-10)). The zero on the conic is simple, and the other factor 13+50Z² is 8 there. The constant extension by i is inert at this place, so a Gaussian norm has even valuation there, while t+13 has valuation one. This proves that the **same** rational parameter, with both base norms globally and an actual all-depth +13 norm over Q_11, has no uniform +13 norm over Q. It asserts nothing about any fixed integer Pell label.

## Replay

`python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Optional public filenames in ANCHORS.json order enable immutable byte readback. No #771 root enumeration or successor test is executed.
