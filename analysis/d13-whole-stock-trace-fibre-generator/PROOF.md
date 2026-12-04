# Generation inside a whole-stock D13 trace fibre

Fix the complete original receiver \(U\), set \(K=26U\), and use
\(B=3^{92378}\), \(g=3^{22610}\), \(A=(B-g)/2\), \(S=(B+g)/2\),
\(C=13A\). This certificate uses the complete stock modulus
\[
m=C/g.
\]
The exact stock relation makes every literal plus coordinate a unit
modulo \(m\). Its bit length is 110583. The earlier linear address
modulus \(Q=\Phi_{69768}(3)\Phi_{11628}(3)\) divides \(m\) and has
38344 bits. We generate its linear addresses from trace data rather
than taking them as inputs.

A donor of label F has
\(d_0=3^{22610-\tau_0}F e,\ t_0=3^{\tau_0}G k,\ ek=N=S/(gFG)\).
Every literal opposite-label allocation has reduced \(u/v=k'/e\),
with \(u\mid k,\ v\mid e\), and
\(e'=kv/u,\ k'=eu/v\). This holds without selecting a particular
factorization or number of transferred blocks. For the mate let
\(j=\tau'+\tau_0-22610\) and \(\lambda=r/s=3^j u/v\) in positive
lowest terms, so that
\[
t'=d_0r/s,\qquad d'=t_0s/r .
\]
The powers of 3 in \(r,s\) recover the same \(j\), after which the
original phase and both literal divisors are checked. Interchange F
and G for a G donor.

## A bounded number of roots in a prescribed trace fibre

Let \(W_*\bmod m\) be the imposed minus trace address, and put
\(H_*=K-W_*\). The necessary and exact trace congruence is
\[
r^4-\frac{H_*}{d_0^2}r^2s^2
    +169\frac{t_0^2}{d_0^2}s^4\equiv0\pmod m.                 \tag{1}
\]
All divisions in (1) are by units. It follows by multiplying
\(K-169(d')^2-(t')^2\equiv W_*\) by \(r^2s^2/d_0^2\).
The trace is data from the original norm equations and does not
identify a reversal address in advance.

The original ordinary signed cut gives
\(T^2\le26(U-B)-1\) with \(T=t-13d\) and \(L=b-13a\ne0\).
It implies \(d/\sqrt{S/13}\in(1/2,2)\) for both donor and mate:
\(U<10B/7\), \(S\ge B/2\), and \(T^2/(13S)<12/7\).
Thus \(13/4<\lambda<52\), also for mates with a different plus sign.
The phase range gives \(r\le R_0=3^{\tau_0}k\) and
\(s\le S_0=3^{22610-\tau_0}e\). Use the true integer bounds
\[
R=\min(R_0,52S_0),\qquad H=\min(S_0,\lfloor4R_0/13\rfloor)
\]
and set \(D_b=R^4+R^2H^2+H^4\).

Here is a general certificate for any imposed trace address.
Write the three coefficients in (1) as \((1,B_1,B_2)\bmod m\).
Choose an integer \(\ell\) with \(m\le\ell^3\) and
\(\ell^2D_b<m\). Such a choice for both native donors is certified
by the replay using a power of two. Partition \([0,m)\) into
\(\ell\) integer intervals of length at most \(\ell^2\). The
\(\ell^2+1\) points
\((hB_1,hB_2)\bmod m\), \(0\le h\le\ell^2\),
have two in the same box. Subtracting them gives
\[
0<c_0\le\ell^2,\quad |c_i|\le\ell^2,\quad
  c_i\equiv c_0B_i\pmod m\quad(i=1,2).
\]
Consequently for every candidate in the stated height cone
\[
m\mid c_0 r^4+c_1 r^2s^2+c_2s^4,\qquad
|c_0 r^4+c_1 r^2s^2+c_2s^4|<m.
\]
It must be zero over the integers. Dividing by \(s^4\) leaves an
ordinary quadratic in \((r/s)^2\), with at most two positive
rational-square roots. This is a bound for **each prescribed
trace residue** and does not enumerate all trace residues.

The small coefficient triple is also the certificate for a generic
generator. It can be found using deterministic rank-three lattice
reduction on the integer basis
\((1,B_1,B_2),(0,m,0),(0,0,m)\), then checking its modular
memberships and the strict integer height bound. For example,
size reduction and the \(3/4\) Lovász inequalities give
\(|b_2^*|^2\ge|b_1^*|^2/2\) and
\(|b_3^*|^2\ge|b_1^*|^2/4\) for the Gram–Schmidt vectors of a
reduced basis. Their product is \(m^4\), so the first vector has
norm at most \(\sqrt2\,m^{2/3}\). This gives the same strict
height bound here, as \(3D_b^3<m\) follows from
\(\ell^2D_b<m\) and the native bit margins. A nonzero vector of
that size cannot have zero first coordinate, because the remaining
coordinates would then be multiples of \(m\).
The replay exercises the simpler split-input construction below.
It does not benchmark generic rank-three reduction.

## Factorized generation from authenticated original traces

If the prescribed trace is supplied by an actual pair
\(d_*t_*=S\), no rank-three reduction is needed in these three
native cases. The polynomial in (1) factors modulo \(m\) as
\[
(r^2-z_1s^2)(r^2-z_2s^2),\qquad
z_1=(t_*/d_0)^2,\qquad z_2=(13d_*/d_0)^2 .
\]
The factors are authenticated by their exact sum and product in
(1). Apply extended Euclid separately to \(z_i\bmod m\) until
the remainder lies below the short cap. This gives integers
\(a_i,b_i\ne0\) with \(a_i\equiv b_i z_i\pmod m\).
With cap \(J=2^{\lceil\operatorname{bitlength}(m)/2\rceil}\),
the usual consecutive-remainder determinant is \(m\).
When the first remainder falls to \(J\) or below, the preceding
remainder is greater than \(J\) and the Bezout coefficient of
the new remainder has magnitude less than \(m/J\).
If the initial remainder is already short, the coefficient is
simply 1. The replay verifies both congruences and all bounds.

There is no modular cancellation of a possibly nonunit \(b_i\).
Instead every candidate must satisfy the proved product condition
\[
m\mid (b_1r^2-a_1s^2)(b_2r^2-a_2s^2).
\]
The **actual** magnitudes satisfy
\[
(|b_1|R^2+|a_1|H^2)(|b_2|R^2+|a_2|H^2)<m
\]
in all three cases. This certifies exact vanishing. Solve the
product over ordinary rationals and cross-check the result by
taking the discriminant of the expanded integer quadratic.
A positive root \((r/s)^2\) is occupied only if its reduced
numerator and denominator are squares. For each generated
\(r/s\), the replay checks the original common phase, owner
divisions, \(e'k'=N\), directed endpoints, exact wide congruence,
and original signed squares and Gaussian direction before
accepting it. Surviving literal addresses are emitted modulo \(Q\).

## Complete native fibres

The fixed target is the second #2339 receiver with tag 337744603,
at phase 1431 of label F. Its 49 original valuations, 42 inert
gates, exact signed norms, original heads, height and direction
are checked. The G control at phase 21186 has own receiver
555970075. It preserves both exact signed cuts at the fixed
target and ordinary height and both Gaussian norms at its own
receiver. The split input is authenticated by literal \(d_*t_*=S\)
in each row. No presumed output addresses enter the Euclid
calculation.

| Donor | Imposed minus trace computed at fixed \(U\) | Generated ratio | Terminal result |
| --- | --- | --- | --- |
| F | trace of the original F point | \(13\) | no literal G mate |
| F | trace from the actual G plus axes | \(212139/6529\) | literal G axes, exact fixed-U signed square fails |
| G | trace of the original F point | \(212139/6529\) | only the original F seven-row positive |

In the first row \(\lambda=13\) would give \(d'=t_0/13\), impossible
because \(13\nmid S\). This excludes the entire actual
opposite-label equal-trace congruence fibre, including all phases
and arbitrary stock splits and either real plus sign. It does
not assume equality of the full integer traces. In the other two
rows the wide linear address is generated identically, but the
fixed and own energies still have distinct roles. The adverse G
point pays exact content gcd 4 and both 37/109 local signed
square tests, while the exact fixed-U discriminant is nonsquare.
The return F point is an existing exact witness. Traces outside
these three fibres have not been searched.

The universal coefficient bounds have at most 103728 bits.
The actual split product bounds have at most 83336 bits, with
110583 bits available in the modulus. These are exact integer
inequalities, not numerical approximations or an address scan.

The only replay input is the immutable anchor file in sources.json.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json | cmp - receipt.json
~~~
