# CORE-X86 Balanced Pell witnesses and short rotated corrections

The X82 baseline is the one supplied in the request. The public integration snapshot inspected was b8d8c8c2fcbd70804e44a1f5ca260da33ae9abad. No X82 source file was located there.

## Variable-power balanced witnesses

For every positive odd $d$, set $s=(7+5^d)/2$, so $6\mid s$. Then $s^2-(2+5^d)=(s-1)^2+4$. A second target satisfies

$$
(q,a,b)=(233s+216,\ 105s+95,\ 208s+194),\qquad q^2-a^2-b^2=2+5^d.
$$

Thus $1+q^2=a^2+b^2+3+5^d$, with $2q/5\le a\le 3q/5$ and $4q/5\le b\le 9q/10$. The first target is $q=1614$, with $(a,b)=(725,1442)$. All first iterates lie in $216\bmod 1398$ and their count up to $X$ is $O(\log X)$.

For the derivation, put $C=2+5^d$, $j=4-2s$, $b=2a+j$, and $x=5a+2j$. The equation becomes $x^2-5q^2=-5C-j^2$. Start at $(x,q)=(s+3,s)$ and multiply $x+q\sqrt5$ by the unit $161+72\sqrt5$. The matrix gives $(x',q')=(161x+360q,72x+161q)$ and preserves $x\bmod 5$ and $6\mid q$. Recover $a=(x-2j)/5$ and $b=(2x+j)/5$. These are positive on the first iterate and increase thereafter. For fixed $d$, their ratios to $q$ converge to $1/\sqrt5$ and $2/\sqrt5$. This describes the constructed witnesses and leaves open whether other witnesses at those targets can have short axial displacement.

## Counting short corrections to rational rotations

Let $X\ge2$ and $1\le H,W\le X$. For every $\eta>0$, the number of positive integers $q\le X$ with a legal representation and

$$
\left|a+bi-\frac{u+iv}{w}(q+i)\right|\le H
$$

for a reduced rational unit $u^2+v^2=w^2$ with $1\le w\le W$ is $O_\eta(W^2\sqrt{X(H+1)}X^\eta)$. The bound allows all legal exponents and either sign of $a,b$.

Write $C=3^c+5^d-1>0$, $U=ua+vb$, $V=-va+ub$, and $h=wq-U$. Since $U^2+V^2=w^2(q^2-C)<w^2q^2$, $h>0$. Inverse rotation in the distance inequality gives $h\le wH$. The exact factorization is

$$
h(2wq-h)=V^2+w^2C>0.
$$

It yields $|V|\le w\sqrt{2XH}$. For fixed rotation, $C$, and $V$, the integer $h$ divides the right side, and each positive divisor gives at most one $q$. The right side is $O(X^4)$ by $C\le X^2$ and $w\le X$. The standard divisor bound gives $O_\delta(X^{4\delta})$ choices for any $\delta>0$. There are $O(\log^2 X)$ legal exponent pairs up to $X$. Primitive Pythagorean parametrization counts $O(W)$ reduced units of denominator at most $W$, including signs, interchanges and axis units, by counting generating pairs $m,n$ with $m^2+n^2\le W$. Summing the bound $O(w\sqrt{X(H+1)})$ on transverse integers $V$ and absorbing the log and divisor factors proves the claim.

For $0<\epsilon<1$ and $0\le\gamma<\epsilon/4$, the targets admitting distance at most $q^{1-\epsilon}$ with denominator at most $q^\gamma$ have relative density zero in every fixed arithmetic progression. Take $H=X^{1-\epsilon}$, $W=X^\gamma$ and $0<\eta<\epsilon/2-2\gamma$. In particular the estimate applies to rotations $\overline{\delta}/\delta$ from Gaussian divisors $\delta$ of $q+i$ with norm at most $q^\gamma$, since the reduced denominator divides that norm.

The full conjecture and representation throughout a fixed progression remain open here. The first witness was checked directly, and the recurrence was replayed for eight iterates each at $d=1,3,5,21,101$ using integer arithmetic.
