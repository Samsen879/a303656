# The depth-3550 synchronous coset

## Source and exact class

Use the complete receiver of [#3522 at its pinned head](https://github.com/Samsen879/a303656/blob/afc435d09a8298159a741ddc5a7795967ec367af/analysis/r9-02-d13-native-phase-bounds/PROOF.md).
Its hexadecimal SHA-256 is
`484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf`.
Let $m=22610$, $g=3^m$, $B=3^{92378}$, $A=(B-g)/2$, and $S=(B+g)/2$.
Write $\alpha=52A$, $\beta=26(U-B)$, $c=52S$ and $\gamma=\beta+c$.

For $q_d(X)=X^2-4d(X+\alpha)$, the actual genus-two curve and
its two quotient maps are
$$
D:\quad Y^2=(X+\alpha)q_\beta(X)q_\gamma(X),\qquad
x=\frac{X^2}{4(X+\alpha)},\quad
y_2=\frac{XY}{8(X+\alpha)^2},\quad
y_4=\frac{(X+2\alpha)Y}{8(X+\alpha)^2}.
$$
Their targets are
$E_2:y_2^2=x(\beta-x)(\gamma-x)$ and
$E_4:y_4^2=(x+\alpha)(\beta-x)(\gamma-x)$.
Both send $\infty$ to the elliptic origin. Their pushforwards on
degree-zero divisors, followed by the oriented component maps at 3,
define $\kappa$ on the full $\operatorname{Jac}(D)(\mathbf Q)$.
The Abel map is $\iota(Q)=[Q-\infty]$.

The original first source axis uses the literal $a_*$ in `axes.json` and
$$
d_*=2523089\,3^{19486}
 \prod_{j\in\{144,304,2736,5168,7344,8208,15504,46512\}}\Phi_j(3),
 \qquad b_*=A/a_*,\qquad t_*=S/d_*.
$$
Write $L_*=b_*-13a_*$, $M_*=b_*+13a_*$,
$T_*=t_*-13d_*$ and $V_*=t_*+13d_*$. The original chart gives
$Q_*=(4b_*^2-\alpha,32b_*^3T_*V_*)$ with images
$P_2=(L_*^2,L_*T_*V_*)$ and $P_4=(L_*^2,M_*T_*V_*)$.
Set
$$
\eta(X,Y)=\left(-\frac{\alpha X}{X+\alpha},\frac{\alpha^3Y}{(X+\alpha)^3}\right),
\qquad W=M_*-L_*=26a_*,
$$
$$
Q_+=\eta(Q_*)=(-2L_*W,4W^3T_*V_*),\quad
D_+=[Q_+-\infty],\quad
R_{3550}=515D_+.
$$
Substitution gives $X_++\alpha=W^2$ and the exact simultaneous
images $(-P_2,P_4)$. The replay checks these identities and the
genus-two equation in ordinary integers, so $R_{3550}$ is a rational
Jacobian class.

## Component labels and the two original fibres

Set $z=x-\beta$ and $(b_2,b_4)=(\beta,\beta+\alpha)$. At each
ternary node the model is $y_i^2=(z+b_i)z(z-c)$.
Here $b_i\equiv1\bmod3$ and $v_3(c)=m$. The model is split
multiplicative with $v_3(c_4)=0$ and $v_3(\Delta)=2m$, where
$c_4=16(b_i^2+b_ic+c^2)$ and $\Delta=16b_i^2c^2(b_i+c)^2$.
Choose $h_i(z)=\sqrt{z+b_i}\equiv1\bmod3$ on the completion at the node.
The coordinates
$$
u_i=2z-c+2y_i/h_i(z),\qquad v_i=2z-c-2y_i/h_i(z)
$$
satisfy $u_iv_i=c^2$. Use the orientation in which the node branches
give the component $v_3(u_i)\bmod 2m$. This is the split node resolution
of $uv=(3^{2m})\cdot\text{unit}$, where a section with
$0<v_3(u)<2m$ meets the component at that distance along the chain.
Points of nonsingular reduction have component zero.
[Split multiplicative component groups](https://johncremona.github.io/papers/ANTS08.pdf)

For an original positive integer point use
$L=b-13a$, $M=b+13a$, $T=t-13d$, $V=t+13d$, with the signed
physical interval and exact stock equations of #3522. The same chart
$Q=(4b^2-\alpha,32b^3TV)$ gives $x=L^2$ and the two quotient ordinates.
If $r=0$,
$T$ is a unit at 3 and both images avoid the node. For $r>0$,
$z=-T^2$ and $L,M$ are units. The quotient $y_i$ is $LTV$ or $MTV$.
If the corresponding physical root has residue $\epsilon_i\in\{1,-1\}$
modulo 3, then $y_i/h_i=\epsilon_i TV$. Thus
$u_i=-(V-\epsilon_iT)^2$, giving the oriented component
$$
\kappa_i(\iota(Q))=-2\epsilon_i\tau\pmod{45220}.
$$
Indeed $V-T=26d$, $V+T=2t$ and their valuations are $m-\tau$ and
$\tau$. The source anchor has $\tau=3124$ and residues $(2,1)$, so
its component pair is $(6248,-6248)$. Since $\eta$ changes only
the first quotient sign and both basepoints map to the elliptic
origins, this gives $\kappa(D_+)=(-6248,-6248)$ and
$\kappa(R_{3550})=(-7100,-7100)=(38120,38120)$ modulo $45220$.

The coset
$$
\mathcal C_{3550}=R_{3550}+
  \ker\!\left(\kappa:\operatorname{Jac}(D)(\mathbf Q)\longrightarrow
             (\mathbf Z/45220)^2\right)
$$
is nonempty. The original integer fibre must have $\epsilon_2=\epsilon_4$,
because the nonzero target differs from its negative. Equivalently,
$v_3(a)=m$ and $b$ is a unit, because $v_3(ab)=v_3(A)=m$.
If $b$ were divisible by 3, the unit
roots $L,M$ would have opposite residues. For the common sign
$\epsilon$, the component equation is $\epsilon\tau\equiv3550\bmod22610$.
Within the raw ranges $0\le\tau\le4732$ for $F=f_{34}$ and
$17881\le\tau\le22610$ for $G=f_{36}$, its solutions are
$(f_{34},3550)$ with residues $(1,1)$ and $(f_{36},19060)$ with
residues $(2,2)$. Both have $r=3550$. Applying the exact necessary
bounds $\tau\le3515$ for $f_{34}$ and $\tau\ge19097$ for $f_{36}$
from #3522 excludes both. In particular
$\iota(D_{\rm original\ integer})\cap\mathcal C_{3550}=\varnothing$.
[Immutable phase proof and replay](https://github.com/Samsen879/a303656/tree/afc435d09a8298159a741ddc5a7795967ec367af/analysis/r9-02-d13-native-phase-bounds)

At the common good prime 59 the quotient reductions of $R_{3550}$
are $(27,52)$ and $(56,0)$. Any Abel image of a curve point has
the same quotient $x$-coordinate in both factors. The distinct finite
coordinates rule out $R_{3550}$ itself as an Abel image. The full
intersection $\iota(D(\mathbf Q))\cap\mathcal C_{3550}$ remains open.

## Non-equivalence on this curve

The parameter residues at 59 are $(39,56,19)$. Over
$\mathbf F_{59}[s]/(s^2-10)$ the six branch points are
$\infty,20,53+2s,53-2s,38+4s,38-4s$. The replay uses the source
triple $(\infty,20,53+2s)$ and all 120 ordered triples of distinct
members as images. A projectivity is determined by the three
images and is accepted only if it permutes all six points. In the
displayed order the only permutations are the identity and
$(0\ 1)(2\ 3)(4\ 5)$, the latter induced by the reduction of $\eta$.

For the characteristic-zero upper bound, choose a place above 59 of a
field containing the branch points. The finite branch points are
integral and all six reductions are distinct. Write projective points
as $(x:y)$ and let $[P,Q]=x_Py_Q-y_Px_Q$. For any ordered triple
$(P,Q,R)$ the matrix
$$
\begin{pmatrix}
 y_Q[R,P]&-x_Q[R,P]\\
 y_P[R,Q]&-x_P[R,Q]
\end{pmatrix}
$$
sends it to $(\infty,0,1)$. Its determinant is, up to sign, the
product of its three pairwise brackets, all units at the place.
Constructing a characteristic-zero branch transformation from
source and target triples therefore yields a matrix with integral
entries and unit determinant. Its reduction realizes the same
permutation. Distinct branch reductions make specialization
injective on these permutations, giving the upper bound of two
reduced transformations.

The ratio of the regular differentials $dX/Y$ and $X\,dX/Y$ forces every
geometric curve automorphism to act by a projectivity on $X$.
The kernel consists of the identity and the hyperelliptic involution
$h_D:(X,Y)\mapsto(X,-Y)$. The displayed $\eta$ preserves the equation
by direct substitution and has order two. Thus the full group is
$\{1,h_D,\eta,h_D\eta\}\cong C_2\times C_2$. The two generators act
on the component pair by changing both signs and only the first
sign, respectively. The Abel basepoint change under $\eta$ contributes
zero since $\infty$ and $\eta(\infty)=(-\alpha,0)$ map to the elliptic
origins under both quotient maps.

Consequently the sign orbit $\{\pm7100\}^2$ is disjoint from the sign
orbits $\{\pm6248\}^2$ of the anchor, $\{\pm7420\}^2$ of the earlier
$r=3710$ class $-35D_+$, and $\{\pm7140\}^2$ of the $r=3570$
milestone class $8925D_+$. These are non-equivalences under every
self-birational automorphism of this smooth projective curve.
[Earlier $r=3710$ coset](https://github.com/Samsen879/a303656/blob/c2e74fc4eb0f6ba6e942072e59566cc992cd0160/analysis/r8-02-d13-exact-phase-restrictions/GLOBAL_SYNCHRONOUS_COSET.md)

## Controls

The compact index sets in `controls.json` specify two actual integer
$S$-stock choices, one at each fibre. The indexed product is $k$
on $f_{34}$ and $e$ on $f_{36}$, with the opposite factor obtained by
exact division of $N$. The program checks $ek=N$, $dt=S$, the true
valuations and both strict physical cuts. It reconstructs the local
roots at 3 to precision $3^{45224}$ and the original direction at 13,
and checks the radicands at 2, 31 and 47. In both controls the two
radicands have residues $(2,7)$ modulo 11, forcing failure of the
ordinary square gates. The replay records the local ternary component
pair $(38120,38120)$ only for those local lifts.
