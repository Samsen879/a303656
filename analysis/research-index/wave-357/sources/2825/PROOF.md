# A two-dimensional signed-tail certificate in A303656 class 8 modulo 60

The two structurally chosen label directions from the preceding transfer give a strictly stronger score when used together. For the full triangle of centered weights at least \(1/2\), the optimum of the directed square-drop certificate is in \([0.000031255556441,0.000031255556442]\). The best individual axis gives \(0.000030398046001\ldots\). The optimum within the smaller triangle of nonnegative coefficients is exactly that individual-axis value. The certificate uses a quadratic bound from one admissible tail branch that meets the directed envelope at its maximizer.

## The two physical windows and the label directions

For real \(X\), use \(I=(L,U]\cap\mathbb Z\) with \((L,U)=(0,\lfloor X\rfloor)\) or \((\lfloor X\rfloor,\lfloor2X\rfloor)\) and \(W=U-L\). The original labels are \(\lambda=(c,d)\) of nonnegative exponents, with \(s_\lambda=3^c+5^d\le U\). Write \(N\) for their total number. Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), setting \(r(0)=1\) and \(r(k)=0\) for \(k<0\). The normalized original count \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\) is the sum of eight subcounts \(B_x(n)\) tagged by \((c\bmod4,d\bmod2)\). Their tags \(x\) are eventual shift residues modulo \(120\) in the order \(8,14,28,32,34,52,86,106\). The label tags retain the original exponents at every finite cut. In particular the two labels \((1,2)\) and \((3,0)\) at shift \(28\) have tags \(28\) and \(52\). All class averages \(\mathbb E_J\), for \(J=8\bmod60\), use the full physical denominator \(W\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

The pinned transfer proof gives the limiting first moment \(m=7\pi/(480\cdot8)\) and relative first masses \(\rho_x=\lim\mathbb E_J B_x/m\) equal to
\[
 (3/35,\ 4/105,\ 12/35,\ 4/105,\ 16/105,\ 16/105,\ 4/105,\ 16/105).
\]
These follow from the canonical norm wedge in each fixed class and the joint original phase law. Group the tags by even-even exponents \(E=\{34,106\}\), even-odd exponents \(O=\{14,86\}\), and odd \(c\), denoted \(R\). Their relative first masses are \(32/105,8/105,65/105\). In this physical class \(E\) and \(O\) have disjoint positive subcounts, because both residual norms would have to be \(2\bmod8\) while the shifts differ by four modulo \(8\). The centered directions \(g_1,g_2\) are the even-even indicator and the even-even minus even-odd indicator, respectively, with their first means subtracted exactly.

| Group | \(g_1\) | \(g_2\) |
|---|---:|---:|
| \(E\) | \(73/105\) | \(27/35\) |
| \(O\) | \(-32/105\) | \(-43/35\) |
| \(R\) | \(-32/105\) | \(-8/35\) |

For \(\theta=(s,t)\) put \(v={\boldsymbol1}-s g_1-tg_2\). Its first mean in the limiting law is \(m\). The full declared polygon is \(v_E,v_O,v_R\ge1/2\). Since \(\sum_x\rho_xv_x=1\) and the directions are independent, this is the triangle of vertices
\[
 (21/13,-21/26),\quad (-105/16,105/16),\quad (-105/64,0).
\]
These are the points where two weight coordinates equal \(1/2\). Intersecting with \(s,t\ge0\) gives the triangle with vertices \((0,0)\) and the ends of the two original positive rays. Every score throughout the full triangle has the same finite positive set as \(A\).

## The pinned joint matrix and directed square drop

Let \(M_{xy}=\lim\mathbb E_J B_x B_y\) on either window and \(Z={\boldsymbol1}^{\!\top}M{\boldsymbol1}\). The series for \(M\) is the sum of \(a_r K_{r,J}(x,y)\sum_eP_r(e,x)P_r(e,y)\), where \(P_r\) is the joint law of the shift modulo \(r\) and its tag. The preceding proof retains the unequal-shift availability
\[
 (U-q+1)_+-(L-q+1)_+,\qquad q=\max(s_\lambda,s_\nu),
\]
and the equal numerical shifts with both original label orders. Its aggregate error, availability replacement, and the negligible equal-shift bound hold on both windows and under tag restrictions. Thus the same series gives all tagged entries, including the finite zero-atom contributions handled before passing to the limit. The bundled analytic inputs give the uniform pair theorem, the positive divisor expansion, and its convergence.

Write \(P\) for the exact prefix of \(M\) through divisor modulus \(4096\). The four omitted envelopes \(\sum a_r/\ell_r\), with \(\ell_r=\operatorname{ord}_{r/3^{v_3(r)}}(3)\), are pinned with their outward bounds. For a fixed tail modulus and collision residue the total phase mass is at most \(1/\ell_r\) and each individual phase mass at most \(1/(2\ell_r)\). A tag at the other end has marginal mass \(1/8\). For a second-phase row \(y\), the sum of the two largest positive losses therefore gives the directed multiplier, with factor \(1/16\). The largest of the two possible \(5\)-part multipliers is used for each of the four \(2,3\)-envelopes. The fixed nonnegative kernel tables retain the exact coupled phase compatibilities. They are stored in units of \(1/720\), which gives the numerical divider \(16\cdot720\) when applying the row bounds.

For a weight vector \(v\), a directed lower bound for the true square drop is
\[
 {\cal D}(v)=\langle P,{\boldsymbol1}{\boldsymbol1}^{\!\top}-vv^\top\rangle
                                  -{\cal L}(v)
 \ \le\ Z-v^\top Mv .
\]
Here \({\cal L}(v)\) is the above directed upper bound for the tail loss applied to each entry \(v_x v_y-1\). It keeps the two terms in the drop in the same signed contraction.

## A reusable polygon certificate

The loss envelope is a finite maximum of quadratics. For every type, choose one of the two \(5\)-parts. Within each row, choose any subset of at most two columns. Sum the corresponding kernel-weighted terms \(v_xv_y-1\), with the nonnegative envelope multiplier of that type. Empty subsets are allowed. For these choices there is a matrix \(T\) of fixed nonnegative coefficients and the resulting loss is
\[
 L_T(v)=\langle T,vv^\top-{\boldsymbol1}{\boldsymbol1}^{\!\top}\rangle .
\]
The independent maximizations over rows and types give \({\cal L}(v)=\max_T L_T(v)\). A branch active at a rational seed is obtained by taking the top two positive terms in each row and the larger type total. Tie choices give the same loss value at the seed. A nonactive choice remains an admissible branch at every other point.

It follows that \({\cal D}\) is the minimum of the quadratic upper bounds
\[
 Q_T(\theta)=\langle P+T,{\boldsymbol1}{\boldsymbol1}^{\!\top}-vv^\top\rangle
            =2h^\top\theta-\theta^\top H\theta.
\]
The coefficients come from the symmetric part of \(P+T\), with \(h_i=g_i^\top (P+T)_{\rm sym}{\boldsymbol1}\) and \(H_{ij}=g_i^\top(P+T)_{\rm sym}g_j\). This gives an exact certification procedure. Fix any admissible \(T\), maximize \(Q_T\) on the chosen polygon, and evaluate \({\cal D}\) directly at that point. The two values bracket the maximum of \({\cal D}\). When they agree, that point is a global maximizer of the directed certificate. They can also be tightened using more branches. A convex combination of chosen branches is another valid upper bound for \({\cal D}\).

A quadratic on a compact cyclic convex polygon can be maximized exactly with rational operations. Check vertices and each edge's stationary point when its one-dimensional quadratic is strictly concave and the point lies on the edge. An interior maximum requires \(\nabla Q_T=0\) and \(H\) positive semidefinite. If \(H\) is positive definite the only candidate is \(H^{-1}h\). If it is singular, a null direction reaches the boundary with the same value. This covers arbitrary curvature without a concavity premise for the entire envelope.

The replay includes a synthetic diagonal prefix \(P=\operatorname{diag}(4,2,2)\), no tail, equal first masses and directions \((1,-1,0),(1,0,-1)\). The axes each attain drop \(2/3\), and the plane attains \(4/5\) at \((1/5,1/5)\). A separate symmetric off-diagonal synthetic kernel has loss \(2\max(0,s+t+st)\) on the same mean-preserving plane. Along two line segments the midpoint inequalities have opposite signs, so the loss envelope can exhibit both curvatures. A singular quadratic replay also checks the boundary argument.

## Exact application in the declared class

The previous exact one-ray routine is run along both signs of both axes throughout the full positivity triangle. The negative rays attain zero, and the best axis is the earlier positive \(g_2\) ray with drop \(0.000030398046001\ldots\). A branch selected at that axis maximizer gives a quadratic whose maximum on the nonnegative-coefficient triangle occurs at the same point and agrees exactly. This proves the whole-cone obstruction for those signs.

On the full triangle one can seed the branch at the simple rational point \((-3/20,9/20)\). All four selected \(5\)-part types are base types, with rows chosen by comparing the actual signed losses. For this branch the replay verifies \(H_{11}>0\) and \(\det H>0\). Its rational stationary point \(\theta_*=H^{-1}h\) is interior and has coefficient brackets
\[
 s_*\in[-0.145498855289,-0.145498855288],\qquad
 t_*\in[0.452247746242,0.452247746243].
\]
Evaluation of the full directed envelope at \(\theta_*\) gives exact equality with the branch value. This proves global optimality for the specified directed square-drop certificate over the full triangle. Its value is strictly greater than both axes. The assertion concerns the directed certificate built from the pinned tail envelopes.

The class has \(Z\le U_J=0.002315202\). A positive certified drop \(d\) gives
\[
 p_J\ge \frac{m^2}{Z-d}
      \ge \frac{m^2}{Z}+\frac{m^2d}{U_J(U_J-d)}
\]
by applying Cauchy–Schwarz to the mean-preserving score. The uniform increment on the full denominator is at least \(0.000193858928017\), with at least \(0.000005389369192\) beyond the single-ray certificate. The resulting support floor within the residue class is \(86.1586154199\%\) on each original window.

The same two-dimensional score direction \(g=s_*g_1+t_*g_2\) also improves the third lower certificate. For centered \(g\), weighted Cauchy–Schwarz on each phase gives
\[
 \liminf\mathbb E_J A^3-\frac{Z^2}{m}\ \ge\
 \frac{(g^\top M{\boldsymbol1})^2}{m\sum_x \rho_x g_x^2}.
\]
For the native mixed direction the signed contraction certifies a positive centered mixed moment. Its resulting lower surplus is at least \(0.000004183511158\), strictly above the lower certificate from either established positive axis. This uses the same joint matrix and directed tail and gives a one-sided third bound. The negligible repeated numerical shifts can be discarded for the distinct-shift version using the pinned repeat estimate.

The native \(25\)-control in the replay uses tags \(8,28\) with \(c\equiv1\bmod4\). Their joint collision mass is \(1/320\) while the product of the tag marginals and the marginal collision mass gives \(1/1280\). The deep-\(5\) kernel at this pair is positive in the physical class. The replay also checks both real cuts at \(X=301/4\), the dyadic zero block, the two tags of shift \(28\), and their ordered pairs against shift \(26\) at the zero atom.

## Offline replay

The bundle carries the analytic inputs, their pins, a verifier, the polygon certificate routine, and two deterministic logs. The second mode recomputes the pinned order-envelope arithmetic. The native physical matrix is evaluated only in \(8\bmod60\).

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --recheck-order | diff -u ORDER_REPLAY.txt -
    sha256sum -c SHA256SUMS
