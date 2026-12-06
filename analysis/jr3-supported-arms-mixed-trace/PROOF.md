# A mixed-trace certificate for the two supported Pell arms

Let \(B=1468363815\), \(Q=9110063\), and let \(k\) be the actual
full order of \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\).
Write \((u_j,v_j)^t=T^j(1,1)^t\) and \(R_s(j)=70u_j^2+4-s\).
On the remaining \(BQ\)-divisible orders outside the intrinsic
obstructions, \(47\nmid k\) and \(53\cdot89\nmid k\).
The 211 arm has \(89\mid k,\ 53\nmid k\), and the 179 arm has
\(53\mid k,\ 89\nmid k\). Work first with even orders, which force
the 211 phase \(56\bmod106\). Both arms force the 283 phase
\(42\bmod141\). The 179 phases are \(32,56\bmod89\).

A supported shift-6 mark has order \(m>1\) with prime support in
\(S=\{47,\ell\}\), where \(\ell=53\) or 89 on the corresponding arm.
The relevant phase representatives \(A\) modulo \(47\ell\) are
\[
\begin{array}{c|c|c}
\text{arm}& A\bmod\ell&A\\ \hline
211&3&1593\\
179&32&4037\\
179&56&2815
\end{array}
\]
All have \(A=42\bmod47\); both \(A\) and \(2A+1\) are units
at the two primes of \(S\).

## Scalar order and oriented phase using rational traces

Put \(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), and
\(\beta=(-6+\sqrt{-13})/7\). The identity
\(R_s=18-s+7(Y+Y^{-1})\) at \(Y=\lambda^{2j+1}\)
makes the two shift-6 targets \(\beta^{\pm1}\).
At a good inert prime \(p\equiv3\bmod4\), a hit requires
\((15/p)=(-13/p)=\epsilon\). The targets and \(\lambda\)
then lie in the cyclic torus of order \(N=p-\epsilon\).
In the following test assume \(m\mid N\), and set
\[
 D=N/\prod_{r\in S}r^{v_r(N)},\qquad
 C=\operatorname{rad}(m),\qquad
 E=Dm/C,\qquad L=(2A+1)E .
\]
Only division at the two specified clock primes is needed.
Define \(X_d=\lambda^d+\lambda^{-d}\) and
\(Z_d=\beta^d+\beta^{-d}\). These rational traces follow
the trace recurrences with respective traces \(8,-12/7\)
and common product 1.

An actual supported mark of exact order \(m\) matching the arm's
scalar locks exists at \(p\) **if and only if** the following
tests pass modulo \(p\):
\[
\begin{split}
 X_{2EC}&=2,\qquad X_{2EC/r}\ne2\quad(r\mid C,\ r\text{ prime}),\\
 Z_m&=X_m,\qquad Z_E=X_L,\qquad Z_{m+E}=X_{m+L}.
\end{split}
\tag{1}
\]
For the order test, a norm-one element has trace 2 exactly
when it equals 1 in the residue field. Thus the first line
says \(\operatorname{ord}(g^E)=C\).
Because \(E\) annihilates the part of \(\operatorname{ord}(g)\)
outside \(S\), and \(v_r(E)=v_r(m)-1\) for \(r\mid m\),
this is equivalent to the \(S\)-part of the scalar order being
exactly \(m\). It also excludes a scalar clock at any \(r\in S\)
absent from \(m\).

For orientation put \(x=\lambda^m,\ z=\lambda^L\).
Since \(z^2=(g^E)^{2A+1}\) has order \(C>1\), \(z\ne z^{-1}\).
The equality \(Z_E=X_L\) therefore picks a unique orientation
\(\beta_0\in\{\beta,\beta^{-1}\}\) with \(\beta_0^E=z\).
The first trace equality allows \(\beta_0^m=x\) or \(x^{-1}\).
The mixed trace resolves the sign by
\[
 \operatorname{tr}(xz)-\operatorname{tr}(xz^{-1})
       =(x-x^{-1})(z-z^{-1}),\qquad \operatorname{tr}(t)=t+t^{-1}.
\]
If \(x=x^{-1}\), the choices agree. Thus (1) gives \(\beta_0^m=x\)
and \((\beta_0/\lambda)^E=g^{AE}\). The latter has order \(C\),
so \(\beta_0/\lambda\) has exact order \(m\).
The cyclic torus now places it in \(\langle g\rangle\).
Its address \(a\) agrees with \(A\bmod C\) and pays the whole
part of \(\operatorname{ord}(g)\) outside \(S\), including 2 and 3.
This proves sufficiency. Conversely, an actual supported mark matching
the locks has full marked conductor at every shared clock because
the required phases are units there. The scalar \(S\)-part is
therefore \(m\), and its selected orientation gives all three traces.

In particular, when an orientation of exact order \(m\) is already
known, the single equality \((\beta_0/\lambda)^E=g^{AE}\)
enforces all the shared conductors and phases, since each side then has order \(C\) and \(A\) is
a unit at all clocks in \(S\). The mixed trace in (1)
allows the same certificate without first identifying that orientation.
For any fixed \(m\), the candidate primes divide the nonzero
trace integer \(7^m(X_m-Z_m)\). Factoring this integer gives a
finite candidate list, and (1) requires no factorization of \(p-\epsilon\).

## Exact selected terminal depth

The chosen root \(s_0=\beta_0^E\) lifts uniquely from \(z\bmod p\)
as a root of \(s^2-Z_Es+1=0\) in the \(p\)-adic Pell ring.
Its derivative is the unit \(s_0-s_0^{-1}\).
For split \(p\), lift in both coordinates, starting at \(z\)
and its inverse, which choose inverse roots.
The mixed trace then gives the exact terminal depth
\[
 \tau=v_p\!\left(
 Z_{m+E}-s_0^{-1}Z_m-(s_0-s_0^{-1})\lambda^m
 \right).
\tag{2}
\]
Indeed the expression is
\((s_0-s_0^{-1})(\beta_0^m-\lambda^m)\).
Thus \(\tau=v_p((\beta_0/\lambda)^m-1)\), even when the reciprocal
mark has the same order and the unmarked trace includes both depths.
The lifted quadratic is simple and uses only \(\sqrt{15}\) arithmetic.
Here \(a+1\) is a unit at every shared clock and is 1 modulo
the exterior part of \(h\). Hence the mate's exact order is \(h\).
When \(h>m\), the simpler rational depth \(v_p(Z_m-X_m)\) equals
\(\tau\), since its factor multiplying \(\beta_0^m-\lambda^m\) is
\(1-(\beta_0^m\lambda^m)^{-1}\), a unit as \(h\nmid m\).
Formula (2) also applies when \(h=m\).

At each scalar root \(R_6(j)\) has the same valuation as
\(g^{mj}-(\beta_0/\lambda)^m\), by simplicity of the original root
and \(p\nmid m\). Imposing \(j=0\bmod p^\tau\) gives exact depth
\(\tau\), since \(h\mid mj\) for \(h=\operatorname{ord}_p(g)\) and
odd-prime binomial lifting gives \(v_p(g^{mj}-1)>\tau\).
The depth is finite. A root of unity \(\beta_0/\lambda\) would make
\(\beta,\beta^{-1}\) algebraic integers with nonintegral trace \(-12/7\).
For odd \(\tau\), the retained zero digits and this depth lock
are compatible by CRT. Their primes are outside \(S\), and an eligible
shift-6 prime is distinct from the two retained primes and divides
neither retained period. In particular the inert clock prime 47
fails the Frobenius sign test.

This gives a certificate for uniform repair on either arm.
Conversely, for a **finite** menu covering an entire arm, saturate
the return order by the exterior scalar factors of its unsupported
marks, and by the powers \(p^\tau\) for its even terminal depths.
These are outside the two excluded clocks and preserve the arm.
The resulting even order \(K\) is actual at \(y_{K/2}\), where
\(\lambda^d=x_d+y_d\sqrt{15}\). Thus a finite menu that covers the
arm must supply a passing certificate with odd \(\tau\).
Even-arm coverage also covers odd orders by adjoining 2 to the order.
The order-one case gives no eligible prime, since \(R_6(0)=68\).

## Exact controls

The table gives the three offsets
\((Z_m-X_m,\ Z_E-X_L,\ Z_{m+E}-X_{m+L})\bmod p\).
The two extra phase targets for 24379 are controls on a genuine
order-53 mark, on the same scalar torus as the 211 test.

| \(p\) | \(m\) | \(A\) | Scalar test | Offsets |
|---:|---:|---:|---|---|
| 36830692343 | 47 | 1593 | fails at \(47^2\) | \(0,14426071440,24675248392\) |
| 24379 | 53 | 1593 | passes | \(0,7506,21308\) |
| 4451 | 89 | 4037 | passes | \(0,1928,2640\) |
| 4451 | 89 | 2815 | passes | \(0,1928,1465\) |
| 24379 | 53 | 1499 | passes | \(0,0,0\) |
| 24379 | 53 | 2157 | passes | \(0,0,8890\) |

In the last row the individual traces select opposite orientations.
The real order-53 root passes at \(A=1499\) and has \(\tau=1\).
A tied-depth control uses the real order-29 mark at 59 with
\(S=\{29\}\), \(m=29\), and \(A=8\). Formula (2) gives \(\tau=1\)
though \(v_{59}(Z_{29}-X_{29})=2\).
The previously certified prime 8723387 checks a label with both clocks
present, using \(m=47\cdot15467\), \(S=\{47,15467\}\), and \(A=427507\).
The three traces pass and \(\tau=1\). Its 15467 clock is exterior
to both target supports.
[Order-29 predecessor](https://github.com/Samsen879/a303656/blob/6e744ec9fcd032d9e8d9514288f56ec7552aa6e0/analysis/jr3-23squared-reciprocal29-repair/PROOF.md)

For the first two literal rows below use
\(\mathcal D=\{27,5,529,29,709,19,31,15467\}\) and
\(M_\ell=\operatorname{lcm}(y_d:d\in\mathcal D\cup\{\ell\})\).
For \(d\ge2\), the full order modulo \(y_d\) is \(2d\).
The norm gives the return at \(2d\); any proper divisor is at
most \(d\). Below \(d\), the off-diagonal entries require
\(y_d\mid y_v\), impossible by strict increase. At \(d\),
\(3y_d<x_d-1<4y_d\) excludes identity. Thus the exact order
modulo the lcm is the lcm of the \(2d\).

| Modulus | Exact \(k\) | Literal \(j\) | \(R_6\bmod p^2\) | \(R_{10}\bmod283^2\) | Forced shift-2 residual |
|---|---:|---:|---:|---:|---|
| \(M_{89}\) | 2381085861359521410 | 26629339463765432027044231770 | 358493195 at 24379 | 34526 | \(11\bmod211\) |
| \(M_{53}\) | 1417950007326456570 | 22701288060264596616399275100 | 13784747 at 4451 | 34526 | \(2\bmod179\) |

Both rows give depth one at shifts 6 and 10 while the required
shift-2 clock is incompatible. The exact scalar periods at
24379 and 4451 are 12190 and 2225, with complete phase pairs
\(10350,1839\) and \(400,1824\). Both mates fail \(5\mid k\). For the tied control at \(M=y_3\),
\(k=6\) and \(j=1382768566830\); the exact prime-square residues
for 211, 59 and 283 are \(19412,1239,34526\), respectively.

Run `python3 -I -B replay.py` for the certificates,
including both native arm controls. The exact tests apply at
unbounded labels. The displayed calculations concern the stated
primes, and existence of a uniformly repairing mark on either
arm remains open.

The finite-arm criterion and retained clocks are those of
[#3703, immutable proof](https://github.com/Samsen879/a303656/blob/9e3f6df404a2d331906696315aab001e2d4978e3/analysis/jr3-high3-47-phase-repair/PROOF.md).
The supplemental independent check tests the complete native
vector orbit for the small exceptional and retained primes
\(3,7,11,47,179,211,283\); none can supply shift 6.
Run `python3 -I -B check_small_primes.py` from this directory.
