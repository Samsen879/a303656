# Transport denominator orientations on a Gaussian distance Kummer fibre

**A half-translation $P+2T$ flips the denominator orientation at $p\mid D$ exactly when $v_p(x(T))$ is odd.** This couples the two reciprocal lifts across primes. On the $Z=24,\ D=105107165$ control, it rules out integer lifts for **every odd multiple** of the known rational point, without a distance bound. On the full translate $P+2E_D(\mathbb Q)$, any integer lift would require $v_5(x(T))+v_{29}(x(T))$ odd.

### Denominator transport

Write $A=t+8$, $B=A+1$, and let $E_D$ have roots $e_0=0,\ e_1=AD,\ e_2=BD$. On the designated square-class fiber, choose rational roots
$
r^2=X,\qquad s^2=AD-X,\qquad h^2=BD-X.
$
The two lifts, up to signs, have $u=1/(h-s)$ and $u=1/(h+s)$, with distance $Q=D u^2$.

Take an odd $p\mid D$ with $p\nmid AB$, and suppose $r,s,h$ at $P$ are $p$-adic units. Let $T$ have nonzero $y$-coordinate, let $\ell_T$ be its tangent, and let $L$ be the chord through $P$ and $2T$. Put
$
b_i=\frac{\ell_T(e_i)}{x(T)-e_i},\qquad
r_i'=\frac{\eta_i L(e_i)}{r_i b_i},
\qquad
(r_i)=(r,s,h),\quad(\eta_i)=(1,-1,-1).
$
Evaluating the tangent and chord intersections at the cubic roots gives $b_i^2=x(2T)-e_i$ and $(r_i')^2=\eta_i(x(P+2T)-e_i)$. This chooses the signs of the new roots by the **same rational formulas at every prime**. The resulting congruence is
$
\boxed{\quad\frac{h'/s'}{h/s}\equiv(-1)^{v_p(x(T))}\pmod p.\quad}
$

To verify it, write $x=x(T),y=y(T)$, and $m=f'(x)/(2y)$ for the tangent slope.

- If $v_p(x)\le0$, then $mx/y\equiv3/2\bmod p$, so all $b_i x/y\equiv-1/2$. The doubling formula gives $x(2T)/x\equiv1/4$.
- If $v_p(x)>0$, exactly one $e_j$ has $v_p(x-e_j)\ge2$. Indeed the three $e_i/p$ are distinct modulo $p$, and valuation three of $f(x)$ would be odd. The product of the other two factors dominates $f'(x)$. Thus $b_j/m\equiv1$, while $b_i/m\equiv-1$ for $i\ne j$. Also $v_p(x(2T))=2v_p(m)\le0$. The ratio $b_1/b_2$ flips sign precisely when $j=1$ or $2$, which is precisely when $v_p(x)$ is odd.

In both cases $L(e_2)/L(e_1)\equiv1\bmod p$. For a nonintegral chord slope this follows from $X(P)$ being a unit and $e_i\equiv0$. For an integral slope the intercept is a unit: the reduced curve is $y^2=x^3$, and a line through its cusp contains only one finite nonsingular point. If the two chord points reduce to that same point, the divided-difference slope reduces to the tangent $3X^2/(2Y)$, whose intercept is $-Y/2$, again a unit. Now take the ratio of the two transported roots and use $s^2/h^2\equiv1\bmod p$.

The same calculation gives $v_p(x(P+2T))\le0$. When $x(2T)$ is nonintegral the chord intercept and the $b_i$ have the same valuation; otherwise the $b_i$ are units and the chord intercept has valuation at most zero. Hence $v_p(h')=v_p(s')\le0$. Since $(h'-s')(h'+s')=D$, exactly one factor has positive valuation. The sign of $h'/s'\bmod p$ tells which. **Opposite signs at two primes exclude both reciprocal lifts.** Changing the global signs just exchanges the two lifts.

### Exact control

For $Z=24$, take the previously verified seed
$
(r,s,h)=(131667918,10510714,10510719),\qquad D=105107165.
$
Here $h-s=5$ and $h+s=29\cdot101\cdot7177$. The seed has opposite signs at 5 and 29, so an integer lift of $P+2T$ requires the two valuation parities of $x(T)$ to differ. Translates with $2T=O$ return the seed, whose two lifts already fail.

For $T=nP$, $x(T)$ is a rational square. This follows from $x(P)=r^2$ and the chord identity that the three $x$-coordinates on a chord have square product. The point is nontorsion, so this applies throughout the nonzero chain. The good reductions at 7 and 13 have orders 12 and 16, forcing torsion order at most 4, already supplied by the full two-torsion. [Silverman, *The Arithmetic of Elliptic Curves*, VII.3.1](https://link.springer.com/book/10.1007/978-0-387-09494-6)



The tangent/chord formula is for nondegenerate finite secants; coincident points use the indicated tangent, and 2-torsion returns the base point. Neither frozen norm is decided. Run `python3 -B replay.py`.
