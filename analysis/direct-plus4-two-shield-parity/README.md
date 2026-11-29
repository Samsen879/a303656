# Direct +4: rank-one incompatibility of two whole-conic shields

**Direct \(+4\) is impossible for every integral seed that retains the \(+9\) shield at 31, the \(+25\) shield at 179, and the original \(t(z)+32\) gate at 179.** The proof uses none of the current unshielded CRT rows at 23, 103, or 163. It also allows \(\lambda\) to have a pole at 31. Without the simultaneous gate requirements, there are genuine nonsquare Pell coefficients giving direct \(+4\), so the obstruction is specific to the retained conditions.

Here a shield means that the indicated \(t(Z)+e\) has no valuation-one point at that prime on the whole conic. This includes the stronger root-absence shields in the construction. The result concerns direct identities on \(Y^2=1+\lambda Z^2\). The argument does not classify identities on covers or isolated integer representations.

### Exact genus-one criterion

Let
\[
t(Z)=500Z^4+180Z^2,\qquad
\lambda=5-\sigma^2>0,
\qquad
v=\frac{-9+\sqrt{61}}{50}.
\]
For a nonzero integral seed \(a^2+b^2=1+5z^2\), these parameters are \(\sigma=b/z\) and \(\lambda=(a^2-1)/z^2\).

The square-class condition for direct \(+4\) is necessary. A simple zero with \(Z^2=v\) has residue field \(E=\mathbb Q(\sqrt{61})(\sqrt v)\) on the \(Z\)-line. That field lacks \(i\), since \(-v\) has nonsquare norm \(1/125\) from \(\mathbb Q(\sqrt{61})\). On the conic the zero stays unramified, with residue extension obtained by adjoining \(\sqrt{1+\lambda v}\). An odd-order zero of a Gaussian norm requires its residue field to contain \(i\). Therefore \(-(1+\lambda v)\) is square in \(E\). It is negative at one real embedding of \(\mathbb Q(\sqrt{61})\) because \(\lambda\le5\), so its square class there must be \(v\). This gives
\[
 -1/v-\lambda\in\mathbb Q(\sqrt{61})^{\times2}.
\]

Writing the square root as \(u+b\sqrt{61}\) gives \(ub=5/4\). With \(X=2u\) and \(V=2X\sigma\), the exact model is
\[
 V^2=X^4-70X^2+1525,\qquad
 \lambda=\frac{90-X^2-1525/X^2}{4},\qquad
 \sigma=\frac{V}{2X},\quad X\ne0.
\]
It is also sufficient, by the explicit identity
\[
 \boxed{t(Z)+4=\bigl((45-X^2)Z^2+2\bigr)^2+(2X ZY)^2,\qquad
 Y^2=1+\lambda Z^2.}
\]

Every point with positive nonsquare \(\lambda\) gives integral seeds. For \(X=m/n\) in lowest terms put \(q=2|m|n\), \(D=q^2\lambda\), and \(c=q\sigma\). Then \(D\) is a positive nonsquare integer and \(c\) is an integer. A positive Pell solution \(a^2-DW^2=1\) gives \(z=qW,\ b=cW\), with integer coordinates in the displayed \(+4\) identity since \(qX\) is integral.

### A rank-one restriction, with no generator assumption

The quartic maps to
\[
 E_1:\ y^2=x(x^2-70x+1525)
\]
by \((x,y)=(X^2,XV)\). Its required locus is exactly the points with \(x\ne0\) a rational square. This locus lies in the image of the 2-isogeny
\[
 \psi:E_2\longrightarrow E_1,\qquad E_2:\ y^2=x(x^2+35x-75).
\]
In the \(x\)-square-class maps, the two images are \(\{1,61\}\) for \(E_1\) and \(\{1,-3,5,-15\}\) for \(E_2\). Here are the exclusions:

- On \(E_1\), \(x\ge0\) and the only possible classes are \(1,5,61,305\). Class 5 would require \(N^2=5(U^4-14U^2W^2+61W^4)\) with \(U,W\) coprime. The bracket is nonzero modulo 5 for a primitive pair. Class 305 then fails by multiplication by the torsion class 61.
- On \(E_2\), the torsion class is \(-3\), and \(Q=(5,25)\) gives class 5. The only extra class needed to enlarge this subgroup would be \(-1\). Its equation \(N^2=-U^4+35U^2W^2+75W^4\) has no primitive residue pair modulo 8.

The two-isogeny index formula gives rank one. The torsion on \(E_2\) has order two by good reduction of orders 14 and 24 at 11 and 31. Consequently \(Q=mG+T\), for a free generator \(G\), has **odd** \(m\), since its square class 5 is outside the torsion image. The isogeny kills the torsion and sends \(Q\) to \(P=(25,100)\). [Cremona, *Elliptic Curve Algorithms*, rank via 2-isogeny](https://johncremona.github.io/book/fulltext/chapter3.pdf)

Modulo 31 and 179 the group orders of \(E_1\) are 24 and 184, and \(P\) has orders 6 and 92. Since \(m\) is odd, \(\psi(G)\) has the same 2-part of its order as \(P\) in each reduction. The odd parts of the group orders are 3 and 23, respectively, so \(\psi(G)\) has exact orders **6 and 92** there. In particular, every rational square-\(x\) point can be written as \([n]\psi(G)\), with these two simultaneous order constraints.

### The shielding conditions force opposite parity

At both 31 and 179 the tested roots of \(t(Z)+9\) or \(t(Z)+25\) are simple. A nonzero square value of \(1+\lambda Z^2\bmod p\) at such a root gives an exact valuation-one point by a one-digit variation of \(Z\) and a square-root lift of \(Y\).

- **At 31**, a positive valuation of \(\lambda\) gives such a point for \(+9\). If \(\lambda\) is a unit, the shield, \(5-\lambda=\sigma^2\), and the necessary square norm \(\lambda^2-45\lambda+125\) leave only \(\lambda\equiv20\bmod31\). The square-\(x\) points for that residue are \((14,\pm12)\), whose multiples by 6 are \((18,0)\), contradicting the order bound. Thus a shielded direct \(+4\) would require \(v_{31}(\lambda)<0\). Its elliptic \(x\) must have a pole: unit \(x\) would give integral \(\lambda\), and positive valuation of square \(x\) would make \(x^2-70x+1525\) a square unit with nonsquare residue \(1525\bmod31\). The elliptic point consequently reduces to the identity, forcing \(n\) even.
- **At 179**, the retained \(t(z)+32\) gate forces \(z^2\equiv39\bmod179\). In particular \(z\) is a unit, so \(\lambda=(a^2-1)/z^2\) is integral there. Positive valuation of \(\lambda\) would defeat the \(+25\) shield, so it must be a unit. Now \(-1/v\) has split residues 84 and 140. Requiring both \(84-\lambda\) and \(140-\lambda\) square, together with the \(+25\) shield and the seed square conditions, leaves only \(\lambda\equiv142\bmod179\). Since 1525 is a unit at 179, the formula for integral \(\lambda\) forces \(x\) to be a unit. Its square-\(x\) points are \((14,\pm23),(45,\pm10)\). Each has nonzero multiple by 46, so \(n\) must be odd.

The finite filters even allow zero in the square tests at the shield roots. The parity conflict therefore excludes direct \(+4\) under these two shields and the named 179 gate alone, independently of the other 46 gates and \(e=73\).

The positive control \([4]P\) gives \(X=17839/3276\) and
\[
(q,D,c)=(116881128,\ 30457781652923999,\ 194546161).
\]
It generates genuine integral seeds with direct \(+4\) by the Pell construction above, outside the simultaneous shield requirements. A second control \([24]P\) gives positive nonsquare \(\lambda\) with \(v_{31}(\lambda)=-2\) and \(\lambda\equiv23\bmod179\). This confirms that the pole case at 31 can occur and needs the second prime.

Run `python verify.py` for the exact residue filters, reduction orders and positive controls. The shields prohibit valuation one at every local point; an individual Pell orbit can be smaller, and this theorem does not show it must meet those points.
