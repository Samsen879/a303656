# Exclude genus five in the literal degree-(3,4) rational-coordinate comparison

This is a follow-up to [#2479](https://github.com/Samsen879/a303656/pull/2479), which verifies the original cubic, twist and genus-one/two/four exclusions. The result is about identities of rational functions over Q; it does not decide isolated rational w1 points. Use both static checkers below.

### The fiber product

The common branch support has twelve simple points. The three cubic-coordinate poles map to the three finite cubic labels of the quartic coordinate, once each. Among the other nine points, the simultaneous \(S_3\) counts are either diagonal only or the full grid. Nine diagonal points would exceed the degree-seven bound on the numerator of \(x-z\). Thus the image contains the full four-by-three grid.

Since the coordinate degrees are coprime, the coordinates generate the rational parameter field. The grid gives the image equation
\[
f(Z)H(X)+f(X)K(Z)=0,\qquad \deg H\le4,\quad \deg K\le2.
\]
The binary \(H\) records the images of the even quartic poles with multiplicity, so it is a scalar times a quadratic square. Under the square-\(K\) hypothesis the equation becomes
\[
\phi(x)=\psi(z),\qquad
\phi(X)=\gamma f(X)/h(X)^2,\qquad
\psi(Z)=f(Z)/k(Z)^2,
\]
of degrees four and three. The literal comparison gives \([\gamma]=[D]\), with \(D\equiv24\cdot29\bmod29^2\). The zero fiber of \(\phi\) is unramified and consists of the rational point at infinity and the literal irreducible cubic.

The normalized fiber product is the parameter line. If the local degrees of \(\phi,\psi\) above a common value are \(m,e\), the local equation \(s^m=t^e\) has \(\gcd(m,e)\) normalized branches. Their total ramification in the projection to \(X\) is \(e-\gcd(m,e)\). The degree-three projection has total ramification four.

### Ramification forces two arithmetic contradictions

**If \(k\) is constant in affine coordinates**, \(\psi\) is a cubic polynomial. Its two finite critical values are distinct and conjugate, since \(-u/3\) is nonsquare at 29. A quadruple pole of \(\phi\) would contribute two to the degree-three projection at infinity. The conjugate finite values contribute equal even numbers, so their sum cannot supply the other two. Thus the infinity partition of \(\phi\) is \(2+2\), contributing all four. The finite critical fibers of \(\phi\) must then be wholly even. Their ramification costs, together with the cost at infinity, exhaust the total of six. All three branch partitions are \(2+2\).

**If \(k\) has a finite root \(c\)**, the finite derivative numerator of \(f(Z)/(Z-c)^2\), away from the pole, is
\[
P_c(Z)=Z^3-3cZ^2-uZ-cu-2v.
\]
A repeated root \(r\) would be rational and nonzero. Eliminating \(c\) from \(P_c(r)=P_c'(r)=0\) gives
\[
3r^4+6ur^2+12vr-u^2=0.
\]
This polynomial has no projective root modulo 29. Hence \(\psi\) has four simple critical points, including the double pole. Their values are distinct because a cubic fiber cannot contain two double points.

At each of the four critical values let \(o\) count the odd parts of the \(\phi\)-fiber. The projection calculation gives \(\sum o=4\). The ramification cost of each fiber is at least \((4-o)/2\), with equality exactly when all parts are 1 or 2. The sum of these lower bounds is six, the full cost of \(\phi\). Thus the branch permutations of \(\phi\) are either three double transpositions, or two double transpositions and two transpositions.

Both patterns conflict with the zero fiber:

- **Three double transpositions.** The transitive geometric monodromy is the Klein four group. The rational branch value at infinity distinguishes an inertia subgroup of order two, independent of the point above infinity because the group is abelian. Its nonidentity deck transformation therefore descends to \(\mathbf Q\). It would fix the unique rational point in the unramified zero fiber. A nonidentity deck transformation cannot fix such a point.
- **Two double transpositions and two transpositions.** Act on the three partitions of four sheets into pairs. The double transpositions act trivially. The two remaining permutations have the same image by the product-one relation, so geometric monodromy has image of order two on the partitions. Arithmetic monodromy normalizes this image and fixes its unique fixed partition. Specializing to the unramified zero fiber gives a rational pairing of its four points. The rational point would need a rational partner among the three roots of the irreducible cubic. [Finite étale fibers and Galois action](https://stacks.math.columbia.edu/tag/0BQ8)


### Complementary geometrically nonsquare case

The same degree identity (3\deg\phi=4\deg\psi) and the bounds (\deg\phi\le4,\deg\psi\le3) force ((\deg\phi,\deg\psi)=(4,3)), so there is no common-factor cancellation in the indicated denominators.

## Function field and ramification

Keep the exact four-by-three grid, the quartic coordinate’s two double poles, and its degree-two intermediate field. The grid gives
\[
f(Z)H(X)+f(X)K(Z)=0,\qquad H=A h^2,
\]
where \(h\) is a binary quadratic and \(K\) is a geometrically nonsquare binary quadratic. The literal comparison retains the tower
\[
\mathbf Q(z)\subset
\mathbf Q\!\left(z,\sqrt{(-D/A)K(z)}\right)\subset\mathbf Q(t),
\]
with both successive degrees two.

Set \(\phi=f/H\) and \(\psi=-f/K\), of degrees four and three. Since the coordinates generate \(\mathbf Q(t)\) by coprimality of their degrees, the normalized fiber product of \(\phi,\psi\) is the parameter line. At local degrees \(m,e\) over a shared value, the equation is locally \(s^m=t^e\) over an algebraic closure. The total contribution to ramification in the projection to \(X\) is \(e-\gcd(m,e)\). Thus that projection has total ramification four, while \(\phi\) has total ramification six. [Tame ramification under base change](https://stacks.math.columbia.edu/tag/0EXT)

### Affine linear \(K\)

The pole at \(Z=\infty\) has local degree two for \(\psi\). If \(\phi\) had pole partition \(2+2\), the local rule would give four **simple** poles for \(z\). Thus \(\phi\) has a quadruple pole, and the same rule gives the required two double poles for \(z\).

The quadruple pole uses three units of \(\phi\)-ramification and contributes zero to the projection to \(X\). The remaining profile is forced:

- With no triple ramification of \(\psi\), its three finite transposition values would require at least \((12-4)/2=4\) units of \(\phi\)-ramification, when only three remain.
- With one triple value and one finite transposition value, the only partitions meeting both budgets are \((3,1)\) and \((2,1,1)\), respectively. The inline replay checks the five partitions of four.

The quadruple pole \(r\) is rational and finite. Thus \(\phi\) is proportional to \(f(X)/(X-r)^4\). Its unique triple critical point \(y\) is also finite and rational. The derivative numerator is
\[
-X^3-3rX^2-3uX-ur-4v.
\]
A double root \(y\ne0\) gives \(r=-(y^2+u)/(2y)\), then
\[
(y^2-u)^2=8vy.
\]
The literal data give \(u\equiv22\bmod29\) and \(v\equiv8\cdot29\bmod29^2\). The equation is monic in \(y\), so \(y\) is 29-adically integral. Reduction forces \(y^2\equiv u\), making \(y\) a unit. The left side then has valuation at least two, and the right side has valuation one.

### Affine quadratic \(K\)

The intermediate double cover is unramified above infinity, and \(z\) has two double poles. Since \(\psi\) has three simple poles, the pole partition of \(\phi\) is also \(2+2\).

Only four units of \(\phi\)-ramification remain over finite values. Four transposition values of \(\psi\) would require at least six. One triple and two transpositions would require at least five: the triple contributes at least two to the projection and costs at least two, leaving total odd count at most two across the two transposition values. Hence \(\psi\) has two triple values. Both corresponding \(\phi\)-fibers must be \((3,1)\).

Write the monic denominator factor as \(h=X^2+BX+C\). The two triple critical points force
\[
\begin{aligned}
f'h-2fh'
&=-X^4+BX^3+(3C-3u)X^2+(-Bu-4v)X+(uC-2Bv)\\
&=-(X^2+rX+s)^2 .
\end{aligned}
\]
Coefficient comparison gives \(r=-B/2\), \(B\ne0\), \(s=-u-4v/B\), and \(C=u-(B^2/4+2s)/3\). The constant coefficient yields
\[
-uB^4-24vB^3+32u^2B^2+128uvB+192v^2=0.
\]
Since \(u\) is a unit, \(B\) is 29-adically integral. Reduction gives \(B^2(B^2-32u)=0\), and \(32u\equiv8\) is nonsquare. If \(v_{29}(B)>1\), the constant term is the unique term of minimum valuation two. If \(B=29b\) and \(v=29v_1\), dividing by \(32\cdot29^2\) gives
\[
(ub+2v_1)^2+2v_1^2=0\pmod{29}.
\]
This is impossible because \(v_1\) is a unit and \(-2\) is nonsquare.


`python3 -B verify_square_K.py` and `python3 -B verify_nonsquare_K.py` replay the actual prime-29 conditions and finite ramification controls. Both independently printed PASS. These combine with #2479 to exclude all degrees (3,4) in this literal function-field family only.
