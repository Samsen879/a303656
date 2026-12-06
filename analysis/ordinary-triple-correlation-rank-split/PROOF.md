# Three distinct shifts in the ordinary canonical two-square correlation

Let \(r(k)\) count integer pairs \(0\le x\le y\) of squared norm \(k\), including \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Each original exponent label \(\lambda=(c,d)\), with \(c,d\ge0\), has numerical shift \(3^c+5^d\). Write \(s<u<t\) for the sorted shifts of an ordered triple whose numerical shifts are all distinct. Sorting in the formulas simply selects a base for counting; the original label triples retain their ordering and multiplicity. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

The triple correlation is
\[
 \sum_{L<n\le U}r(n-s)r(n-u)r(n-t).
\]
All cuts in the proof are exact for real \(L\le U\), including \((0,X]\), \((X,2X]\), and the atom \(n=t\). There are two reusable sectors. The rank-one sector admits an exact line count and a uniform \(O_\epsilon((1+\sqrt{(U-t)_+})(t-s)^\epsilon)\) bound. A rank-two sector with determinant at most \(B\) admits a bound \(O(B((t-s)^2+B\sqrt{(U-t)_++t-s}))\). The general rank-two count reduces to a single quadratic congruence in short translated intervals, as detailed below.

## Two determinant equations with a common base

Choose \(V,U_1,U_2\) canonical, with squared norms \(n-t,n-u,n-s\), respectively. Put
\[
 h_1=t-u,\quad h_2=t-s,\quad D_i=U_i-V,\quad S_i=U_i+V=2V+D_i.
\]
For \(J(x,y)=(-y,x)\), the two integer determinant equations are
\[
 \det(D_i,JS_i)=h_i\quad(i=1,2),\qquad
 S_1-D_1=S_2-D_2=2V.
\]
Equivalently,
\[
 2V\cdot D_i=h_i-\|D_i\|^2 .
\]
Conversely, integral \(V,D_1,D_2\) satisfying these last equations recover the original tuple if all \(V,V+D_1,V+D_2\) lie in the canonical wedge. The exact available norm interval is
\[
 \max(0,\lfloor L\rfloor-t+1)\ \le\ \|V\|^2\ \le\ \lfloor U\rfloor-t.
\]
In particular its lower end can be zero. The two vectors \(D_i\) are nonzero and distinct because \(h_i>0\) and unequal. Their determinant \(\Delta=\det(D_1,D_2)\) separates rank one from rank two.

## Rank one: an exact divisor and line count

Normalize the primitive direction \(w\) of the differences by placing its first nonzero coordinate positive. Then \(D_i=m_i w\) for distinct nonzero signed integers \(m_i\). Write \(A=\|w\|^2\) and \(b=2V\cdot w\). The gap equations give
\[
 m_i\mid h_i,\qquad
 A=\frac{h_2/m_2-h_1/m_1}{m_2-m_1},\qquad
 b=h_1/m_1-m_1A.
\]
Retain each signed divisor choice with \(A\) a positive integer and \(b\) even, and each normalized primitive representation of \(A\). Pick a Bézout vector \(u_w\) with \(u_w\cdot w=1\), and set \(V_0=(b/2)u_w\). Every possible base lies on the integral line
\[
 V=V_0+zJw,\qquad z\in\mathbb Z .
\]
The canonical inequalities for the three vectors are linear inequalities in \(z\) and give an interval. For exact norm cuts use
\[
 A\|V\|^2=(b/2)^2+\bigl(\det(w,V_0)+Az\bigr)^2.
\]
Thus the two integer norm bounds cut at most two more intervals, resolved by integer square roots and ceiling or floor division. Each surviving \(z\) is one canonical triple, and the normalized direction and signed multiples are unique. This is a bijective count, including vectors on the axes or diagonal.

Since \(A\le h_1+h_2\), the number of admissible directions for each divisor choice is at most \(4\tau(A)\), by factorization of an integer norm in the Euclidean ring \(\mathbb Z[i]\). The number of base points on one line in the upper ball of radius \(\sqrt Y\), \(Y=(U-t)_+\), is at most \(1+2\sqrt{Y/A}\), since the step has length \(\sqrt A\). Divisor bounds give a uniform rank-one estimate
\[
 R_1(L,U;s,u,t)\ll_\epsilon(1+\sqrt Y)\,(t-s)^\epsilon.
\]
For example the elementary bound \(\tau(n)\ll_\eta n^\eta\) follows by absorbing finitely many small prime factors and bounding \(e+1\le p^{\eta e}\) at the remaining primes; choose \(\eta\) small enough to absorb all three divisor counts. For either original window, \(W=\lfloor U\rfloor-\lfloor L\rfloor\asymp U\). Summing the rank-one bound over the \(O(N^3)\) ordered triples of labels available at the upper cut gives \(o(WN^3)\), with all repeat labels retained as long as the three numerical shifts are distinct.

There is also an exact leading coefficient for this sector at fixed gaps. The canonical intersection of any one line with the wedge constraints is either bounded or unbounded in at most one direction, since \(Jw\) and \(-Jw\) cannot both belong to the wedge. A line with an unbounded ray contributes
\[
 \frac{\sqrt{(U-t)_+}-\sqrt{(L-t)_+}}{\sqrt A}+O_{h_1,h_2}(1).
\]
This follows by solving the quadratic upper cut along the ray and subtracting the lower cut. A bounded line costs \(O_{h_1,h_2}(1)\). Summing \(A^{-1/2}\) over the admissible unbounded lines gives the rank-one coefficient. Its \(\sqrt U\) scale is attained for the native shifts \(2,8,10\) with labels \((0,0),(1,1),(2,0)\). For every \(k\ge2\), take \(V=(k,k),\ U_1=(k-1,k+1),\ U_2=(k-2,k+2)\). Their squared norm increments are \(2,8\), and \(n=10+2k^2\). In particular there is a rank-one triple at \(n=28\). In this example the signed divisors give only \(m_1=\pm1,\ m_2=\pm2,\ A=2,\ b=0\). The direction \((1,1)\) contributes just the atom \(n=10\) with \(V=0\); the direction \((1,-1)\) contributes exactly the displayed ray. Thus the rank-one coefficient is \(1/\sqrt2\) in the square-root cut length.

## A uniform rank-two bound at small determinant

Let \(H=t-s\), assume \(U\ge t\), and set \(T=\sqrt{(U-t)+H}\). Every vector of an actual triple has length at most \(T\). Rebase temporarily at an endpoint of its longest side, called \(D_1\). The two norm gaps after rebasing have absolute values at most \(H\), and \(|\Delta|\) stays the same. Denote the side lengths by \(a=\|D_1\|,\ b=\|D_2\|,\ c=\|D_2-D_1\|\), with \(a\) longest. The circumcenter \(C\) of \(0,D_1,D_2\) solves \(2C\cdot D_i=\|D_i\|^2\). Its radius is \(abc/(2|\Delta|)\), since the area is \(|\Delta|/2\). The gap equations and Cramer's rule give
\[
 2|\Delta|\,\|C+V\|\le H(a+b),\qquad
 abc\le 2|\Delta| T+H(a+b).
\]
At least one of \(b,c\) is at least \(a/2\) by the triangle inequality, and the other is at least one because the vertices are distinct integer vectors. Thus \(a^2\le4|\Delta|T+4Ha\). For \(0<|\Delta|\le B\), all sides are bounded by both \(2T\) and \(4H+2\sqrt{BT}\).

For completeness, at a fixed nonzero determinant \(\delta\), the number of integer pairs \(D_1,D_2\) of lengths at most \(R\) with that determinant is \(O(R^2\sigma_{-1}(|\delta|))\), where \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). Write \(D_1=g w\) with \(g>0\) and \(w\) primitive, so \(g\mid\delta\). For each such \(w\), the equation \(\det(w,D_2)=\delta/g\) is a line of step \(w\) and gives \(O(1+R/\|w\|)\) choices of \(D_2\). Summing over \(0<\|w\|\le R/g\) gives \(O((R/g)^2+R^2/g)\) by dyadic shells, and summing over \(g\) gives the bound. For each such pair of differences there is at most one base vector from the gap equations. There are only finitely many rebasings and orderings to account for. Finally \(\sum_{d\le B}\sigma_{-1}(d)\le B\sum_{g\ge1}g^{-2}\). It follows that
\[
 R_{2,\ |\Delta|\le B}\ll B\min(T^2,H^2+BT).
\]
For example, if \(H\le U^\alpha\), \(B\le U^\beta\) with \(2\alpha+\beta<1\) and \(2\beta+1/2<1\), this sector contributes \(o(WN^3)\) on either original window after summing over the applicable label triples. At fixed gaps and fixed determinant cutoff it is \(O(\sqrt U)\).

## Exact rank-two congruence and the remaining estimate

For the original base at \(t\), write \(D_1=g w\) with \(g>0\) and \(w\) primitive. Then \(g\mid h_1\), and
\[
 u_0=V\cdot w=(h_1/g-g\|w\|^2)/2
\]
must be integral. Choose a Bézout companion \(q\) with \(\det(w,q)=1\). Every \(D_2\) is uniquely \(a w+b q\) for integers \(a,b\), with \(b=\Delta/g\ne0\). The exact remaining congruence is
\[
 \|a w+bq\|^2+2a u_0\equiv h_2\pmod{2|b|}.
\]
Given a root, define \(z=(h_2-\|a w+bq\|^2-2a u_0)/(2b)\). The base is the unique integral \(V\) with \(V\cdot w=u_0,\ V\cdot q=z\), because the dot-coordinate matrix is unimodular. The canonical and norm-cut checks still apply. This is equivalent to the two Cramer divisibilities
\[
 \begin{split}
 2\Delta&\mid (h_1-\|D_1\|^2)(D_2)_y-(h_2-\|D_2\|^2)(D_1)_y,\\
 2\Delta&\mid (D_1)_x(h_2-\|D_2\|^2)-(D_2)_x(h_1-\|D_1\|^2).
 \end{split}
\]
The replay compares the congruence and Cramer tests on the full finite difference boxes.

A generic triple main term by this route would require an averaged count of the roots of this quadratic in the translated \(a\)-intervals imposed by the three wedges and the physical cut, with the averaging over \(g\mid h_1\), primitive \(w\), and nonzero \(b\). The coefficient of \(a\) and the other arithmetic data depend on the same pivot \(w\). For \(\|w\|\asymp T,\ |b|\asymp T^2\), even the relaxed constraint \(\|a w+bq\|\le2T\) gives an \(a\)-interval of length \(O(1)\) against modulus \(2|b|\asymp T^2\). The canonical inequalities are quadratic in \(a\) after substitution, and the norm cuts are quartic, so each real admissible set is a bounded number of intervals. The usual complete-period decomposition incurs an error bounded per pivot pair by a constant times the number of complete-period roots. Even a constant bound per pair leaves an error budget over up to \(O(T^4)\) pivot pairs in this sector, which gives no saving on the correlation's \(U\) scale. The low-determinant estimate above bypasses those pairs. It does not supply the needed translated-root discrepancy in the large-determinant sector.

## Native controls and label multiplicities

At \(X=107/4\), the two integer windows are \((0,26]\) and \((26,53]\). For native shifts \(2,6,8\), with labels \((0,0),(0,1),(1,1)\), there is one rank-two triple in each window, both with \(|\Delta|=2\). At shifts \(8,26,28\), the atom \(n=28\) has \(V=(0,0), U_1=(1,1), U_2=(2,4)\) and \(\Delta=2\). It occurs separately for \((1,2)\) and \((3,0)\) at \(28\), and survives exactly when the cut includes \(28\).

Two controls rule out using a product of the separate pair data. On \((26,53]\), the shifts \(2,4,8\) have positive exact canonical pair counts \(2,3,7\) in lexicographic pair order, and zero triples. There is also a local obstruction at the split prime for the native shifts \(2,6,8\). They are distinct mod \(5\). At \(Q=5^e\), set \(f_Q(k)=\#\{(x,y)\bmod Q:x^2+y^2=k\}/Q\). Since \(-1\) has a square root mod \(Q\), via lifting its root mod \(5\), the factorization into two linear coordinates gives \(f_Q(k)=4/5\) for units \(k\). On \(k\equiv0\bmod5\), its mean is \(9/5\), since all nine mod-\(5\) vectors of zero norm lift uniformly as vectors. At most one of the shifted norms is \(0\bmod5\) for any fixed residue. Consequently every pair has local normalized mass \(24/25\), while the triple has mass
\[
 \frac{3(9/5)(4/5)^2+2(4/5)^3}{5}=\frac{112}{125}
\]
at every depth. This is different from both the square and cube of \(24/25\).

Finally, if \(M_s\) is the number of original labels of shift \(s\), the exact expansion of the cube of the ordinary witness count at \(n\) has three parts:
\[
\begin{aligned}
 &6\sum_{s<u<t}M_sM_uM_t r(n-s)r(n-u)r(n-t),\\
 &3\sum_{s\ne t}M_s^2M_t r(n-s)^2r(n-t),\\
 &\sum_s M_s^3r(n-s)^3.
\end{aligned}
\]
The repeated-shift parts have different correlations and are separate from the rank split. At \(n=28\), the all-equal term from shift \(28\) is \(2^3=8\). The distinct-numerical-shift atom for \(8,26,28\) contributes \(6\cdot2=12\) after restoring original labels and order.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The standard-library replay compares direct canonical enumeration, the rank-one line count, and the rank-two congruence on both physical cuts. It also checks the labelled cubes, exact zero atoms, the unbounded native rank-one ray, and the finite and lifted local pair-product counterexamples.
