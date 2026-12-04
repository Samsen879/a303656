# A primitive 25 mark repairs the 698471 slice away from 5

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\),
\(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), and
\(\beta=(-6+\sqrt{-13})/7\).
For the original residual \(R_6(j)=n_j-6\) one has
\(R_6(j)=12+7(Y+Y^{-1})\), \(Y=\lambda^{2j+1}\).
At a good inert prime \(p\equiv3\bmod4\) away from
\(2,3,5,7,11,13\), the targets are \(\beta,\beta^{-1}\).
At an actual hit the signs \((15/p),(-13/p)\) agree,
say \(\epsilon\), by Frobenius and distinctness of the
roots. Both targets and \(\lambda\) lie in the common
torus of order \(N=p-\epsilon\).
Put \(\eta=\beta/\lambda,\ \eta'=\beta^{-1}/\lambda\)
with the orientation chosen as needed, and
\(h=\operatorname{ord}_p(g)\).
At a root \(g^a=\eta\) the mate is \(g^{-1-a}=\eta'\).

Throughout we keep the existing shift-2 menu
\(\{211,179\}\) and shift-10 menu \(\{107,1187,283\}\).
On the even cofinal 709 slice with \(3\cdot47\cdot89
\cdot709\mid k,\ 9,11,53\nmid k\) separately, the fixed
phases are \(j=56\bmod106,\ j=21\bmod297\), hence
\(j=20514\bmod31482\). Here \(k\) is always the
**full matrix order** at an actual modulus.
We address the remaining \(698471\mid k\) portion.

## 1. Structural filter for the entire \(5^u\) tower

Suppose a genuine selected mark has exact order \(5^u\),
\(u\ge1\). Since \(5\mid N\), one has \(p\equiv\epsilon
\bmod5\) and therefore \((5/p)=1\). If \(3\mid N\),
then \(p\equiv\epsilon\bmod3\) and reciprocity gives
\((3/p)=-\epsilon\) at \(p\equiv3\bmod4\).
Together these contradict \((15/p)=\epsilon\).
Thus **there is no 3-clock anywhere in this torus**.

On every prime-to-5 component of the order-\(h\)
group, \(\eta\) is trivial and
\(\eta'=g^{-1}\eta^{-1}\) has the full component.
It follows that the selected address is zero
modulo the full prime-to-5 part of \(h\).
In particular a compatible mark of this type must
have \(11,53\nmid h\), separately, because the
forced addresses are units on both clocks.
If they are absent, the 3-, 11-, and 53-parts of
the forced phase cost no further scalar condition.
The even phase is paid by the prime-to-5 part of
the selected address. The exact remaining
full-return condition is
\[
                         v_5(k)\le v_5(h)-u .
\]
This follows from \(5^u=h/\gcd(h,a)\) and the CRT;
there is no bound at other full-return primes.
The old witness prime digits \(j=0\bmod211,1187\)
can also be imposed: if either prime divides \(h\)
the selected phase already pays it as a prime-to-5
factor. The retained old residuals have depth one.

The same reciprocal rule separates the lift. If
\(h\) has a nontrivial prime-to-5 component then
\(\eta'\) does too. Thus a primitive factor for
\(5^u\) at this prime reads the selected valuation
alone. More explicitly put
\[
 C_d=7^d(\lambda^d+\lambda^{-d}-\beta^d-\beta^{-d}),
 \quad
 P_{5^u}=\frac{C_{5^u}}{C_{5^{u-1}}}
       =(7\lambda)^{\varphi(5^u)}
            \Phi_{5^u}(\eta)\Phi_{5^u}(\eta').
\]
The \(C_d\) are integers by the trace recurrences for
pairs of product 49 and traces 56 and \(-12\).
The displayed quotient follows from the factorization
of \(C_d\). It is integral: outside 7 all terms in the
product are integral, and at 7 one ratio has valuation
\(-v(7)\) and the other \(+v(7)\). This follows from
the norm 49 of \(-6+\sqrt{-13}\) and its vanishing
at just one of the two split primes. Monicity and
constant term 1 of the cyclotomic polynomial give
cancellation with \((7\lambda)^{\varphi(5^u)}\).
Rationality follows from the trace quotient.

Away from 5, a zero of \(\Phi_{5^u}\) has exact
order \(5^u\). The lower factors of \(\eta^{5^u}-1\)
are units at the selected mark. With the opposite
branch carrying a nontrivial prime-to-5 part,
\[
                 v_p(P_{5^u})=v_p(\eta^{5^u}-1)=\tau.
\]
This is the exact terminal depth of the selected
original residual. The earlier terminal-depth
criterion says that odd \(\tau\) allows the lift
uniformly at arbitrary \(p\)-powers in \(k\).
Thus this paired cyclotomic rule selects exact
marked order, discards candidates whose actual
scalar clocks fail, and reads a marked terminal
parity without a contribution from the mate.

## 2. One complete composite factor gives a genuine witness

The first factor is \(P_5=7475701\), a prime \(1\bmod4\).
The next exact factorization is
\[
 P_{25}=66799541896615925729652219775725301
       =149\cdot335051\cdot932651\cdot30399287249\cdot47194755001 .
\]
Trial division to the square root certifies these
factors in the replay. The two inert candidates
are 335051 and 932651. At 335051 the torus is split
but the actual scalar order is 33505, with just
one factor 5. Its order-25 marked factor therefore
cannot be in the scalar orbit.

At \(p=932651\) the torus is split and the exact
actual scalar period and phase are
\[
 h=466325=25\cdot23\cdot811,\qquad
 a=354407\bmod h,\qquad h/\gcd(h,a)=25 .
\]
One can use \(\sqrt{15}=827483,\ \sqrt{-13}=463637\)
modulo \(p\). The actual \(\lambda,\beta\) are
827487 and 66233, and \(\lambda^{2a+1}=\beta\).
The reflected phase is \(111917\bmod h\) and its
marked order is \(h\). The exterior of the selected
mark relative to \(\{3,11,53\}\) is exactly 25;
the actual period additionally contains 23 and 811,
both paid by \(a\).
The primitive factor has \(v_p(P_{25})=1\), so
\(\tau=1\); Hensel evaluation independently yields
\(w=\tau=1\).
At the zero \(p\)-digit the original depth-one
units are 869625 and 143212 for the two phases.

Thus **every order on the remaining even cofinal
slice with \(698471\mid k\) and \(5\nmid k\) is
repaired** by the genuine triple \(211,932651,1187\).
The exact CRT uses
\[
 j=0\bmod k,\quad j=56\bmod106,\quad j=a\bmod h,
 \quad j=21\bmod297,\quad j=0\bmod211,932651,1187.
\]
Here \(h\) is coprime to the other scalar periods.
All common factors of \(h\) and \(k\) are paid by
\(a\) when \(5\nmid k\), and the original prime-square
digits are held independently.

For a literal realization put
\[
 M=\operatorname{lcm}(y_3,y_{47},y_{89},y_{709},y_{698471}),
 \qquad k=12428929637022 ,
\]
where \(\lambda^d=x_d+y_d\sqrt{15}\).
For \(d\ge2\), the full order modulo \(y_d\) is \(2d\):
the norm identity gives the full return at \(2d\);
a proper order divides \(2d\) and is at most \(d\).
An order \(v<d\) would force \(y_d\mid y_v\)
via the two off-diagonal entries, impossible.
At \(d\), \(3y_d<x_d-1<4y_d\) excludes return.
This proves the stated full order by lcm even for
the largest factor. At
\[
                   j=1909542720021106310386733199164682
\]
the original residual units at shifts \(2,6,10\)
are \(92,869625,236\), all at exact depth one.
Adjoining \(y_5\) gives actual order \(5k\).
Both new phases have nonzero 5-digit, so the new
prime fails there before lifting.

## 3. Exact replacement basis for arbitrary actual orders

The predecessor basis was
\(\{423,1551,4717,19143,5298357,69825447399\}\).
The new phase \(a\) is usable exactly when \(5\nmid k\).
Its reflected phase adds no coverage: its full
\(h\)-order only imposes stronger return conditions,
it has no overlaps with either old shift's periods,
and both zero prime digits are exact depth-one locks.
Both of its phase choices have scalar periods coprime
to every unchanged shift-2 and shift-10 period.

For the unchanged shift-10 menu alone, 107 works if
\(3\nmid k\), 1187 works if \(3\nmid k\) or
\((9\nmid k,\ 11\nmid k)\), and 283 works if
\(47\nmid k\). These assertions follow from the
original phases \(1,25\bmod27\), \(21,275\bmod297\)
and \(42,98\bmod141\).
Thus its scalar obstruction basis alone is
\(\{423,1551\}\). The unchanged shift-2 menu has
basis \(\{4717\}\). The original zero digits
of these choices are compatible with the new prime.
Accordingly the new route works exactly when
\(5\nmid k\) and none of \(423,1551,4717\)
divides \(k\). Intersecting failure of that route
with the old basis gives the exact minimized basis
\[
       \boxed{\{423,\ 1551,\ 4717,\ 95715,\ 26491785,\ 349127236995\}}.
\]
The last three entries are 5 times \(19143,5298357\),
and \(69825447399\), respectively, and none is
absorbed by another. Hence in the 698471-divisible
cofinal slice the new menu works precisely on the
5-unit side. No fully smooth compatible mark is
supplied here, and orders on the remaining 5-divisible
side may have other witness primes outside the menu.

## Replay and sources

Run python3 -I -B -O replay.py. The source verifies the
two primitive factors, exact scalar orders, both
original phases and terminal valuation, genuine
full-order and depth-one controls, and the minimized
basis from the actual oriented clocks. It performs no
search for additional primes.
Predecessor JR3_709_exterior_descent_and_repair.zip,
SHA-256 e59d55cc3d2dcf3fc3e405ea1f258628fd266ea371a4f96a15d976c6aaad1d04.
For standard finite-field and cyclotomic facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Public exact sources: [#3682 predecessor](https://github.com/Samsen879/a303656/blob/b9503110f22dd1e7956bdc02c77c4986ce549225/analysis/jr3-even709-exterior-descent-and-repair/PROOF.md) and [#3678 formally verified native order criterion](https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md). `python3 -I -B independent.py` tests both adjacent panels by direct finite CRT compatibility over an exponent grid containing the 5-primary, 698471 and 811 cases; the exact basis proof above has no grid cutoff.
