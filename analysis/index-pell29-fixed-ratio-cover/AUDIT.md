# Two fixed lifted defect ratios do not cover the remaining +13 indices

Use the original second R+Mk, k>=0, of [#770](https://github.com/Samsen879/a303656/tree/bb5e809b506b05692852c142f88338d964804f4b/analysis/r12-pell29-third-offset-obstructions-and-second-phase). Its 47 protections are inherited unchanged. The pointwise equivalent conic of [#829](https://github.com/Samsen879/a303656/blob/828ba33ae673639956040ec9e1e5cf28b2c1cc16/analysis/pell29-aligned-fixed-multiplier-conic/README.md) has the square condition
```
Q_k(r) = 13Y(k)^2+9W(k)^2 +448W(k)Y(k)r +(4453W(k)^2+9Y(k)^2)r^2 .
```
The precise proposed cover uses at most two fixed rational defect ratios r in the two exceptional disks 1886 and 1028 modulo 47² of [#830](https://github.com/Samsen879/a303656/blob/d519abeb3faf8653d6f7fc16e91443c42c03ffd2/analysis/pell29-aligned-defect-local-tests/README.md), including the proposal to take one in each disk. The test is that for every index left after the prior 19207/1283 odd-factor screens, at least one chosen ratio passes the 2-adic and 47-adic conic square tests. This proposed cover is impossible. Three fixed ratios do cover these **two local tests**. This is not a claim about a cover at all primes, the existence of a global rational conic point, an index-dependent rational ratio, or ratios outside the specified disks.

## Uniform 47-adic clock and the two-ratio bound

Write p=47. On the original progression, Y is divisible by p exactly once, W=9 modulo p, and eta^M=1+16p² sqrt(29) mod p³. For a nonzero integer step h, write the Pell step through Mh as U+Z sqrt(29). Binomial lifting and its norm-one identity give
```
v_p(Z)=2+v_p(h),  v_p(U−1)=4+2v_p(h).
```
Pell addition gives v_p(Delta Y)=2+v_p(h) and v_p(Delta W)=3+v_p(h). For each r in either lifted disk, Q_k(r) is divisible by p². Its Y derivative reduces to 448Wr modulo p, which is a unit. Thus phi_r(k)=Q_k(r)/p² satisfies v_p(phi_r(k+h)−phi_r(k))=v_p(h). It permutes the residue classes at each finite depth. This argument does not average over the ratio. A fixed ratio passes the 47-adic square test at index density 47/96, by summing even valuations with a nonzero square leading unit. The class not decided at depth e has density p^(−e).

The full finite clocks of the previous two factor screens are 291*19207^a and 641*1283^b. Both are coprime to 47, so at each finite truncation CRT gives product densities with the 47-adic events. Their geometric remainders tend to zero. Therefore on the set S remaining after both earlier odd-factor screens, each ratio still passes at conditional density 47/96. The union for any two ratios has conditional density at most 47/48, before imposing even the additional dyadic test. At least 1/48 of S must fail both. On the full original index line this gives the explicit lower density
```
(1 - 11465142685/1150106870808)/48 = 1138641728123/55205129798784.
```
This is a failure density for a proposed finite menu, not an isolated +13 exclusion density.

## Sharp local cover with three ratios

The exact ratios 1886, 208674 and 196278 are in the stated disks. All are 2 mod 4. In the original phase 16 divides W and Y is odd, hence Q_k(r)=5+r²=1 mod 8 for all three ratios. All pass the 2-adic square test. The exact affine 47-adic first forms, in the listed order, are
```
phi_1(k) = 21 + 44 k
phi_2(k) = 26 + 3 k
phi_3(k) = 22 + 44 k       (mod 47).
```
They follow directly from the slope 448*9*r*29*9*16 and the original k=0 carries. The first two forms are negatives of one another. If k is not 7 mod 47, one of them is a nonzero square because −1 is nonsquare. At k=7 mod 47 both vanish and the third is 1. Thus the three fixed ratios give a cover for the two named local tests on every original index. In particular three is minimal within the specified disks for covering S.

## Native failure inside both even-factor lobes

The first two ratios fail together throughout
```
k = 125544035050027197045186 + 250218329233852420194219*j,  j>=0.
```
This is CRT on k=1098525 mod 291*19207², k=338003 mod 641*1283² and k=7 mod 47². The actual factors U=1+90W² and V=13+450W² have v_19207(U)=2 and v_1283(V)=2. Thus neither earlier prime vetoes these indices. Yet the first two ratios have exact valuation three in Q_k at 47, with leading units 41 and 34. The third has exact valuation two with unit 1 there. Exact Pell step identities at 19207³, 1283³ and 47⁴ make every read constant on the whole CRT progression. The original 2t+73 and t+36 marker residues are also checked at the representative. This is a true failure of the specified two-ratio cover and leaves the third-ratio global conic question open.

## Replay

Run `python3 -I -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Three optional public source arguments in ANCHORS.json order verify their Git blobs; the #770 R and M literals are matched without executing inherited code. The replay uses only the Python standard library and a bounded local residue calculation.
