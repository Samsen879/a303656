# Factored binomial obstruction for the original marked floor

The pinned [#773](https://github.com/Samsen879/a303656/blob/b80801c9f122165053593eb5f2f473e73171d472/analysis/r12-native-sieve-signed-endpoint-refund/README.md) endpoint result uses four odd exponents, equal label support modulo 16, and targets n=4 mod 216. The fixed marked labels of [#736](https://github.com/Samsen879/a303656/blob/635ab49b1fdce9f64a2020a4ecaa85c707af7906/analysis/native-effective-tangent-map-marked-rational-gram/README.md), [#768](https://github.com/Samsen879/a303656/blob/6ba2498138db49cef716b33bf6accd800d060edc/analysis/r12-marked-two-early-norms-ordinary-height/README.md) and [#774](https://github.com/Samsen879/a303656/blob/cc422d7177ff28206aba16b8946c4e8ad3fbbfa3/analysis/r12-marked-primitive-triple-factor-window/README.md) instead have even exponents and n−H=128 mod 512 with H=2 mod 8. Thus their actual target is 2 mod 8, whereas #773 needs 4 mod 8. There is no literal #773 -> #774 pair transfer. The unknown floor digits belong to the #768/#774 interface. Neither original window is changed.

## Factoring the dominant shared integer

Keep the original constants C,U,W,K and G=72P². Write A=K+U. Exactly C−WR=U, so H=3^C+5^C, h1=3^A+5^U, h2=3^K+5^(U+W). Let
```
T = (h1−h2)/G,  delta=(H−h1)/G,  L0=sqrt(T−1+2sqrt(delta)).
z=3^(−U),  T0=3^A(1−z)/G,  d0=5^(C/2)/sqrt(G).
```
The square factor 3^K has been extracted. There is an accurate two-term reduction on these exact inputs:
```
|L0 − ( sqrt(T0) + d0/sqrt(T0) )| < 3^(−1000000).
```
For proof set tau=(5^(U+W)−5^U)/G and d=sqrt(delta). Then L0²=T0+eps, eps=2d−tau−1 and 0<eps<4d0. Since d0<=d and delta−d0²<3^C/G,
```
|L0 − sqrt(T0) − d0/sqrt(T0)|
 <= (d−d0)/sqrt(T0) + (tau+1)/(2sqrt(T0)) + 2d0²/T0^(3/2).
```
Use sqrt(T0)>3^(A/2)/(2sqrt(G)). The three elementary exponent comparisons in the checker give 5^(U+W)/3^(A/2), 3^(C−A/2)/5^(C/2), and 5^C/3^(3A/2) each less than 3^(−1000100). The second uses 5^5>3^7. The third uses (27/25)^16>3 with C/32>3(C−A)/2+1000100. Along with sqrt(G)<3^40 this pays the displayed error. It does not certify an exact floor unless the rounding boundary is separated.

## Concrete algorithm and quantitative obstruction

The tested method evaluates the consecutive binomial prefix for sqrt(1−z) and encloses the raw omitted positive tail by an absolute width. All other contributions to L0 can even be granted exactly. This is a stronger assumption than the two-term reduction. The method must first get inside a CRT quotient cell of width B. The two native periods are B=236531289143232 and B=24557388032717775936.

In sqrt(1−z)=1−sum_{j>=1} b_j z^j, the coefficients are b_j=binom(2j,j)/(4^j(2j−1)), all positive, with b_j>=1/(4j²−1) from the central coefficient bound. Set
```
J=floor(A/(2U))=14498595864249038,
A/2−U*J=348075 .
```
If fewer than J terms are retained, the omitted term j=J alone, in original L0 units, exceeds
```
3^348075 / (sqrt(G)*(4J²−1)) > 104*max(B).
```
Thus the enclosure from zero up to a certified absolute tail bound is too wide even to select a quotient modulo 103. It contains more than a full cycle of quotient cells. This is a term-count obstruction after factoring, not a mantissa-precision estimate. With J terms retained, b_j<=1 bounds the further tail by 2*3^(348075−U)/sqrt(G)<1. Therefore J is the first consecutive prefix count giving a raw omitted tail below one unit, and also the first below either CRT period. Other ways to compute or compress the tail are outside this result.

The exact bounded control has A=84, U=12, G=2, B=7 and ell=4. The true ceiling of the factored radical is 77370836411927442888. Retaining just the first two binomial terms gives ceiling 77370836411927442920. Using u=1−floor((ell−ceil(L0))/B) yields quotient residues 6 and 10 modulo 103 respectively. Both ceilings are verified by integer square roots of explicit rational squares. This illustrates a carry failure of the truncate-and-round operation, not the value of a native digit.

The true native selector is still L0+B<=L<L0+2B followed by the strict Y<Y* choice. The previous mod-103 tests for the unrefined and refined original representatives remain unresolved. No ordinary-height third norm or whole-window conclusion is asserted here.

## Replay

`python3 -I -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Optional immutable public files in ANCHORS.json order are checked by Git blob hash. The standalone check uses only exact integer and rational arithmetic.
