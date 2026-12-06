# Exact joint split/nonsplit Pell phase compatibility at 31 and 179

**The four nonsplit rows have an exact joint test.** A reachable \(t+32\) gate at 179 fixes the relevant exponent modulo 15 up to sign. At 31, an order increase by 31 always lets that phase avoid valuation one. Without the increase, the fixed phase must pass the table below. On the genuine \([13]P\) chart, two local generator choices with identical orders give opposite answers.

Here “safe at 31” means \(v_{31}(t+9)\ne1\). A residue of zero modulo \(31^2\) passes this test.

### Joint test

Use normalized coordinates \(Y^2-\lambda Z^2=1\), and write \(t(Z)=500Z^4+180Z^2\). The coordinate scaling from integral Pell coordinates is a unit at both primes in the stated rows.

At 31, write the split eigenvalue of the unit as \(Y+\sqrt\lambda Z=3^A\bmod31\), and take \(A\bmod15\). At 179 use the indicated generator of order 180 and let \(B\bmod90\) be the unit's discrete log after quotienting by sign. Taking these quotients is exact because sign and inversion preserve \(t\).

Write the elliptic index as \(k=\pm(r+46j_{179})\), and put \(g=\gcd(B,90)\).

| \(r\) | \(\lambda\bmod179\) | Generator \((Y,Z)\) | Gate logs mod 90 | Allowed \(g:c/g\bmod15\) | Exceptional \(j_{179}\bmod179\) |
|---:|---:|---:|---:|---|---:|
| 8 | 91 | \((35,10)\) | \(\pm8\) | \(1:8,\ 2:4\) | 13 |
| 13 | 137 | \((73,1)\) | \(\pm29\) | \(1:14\) | 60 |
| 16 | 55 | \((45,1)\) | \(\pm24\) | \(1:9,\ 2:12,\ 3:8,\ 6:4\) | 161 |
| 22 | 23 | \((56,2)\) | \(\pm21\) | \(1:6,\ 3:7\) | 120 |

Here \(c\) is the positive displayed gate log. An unlisted \(g\) fails the 179 gate. At the exceptional lift the unit order must also increase by 179 from depth one to depth two. At the other lifts the listed \(g\) suffices at 179.

For an admitted row, compute the forced 31 phase
\[
s=A(c/g)(B/g)^{-1}\pmod{15}.
\]
If the unit order increases by 31, the joint test passes. Otherwise write \(k=\pm(r_{31}+6j_{31})\), with \(r_{31}\in\{1,2,3\}\), and apply this table.

| \(r_{31}\) | \(\lambda\bmod31\) | Phases that fail without order growth |
|---:|---:|---|
| 1 | 1 | \(\pm4\) unless \(j_{31}=1\), and \(\pm7\) unless \(j_{31}=0\) |
| 2 | 16 | \(\pm3\) unless \(j_{31}=12\) |
| 3 | 5 | None |

The exceptions in this table are modulo 31. Passing the 179 gate also gives \(t+25\equiv-7\bmod179\), so the \(+25\) shield imposes no further choice.

### Why the test is exact

At 179, the exponent \(n\) must solve \(Bn\equiv\pm c\bmod90\). For every admitted \(g\), the reduced modulus \(90/g\) is divisible by 15. Thus **all** admitted exponents give phase \(\pm s\) at 31. Lifting at 179 leaves that phase fixed.

For the 31 table, the formal parameter of \([6]Q\) on the isogenous curve is \(13\cdot31\bmod31^2\). Translating by it and rescaling the unique prime-to-31 lifts gives the following values of \((t+9)/31\bmod31\) at the possible collisions:
\[
\begin{array}{c|c|c}
r_{31}&s&(t+9)/31\\ \hline
1&\pm4&25+6j_{31}\\
1&\pm7&j_{31}\\
2&\pm3&24+29j_{31}\\
3&\pm7&0 .
\end{array}
\]
All other phases miss the roots modulo 31. If the order grows by 31, the depth-two kernel moves \(t+9\) through all 31 lifts at each collision, since \(Yt'(Z)\) is a unit there. The depth-two 179 period is coprime to 31, so this movement is available while holding the 179 gate fixed.

### Genuine chart and controls

For \([13]P\), the direct \(+4\) Pell radicand is positive, nonsquare and 607 bits. Its coefficients are \(\lambda\equiv373\bmod31^2\) and \(\lambda\equiv15531\bmod179^2\). Fix the 179 generator lift \((2937,27567)\) of order 180. It gives \(t+32\equiv29535=165\cdot179\) at \(n=29\), and any passing exponent is \(\pm29\bmod90\).

| Local generator at 31 | Order mod \(31^2\) | Exact result |
|---|---:|---|
| \((384,952)\) | 30 | \(n=29\) passes, with \(t+9\equiv781\bmod961\) |
| \((958,325)\) | 30 | Every passing 179 exponent fails at 31, with \(t+9\equiv186=6\cdot31\bmod961\) |
| \((462,232)\) | 930 | \(n=1379\equiv29\bmod90\) repairs the obstruction, giving \(t+9\equiv0\bmod961\) and the same 179 residue |

The last generator is the obstructed one multiplied by \((1,31)\) modulo 961. These are exact local projections for the actual chart. Whether its global Pell unit supplies any of them remains undecided.

Run `python3 verify.py` to reconstruct [13]P, verify both exact local tables, and reproduce all positive and negative controls. The exceptional 179 index classes are from [#585](https://github.com/Samsen879/a303656/pull/585). No global unit realization is asserted.
