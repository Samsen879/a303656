# CORE-X106 — A moving 43 phase and a bound on order-42 coverings

A303656 remains unresolved. Write \(R=n-3^c-5^d\). Use the X105 congruences \(n\equiv177580453\pmod{180193188}\), which hold on the same X100 targets. For \(c\equiv5\bmod6\), define \(d_0(c)\bmod42\) by \(5^{d_0(c)}\equiv43-3^c\bmod49\). It is unique, depends only on \(c\bmod42\), and is \(5\bmod6\). Within \(d\equiv d_0(c)\bmod42\), exactly six of the seven lifts modulo 294 have \(v_7(R)=2\), since \(5\) has order 294 modulo 343. The lifts depend on the actual \(n,c\).

## A moving exact-valuation phase at 43

In the seven row phases \(c=5,11,17,23,29,35,41\bmod42\), the values of \(d_0\) are \(17,35,11,29,5,23,41\), and the corresponding sums \(3^c+5^{d_0}\bmod43\) are \(13,37,17,21,4,25,12\). Both bases have order 42 modulo 43. Refine the X105 arithmetic progression by \(n\equiv13\bmod1849\), giving \(n\equiv258214225669\bmod333177204612\). On this refinement, use \(c=5+42u,\ d=17+42v\). Since \(3^{42}\equiv1+2\cdot43\) and \(5^{42}\equiv1+42\cdot43\bmod1849\), the sum modulo 1849 is \(13+43(36+13u+15v)\). Thus \(v_{43}(R)=1\) except at one \(v\bmod43\) for every \(u\). Combining the column lifts modulo 294 with these modulo 43 gives 252 exact-\(v_{43}=1\) classes out of the 258 exact-\(v_7=2\) classes modulo 12642 in each such row. This refinement is asserted on the displayed arithmetic progression. The upper bound below also holds on the original X100 targets with their prescribed digits.

## Exhaustion of the primes for which either order divides 42

For all targets satisfying the X105 congruences, at most
\[
 \frac{1224941239}{3055946985}<\frac{401}{1000}
\]
of the exact-even-7 slots in a full period rectangle can have a prime divisor from the inert primes \(p\ne7\) with \(\operatorname{ord}_p(3)\mid42\) or \(\operatorname{ord}_p(5)\mid42\), using an order only when its base is a unit. Prime divisibility is necessary for an odd valuation.

The complete factorizations are
\[
3^{42}-1=2^3\,7^2\,13\,43\,547\,1093\,2269\,368089,\qquad
5^{42}-1=2^3\,3^2\,7^2\,29\,31\,43\,127\,379\,449\,19531\,7603\,519499.
\]
Products and primality can be verified by multiplication and trial division through the integer square roots. Here \(3\) cannot divide because \(d\) is odd and \(n\equiv1\bmod3\). The X105 127 digit excludes 127, and the X105 19 digit also excludes 19, throughout this branch. Both exclusions can be checked by looping over \(c=5,11,\ldots,125\) with its unique \(d_0\); the orders at 19 and 127 make 126 and 42 common row and column periods.

For each remaining prime let \(A=\operatorname{lcm}(42,\operatorname{ord}_p(3))\), \(B=\operatorname{lcm}(42,\operatorname{ord}_p(5))\). Here \(7\nmid B/42\). The counts \(k\) below bound the number of occurrences of any one sum residue in the \(T=(A/6)(B/42)\) eligible cells modulo \((A,B)\) before imposing exact \(v_7=2\).

| \(p\) | \(A\) | \(B\) | \(k\) | \(T\) |
| ---: | ---: | ---: | ---: | ---: |
| 31 | 210 | 42 | 7 | 35 |
| 43 | 42 | 42 | 1 | 7 |
| 379 | 378 | 42 | 2 | 63 |
| 19531 | 6510 | 42 | 2 | 1085 |
| 7603 | 7602 | 42 | 3 | 1267 |
| 519499 | 519498 | 42 | 4 | 86583 |
| 547 | 42 | 546 | 2 | 91 |

For fixed actual row, each eligible column class mod \(B\) has exactly six exact-even-7 lifts in a complete column period \(\operatorname{lcm}(B,294)=7B\), even if the exact-7 filter changes with the row. Thus filtering multiplies numerator and denominator by six over each complete block. Tile by a common row period of the \(A\)'s and a common column period of the \(7B\)'s. The same-target union bound is \(\sum k/T\), yielding the displayed fraction regardless of all seven target digits.

The table was computed by a row-first histogram using modular powers and checked independently by a column-first C++ enumeration. To reproduce the second check, obtain each order by repeated multiplication to the first return to 1. Iterate \(d=5,11,\ldots<B\); solve \(3^c+5^d=43\bmod49\) by trying \(c=5,11,\ldots,41\) and requiring exactly one hit. Increment bin \((3^{c+42j}+5^d)\bmod p\) for \(0\le j<A/42\). Check the table against the largest bin. A direct square-modulus calculation over \(u,v\bmod43\) independently confirms the single bad lift in each row of the new 43 phase.

## Physical height

Fix \(0<\eta<1\). Truncate to \(c\le \lfloor\log_3(\eta n/2)\rfloor,\ d\le\lfloor\log_5(\eta n/2)\rfloor\), where \(R\ge(1-\eta)n>0\). Both dimensions grow on the same targets. The complete fixed-period blocks leave only \(O(\log n)\) cells along the truncated edges, uniformly in the target digits, while the exact-even-7 branch has order \((\log n)^2\) cells. Hence a lower limiting proportion at least \(1-1224941239/3055946985\) of that branch escapes all the listed primes other than the forced even valuation at 7, as well as 19. The height argument also makes the moving 43 certificates actual on the refined progression. Parity excludes zero globally because \(n\) is odd and every allowed shift is even. The escaping cells may have other odd inert valuations. The result does not settle the norm question or bound palettes whose primes have both orders outside the divisors of 42.
