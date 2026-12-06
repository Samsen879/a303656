# The next 53-adic digit at every layer and a native JR4 extension

The primary orbit and frozen baseline are [#3544 at be1f46a](https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md). The comparison panel is [#3552 at 65c09bb](https://github.com/Samsen879/a303656/blob/65c09bbd15bc01086754a79abbe3c0f91d626a6d/analysis/jr4-forty-return-gates/table.txt).

## A uniform next digit

For τ in {34,94}, let γ be either root of 7x²+τx+7, so γ+γ⁻¹=−τ/7. Put p=53, q=p^(c−1) for c≥1, and y=γ^q. Define
`C=7^(26q) y^(-26) Φ_53(y)`.
The centered sum y^(-26) Φ_53(y)=1+Σ_{i=1}^{26}(γ^(iq)+γ^(-iq)) is a monic integer polynomial of degree 26q in γ+γ⁻¹. Thus C is an integer. It is positive: y is real negative and both y^(-26) and (y^53−1)/(y−1) are positive. The root product in the resultant is exactly C² by reciprocity of Φ_(53^c) and Φ_(53^c)(γ)=Φ_53(γ^q).

Both roots are 53-adic units because 15 has square roots ±1283 modulo 53². Let ζ be the Teichmüller lift of ρ=γ mod 53; put γ=ζ(1+53a) modulo 53². Direct arithmetic in either embedding gives ρ^26=−1, and 7^26=1+28·53 mod 53². Ordinary binomial induction gives y=ζ(1+53^c a) mod 53^(c+1), since q=1 mod 52, and 7^(26q)=1+28·53^c mod 53^(c+1). In particular y^53=ζ mod 53^(c+1). As ζ−1 is a unit, expanding (y^53−1)/(y−1) and y^(-26) yields
`C = −1 + 53^c [−28+a(26+ρ/(ρ−1))] mod 53^(c+1)`.
Here a=−(γ^52−1)/53 mod 53. The bracket is 42 for τ=34 and 24 for τ=94. Hence v_53(C+1)=c at every layer. The finite replay verifies only the arithmetic constants; the induction proves the unbounded statement.

## Four positive residuals at the same matrix return

Use T=[[4,3],[5,4]] and n_j=70(T^j(1,1)^t)_1²+4≥74 for j≥0. The replay verifies these exact modular witnesses; each stipulated period returns the full matrix modulo p²:

| shift | p | address | period | nonzero unit |
|---:|---:|---:|---:|---:|
| 2 | 3571 | 3213900 | 12755612 | 3329 |
| 6 | 479 | 4790 | 114481 | 221 |
| 10 | 59 | 2360 | 3422 | 20 |
| 34 | 67 | 2010 | 2211 | 32 |

The combined address is R=1932378585632275800 modulo L=5524251813097840812. If gcd(k,L) divides R then simultaneous CRT with j=0 mod k gives an ordinary infinite progression. For k=ord_M(T), these are actual full matrix returns; the four positive residuals all have valuation exactly one at their corresponding primes, each 3 mod 4.

A genuinely new family outside the fixed forty gates uses one prime h from each gate (53 from the original gate), avoiding {11,19,29,47,239}. In each new gate choose the first eligible entry. For those 40 primes the replay checks that G_h=gcd of the four entries of T^h−I is >1. The order modulo G_h divides the prime h but is not one because the content of T−I is one. Therefore M=lcm G_h has order k the product of the chosen primes. This k meets every old gate and is odd and coprime to L (the witness primes 59,67,479,3571 do not occur among the chosen entries). Multiplying M by any 2^A adds only a power of two to k: the order modulo 2^a divides 2^a by lift from T²=I mod 2. The 2-adic part of L is 4, which divides R, so the new moduli remain covered. All forty old gates still fail to certify them because the order modulo M divides each extended order. This does not raise the unconditional 39-prime threshold to 40.

The 53-adic digit does not ensure a Gaussian inert prime of the correct odd depth in the original cycle for every higher layer. No claim is made for the unrestricted return order or the full original exponent menu.

## Replay

Save the table from the pinned #3552 URL above as table.txt, and run `python3 -I -O -B replay.py table.txt | cmp - REPLAY.txt`.
