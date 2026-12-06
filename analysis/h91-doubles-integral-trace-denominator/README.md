**None of the compatible \(631/227/431\) index classes can give integral \(Z\) or integral \(t\).** In fact, every nonidentity rational double on \(E:y^2=x(x-5)(x-10)\) has nonintegral \(Z\) and \(t\), where
\[
Z=\frac{2y}{5(x^2-20x+50)},\qquad t=500Z^4+180Z^2.
\]
The proof is elementary and uses no bound on the point’s height. The compatible classes are all even, so they fall in this domain.

### Denominator obstruction

Let \(Q=[2]R\ne O\). The three numbers \(x(Q),x(Q)-5,x(Q)-10\) are rational squares. To see this directly, let \(L(X)\) be the tangent line at \(R=(u,v)\). Then
\[
X(X-5)(X-10)-L(X)^2=(X-u)^2(X-x(Q)).
\]
Evaluating at \(a=0,5,10\) gives \(x(Q)-a=(L(a)/(a-u))^2\).

Write \(x=m/d^2\), \(y=k/d^3\) with \(m,k,d\) integers, \(d>0\), and \(\gcd(m,d)=1\). This denominator shape follows from the monic cubic: at a prime where \(x\) has negative valuation, \(2v(y)=3v(x)\). There are no other primes in the denominator of \(y\).

If \(x\) were integral at 2, the three square conditions would require \(x,x-5,x-10\) all to lie in \(\{0,1,4\}\bmod8\), which is impossible. Thus \(d\) is even and \(m\) odd. Also \(5\nmid m\). Otherwise \(v_5(x)\) would be positive and even, and \(v_5(x-5)=1\) would contradict the second square condition.

Define
\[
C=m^2-20md^2+50d^4.
\]
Then
\[
 Z=\frac{2kd}{5C},\qquad
 k^2=m(m-5d^2)(m-10d^2),\qquad C\equiv1\pmod8.
\]
We have \(\gcd(C,d)=1\) and \(\gcd(C,10)=1\). If a prime \(\ell\mid C\) also divides \(k\), then \(m/d^2\bmod\ell\) is \(0,5\), or \(10\). Evaluating \(X^2-20X+50\) there gives \(50,-25,-50\), so \(\ell\) would have to divide 10. Hence \(\gcd(C,2kd)=1\). In particular **every prime of \(C\) survives in the reduced denominator of \(Z\)**. The denominator is \(|C|\) if \(5\mid d\) and \(5|C|\) otherwise.

It remains to exclude \(|C|=1\). The congruence modulo 8 leaves \(C=1\), which gives
\[
(m-10d^2)^2-50d^4=1.
\]
Put \(U=|m-10d^2|\) and \(d=2b\). The adjacent, coprime integers \((U-1)/2,(U+1)/2\) have product \(200b^4\). Denote the odd member by \(J\) and the even member by \(K\).

- If \(5\mid J\), then \(K=8w^4\) with \(5\nmid w\), so \(K\equiv3\bmod5\). An integer adjacent to \(J\equiv0\bmod5\) cannot have that residue.
- Otherwise \(J=a^4\) and \(K=200w^4\). Modulo 16, adjacency forces \(J-K=1\). Thus \(a^4-2(10w^2)^2=1\). But the coprime halves \((a^2-1)/2,(a^2+1)/2\) then have product \(2(5w^2)^2\). The first half is even, so it is twice a square. This gives \(a^2-4v^2=1\) with \(v>0\), impossible by factoring the difference of squares.

Therefore \(|C|>1\). Any prime \(\ell\mid C\) is outside \(\{2,5\}\) and satisfies
\[
v_\ell(t)=4v_\ell(Z)=-4v_\ell(C)<0.
\]
The same negative valuation holds for \(2t+e\) for every integer \(e\). Thus the rational gate certificates on this branch cannot produce an integer H91 target.

### Native controls

There is also a shorter obstruction on the selected classes. At the even \(631\) hits, \(x\equiv455\bmod631\), and \(455^2-20\cdot455+50\equiv472\) is a nonsquare. Since \(d\) is a unit there, \(C/d^4\equiv472\) excludes \(C=1\) directly. The \(227\) hit gives the same obstruction with \(x=102\) and residue 15. At \(431\) the corresponding residue 278 is a square, so that single-prime test alone leaves the case open.

At the genuine rational point \([8]P\), the reduced denominator of \(Z\) has **354 bits**. Both trace equations hold, \(Z\equiv0\bmod49\), and \(2t+73\equiv414\cdot631\bmod631^2\). The joint seed \(n=10752\) still gives second digits \(548,76,427\) at \(631,227,431\), respectively. Its three exact valuations coexist with the global denominator obstruction. The conclusion is for the nonidentity rational doubles, including the full selected orbit, and does not classify other rational points on the trace curve or integer targets from other constructions.



## Replay

Run `python double_trace.py`. The rational gate successes are still valid as rational certificates, but cannot give any integer target on this double branch.
