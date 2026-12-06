# Exact Gaussian complement and ideal-closure tests for unknown norms

For a positive integer $m$ and a nonzero Gaussian integer $z=x+iy$ with $N(z)=mk$, set $\tau_m(z)=\gcd(m,x,y,k)$. If $\delta=\gcd_{\mathbb Z[i]}(m,z)$, then

$$
N(\delta)=m\tau_m(z),\quad
N(m/\delta)=m/\tau_m(z),\quad
m\text{ is a norm }\Longleftrightarrow \tau_m(z)\text{ is a norm}.
$$

Indeed $(m,z)$ has integral generators $(m,0),(0,m),(x,y),(-y,x)$. The gcd of their two-by-two minors is $m\gcd(m,x,y,k)$, so it is the index of the ideal, hence $N(\delta)$. The quotient $m/\delta$ is integral. Comparing the parity of inert-prime valuations gives the norm equivalence; the Gaussian division itself constructs the complementary norm without factoring $m$. In particular accept every square obstruction quotient, not just $\tau=1$.

The exact value set is $\{t:t\mid m,\ m/t\text{ is a norm}\}$. For sufficiency use $z=t\eta$ with $N(\eta)=m/t$; then $k=t$, all entries of the gcd are divisible by $t$, and one equals $t$.

## Exact stopping rule and closure limitation

If $m\mid N(z)$, passing from $z$ to $zw$ for any nonzero Gaussian integer $w$ can only increase the ideal gcd with $m$ by divisibility, hence $\tau_m(z)\mid\tau_m(zw)$. In fact the quotient of the two $\tau$ values is itself a Gaussian norm. So once a divisible-norm principal ideal is known, its generator minimizes the unresolved factor within that entire ideal; scanning its right multiples cannot improve it.

For two vectors, take the common ideal gcd only when its norm is divisible by $m$. Put $t=\tau_m(\gcd(z_1,z_2))$, $T=\gcd(\tau_m(z_1),\tau_m(z_2))$. If $q=T/t$, then $q^2\mid m/t$. At an inert or ramified prime the common gcd takes the minimum of a single valuation, so $v_p(q)=0$. At a split $p^e\parallel m$ let $(a_i,b_i)$ be the two valuations of $\gcd(m,z_i)$, each capped at $e$. Then $a=\min(a_i), b=\min(b_i)$ determine the common gcd and $v_p(t)=a+b-e$. The difference $v_p(q)=\min_i(a_i+b_i)-(a+b)$ is at most both $e-a$ and $e-b$, by evaluating at the two minimizing indices. Thus $2v_p(q)\le2e-a-b=v_p(m/t)$. In particular strict improvement over the gcd of two unresolved factors certifies a square divisor; it cannot happen on squarefree $m$.

Example: for $m=25$, $z_1=10+5i$ and $z_2=10-5i$ each have $\tau=5$. Their common ideal gcd has norm 25 and $\tau=1$. Conversely the genuine norm $3393=33^2+48^2$ has no root of $-1\bmod3393$, since 3 divides 3393: discarding nonprimitive branches is not a valid negative test.

## Reproduction and scope

Run `python3 replay.py`. It cross-checks Gaussian Euclidean division against an integral lattice index and literal norm tests in 33,492 cases. The stopping rule describes what to do **after** obtaining Gaussian norm multiples; it does not manufacture them, factor arbitrary $m$, or decide the original rank-7 cofactor. The rank-7 cofactor remains UNKNOWN. No claim of literature novelty is made.
