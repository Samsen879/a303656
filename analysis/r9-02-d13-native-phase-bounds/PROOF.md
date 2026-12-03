# Signed integer phase exclusion

## Original chamber and endpoints

Put $m=22610$, $g=3^m$, $B=3^{92378}$, $A=(B-g)/2$ and
$S=(B+g)/2$. The stock has $F=f_{34}=\Phi_{15504}(3)$ and
$G=f_{36}=\Phi_{139536}(3)/5302369$. Set $N=S/(gFG)$.
The verifier checks the exact divisions, the stock product, the oddness
of $N$, and that $F,G,N$ are units at 3. From the first authentic
axis, reconstruct $b_*=A/a_*$ and $t_*=S/d_*$, using its recorded
factor formula for $d_*$. For $L_*=b_*-13a_*$ and
$T_*=t_*-13d_*$, the exact inverse coordinates are
$u_x=(3L_*+2T_*)/26$ and $u_y=(3T_*-2L_*)/26$. This gives the
complete $U=B+2(u_x^2+u_y^2)$. Its hexadecimal SHA-256 is
`484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf`.
Write $\alpha=52A,\ \beta=26(U-B)$.

An original point has positive integers $a,b,d,t,e,k$, with
$ab=A,\ ek=N$ and
$$
d=3^{m-\tau}Je,\qquad t=3^\tau(FG/J)k,\qquad
J\in\{F,G\},\quad 0\le\tau\le m.
$$
In particular $dt=S$, $v_3(t)=\tau$, and $v_3(d)=m-\tau$.
The signed roots $L=b-13a,\ M=b+13a,\ T=t-13d,\ V=t+13d$ satisfy
$L^2+T^2=\beta,\ M^2-L^2=\alpha,\ V^2-T^2=52S$,
where $L_0\le L\le L_1<0<M$ and $T,V>0$. The original inverse
coordinates and direction gates further restrict this domain.

The positive branch is
$$
t(L)=\frac{\sqrt{\beta-L^2}+\sqrt{\beta-L^2+52S}}2.
$$
It is increasing for negative $L$, so $t_0=\lceil t(L_0)\rceil$ and
$t_1=\lfloor t(L_1)\rfloor$ give the full physical interval.
For $R=\beta-L_i^2$, square the formula to obtain
$t(L_i)^2=(R+26S+\sqrt{R(R+52S)})/2$.
Nested integer square roots give the floor, and the verifier checks
both adjacent values using $(t^2-13S)^2-Rt^2$. The exact comparisons
$3^\tau G\le t_1$ on F and $3^{m-\tau}G\le S/t_0$ on G give
the raw ranges $0\le\tau\le4732$ and $17881\le\tau\le22610$.
Thus $r=\min(\tau,m-\tau)$ equals $\tau$ on F and $m-\tau$ on G.

## Joint reduction with the opposite-axis square

Take $r>0$, so $3\mid T$ and $\beta\equiv1\pmod3$ forces $L,M$
to be units. Choose auxiliary signs $\ell=\pm L$ and $\mu=\pm M$
with residues $1\pmod3$. Then $(\mu-\ell)(\mu+\ell)=\alpha$,
$\mu+\ell\equiv2\pmod3$, and $a_0=\alpha/g\equiv1\pmod3$.
It follows that
$$
q=(\mu-\ell)/g\in\mathbf Z,\quad q\mid a_0,\quad q\equiv2\pmod3,\quad
|q|\le Q=\left\lfloor\frac{\lfloor\sqrt{L_0^2+\alpha}\rfloor-L_0}{g}\right\rfloor.
$$
The last bound follows from $|\mu-\ell|\le M+|L|$ and the monotonicity
of this upper bound as $L$ decreases. The auxiliary signs leave the
physical endpoints in force. Substituting $L^2=\beta-(t-13d)^2$,
$dt=S$, and $A+S=B$ into $4L^2=(a_0/q-gq)^2$ gives
$$
g^2q^4-(104U-4t^2-676d^2)q^2+a_0^2=0.
$$

For a declared band $r_0\le r\le r_{\max}$, set $b_0=3^{r_0}G$.
Use $w=t/b_0,\ c=b_0$ on F and $w=d/b_0,\ c=13b_0$ on G.
The original boxes are
$$
\begin{array}{ll}
\mathrm F:& \lceil t_0/b_0\rceil\le w\le\lfloor t_1/b_0\rfloor,\\
\mathrm G:& \lceil S/(b_0t_1)\rceil\le w\le\lfloor S/(b_0t_0)\rfloor .
\end{array}
$$
In both cases $w$ is a positive odd integer. It can be divisible by 3.
The opposite axis has depth $m-r$. Each row checks
$K\le\min(2m,2(m-r_{\max}))$, which pays for $g^2q^4$ and the
opposite-axis square. Hence
$$
(104U-4c^2w^2)q^2\equiv a_0^2\pmod{3^K}.
$$
Let $h^2=26U\pmod{3^K}$, $h\equiv1\pmod3$. Reconstruct $P$
at the degree in the manifest using
$$
P_j=\frac{a_0}{2h}\binom{2j}{j}\left(\frac{c^2}{104U}\right)^j\pmod{3^K}
$$
and choose the least nonnegative integer residues. The verifier checks
$P(z)^2(104U-4c^2z)\equiv a_0^2\pmod{3^K}$ coefficient by coefficient
and $P(z)\equiv2\pmod3$. At $z=w^2$, subtract the two square identities.
The factors $q+P(w^2)$ and $104U-4c^2w^2$ are units at 3, so
$q=P(w^2)+3^K u$ for an ordinary integer $u$.

## Full Taylor divisor, signed height and parity

For the exact payload polynomial $R(q,z)=\sum c_{ij}q^iz^j$, expand
$R(P(z)+v,z)=\sum_h B_h(z)v^h$. Let $\nu_h$ be the smallest
3-adic valuation among the coefficients of $B_h$, or $+\infty$
for a zero layer. For $V_*=\min_h(\nu_h+hK)$, substitution of
$v=3^Ku$ proves $3^{V_*}\mid R(q,w^2)$. Every layer is included.
Replacing the integer lift by $P+3^K A(z)$ translates $u$ by $A(z)$.
This integer polynomial substitution and its inverse preserve coefficientwise
divisibility of $R(P(z)+3^Ku,z)$. The minimum is independent of the lift.

The triangle height is $\sum |c_{ij}|Q^i w_{\max}^{2j}$.
For the signed constant interval, enclose $\sum_j c_{0j}z^j$
by summing the smaller and larger values of each signed monomial at
$z=w_{\min}^2,w_{\max}^2$. Bound its absolute value by the larger
absolute endpoint and then add the triangle contribution for $i>0$.
Each accepted height $H$ satisfies $H<3^{V_*}$, which forces
$R(q,w^2)=0$. Since $w$ is odd, the two sums
$\sum c_{ij}q^i\bmod2$ at $q=0,1\bmod2$ both equal 1, a contradiction.

The F rows cover $r=3516,\ldots,4732$. The G rows cover
$r=3514,\ldots,4729$. These exclusions give the stated bounds for
every original integer point. Their arithmetic uses the supplied signed
coefficient vectors and exact integer operations.
