# An entire native mod-121 parent stops at level seven

The fixed mod-121 parent of the positive sixth-level branch in [#202](https://github.com/Samsen879/a303656/tree/0dc5998c38910bb4164d6ebc2a61f06e41ea7620/analysis/r10_native_sixth_lift_branches) has exact original-coordinate counts
```
N5=11^18, N6=11^21, N7=0.
```
This covers every unknown higher digit, not just the previously listed point or its narrower mod-1331 branch. It concerns one native index76 parent. Its second coordinate mod 121 is 29; the separate positive seventh-layer control of #217 has second coordinate 7. The negative mod-1331 branch of #202 is also in a different mod-121 parent. No conclusion about the complete native chart, B2328, or integral representability follows.

## Unit-ideal certificate and exact counts

The two checkers reconstruct the identical mod-121 kernel K (32 by 7) from the original evaluator and a 25 by 25 minor of determinant 7 mod 11. The unit rows force every prospective seventh-layer point of this parent into w+121 K t+11^4 h. The h term is unrestricted here; the test shows that no completion works. On w+121 K t the two needed lower residuals, after dividing by 11^4 and reducing mod 11, are P0=10 L² and P1=G+6 L² for two independent linear forms L,G. Their original coordinate derivatives vanish mod 11, so neither gate changes with h. The three latent highest coefficients A16,B16,C16 are individually divisible by 11³; their mod-11^4 values are affine in t and unchanged by h. The highest original equation A16 B16−C16², divided by 11^6, therefore also ignores h and gives H=10+L(8+6L+9G)+4G. In the ordinary coefficient ring over F_11,
```
1=(10+3L)H+(4+8L)P1+(9+5G)P0 .
```
Hence the three necessary gates cannot vanish simultaneously. Before level seven, the fifth-level gate has zero set ker(L,E,G) of dimension four. In its checked affine coordinates t=aB0+bB1+cB2+dB3, the raw row-28 carry is 3a. For a=0 the other left-null carries vanish, and the three active derivatives span L,E,G. There are 11^4 compatible mod-1331 subparents at level five, each with 11^14 recovered original coordinates, and 11^3 at level six, each with 11^18. These factors also follow from the 25 unit, 3 valuation-two, and 4 free Smith directions in the independent checker.

## Reusable fixed-p³ precision control

At a fixed mod-p³ parent x, with c=F(x)/p³, the scaled equation mod p⁴ is c+Jv+p³ Q_x(v mod p). Its sufficient source precisions are F(x) mod p⁷, J mod p⁴, Q_x mod p; the cubic source disappears in this fixed subparent, but not generally in the enclosing mod-p² ball. To reuse a Smith diagonal D0 modulo p³ one must retain the integer matrix carry T=(UJV−D0)/p³ mod p, in addition to the right-hand carry. After the regular low digits are fixed, the high gate is quadratic; a compatible high gate point lifts with multiplicity p^(sum low valuations + 3*number of free coordinates). Each low coordinate is fixed modulo p^(4−valuation) and each high coordinate fixes only its lowest digit. This is a coordinate count, not algebraic multiplicity. The independent mixed p=3,5 controls enumerate the exact original coordinate sets and show that deleting a matrix correction or right-hand carry can falsely accept a root.

## Replay

Run `python3 -B verify.py` for the self-contained evaluator-hash and unit-ideal verifier. It includes the original MIT-licensed evaluator. Independently, place audit_r12_parent.py beside the base scripts and frozen inputs of [#217 at 8efc055](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) and run `python3 -B audit_r12_parent.py frozen`, with assertions on. The positive control hash is `b3a65dcced6245baa039fb326ef6f65a88792febe54a39031af89f8b568895b9`. Both independent original-coordinate replays passed.
