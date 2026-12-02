# Complete integer divisibility closure for the original whole-block C=1 corridor

This concerns the original exponent s=1 corridor only, with C=1 (no extra odd multiplier), complete odd cyclotomic blocks W_d=oddpart Phi_(16d)(3), d|8721, each assigned once to one side or omitted. Assume gcd(X,Y)=1, XY divides the original B, e=v3(XY)≡2 mod 4 and 1/3<r/s<3, where r=|X²−Y²|/2 and s=XY. The test rules out r dividing A within this exact corridor.

The signed degree normalization forces W_1 on one side and oriented normalized exponent 2. W_17 cannot be on the opposite side; it is legal on the same side because each block contains one factor 17 and B contains two. It must not be conflated with the absent case. If r divides A, since 3 does not divide r, it divides (3^69768−1)/2. The actual ratio yields max(X,Y)/min(X,Y)>4/3, hence max(X,Y)<2·3^34884. The cyclotomic envelope then bounds both signed-side degrees by 34885, so W_8721 of degree 41472 must be omitted. There are two branches and 3^13 leaves per branch. For each normalized pair the exponent t=2−u+v uniquely determines the side receiving 3^|t|.

Writing F=(X+Y)/2, G=|X−Y|/2 gives gcd(F,G)=1 and r=2FG. Thus r|A iff both F and G divide (3^69768−1)/4. In fact no leaf surviving the necessary bounds passes F|M. Both cases were independently rerun; the root implementation used the extra safe e and weak-ratio filters before testing the half-sum. The alternate implementation uses no such extra filter and separately tests r exactly.

Build `g++ -O3 -std=c++17 check.cpp -lgmpxx -lgmp -o check`. Run `./check 0` and `./check 1`. Verified outputs:
```
0 1594323 45666 1548657 0 hits 0
1 1594323 45690 1548633 0 hits 0
```
The columns are side17, visited, necessary-bound rejections, half-sum rejections, only-half successes, and full hits.
Alternative replay: compile replay.cpp with the same flags, then run `./replay absent split`, `./replay same split`, `./replay absent direct`, `./replay same direct`.

The positive control (104,153) uses C=17, so is not covered. Fixed Xi and the sixth original true Fano row remain unknown; five true rows are still best.
