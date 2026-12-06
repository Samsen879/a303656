# Split-label exponent gates and exact odd-a slice at b=2

Use [the complete three-seed parametrization, #3558 fixed head](https://github.com/Samsen879/a303656/commit/c3bef98c92001be945ee1c1ab7df1cb5714771d7). For s=3^a+5^b>32 we require 15(s−4)(s−32) square, equivalently x²−15z²=196 with x=s−18. The following tests are for all integer exponents a,b≥0, with no height cutoff.

For each modulus the seed states return to the identical ordered pair, so the listed entire periods give sufficient exclusion tests on all indices, not just all indices below a cutoff:
- Mod 120 (periods 60), the seed shifts miss the full residue sets of 1+5^b and 3^a+1; hence a,b≥1. If b=1, the size condition forces a≥4, and s=86 mod 162. All three periods (27) miss this residue. Thus b≥2.
- Mod 72 (periods 12), odd b requires odd a and seed (14,0). Positive even b requires one of the other seeds. Mod 5 the norm equation requires (s−18)²=1, which with b≥1 gives a=2 or 3 mod 4. Thus odd b requires a=3 mod 4. Mod 1650 (periods 150) excludes a=3 with odd b≥3, by checking the entire odd power orbit starting from 5³.
- For b≥3, mod 125 forces s=3^a. The three seed periods are 250 and 3 has order 100. The surviving a mod 100 in every seed are 2,3,7,10,15,22,23,27,30,42,43,47,50,62,63,67,70,82,83,86,87,90. In particular a=6 mod 100 forces b=2, and the full a=6 slice gives exactly 754.
- For a≥4, mod 81 forces s=5^b. The three seed periods are 27 and 5 has order 54. The first seed allows b mod 54 in {5,19,23,41}; the other two in {2,14,20,22,32,38,50}.

For b=2 put X=3^a+21 and Y=3^a−7. The test is that 15XY is square. Since s>32, a≥2. Their gcd divides 28 and 7 divides neither: each is congruent to the nonzero 3^a modulo 7. Moreover v₃(X)=1 and 3∤Y.

If a is odd, a=3 mod 4 and hence 5 divides Y but not X. We have v₂(Y)=2 by reducing modulo 8. No prime except 2 divides both X and Y; the square condition therefore gives X=3w². This means (w−3^((a−1)/2))(w+3^((a−1)/2))=7. The only positive pair is 1,7, giving a=3 and s=52.

If a is even, a=2 mod 4, so 5 divides X but not Y. Modulo 8 both X and Y have v₂=1. All other prime valuations are assigned to one factor except the fixed 3 and 5 from 15, yielding exactly X=30w² and Y=2v²; the converse follows by multiplication. This includes a=2,6, giving 34 and 754. Larger even-a solutions to these simultaneous equations and surviving higher-b classes are not ruled out.

Run `python3 -I -O -B replay.py` for the complete residue tables. These exclusions complement, and do not enlarge, the finite height scan in #3558.
