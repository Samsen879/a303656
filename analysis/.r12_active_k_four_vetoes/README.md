# Exclude the all-active literal K from the full H91 pattern

### Four required offsets fail at the literal all-active Pell index

The distinct all-active index $K=176461474920910931941810569527860928370828363064621083539311483076163467530$ used in #402 and #406 has even valuations at the selected offset-8 and offset-9 primes. I screened the other missing offsets and found the following exact obstructions. Every listed $p$ is prime and 3 modulo 4. If the offset is $s$, the displayed $c$ gives $t_K+s\equiv cp\bmod p^2$ with $0<c<p$. Thus offsets 4, 10, 20 and 25 are each impossible at this actual integer.

| Offset | Prime $p$ | $c$ | Pell coefficients $(y,w)\bmod p^2$ |
| ---: | ---: | ---: | --- |
| 20 | 14,411 | 8,124 | (66,439,635, 169,306,465) |
| 10 | 29,983 | 10,062 | (648,611,376, 708,823,861) |
| 25 | 146,767 | 132,483 | (9,062,375,010, 12,892,401,900) |
| 4 | 2,838,247 | 2,241,738 | (7,331,771,841,465, 1,294,399,567,811) |
| 4 | 4,734,259 | 277,582 | (4,388,036,900,260, 20,659,499,913,778) |

The screen used odd primes 3 modulo 4 through 26 million, starting at 7. I replayed all five witnesses by unreduced two-by-two matrix powering at the literal $R+MK$, with $z=2yw$ and $t=500z^4+180z^2$. The same replay gave $2t_K+73\equiv4259\cdot4017\bmod4259^2$. The full H91 pattern cannot occur at $K$. The individual offset-8 and offset-9 norm questions and the study of their joint distances remain open. $K$ differs from the shorter index excluded in the 18:26 UTC checkpoint. [Literal all-active index](https://github.com/Samsen879/a303656/pull/402) [Distance square-class panel](https://github.com/Samsen879/a303656/pull/406)


Run `python3 -B replay.py`. The standard library replay uses separate quadratic-pair and two-by-two matrix exponentiation at the original unreduced exponent. It certifies the five supplied witnesses, not screening completeness.
