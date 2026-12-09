# CORE-X57 — Moving boundary with a forced second norm

This is a partial representation theorem for A303656. In contrast to the blocked corner in #3883, the exact gap to the next shift here produces a representation while the closest shift has a prescribed odd inert valuation.

Take any even c with T=3^c, k=floor(log_5 T), and 9/25 < 5^k/T < 23/50. Such c occur infinitely often by irrational rotation: log_5 3 is irrational by unique factorization. Take any 5 <= d <= k, set P=5^d, and write 4P/5=A^2+B^2 with A=2*5^floor((d-1)/2) and B=0 for odd d or B=2A for even d. In particular 3 does not divide A.

For every pair of integers 0<u<=A/10 and 0<=v<=A/10 with u=3 mod 9 and v=0 mod 9, set
```
r = 2Au + 2Bv + u^2 + v^2,
n = T + P + r.
```
Then the least positive residual is r, which is not a sum of two squares, and the second least positive residual is (A+u)^2+(B+v)^2. It gives exact exponents (c,d-1).

## Ordering and valuation

In fact the exact physical menu is constant on the full interval n=T+P+r with 0<r<=P/4. Indeed n <= T+(5/4)*5^k < (63/40)*T, whereas 5^(k+1)>(9/5)*T and 3^(c+1)=3T. In the rectangle 0<=i<c and 0<=j<=k, even the largest sum is <=T/3+5^k<T, so all its pairs are legal and lie strictly below the two boundary shifts. At i=c the legal values are exactly 0<=j<=d, since 5P>P+r. The two largest shifts are uniquely T+P and T+P/5. Every residual is positive, including on the exponent-zero axes.

For the parametrized family r>0. If B=0 then r<=0.22 A^2=0.176P; if B=2A then r<=0.62 A^2=0.0992P. In either case r<=P/4. Also r=6A mod 9, nonzero mod 9 and zero mod 3. Since -1 is not a square mod 3, any norm divisible by 3 has both coordinates divisible by 3 and is divisible by 9. The second residual is r+4P/5, exactly the displayed norm by expansion.

## Size and extension

Both coordinate parameters have order A choices as d grows. For a given r, the number of pairs is at most r_2(r+4P/5) <= 4*tau(r+4P/5), by the sum-of-two-squares formula. The elementary divisor bound tau(m)=O_epsilon(m^epsilon) follows by bounding e+1 <= p^(epsilon*e) for all sufficiently large primes and taking a finite constant for the remaining primes. Since A^2 is either 4P/5 or 4P/25, this gives at least C_epsilon P^(1-epsilon) distinct targets for each sufficiently large d, with constants independent of c and d. Taking d=k makes P comparable to T and to n. Thus this is a cardinality lower bound on a moving family in a window of linear width.

For any r in the full physical interval the first two rows give a representation exactly when at least one of r and r+4P/5 has even valuation at every prime congruent to 3 modulo 4. In particular if 3 divides r exactly once, extending the second-row conclusion to additional offsets requires a parity proof for r+4P/5 or a different row. The ordering alone cannot do it: take d odd and at least 5. With A as above, impose r=3 mod 9 and r+A^2=7 mod 49. CRT provides a positive representative r<=441<=P/4, and both closest rows fail, at 3 and 7 respectively. This obstruction holds for a growing set of physical corners and leaves the rest of the legal menu open. At r=0 the corner itself represents n with a=b=0.

## Exact arithmetic check

For c=408 and k=278, exact integer enumeration of the legal shifts checked d in {5,6,139,140,277,278}. For each d cross the minimum and maximum allowed u and v values. All 24 endpoint checks confirmed the two largest distinct legal shifts, the exact 3-adic valuation one of r, and the displayed second-row identity. The enumeration is a check of the boundary arithmetic; the proof covers all parameters above.
