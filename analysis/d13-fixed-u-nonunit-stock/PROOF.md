# Fixed-U D=13 corner stock and the nonunit 13 branch

Write \(Z_\pm=(b\pm13a)+i(t\pm13d)=2\pi W_\pm\) with
\(\pi=3+2i\). The original frozen axes are positive, \(ab=A\), \(dt=S\),
and \(A=(B-C)/2,\ S=(B+C)/2,\ B=3^{92378},\ C=3^{22610}\).
We retain the native \(3-2i\) direction, the ordinary height
\(B<U\le V=\lfloor\sqrt{2B^2+25}\rfloor\), and both heads.
The two actual raw norms are \(N_\pm=(U\pm B)/2\).

## The entire nonunit branch has the same linked graph

Here \(v_{13}(A)=1\) and \(S\) is a 13-unit. Native integrality requires
\(3(b-13a)+2(t-13d)\equiv0\bmod13\).
As \(t\) is a unit, \(b\) is a unit and consequently \(v_{13}(a)=1\).
In this direction \(t\equiv5b\bmod13\).
The two transformed corners are congruent to \(b+i t\);
evaluation at \(i=-5\) yields \(2b\ne0\bmod13\).
Since \(2\pi\) is a unit on that component, \(\bar\pi\nmid W_\pm\).
Writing \(e_\pm=v_{13}(N_\pm)\) gives
\[
 W_\pm=\pi^{e_\pm} C_\pm,\qquad 13\nmid N(C_\pm).
\]
At most one \(e_\pm\) is nonzero, because \(N_+-N_-=B\).

For a second native point at the *same* \(U\), the exponents \(e_\pm\)
are unchanged, and the conjugate prime is still forbidden.
Thus \(\lambda_\pm=W'_\pm/W_\pm=C'_\pm/C_\pm\) are norm-one
13-adic units. A reduced Gaussian denominator has no prime over 13,
even if the raw norm is 13-divisible. A Gaussian norm circle at
\(N_\pm\) permits \(e_\pm+1\) allocations \(\pi^j\bar\pi^{e_\pm-j}\) for
each allocation away from 13; exactly \(j=e_\pm\) survives the native
direction. This is an exact exclusion on the whole integer circle.

The common transformed nonzero isotropic vector forces
\(\lambda_+\equiv\lambda_-\bmod13\); they agree in its nonzero component
and the other split components are reciprocal. To recall the linked
calculation, set \(\lambda_-=u+iv\), \(M_0+iN_0=\lambda_-Z_+\),
\(L_0+iR_0=\lambda_-Z_-\). Expanding real sums and differences gives
\[
 M_0^2-L_0^2-52A=52v(Cv-u(at+bd)).
\]
The bracket reduces to \(-dM_0\), a unit. If \(H=\lambda_+/\lambda_-=h+iw\),
then \(h-1=-w^2/(h+1)\) and the change in the upper real square has leading
term \(-2M_0N_0w\). Both readings are units. For \(v\ne0\) this gives
\(v_{13}(w)=v_{13}(H-1)=1+v_{13}(v)\) and
\(w/(13v)\equiv-2d/N_0\bmod13\). If \(v=0\), then \(H=1\); positive widths
and sums leave only the identity. As at the unit anchors, at each step
incrementing the upper rotation by a Cayley slope \(13^j\delta/2\)
produces the same unit square derivative and gives exactly one lift.
The signed relation and depth theorem therefore cover *all* native
fixed-U anchors on these frozen axes.

## Actual stock and a global width gap

Write \(\lambda_\pm=\nu_\pm/\eta_\pm\) in coprime Gaussian integers.
Then \(\eta_\pm\mid W_\pm\), and the two denominator norms are coprime
as integers: \(\gcd(N_-,N_+)\mid B\), and the original 3-head removes 3.
No inert or ramified Gaussian prime can divide a reduced norm-one
denominator, and it can use at most one orientation of a split prime.
For a factorization-free bound, put
\[
 g_\pm=\gcd(|\Re C_\pm|,|\Im C_\pm|),\qquad
 T_\pm=\operatorname{odd}(N(C_\pm)/g_\pm).
\]
Then \(N(\eta_\pm)\mid T_\pm\). At a split rational prime the two
valuations of \(C_\pm\) are \(a,b\); dividing its norm by its rational
content leaves exponent \(\max(a,b)\), valid for either orientation.
The other rational primes impose no denominator requirement.

For two distinct native points with the same \(U\), put
\(q=13^k\), where their lower quotient is \(1\bmod q\) and \(k\ge1\).
The linked depth law puts the upper quotient in the same branch and with
the same depth. Neither quotient is the identity. For \(k=0\) the
inequality below holds for any two distinct points. Indeed an exact
identity on one side forces the other by the same-base square equation
and signs. If \(D_\pm\) are any stock caps \(N(\eta_\pm)\le D_\pm\),
\[
 |\Delta W_\pm|^2\ge q^2 N_\pm/D_\pm .
\]
To prove this, write \(W_\pm=\eta_\pm H_\pm\), so that
\(\Delta W_\pm=H_\pm(\nu_\pm-\eta_\pm)\); the nonzero Gaussian difference
in parentheses is divisible by the rational integer \(q\), since its
denominator is a 13-adic unit. In literal axes this yields
\[
 (\Delta b)^2+169(\Delta a)^2+(\Delta t)^2+169(\Delta d)^2
 \ \ge\ 26q^2(N_-/D_-+N_+/D_+).
\]
The equality converting the left side into
\(26(|\Delta W_-|^2+|\Delta W_+|^2)\) follows by adding squared
differences of the two transformed corners. This gives an exact
one-point test inside any admissible \((a,d)\) box and any lower residue
class, using the diameter with \(b=A/a,t=S/d\). It also works with
caps on selected transfer stock and needs no factorization of full
corner norms.

In a common lower residue class with \(k\ge1\), each primitive
Cayley slope has a nonzero coordinate divisible by \(q\).
Its reduced denominator norm is at least \((q^2+1)/2\): the Cayley
numerator and denominator can cancel at most \(1+i\), exactly once
if both slope coordinates are odd. Consequently
\(q^2+1\le 2\min(D_-,D_+)\).
For a full-stock statement use \(D_\pm=T_\pm\).
The ordinary height gives \(N_\pm\le(V\pm B)/2\).

## Actual controls and remaining scope

The independent replay reconstructs both pinned seven-row integers
from their real axes. It checks Gaussian integrality, both signed
norms and their difference, both heads, ordinary height, 49 exact
valuations and 42 inert tests for each point.
At tag 1694572635 the norm exponents are \((1,0)\), and the exact
ratios \((N_-/T_-,N_+/T_+)\) are \((13,34)\). Thus the width bound
uses \(26\cdot47q^2\) and the full stock cap excludes \(k\ge19783\).
At tag 337744603 those data are \((0,0)\) and \((17,2)\), with the
same cutoff. For the nonunit tag, the raw Gaussian factor flip
\(\bar\pi W_-/\pi\) is an actual integral same-norm corner, but its
transformed vector is zero mod 13 and fails the native direction.
For both tags the actual lower corner rotation by \(i\) has unique
upper rotation \((156,1)\bmod169\), verified by independent
one-digit enumeration. This establishes a local control only.

These bounds do not decide all low-depth broad-height boxes. In that
part of the integer problem one still has to intersect the exact
linked upper with the reduced Gaussian denominator inventory and
reconstruct positive axes satisfying the original checks. No new
physical fixed-U point is asserted.
