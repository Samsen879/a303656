# Reduce the rank-7 positive Pell split to one continued-fraction midpoint

Given the confirmed even-period branch, only the middle state (N,N) would make the fundamental positive unit give a trivial split; any other middle state gives a proper saturated factor. Literal midpoint not computed, so C/T remain UNKNOWN. Root exact positive and negative controls replayed.

**The literal two-square status of \(C\) and the genus-16 class \(T\) remain UNKNOWN.** The global exclusion of \(x^2-CNy^2=-1\) yields a positive-unit factor test that uses only the **middle continued-fraction state** of \(\sqrt{CN}\). It never needs to construct the fundamental unit’s coordinates.

For the literal input, the test has exactly two outcomes. If the middle state is \((N,N)\), it gives the uniform branch \(Ca^2-Nb^2=1\). **Every other middle state gives a proper saturated factor of \(C\).** I verified the literal candidate and the extraction on controls. The literal midpoint itself remains uncomputed.

### Midpoint certificate

Put \(D=CN\) and write the complete quotients as \(\alpha_j=(P_j+\sqrt D)/Q_j\). The period has even length \(2m\) by the earlier global negative-Pell obstruction. Its midpoint is detected by the first equality \(P_j=P_{j+1}\) for \(j\ge1\).

Indeed, on reduced quotients the involution \(R(\alpha)=-1/\bar\alpha\) reverses the continued-fraction step. It sends the first reduced quotient to the last, so \(R(\alpha_j)=\alpha_{2m+1-j}\). The equality \(P_j=P_{j+1}\) is exactly \(\alpha_{j+1}=R(\alpha_j)\). Its first occurrence is \(j=m\).

Let \(Q=Q_m\), and let \(u/v\) be the convergent immediately before the middle quotient. The convergent-error identity and reversal give
\[
u^2-Dv^2=(-1)^m Q,\qquad
\varepsilon=\frac{(u+v\sqrt D)^2}{Q},
\]
where \(\varepsilon\) is the fundamental positive unit. In detail, the error \(u-v\sqrt D\) is \((-1)^m/(\alpha_1\cdots\alpha_m)\). Taking norms gives the first identity because \(N(\alpha_j)=-Q_{j-1}/Q_j\). Pairing each quotient with its reverse gives the second.

Here \(D\equiv5\bmod8\), so the ordinate of \(\varepsilon\) is divisible by \(4\). If \(Q\) were even, coprimality would make \(u,v\) both odd, and \(u^2-Dv^2\equiv4\bmod8\) would make \(2uv/Q\) nonintegral. Thus \(Q\) is odd. The midpoint condition gives \(Q\mid2P_m\), hence \(Q\mid P_m\), \(Q\mid D\), and \(Q<\sqrt D\). Coprimality of \(u,v\), the norm identity, and integrality of \(2uv/Q\) give \(Q\mid u\). The two consecutive half-traces of \(\varepsilon\) are therefore \(Q(u/Q)^2\) and \((D/Q)v^2\), in some order. This proves \(\gcd(Q,D/Q)=1\), including when \(C\) has square content.

For the literal \(C,N\), \(1<Q<\sqrt D<C\) and \(N\) is prime. Thus \(Q\ne N\) gives the proper saturated divisor \(\gcd(Q,C)\). If \(Q=N\), the literal inequality \(N<\sqrt D<2N\) forces \(P_m=N\). The outgoing state is exactly \((N,2370^2)\). The prior reciprocity test also forces \(m\) odd in this case. The missing computation is a certificate identifying the midpoint or deciding whether \((N,N)\) belongs to the principal reduced cycle. The state recurrence uses a constant number of \(O(\log D)\)-bit integers, with no bound on the number of steps claimed here.

The controls recover \(145=29\cdot5\) directly from \(Q=29\), identify the genuine uniform branch \(33\cdot15^2-29\cdot16^2=1\), and recover \(41=4^2+5^2\) from the even uniform branch. The last recovery uses only the convergent numerator modulo \(NC\), followed by a Gaussian gcd.

Run `python3 -I -B check.py` in this directory.
