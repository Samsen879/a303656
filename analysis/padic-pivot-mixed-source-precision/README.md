# Track exact mixed precision and the released digit under a unit pivot

A unit derivative turns the first equation into a coordinate. The exact count then factors into **choices of that coordinate, unused top digits of the two free variables, and the reduced binary count**. The precision of the first equation determines when this elimination is valid for the second.

### Elimination and source precision

Let \(p\) be odd, and let \(F,G\in\mathbb Z_p[x,y,z]\). Work on one branch
\[
(x,y,z)\equiv(x_0,y_0,z_0)\pmod{p^r},\qquad r\ge1,
\]
where \(F(x_0,y_0,z_0)\equiv0\pmod{p^r}\) and \(F_z(x_0,y_0,z_0)\) is a unit. For each fixed \(x,y\) in the branch, \(z\mapsto w=F(x,y,z)\) is an isometric bijection from the \(z\)-disk to \(p^r\mathbb Z_p\). Denote its inverse by \(\zeta(x,y,w)\), and set \(g(x,y)=G(x,y,\zeta(x,y,0))\).

Count \(F\equiv0\bmod p^\ell,\ G\equiv t\bmod p^k\) in original coordinates modulo \(p^N\), with \(N\ge\max(\ell,k,r)\) and \(\ell\ge r\). If \(\ell\ge k\), the second condition is exactly \(g(x,y)\equiv t\bmod p^k\). Indeed, \(w\equiv0\bmod p^\ell\) changes \(\zeta\), and hence \(G\), by a multiple of \(p^\ell\). More generally, the same reduction holds when
\[
G(x,y,\zeta(x,y,w))-g(x,y)\in p^e w\mathbb Z_p
\quad\text{and}\quad \ell+e\ge k.
\]
Each accepted pair \((x,y)\bmod p^N\) then gives exactly \(p^{N-\ell}\) choices of \(z\bmod p^N\).

The original Jacobian is tracked by
\[
g_x=G_x-G_zF_x/F_z,\qquad
g_y=G_y-G_zF_y/F_z,
\]
evaluated on \(F=0\). The original pair has rank two modulo \(p\) precisely when one of these **unscaled** reduced derivatives is a unit. A derivative of a divided equation can be a unit at a later precision even when the original Jacobian has rank one.

Suppose a residue-preserving change of the two free coordinates gives, at the precision required,
\[
g(x_0+p^rX,y_0+p^rY)=\beta+p^s(uX'^2+p^dvY'^2),
\qquad u,v\in\mathbb Z_p^\times,\quad s\ge r.
\]
When \(k>s\) and \(t\equiv\beta\bmod p^s\), put \(m=k-s\) and \(T=(t-\beta)/p^s\). The exact count on this branch is
\[
\boxed{p^{N-\ell+2(N-r-m)}\,B_m^{(d)}(u,v;T),}
\]
where \(B_m^{(d)}\) counts the normalized binary equation modulo \(p^m\). If the target congruence fails, the count is zero. If \(k\le s\), the count is \(p^{N-\ell+2(N-r)}\) when \(t\equiv\beta\bmod p^k\), and zero otherwise. Counts from disjoint original branches add, including branches whose projections onto the \(x,y\) plane coincide.

### Binary gap recurrence

Set \(B_0=1\). For \(d\ge1\), the level-one count is \(p(1+\chi(T/u))\), where \(\chi(0)=0\). At \(m\ge2\):

| Target | \(B_m^{(d)}(u,v;T)\) |
|---|---:|
| \(p\nmid T\) | \((1+\chi(T/u))p^m\) |
| \(p\mid T,\ d=1\) | \(p\,B_{m-1}^{(1)}(v,u;T/p)\) |
| \(p^2\mid T,\ d\ge2\) | \(p^3 B_{m-2}^{(d-2)}(u,v;T/p^2)\) |
| \(v_p(T)=1,\ d\ge2\) | \(0\) |

When \(p\mid T\), the gap forces \(X'\equiv0\bmod p\). For gap one, divide by \(p\) and swap the variables, retaining one free top digit. For gap at least two, divide by \(p^2\), retaining one free digit in \(X'/p\) and two in \(Y'\). The recurrence terminates at level zero, level one, or a unimodular binary form. In the unimodular split case, a target of valuation \(a<m\) has \((a+1)(p-1)p^{m-1}\) representations, and zero has \(p^m+m(p-1)p^{m-1}\). In the anisotropic case, a nonzero target has \((p+1)p^{m-1}\) representations at even valuation and zero at odd valuation. The zero count is \(p^{2\lfloor m/2\rfloor}\).

### Literal check at \(p=11\)

Take
\[
F=z^2-1-11x,\qquad G=x^2+11y^2+zF,
\]
with \(x,y\in11\mathbb Z_{11}\) and \(z\equiv\pm1\bmod11\). Both branches have \(F_z=2z\) a unit. On \(F=0\), the reduced map is \(11^2(X^2+11Y^2)\).

At \(N=\ell=k=4\) and \(t=11^3\), the normalized equation is \(X^2+11Y^2\equiv11\bmod121\). It has \(2\cdot11^2\) solutions, since \(X\equiv0\bmod11\) and \(Y\equiv\pm1\bmod11\). The source precision contributes another factor \(11^2\), giving **29,282 original triples per branch**. Both branches are nonempty, as witnessed by \((x,y,z)=(0,11,\pm1)\).

At the same precision, \(t=2\cdot11^3\) has **zero** triples because 2 is a nonsquare modulo 11. If only the first precision is lowered to \(\ell=3\), this target has **\(11^5\) triples per branch**. Now \(x\) must be divisible by \(11^2\), \(y\) can be any multiple of 11, and the free digit in \(w=F\bmod11^4\) is uniquely fixed by the unit coefficient \(z\bmod11\) in \(zF\). This last count shows exactly why the eliminated coordinate must be retained when its unused digit still enters the second equation.

## Exact one-digit-short correction

When the pivot equation falls short by one digit, the missing digit becomes a variable in the last equation. Its coefficient is the **transverse derivative** \(G_z/F_z\bmod p\). The derivatives along the eliminated slice determine how that extra digit interacts with the two free source digits.

### Exact one-digit transfer

Let \(p\) be odd and \(k\ge2\). Work on a residue branch of depth \(r\le k-1\) where \(F_z\) is a unit and \(F=0\) has a unique section \(z=\zeta(x,y,0)\). Use \(w=F\) as the pivot coordinate and write
\[
g(x,y)=G(x,y,\zeta(x,y,0)),\qquad
h=\frac{G_z}{F_z}\bmod p
\]
on that section. The coefficients along the slice are
\[
g_x=G_x-G_zF_x/F_z,\qquad
g_y=G_y-G_zF_y/F_z.
\]

Fix an old pair \((x,y)\bmod p^{k-1}\) with \(g(x,y)\equiv t\bmod p^{k-1}\), and choose integer representatives \((\tilde x,\tilde y)\). Put
\[
e=\frac{t-g(\tilde x,\tilde y)}{p^{k-1}}\bmod p.
\]
Write the new free digits as \(a,b\), and write \(w=p^{k-1}d\bmod p^k\). Then the simultaneous conditions
\[
F\equiv0\bmod p^{k-1},\qquad G\equiv t\bmod p^k
\]
are equivalent, over this old pair, to the single field equation
\[
\boxed{g_x a+g_y b+h d=e.}
\]
Indeed, changing \(w\) by \(p^{k-1}d\) changes \(z\) by \(p^{k-1}d/F_z\bmod p^k\). The two free digits vary \(G\) by the reduced derivatives above. All quadratic remainders vanish modulo \(p^k\) because \(2(k-1)\ge k\).

| Old pair | Lifts with \(F\equiv0\bmod p^k\) | Lifts with \(F\equiv0\bmod p^{k-1}\) |
|---|---:|---:|
| \((g_x,g_y)\ne(0,0)\bmod p\) | \(p\) | \(p^2\) |
| \((g_x,g_y)=(0,0)\), \(h\ne0\) | \(p^2\) if \(e=0\), otherwise \(0\) | \(p^2\) for every \(e\) |
| \((g_x,g_y)=(0,0)\), \(h=0\) | \(p^2\) if \(e=0\), otherwise \(0\) | \(p^3\) if \(e=0\), otherwise \(0\) |

Original-coordinate counts modulo \(p^N\) for \(N\ge k\) acquire a factor \(p^{3(N-k)}\). The table must be summed over the **actual old pairs**. The carry \(e\) and the transverse derivative \(h\) can be correlated.

For the binary normal form \(g=\beta+p^sQ\) on a depth-\(r\) disk, let \(m=k-s\ge1\), \(s\ge r\), and \(T=(t-\beta)/p^s\) for compatible \(t\). If \(h\) is a unit throughout the branch, the relaxed count modulo \(p^k\) is \(p^{2(s-r)+2}B_{m-1}(T)\). If \(h\equiv0\bmod p\) throughout, it is \(p^{2(s-r)+1}B_m(T)\). Here \(B_j\) is the binary count modulo \(p^j\), with \(B_0=1\). The unit case accepts exactly the preceding-level target condition, with a unique released pivot digit for each accepted free pair.

### Two correlations at \(p=11\)

**The released digit can have a nonuniform distribution even when its coefficient is a unit.** Use \(F=z^2-1-px\), \(G=x^2+py^2+zF\), with \(x,y\in p\mathbb Z_p\), \(z\equiv\sigma=\pm1\bmod p\), and \(k=4\). For \(t=p^3\tau\), the relaxed conditions force \(x\in p^2\mathbb Z_p\). Writing \(y=pY\), the last digit is
\[
Y^2+\sigma d=\tau\bmod p.
\]
For a *specified* \(d\), the exact count per branch is \(p^4(1+\chi(\tau-\sigma d))\). Thus the relaxed total is \(p^5\), while the strict total, obtained at \(d=0\), is \(p^4(1+\chi(\tau))\). At \(\tau=2\), the strict fiber is empty and the relaxed fiber has \(11^5\) points per branch.

**A unit transverse derivative can occur precisely on a branch with a different old carry.** Take \(F=z\) and
\[
G=x^2(x-1)^2+p\bigl((1-x)y^2+x\bigr)+xz
\]
at \(k=2\), with target \(t=p\tau\). Only \(x\equiv0,1\bmod p\) occurs. On \(x\equiv0\), the last equation is \(y^2=\tau\bmod p\), and the released digit is free. On \(x\equiv1\), the last equation is \(1+d=\tau\bmod p\), and \(y\) is free. The relaxed total is \((2+\chi(\tau))p^3\). The strict total is
\[
(1+\chi(\tau))p^2+\mathbf1_{\tau=1}p^3.
\]
In particular, for \(p=11,\tau=2\), all \(11^3\) relaxed solutions come from the second branch with \(d=1\), and there are no strict solutions. The literal triple \((1,0,11)\) gives \(F=11\) and \(G=22\).

Replay both complete finite controls with `python3 -I -S -B verify.py`.
