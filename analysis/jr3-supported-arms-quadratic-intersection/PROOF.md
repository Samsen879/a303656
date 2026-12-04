# A quadratic torsion intersection for the supported Pell arms

Use \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(R_s(j)=70u_j^2+4-s\), and let \(k\)
be the actual full order at a modulus \(M\).
Put \(B=1468363815\), \(Q=9110063\).
The two remaining even arms have \(BQ\mid k,\ 47\nmid k\).
The 211 arm has \(89\mid k,\ 53\nmid k\), and the 179 arm has
\(53\mid k,\ 89\nmid k\). The phase \(42\bmod141\) at 283 is
forced by \(3\mid k\). Write \(S=\{47,\ell\}\) for the supported
clock set, with \(\ell=53\) on the 211 arm and \(\ell=89\) on the
179 arm. Combining \(42\bmod47\) with the retained shift-2 clock
gives \(A=1593\bmod2491\) or \(A=4037,2815\bmod4183\), respectively.
These representatives are units at both clocks.

## Two constraints in a fixed quadratic ring

Let \(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), and
\(\beta=(-6+\sqrt{-13})/7\). The two marked ratios are
\(\eta=\beta_0/\lambda\), with \(\beta_0=\beta,\beta^{-1}\).
At a good inert prime \(p\equiv3\bmod4\), the common Frobenius
sign \((15/p)=(-13/p)=\epsilon\) places the units in the cyclic
torus of order \(N=p-\epsilon\).
Write \(V_n(t+t^{-1})=t^n+t^{-n}\), with \(V_0=2,V_1=X\)
and \(V_{n+1}=XV_n-V_{n-1}\).

The two values of \(W=7(\eta+\eta^{-1})\) are the roots of
\[
 H(W)=W^2+96W+3084.
\]
Indeed they are \(-48\pm2\sqrt{-195}\).
For each good eligible \(p\), \(H\) has two distinct roots in
\(\mathbb F_p\) by the common Frobenius sign. At a fixed place for
\(\lambda\), each root of \(H\) specifies one of the two marks.
The trace of the translated mark is also linear in \(W\):
\[
 K_A(W)=7\bigl(\eta g^{-A}+(\eta g^{-A})^{-1}\bigr),\qquad
 K_0=W,\quad K_1=63W+96,\quad K_{A+1}=62K_A-K_{A-1}.
\]
For \(K_1\), use \(\operatorname{tr}(\eta\lambda)=-12/7\)
and the \(\lambda\)-trace recurrence of trace 8.
The \(A\)-recurrence follows from \(\operatorname{tr}(g)=62\).

Let \(m>1\) be a proposed label supported in \(S\), with \(m\mid N\).
Set
\[
 C=\operatorname{rad}(m),\qquad
 D=N/\prod_{r\in S}r^{v_r(N)},\qquad E=Dm/C .
\]
The exact test is the existence of **one root \(W\) of \(H\)**
satisfying
\[
 V_m(W/7)=2,\qquad V_{m/r}(W/7)\ne2\quad(r\mid C),\qquad
 V_E(K_A(W)/7)=2
 \tag{1}
\]
modulo \(p\), with \(r\) prime. Every polynomial evaluation can
be made modulo \(H\) in dimension two.

The first constraints mean \(\operatorname{ord}(\eta)=m\).
The last means \(\eta^E=g^{AE}\) since trace 2 forces the
underlying torus element to be 1. If \(r\in S\) divides \(m\),
the left side has \(r\)-order \(r\), and \(v_r(E)=v_r(m)-1\).
Since \(r\nmid A\), equality forces \(v_r(\operatorname{ord}(g))
=v_r(m)\). If \(r\in S\) is absent from \(m\), then \(r\nmid E\)
and equality excludes it from the scalar order. Thus \(m\mid h\)
for \(h=\operatorname{ord}(g)\). The cyclic torus puts the mark
in the actual orbit, \(\eta=g^a\). Now \(g^E\) has exact order
\(C\), so \(a=A\bmod C\), and \(a\) pays the whole exterior
part \(h_{\rm out}=h/m\). Conversely an actual supported mark
matching the scalar locks gives these equalities. This uses
the two conditions at the same root, as required by the
[mixed-trace predecessor](https://github.com/Samsen879/a303656/blob/9d2d2b8503aae3bf2c0356b8e1bd4f8783e2c9d1/analysis/jr3-supported-arms-mixed-trace/PROOF.md).

In particular \(D\) retains the entire available exterior part.
For a compatible mark, replacing \(D\) by a prime-to-\(S\)
integer \(\delta\) keeps the last equality exactly when
\(h_{\rm out}\mid A\delta\). At the real \(8723387\) control,
\(m=47\cdot15467,\ A=427507,\ h=3m\) and \(D=12\).
The selected root \(W=6420172\) passes with \(D=12\);
with \(\delta=1\), the last trace minus 2 is \(8723384\bmod p\).
This control uses the previously repaired exterior clock.

## One exact integer index for the joint constraint

For \(m>2\), define the real cyclotomic polynomial by
\(\Phi_m(t)=t^{\varphi(m)/2}\Psi_m(t+t^{-1})\).
In \(\mathcal R=\mathbb Z[W]/(H)\), put
\[
 F=7^{\varphi(m)/2}\Psi_m(W/7),\qquad
 G=7^E\bigl(V_E(K_A(W)/7)-2\bigr).
\]
Both reduce to linear elements. In the basis \(1,W\), put their
multiplication columns side by side as \([F,WF,G,WG]\).
The positive gcd \(I_{m,E,A}\) of its six two-by-two minors is
\([\mathcal R:F\mathcal R+G\mathcal R]\), by the integer lattice
index formula. The norm of \(F\) is nonzero because both complex
marked ratios have modulus \(\lambda^{-1}<1\). At an eligible
prime \(p\nmid m\), \(p\mid I_{m,E,A}\) is equivalent to the joint
test (1) with the given \(E\): the columns fail to span modulo \(p\)
precisely when both elements vanish at the same root of the split
quadratic. Modulo \(p\), the primitive polynomial certifies the
exact order. The calculation of \(I\) needs \(G\) only modulo
\(\lvert\operatorname{Norm}(F)\rvert\), which is one of the minors.
That norm is coprime to 7 since \(F=W^{\varphi(m)/2}\bmod7\)
and \(\operatorname{Norm}(W)=3084\). The adjugate puts the norm
times \(\mathcal R\) inside \(F\mathcal R\), and \(7^E\) is a unit
modulo the norm. Thus the normalized trace suffices for calculating
the index by binary recurrence even for large \(E\).

Here is a literal index computation on the 211 arm's label \(m=53\).
At \(p=24379\) the actual \(D=E=460\). Using
\(\Psi_{53}=1+\sum_{i=1}^{26}V_i\), one obtains
\[
\begin{array}{c|r|r}
 A& I_{53,460,A} & \text{common roots modulo }24379\\ \hline
 1593 & 1 & \varnothing\\
 1499 & 24379 &15471\\
 2157 & 1 &\varnothing
\end{array}
\]
The first row is the required phase. In the last row both separate
norms are divisible by \(24379\), but \(F\) vanishes at 15471
and \(G\) at 8812. The joint index detects the disagreement.
On the 179 arm, \(p=4451,m=89\) has \(E=50\); its primitive
root is 1017. The phase trace minus 2 is \(2523\bmod4451\)
for each of 4037 and 2815. The \(47^2\) scalar-conductor control
at \(36830692343,m=47\) also fails the joint test.
These are finite controls. In the general reduction \(E\)
still depends on the genuine ambient torus at each prime.

## Exact terminal parity from the selected root

Lift a passing \(W\) by Hensel in \(\mathbb Z_p\), using the
simple quadratic \(H\). At the lift,
\[
 V_m(W/7)-2=\eta^{-m}(\eta^m-1)^2,\qquad
 \tau=\tfrac12 v_p\bigl(V_m(W/7)-2\bigr).
 \tag{2}
\]
The two local choices \(\eta,\eta^{-1}\) at that root have equal
depth, so this is the selected depth even if the other \(H\)
root also has order \(m\). It is finite since the characteristic-zero
ratios are not roots of unity. At a compatible scalar root,
\(v_p(R_6(j))=v_p(g^{mj}-\eta^m)\) by the simple original root
and \(p\nmid m\). Impose \(j=0\bmod p^\tau\) to give exact
depth \(\tau\) by odd-prime lifting of \(g^{mj}-1\).
The smooth return condition and the retained zero prime digits
are compatible, so odd \(\tau\) gives the uniform arm repair.
The retained digit primes are outside \(S\) and paid by the selected
phase. The shift-6 prime is distinct from them and divides none of
the retained periods: the inert clock prime 47 fails the Frobenius
sign test and the bad prime 3 never divides \(R_6\).

For even \(\tau\), adjoining \(p^\tau\) to the return order freezes
that even depth. In a finite menu one can saturate these powers and
the unsupported clocks of all other candidates while preserving
the arm. Every such even saturated order \(K\) is actual at
\(y_{K/2}\). Thus a finite menu covers an entire arm exactly when
it supplies an odd-depth supported certificate.

Formula (2) gives \(\tau=1\) at the 24379 control with \(A=1499\),
at 8723387 with the exterior clock, and at \(59,m=29,A=8\).
In the last case the two marks have the same order and the selected
root is 50. The trace in (2) has valuation two at that one root.

## Native full-order replay

For \(\lambda^d=x_d+y_d\sqrt{15}\) and \(d\ge2\), the exact full
order modulo \(y_d\) is \(2d\). The norm gives the return at \(2d\);
an order below \(d\) would require \(y_d\mid y_v\) by the off-diagonal
entries, and \(3y_d<x_d-1<4y_d\) excludes the exponent \(d\).
The full order at an lcm of these moduli is the lcm of their orders.

With \(\mathcal D=\{27,5,529,29,709,19,31,15467\}\), let
\(M_\ell=\operatorname{lcm}(y_d:d\in\mathcal D\cup\{\ell\})\).
At \(M_{89}\) the order is \(2381085861359521410\). At the index
\(26629339463765432027044231770\), the residues are
\(R_6=358493195\bmod24379^2\), \(R_{10}=34526\bmod283^2\),
and \(R_2=11\bmod211\).
At \(M_{53}\) the order is \(1417950007326456570\). At
\(22701288060264596616399275100\), the residues are
\(R_6=13784747\bmod4451^2\), \(R_{10}=34526\bmod283^2\),
and \(R_2=2\bmod179\). The two shift-6 and shift-10 valuations
in each row are exactly one. In the separate tied control at
\(M=y_3,\ k=6,\ j=1382768566830\), the residues at shifts \(2,6,10\)
modulo \(211^2,59^2,283^2\) are \(19412,1239,34526\), all
of exact depth one. For the exterior control, using the same
lcms with exponents \(27,5,529,29,709,19,31,89\) gives
\(k=153946199092230\). At \(j=716863347175685303163047689563390\)
the residues at \(211^2,8723387^2,283^2\) are
\(19412,72195797618440,34526\), again all exactly at depth one.

Run `python3 -I -B replay.py`. The reduction and terminal
formula apply to every specified supported label. The existence
of an odd-depth certificate on either outstanding arm remains open.
