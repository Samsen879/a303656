# Separate extension: continuous sectors with bounded Steinberg support

Status: proved and independently audited after the frozen v21 theorem. This
file is separate from `LOCAL_SUPPORT_CONTINUOUS_PAYMENT.md`; that frozen theorem
is unchanged. The root and two independent agents have explicitly accepted the
mixed extension, including the finite-group representation, native HNF, source
normalization and all-cusp analytic interfaces. Its finite replay is independent
of the root's exact P1 operator replay.

All original coefficients, phases73/181, determinant24, common kernel, original
real band and every-window quantifiers are exactly those of the frozen theorem.
This extension uses its proved uniform all-cusp bound
\(\sum_a\int_T^{2T}|E_a(z,1/2+it)|^2\ll T\log^{17}(2+NT)/N\).

## 1. Canonical finite-group projectors

At a split prime \(p\ge5\), let \(G_p=\mathrm{SL}_2(\mathbb F_p)\),
let \(B_p\) be the upper Borel, let \(T_p\) be its diagonal torus, and
let \(w=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
In any unitary representation, write \(A_p\) for the invariant projector,
\(S_p\) for the central projector onto the Steinberg isotypic subspace,
and \(Q_p=I-A_p-S_p\).

No character/scattering convention is needed for these projectors. They are
central finite deck-group projectors, hence commute with the Laplacian and its
continuous part. The only irreducible representations with a Borel-fixed vector
are the trivial and Steinberg representations: the action on
\(\mathbb P^1(\mathbb F_p)\) is doubly transitive, so its permutation module
is the direct sum of the constants and one irreducible mean-zero module of
dimensionp. Frobenius reciprocity identifies the representations with a
Borel-fixed vector. Thus \(Q_p\) is exactly the no-Borel-fixed projector.
These two distinguished isotypic classes are invariant under conjugation by
\(\mathrm{GL}_2(\mathbb F_p)\), because such conjugation permutes Borels.

For squarefree \(d\), and \(s\mid d\), define the mixed projector

\[
\mathcal F_{d,s}
=A_0\prod_{p\nmid d}A_p\prod_{p\mid s}S_p\prod_{p\mid d/s}Q_p.
\tag{1}
\]

The factors commute. These projectors are mutually orthogonal, and
\(\sum_{s\mid d}\mathcal F_{d,s}=\mathcal E_d\). The integer \(s\)
is the product of the local Steinberg-type primes; it is not an unproved
identification with a global automorphic conductor. On the cusp permutation
module, the no-Borel-fixed part is also the union of the nonprincipal inducing
characters, but that identification is unnecessary for the proof.

## 2. Exact normalized operator for the original local event

Let \(D(g)=\mathbf1_{g_{11}g_{12}g_{21}g_{22}=0}\), and let
\(K_D=|G_p|^{-1}\sum_gD(g)\pi(g)\). The four zero-entry sets are the
four Borel translates; their only nonempty pair intersections are the diagonal
and anti-diagonal tori. Hence, exactly,

\[
K_D=\frac{(I+\pi(w))P_B(I+\pi(w))}{p+1}
 -\frac{2P_{N(T)}}{p(p+1)}.
\tag{2}
\]

The apparent use of \(w\) in both factors is harmless: \(w^{-1}=-w\),
while \(-I\in B\), so the Borel projector absorbs the distinction. The
formula is self-adjoint. On constants its value is
\(4/(p+1)-2/[p(p+1)]=2(2p-1)/[p(p+1)]\), exactly the original density.

On \(Q_p\), the Borel term vanishes, and therefore

\[
\|K_DQ_p\|\le\frac2{p(p+1)}.
\tag{3}
\]

On Steinberg, use the mean-zero permutation model on \(\mathbb P^1\).
Let \(v_\infty\) be the normalized Borel-fixed vector and
\(v_0=\pi(w)v_\infty\). Then
\(\langle v_\infty,v_0\rangle=-1/p\), and
\(u=v_\infty+v_0\) is normalizer-fixed with
\(\|u\|^2=2(p-1)/p\). Formula (2) becomes
\(|u\rangle\langle u|/(p+1)-2P_{N(T)}/[p(p+1)]\).
Its eigenvalue on the lineu is \(2(p-2)/[p(p+1)]\); on the other
normalizer-fixed directions it is \(-2/[p(p+1)]\); elsewhere it is0.
Thus

\[
\|K_DS_p\|\le\frac2p.
\tag{4}
\]

Centering \(D\) by its original density only subtracts a constant-representation
projector, so (3)--(4) also hold for the centered event.

## 3. The Gaussian and HNF transformations introduce no loss

Choose \(i_p^2=-1\) in \(\mathbb F_p\), and put
\(C=\left(\begin{smallmatrix}1&1\\i_p&-i_p\end{smallmatrix}\right)\).
For the ORIGINAL matrix
\(M=\left(\begin{smallmatrix}x+u&y+v\\v-y&x-u\end{smallmatrix}\right)\),

\[
C^{-1}MC=
\begin{pmatrix}x+i_py&u-i_pv\\u+i_pv&x-i_py\end{pmatrix}.
\tag{5}
\]

Its four-entry product is exactly \(m(m+24)\). Thus the original event is
the zero-entry event in (2), without replacing either norm equation.
For a native determinant24 HNF \(H\), put

\[
h_H=C^{-1}HC\operatorname{diag}(24^{-1},1)\in G_p.
\]

Right multiplication by the diagonal matrix preserves every zero-entry test.
Consequently the original local weight as a function of the group variableg is
\(D(\phi_C(g)h_H)\), where \(\phi_C(g)=C^{-1}gC\).
The associated convolution is the operator (2) in the twisted representation,
followed by a unitary right-translation factor. This argument does not require
each irreducible representation individually to extend toGL: GL conjugation
permutes Borels and therefore preserves the central types1,Steinberg,Q. The
norm argument may be made in the twisted unitary representation itself. The canonical central
projectors \(S_p,Q_p\) are stable under this GL conjugation and commute with
the translation. Hence their norm bounds (3)--(4) hold unchanged for EVERY
original HNF. This also follows from the unitary GL action on primitive cusp
vectors, which commutes with scalar rescaling of those vectors.

The literal phase/parity gate is a function only of the fixed216 residue.
Its normalized source operator has norm at most1. CRT factors the original
source operator into this fixed base operator and the local operators above.
Passing from SL to the projective quotient changes only the source count
\(I_N\); normalized averages coincide because both the coefficients and the
cusp module are invariant under the global sign. Original coincident-point
multiplicities are retained exactly as in the frozen source interface.

## 4. A sharper exact bound for the original centered scalar B_d

Retain the original coefficient
\(B_d=\sum_{r:d\mid r}\rho_v(r)y(r)G(r/d)\). The covariance identity
from the frozen theorem gives

\[
|B_d|\le
\frac{\mathbb E[|w_v|\prod_{p\mid d}|D_p-G_p|]}
     {\prod_{p\mid d}G_p(1-G_p)}.
\]

Insert the SAME original positive box majorant. For a retained prime, divide
its local covariance factor by \(G_p(1-G_p)(1-2/p)\). The c branch gives
\((1+c_p)/(1-2/p)\). The b branch gives the larger value

\[
\frac{1+b_p}{1-2/p}
=\frac{p(7p+1)}{(2p-1)(p-2)}\le\frac{20}3<7.
\tag{6}
\]

The first inequality is equivalent to
\((p-5)(19p-8)\ge0\), and is equality atp5. Outside the retained primes,
the same activated-box ratio is at most \(e^{20}\). Thus, with the SAME
absolute constant permitted in the frozen theorem,

\[
|B_d|\le C a_v(20/3)^{\omega(d)}\le C a_v7^{\omega(d)}.
\tag{7}
\]

No alteration of the original coefficient family is involved.

## 5. Source operator bound and every-window payment

Let \(N=216d\). In the actual cusp permutation module, for each native HNF,
the source vector after projection by (1) is

\[
I_NB_d\,\mathcal F_{d,s}
 \left(K_{0,H}\prod_{p\mid d}K_{p,H}\right)E^N(H i,t),
\tag{8}
\]

where all K are NORMALIZED finite-group averages. This is the indexed source
sum, not an approximation. The scalar \(B_d\) is common to the HNFs by exact
CRT. The physical factor2 and normalized pullback cancellation are those
already proved in the frozen source-operator interface.

Use (3)--(4), \(\|K_{0,H}\|\le1\), and the uniform all-cusp CM estimate.
The absolute continuous mass on a spectral dyad is at most

\[
C\frac{I_N}{N}|B_d|
 \prod_{p\mid s}\frac2p
 \prod_{p\mid d/s}\frac2{p(p+1)}
 T[1+\log(2+NT)]^{17}.
\]

Since
\(I_N/N=(I_{216}/216)\prod_{p\mid d}(p^2-1)\), the level factors are
bounded by an absolute constant times \(2^{\omega(d)}s\). Combining with
(7), then using the SAME two-endpoint multiplier and dyadic sum as before,
gives

\[
\boxed{
|\mathcal C_{d,s}(Z,H)|
\ll a_v14^{\omega(d)}s\sqrt H
       [1+\log(2+dX/H)]^{17}.
}
\tag{9}
\]

All quantifiers are those of the original real-window problem.

For the no-Borel-fixed sector at EVERY active prime, take \(s=1\). Summing
(9) over ALL original supports \(d\le v^{29}\), using
\(14^{\omega(d)}\le\tau_{14}(d)\), gives

\[
\left|\sum_{d\le v^{29}}\mathcal C_{d,1}\right|
\ll_C a_v X^{215/384}(1+\log X)^{30}=o(Ha_v).
\tag{10}
\]

The relative power saving is \(41/384\).

More generally, summing \(d=se\le D\), \(s\le S\), and dropping
coprimality only in the positive upper bound gives

\[
\sum_{d\le D}\sum_{s\mid d,\ s\le S}14^{\omega(d)}s
\le DS(1+\log D)^{13}(1+\log S)^{13}.
\]

Thus

\[
\boxed{
\left|\sum_{d\le D}\sum_{s\mid d,\ s\le S}\mathcal C_{d,s}\right|
\ll a_v\sqrt H\,DS(1+\log D)^{13}(1+\log S)^{13}
 [1+\log(2+DX/H)]^{17}.
}
\tag{11}
\]

Taking \(D=v^{29}\), \(S=v^{13}\), gives
\(O_C(a_vX^{127/192}(1+\log X)^{43})=o(Ha_v)\).
Every continuous component with at most thirteen local Steinberg-type primes
is included, regardless of how many no-Borel-fixed primes occur within the
original support. More generally \(S=v^\kappa\) is paid for every fixed
\(\kappa<41/3\).

The union with the frozen v21 complement is formed orthogonally: first take
all \(d\le v^{21}\), then only the mixed sectors with \(d>v^{21}\) and
\(s\le v^{13}\). There is no double counting. Its unpaid continuous part
has simultaneously

\[
v^{21}<d\le v^{29},\qquad s>v^{13}.
\]

The original cuspidal band remains unproved. This extension gives no claimed
sign or cancellation on that residual space.
