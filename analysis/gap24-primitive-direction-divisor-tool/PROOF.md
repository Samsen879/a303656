# Two-vector divisor bound for the separated native gap-24 overlap

Use either original phase \(73,181\bmod216\) separately, \(m=3\bmod5\), the primitive top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and \(Qw-uz=6\). Write the two vectors in the determinant constraint as \(a=(Q,u)\), \(B=(-w,z)\). The two represented vectors are \(r=a+B,\ s=a-B\), so
\[
 a\cdot B=-6,\qquad |r|^2=m,\qquad |s|^2=m+24 .
\]
Keep each true anchor \(q\in[X^b,2X^b)\), split with \(q\mid m(m+24)\), \(\beta/2<b<\beta<1/87\). The positive label magnitude is the exact original \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) with the complete optional Brun polynomial. Set \(H=CX^{2/3},\ L=1+\log X,\ a_0=A+36/A-12\). At a real start in \(J=[U,V]\subset[X/3,X]\), its support is
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty).
\]
In this chart the last cut is automatic for large \(X\). The inherited native first mean is \(\mu=\mathbb E_JF_3\asymp H/L^2\) for \(|J|\ge(\log\log X)X^{17/20}\), and \(0<w_q\ll(1+\log L)/L\). [Native first-mass inputs](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

Take distinct tops \(a,a'\). Orient the primitive displacement \(v\) so \(a'-a=pv\) with integer \(p>0\). Define \(h=\det(v,B'-B)\), the actual transverse displacement of the bottom. Then for any fixed \(0<\epsilon\), \(1\le R\le X^{1/3}\), and \(K\ge0\), the part of the sharp ordered overlap supported on \(|v|\le R,\ |h|\le K\) satisfies
\[
 \mathcal P(R,K)\ll_\epsilon
   \mu^2 X^{\epsilon-2/3}L(1+\log L)\,
              R^2(1+\min(K,\sqrt X R)).
 \tag{1}
\]
The same bound holds for any subset of those physical label pairs. Taking \(K\) unrestricted gives \(o(\mu^2)\) for \(R\le X^{1/18-\rho}\) for any fixed \(0<\rho<1/18\). This pays short **primitive** top displacement even when actual pivot separation is of order \(\sqrt X\), both physical represented directions are separated, and the transverse displacement \(h\) itself is of order \(\sqrt X\). In particular the construction in Section 2 lies inside this new subfamily and outside the previous angular and small-offset removals.

## 1. The exact two-vector factorization

Fix the first physical address \(a,B\), the primitive direction \(v\), and \(h\). Choose any integral \(v_1\) with \(\det(v,v_1)=1\). All integral partners with the given displacement data can be written uniquely as
\[
 a'=a+pv,\qquad B'=B+h v_1+\ell v,\qquad p,\ell\in\mathbb Z,\quad p>0.
\]
Let \(D=v\cdot v\). The native defect \(a'\cdot B'=a\cdot B=-6\) yields
\[
 \begin{aligned}
 (D p+a\cdot v)(D\ell+(B+h v_1)\cdot v)
    &= (a\cdot v)(B\cdot v)-h\,\det(v,a),\\
             (a'\cdot v)(B'\cdot v)&=N(v,h).
 \end{aligned}
 \tag{2}
\]
For the first identity, expand the product and subtract \(D(a'\cdot B'-a\cdot B)\). The remaining term uses \(D(a\cdot v_1)=(a\cdot v)(v_1\cdot v)+\det(v,a)\det(v,v_1)\). Thus the right side of (2) is independent of the chosen \(v_1\). This uses both simultaneous representations, through their common fixed norm defect.

The right side is nonzero on every admissible partner with \(|v|\le R\), for large \(X\). In fact \(a'\) is primitive and \(|a'|\gg\sqrt X\). Its only primitive perpendicular vectors have length \(|a'|\). Likewise \(\gcd(B'_1,B'_2)\mid6\) from the dot-product constraint, and \(|B'|\gg\sqrt X\) from \(m'=|a'|^2+|B'|^2-12\asymp X\) in the physical window. A primitive perpendicular to \(B'\) therefore has length at least \(|B'|/6\). The zero-product case of (2) has no partners in the stated \(R\)-range, even if an integer \(h\) makes \(N(v,h)=0\).

Every signed factorization of \(N(v,h)\) determines at most one \(p,\ell\). The actual \(h\)'s obey \(|h|\ll\sqrt X |v|\), and \(|N(v,h)|\ll X|v|^2\). For fixed \(v,h\) the divisor bound therefore gives \(O_\epsilon(X^\epsilon)\) possible partners. Summing the \(O(R^2)\) primitive directions gives the factor \(R^2(1+\min(K,\sqrt X R))\), up to fixed constants. The same factor estimate applies when the primitive displacement of the bottom is prescribed instead. This follows by interchanging the two rows of the dot-product identity while retaining the physical chart. The lattice count is pointwise at every real start for a fixed first physical address. Each partner bottom has only \(O_b(1)\) true anchors because their distinct primes divide \(m'(m'+24)=O(X^2)\). This counts actual labelled partners without an independence assumption. Restoring the weight upper bound and integrating in the original identity
\[
 \mathcal P_{\mathcal E}=
 \sum_i\frac{w_i}{|J|}
 \int_{I_i}\sum_{j:(i,j)\in\mathcal E} w_j{\bf1}_{I_j}(Z)\,dZ
\]
proves (1), since the first masses sum to at most \(\mu\asymp H/L^2\). All residues, private-anchor exclusions and absolute direction restrictions can be retained as further masks. Both original physical time atoms are used. The unrestricted-\(h\) exponent comes from the \(X^{1/2}R^3\) incidence cost; beyond \(R=X^{1/18}\) this proof by itself has no power saving.

## 2. A synchronized native family in the middle overlap

This family has equal minor top coordinates, primitive displacement \(v=(1,0)\), and genuinely macroscopic transverse displacement. It realizes distinct private anchors in the original phase on each side. Use \(\Delta=X^{7/8}\), \(J=[(X-\Delta)/2,(X+\Delta)/2]\), \(C=1\), and \(\gamma=8/25\).

For parameters \(c,d,\kappa=t/d\), with integral \(c,d,t\), define at a shared minor coordinate \(u\)
\[
 Q=cu+d,\qquad w=(tu+6)/d,\qquad z=(tQ+6c)/d.
 \tag{3}
\]
Choose \(u\equiv656\bmod1080\) and \(tu\equiv-6\bmod d\), with \(\gcd(t,d)=\gcd(d,1080)=1\). Then \(Qw-uz=6\), and \(\gcd(Q,u)=1\) since \(\gcd(d,u)\mid6\) and \(\gcd(d,6)=1\). Choose \(d\equiv659-656c\bmod1080\), and \(t\equiv 2-2c+jd\bmod1080\). The original top and the actual bottom modulo 1080 are respectively \((659,656)\) and \((2+jQ,2+ju)\). This follows from (3), \(z=cw+t\), and invertibility of \(d\bmod1080\). The choices \(j=270,100\) give the required phases 73 and 181 respectively with \(m=3\bmod5\).

Use \(c_0=2,d_0=427,t_0=427j-2\) on the source ray. On the partner ray use \(c_1=5\) and \(d_1=619\cdot1081^e\asymp X^\gamma\), with \(e\ge0\) chosen by this condition. All prime factors of \(d_1\) are among \(619,23,47\), and \(d_1\equiv619\bmod1080\) is coprime to \(427\). In addition to its native residue, choose \(t_1\equiv1\bmod(619\cdot1081)\), which gives a fixed mesh in \(t_1\) and ensures \(\gcd(t_1,d_1)=1\). The polynomial \(M(c,d,t;u)=|(Q-w,u+z)|^2\) is
\[
 M=(1+c^2)(1+\kappa^2)u^2+
       2\left(c d(1+\kappa^2)+6\kappa(1+c^2)/d\right)u
       +(d-6/d)^2+(\kappa d+6c/d)^2 .
 \tag{4}
\]
The companion is \(M+24\).

Here is the choice of \(t_1\) and of the common \(u\) at the true gap \(H\). Let \(u_0\asymp\sqrt X\) solve \(M(c_0,d_0,t_0;u_0)=X/2\) on the positive increasing branch, and write \(\kappa_*=\sqrt{5(1+(t_0/d_0)^2)/26-1}\). At \(\kappa_*\) the quadratic coefficients in \(u\) agree. At the fixed \(u_0\) the derivative of the partner norm with respect to \(\kappa_1\) is \(\asymp X\) near \(\kappa_*\). Choose the real \(\kappa_1\) giving \(M_1(u_0)-M_0(u_0)=H/3\); it differs from \(\kappa_*\) by \(O(d_1/\sqrt X)\). Then round \(t_1=d_1\kappa_1\) to the above fixed congruences. This changes \(M_1(u_0)-M_0(u_0)\) by \(O(X/d_1)\).

Write the rounded difference as \(\mathscr D(u)=\alpha u^2+\beta u+\zeta\), with \(\beta\asymp d_1>0,\ |\zeta|=O(d_1^2)\). Its derivative is \(-\beta+o(d_1)\) at \(u_0\), by substituting \(\mathscr D(u_0)=O(H+X/d_1)\), and is still \(\asymp-d_1\) on an \(O(X/d_1^2)\) neighborhood. On that neighborhood there is a real \(u_*\) giving \(\mathscr D(u_*)=H/3\). This follows by choosing a sufficiently large fixed constant in the neighborhood width; the possible movement of \(\mathscr D\) then dominates the rounding error. The physical norm at \(u_*\) differs from \(X/2\) by \(O(X^{3/2-2\gamma})=o(\Delta)\).

We next impose the literal anchors, with either assignment \(q\mid M_0+\delta,\ q'\mid M_1+24-\delta\) for \(\delta\in\{0,24\}\) and each anchor missing both norms on the other side. Each norm polynomial is a sum of squares of affine functions. For the source the cross determinant of its two affine coefficient vectors is a nonzero fixed rational for both norms. For the partner it is nonzero for large \(X\): for \(M_1\) it is \([6(c_1^2+1)-(d_1^2+t_1^2)]/d_1\), and for \(M_1+24\) it is \([-6(c_1^2+1)-(d_1^2+t_1^2)]/d_1\). Thus outside primes dividing the leading coefficient, denominators or cross determinant, each norm polynomial has two roots at a split prime. There are also no common complex roots between either source norm polynomial and either partner norm polynomial for sufficiently large \(X\). At each bounded source root, the partner constant term is \(\asymp d_1^2\), the linear term is \(O(d_1)\) and the quadratic term is bounded. The cleared resultants and other excluded integers are nonzero and \(X^{O(1)}\). Only \(O_b(1)\) primes of the anchor dyad can divide them. The dyad has \(\asymp X^b/L\) split primes by the prime number theorem in the fixed progression \(1\bmod4\), so choose two distinct anchors outside them. CRT then enforces the two real gates privately and the exact conditions of (3) with spacing \(O(d_1q q')\) in the same \(u\).

Choose the allowed common \(u\) nearest to \(u_*\). Its effect on the norm difference is \(O(d_1^2 X^{2b})=o(H)\) since \(\gamma+b<1/3\); the derivative remains \(O(d_1)\) along this adjustment. Its effect on either norm is \(O(X^{1/2+\gamma+2b})=o(\Delta)\), so both supports are inside \(J\). We obtain \(m'-m=(1/3+o(1))H\) and exact positive sharp overlap in the original middle band.

For the source the limiting \(\kappa\) values are near 270 or 100, and for the partner near 118 or 44. Each top has \(A\sim X/(2(1+\kappa^2))\) strictly in the high-top range, and the actual pivots and top norms are macroscopically separated because the two \(c\)'s and \(\kappa\)'s differ and \(u\asymp\sqrt X\) is shared. At the chosen bottom the projection of \(B'=(-w',z')\) onto the perpendicular to the top, in units of its top length, is \(\kappa_1+O(X^{-1/2})\); the same holds on the source. The only possible extra bottom in \(J+[0,H]\) would come from the opposite sign. That shift would require \(2\kappa_1\) or \(2\kappa_0\) within \(O(\Delta/X)\) of an integer. The source is at fixed positive distance, and \(\kappa_1\to\kappa_*\), which is irrational here. Indeed the reduced rational value of \(\kappa_*^2=5(1+(t_0/d_0)^2)/26-1\) has odd valuation at 13 in both cases; directly \(1+(t_0/d_0)^2\not\equiv0\bmod13\). Thus the opposite shift is absent for large \(X\). The finite replay checks uniqueness before any marks are applied.

The two limiting top angles are \(\arctan(1/2)\) and \(\arctan(1/5)\). Within either row the limiting directions of both represented legs, modulo \(\pi\), are within \(1/40\) of the top angle plus \(\pi/2\). Consequently every represented leg of one row is separated by a fixed angle from both legs of the other, even modulo \(\pi\). Yet \(v=(1,0)\). Finally \(h=z'-z\sim(5\kappa_*-2t_0/d_0)u\asymp\sqrt X\), since \(25\kappa_*^2-4(t_0/d_0)^2>0\) for these parameters. In (2) the transverse term is genuinely nonzero. This family survives the nearby-pivot, near-top-norm, angular and overlap-edge removals. The single-pair overlap is \((2/3+o(1))H\,w_iw_j/\Delta>0\), with both original cut atoms. It supplies native instances of (1) with unrestricted transverse displacement.

## Remaining scope and offline control

The bound is a new positive sharp-overlap estimate for restricted primitive displacements. The full \((215/112)\mu^2\) weighted overlap threshold remains open on its complement. The conditional divisor incidence is uniform in the real start. The overlap estimate and any residue-zero consequence are start-averaged. [Previous angular family](https://github.com/Samsen879/a303656/blob/d497ab8e0a09f5b91965da6100daaa0be7fc8aae/analysis/gap24-anchor-represented-angular-bands/PROOF.md) · [Sharp-overlap threshold](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md)

The local source pins are as follows.

- Native first-mass inputs. bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- Historical physical complement. cd9b412dbe2b4069fa67c5a1ab2727f22db6e3d9ab01eaebdcb747bd1d89c755
- Previous anchor-conditioned direction result. 483b5f57367f9cecf24f6ad5abd1a6be661a7af3b3d52b2f31555357d64a123b

The replay constructs actual synchronized native rows in both phases for both allocations of private anchors. It verifies separated physical legs, the exact two-vector factor with nonzero \(h\), the two physical atoms, and a true one-bottom overlap including a rational clipping check. The growing-family and incidence estimates use the proof above.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
