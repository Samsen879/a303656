# CORE-X79 — Primitive direction height and prime sharing

For the same target construction as [#3908](https://github.com/Samsen879/a303656/pull/3908), write N = 3·2^k Q², where k ≥ 3 and Q is the odd lcm obtained by halving the exponents in the selected even prime powers. A complementary pair has even c = 2x and odd d = v. Its shift is 6 mod 8, so equality with N is impossible. Primitive means gcd(2x,v) = 1. Every complementary pair lies on its unique primitive ray with an odd multiplier, including x = 0.

## Exact height at the same target

Use H(c,d) = log max(3^c,5^d). Let A be the largest integer with 9^A + 5 ≤ N and V the largest odd integer with 5^V + 1 ≤ N. Then the exact maximum primitive legal direction height is log max(9^A,5^V). The extremal candidates (2A,1) and (2,V) are primitive. For the second, N − 5^V ≡ 3 mod 8 and N − 5^V ≡ 1 mod 3. The positive gap is therefore at least 11, so 5^V + 9 < N. The coordinatewise upper bounds follow from legality. In particular, if the maximum height of the prescribed primitive directions falls below this value, a maximum-height legal ray is absent. At fixed k, this height differs from log N by a bounded amount as N grows (for example 9^A > (N−5)/9).

## Prime reuse and an explicit escape test

Let p ≡ 3 mod 4 be a selected prime other than 3. Modulo p, complementary shift divisibility is equivalent to 9^x = (−5)^v. Because v is odd and 9^x is a square, −5 must be a quadratic residue. Discard primes failing this test. The prime 3 cannot divide a complementary shift or its residual when x ≥ 1.

If p^s divides the shifts at (2x,v) and (2y,w), put D = xw − yv. Raising the two congruences to w and v gives 9^D = 1 modulo p^s, and raising them to y and x gives (−5)^D = 1. Thus lcm(ord_{p^s}(9), ord_{p^s}(−5)) divides D. For two residuals with exact odd valuations at the same p, take s to be the smaller valuation when p^s divides N. In the first-missing-prime construction p^s does divide N. At s = 1, the second order equals ord_p(25), because −5 has odd order. In particular a common such prime must divide gcd(9^|D|−1, 25^|D|−1) for D ≠ 0. At determinant 1 or 2 the gcd is 8 or 16 respectively. At determinant 3 the gcd is 56, leaving only 7. This is a necessary sharing condition, including when each direction is evaluated at multiplier one.

For the actual selected primes surviving the residue test, set T = lcm ord_p(9) and U = lcm ord_p(−5), with empty lcm 1. If A ≥ T, take x = T floor(A/T) and v = 1. The pair is primitive and legal, and the shift is 6 modulo every retained p, hence no selected prime divides its residual. If V ≥ U, take v to be the largest odd multiple of U at most V and x = 1. The pair is primitive and legal, and its shift is 8 modulo every retained p. Here U is odd, and V − v ≤ 2U−2. These tests give escapes within T−1 horizontal steps or 2U−2 vertical steps of the physical edge. Consequently palette-only adaptive closure would require both A < T and V < U. These necessary conditions may be weak since orders can be large relative to log N.

## Exact replay of the two-ray target

For N = 10584, the selected primes are 3 and 7. We get A = 4, V = 5 and the exact maximum is log 6561. The primitive direction (8,5) attains this maximum, lies outside both prescribed rays and gives the norm 898 = 13² + 27². The other two primitive directions at that maximum, (8,3) and (8,1), also give norms, 3898 = 33² + 53² and 4018 = 7² + 63². In the last case, 7 divides the residual to exact order two, so simple divisibility would misclassify it. The original checks cover only the prescribed rays. The exact norm at a maximum missed direction resolves this target; the general A303656 conjecture remains open.
