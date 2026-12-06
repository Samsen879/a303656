# Paired short coefficients exclude complete D13 trace bands

Fix the complete original receiver \(U\) of tag 337744603.
Write \(B=3^{92378}\), \(g=3^{22610}\), \(A=(B-g)/2\),
\(S=(B+g)/2\), \(C=13A\), and \(K=26U\).
The true stock modulus is \(m=C/g\), a 110583-bit integer.
It is coprime to \(3S\). The original label factors satisfy
\(N=S/(gFG)\) exactly.

A literal label-F donor has
\(d_0=3^{22610-\tau_0}F e,\ t_0=3^{\tau_0}G k,\ ek=N\).
For any literal label-G mate, reduce \(k'/e=u/v\). Then
\(u\mid k,\ v\mid e\) and
\[
\lambda=r/s=3^{\tau'+\tau_0-22610}u/v,\quad
d'=t_0s/r,\quad t'=d_0r/s,\quad e'k'=N.
\]
The construction covers all original phases and arbitrary stock
splittings. The same formulas hold with F and G exchanged.
Both \(r,s\) are units modulo \(m\).

## A single pair of integer certificates for a whole trace progression

Authenticate a literal reference plus pair \(d_*t_*=S\).
Its minus trace at the fixed receiver is
\[
W_c=K-169d_*^2-t_*^2.
\]
Consider the address family
\[
\mathcal B(W_c,d_0,Q)
 = \{\, W_c+d_0^2 q\bmod m \;:\; q\in\mathbb Z,\ |q|\le Q\,\}.
\]
The step \(d_0^2\) is a unit, and \(2Q<m\) makes all \(2Q+1\)
addresses distinct.

For an actual candidate the trace condition is the homogeneous
identity modulo \(m\)
\[
(r^2-z_1s^2)(r^2-z_2s^2)+q r^2s^2\equiv0,\qquad
z_1=(t_*/d_0)^2,\quad z_2=(13d_*/d_0)^2 .
\]
The two roots follow from the literal product \(d_*t_*=S\).
The sign of the \(q\) term is positive because the mate's
plus trace is \(K-W_c-d_0^2 q\).

Suppose one root is represented by a small positive rational
\(f/g_0\) modulo \(m\), with \(g_0\) a unit. For the other root \(z\)
take adjacent extended Euclidean lifts \((a_1,b_1),(a_2,b_2)\),
so that \(a_i\equiv b_i z\pmod m\) and
\(a_1b_2-a_2b_1=\pm m\). Neither \(b_i\) needs to be a unit.
For each \(i\), form
\[
P_i=(g_0 r^2-fs^2)(b_i r^2-a_i s^2)
                 +qg_0 b_i r^2s^2 .
\]
A candidate has \(m\mid P_i\) by multiplication of the two
authenticated modular factors. This avoids any cancellation of
a possibly nonunit Euclidean denominator.

To certify small absolute magnitude use the original fixed-\(U\)
signed height windows. For each physical plus pair \(T=t-13d\),
the cuts with nonzero \(L\) give \(T^2\le26(U-B)-1\).
Writing \(x=d/\sqrt{S/13}\) then gives \(1/2<x<2\), using
\(7U<10B\) and \(S\ge B/2\). This applies to both the authentic
donor and any physical mate. Hence \(13/4<r/s<52\), while the
full phase range gives \(r\le R_0=3^{\tau_0}k\),
\(s\le H_0=3^{22610-\tau_0}e\).
The replay uses the integer rectangle
\[
R=\min(R_0,52H_0),\qquad H=\min(H_0,\lfloor4R_0/13\rfloor).
\]
For expanded coefficients \(c_{i0},c_{i1},c_{i2}\) at \(q=0\),
define the exact safe endpoint
\[
Q_i=\left\lfloor
\frac{m-1-|c_{i0}|R^4-|c_{i1}|R^2H^2-|c_{i2}|H^4}
     {|c_{i0}|R^2H^2}
\right\rfloor .
\]
For the common radius \(Q=\min(Q_1,Q_2)\), both \(|P_i|<m\).
Thus both polynomials vanish over the integers for every actual
candidate in the whole progression.

Now eliminate the common offset. The exact linear combination is
\[
b_2P_1-b_1P_2
=(b_1a_2-b_2a_1)(g_0r^2-fs^2)s^2 .
\]
The determinant is nonzero. Therefore \(g_0r^2=fs^2\),
and substituting into either integer polynomial gives \(q=0\).
This is an entire-family certificate with no loop over trace
addresses, phases or stock allocations. If \(f/g_0\) is not a
rational square there is no candidate. Otherwise the only
positive ratio is its exact rational square root. The original
phase, owner divisors, \(e'k'=N\), physical windows and signed
square tests are still paid for that sole candidate.

## Three literal bands

The only input is the immutable #2339 AXES file. The F donor
is the existing phase-1431 seven-row receiver. The actual label-G
control at phase 21186 keeps its own receiver 555970075. Both
have exact original products, ordinary height, the two original
Gaussian norms, the two heads and 42 inert gates. Their actual
signed axes are checked against both fixed target endpoint windows.
The original F anchor also pays every marked valuation.

| Donor | Centre computed at fixed \(U\) | Bits of \(Q\) | Sole allowed ratio | Original integer result |
| --- | --- | ---: | --- | --- |
| F | its original minus trace | 27284 | \(13\) | whole band empty |
| F | trace of the actual G plus axes | 27263 | \(212139/6529\) | whole band empty |
| G | original F minus trace | 27266 | \(212139/6529\) | only the phase-1431 F positive at \(q=0\) |

The two F bands are disjoint: the exact centred offset between
their centres has absolute value larger than the sum of their
radii. The receipt records the exact centre, step, radius and
cardinality \(2Q+1\) by integer SHA256. The former equal-trace
exclusion is therefore only the centre of a much larger excluded
band. The G band recovers an existing witness, and does not
assert a new one.

## Exact premise adverse controls

- At the F equal centre, \(r/s=13\) satisfies both exact
  polynomials and the trace equality. It sends \(d'=t_0/13\) and
  \(t'=13d_0\), so the signed plus root reverses and its squared
  magnitude is unchanged. Since \(13\nmid S\), this is not a
  literal plus axis. Dropping the original stock unit would
  falsely admit this reflection.
- The true G axis with own receiver 555970075 lies in the
  required physical cuts and keeps the original unit and stock
  conditions. Relative to the F equal centre its centred
  offset has 110581 bits, far outside the short coefficient
  radius. Both polynomials are then nonzero multiples of \(m\).
  Thus physical height by itself does not authorize the short
  coefficient lift for arbitrary trace offsets.
- With the adverse-centre ratio \(\lambda_0=212139/6529\),
  the formal ratio \(\lambda_0+m\) keeps the modulus units and
  \(q=0\). Both congruences hold, but the polynomials are again
  nonzero multiples of \(m\). This ratio exceeds the physical
  bound 52 and is not a literal stock assertion. It checks the
  necessity of the true ratio height in the lifting implication.

Only the stated address bands are certified here. Their complements
are not searched. No linear address sweep is used.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json | cmp - receipt.json
~~~
