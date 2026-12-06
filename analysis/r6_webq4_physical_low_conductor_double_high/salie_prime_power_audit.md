# Independent prime-power audit of the native Salié identity

Status: proved, including even prime exponents. This is an exact Fourier
identity, not a cancellation estimate for the remaining modulus sum.

Let n be an odd positive integer whose prime divisors are all 1 modulo 4,
let chi(x)=(x|n) be the Jacobi symbol (possibly imprimitive), and suppose
gcd(B,n)=1. For every integer A,

\[
T(A,B;n):=\sum_{x\bmod n}^{*}\chi(x)e_n(Ax+B\bar x)
=\sqrt n\,\chi(B)\sum_{v^2\equiv4AB\ (n)}e_n(v).             \tag{1}
\]

No squarefree or primitive-character hypothesis is imposed on n.

## Complete finite Fourier proof

Put Q(s)=sum_v e_n(sv^2+v). If d=gcd(s,n)>1, translating v by n/d
leaves the quadratic term unchanged modulo n and multiplies the linear
term by e(1/d). Thus Q(s)=0.

If gcd(s,n)=1, completing the square gives

\[
Q(s)=e_n(-(4s)^{-1})G(s;n),\qquad
G(s;n)=\sum_{v\bmod n}e_n(sv^2)=\sqrt n\,\chi(s).           \tag{2}
\]

The last identity is the *quadratic additive* Gauss sum identity. For
clarity, its prime-power reduction is

\[
G(s;p^a)=pG(s;p^{a-2})\quad(a\ge2),
\]

obtained by writing v=y+k p^(a-1) and summing k modulo p. The inner sum
forces p|y. Together with G(s;1)=1 and the classical prime Gauss formula
G(s;p)=(s|p)sqrt(p) for p=1 mod4, this proves (2) for all powers p^a,
including even a. CRT and quadratic reciprocity multiply the formulas;
all cross signs are 1 because every prime is 1 modulo4.

Detecting the root congruence additively and applying (2) now yields

\[
\begin{aligned}
R&:=\sum_{v^2\equiv4AB\ (n)}e_n(v)\\
&=\frac1n\sum_{s\bmod n}e_n(-4ABs)Q(s)\\
&=\frac1{\sqrt n}\sum_{s\bmod n}^{*}
   \chi(s)e_n(-4ABs-(4s)^{-1})\\
&=\frac{\chi(B)}{\sqrt n}\sum_{x\bmod n}^{*}
   \chi(x)e_n(Ax+B\bar x),
\end{aligned}
\]

where x=-4Bs. Here chi(-1)=chi(4)=1. This is (1).

In particular, for unit a,

\[
R(a;n):=\sum_{z^2\equiv-1\ (n)}e_n(az)
=\frac{\chi(a/2)}{\sqrt n}T(a/2,-a/2;n),                \tag{3}
\]

with division by2 in Z/nZ. This retains the actual one-dimensional
anti-diagonal pair of Salié frequencies; it does not create two independent
classical Kloosterman variables.

## Short exact independent verification and negative controls

Run `python3 -B verify_salie_prime_powers.py` from the work
directory. It works in Z[x]/Phi_n(x), representing sqrt(n) by the exact
quadratic Gauss polynomial G(1;n). Thus it does not use floating point
complex sums or square roots.

All seven admissible pairs (A,B)=(1,-1),(2,-2),(3,-3),(1,2),(0,1),(5,1),
(25,2) pass at each n=5,13,25,65,125,169,325. In particular the tests
include even prime exponents, odd exponents greater than1, CRT composites,
and nonunit A.

The first negative control is n=25: the *multiplicative-character linear*
Gauss sum sum_v (v|25)e_25(v) is exactly0, whereas G(1;25) and
T(1,-1;25) are nonzero. Substituting that imprimitive-character Gauss sum
for (2) would therefore give a false result. The second negative control
uses n=5,A=B=2 and detects omission of the factor chi(B)=-1.

This independently confirms the formula in
`full_salie_phase_interface.md`, with its original modulus
and prime powers. It supplies no bound for the signed two-endpoint sum;
the required cancellation remains a separate analytic gate.
