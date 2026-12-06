# Reciprocal donor transport and a disjoint D13 trace interval

Fix the original receiver \(U\) of tag 337744603. Use
\(B=3^{92378}\), \(g=3^{22610}\), \(A=(B-g)/2\), \(S=(B+g)/2\),
\(C=13A\), and the full stock modulus \(m=C/g\).
The immutable plus stock has \(N=S/(gFG)\).

The two independently authenticated native donors here are F phase
1307 with own receiver 4254315355, and G phase 21323 with own
receiver 4014114203. Write their plus axes as \((d_A,t_A)\) and
\((d_B,t_B)\). They satisfy \(d_i t_i=S\) and are related by
\[
t_B=(p/s)d_A,\qquad d_B=(s/p)t_A,\qquad
(p,s)=(2011874599377,173128643537).
\]
Both genuine signed integer assignments pay their own ordinary
height, both heads, both Gaussian norms and the 42 inert gates.
Both are also checked separately in the signed endpoint windows of
the fixed target. The full marked anchor at the fixed target is the
original phase-1431 F point.

## An exact reciprocal map at the full 13 depth

Let
\[
\theta_i=t_i/d_i,\qquad z_i=169\theta_i^2\bmod m,\qquad
\Lambda_i=\{(a,b):a\equiv b z_i\bmod m\}.
\]
From the literal reciprocal axes,
\(\theta_B=(p/s)^2/\theta_A\). The map
\[
\mathcal T(a,b)=(169p^4 b,\ s^4a/169)
\]
sends \(\Lambda_A\) into \(\Lambda_B\). To see this without an
invalid 13 inversion, note \(169\mid m\) and \(169\mid a\) on
\(\Lambda_A\). Divide that exact congruence by 169, work modulo
\(m/169\) with the unit \(\theta_A\), and multiply back by 169.
The resulting congruence is the full \(m\) membership on the B side.
The replay checks the original 13 depth and every unit used.

Two independent rows forming an A basis transfer to a sublattice
of \(\Lambda_B\) of exact index \(I=(ps)^4\). In particular the
transported determinant has absolute value \(mI\), whereas \(\Lambda_B\)
itself has determinant \(m\). This factor is a cost of the raw
reciprocal transfer. Saturating that image at factors of \(I\)
recovers \(\Lambda_B\), since \(I\) is coprime to \(m\) and the
quotient of the two lattices has order \(I\).

## Transport adapted to the target height

For either donor, every literal opposite-label mate has
\(d'=t_i s'/r'\), \(t'=d_i r'/s'\) and
\(r'/s'=3^{j}u/v\), where \(u\mid k_i\) and \(v\mid e_i\).
This follows by reducing \(k'/e_i\), checking the owner divisions,
and recovering the original phase and \(e'k'=N\). All original
phases and arbitrary stock splits are retained.
The fixed signed height cuts imply \(13/4<r'/s'<52\).
Indeed \(T^2/(13S)<12/7\) gives
\(1/2<d/\sqrt{S/13}<2\), for either plus sign.
For a donor use the integer rectangle
\(R=\min(3^\tau k,52\cdot3^{22610-\tau}e)\) and
\(H=\min(3^{22610-\tau}e,\lfloor4\cdot3^\tau k/13\rfloor)\).

Use seed cap \(L=2^{4096}\) and the B weights
\[
\alpha_B=H^2(R^2+H^2),\qquad
\beta_B=R^2(R^2+H^2),\qquad \gamma_B=R^2H^2.
\]
The target weight at offset radius \(V\) pulls back exactly to
\[
\alpha_B|a_B|+(\beta_B+V\gamma_B)|b_B|
  =169p^4\alpha_B|b|
   +\frac{s^4}{169}(\beta_B+V\gamma_B)|a|.
\]
Use this expression to choose the Euclidean cutoff on **A**.
Let \(M_b=\lfloor(m-1)/L^2\rfloor\). The remainder cutoff is the
integer floor of \(169M_b/(2s^4(\beta_B+V\gamma_B))\).
Take the two adjacent rows starting at the first remainder
below this cutoff, then check the target inequality exactly for
both transported rows. This is a single target-driven Euclidean
recovery, and requires no search over seeds, offsets or stock.

The requested \(V\) is one sixty-fourth of the raw-image
determinant endpoint below. The actual verified transported
radius has 33885 bits. Ordinary balanced Euclidean truncation
performed directly in G gives a radius of 19102 bits for the
same weights.

There is also a sharp distinction between this improvement
and an improvement in the full intrinsic G minimum. Every
two independent rows in the **raw transported image** have
determinant at least \(mI\). Thus a necessary condition for
both target weights to lie below \(m/L^2\) is
\[
I L^4\alpha_B(\beta_B+V\gamma_B)<m .
\]
The exact endpoint of this obstruction has 33890 bits.
A direct **anisotropic** G construction already certifies a
34201-bit radius. The raw reciprocal transport does not
beat the full G lattice. Its benefit here is a constructive
certificate at a distinct trace family, using A rows and
explicit target weights. Cancelling or saturating the image
index is a different operation and is outside this raw-image
barrier.

## Integer lift and a new interval disjoint from the prior family

Take the real B seed \(x_B=(p/s)^2\). Its trace centre at the
fixed receiver is \(W_A=K-169d_A^2-t_A^2\), the trace of the
actual F donor plus axes. It has content gcd 436 at fixed \(U\).
For this and any other eligible unit seed \(f/h\), the normalized
polynomial congruence is
\[
P_i=(h r'^2-f s'^2)(f b_i r'^2-h a_i s'^2)
                +q_B h f b_i r'^2s'^2\equiv0\pmod m ,
\]
where \((a_i,b_i)\) are the transported rows and
\(W=W_c+d_B^2q_B\). It follows from the original plus product
and the trace centre \(W_c=K-d_B^2(f/h+z_Bh/f)\).
The two short weighted bounds lift the polynomials to exact
integer zeros. Their determinant eliminates to
\(h r'^2=f s'^2,\ q_B=0\). In particular at the native centre
every nonzero offset in the certified radius is excluded.

The new explicit interval is
\[
\left\lceil(p/s)^2\right\rceil=136 \ \le q_B\le
Q_B=\left\lfloor V_{\rm transported}/2\right\rfloor .
\]
It has an upper endpoint of 33884 bits, and its addresses are
pairwise distinct modulo \(m\) since \(d_B^2\) is a unit and the
interval is shorter than \(m\). These are **new residues**
relative to the entire earlier F-donor parameter family, as
follows.

Suppose one such B address were in an earlier phase-1307
F-donor seed band with \(x=f/h,\ f,h\le L\), and
\(|q_A|\le Q_A\), where \(Q_A\) is the earlier disjoint radius.
Equality of the two trace addresses implies
\[
U_1+\theta_A^2 U_2\equiv0\pmod m
\]
with exact integer coefficients
\[
U_1=p^2 f((169+q_A)h-f),\qquad
U_2=p^2h(f-169h)-q_Bs^2fh.
\]
It uses \(d_B^2/d_A^2=\theta_A^2s^2/p^2\).
Using the earlier two short F rows as exact congruences gives
\(169b_iU_1+a_iU_2\equiv0\pmod m\), with no division by 169.
Both integer expressions have absolute value less than \(m\):
it suffices to bound \(|U_1|\) by \(p^2L^2(170+Q_A)\) and
\(|U_2|\) by \(L^2(170p^2+Q_B s^2)\). The replay verifies
the resulting integer bound, of 99357 bits.
The original pair is independent, so \(U_1=U_2=0\).
Then \(x=169+q_A>0\), and
\[
q_B=(p/s)^2(1-169/x)<(p/s)^2,
\]
contrary to the lower endpoint 136. This proves disjointness
from the prior entire parameter family, without enumerating
its seeds or addresses.

A sampled offset above the ordinary balanced G bound is
chosen so its trace is 1 modulo both 37 and 109. The two
local signed-square tests pass at every depth, and a
representative lies inside the exact real L and T windows at
the fixed \(U\). The sample is outside the two earlier
phase-1431 F bands as well. It is an actual new trace address,
not a claim of a new literal point. The G donor and the
literal positive-T F return axes are audited against both
original fixed-target cuts; their own energies remain
separate. No statement is made about unrestricted trace
addresses outside this interval.

The immutable AXES and COMPACT_STOCK inputs are pinned in
sources.json. Earlier proof folders are not inputs to the replay.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json COMPACT_STOCK.txt | cmp - receipt.json
~~~
