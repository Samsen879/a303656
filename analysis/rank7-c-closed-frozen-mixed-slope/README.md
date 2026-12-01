**The frozen mixed-slope overlap progression is impossible.** Both auxiliary blocks are now completely factored with exact primality certificates. Every prime that can support the shared squareclass has character \(+1\), while the progression requires character \(-1\). This closes the progression at every integer parameter. **The original \(C\) and the genus-16 target remain UNKNOWN.**

### Exact obstruction

The factorization of the 402-bit block is
\[
A=11265730327297\cdot
789047512545419728677258157382819887025326489255923830743616767298379153653146148929343931421277683120548551.
\]
Its two primes have \(\bigl((39929C/p),(-6/p)\bigr)\) equal to \((-1,+1)\) and \((+1,-1)\), respectively. Thus the proposed simultaneous-negative prime does not exist in \(A\).

The 1135-bit block factors as \(B=3539\cdot435350268697\cdot R\), with \(R\) a certified 1085-bit prime. Every solution on the frozen progression would have a positive squarefree class \(s\mid 3\cdot5\cdot79\,AB\). Its fixed coefficient residues require \((s/61)=-1\) and \((s/N)=+1\), where \(N\) is the frozen 396-bit modulus. The full prime support gives the following exact words.

| Prime | \((p/61)\) | \((p/N)\) |
|---|---:|---:|
| \(3,5\) | \(+1\) | \(+1\) |
| \(79\) and both primes of \(A\) | \(-1\) | \(-1\) |
| All three primes of \(B\) | \(+1\) | \(+1\) |

By multiplicativity, \((s/61)(s/N)=+1\) for every supported \(s\), contradicting the required word. The certified support is coprime to \(C\).

I used bounded PARI factorization to discover the factors. The replay below proves primality independently using integer arithmetic. For the \(N-1\) certificates, the order witnesses force every prime divisor to be \(1\bmod F\). If \(F^2\le n<F^3\), a composite \(n\) must be \((1+aF)(1+bF)\). The two base-\(F\) digits of \((n-1)/F\) then give \(a+b\) and \(ab\), whose discriminant would be a square. For the elliptic certificates, the verified point of prime order \(\ell\) would violate Hasse’s bound modulo any prime divisor at most \(\sqrt n\). [PARI factorization and primality certificate documentation](https://pari.math.u-bordeaux.fr/dochtml/html/Arithmetic_functions.html#primecert)


Run `python3 -I -B bind_support.py` from this directory. The independent root replay derives A, B, d/w, N from the two frozen continued-fraction anchors, verifies the supplied exact factor certificates, and binds every fixture to the derived progression. All eight available prime characters multiply to +1; the target character is -1. This proves impossibility for **this one exact integer progression**, not for literal C or every rational overlap.
