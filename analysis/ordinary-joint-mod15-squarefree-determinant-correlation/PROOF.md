# Joint mod-15 determinant theorem for ordinary two-square pairs

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+h\) be integer shifts with \(h=2H>0\). Put \(Y=(X-t)_+\), \(H_{\rm odd}=H/2^{v_2(H)}\), and \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). For any fixed odd squarefree modulus \(m\), including \(15\), and \(j\bmod m\),
\[
 \sum_{\substack{n\le X\\ n\equiv j\ (m)}}r(n-s)r(n-t)
 =Y\,\frac{4-3\cdot2^{-v_2(H)}}{16}\,
 \sigma_{-1}(H_{\rm odd})\prod_{p\mid m}\lambda_{p,j}(s,t)
 +O_{\epsilon,m}((1+Y+H)^{15/16+\epsilon}).
\]
Here \(e=v_p(h)\), \(S_{p,e}=\sum_{i=0}^{e}p^{-i}\), and \(N_p(u)=\#\{(x,y)\bmod p:x^2+y^2=u\}\). For \(\chi_p=(-1\mid p)\),
\[
 N_p(u)=p-\chi_p+p\chi_p\,\mathbf1_{u=0}.
\]
This counts products of two linear factors at split primes and fibers of the quadratic field norm at inert primes. The closed local mass is
\[
\lambda_{p,j}(s,t)=
\begin{cases}
 \dfrac{N_p(j-s)N_p(j-t)}{p(p^2-1)}, &e=0,\\[6pt]
 \dfrac{N_p(j-s)^2+
 \mathbf1_{j\equiv s\;(p)}\left((p^2-1)\sum_{i=1}^{e-1}p^{-i}-1\right)}
 {p(p^2-1)S_{p,e}}, &e\ge1 .
\end{cases}
\]
In particular the mod-\(15\) coefficient is a product obtained from a single count with all residues simultaneously pinned. The even chart, for even \(H\), has scalar coefficient \(3\sigma_{-1}(H/2)/32\) before the length and the shares. The odd chart has scalar coefficient \(\sigma_{-1}(H_{\rm odd})/16\) for every \(H\).

For \((L,U]\) subtract the actual two cuts. The main length is \((U-t)_+-(L-t)_+\); the absolute error is \(O_{\epsilon,m}((1+(U-t)_++H)^{15/16+\epsilon})\). This includes real endpoints and any atom at \(n=t\) when \(L<t\le U\). The cut estimate has a power saving relative to \(Y\) for \(H\le(1+Y)^{16/15-\delta}\) when \(0<\delta<1/15\) and \(\epsilon\) is small enough. The constant may depend on \(m\). Summing the residues recovers the [unrestricted coefficient](https://doi.org/10.1007/s00009-021-01959-3).

## Joint squarefree progression lemma

For signed vectors \(U_1,V_1\) of squared norms \(n-s,n-t\), set \(D_1=U_1-V_1\), \(S_1=U_1+V_1\). Their corresponding parities agree, and their dot product is even, so all components of \(D_1,S_1\) are even or all are odd. The two exact matrix charts \(M=(a,b;c,d)\) are
\[
\begin{array}{c|c|c|c|c}
 &D_1&S_1&J=\det M&\|M\|_F^2\\\hline
 E&2(a,b)&2(d,-c)&H/2& n-s-H\\
 O&(a+b,a-b)&(d-c,d+c)&H&2(n-s-H).
\end{array}
\]
The odd chart requires each row mod \(2\) to have one nonzero entry, with matching supports exactly for even \(H\). The inverse is \((U_1,V_1)=((S_1+D_1)/2,(S_1-D_1)/2)\). The canonical inequalities on both vectors are linear in \(M\). Put \(T^2=Y+H\) or \(2(Y+H)\) as appropriate when \(X\ge t\).

Rotate a unique largest entry to a positive top-left pivot and write \(a=gA,\ b=gB\), with \((A,B)=1,\ g\mid J,\ \delta=J/g\), so \(Ad-Bc=\delta\). For chart \(O\) take only odd \(g\); for chart \(E\) take all \(g\mid J\). The base product graph for \(A>1\) is

| Chart and pivot | Modulus \(q\) | Product congruence |
|---|---:|---|
| \(E\) | \(A\) | \(Bc=-\delta\) |
| \(O,\ A\) even, \(H\) odd | \(2A\) | \(Bc=-\delta\), giving \(c\) odd and \(d\) even |
| \(O,\ A\) even, \(H\) even | \(2A\) | \(Bc=A-\delta\), giving \(c\) even and \(d\) odd |
| \(O,\ A\) odd, \(H\) odd | \(A\) | \(rw=-\delta/4\), with \(B=2r,\ c=2w\) |
| \(O,\ A\) odd, \(H\) even | \(A\) | \(r(2w+1)=-\delta/2\), with \(B=2r,\ c=2w+1\) |

The first coordinate of each product is a unit. The last two rows impose the correct \(d\bmod2\) automatically. In the normalized rectangle coordinates \(x=b/a,\ y=c/a\) the base count per unit area is \(g\gamma\varphi(q)\), where \(\gamma=1\) in chart \(E\) and \(1/4\) in chart \(O\). The products of the two interval lengths per unit area are \(gq^2\) and \(gq^2/4\), respectively.

Pin an entire reduced class \((A_0,B_0;c_0,d_0)\bmod m\), with first row locally nonzero at all \(p\mid m\) and determinant \(\delta\bmod m\). Fix \(A\equiv A_0\bmod m\), and write \(D=\gcd(A,m)\), \(E=m/D\), \(Q=Dq\). For primes in \(D\), lift the graph to \(Q\) by replacing the product numerator by \(A\widetilde d-\delta\), where \(\widetilde d\equiv d_0\bmod D\) and, if \(q=2A\), \(\widetilde d\) has the required parity. Use the same denominator as in the table. This imposes the fourth entry simultaneously at every prime in \(D\). The prescribed first-coordinate class mod \(D\) is a unit, and the graph then forces the other coordinate mod \(D\), including for zero multipliers. For primes in \(E\), prescribe both graph-coordinate residues by step-\(E\) progressions. The fourth entry there is automatic because \(A\) is invertible. These progressions are unit-slope substitutions mod \(Q\).

The number of complete first-coordinate residues in the prescribed unit class mod \(D\) is \(\varphi(Q)/\varphi(D)\). Both interval lengths shrink by \(E\) before completion, and \(\varphi(Q)=D\varphi(q)\). Thus the simultaneous rectangle count has main term
\[
 \frac{g\gamma\varphi(q)}{E^2D\varphi(D)}\,|\mathrm{rectangle}|.
\]
The error is \(O_{\epsilon,m}(gA^{3/4+\epsilon}(A,\delta)^{1/4})\). Indeed if \(k'\) is the lifted multiplier, its reduction mod \(q\) is the base multiplier, so \((k',Q)\le2D(A,\delta)\). Apply the complete bound
\[
 |K(\ell,b;Q)|\ll_\epsilon Q^{3/4+\epsilon}(\ell,b,Q)^{1/4}.
\]
The elementary proof uses the fourth moment over two frequencies at a prime: equal sums and equal inverse sums give at most \(3(p-1)^2\) qualifying unit quadruples, and the unit scaling orbit has \(p-1\) equal magnitudes. A single zero frequency gives \(-1\). At a prime power, strip any common prime factor and then sum the last \(\lfloor k/2\rfloor\) digits mod \(p^k\). The resulting condition \(\ell z^2\equiv b\bmod p^{\lfloor k/2\rfloor}\) has at most two unit roots at odd primes and four at \(2\), giving \(O(p^{\lceil k/2\rceil})\). CRT yields the displayed bound.

The combined restriction mod \(D\) shifts one frequency by a multiple of \(Q/D\). Its gcd after the multiplier is at most \(D(k',Q)(\ell,b,Q)\), by first reducing mod \(Q/D\). The other affine substitutions have unit slopes. Take the zero pair exactly. For the remaining frequencies the reciprocal-frequency weights from interval completion satisfy a weighted gcd sum \(O_\epsilon(Q^\epsilon)\): expand \((\ell,b,Q)^{1/4}\le\sum_{d\mid(\ell,b,Q)}d^{1/4}\); two nonzero frequencies give a convergent \(\sum d^{-7/4}\) times logarithms, and one nonzero frequency gives at most a divisor bound times a logarithm. Full periods and residual intervals take \(O_m(g)\) pairs. This proves the rectangle estimate with both primes imposed in one completion.

The summatory weight for \(\varphi(q)\) through \(A\le Z\) has coefficient \(\kappa Z^2\), with \(\kappa=1/(2\zeta(2))\) in chart \(E\) and \(2/(3\zeta(2))\) in chart \(O\). The odd-chart weight is \(\varphi(A)\) for odd \(A\) and \(2\varphi(A)\) for even \(A\). For the joint \(A_0\bmod m\), the coefficient has factors \(1/(p+1)\) for \(p\mid D\) and \(p/(p^2-1)\) for \(p\mid E\). To see this, write \(\varphi(A)=\sum_{d\mid A}\mu(d)A/d\). For \(A=dk\), at a prime \(p\mid m\) a nonzero \(A_0\) forces \(p\nmid d\) and one class of \(k\bmod p\). Its factor in the coefficient is \(1/p\) before normalization by \(1-1/p^2\). A zero \(A_0\) gives \(1/p-1/p^2\), separating \(p\nmid d\) and \(p\mid d\). The progression for \(k\) is a single simultaneous CRT progression. Restricting to odd \(A\) imposes that \(d,k\) are odd as well, with an independent factor \(2/3\) relative to the unrestricted leading coefficient. The progression and reciprocal-square tail errors are \(O_m(Z\log(2Z))\).

Multiplying the totient factors by \(1/(E^2D\varphi(D))\) leaves
\[
 \frac1{\mathcal D_m},\qquad \mathcal D_m=\prod_{p\mid m}p(p^2-1),
\]
for every prescribed reduced class. There are \(\mathcal D_m\) eligible classes for fixed \(\delta\) by CRT, since for each prime a nonzero top row leaves exactly \(p\) bottom rows of any prescribed determinant.

## Gcd strata factor at the matrix level

Fix an original matrix class mod \(m\) having determinant \(J\bmod m\). Write \(g=u\prod_{p\mid m}p^{i_p}\), with \(u\mid J/\prod_{p\mid m}p^{e_p}\) and \(0\le i_p\le e_p=v_p(J)=v_p(h)\). In the odd chart only \(u\) is subject to the odd-divisor restriction. The number of reduced preimages at a prime depends on \(i_p\) and the original class as follows.

| Stratum at \(p\) | Original class | Reduced preimages |
|---|---|---:|
| \(i_p=0\) | nonzero top row | \(1\) |
| \(1\le i_p<e_p\) | zero top, nonzero bottom | \(p-1\) |
| \(1\le i_p<e_p\) | zero matrix | \(p^2-1\) |
| \(i_p=e_p\ge1\) | zero top, nonzero bottom | \(p\) |

Unlisted cases give zero. In the first row the reduced top is uniquely obtained by multiplying by \(g^{-1}\bmod p\), and the bottom is unchanged. In the next two rows the reduced determinant is zero and the reduced top is nonzero. In the last row the linear determinant equation against a fixed nonzero bottom has \(p\) solutions for every nonzero right side. Therefore even though \(g^{-1}\) and the unit \(\delta\bmod p\) can depend on valuations at the other primes, the number of reduced preimages is independent of those units. CRT gives the product of the preimage counts for a fixed \(g\). The \(1/g\)-weighted sum now factors as \(\sum_u1/u\) times the product of the local \(p^{-i_p}\)-weighted sums. This argument is performed on original matrix classes, before imposing the canonical wedges.

At \(e_p=0\), all classes of determinant \(J\bmod p\) have weight one. At \(e_p\ge1\), every rank-one class has weight one. For a zero top row and a nonzero bottom row that follows from \((p-1)\sum_{i=1}^{e_p-1}p^{-i}+p^{1-e_p}=1\). The zero class has weight \((p^2-1)\sum_{i=1}^{e_p-1}p^{-i}\). The total is \(p(p^2-1)S_{p,e_p}\) in both cases. The matrix-to-vector maps are invertible modulo odd \(p\). The represented class fixes the two norm residues \(j-s,j-t\); at singular primes the common norm-zero class contains the zero matrix and may contain rank-one classes. This gives exactly the displayed \(\lambda_{p,j}\), common to both charts. In particular the local zero-matrix rule at \(3\) does not eliminate the split-prime rank-one contribution at \(5\).

## Uniform summation and canonical endpoints

There are eight unique-maximal-entry sectors after signed row and column rotations and overall sign. These preserve norm, determinant and parity type. Ties cost \(O_\epsilon(T^{1+\epsilon})\): a positive top-left tied with its row or column neighbor forces \(a\mid J\) and \(O(a)\) choices, and a tie with the opposite corner requires \(bc=\pm a^2-J\), with the nonzero products handled by the divisor bound. At zero product there are \(O(T)\) choices. The \(A=1\) term has \(B=0,\ d=\delta\) and costs \(O(T\tau(J))\) including its main weight.

At each pivot under the rotations, put \(z=J/a^2\). The exact norm and pivot conditions give \(|x|,|y|<1,\ |xy+z|<1,\ 1+x^2+y^2+(xy+z)^2\le T^2/a^2\). At fixed \(x\) the norm bounds \(y\) by a center \(-xz/(1+x^2)\) and a squared radius \(T^2/[a^2(1+x^2)]-1-z^2/(1+x^2)^2\). On either half-interval of \(x\) the radius domain is an interval, and the clipped radius has bounded variation by the single derivative sign change in \(1+x^2\). The max-entry cut has a monotone endpoint on each half. Each rotated wedge has a fractional-linear endpoint in \(x\) on at most two pieces, with vertical exceptions included in the outer cover. Subdividing into strips of width at most \(1/K\) gives \(O(K)\) inner and outer rectangles with area gap \(O(1/K)\), by taking endpoint extrema. Use open inner and closed outer rectangles for counted boundary atoms.

The area \(f(a)\) in these normalized coordinates has bounded variation. At fixed \(x,y\), the norm left side in \(a^2\) is \((1+x^2)(1+y^2)a^2+2Jxy+J^2/a^2\), a convex function of \(a^2\). The remaining pivot and wedge constraints each cut an interval in \(a^2\), so the area has variation at most twice the area of the containing square. Partial summation gives \(2\gamma\kappa/(g\mathcal D_m)\) times \(\int a f(a)\,da\) per reduced class and sector. The area gaps sum to \(O_m(T^2\sigma_{-1}(J)/K)\). The rectangle errors before the factor \(K\) sum to \(O_{\epsilon,m}(T^{7/4+\epsilon})\), by
\[
 \sum_{A\le Z}A^{3/4+\epsilon}(A,\delta)^{1/4}
 \ll_\epsilon Z^{7/4+\epsilon}\sum_{d\mid\delta}d^{-3/4},
 \qquad Z=T/g .
\]
The inequality follows by summing over common divisors and counting multiples. With \(K=\lceil T^{1/8}\rceil\), the total error is \(O_{\epsilon,m}(T^{15/8+\epsilon})\), including the progression and tie errors. All CRT classes number only \(\mathcal D_m\), and the gcd sum is controlled by divisor bounds independently of the gap valuations.

The sector integrals sum to the wedge-restricted determinant slab derivative: integrate \(d\) first with density \(1/a\), then use \(db\,dc=a^2dx\,dy\). For a sufficiently narrow slab \(a^2\ge J/4\) in positive-pivot coordinates, and boundary equalities have measure zero. In squared radial variables for the two vector images, the even chart has absolute Jacobian \(4\), norm sum \(2\|M\|_F^2\), and difference \(4\det M\). The odd chart is orthogonal with norm sum \(\|M\|_F^2\) and difference \(2\det M\). These give slab derivative \(\pi^2(T^2-2J)\) before the wedges, each of which has angular fraction \(1/8\). Thus the wedge derivative is \(\pi^2(T^2-2J)/64\). It multiplies the already factored congruence weight, as the sector rotations preserve the physical norm residue and the reduced-class coefficient is the same for each class. Inserting \(T^2-2J=Y\) or \(2Y\), respectively, and \(\zeta(2)=\pi^2/6\) gives the chart coefficients and the stated theorem.

## Exact replay

The standard-library verifier checks full joint residue counts for the lifted product graph with \(D=1,3,5,15\). It separately enumerates reduced matrices modulo \(15\) at each actual divisor \(g\), checks the weight class by class before selecting the norm, checks norm pairs through the simultaneous lifting modulus \(3^{v_3(h)+1}5^{v_5(h)+1}\), and compares both with the closed product. For example the common class \(j=11\bmod15\) has weight zero at native shifts \(26,86\) and \(5/117\) at native shifts \(26,206\). The atom at \(n=206\) includes a zero matrix modulo \(3\) and a nonzero rank-one matrix modulo \(5\); the native shifts \(2,152\) give the opposite kind at \(n=202\). The replay includes both parity charts, fractional and exact integer endpoints, and the two distinct labels of shift \(28\). The reused exact chart enumeration is bundled unchanged as `chart_controls.py`. [Public original witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The replay verifies the finite identities. The uniform error is proved by the joint progression estimate and summation above.
