# Recover consecutive integer norms from an exact Gaussian distance

**Even valuations at inert primes constrain the distance between any two integer norm witnesses.** In the frozen Pell family, for every $k\equiv205\pmod{79^2}$, any Gaussian witnesses for $t(k)+8$ and $t(k)+9$ must have squared distance at least $509549$. The entire distance class $5u^2$ is excluded, with no bound on $u$. These restrictions apply in particular to both seven-gate progressions through $205$.

### Exact integer descent

Let $A=t+8$, $B=A+1=t+9$. If $w$ and $w+v$ are Gaussian integers of norms $A$ and $B$, put $Q=N(v)$ and $J=\operatorname{Im}(\bar v w)$. Then $v$ is primitive, since any common divisor of its coordinates divides $B-A=1$, and $Q$ is odd. The norm difference gives $\operatorname{Re}(\bar v w)=(1-Q)/2$, so
$
4J^2=4QA-(Q-1)^2=4QB-(Q+1)^2. \tag{1}
$

Conversely, **any** positive odd $Q$ and integer $J$ satisfying (1) give both witnesses by a Gaussian gcd. Put $b=(1-Q)/2$ and take $g=\gcd_{\mathbb Z[i]}(Q,b+iJ)$. For $p\mid Q$, the real part $b$ is a unit modulo $p$, so $p$ cannot be inert. For split $p$, at most one prime over $p$ divides $b+iJ$, since their simultaneous divisibility would imply $p\mid b$. Because $N(b+iJ)=QA$, the chosen prime occurs in $g$ to exactly the exponent of $p$ in $Q$. Thus $N(g)=Q$, and
$
w=(b+iJ)/g,\qquad w+\bar g
$
have norms $A$ and $B$. A proposed distance therefore needs an **exact integer square** in (1), after which no factorization is needed to recover the coordinates.

For $p\equiv3\bmod4$, use $\epsilon=1$ if $p$ divides $C=A$, and $\epsilon=-1$ if it divides $C=B$. If $v_p(C)=2e>0$, (1) forces
$
Q\equiv\epsilon\pmod{p^e},\qquad J\equiv0\pmod{p^e},\qquad
4Q\,\frac{C}{p^{2e}}-\left(\frac{Q-\epsilon}{p^e}\right)^2
\ \text{to be a square modulo }p.
\tag{2}
$
Indeed a sum of two squares has valuation twice the smaller coordinate valuation at an inert prime. If $Q=d u^2$ with $d$ squarefree, the first congruence also forces $(d/p)=+1$ on the $A$ side and $(d/p)=-1$ on the $B$ side. This is the added information from an even valuation that passes the parity gate.

### Frozen controls

For $k\equiv205\pmod{79^2}$, $B\equiv40\cdot79^2\pmod{79^3}$. Thus $Q\equiv-1\pmod{79}$, and $Q=5u^2$ is impossible because $-5$ is a nonsquare modulo 79. The normalized test in (2) further requires
$
-160-\left(\frac{Q+1}{79}\right)^2
$
to be a square modulo 79. For example, $Q=9005=13^2+94^2$ is primitive and passes the sign congruence, but the normalized residue is $37$, a nonsquare.

The frozen divisibilities give $64\mid t$ and $81\mid t$. The first forces $Q\equiv5\bmod8$: the coordinates for $A$ are both $2\bmod4$, while for $B$ the even coordinate is $0\bmod4$. The second gives $Q\equiv-1\bmod3$ and
$
4Q-\left(\frac{Q+1}{3}\right)^2\ \text{square modulo }9.
$
Also $5\mid t$. Modulo 5 the two witnesses have square pairs $(4,4)$ and $(4,0)$ up to exchange, yielding $Q\equiv0,4\bmod5$. Testing the resulting $Q=1421+1896j$ against these conditions, primitivity, and (1) at the five fixed guards $7,11,19,23,31$, gives $509549=310^2+643^2$ as the first surviving distance candidate. It is a lower bound for any witness pair, and the exact square condition at that candidate remains unproved.

At the earlier literal all-active index `K` below, six inert primes have exact valuation two, four on the $B$ side and two on the $A$ side. Their signed conditions give
$
Q\equiv93330901470347664213012123413
\pmod{680947299714955222812613661304}.
$
The first three positive representatives fail modulo 5. Any witness pair at that index therefore has $Q\ge2136172800615213332650853107325$.

I reran the nine-identity and 47-negative baseline, including $v_{4259}(2t(k)+73)=1$ on the frozen family. Neither offset at $k=205$ is decided by the distance bounds.


Run `python3 -B replay.py`. The positive controls are the identity point and Z=24 outside the integral Pell conic. A finite distance lower bound is not nonexistence of either integer norm.
