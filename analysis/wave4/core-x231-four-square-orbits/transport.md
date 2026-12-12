# Exact transport on the four-square sphere

Write $L=\mathbb Z[1,i,j,k]$ for the Lipschitz order in Hamilton's quaternions, with $i^2=j^2=k^2=ijk=-1$, and $\mathcal H=L\cup((1+i+j+k)/2+L)$ for the Hurwitz order. Norm $N(z)=z\bar z$ is squared Euclidean length, multiplicative and integral on $\mathcal H$. Its covolume as a lattice is $1/2$.

## Odd local calculation

Modulo any odd prime power $p^e$, both orders identify with the full two by two matrix ring over $\mathbb Z/p^e$. Send $i,j$ respectively to

$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\begin{pmatrix}a&b\\ b&-a\end{pmatrix},
\qquad a^2+b^2=-1 .
$$

Modulo $p$, the squares and minus one minus the squares intersect by cardinality. Lift one nonzero coordinate one digit at a time. The images of $1,i,j,ij$ form a basis modulo $p$ and hence modulo $p^e$. Conjugation becomes adjugation and norm becomes determinant.

Take integral $x,y$ of the same positive norm $n$. Divide both by the gcd of their contents and rename the reduced vectors and norm $x,y,n$. No prime now divides both vectors. Write $m$ for the odd part of $n$. In either lattice $\mathcal O=L$ or $\mathcal H$, the lattice

$$
\Lambda=\{v\in\mathcal O:y v\bar x\in m\mathcal O\}
$$

has index exactly $m$. Indeed for $p^e\parallel m$, at least one outside matrix has a unit entry. By invertible row and column operations its diagonal form has valuations $0,e$ (valuation $e$ denotes zero modulo $p^e$). For the other matrix lift the model to arbitrary precision by the same digit argument. Pivot on an entry of smallest valuation $a$ and clear its row and column, which is possible since it divides all the entries over the $p$-adic integers. The determinant has valuation $e$, so the diagonal valuations are $a,e-a$, with $0\le a\le e/2$. The inner changes of basis act bijectively on $v$. In diagonal form the two constraints have indices $p^{e-a}$ and $p^a$, with the other two entries free. Multiply over the odd primes. This calculation includes imprimitive vectors on either side.

## A move with denominator at most the radius

Since at least one vector is primitive at 2, $n=2^e m$ with $e\le2$. Indeed a sum of four squares divisible by 8 has all coordinates even. We will choose $0\ne v\in\Lambda$, set $u=yv\bar x/n$ and use

$$
g(z)=u z\bar v/N(v).
$$

Here $N(u)=N(v)$, and $u x=y v$ gives $g(x)=y$ exactly. The lattice estimate proved below gives $N(v)\le\sqrt{2\,\mathrm{covol}(\Lambda)}$.

* If $e=0$, use $\mathcal H$. Then $u,v\in\mathcal H$ and $N(v)\le\sqrt m$. For $z\in L$ we have $v(\bar x z)\bar v\in L$. To see this, conjugation with the norm factor $w\mapsto v w\bar v$ sends 1 to $N(v)$, and its three imaginary columns have entries of the forms $v_0^2+v_i^2-v_j^2-v_k^2$ and $2(v_i v_j\pm v_0v_k)$ with distinct imaginary indices. These are integral also for half-integral $v$ by odd squares modulo 8. Thus $u z\bar v=y(v(\bar x z)\bar v)/m$ has odd denominator and belongs to $\mathcal H$, hence lies in $L$. So $D(g)\mid N(v)$.
* If $e=1$, use $L$ and first permute the two vectors separately to put their two odd entries in the first two positions. Undo the output permutation and incorporate the input permutation in the move. In $L/2L$ multiplication is commutative and $y\equiv x$, so $yv\bar x\equiv vN(x)=0$. Together with the odd constraints this gives $u\in L$. Now $D(g)\mid N(v)$ and $N(v)\le\sqrt{2m}$.
* If $e=2$, both $x/2$ and $y/2$ belong to $\mathcal H$, since each vector is all odd or all even. Use $\mathcal H$. Then $(y/2)v(\bar x/2)$ belongs to $m\mathcal H$ by the odd constraints, as 4 is invertible modulo $m$. Hence $u\in\mathcal H$, $D(g)\mid 2N(v)$ and $2N(v)\le2\sqrt m$.

In each case $D(g)\le\sqrt n$ in the reduced problem. Rescaling proves the bound with the common content removed. The construction is finite given both endpoints, since one can test the lattice in the stated closed ball.

## Spin factors and actual prime steps

Every rational orthogonal map has the form

$$
g(z)=U z^* \bar V/M,\qquad U,V\in L\ \text{primitive},\qquad
M^2=N(U)N(V),\quad M>0 ,
$$

where $z^*$ is $z$ or $\bar z$. First absorb a possible conjugation to get positive orientation. Multiply on the left by $g(1)^{-1}$ to fix 1. On the imaginary space the resulting rational rotation is an even product of rational reflections. In fact one can match the basis vectors successively by reflecting in the difference of the current and desired unit vectors, skipping equal pairs. Each such reflection with pure normal $w$ acts on that space by $z\mapsto -wzw^{-1}$. Paired signs cancel. Clearing the quaternion factors separately and removing their contents gives the formula. The normalizing scalar is rational by any nonzero matrix entry, so $M$ is an integer.

Put $d=D(g)$. Then $d\mid M\mid 4d$. To verify the second divisibility, the sixteen integral matrices for $z\mapsto e_i z\bar e_j$ in the quaternion basis are orthogonal in the entrywise dot product, each of squared length 4, by the multiplication table. Pairing with $d g$ after removing conjugation shows $M\mid 4d U_i V_j$ for every $i,j$. Primitivity gives the claim. Also $4\nmid d$, since a column of $dg$ then has squared length divisible by 8 and every column is even.

Suppose $x$ and $gx$ are integral. Apply any initial conjugation for free. Pick any odd $p\mid d$. Choose $a,b\ge0$ with $a+b=2$, $p^a\mid N(U)$ and $p^b\mid N(V)$. Take $a=b=1$ if both norms are divisible by $p$, and assign exponent 2 to the divisible side otherwise. By [X50](../CORE_X50_TWO_SIDED_ODD_NORM_DIVISION.md), write

$$
U=U_2 U_1,\quad V=V_2 V_1,\qquad N(U_1)=p^a,\quad N(V_1)=p^b .
$$

This right division is available even for repeated factors. For clarity, one norm-$p$ extraction follows by taking a line containing the column image of the quaternion modulo $p$. Its preimage condition defines a right ideal of index $p^2$ in $\mathcal H$. A generator has norm $p$ and may be made integral as explained in [the counting proof](counting.md). The quotient has odd denominator in $\mathcal H$, so is integral. This extracts a left factor, and conjugation gives right extraction.

Modulo $p$, $U$ and $V$ are nonzero matrices. We have $\ker U_1=\ker U$ and $\operatorname{im}\bar V_1=\operatorname{im}\bar V$. For a positive extracted exponent this follows by inclusion and rank one. For exponent zero the choice of $a,b$ ensures both corresponding matrices are invertible. Since $U x\bar V=0$ modulo $p$, they imply $U_1 x\bar V_1=0$ there. Consequently

$$
x_1=U_1 x\bar V_1/p\in L,\qquad gx=U_2 x_1\bar V_2/(M/p).
$$

The remaining factors are primitive because any common coordinate divisor would divide the original factor. The first map has reduced denominator $p$, since the $p$-valuation of $d$ equals that of $M$ and the second map has denominator dividing $M/p$. Iterate on the remaining map and actual integral point. Once the odd part has been exhausted the remainder has denominator 1 or 2. Its denominator is even exactly when $d$ is even, by composing in either direction with the odd-denominator maps and their transposes. A denominator-one orthogonal map is a signed permutation. The product of the reduced prime costs is therefore $d$. In the other direction the denominator of a composite divides the product of the denominators, proving equality of the balls.

## The lattice constant

For completeness let $\gamma_r$ be the supremum of shortest squared length divided by covolume to the power $2/r$ in rank $r$. It is finite by taking a cube of volume exceeding the covolume and subtracting two points equal modulo the lattice, as seen by integrating the translate count over a fundamental domain.

First $\gamma_3\le 2^{1/3}$. Choose the shortest first vector, then shortest second and third vectors successively among extensions to part or all of a basis. Normalize squared lengths to $1,B,C$ with $1\le B\le C$. By changing signs the three off-diagonal inner products in positions $12,13,23$ are $x/2,y/2,\pm Bz/2$ with $0\le x,y,z\le1$ by adding or subtracting earlier vectors. For the negative sign, replacing the third vector by the third minus the first plus the second gives $x+y+Bz\le1+B$. The Gram determinant increases with $C$. At $C=B$ it is

$$
B^2-\frac B4\left(x^2+y^2+Bz^2\mp xyz\right).
$$

For the minus sign inside the parentheses the bracket is at most $1+B$ by separate convexity and the cube vertices. For the plus sign its Hessian is diagonally dominant with positive diagonal, hence it is convex on the cube. The extra plane cuts off only the vertex $(1,1,1)$, with new intersection on the vertical edge at $(1,1,1-1/B)$ and the other two intersections already cube vertices. The bound $1+B$ holds at all remaining vertices and at this new one. Thus the determinant is at least $1/2$.

Now take a rank-four lattice of covolume $V$ and a shortest nonzero dual vector of length $\ell$. Its perpendicular sublattice has rank three and covolume $\ell V$, because the primitive dual vector gives parallel layers spaced $1/\ell$ apart. The original shortest squared length is at most $\gamma_3(\ell V)^{2/3}$, while $\ell^2\le\gamma_4 V^{-1/2}$. Taking suprema gives $\gamma_4\le\gamma_3\gamma_4^{1/3}$ and hence $\gamma_4\le\sqrt2$ as used above.
