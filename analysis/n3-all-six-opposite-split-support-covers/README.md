**All five remaining balanced opposite-assignment pairs are excluded at every exponent.** Two certificates close at periods **120** and **360**, and one common period, **7560**, suffices for all six pairs. No numerical height bound was increased. **Literal \(C\) remains UNKNOWN.**

### Coverage and period limit

Write \(P=114399845016951322909879911366867541743002035181\). For a pair \(p,q\), choose the sign of \(U\) so that the opposite assignment is
\[
X=W-U=d p^a,\qquad Y=W+U=e q^b,\qquad de=r,\quad
p\mid d,\quad q\nmid d.
\]
The residual allocation is coprime, and the exact remaining requirement is
\[
F(a,b)=4n p^a q^b-(d p^a-e q^b)^2=4V^2.
\]
The sieve first imposes \(k\equiv1\bmod8\), \((k/7)=-1\), and \(X\equiv Y\bmod112\). For each subsequent modulus \(m\), it verifies \(p^M\equiv q^M\equiv1\bmod m\) and tests \(F(a,b)\) against the exact residue set \(\{4v^2\bmod m\}\). Each larger period lifts only the classes that survived the previous one.

| Opposite pair | Verified closing period |
|---|---:|
| \(37,41\) | 7560 |
| \(37,67362697\) | 360 |
| \(37,P\) | 5040 |
| \(41,P\) | 5040 |
| \(67362697,P\) | 120 |
| \(41,67362697\), earlier cover shortened | 2520 |

For the **common period 7560**, the pair \(37,P\) leaves two classes after the prime-power moduli up to 3000. One extra modulus, **15121**, rejects both. The pair \(41,P\) closes at 7560 using the original pool.

There is also a precise limit at period **5040**. For \(p=37,q=41,d=2492419789\), the exponent class \((a,b)\equiv(4796,2387)\pmod{5040}\) passes the initial tests, and \(F\) is of the form \(4v^2\) modulo the **maximal** common modulus
\[
G=\gcd(37^{5040}-1,41^{5040}-1).
\]
Every modulus compatible with that period divides \(G\), so no additional square-residue test of this kind can reject this class at period 5040. It is a persistent residue class for that period, not a local or global bridge point.

Together with the earlier same-side and single-prime certificates, this closes all multipliers supported on at most two of the split primes dividing \(r\). Larger supports and primes outside this set remain open.



Run `python3 verify.py`. The seed grids contain 96 classes per pair except (41,67362697), which has 192. The split primes are exactly 37, 41, 67362697 and P. Read with the one-prime certificate #2149, the same-side certificate #2151, and the earlier single-pair periodic proof #2152. The certificate checks local necessary conditions on the literal signed norm bridge from #2146, not on a surrogate C.
