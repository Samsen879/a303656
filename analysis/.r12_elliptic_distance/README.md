**The fixed-$D$ distance quartic reduces exactly to one square-class condition on a full-two-torsion elliptic curve.** At the nonzero specialization $Z=24$ of the Pell polynomial, the class $D=105107165$ is soluble at every place and has infinitely many rational distance lifts, but has **no positive integer distance**. Even an integral point on the elliptic model can lift only to fractional distances.

### Exact rational and integer maps

Let $A=t+8$, $B=A+1$, $Q=D u^2$, with $D>0$ squarefree. The quartic is
$
J^2=AQ-\left(\frac{Q-1}{2}\right)^2.
$
For a rational solution put
$
r=\frac Ju,\qquad s=\frac{Q-1}{2u},\qquad h=\frac{Q+1}{2u}.
$
Then $r^2+s^2=AD$ and $h^2-s^2=D$. Conversely, these two equations give $u=1/(h-s)$ and $J=r/(h-s)$. In particular the quartic has a rational point exactly when
$
E_D:\quad Y^2=X(X-AD)(X-BD)
$
has a point with $(X,X-AD,X-BD)$ in the square classes $(1,-1,-1)$. The forward map is $(X,Y)=(r^2,rsh)$. The inverse takes square roots of $X,AD-X,BD-X$ and applies the formulas above. There are no omitted rational boundary points in this setup: $u=0$ and the quartic points at infinity would require a square root of $-1$, $r=0$ would require $\sqrt{AB}$, and $s=0$ would require $A$ to be a square. The frozen $A\equiv8\bmod16$ is nonsquare.

With $s,h$ chosen positive, the two possible positive distances are $D/(h-s)^2$ and $D/(h+s)^2$. Their product is 1, so only the larger can be an integer. The exact return test is $1/(h-s)\in2\mathbb Z+1$. Indeed, squarefree $D$ makes integer $D u^2$ force integer $u$, and then the rational square $J^2$ is integral. The earlier Gaussian gcd recovers the two integer witnesses.

### A rationally infinite class with no integer lift

At $Z=24$, the polynomial gives $A=165991688$, $B=165991689$. The class $D=105107165=5\cdot29\cdot101\cdot7177$ has the explicit rational seed
$
(u,J)=\left(\frac15,\frac{131667918}{5}\right),
\qquad
(r,s,h)=(131667918,10510714,10510719).
$
The integral elliptic point it produces has two positive $u$-lifts, $1/5$ and $1/21021433$. The class also passes the complete local criterion: the only active inert prime is 3 on side $B$, all prime factors of $D$ split, and $D\equiv5\bmod24$.

The good reductions of $E_D$ at 7 and 13 have orders 12 and 16. Prime-to-residue-characteristic torsion injects under good reduction, so the rational torsion has order dividing 4. The full rational two-torsion accounts for all four points, and the displayed point $P$, with $Y\ne0$, has infinite order. [Silverman, *The Arithmetic of Elliptic Curves*, VII.3.1](https://link.springer.com/book/10.1007/978-0-387-09494-6)

Every odd multiple of $P$ has the same three square classes. For each root $\alpha$ of the cubic, evaluating a chord or tangent at $X=\alpha$ shows that the product of the three values $X_i-\alpha$ at its intersections is a square. Thus doubling contributes trivial square classes, and adding $P$ restores its classes. The odd multiples give infinitely many distinct rational lifts, since each $u$ yields only finitely many elliptic points.

For an integer witness, $Q<4A+2$ by the triangle inequality. Here $D<4A+2<9D$, so the only possible odd integer multiplier is $|u|=1$. At that value, $J^2=121181833^2+108973907$, strictly between consecutive squares. In contrast, at the **same $Z=24$**, the class $20129909$ has the actual integer distance $Q=20129909$, $J=56921826$, from the coordinates $(7022,10802)$ and $(2892,12555)$.

The $Z=24$ control is outside the integral Pell conic. 
Run `python3 -B replay.py`.
