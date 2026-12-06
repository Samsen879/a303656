# Stronger exact cap on the same literal common multiplier

Under the exact assumptions of README.md, the coefficient bound strengthens to 1≤|e|≤679385171844878128555049190413, with identical cutoff |q|<2^40334. This is 4.2875 times 2^97. T=39929 C remains literal; do not substitute the distinct n(n+r) donor radicand.

The original Legendre argument applies throughout because the replay certifies 2r (2^101)^2<floor(sqrt(T)). There are 24 norms with complete denominator Q<D (2^101)^2; testing gcd(Q,r/D)=1 and b(r/D)<H leaves 21, of which only row (676,20173) is under the strengthened cap. It has D=r. The code certifies Q=4 F A with F squarefree (seven certified primes), gcd(F,A)=1, floor(r/F)=456, gcd(A,456!)=1, A nonsquare. Thus the squarefree part contains F and a prime >456, hence exceeds r. For any remaining admissible row, writing g=(r/D)t forces Q t^2=|w|e^2 with r'=(r/D)w, so its squarefree part would have to be ≤|w|<D. The only row is impossible for any e. The strict candidate inequality excludes the next row (715,19836) at the cap itself; its square divisor remains unclassified here.

Run `python3 -I verify_larger_cap.py`. The full 17,177,783-convergent replay and all exact prime certificates pass. Original C remains UNKNOWN.
