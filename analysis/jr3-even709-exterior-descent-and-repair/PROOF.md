# Exact exterior descent and a new 709 repair

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\),
\(R_6(j)=n_j-6\), \(\lambda=4+\sqrt{15}\), and \(g=\lambda^2\).
At a good witness prime the original equation is
\[
 R_6(j)=12+7(Y+Y^{-1}),\quad Y=\lambda^{2j+1},\qquad
 Y=\beta\ \text{or}\ \beta^{-1},\quad
 \beta=(-6+\sqrt{-13})/7 .
\]
Take \(p\equiv3\bmod4\) away from \(2,3,5,7,11,13\),
and distinct from the retained primes 211 and 1187.
Frobenius requires the signs \((15/p),(-13/p)\)
to agree, say \(\epsilon\). Work at a chosen place
above \(p\) of the biquadratic field. The common residue
torus is cyclic of order \(N=p-\epsilon\). For one
orientation put \(\eta=\beta/\lambda\), reversing \(\beta\)
if needed. Then actual scalar orbit membership is \(g^j=\eta\).

The even cofinal slice has
\[
 2\cdot3\cdot47\cdot89\cdot709\mid k,\qquad
 9\nmid k,\quad11\nmid k,\quad53\nmid k,\qquad
 k=\operatorname{ord}_M(T).
\]
The unchanged menus force \(j=56\bmod106\) and
\(j=21\bmod297\), i.e. \(j=J\bmod F\) with
\(J=20514,\ F=31482\). The even return selects 56.
We can preserve their original depth-one locks using
\(j=0\bmod211,1187\). They give units 92 and 236.

## 1. Exact descent without factoring the exterior

Let \(S=\{3,11,53\}\), let \(n\) be the \(S\)-part of \(N\),
and put \(d=N/n\). All these integers are obtained by
division at just three primes. In the residue torus the
mark is \(S\)-smooth exactly when
\[
                             \eta^n=1 .
\]
This requires no factorization of \(d\).
When it holds put \(g_S=g^d,\ \eta_S=\eta^d\),
and \(H=\operatorname{ord}(g_S)\mid n\).
Computing \(H\) requires only division by primes in \(S\)
and power tests. Put \(c=\gcd(H,15741)\),
where \(15741=27\cdot11\cdot53\).
There is an actual scalar solution simultaneously with
the retained phases and full return throughout the slice
if and only if
\[
                   (\eta_S g_S^{-J})^{H/c}=1 .
\]
Indeed the old phase on the \(S\)-part is \(j=J\bmod15741\),
which already imposes the required full-return 3-part.
Its image in \(\langle g_S\rangle\) is the coset
\(g_S^J\langle g_S^{15741}\rangle\), with subgroup order
\(H/c\). This proves the displayed condition, and it
simultaneously verifies actual \(S\)-orbit membership.

For sufficiency on the outside part impose \(j=0\bmod d\).
It annihilates the exterior of \(g^j\) and \(\eta\) has
trivial exterior already. This extra restriction costs
no CRT compatibility: the old phase is even, and all
other exterior restrictions, the full return and the old
prime-square digit locks, are zero congruences. This also
proves that no determination of the actual exterior
scalar order was necessary. Merely matching the 27, 11,
53 Kummer characters does not imply the first power test.

There is a sharp cofinal obstruction in the other
direction. If \(\eta^n\ne1\), adjoin \(d\) to the base
return order by lcm. This retains the slice, but on
that full order \(g^{nj}=1\), which contradicts
\(\eta^n\ne1\). This is a certificate for that orientation
without factoring \(d\). For any finite list one may
adjoin all corresponding exterior integers at once.
All even orders \(K=2m\), \(m\ge2\), are actual
full matrix orders at \(M=y_m\), where
\(\lambda^m=x_m+y_m\sqrt{15}\). The norm equation
gives the return at \(2m\), a proper order \(u<m\)
would force \(y_m\mid y_u\), and \(3y_m<x_m-1<4y_m\)
excludes the remaining possible proper order \(m\).
Thus this saturation uses original moduli.

## 2. Exact terminal depth of the selected mark

For an actual scalar branch let \(h=\operatorname{ord}(g)\)
and \(m=\operatorname{ord}(\eta)\), and use the normalized
valuation at the chosen unramified place. Define
\[
  w=v_p(g^N-1),\qquad \tau=v_p(\eta^m-1).
\]
They are finite positive integers: \(\lambda\) is not a
root of unity and neither \(\beta^{\pm1}/\lambda\) is,
since otherwise \(\beta,\beta^{-1}\) would be algebraic
integers and their rational trace \(-12/7\) would be an
integer. Also \(w=v_p(g^h-1)\) since \(N/h\) is a \(p\)-unit.
For an \(S\)-smooth mark, computing \(m\) requires only
division by primes of \(S\). These valuations require
neither \(h\) nor factorization of \(d\).

At every scalar root in the selected orientation,
the exact identity in valuation is
\[
                     v_p(R_6(j))=v_p(g^{mj}-\eta^m).
\]
Indeed \(R_6=7(Y-\beta)(Y-\beta^{-1})/Y\); only the first
factor vanishes. Raising the unit \(Y/\beta\) to \(m\)
preserves its distance from 1 since \(p\nmid m\).
On the scalar class \(h\mid mj\), so odd-prime binomial
lifting gives \(v_p(g^{mj}-1)=w+v_p(j)\).
In particular for any imposed \(j=0\bmod p^s\),
the residual truncated at \(p^{w+s}\) has exactly the
same valuation as \(\eta^m-1\) at that precision.
This identifies the terminal depth itself, rather
than bounding it by an unmarked trace.

Fix any scalar-compatible order \(k\) in the slice.
The common progression of the actual index and all
retained locks can be taken to have step \(L\) with
\(v_p(L)=v_p(k)\): the scalar periods, \(d\), and old
locks introduce no \(p\). The residual step satisfies
\[
 v_p(R_6(j+Lu)-R_6(j+Lv))=w+v_p(k)+v_p(u-v).
\]
For the proof, the leading term of
\(\lambda^{2L(u-v)}-1\) is a unit times
\(\sqrt{15}\,p^{w+v_p(k)+v_p(u-v)}\). This follows
from the norm identity and binomial lifting; in the
residual its scalar multiplier is a unit because
\(Y-Y^{-1}\ne0\bmod p\).
Thus if \(\tau<w+v_p(k)\) the valuation is frozen at
\(\tau\). Otherwise the normalized residual gives
a bijection on the finite \(p\)-adic parameter rings.
Choosing its value a unit or of depth one produces
a finite odd valuation. Therefore the exact lift test is
\[
                         \tau\text{ odd}\quad\text{or}\quad
                         v_p(k)\le\tau-w .
\]

Equivalently, \(\tau\) is the selected valuation of
\(\Phi_m(\eta)\): all lower cyclotomic factors of
\(\eta^m-1\) are units at exact order \(m\).
On the forced phase, if \(3\mid h\), the opposite mark
has full 3-part of \(h\), strictly larger than the
selected mark's 3-part because \(v_3(j)=1\).
Hence in this case the rational trace
\[
 C_m=(7\lambda)^m(\eta^m-1)((\beta^{-1}/\lambda)^m-1)
\]
has \(v_p(C_m)=\tau\) exactly. In general the other
branch can contribute, and the marked valuation is
the one used in the lift test.

**Finite-cover criterion for this cofinal slice.**
A finite candidate list covers every actual order in
the slice, using the retained menus, exactly when
one orientation has \(\eta^n=1\), passes the inside
coset test, and has odd \(\tau\).
One such orientation works uniformly by the preceding
construction. Conversely, adjoining every exterior
\(d\) rules out nonsmooth options simultaneously,
and each surviving smooth option with even \(\tau\)
can also be killed by adding a high enough power of
its own \(p\) to the full order. These primes lie
outside \(S\), so the resulting actual order stays
in the slice. A failed inside test already rules out
the orientation. This strengthens the previous
necessary smooth-order reduction with the exact
terminal parity obstruction.

## 3. A genuine matching mark with a single exterior prime

A fixed native example is the split inert prime
\(p=65967792067\). Let \(q=698471\), a prime. The
square-root reductions are
\(\sqrt{15}=42014377112,\ \sqrt{-13}=27475432874\).
Here
\[
 h=32983896033=81\cdot11\cdot53\cdot q,\qquad
 a=13230173604\bmod h,\qquad
 m=h/3=10994632011.
\]
The chosen actual shift-6 phase has
\(a=21\bmod27,\ a=10\bmod11,\ a=3\bmod53\).
It is a genuine scalar solution, with all locked
projections matching. Its exterior order is \(q\):
\(n=47223,\ d=2q,\ \eta^n=59546265497\ne1\bmod p\).
The exact \(q\)-digit of \(a\) is 434393.
Thus it cannot repair the cofinal slice on orders
divisible by \(q\). The reflected phase is already
incompatible with 1187 there, and also has nonzero
\(q\)-digit. Direct Hensel evaluation gives \(w=\tau=1\).
The original zero prime digit for this phase has
unit \(78060293\), so the lift is exact, even if \(k\)
contains arbitrary powers of \(p\).

This prime does repair every order of the specified
cofinal slice with \(q\nmid k\). Its h-clock meets the
full return only at 3; this is paid by \(a\).
It matches 211 phase 56 on the shared 53-clock
and 1187 phase 21 on the shared \(27\cdot11\)-clock.
All three zero prime digits are compatible.

For a literal realization set
\(M=\operatorname{lcm}(y_3,y_{47},y_{89},y_{709})\),
which has full order \(k=17794482\) by the norm
argument above. The exact index is
\(2653350205575810265335659678911410\).
The original units at shifts \(2,6,10\) are
\(92,78060293,236\). At the actual order \(qk\),
realized by adjoining \(y_q\) to \(M\), the new
candidate instead fails at the exterior \(q\)-clock
before lifting. This second order is established
by the order lemma without expanding \(y_q\).

## 4. Exact replacement basis for this one additional option

With the preceding repaired panel, the obstruction
basis was \(\{423,1551,4717,19143,99969\}\).
The new prime adds the route via 1187 phase 21 exactly
under
\[
             9\nmid k,\quad11\nmid k,\quad53\nmid k,\quad q\nmid k.
\]
The phase \(a\) and 211 phase 56 pay their shared
53-clock; the 3-part of \(a\) is exactly 3, and
the 11-, 53-, \(q\)-digits of \(a\) are units.
The reflected 1187 route requires \(3\nmid k\) and
is already covered. The new prime cannot pair with
107 at shift 10 by their modulo-27 phases.
With 283 and the unreflected mark it requires
\(47\nmid k\) and \(9\nmid k\), already covered by
the old shift-6 prime 107 paired with 283.
With the reflected mark it again requires \(3\nmid k\).
The old shift-2 condition covers the latter cases.
These checks leave no further new branch.

Intersecting the old failure set with failure of the
new route leaves 423, 1551, 4717 and 19143 intact.
The terms \(9\cdot99969/3\) and \(11\cdot99969\)
are absorbed by 423 and 1551. The exact new basis is
\[
           \boxed{\{423,\ 1551,\ 4717,\ 19143,\ 5298357,\ 69825447399\}},
\]
with the last two terms \(99969\cdot53\) and \(99969\cdot q\).
No compatible fully smooth mark is supplied by this
prime, and other possible inert primes are outside the
finite-panel obstruction.

## Replay and sources

Run python3 -I -B -O replay.py. It verifies the new
prime and exterior factor, actual scalar order,
both phase choices, the terminal valuation and
the literal three exact depth-one residuals. It
also recomputes the obstruction basis by a complete
enumeration of orientations of the small specified
menu and proved zero-digit lifts. No prime search
is repeated. Predecessor
JR3_709_independent_53_phase_obstruction.zip,
SHA-256 a4003efd49d20051535ad8bf2300ff2b31bc73a122ed3ba96bfe02daa021e347.
For standard local and number-field facts see
[J.S. Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

[Immutable #3676 predecessor](https://github.com/Samsen879/a303656/blob/3daff210294b711feb5217154ee7e7039be6e991/analysis/jr3-even709-independent-53-phase-obstruction/PROOF.md) and [formal exact native order #3678](https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md). The separate `python3 -I -B independent.py` control verifies direct compatibility on an exponent grid including the large exterior clock, rather than relying on small integer orders that cannot reach it.
