# A dual-norm constraint independent of the H91 quartic offset

Extends #2598. The norm argument is independent of the choice of rational offset w on the original primitive Pell branch. The exact scope of the phase veto and residual p-adic lifts is stated separately.

**The fully passing address $k=T$ is ruled out.** The same obstruction excludes the entire residue class $k\equiv T\pmod{1559R}$, where $R=\operatorname{lcm}(T,o_-,o_+)$ and $o_\pm$ are the two previous line clocks. Every address in $k\equiv T\pmod R$ passes the previously imposed gates, so this removes exactly $1/1559$ of that specified passing phase. The isolated rational $w_1$ question remains open.

### An offset-independent obstruction

For the original quartic, put
$
d=a^2-250b^2,\quad u=ab+wd,\quad
H=100b^2+18d,\quad M_0=11u+H,\quad
V=100b^4+36db^2+5d^2.
$
The exact identity is
$
M_0^2-11F(a,b)=H^2+176d^2=100V.
$
If $F(a,b)$ is a rational square, $100V$ is a norm from both $\mathbb Q(\sqrt{11})$ and $\mathbb Q(\sqrt{-11})$. Every prime $p\equiv3\pmod4$ other than $11$ is inert in one of these fields, so it must occur in $V$ to even valuation. At $11$, divisibility of $V$ would force $11\mid H$ and $11\nmid d$ by primitivity. If $u$ is $11$-adically integral, $F\equiv-16d^2\pmod{11}$ is a nonsquare unit. Otherwise $11u^2$ has strictly smallest valuation, which is odd. Thus **$V$ must be a sum of two integer squares**, even if the offset $w$ is allowed to vary over $\mathbb Q$.

At the actual $k=T$, the certified prime $p=1954987$ satisfies $p\equiv3\pmod4$, and the replay gives
$
(a,b)\equiv(752320022450,1193897285927)\pmod{p^2},
\qquad V\equiv777518p\pmod{p^2}.
$
The valuation is exactly one. At the literal offset there is also a direct check: $M_0\equiv1665874\pmod p$ is a unit and $F\equiv1677497\pmod p$ is nonsquare.

### The exact phase and its depths

The step $\epsilon^{10LD}$ has order $17149=11\cdot1559$ modulo $p$, and $\gcd(R,17149)=11$. In the split field, set $z=(a+5b\sqrt{10})^2/d$. Its step along the $R$-phase has order $1559$, and
$
10000z^2V/d^2=z^4+356z^3+49286z^2+356z+1
\equiv(z-1657988)(z-1484189)(z^2-767441z+1)\pmod p.
$
The quadratic is irreducible. The first root is the state at $k=T$, and the ratio of the second root to the first has $1559$th power different from one. This proves that $V\equiv0\pmod p$ occurs in exactly one of the $1559$ classes, without a character census. Throughout that class $M_0$ stays a unit at the literal offset, so $F\equiv M_0^2/11\pmod p$ rules out every address in it.

Write $Q=1559R$. Along $k=T+Qj$, the slope of $V/p\bmod p$ is $141221$, and the unique class with $p^2\mid V$ is $j\equiv76798\pmod p$. The $Q$-step is $1+ph$ in the quadratic algebra. Its $p^{e-1}$th power is $1+p^eh\bmod p^{e+1}$, so the same unit slope gives one lifting class at every depth. Consequently, within this marked subphase, the offset-independent odd-valuation obstruction has natural density $p/(p+1)$. The deeper class at $j=76798$ was checked explicitly and still fails at the literal offset. These proportions apply to the specified phases. The earlier $3.32623\%$ upper bound among original-five survivors remains valid.

For a strictness control, $(a,b)=(17,1)$ gives $V=9109=55^2+78^2$. At offset $1/39$ the quartic gives $F=90^2$, while at the literal offset $F$ is nonsquare. The nine positives, 47 negatives, and $e=73$ safeguard replayed successfully.



Replay `python3 -I -B dual_check.py`. The two antecedent Python checkers are transported byte-for-byte. The exact modular replay proves the assigned prime order, unique reachable root, and depth-one obstruction at the literal k=T. No generic rational ordinate or branch closure claim.
