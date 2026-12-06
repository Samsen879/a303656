# Genuine two-axis proper gcd recovery for a fixed target

For any fixed integer n, form the distinct positive residuals r=n−3^c−5^d, with c,d nonnegative. For each r define K(r) as the product of odd-valuation prime factors other than 2 and 5. The two-square theorem characterizes norm residuals by the absence of 3 mod 4 prime factors in K(r).

The “one prime, no gcd” certificate asks for a norm residual whose K(r) has at most one factor. Its failure can be certified by the complete ordinary-height menu. A broader candidate asks for a norm residual whose K(r) has all but at most one factor certified inside a strict proper gcd with a different positive same-target residual. The partner need not be a norm.

- **n=244976:** the complete menu has 95 labels and 94 distinct residuals. The seven norms all have exactly two factors in K(r), so none admits the “one prime, no gcd” certificate. The distinct labels (11,4), (10,7) give r=67204 and R=107802, with gcd 106 and K(r)=53·317. The output is 98²+240²+3¹¹+5⁴.
- **n=1538048:** the complete menu has 117 labels and 116 distinct residuals. The six norms all have exactly two factors in K(r). None of the six can expose either of those factors in a strict proper gcd with a different same-target residual whose label shares a coordinate. This checks every label of each numeric residual, including duplicates. The two-axis labels (11,4), (1,3) give r=1360276 and R=1537920, with gcd 356 and K(r)=89·3821. The partner R is not itself a norm because v_3(R)=3. The output is 450²+1076²+3¹¹+5⁴.

Run `python3 verify.py` without optimization for complete standard-library trial-division and pair checks at these two targets. No claim of the *first* failing target, universal proper-gcd coverage, or a full-prefix computational bound is made by this draft.
