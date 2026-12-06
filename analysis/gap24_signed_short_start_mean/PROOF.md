# Signed gap-24 mean on shorter start intervals

Use the phase, determinant rows, optional Brun polynomial and complete nonzero spectrum of #3099, exact head `90f3e59a754a63cb30f8ba5b6c45889c35ba321b`. Thus \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\), \(0<\beta<1/87\). The denominator family uses one split anchor in \([X^b,2X^b)\), \(\beta/2<b<\beta\), and up to two marks per bin in a fixed number of later bins below \(L^\eta\), \(0<\eta<1\). The same denominator is counted once. Put \(\mathcal M=\sum_D D^{-1}\ll L^{-1}\). Both \(D\) and the number of denominators are \(\le X^{b+o(1)}\). Write \(T_\alpha(Z)\) for the original signed sum over this family, both signs together, with phase \(\alpha=73\) or \(181\pmod {216}\) and bulk \(a_0\le Z-H\). Its literal physical window is \((Z,Z+H]\). [#3099, exact pin](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b)

**Theorem.** Set \(h=229/256\). For every real \(J=[U,V]\subset[X/3,X]\) with \(\Delta=V-U\ge G X^h\), uniformly in its endpoints and either phase,
\[
 \left|\frac{1}{\Delta}\int_U^V T_\alpha(Z)\,dZ\right|
 \ll \frac{H}{L^2G}.
\]
In particular \(\Delta\ge X^{9/10}\) suffices for large \(X\). Constants may depend on the fixed choices from #3099. This is a signed average over real starts. The theorem keeps the planted #3092 rows in the original sum. It gives no cancellation for a single start.

## Local positive determinant count

Use the primitive native top \((s,t)\), \(A=s^2+t^2\), \(g\in\{1,3\}\), \(n=6/g\), and shifted bottom \((c',b')\) with \(sb'-tc'=n\). Then
\[
 a_0=g^2A+n^2/A-12,\qquad m=g^2A+(c')^2+(b')^2-12.
\]
The exceptional row weight is \(W_g(A)=\prod_{p\mid A(gA-n)(gA+n),\ p\equiv1(4)}(1-2/p)^{-1}\). In the native range \(A\ll X\), #3099 bounds \(W_g^j\) by a constant times \(V_g^j\), the same product restricted to primes up to \(\sqrt L\), for \(j=0,1,2\). It also gives the marked inverse interval estimate \(O_\epsilon(X^\epsilon\sqrt{dQ})\) per branch with these weights, where \(Q\) is the absolute largest top coordinate and the conductor is \(dQ\). The branch factors for the phase have fixed cost. There are \(O(r)\) branches per pivot for survivor \(r\mid D\), \(d\le216r\), and at most \(O(1)\) compatible branches per actual top. The continuous expected count in a bottom-coordinate interval of length \(w\), at a fixed top, is \(O(w/(rQ))\). This follows by CRT from the native counts of phase marks and true split-prime roots. For a positive bound the phase may also be dropped. In either version use the largest pivot once, since the native top coordinates have opposite parity. [Marked completion and true phase CRT in #3099](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b)

An interval \(I\) of top norms in \([0,T]\), with \(T\ll X\), satisfies
\[
 \sum_{A\in I} V_g(A)^j \ll |I|+(\sqrt T+1)X^{o(1)}.                     \tag{1}
\]
The sum runs over tops, so it includes their multiplicities. To see this, expand \(V_g^j\) as a positive squarefree sum with coefficients \(c_a=\prod_{p\mid a}O_j(1/p)\) and moduli \(a\le X^{o(1)}\). For modulus \(a\) there are at most \(6^{\omega(a)}a\) residue classes of the two coordinates, by fixing one coordinate and solving the three square equations at each prime. In one class the annulus has area \(\pi |I|\) in the full plane. Counting squares on the translated lattice of mesh \(a\) gives its area divided by \(a^2\) with absolute error \(O(1+\sqrt T/a)\). The error follows by bounding the area within distance \(O(a)\) of the two circles, and includes either endpoint convention. The expansion's main product converges since \(\sum_p O_j(p^{-2})<\infty\); its error costs \((\sqrt T+1)X^{o(1)}\). Enlarging to the full plane is valid for this positive count. Dyadic summation of (1) for \(A\ge X^{1/10}\), together with the pointwise \(W_g\ll1+\log L\) and ordinary disk count below that, gives
\[
 \sum_{A\ll X}\frac{V_g(A)^j}{\sqrt A}\ll\sqrt X.                          \tag{2}
\]

Use the two literal levels \(Y_1,Y_2\in[X/4,2X]\), \(Y_2-Y_1=E\ge H\). At pivot \(\sigma Q\) with companion coordinate \(u\), equation \(\sigma Q t_*-uz=n'\), \(n'=\pm n\), gives bottom disk endpoints
\[
 c(u)\pm R_Y(u),\quad c(u)=-n'u/A,\quad
 R_Y(u)^2=Q^2\big((Y+12)/A-g^2-(n')^2/A^2\big),\quad A=Q^2+u^2.            \tag{3}
\]
The disk exists exactly where the right side is nonnegative, including equality. On each half of \([-Q,Q]\), \(A\) is monotone and the right side is decreasing as a function of \(A\), since \((Y+12)A>2(n')^2\) for large \(X\). The center is monotone on the full interval and has bounded variation. Each radius is monotone on its domain in either half and has range \(O(\sqrt X)\), even at a radicand zero. Partition by level crossings of the center and both real radii, at spacing \(\sqrt X/K\), and at disk activation boundaries. This gives \(O(K)\) intervals and possibly singletons, for any integer \(K\ge1\). Use the same representative cuts for all projections. Each boundary varies by \(O(\sqrt X/K)\) on a piece. If a mark differs between the actual cut and representative cut it belongs to one of the resulting endpoint strips. This works with closed disks and their half-open differences, including the atoms at either disk boundary. Equal angular spacing alone only gives the weaker square-root modulus of continuity at tangency.

Let \(N_{r,j}(I)\) count through the true gate \(r\mid m(m+24)\) with weight \(W_g(A)^j\), where \(I=(Y_1,Y_2]\). Then uniformly
\[
 N_{r,j}(I)\ll \frac{E}{r}+\frac{X}{rK}+O_\epsilon(X^{3/4+\epsilon}K r^{3/2}).  \tag{4}
\]
Here is the zero-term calculation before boundary replacement. For \(A\le X/100\), \(Y_1-a_0\gg X\), and the zero mass per top is \(O(E/(r\sqrt A\sqrt X))\), since the total length along \(z\) is \(2Q\big(\sqrt{(Y_2-a_0)_+}-\sqrt{(Y_1-a_0)_+}\big)/\sqrt A\). Sum using (2). For the other tops, \(A\asymp X\), the map \(A\mapsto a_0\) has derivative bounded away from zero. Tops with \(Y_1-a_0<E\) that can contribute lie in a norm interval of length \(O(E)\). Their zero mass is \(O(E\sqrt{E/X}/r)\) using (1). For \(S\le Y_1-a_0<2S\) with dyadic \(S\ge E\), there are \(O(S)\) weighted tops by (1). Their mass is \(O(E\sqrt{S/X}/r)\); the dyadic sum is \(O(E/r)\). In (1) the boundary error is absorbed since \(E\ge H\). The displaced cuts and endpoint strips cost \(O(X/(rK))\) in continuous mass by (2), since \(Q\asymp\sqrt A\). The nonzero terms and integer rounding of the interval lengths cost the last term of (4) by marked completion on the \(O(K)\) pieces. In this positive estimate the envelope \(V_g^j(Q^2+u^2)\) has polylogarithmic normalized Fourier norm, by the same product bound as in #3099. Thus it does not change the stated power of \(X\). A closed interval with the same endpoints has the same bound.

## A separate asymmetric-strip estimate

On \(m\in[Y_1,Y_2]\) and \(0\le m-a_0\le2H\), the top satisfies \(g^2A=m+O(H)\) and the bottom norm is \(O(H)\). Thus the tops are in an annulus of norm width \(O(E+H)\) at size \(X\). For each pivot the restriction on the top separates into a bounded number of \(u\)-intervals. Overcount with a fixed bottom box of side \(O(\sqrt H)\). From (1) and marked completion, the weighted survivor count in this strip is
\[
 \ll \frac{(E+H)\sqrt{H/X}}{r}+O_\epsilon(X^{3/4+\epsilon}r^{3/2}).           \tag{5}
\]
The displayed main term localizes both the top and the bottom. This also applies when the addition near an endpoint is one-sided. In the integral, at an interior norm \(m\) the physical start length lost to bulk clipping is the full \(H\) when \(m-a_0\le H\), decreases from \(H\) to zero over \(H<m-a_0<2H\), and is zero above \(2H\). Thus the asymmetric strip does occur but does not limit the scale in the theorem.

## Signed matched cuts

Use the exact #3099 physical centered coefficient
\[
 a_D(m,A)=y(D)P_D(A)\prod_{p\mid D}(\mathbf1_{p\mid m(m+24)}-R_p(A)/p),
\]
with the original signed \(P_D\). Its survivor \(r\mid D\) projection is bounded in magnitude by \(O(W_g(A)r/(LD))\) on the true gate. Freeze only unmarked optional variables at primes beyond \(L/2048\) to their default. The same multiaffine derivative argument as #3099 applies: the exceptional reciprocal sum above \(L/2048\) is \(O(1/G)\), and the derivative is another marked extraction, bounded by \(O(W_g(A)/L)\) along the interpolation. Thus the signed coefficient error uses the same projected majorant with an additional \(1/G\). The frozen value \(\widetilde P_D\) is bounded absolutely uniformly in all residue classes, and obeys the actual-row bound \(O(W_g/L)\). It is periodic in \(A\) with period \(\mathfrak R\le X^{1/256}\) for large \(X\): apply \(\sum_{p\le y}\log p\le4y\) to \(y=L/2048\). [Original signed extraction and optional-weight freezing](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b)

At \(Y=U\) or \(Y=V\), match the top-pivot cuts from (3) across all survivor projections using the level partition. At each actual top the continuous part of the signed matched count is exactly zero. The geometric length and the phase count are common to every projection. Multiplying the surviving phase roots by the omitted factors gives the same \(\prod_{p\mid D}R_p(A)/(216DQ)\) times that phase count and signed Möbius factor. The omitted signs sum to zero for every \(D>1\). The phases here are refined from period \(108r\) to \(216r\) with twice the row marks, as in #3099. Completion uses the true modulus \(dQ\) with all additional shared digits, including fixed powers of 2 and 3. The omitted-root multiplier times the frozen optional value is periodic in \(u\) modulo a divisor of \(216\mathfrak R D\) and bounded uniformly. Its normalized Fourier \(\ell^1\) norm is \(O((\mathfrak R D)^{1/2})\) by Parseval and Cauchy–Schwarz. The branch indicator has Fourier \(\ell^1\) norm one. Summing the completion error over pivots, pieces, branches and denominators gives
\[
 O_\epsilon\big(X^{3/4+\epsilon}K\mathfrak R^{1/2} X^{3b+o(1)}\big).       \tag{6}
\]
Use (2) for the positive boundary-strip zero terms with the coefficient bound \(O(W_g r/(LD))\). Their total is \(O(X\mathcal M/(KL))\), with the strip completion bounded by (6) as well. Hence these two errors bound the frozen signed cumulative sum at each level. Both estimates are valid with the closed disk, including integer endpoints. Subtracting the two cumulative sums selects precisely \(U<m\le V\).

## Local averaging and choice of scales

For \(K=\lceil X^{27/256}\rceil\), the power of \(X\) in (6) is strictly below \(h=229/256\), even at \(b=1/87\) and absorbing the completion and \(o(1)\) losses into \(1/1024\). The same is true for (4)'s relative completion size \(X^{3/4+\epsilon} K r^{5/2}\). Consequently (4) gives \(O(\Delta/r)\) for the local annulus \([U-H,V+2H]\). The global thick count is unnecessary in the local smoothing and optional errors.

The difference between a smoothed disk and the corresponding sharp disk is bounded by the two original tails \(O((1+|m-Y|/B)^{-9/2})\), \(Y=Z,Z+H\). For \(m\in[U-H,V+2H]\) their integrals over \(J\) cost \(O(B)\) per shift. Local (4) and the projected row bounds therefore give \(O(B\mathcal M/L)\) after division by \(\Delta\). Outside that annulus each distance is at least \(H\) on \(J\). The pinned fixed-resultant short count, with the usual divisor bound for norms far from \(X\), gives \(O((H/r)(B/H)^{9/2})\) for these tails per survivor and start. Multiplying by \(W_g\ll1+\log L\) still costs \(O(B\mathcal M/L)\). The freezing error for the resulting sharp mean costs \(O(H\mathcal M/(LG))\), by (4) on the same local annulus and the bound \(H\) for the integrated sharp weight. [Physical tails and fixed-rank local gate count](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

For each physical shift its integral with the sharp cut and bulk condition is the length of \(J\cap[m-H,m)\cap[a_0+H,\infty)\). Its difference from \(H\mathbf1_{U<m\le V}\) is supported within \(H\) of an end of \(J\) and on the strip counted by (5), with \(m\in[U,V+H]\) in the latter case. In a physical end strip use the fixed-resultant short count and the pointwise \(W_g\) bound. After dividing by \(\Delta\) the total end-strip allowance is \(O(H^2(1+\log L)\mathcal M/(\Delta L))\). The asymmetric strip costs
\[
 O\left(\frac{H\mathcal M}{L}\sqrt{H/X}
           +\frac{H X^{3/4+(5/2)b+1/1024}}{\Delta L}\right),                 \tag{7}
\]
where the last term follows from \(\sum_{D,r\mid D}r^{5/2}/D\le X^{(5/2)b+o(1)}\). These are power savings in the specified range. The signed sum of the two cumulative cuts then costs
\[
 O\left(\frac{H X\mathcal M}{\Delta K L}
   +\frac{H X^{3/4+27/256+1/512+3b+1/1024}}{\Delta}\right).
\]
The first term is \(O(H/(L^2G))\) when \(\Delta\ge G X^h\), and the second has a power saving. Adding the smoothing, freezing and clipping errors proves the theorem. In this estimate the dominant cutoff is the boundary-cover allowance, with a separate completion exponent. Equation (7) explains why using the actual asymmetric strip does not impose that cutoff. Equality at each of the two original physical atoms has its sharp half-open value, regardless of the length calculation used in the integral.
