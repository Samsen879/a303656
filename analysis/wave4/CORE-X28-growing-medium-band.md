# CORE-X28 — A growing band of inert primes on one physical rectangle

The low-prime hypothesis is on the target. The medium-prime conclusion applies to almost all targets in the resulting progression, with an explicit exceptional count. The exponent rectangle has side proportional to log n. No exponent period for the medium primes is required.

## Theorem

Let \(k\ge16\), \(Y=2^k\), \(Z=Y^{17/16}\), and \(X=5^{4Y}\). Write \(Q=8\prod_{p\le Y,\;p\equiv3\bmod4}p\), with the product over primes. Let \(\mathcal T\) be the integers in \([X,2X)\) satisfying \(n\equiv3\bmod8\) and \(p\mid n\) for every inert prime \(p\le Y\). Put \(T=|\mathcal T|\).

Except for at most a fraction
\[
4\left(\frac{\log9}{\log Y}+\frac1Y\right)+\frac{16Z^4}{T}
\]
of \(\mathcal T\), each actual target \(n\) has at least \(Y^2/2\) pairs in the same rectangle
\[
(c,d)=(2i,2j),\qquad 1\le i\le Y,\quad 0\le j<Y,
\]
whose residual is positive, is \(1\bmod8\), and has valuation zero at **every** inert prime up to \(Z\). These pairs form at least \(1/100\) of the full legal exponent menu at \(n\). The displayed exceptional fraction tends to zero.

## Proof

The largest shift in the rectangle is \(3^{2Y}+5^{2Y-2}<X\). Both powers are \(1\bmod8\). At \(p=3\) the first power vanishes and the second is a unit. At any other inert \(p\le Y\), both powers are nonzero squares and their sum is nonzero: a vanishing sum would make \(-1\) a square. This removes the entire low range for every pair of every target in \(\mathcal T\).

For a medium inert prime \(Y<p\le Z\), let \(b_p(r)\) be the fraction of the rectangle with \(9^i+25^j\equiv r\bmod p\). Its mean over \(r\bmod p\) is \(1/p\). Fixing \(j\), at most one class of \(i\bmod m_p\) can contribute, where \(m_p=\operatorname{ord}_p(9)\). Hence
\[
0\le b_p(r)\le 1/m_p+1/Y\le \beta:=\log 9/\log Y+1/Y.
\]
The last inequality follows from \(p\mid9^{m_p}-1\). This bound is for the truncated rectangle itself.

Let \(S(n)=\sum_p b_p(n\bmod p)\) and \(\mu=\sum_p 1/p\), summing over medium inert primes. For \(j\ge1\), the primes in \((2^j,2^{j+1}]\) divide \(\binom{2^{j+1}}{2^j}\), so the sum of their logarithms is at most \(2^{j+1}\log2\). Their reciprocal sum is at most \(2/j\). Therefore
\[
\mu \le 2\sum_{j=k}^{\lfloor17k/16\rfloor}1/j
\le 2/k+2\log(17/16)<1/4 .
\]
The same binomial estimate, summed below \(Y\), gives \(Q\le8\cdot4^Y\). By CRT, \(\mathcal T\) is a consecutive run of one progression modulo \(Q\), so \(T\ge X/Q-1\).

Set \(f_p=b_p-1/p\). The variable \(n\) over this run is uniform modulo any \(m=p\) or \(pq\) up to a discrepancy of \(1/T\) in the probability of each residue, since \(Q\) is coprime to \(m\). For \(p\ne q\), the uniform mean of \(f_p f_q\) modulo \(pq\) is zero by CRT. The uniform mean of \(f_p^2\) modulo \(p\) is at most \(\beta/p\) since \(b_p^2\le\beta b_p\). The functions being averaged have absolute value at most one, so in the expansion of \((S-\mu)^2\) each of the at most \(Z^2\) ordered terms has discrepancy at most \(Z^2/T\). Consequently
\[
\frac1T\sum_{n\in\mathcal T}(S(n)-\mu)^2 \le \beta\mu+Z^4/T .
\]
A target with \(S(n)\ge1/2\) has squared deviation greater than \(1/16\), giving the claimed exceptional bound. For each remaining target, the union of all medium-prime incidences occupies at most \(S(n)Y^2\) pairs. Every survivor escapes all low and medium inert witnesses on the same positive integer residual. Finally \(2X<3^{10Y}\) and \(2X<5^{5Y}\), so the full legal menu contains at most \(50Y^2\) pairs.

## Scope

The low range uses prescribed target divisibility. The medium estimate counts actual lifts in \([X,2X)\) and makes no order-profile assumption. It uses only one-prime and two-prime target marginals, even when the product of all medium primes is large. It gives no pointwise conclusion for exceptional targets and no control over odd valuations above \(Z\). An extension to arbitrary fixed targets would need a pointwise upper bound on the medium incidence union or a different way of controlling the survivors. A sum of reciprocal orders alone does not give the second-moment bound above.

## Prime-order digit capacity

There is no Hall deficit among the inert \(p>3\) for which \(\operatorname{ord}_p(25)\) is prime. If that order is \(\ell\), then \(\ell\) is odd since \(25\) is a square and \((p-1)/2\) is odd. Every such \(p\) divides \(\Phi_\ell(25)=(25^\ell-1)/24\) and is at least \(2\ell+1\). For \(\ell\ge13\), the product of \(\ell\) such primes would exceed \(25^\ell>\Phi_\ell(25)\), so digit \((\ell,1)\) has load at most \(\ell-1\). For \(\ell=3,5,7,11\), the respective inert prime lists are \((7,31),(11,71),(19531),(23,67,12207031)\).

For a fixed \(c\), each such \(p\) forbids at most one class of \(j\) in \(d=2j\) modulo \(\ell\). Different prime orders constrain separate residues of \(j\). Thus on a complete period for any finite subfamily of these primes the surviving fraction is at least \(\prod_\ell (1-r_\ell/\ell)\), with \(r_\ell\) the number of primes of order \(\ell\) in the subfamily. The capacity two at \(\ell=3\) can be attained at a common physical target. For \(n=1739,c=2\), the residuals at \(j=0,1\) have exact valuation one at \(7,31\), respectively, and the two primes forbid different \(j\)-classes modulo 3 at the divisibility level. This digit result gives no uniform lower bound on the product as the subfamily grows. Composite orders can couple different digits.

The following exact replay checks the small orders and the common-target saturation example.

~~~python
def prime_divisors(value):
    divisors = []
    d = 2
    while d*d <= value:
        if value % d == 0:
            divisors.append(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        divisors.append(value)
    return divisors

expected = {3: [7, 31], 5: [11, 71], 7: [19531], 11: [23, 67, 12207031]}
for ell, primes in expected.items():
    actual = [p for p in prime_divisors((25**ell - 1)//24)
              if p > 3 and p % 4 == 3 and 25 % p != 1]
    assert actual == primes

for j, p in enumerate((7, 31)):
    residual = 1739 - 9 - 25**j
    assert residual > 0 and residual % p == 0 and residual % (p*p) != 0
    assert [t for t in range(3) if (1739 - 9 - 25**t) % p == 0] == [j]
~~~
