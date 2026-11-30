# A prime-blind one-sided two-square certificate from an unsaturated gcd

This strengthens #909 without assuming a prime is supplied. The certificate is conditional on computing one exact unsaturated gcd. Its applicability to literal rank 7 is open, and an output of 1 is not a positive norm certificate. The replay checks a matched false negative and exhausts 400 guarded small integers. Run `python3 -I -S -B verify.py`.

**One unsaturated gcd gives a prime-blind certificate of odd inert valuation.** The correction removes every split prime and every even-valuation inert prime. A nontrivial remainder certifies failure of the two-square test, even if the remainder is \(1\bmod4\). The criterion can miss odd inert primes, and the required gcd was not evaluated for the literal rank-seven \(C\). Its status remains **UNKNOWN**.

### The criterion

Let \(n\equiv1\bmod4\) with \(3\nmid n\), and define
\[
k=\frac{3n-3}{4},\qquad
G=\gcd\!\left(n,\binom{2k}{k}\right),\qquad
R=\frac{n}{\gcd(n,G^2)}.
\]
Then
\[
\boxed{
R=\prod_{\substack{p^a\parallel n,\ p\equiv3\pmod4\\
                   a\text{ odd},\ v_p(F(3n/p^a))=0}}p,
\qquad F(u)=\frac{\lfloor u/2\rfloor!}{\lfloor u/4\rfloor!^2}.
}
\]
In particular, \(R>1\) is a rigorous negative certificate. Computing it from the exact unsaturated gcd \(G\) requires no factorization.

To prove this, write \(n=p^a q\). The factorial valuation formula separates the first \(a\) terms from the tail:
\[
v_p(F(3n))=v_p(F(3q))+
\begin{cases}
a,&p\equiv1\bmod4,\\
\lfloor a/2\rfloor,&p\equiv3\bmod4.
\end{cases}
\]
Indeed, for \(j\le a\), the \(j\)-th floor difference is one exactly when \(3n/p^j\equiv3\bmod4\). For \(j>a\) it is the corresponding term for \(3q\). Also \(F(3n)=(2k+1)\binom{2k}{k}\), and \(2k+1=(3n-1)/2\) is coprime to \(n\). Thus \(v_p(R)=\max(0,a-2v_p(F(3n)))\), which gives the formula.

The tail is nonnegative. It can erase an odd inert prime from \(R\), but cannot create a spurious survivor. In particular, an odd-valuation inert prime is guaranteed to survive if \(p>3q/2\), since then \(v_p(F(3q))=0\).

### Exact controls and a structural failure family

Here \(G_0=\gcd(n,\binom{(n-1)/2}{(n-1)/4})\) is the earlier unscaled observable.

| \(n\) | \(G_0\) | \(G\) | \(R\) | Exact status |
|---:|---:|---:|---:|---|
| \(49\) | \(7\) | \(7\) | \(1\) | \(7^2+0^2\) |
| \(161\) | \(161\) | \(1\) | \(161\) | Odd inert valuations at \(7,23\) |
| \(11857\) | \(11857\) | \(71\) | \(167\) | Odd inert valuation at \(167\) survives |
| \(3953\) | \(3953\) | \(3953\) | \(1\) | Odd inert valuations at \(59,67\) |
| \(5945\) | \(5945\) | \(5945\) | \(1\) | \(4^2+77^2\) |

The missed negative is systematic. For general odd inputs the summand detects floor(u/p^j) congruent to either 2 or 3 modulo 4; at j ≤ a the exact quotient is odd, hence only 3 can occur there. For inert primes \(7\le p<q<4p/3\), the first floor term in each of \(v_p(F(3q))\) and \(v_q(F(3p))\) is one. Thus \(n=pq\) has \(G=n\) and \(R=1\). The pair \(3953=59\cdot67\) and \(5945=5\cdot29\cdot41\) shows that even among squarefree integers \(1\bmod8\), the pattern \(G_0=G=n\) occurs on both sides of the norm test.

The literal \(C\) meets the hypotheses. The outstanding input is its exact unsaturated \(G\), or a certified residue of the binomial modulo \(C\). No astronomical binomial or divisor search was performed.

