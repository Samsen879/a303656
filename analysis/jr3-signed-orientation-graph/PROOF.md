# A signed graph for native joint return addresses and their odd lifts

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and
\(n_j=70u_j^2+4\). For the clock proof we can also use negative
\(j\), since \(T^{-1}\) is integral. If \(s=\sqrt{15}\),
\(\lambda=4+s\), and \(X=2j+1\), then
\[
 n_j=18+7(\lambda^X+\lambda^{-X}).
\]
This follows by squaring \(5u_j+s v_j=\lambda^j(5+s)\).
In particular \(n_{-j-1}=n_j\), including at prime-power precision.

For shifts \(b=2,6,10\), the respective native target quadratics
are \(7Y^2+(18-b)Y+7=0\) and one choice of root is
\[
 (-8+\sqrt{15})/7,\quad(-6+\sqrt{-13})/7,\quad
 (-4+\sqrt{-33})/7 .
\]
Assume distinct good witness primes \(p_i\equiv3\bmod4\),
away from \(2,3,5,7,11,13\). At each witness require actual
scalar orbit membership first. If one target has original
phase \(a_i\) then the reciprocal has phase \(-a_i-1\),
and these exhaust the roots modulo \(h_i=\operatorname{ord}_{p_i}
(\lambda^2)\). If neither target occurs, reject that witness at
the outset. Put \(m_i=2h_i,\ b_i=2a_i+1\) for the clock notation
below. The actual shift of vertex \(i\) will be denoted \(s_i\).
Thus the sign \(\sigma_i\) means the literal congruence
\(X\equiv\sigma_i b_i\bmod m_i\).

For a literal full return modulo \(M\), adjoin vertex 0 with
\(k=\operatorname{ord}_M(T),\ m_0=2k,\ b_0=1,\ \sigma_0=+1\).
Write \(L=\operatorname{lcm}(k,h_1,\ldots,h_r)\).
After selecting one sign at each vertex the common solution
set in \(X\) is a single residue class modulo \(2L\) if nonempty.
Every representative there is odd, and an element \(X\ge1\)
gives an original nonnegative \(j=(X-1)/2\).

## 1. Exact scalar graph and the primary obstruction

For each pair \(i,c\) let \(g=\gcd(m_i,m_c)\) and set
\[
 S_{ic}=\{\tau\in\{+1,-1\}: b_i\equiv\tau b_c\bmod g\}.
\]
An empty set is an immediate obstruction. A singleton is an edge
labelled by its unique \(\tau\) with equation
\(\sigma_i\sigma_c=\tau\). Two allowed values leave no edge.
The generalized CRT says these are precisely the scalar
conditions for a shared orientation. Equivalently one can
attach edges separately at prime powers. Parallel conflicting
edges are counted as a negative cycle of length two.

The scalar graph is solvable exactly when each local allowed
set is nonempty and every edge cycle has product \(+1\).
Necessity follows by multiplying the sign equations.
Conversely propagate signs along a spanning tree in each
component, starting with \(+1\) at the return vertex if present.
Every edge outside the tree satisfies its equation by the
cycle condition. The CRT then constructs the literal common
address. This is the usual balance condition for a signed graph.

At a **single** prime \(\ell\), pairwise feasibility does imply
simultaneous feasibility at that prime. Choose a vertex \(c\)
maximal in \(v_\ell(m_c)\). Compatibility of every vertex with
\(c\) at its own full local depth suffices, since the moduli
are nested. Choose signs relative to \(c\) and flip all if
necessary to make the return sign positive. Thus one can use
one such star per prime instead of all pairwise tests.
Feasibility for each prime separately need not give a common
orientation across the stars. Even the full-modulus pair
tests can all be nonempty while a negative cycle persists.
The following native control has that stronger failure.

## 2. Native negative triangle with an actual full return

Only two known good witness primes are needed, with the
return as the third vertex:
\[
\begin{array}{c|r|r|r|r}
s_i&p_i&h_i&a_i&b_i\\\hline
6&97843&48921&48645&97291\\
10&1187&297&21&43
\end{array}
\]
The periods and original modular roots are certified in the
replay. For the actual modulus use
\(M=\operatorname{lcm}(y_{11},y_{23})
=49044020354126606921105714113\), where
\(\lambda^u=x_u+s y_u\). Its exact full order is \(506\).
In fact \(\operatorname{ord}_{y_u}(T)=2u\) for \(u\ge2\):
\(x_u^2-15y_u^2=1\) gives \(T^{2u}=I\bmod y_u\).
A smaller order divides \(2u\) and is at most \(u\).
Below \(u\) the off-diagonal entries would force
\(y_u\mid y_v\), impossible by monotonicity.
At \(u\), \(3y_u<x_u-1<4y_u\), so it is still not a full
return. Taking the lcm of the two moduli takes the lcm of
their full orders.

The full pair constraints give the following edges:
- Return and shift 6 share \(2\cdot23\). The sign is \(+1\).
- Return and shift 10 share \(2\cdot11\). The sign is \(-1\).
- Shift 6 and shift 10 share \(2\cdot3\). The sign is \(+1\).

Each edge is individually feasible. Modulo 2 both orientations
are allowed, and each odd primary clock in this triangle
has a feasible edge. The cycle product is \(-1\).
Thus the two witnesses never coexist on this full return.
Each two-vertex restriction even has an appropriate original
depth-one control. Shift 6 and the return meet at \(j=66985078974\)
with unit 47538. Shift 10 and the return meet at \(j=2845238\)
with unit 236. The two witnesses without the imposed return
meet at \(j=436061960986035\) with units 47538 and 236.
Units are the residuals divided by the respective primes
and reduced modulo those primes. This is a native triangle
with the return vertex, not a three-witness triangle.

## 3. Exact lifting by additional signed edges

The following refinement removes the need to enumerate
balanced scalar orientations and test them individually.
It applies to distinct good witness primes and the original
simple target roots certified above. For every witness put
\[
 w_i=v_{p_i}(y_{2h_i}),\quad u_i=v_{p_i}(L),\quad d_i=w_i+u_i .
\]
Here \(w_i\ge1\) and \(p_i\nmid h_i\), since \(h_i\) divides
\(p_i-1\) or \(p_i+1\). The matrix relation
\(x_{2h_i}^2-15y_{2h_i}^2=1\) shows that its real part
minus one has twice the depth \(w_i\).
At a scalar root and along the \(h_i\)-step one has
\[
 v_{p_i}(R_{s_i}(j+h_i v)-R_{s_i}(j+h_i v'))
     =w_i+v_{p_i}(v-v')\quad(v\ne v').
\]
Indeed the first nonzero term of
\(\lambda^{2h_i(v-v')}-1\) is \(p_i^d s z\) with
\(d=w_i+v_{p_i}(v-v')\) and \(z\) a \(p_i\)-unit, by
odd-prime binomial lifting. Negative powers negate the
leading unit. The leading residual difference is
\(7p_i^d s z(Y-Y^{-1})\), a scalar unit times \(p_i^d\)
since the chosen target is simple and
\(Y-Y^{-1}=2s y\) with \(y\not\equiv0\bmod p_i\).
Along an \(L\)-step the same identity uses \(d_i\) in place
of \(w_i\).

For \(u_i>0\), choose any carrier vertex \(c\) with
\(v_{p_i}(m_c)=u_i\), including the return if applicable.
For each relative sign \(\tau=\pm1\) construct the test
representative \(X_i(\tau)\) using
\[
 X_i(\tau)\equiv b_i\bmod 2h_i,\qquad
 X_i(\tau)\equiv \tau b_c\bmod p_i^{u_i}.
\]
The two moduli are coprime. Take an odd positive representative
and evaluate its original \(R_{s_i}((X_i(\tau)-1)/2)\)
modulo \(p_i^{d_i}\). Allow \(\tau\) if that residue is zero,
or if its valuation is odd. When \(u_i=0\) simply test
\(X=b_i\bmod2h_i\) modulo depth \(w_i\) with the same rule,
giving an unconditional pass or rejection.

Why this is exact: in a scalar solution of signs
\(\sigma_i,\sigma_c\), multiply the normalized address by
\(\sigma_i\) to compare with the test representative.
This either leaves the index alone or reflects it. The
original residual is invariant under reflection, and
the relative sign is precisely \(\tau=\sigma_i\sigma_c\).
The resulting two addresses agree modulo
\(2h_i p_i^{u_i}\), so the step formula fixes the residual
modulo \(p_i^{d_i}\). If its valuation is smaller than \(d_i\)
it is frozen. If the residue is zero at that precision,
on the common \(L\)-step the normalized residual
\(R_{s_i}(j_0+Lt)/p_i^{d_i}\) is an isometry in \(t\),
hence a bijection modulo every \(p_i^b\).
We can prescribe a unit modulo \(p_i\) if \(d_i\) is odd,
or \(p_i\bmod p_i^2\) if \(d_i\) is even, obtaining finite
odd valuation. These choices are made independently modulo
powers of distinct witness primes, then combined in one
nonnegative parameter \(t\) by CRT.

Therefore each lift adds either a rejection, one more
relative-sign edge, or no edge. Balance of the augmented
graph is necessary and sufficient for simultaneous finite
odd depths on the full return. This requires the actual
scalar phases and matrix order as input. It does not
substitute a norm trace for actual orbit membership.

In the replay a literal carrier test uses \(M=y_{23}\),
\(k=46\), shift 6 with \(p=23\) and shift 10 with \(p=59\).
The return carries one 23-primary digit. Both test signs at
23 give frozen depth one (units 6 and 21), and the original
common full return \(j=396244\) gives units 6 and 50.
The stronger negative triangle above already fails at the
scalar stage. A separate lift control uses the imposed original
index progression \(j\equiv968\bmod971^2\) at the shift-10
prime 971. Its root at \(26\bmod97\) freezes at depth 2,
while the reflected root at \(70\bmod97\) has depth 1. The
frozen test therefore permits only the reflected orientation.
This auxiliary progression is an index condition, not an
assertion of a full matrix return modulo \(971^2\). A separate abstract three-witness triangle
in the replay illustrates the graph phenomenon without
any return anchor, with no claim of native realization.

## Replay and sources

Run python3 -I -B -O replay.py. It checks exact full and
scalar orders, the native signed triangle, all pairwise
depth-one controls, and the frozen carrier precision.
Predecessor JR3_joint_shift6_shift10_primary_clock.zip,
SHA-256 62bf43ed3ee775157e474f4b97bb170ed443856ce2be21844c6dad660978703c.
For the standard cyclic-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Published prior hard-shift clock proof: [#3651](https://github.com/Samsen879/a303656/blob/2f9f0546aa0f1de5c77e11617f7d35a79e0fd5f0/analysis/jr3-joint-shift6-shift10-octic-clocks/PROOF.md).
