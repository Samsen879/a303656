# An intrinsic donor lattice for a variable D13 trace family

Use the original fixed receiver \(U\) of tag 337744603,
\(K=26U\), \(B=3^{92378}\), \(g=3^{22610}\),
\(A=(B-g)/2\), \(S=(B+g)/2\), \(C=13A\), and \(m=C/g\).
The authentic stock is \(N=S/(gFG)\). The two immutable source
pins are in sources.json.

The native donor here is label F at phase 1307, own receiver
4254315355. Its original plus coordinates are \(d_0,t_0\) with
\(d_0t_0=S\). The donor is distinct from the phase-1431 F donor
used to certify the earlier two trace bands. At any literal
opposite-label allocation,
\[
t'=d_0r/s,\qquad d'=t_0s/r,\qquad
r/s=3^{\tau'+\tau_0-22610}u/v ,
\]
where \(u\mid k,\ v\mid e\) are coprime and \(ek=N\).
These follow by reducing \(k'/e\) and verifying
\(e'=kv/u,\ k'=eu/v\). Thus the method retains the common
three-adic phase and the exact \(e'k'=N\). The ratio need
not arise from a given block partition.

## An invariant that does not depend on the trace centre

Put
\[
z=169(t_0/d_0)^2\bmod m,\qquad
\Lambda_z=\{(a,b)\in\mathbb Z^2:a\equiv bz\pmod m\}.
\]
The determinant of this donor lattice is \(m\). The replay
constructs two adjacent Euclidean rows once, before supplying
any trace centre, and verifies their memberships and
determinant \(\pm m\). Neither the centre nor the desired stock
projection is used to select these rows. This construction
never requires \(z\) or a row denominator to be a unit.

Use the original strict signed height cuts at the fixed
receiver. From \(T^2\le26(U-B)-1\), \(U<10B/7\), and \(S\ge B/2\),
both donor and mate have \(1/2<d/\sqrt{S/13}<2\). Thus
\(13/4<r/s<52\) for either original plus sign. From the phase
range let \(R_0=3^{\tau_0}k,\ H_0=3^{22610-\tau_0}e\), and use
\[
R=\min(R_0,52H_0),\qquad H=\min(H_0,\lfloor4R_0/13\rfloor).
\]
Then \(r\le R,s\le H\). For a nonnegative offset cap \(V\), define
\[
\alpha=H^2(R^2+H^2),\qquad \beta=R^2(R^2+H^2),\qquad \gamma=R^2H^2,
\quad \|(a,b)\|_V=\alpha|a|+(\beta+V\gamma)|b|.
\]
The second successive minimum for this weighted norm on
\(\Lambda_z\) is an intrinsic sufficient criterion. If it is
less than \(m/L^2\), the following simultaneous cut holds for
all reduced unit seeds \(f/h\) with \(1\le f,h\le L\).
The exact Euclidean pair gives a computable upper bound on
that minimum. No optimality is claimed.

## Simultaneous trace and linear address certificate

For a seed \(x=f/h\bmod m\), define
\[
W_c(x)=K-d_0^2(x+z/x)\bmod m .
\]
This is the authentic quadratic trace relation after clearing
the original \(dt=S\). It gives a local centre and does not
assert that the seed is realized by an original point. An
actual mate with trace in the band
\(W=W_c(x)+d_0^2q\bmod m\), \(|q|\le V\), must satisfy, for every
row \((a,b)\in\Lambda_z\),
\[
P=(hr^2-fs^2)(fb r^2-ha s^2)+qhfb\,r^2s^2\equiv0\pmod m .
\]
Indeed the normalized trace polynomial before multiplying is
\((r^2-xs^2)(r^2-(z/x)s^2)+qr^2s^2\); no row coefficient is
cancelled modulo \(m\). Its integer absolute bound is
\[
|P|\le L^2\big[\alpha|a|+(\beta+V\gamma)|b|\big].
\]
When both rows have the stated strict bound, the two integer
polynomials vanish. Eliminating with the two \(b\)'s gives
\[
h(b_1a_2-b_2a_1)(hr^2-fs^2)s^2=0 .
\]
Thus \(r^2/s^2=f/h\) over the rationals, and substitution gives
\(q=0\). A nonsquare reduced seed therefore excludes its whole
band. A square seed forces its positive rational ratio, after
which the literal owner divisions, phase, signs, heights,
direction and both exact square equations remain to be paid.

A disjointness statement is available without counting seeds.
Use radius \(Q=\lfloor V/2\rfloor\), and suppose two centres
have overlapping \(Q\)-bands. At the second centre plug the
formal pair \(X=f_2,\ Y=h_2\) in place of \(r^2,s^2\). This
satisfies the modular polynomial for the first centre with
the difference of the two offsets, of magnitude at most \(2Q\).
It lies within the lifting bounds if \(L\le R^2,H^2\).
The same elimination proves \(f_1/h_1=f_2/h_2\) and that the
offsets coincide. This establishes disjointness of all
reduced unit seed bands without asserting any formal pair is
a literal axis.

There is also a necessary barrier for this uniform sufficient
criterion. Independent lattice rows have absolute determinant
at least \(m\). After scaling their two coordinates by
\(\alpha,\beta+V\gamma\), their determinant is at least
\(m\alpha(\beta+V\gamma)\) whereas it is bounded above by
the product of their weighted norms. Thus there can be no
certificate of the form above unless
\[
L^4\alpha(\beta+V\gamma)<m .
\]
This is a barrier for this particular uniform norm bound,
not for every possible trace method.

## The new negative-plus chamber and its actual controls

Take \(L=2^{4096}\). The chosen Euclidean pair certifies \(V\)
of 19018 bits, and \(Q=\lfloor V/2\rfloor\) has 19017 bits.
The exact weighted endpoint and the failed next offset are
checked. Restrict to unit seeds for the real negative-\(T\)
plus chamber and the simultaneous linear cut
\[
f/h\equiv169\pmod{37\cdot109}.
\]
The seed chamber is the exact closed range obtained from
\(T=t'-13d'\in[-W_0,-1]\) and \(d't'=S\), with
\(W_0=\lfloor\sqrt{26(U-B)-1}\rfloor\). The squared
multiplier range is
\([(t_0/d_{\rm hi})^2,(t_0/d_{\rm lo})^2]\).
The fixed target's negative minus cut remains in force.

Each centre transfers the donor's trace at both owner primes,
since \(x+z/x\equiv169+(t_0/d_0)^2\) in the two rings.
At 109 the donor's fixed-\(U\) trace is zero. The actual
\(109\)-depth of \(C\) is one. Thus \(W=b^2+(13a)^2\) cannot
vanish at 109 for literal \(ab=A\): exactly one of
\(b,13a\) must be a 109-unit. The theorem forces every
candidate in the parameter family to its centre and then
this stock obstruction excludes it. It also covers any
mate in either original plus sign whose trace is in these
bands, since the forced ratio is in the negative-\(T\) range.

The replay includes the literal G mate with phase 21323 and
own receiver 4014114203. It uses the changed-core ratio
\(2011874599377/173128643537\), preserves \(e'k'=N\), and has
negative \(T\). The donor and the G control satisfy both
fixed-target directed endpoint windows, their own original
integer Gaussian direction, heads, ordinary height, both
signed norms, and all 42 inert gates. At fixed \(U\) the G
trace has content gcd 436 and its original discriminant is
nonsquare. Its centre lies outside both previously excluded
F bands. A second verified seed in this same chamber uses a
nonsquare numerator with the same denominator and CRT cut.

For an explicit limit of the local gate, offset 2317 from
the native centre gives a trace equal to 1 modulo both
37 and 109. Both signed radicands there are nonzero
square units and lift at all local depths. The shifted
residue has a representative strictly inside both real
signed norm windows. The simultaneous cut excludes it
because its offset is nonzero. This shifted address is
a local control, not presented as a literal integer axis.

The scope remains small relative to the ambient residue
space. Even if every positive pair \(f,h\le L\) were eligible,
the number of covered residues is at most \(L^2(2Q+1)\),
with bit length 27210 in a 110583-bit modulus. No estimate
of total seed or actual stock occupancy is assumed. The
intrinsic barrier for this cap has 34204 bits and is only
an upper bound on this method's possible uniform lift radius.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json COMPACT_STOCK.txt | cmp - receipt.json
~~~
