# CORE-X67 — Gaussian halving with a finite carry set

Put $A=3^c+5^d$ and $B=3^e+5^f$, with nonnegative exponents. An even nonnegative integer $R$ is a Gaussian norm exactly when $R/2$ is. Multiplication by $1+i$ doubles the norm. For the converse, if $a^2+b^2$ is even then $a,b$ have the same parity, so $(a+bi)/(1+i)$ is integral. This includes zero.

For an even target $n$, choose a child target $m=n/2-k$ with integer carry $k$. An exact lift that doubles the child norm requires
$$m-B=(n-A)/2,\qquad A=2B+2k.$$
This equality makes $A\le n$ equivalent to $B\le m$, so the legal boundaries and zero residual agree.

## An entire carry-free obstruction class

For positive even $e$ and even $f\ge0$, there are no nonnegative $c,d$ satisfying $A=2B$. Here $2B\equiv4\pmod8$, which forces $c$ odd and $d$ even by the four parity cases. Then $c\ge1$ and $A\equiv1\pmod3$, whereas $2B\equiv2\pmod3$. The restriction $e>0$ matters to this calculation. For example, at $e=f=0$ one has $A=3+1=2B$.

## Any fixed finite set of carries

For every finite $K\subset\mathbb Z$, only $O_K(H\log H)$ of the $(H+1)^2$ child exponent pairs $0\le e,f\le H$ admit an exact lift with $k\in K$, even with arbitrary nonnegative parent exponents. For nonempty $K$ and sufficiently large $H$, $5^d\le A\le4\cdot5^H+2\max_{k\in K}|k|<5^{H+1}$, so $d\le H$.

Let $L$ be the least positive integer with $2\cdot3^{L-1}>H$. The order of 5 modulo $3^L$ is $2\cdot3^{L-1}$. Indeed, $5\equiv-1\pmod3$ and $v_3(25-1)=1$. For $z\equiv1\pmod3$, factoring $z^3-1$ gives $v_3(z^3-1)=v_3(z-1)+1$. The order of 25 is therefore $3^{L-1}$, and the order of 5 is even. Thus $5^d$ is injective modulo $3^L$ on $0\le d\le H$.

Fix $f$ and $k$. There are at most $L$ choices with $e<L$. For $e\ge L$ and each fixed $c<L$, reduction modulo $3^L$ determines at most one $d$, and the exact equation then determines at most one $e$. This contributes at most $L$ more. For $e,c\ge L$, the congruence $5^d\equiv2\cdot5^f+2k\pmod{3^L}$ determines at most one $d$. At that $d$, the equation $3^c-2\cdot3^e=2\cdot5^f+2k-5^d$ has at most one solution $(c,e)$. Its left side is nonzero and has valuation $\min(c,e)$. After division by this power of 3, its value is $-1$ for equal exponents, $3^j-2$ for $c>e$, or $1-2\cdot3^j$ for $e>c$, with $j\ge1$ the exponent gap. These values uniquely determine the case and gap. Summing gives the bound $|K|(H+1)(2L+1)$.

Finite carry sets therefore cannot give closure on the child shift family. The counting bound on shifts does not rule out a target-dependent choice of a representable child shift from the exceptional set.

## A Pell construction on the obstructed class

Fix positive even $e$ and even $f\ge0$. Start at $(x,t)=(5^{f/2},0)$ and iterate $(x,t)\mapsto(3x+4t,2x+3t)$. The recurrence preserves $x^2-2t^2=5^f$, and $t$ increases strictly. Each $m=B+t^2$ has the specified child shift $B$. Its parent satisfies
$$2m=(3^{e/2})^2+x^2+3^e+5^f.$$
This uses the same shift and a parent norm equal to $B+2t^2$. It includes the zero child residual at the initial step, and both shifts are legal throughout. These Pell families give infinitely many represented parents for each obstructed exponent pair. The general conjecture remains open here.
