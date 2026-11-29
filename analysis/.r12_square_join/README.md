# Join rational Gaussian certificates across different square removals

### Square removal and block extraction

Let $N$ be positive and odd. For each rational Gaussian certificate
$
a_i^2+b_i^2=Nh_i^2,\qquad \gcd(a_i,b_i,h_i)=1,
$
put $g_i=\gcd(a_i,b_i)$, $Q_i=N/g_i^2$, and $r_i=-(a_i/g_i)/(b_i/g_i)\bmod Q_i$. Then $g_i^2\mid N$, and the reduced denominator $b_i/g_i$ is a unit modulo $Q_i$. Indeed, a prime of $Q_i$ dividing it would also divide $a_i/g_i$. This works even when $h_i$ shares primes with $N$.

Set $C=\gcd(Q_1,Q_2)$, $Q=\operatorname{lcm}(Q_1,Q_2)$, and $g=\gcd(g_1,g_2)$. For $x\mid Q$, let $\operatorname{sat}_Q(x)$ include the *full* prime powers of $Q$ supported on $x$. It is computed by iterating $x\leftarrow\gcd(x^2,Q)$.

- The saturations of $Q_1/C$ and $Q_2/C$ identify where each certificate has the greater depth. The remaining primes have equal depth.
- The saturations of $\gcd(C,r_1-r_2)$ and $\gcd(C,r_1+r_2)$ separate matching signs from opposite signs on the overlap. At every odd prime power in $C$, precisely one of these signs holds to full depth because $r_i$ is a unit.

Refine the first partition by the second. On every resulting block, one certificate supplies a root at the full depth in $Q$. CRT joins those roots, with independent sign flips on the certified blocks. For a joined root $r$, the Gaussian ideal $(Q,i-r)$ is the kernel of $i\mapsto r\bmod Q$ and has index $Q$. Its Euclidean gcd generator has norm $Q$ and coprime coordinates, since the ideal contains $i-r$. Scaling by $g$ gives norm $N=g^2Q$ with coordinate gcd exactly $g$.

This characterizes what the comparison forces. Mixed signs on the overlap give a proper coprime split even at unequal depths. Uniformly matching signs and uniformly ordered depths can leave a composite block intact. The replay includes both controls.

### Literal ray shifts and scope

On the frozen progression, $N\equiv H\equiv1\bmod4D$ in both rows, and $2T$ is a unit modulo $N$. Thus the extractor stays in the unramified case $\gcd(N,2D)=1$. Multiplying a root of $-1\bmod Q$ by $H/(2T)\bmod Q$ transfers it to a root of $-D$.

After removing $g^2$, a residual generator $x+y\sqrt{-D}$ must satisfy
$
gx\equiv H\pmod{2D},\qquad gy\in 2\mathbb Z.
$
Equivalently, the integral ideal to test is $(g)I_Q$. Testing $I_Q$ by itself with the original ray can give a false rejection.

At $k=14809874775616$, exact arithmetic gives the following shifts when removing **just** the indicated mandatory square.

| Literal factor | Exact valuation | Required residual real residue | Residual norm residue |
|---|---:|---:|---:|
| $A$ | $v_{79}(A)=2$ | $829\bmod1110$ | $A/79^2\equiv1261\bmod2220$ |
| $B$ | $v_{10374487}(B)=2$ | $37\bmod42$ | $B/10374487^2\equiv25\bmod84$ |

Both primes are inert in $\mathbb Z[i]$, so every normalized rational Gaussian certificate must remove the corresponding prime in its square scalar. An unchanged real residue $1\bmod2D$ with even imaginary coefficient would force residual norm $1\bmod4D$, contradicting the table. This is an exact obstruction to the **unshifted residual test**. The existence of an accepted orientation at the shifted targets remains open.


Run `python3 replay.py`. The standalone script checks the join across unequal depths, matching and mixed sign controls, denominator sharing a target prime, exact literal valuations and shifted residues, relaxed ray lifts in both orders, and the e=73 congruence. It does not assert an accepted frozen orientation.
