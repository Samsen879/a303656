# Independent A303656 Pell-29 transport and fixed-wing index delta

## #356 record

Carry the exact [#3431 review](https://github.com/Samsen879/a303656/blob/5fd2c7b05522ab86e4afdfc5a9b9922fd124594b/analysis/research-index-3426-356-wing-delta/AUDIT.md). Its prior replay fixes the full P0,Q0 periods on all 68 physical rows, and verifies the q=163 depth-two retained 54443, released 478243 and requested 6854803. The premature step hits 54443 at 19185. The quantified result takes an arbitrary finite eligible wing set with q>101 and p<2q^(e+1), together with one of the 36 phases and a forbidden-residue assignment, before choosing the parent. This delta reads the pinned receipt. The 4,788-corner coverage remains inherited.

## #766 to #770

In the original torus y²−29w²=1 set eta=(9801,1820), z=3w and t=500z⁴+180z². For **each fixed** C=eta^(R+Mk) of the second protected progression (k an integer, k≥0) and **each** integer m≥1, the functions t(C S^m)+h that are Gaussian norms over the rational function field, for 0≤h≤44, have exactly the offsets 0,5,9,16,17,18,26,29. The two extra positive identities after the six polynomial identities are the norms of 3(y+iw)(y+11iw) and 2(y+4iw)(2+5iz), respectively. The checker redoes their coefficient tests. Sources [#766](https://github.com/Samsen879/a303656/blob/f7270c4fe73f4cde7fa0902069ec9ec3fd63cdfb/analysis/r12-pell29-eight-positive-genus-one-selection/README.md) and [#770](https://github.com/Samsen879/a303656/blob/bb5e809b506b05692852c142f88338d964804f4b/analysis/r12-pell29-third-offset-obstructions-and-second-phase/README.md).

For an old panel entry (p,s), let P be its rational torus point modulo p², and put E=p times the odd part of p−(29/p). The reduction is the norm-one group of order p−(29/p), and each element reducing to the identity has p-th power 1 modulo p². The replay tests P^E=(eta^R)^E=(eta^M)^E=1 directly modulo p² for all 17 entries. In particular, the second R is 4 modulo 16, so a test requiring divisibility by 16 would reject it. For m=2^a, C^(-1)P therefore has a 2^a-th root among points killed by E, obtained using the inverse of 2^a modulo E. At this point y+1 is a unit, since reduction to (-1,0) would have order two. Lift the parameter w/(y+1) to rational values in that residue ball, avoiding any poles. Every excluded h has a panel point at which t+h has p-adic valuation one. Every rational Gaussian norm has even valuation at p≡3 (mod 4). Thus the obstruction holds on the 2^a pullback. For m=2^a d with odd d, the map S↦S^d induces a degree-d extension of torus function fields. Taking the relative norm of a hypothetical Gaussian norm would make the corresponding 2^a pullback raised to d a Gaussian norm. Its (d−1)-st power is already a square, giving the same contradiction. This is the lifting and descent method pinned at [#763](https://github.com/Samsen879/a303656/blob/231fb6aa5f07aaddc0c014d30c81f6292c3a3b4e/analysis/r12-pell150-distinct-seven-positive-family/README.md).

The physical certificate uses **one common exponent** for all gates of each progression. The cold replay checks both original signed lists: 16 specified t+h with 24≤h≤44, and all 31 labels 2t+h with −31≤h≤89 and h≡1 (mod 4). Each phase has 27 explicit valuation-one rows and 20 elementary rows. The 2-adic rows use 64|t, so the odd part modulo 4 of an offset of valuation at most four is preserved. The other rows use p⁴|t for p=3,7,11. The original lower exponent cut R−M<0<R is preserved, and t>31 at every admitted exponent. At the first permitted exponent and one step later the replay tests every explicit label, with eta^M=1 at its exact modulus proving constancy across k≥0.

A literal old-prime transplant fails: in phase one 23 divides t+36 exactly once, while in phase two t+36≡13 modulo 23. The new witness is 436433=719×607 modulo 719². The common label 2t+73 retains 17108403 modulo 4259². A sign mutation replacing 2t−31 by 2t+31 gives residue 62 modulo 1447. For +13 the old physical valuations at 23,43,59 disappear in phase two, even though its torus pullback remains obstructed. For example the rational torus witness (p,s)=(23,3) yields 230 modulo 23², whereas t+13≡13 modulo 23 on the entire second physical progression. This leaves isolated integer +13 on that progression open.

## #367 boundary

Each actual Pell point has t divisible by 216, and the +9 identity makes N=t+11 representable using 3⁰+5⁰. Its membership in the residue-11 physical slice uses X<N≤2X, including X=N/2 and excluding X=N. The checker exercises both real boundaries and their adjacent quarter offsets at the exact, separately unprotected n=1 Pell seed. For real X, the two denominators are floor(2X)−floor(X) and floor((2X−r)/216)−floor((X−r)/216). This supplies a point-level comparison only. The pinned [#367 proof](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md) uses the weighted selector and its own limiting estimates. No dependency on this Pell chain was established. Neither the fixed-wing nor Pell result gives an all-integer representation or a new density cap.

## Replay

Download the two immutable verifier files as data, then run the standard-library checker in this directory. Neither producer verifier is executed.

```sh
curl -fsSL 'https://raw.githubusercontent.com/Samsen879/a303656/f7270c4fe73f4cde7fa0902069ec9ec3fd63cdfb/analysis/r12-pell29-eight-positive-genus-one-selection/verify.py' -o pr766.py
curl -fsSL 'https://raw.githubusercontent.com/Samsen879/a303656/bb5e809b506b05692852c142f88338d964804f4b/analysis/r12-pell29-third-offset-obstructions-and-second-phase/verify.py' -o pr770.py
python3 -B verify.py pr766.py pr770.py | diff -u EXPECTED.txt -
sha256sum -c SHA256SUMS.txt
```
