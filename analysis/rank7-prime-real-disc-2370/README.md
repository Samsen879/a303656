# Prime certificate for the auxiliary real discriminant of the literal rank-7 residual

Use the original cofactor C=(3^540+5^270+7986363−3^113−5^200)/(441·39929), and put M=C−2370². This draft certifies that the 832-bit M is prime with 38 elliptic-curve descent links and a terminal Pocklington check; it does not certify C prime, factor C, or decide whether C is a sum of two squares.

For a descent row, the curve is nonsingular at every prime factor of n. The computed point S and all required additions reduce modulo every prime dividing n: nonzero divisions use invertible denominators in the certificate ring. S is affine and qS is infinity, so S has prime order q over every such field once q has been certified recursively. The strict q>(n^(1/4)+1)^2 bound contradicts Hasse for any prime divisor at most √n. The explicit conservative integer bound in the checker implies this strict inequality. The final 4595908526371 is checked using the prime factor 2504323 of n−1, larger than √n.

Run `python3 -I -S -B replay.py` (standard library). Expected:
```
certified prime M 832 38 4595908526371
aux prefix 8192 178 13969
controls 401 409 1537329309 76016042
```

The continued-fraction output is a finite control and supplies no absence theorem for all ideals or all exponents. In the oriented-core construction, a root of −1 modulo a full primitive core c already produces a Gaussian gcd of norm c; conversely primitive coordinates recover such a root. Thus treating the full oriented root as a free input does not solve the original norm question. This is a follow-up to [#1169](https://github.com/Samsen879/a303656/pull/1169), not a dependent measurement of #1171's distinct auxiliary integer.
