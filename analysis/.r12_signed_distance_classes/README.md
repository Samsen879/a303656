# Classify local distance square classes for consecutive norms

**At the literal all-active index $K$, no squared distance of the form $D u^2$ with squarefree $D\mid145$ can join witnesses for $t(K)+8$ and $t(K)+9$.** The two sides are separately feasible on that support, but their character conditions conflict. This excludes whole square classes, with no bound on $u$.

### Exact local square-class criterion

Write $A=t+8$, $B=A+1$, and assume $64\mid t$, as in the frozen family. For a positive squarefree $D$, set $Q=D u^2$. The distance equation is
$
4J^2=4QA-(Q-1)^2=4QB-(Q+1)^2. \tag{1}
$
With positive odd $Q$, an integer solution gives the two true Gaussian witnesses by the preceding gcd descent: take $g=\gcd_{\mathbb Z[i]}(Q,(1-Q)/2+iJ)$, which has norm $Q$, then recover $w=((1-Q)/2+iJ)/g$ and $w+\bar g$.

The conditions for (1) to have integral local solutions at every prime, with $u$ odd at 2, are exactly these:

- $D\equiv5\bmod8$, and every prime dividing $D$ is $1\bmod4$.
- At an inert prime $p\mid AB$, the nonzero valuation is even. The required $(D/p)$ is $+1$ when $p\mid A$ and $-1$ when $p\mid B$.
- An inert prime with $p\nmid AB$ imposes no character condition. Split primes impose no further condition.

Here is the sufficiency argument, including the normalized even valuations. If $C=A$ or $B$ has $v_p(C)=2e>0$, put $\epsilon=+1$ or $-1$, respectively, write $C=p^{2e}c$, and set $Q=\epsilon+p^e x$, $2J=p^e y$. Equation (1) becomes
$
y^2+(x-2p^e c)^2=4c(\epsilon+C).
$
The right side is a unit. The norm circle has $p+1$ points modulo the inert prime and each is smooth, so a point lifts. The required character then gives a unit square root of $Q/D$. Necessity follows because $v_p((2J)^2+(Q-\epsilon)^2)$ is twice the smaller coordinate valuation. Also, $p\mid Q$ at an inert prime would force $(2J)^2=-1\bmod p$.

If $p\nmid AB$ is inert, the circle
$
(2J)^2+(Q-(A+B))^2=4AB
$
has $p+1$ points modulo $p$, all with $Q\ne0$. A single square class of $Q$ could account for at most $2(p-1)/2=p-1$ points, so both classes occur. After substituting $Q=D u^2$, the chosen point is smooth since $u$ is a unit. At split primes one can take $u\in p\mathbb Z_p$ and lift the square root of $-1$ in (1). At 2, reduction of $J^2=QA-((Q-1)/2)^2$ excludes $Q\equiv1,3,7\bmod8$. For $D\equiv5\bmod8$, take $Q=5$ in $\mathbb Z_2$ using $u=\sqrt{5/D}$; then $J^2/4=9+5t/4$ is a unit congruent to 1 modulo 8.

Thus for any list of permitted split primes, the local test is linear algebra over $\mathbb F_2$. Each permitted prime contributes its character vector, and a class is allowed on the tested places exactly when its vector equals the target vector. The normalized unit parts at the active primes impose no extra restriction on $D$ when $u$ can vary locally.

### Coupled obstruction and strict control

At $K$, the active primes on side $B$ are $3,79,9887,352951,10374487$, and those on side $A$ are $77171,128551$, all with exact valuation two.

- $D=5$ meets the $A$-side characters, the condition at 3, and the dyadic condition. $D=29$ meets every $B$-side character and the dyadic condition.
- Both generators satisfy $(r/79)=(r/77171)$. Every product on that support inherits the equality, while $K$ requires opposite signs. The same obstruction applies to **any** permitted prime support contained in this character equality.
- Adding $73$ changes only the $77171$ character among these rows for $D=29$. The class $2117=29\cdot73$ passes the named panel. The replay constructs solutions modulo $p^3$ at all seven active primes. It gives no integer witness at $K$.

For a strict control using the same polynomial, take the nonzero specialization $Z=24$, outside the integral Pell conic. Here $A=165991688$ and $B=165991689$ have actual coordinates $(7022,10802)$ and $(2892,12555)$. The class $20129909$ gives their true squared distance. In contrast, $D=100000037$ is **locally soluble at every prime**, since the only active inert prime is 3 on side $B$, and $D$ is a split prime congruent to 5 modulo 24. It lies inside the geometric distance window $Q<4A+2$, but $9D>4A+2$ leaves only $u^2=1$. The resulting value of $J^2$ lies strictly between $118739939^2$ and $118739940^2$. Thus the complete local criterion for a prescribed class can pass even inside the height window without yielding an integer distance.


Run `python3 -B replay.py`. The named panel admits class 2117 but does not imply complete local solvability at the giant frozen index. The complete local versus integer separation is the smaller nonzero specialization Z=24, outside the Pell conic.
