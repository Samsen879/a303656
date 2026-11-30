# Give exact cubic, binary and ternary p-adic local counts under explicit hypotheses

## Cubic normal forms and the wild prime

For \(p\ne3\), a cubic critical point with a dominant cubic term has an exact cube normal form that preserves every residue level. At \(p=3\), extracting a unit cube loses one digit. That loss can change the image measure even when the cubic critical point is isolated.

### Cubic normal form for \(p\ne3\)

On a source disk \(x=a+p^r z\), suppose
\[
f(a+p^r z)=b+Cz^3U(z),\qquad
C\ne0,\qquad U\in1+p\mathbb Z_p\langle z\rangle.
\]
For a Taylor expansion at \(a\), a sufficient bound is that the linear and quadratic coefficients vanish, the cubic coefficient \(a_3\) is nonzero, and \(v_p(a_j)+rj\ge v_p(a_3)+3r+1\) for \(j\ge4\). Then \(C=a_3p^{3r}\).

The unique cube root \(V(z)\equiv1\bmod p\) of \(U(z)\) satisfies
\[
V(z)-V(z')\in p(z-z')\mathbb Z_p.
\]
Indeed, the other factor in the difference of cubes is a unit, congruent to \(3\bmod p\). Thus \(w=zV(z)\) is an isometry, hence a bijection at every residue level, and \(f=b+Cw^3\).

Put \(g=\gcd(3,p-1)\). The number of solutions of \(w^3=\delta\bmod p^m\) is
\[
\begin{cases}
p^{m-\lceil m/3\rceil},&\delta=0\bmod p^m,\\
g\,p^{2n},&v_p(\delta)=3n<m\ \text{and the unit part is a cube mod }p,\\
0,&\text{otherwise}.
\end{cases}
\]
In the second case, write \(w=p^nv\). Each of the \(g\) unit roots lifts uniquely to precision \(p^{m-3n}\), with \(2n\) remaining digits in \(v\). For original source residues modulo \(p^k\), put \(s=v_p(C)\ge r\). If \(k>s\) and \(t\equiv b\bmod p^s\), apply the formula to \(\delta=(t-b)/C\bmod p^{k-s}\) and multiply by \(p^{s-r}\).

The additive Haar measure of the image is
\[
\mu(b+C\mathbb Z_p^3)
=p^{-s}\frac{p^2}{g(p^2+p+1)}.
\]
Under uniform source sampling, its density on a shell with \(v_p((t-b)/C)=3n\) and cube unit part is \(g p^{s+2n}\). The critical value has zero mass.

**Finite check.** Modulo \(7^4\), the cube image has \(2\cdot7^3+2+1=689\) residues. The targets \(0,7^3,2\cdot7^3\) have respectively \(49,147,0\) roots.

### What changes at \(p=3\)

For \(a=\pm1\) and \(z\in\mathbb Z_3\),
\[
\bigl(a(1+3z)\bigr)^3=a^3\bigl(1+9(z+3z^2+3z^3)\bigr).
\]
The expression \(z+3z^2+3z^3\) is a bijective isometry. Thus the unit cubes are exactly the two classes \(\pm1\bmod9\). At precision \(3^m\), a unit target has one cube root if \(m=1\), and has three roots if \(m\ge2\) and it is \(\pm1\bmod9\). The other unit targets have zero roots. For nonzero valuation \(3n<m\), multiply the unit count at precision \(3^{m-3n}\) by \(3^{2n}\). The square-free valuation condition here is divisibility by three.

The hypothesis \(U\in1+3\mathbb Z_3\langle z\rangle\) alone therefore does not guarantee a cube normal form. The stronger coefficient bound \(U\in1+9\mathbb Z_3\langle z\rangle\) restores it: solve \(U=(1+3V)^3\) using the isometry in the displayed identity.

### A two-residue test for wild image measure

Let
\[
G(z)=z^3(1+3R(z)),\qquad R\in\mathbb Z_3\langle z\rangle.
\]
Its image has additive Haar measure **\(3/13\) exactly when**
\[
1+aR'(a)\ne0\bmod3 \qquad\text{for both }a=1,-1.
\]
If either test fails, the image measure is strictly smaller.

To see this, on the valuation-\(n\) shell write \(z=3^nv\) and divide the output by \(3^{3n}\). On \(v=a+3h\), the resulting map has constant term plus \(9\) times a series whose linear coefficient reduces to \(1+3^naR'(3^na)\) and whose higher coefficients vanish modulo \(3\). For \(n\ge1\), that linear coefficient is always a unit. At \(n=0\), the stated test decides whether the image fills its class modulo \(9\). A failed test confines it to a single class modulo \(27\). The images from the two signs are disjoint modulo \(3\), so the loss cannot be recovered by another branch. When both tests pass, summing the shell measures gives \((2/9)\sum_{n\ge0}3^{-3n}=3/13\).

For a sharp failure control, take
\[
G(z)=z^3+\frac34z^4+\frac35z^5.
\]
Its derivative is \(3z^2(z^2+z+1)\), and \(z^2+z+1\) has discriminant \(-3\), so \(0\) is the only critical point over \(\mathbb Z_3\). The \(+1\) test fails. Modulo \(27\), the exact image is \(\{0,1,5,14,23\}\), of size **5**, while the pure cube image has size **7**. In fact the \(+1\) disk fills its class modulo \(27\): after subtracting \(G(1)\) and dividing by \(27\), the map on \(z=1+3h\) reduces to \(h+h^3\), a permutation with unit derivative modulo 3. The \(-1\) disk fills its class modulo \(9\). Including the higher-valuation shells gives the exact image measure \(55/351\).

## Binary quadratic normal forms

For odd \(p\), a sufficiently small disk about a nondegenerate binary quadratic critical point admits a residue-preserving quadratic normal form. A **split unimodular** form hits every target in its scaled ball. An **anisotropic unimodular** form hits zero and every shell of even valuation. When the two quadratic coefficients have unequal valuations, the source lattice supplies additional restrictions. The exact counts below include that case.

### Local reduction

Write the map on a source disk \(x=a+p^r z\), \(z\in\mathbb Z_p^2\), as
\[
F(a+p^r z)=b+z^{\mathsf T}(A+B(z))z,
\]
where \(A\) is symmetric and invertible over \(\mathbb Q_p\), and \(B\) is symmetric with zero constant term. A sufficient uniform Taylor bound is
\[
A^{-1}B\in pM_2(\mathbb Z_p\langle z_1,z_2\rangle).
\]
Every convergent analytic expansion at a nondegenerate critical point satisfies this bound after shrinking the disk. After factoring two coordinate increments from each term of degree at least three, the remaining extra power of \(p^r\) eventually dominates the fixed inverse Hessian.

Take the matrix square root \(S=(1+A^{-1}B)^{1/2}\) by its convergent binomial series. The matrix \(A^{-1}B\) is self-adjoint relative to \(A\), so \(S^{\mathsf T}AS=A+B\). Hence \(w=S(z)z\) gives \(F=b+w^{\mathsf T}Aw\). Since \(S\equiv1\bmod p\) coefficientwise, \(w\) differs from \(z\) by \(p\) times an integral Lipschitz map. It is an isometry and a bijection at every residue level. An integral change of basis then gives
\[
F=b+p^s Q(X,Y),\qquad Q(X,Y)=uX^2+p^d vY^2,
\quad u,v\in\mathbb Z_p^\times,\quad d\ge0.
\]
For the diagonalization, choose a primitive vector of minimal quadratic valuation and clear the cross term integrally. If the minimum occurs only in the off-diagonal entry, the sum of the two basis vectors attains it because \(2\) is a unit.

### Exact counts at every finite level

Let \(N_m(t)\) count pairs modulo \(p^m\) with \(Q(X,Y)=t\bmod p^m\). For the three core forms, the counts are as follows. In the nonzero column, \(\rho=v_p(t)<m\).

| Core form | Nonzero target count | Zero target count |
|---|---:|---:|
| Split unimodular, equivalent to \(XY\) | \((\rho+1)(p-1)p^{m-1}\) | \(p^m+m(p-1)p^{m-1}\) |
| Anisotropic unimodular | \((p+1)p^{m-1}\) if \(\rho\) is even, otherwise \(0\) | \(p^{2\lfloor m/2\rfloor}\) |
| \(aX^2+pbY^2\), with \(a,b\) units | \(2p^m\) if the unit part lies in the square class of \(a\) for even \(\rho\), or \(b\) for odd \(\rho\); otherwise \(0\) | \(p^m\) |

For \(XY\), fix the valuation \(i\) of \(X\). For each eligible \(i<m\), the number of choices for \(X\) times the number for \(Y\) is \((p-1)p^{m-1}\). The zero fiber also contains the \(p^m\) pairs with \(X=0\).

For the anisotropic unimodular form, reduction modulo \(p\) is a unit multiple of the norm from \(\mathbb F_{p^2}\). Each nonzero target has \(p+1\) residue preimages, each with a unit partial derivative. Also, the valuation of the form is \(2\min(v_p(X),v_p(Y))\). Removing a common power \(p^n\) and restoring the free top digits gives the table. For \(aX^2+pbY^2\), the two term valuations have opposite parity, so the smaller determines the target’s valuation and unit class. After scaling, the variable in the smaller term has two simple choices for each choice of the other variable. At zero the required divisibilities are \(p^{\lceil m/2\rceil}\mid X\) and \(p^{\lfloor m/2\rfloor}\mid Y\).

For general \(d\), apply these reductions:

- If \(m\le d\), the count is \(p^m\) times the number of roots of \(uX^2=t\bmod p^m\).
- If \(m>d\) and \(\rho<d\), the count is \(2p^{m+n}\) when \(\rho=2n\) and \(p^{-\rho}t/u\) is a square unit. Otherwise it is zero. Indeed, for every \(Y\), the term \(p^dvY^2\) leaves that valuation and square class unchanged.
- If \(m>d\) and \(p^d\mid t\), put \(h=\lceil d/2\rceil\). Necessarily \(X=p^hX'\). Divide by \(p^d\), use the core \(p^{2h-d}uX'^2+vY^2\) at precision \(m-d\), and multiply its count by \(p^{2d-h}\) for the free top digits.

For the original source disk, assume \(s\ge r\), which can be arranged by shrinking. At precision \(p^k\) with \(k>s\), a target congruent to \(b\bmod p^s\) has \(p^{2(s-r)}N_{k-s}((t-b)/p^s)\) original source residues. At \(k\le s\), the entire disk reduces under \(F\) to \(b\bmod p^k\).

### Haar image and checks at \(p=11\)

The normalized core image measures are \(1\) for the split form, \(p/(p+1)\) for the anisotropic unimodular form, and \(1/2\) for the odd-gap core. For general \(d\), the uniform-target pass probability is
\[
p^{-s}\left(
\sum_{0\le 2n<d}\frac{p-1}{2p^{2n+1}}
+p^{-d}\mu_{\rm core}
\right).
\]
The finite counts give the full source pushforward as well. For \(Q\) on a uniform source, a target residue modulo \(p^m\) has mass \(N_m(t)/p^{2m}\).

At \(p=11\), the following counts are modulo \(121\):

| Form | \(t=1\) | \(t=11\) | \(t=0\) | Haar image measure |
|---|---:|---:|---:|---:|
| \(XY\) | 110 | 220 | 341 | \(1\) |
| \(X^2+Y^2\) | 132 | 0 | 121 | \(11/12\) |
| \(X^2+11Y^2\) | 242 | 242 | 121 | \(1/2\) |

As a check on the unequal-scale split case, \(X^2-11^2Y^2\) is split over \(\mathbb Q_{11}\). On \(\mathbb Z_{11}^2\) its image consists of square units and the entire ball \(121\mathbb Z_{11}\). Thus it has 56 image residues modulo 121 and Haar image measure \(56/121\). The square class of the form determines the core, while the integral source lattice determines which low-valuation targets reach that core.

## Ternary valuation-gap recurrence

Let \(p\) be odd and
\[
Q_d(x,y,z)=B(x,y)+p^d c z^2,
\qquad d\ge0,\quad c\in\mathbb Z_p^\times,
\]
where \(B\) is a unimodular binary form over \(\mathbb Z_p\). Write \(N_m^{(d)}(t)\) for the number of triples modulo \(p^m\) representing \(t\). **A gap \(d\ge2\) drops by two on the singular branch. A gap \(d=1\) stays at one after two digits are removed, with a different multiplicity.**

### Exact recurrence

Let \(\chi\) be the quadratic character modulo \(p\), with \(\chi(0)=0\). Put \(\epsilon=1\) if \(B\) is split modulo \(p\), and \(\epsilon=-1\) if it is anisotropic. The binary residue count is
\[
b(a)=
\begin{cases}
p-\epsilon,&a\ne0,\\
p+(p-1)\epsilon,&a=0.
\end{cases}
\]
For a split form this follows by counting \(xy=a\). For an anisotropic form it follows from the norm map on \(\mathbb F_{p^2}\).

Initialize \(N_0^{(d)}=1\). At level one,
\[
N_1^{(0)}(t)=p^2+p\epsilon\chi(t/c),
\qquad
N_1^{(d)}(t)=p\,b(t\bmod p)\quad(d\ge1).
\]
The first formula follows by summing \(b(t-cz^2)\) over \(z\bmod p\).

For \(m\ge2\), every regular solution modulo \(p\) contributes \(p^{2m-2}\) lifts to the specified target, since a unit partial derivative fixes one of the three new digits at each step. The number of regular solutions modulo \(p\) is
\[
R_d(t)=
\begin{cases}
N_1^{(0)}(t)-\mathbf1_{p\mid t},&d=0,\\
p\bigl(b(t\bmod p)-\mathbf1_{p\mid t}\bigr),&d\ge1.
\end{cases}
\]
Then \(N_m^{(d)}(t)=p^{2m-2}R_d(t)+S_m^{(d)}(t)\), with singular contribution

| Gap | Target condition | \(S_m^{(d)}(t)\) |
|---|---|---:|
| \(d=0\) | \(p^2\mid t\) | \(p^3N_{m-2}^{(0)}(t/p^2)\) |
| \(d\ge2\) | \(p^2\mid t\) | \(p^4N_{m-2}^{(d-2)}(t/p^2)\) |
| \(d=1\) | \(v_p(t)=1\) | \(\bigl(1+\chi(t/(pc))\bigr)p^{2m-1}\) |
| \(d=1\) | \(p^2\mid t\) | \(p^3N_{m-2}^{(1)}(t/p^2)\) |

All other singular contributions are zero. In the character row, \(t/(pc)\) is reduced modulo \(p\).

For \(d=0\), the singular branch has all three coordinates divisible by \(p\). Dividing the equation by \(p^2\) leaves one free top digit in each reduced coordinate, giving \(p^3\). For \(d\ge2\), only \(x,y\) must be divisible by \(p\). Dividing by \(p^2\) leaves one free digit in each of \(x/p,y/p\) and two in \(z\), giving \(p^4\).

For \(d=1\), first write \(x=pX,\ y=pY\). If \(v_p(t)=1\), division by \(p\) gives \(cz^2+pB(X,Y)=t/p\). Each \(X,Y\bmod p^{m-1}\) admits \(1+\chi(t/(pc))\) simple unit choices for \(z\bmod p^{m-1}\), each with one free top digit. If \(p^2\mid t\), the equation forces \(p\mid z\) as well. Dividing by \(p^2\) then recovers gap one with three free top digits.

### Literal checks at \(p=11\)

The first two rows count triples modulo \(121\).

| Form | \(t=1\) | \(t=11\) | \(t=22\) | \(t=0\) |
|---|---:|---:|---:|---:|
| \(xy+11z^2\) | 13,310 | 29,282 | 26,620 | 27,951 |
| \(x^2+y^2+11z^2\) | 15,972 | 2,662 | 0 | 1,331 |

For the second row at \(t=11\) or \(22\), reduction forces \(x,y\equiv0\bmod11\). The remaining test is \(z^2\equiv1\) or \(2\bmod11\), giving respectively \(2\cdot11^3\) or zero triples. For a gap-two check, take \(x^2+y^2+121z^2\equiv121\bmod1331\). Both \(x,y\) must be divisible by 11. After division by 121, the residual ternary equation has \(121-11=110\) solutions over \(\mathbb F_{11}\), each with \(11^4\) free top-digit choices. The exact count is **1,610,510**.

For normalized additive Haar measure on the target, a split binary core gives image measure \(1\). With an anisotropic binary core and even \(d\), the image consists of the even-valuation shells below \(d\) and the full ball \(p^d\mathbb Z_p\). With odd \(d\), it consists of zero, all even-valuation shells, and the odd-valuation shells starting at \(d\) whose unit part is in the square class of \(c\). Their measures are respectively
\[
\frac{p+p^{-d}}{p+1},
\qquad
\frac{p+\tfrac12 p^{1-d}}{p+1}.
\]
The finite source pushforward is given directly by \(N_m^{(d)}(t)/p^{3m}\).

Run `python3 -I -S -B verify.py` for independently enumerated cubic and binary cases and all ternary small-degree gap recurrences in the stated controls.
