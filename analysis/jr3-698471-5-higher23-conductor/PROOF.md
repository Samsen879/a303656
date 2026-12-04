# A higher 23-conductor repairs the 5·698471 remainder

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\),
\(\lambda=4+\sqrt{15}\), and \(g=\lambda^2\).
The original shift-6 residual is
\[
 n_j-6=12+7(Y+Y^{-1}),\qquad Y=\lambda^{2j+1}.
\]
Its roots are \(\beta,\beta^{-1}\) with
\(\beta=(-6+\sqrt{-13})/7\). For one orientation put
\(\eta=\beta/\lambda\), \(\eta'=\beta^{-1}/\lambda\).
A genuine phase \(a\) in the original scalar orbit
satisfies \(g^a=\eta\); its reflected phase satisfies
\(g^{-1-a}=\eta'\). We use good inert rational primes
\(p\equiv3\bmod4\) away from \(2,3,5,7,11,13\).
Write \(h=\operatorname{ord}_p(g)\).
Every proposed return order \(k\) is the full matrix
order at an actual modulus \(M\).

The target slice has
\[
 2\cdot3\cdot5\cdot47\cdot89\cdot709\cdot698471\mid k,
 \qquad 9\nmid k,\quad11\nmid k,\quad53\nmid k .
\]
The unchanged shift-2 and shift-10 menus force
\(j=56\bmod106\) and \(j=21\bmod297\), equivalently
\(j=20514\bmod31482\). In particular the even return
excludes the reflected 211 phase.

## 1. Exterior towers and the reciprocal conductor test

For a genuine phase let \(m=\operatorname{ord}(\eta)
=h/\gcd(h,a)\). At every prime \(q\),
\[
 v_q(m)=\max(0,v_q(h)-v_q(a)).
\]
Thus the full-return condition for the selected phase is
exactly
\[
          v_q(k)\le v_q(h)-v_q(m)\qquad(q\mid m),
\]
with no constraint from \(q\nmid m\). This follows by
testing \(\gcd(k,h)\mid a\). In particular a *primitive
marked order* \(\ell^u\) can tolerate an \(\ell\)-divisible
return only at an *actual scalar conductor* with
\(v_\ell(h)\ge u+1\). It is insufficient to know that
the ambient torus order contains this much \(\ell\)-power.

For any **odd exterior mark**
\(\gcd(m,3\cdot11\cdot53)=1\), the retained scalar
phase test is exact:
\[
              v_3(h)\le1,\qquad 11\nmid h,\qquad53\nmid h.
\]
Indeed its address is zero on the full \(2,3,11,53\)
parts of \(h\); the old even phase is zero modulo 2,
has 3-depth exactly one, and is a unit at 11 and 53.
This compares the phases on their shared clocks.
If also \(\gcd(m,211\cdot1187)=1\), the retained zero
prime digits can be kept since \(a\) pays any of their
powers in \(h\). These rules apply to mixed exterior
labels as well as prime powers. As a further uniform
reciprocity guard, if \(5\mid m\) then the torus cannot
have a 3-part: \(5\mid p-\epsilon\) gives \((5/p)=1\),
and \(3\mid p-\epsilon\) would give
\((3/p)=-\epsilon\), contrary to \((15/p)=\epsilon\).
If also \(7\mid m\), the torus must be nonsplit:
the square test for the shift-6 ratio gives
\((35/p)=1\), whence \((7/p)=1\), while
\(p=\epsilon\bmod7\) gives \((7/p)=-\epsilon\).

The paired cyclotomic filter makes the parity test
exact in this search. Put
\[
 C_d=7^d(\lambda^d+\lambda^{-d}-\beta^d-\beta^{-d}),
 \qquad
 P_{\ell^u}=C_{\ell^u}/C_{\ell^{u-1}} .
\]
The quotient is
\((7\lambda)^{\varphi(\ell^u)}
  \Phi_{\ell^u}(\eta)\Phi_{\ell^u}(\eta')\).
At good primes away from \(\ell\), a vanishing
primitive factor has exact order \(\ell^u\).
If the chosen mark has order \(\ell^u\) and \(h\)
has a nontrivial prime-to-\(\ell\) part, the mate
has that full part by \(\eta'=g^{-1}\eta^{-1}\).
It cannot contribute at this primitive factor.
Therefore the rational valuation of \(P_{\ell^u}\)
is exactly the selected terminal valuation
\(\tau=v_p(\eta^{\ell^u}-1)\).
The earlier original-residual lift criterion implies
that odd \(\tau\) allows the lift uniformly, even as
the full order grows at the witness prime.
The trace recurrence uses initial traces \(56,-12\)
and common product 49.

This determines the search here: use the primitive
factor at exterior label 23, retain only actual
marks with a **higher 23-conductor**, and apply the
retained-phase and odd-terminal tests. It is a single
targeted factorization, not a scan of primes.

## 2. A mark of order 23 with actual conductor \(23^2\)

The exact primitive factor is
\[
 P_{23}=164418492305825106593232790996511425369
       =35603\cdot2107047203\cdot28530112409\cdot76822125580649.
\]
All four rational factors are prime by the checkable
trial divisions in the replay. Only the first two
are inert modulo 4. Both are nonsplit in the common
torus. The first has actual scalar order 2967 and
phase \(516\bmod2967\) of marked order 23, but its
23-conductor is just 23. Thus it cannot pay even
one 23 in a full return.

For \(p=2107047203\), the exact scalar order and
actual marked phase are
\[
 h=175587267=3\cdot23^2\cdot110641,\qquad
 a=22902687\bmod h,\qquad h/\gcd(h,a)=23 .
\]
Take \(\sqrt{15}\sqrt{-13}=217587021\bmod p\).
Then \(\beta=(903020229,62273606)\) in the basis
\(1,\sqrt{15}\), equal to \(\lambda^{2a+1}\).
The opposite phase is \(152684579\bmod h\);
its marked order is the full \(h\).
In particular \(v_{23}(a)=1\), while all the
prime-to-23 factors of \(h\) divide \(a\).
The \(3\)-part of \(h\) is paid, and 11 and 53
are absent. Thus the retained phase is compatible
despite the new 23 clock.

The exact primitive factor gives \(v_p(P_{23})=1\).
Direct Hensel arithmetic at the marked place gives
\(w=\tau=1\), with the coefficient of \(\sqrt{15}\)
in \(\eta^{23}-1\) equal to
\(1226887701139960269\bmod p^2\).
The original zero-prime-digit units for the two
phases are 1897042743 and 1575027261.
This supplies exact depth one independently of
the scalar phase test.

It follows that **every actual order on the
target slice with \(23^2\nmid k\)** is repaired
by \(211,p,1187\), including orders with \(23\mid k\).
Use the literal congruences
\[
 j=0\bmod k,\quad j=56\bmod106,\quad
 j=a\bmod h,\quad j=21\bmod297,\quad
 j=0\bmod211,p,1187 .
\]
The only overlap between the new and old scalar
periods is 3 with 1187. The new phase pays one
23, and all the other full-return factors of
\(h\) are already paid. The zero prime digits
hold the original prime-square residuals.

## 3. Actual boundary controls and the minimized basis

Put
\[
 M=\operatorname{lcm}(y_3,y_5,y_{23},y_{47},y_{89},
                         y_{709},y_{698471}),
 \qquad \lambda^d=x_d+y_d\sqrt{15}.
\]
The full order modulo \(y_d\) is \(2d\) for \(d\ge2\):
the norm equation supplies the return at \(2d\);
any proper order divides \(2d\) and is \(\le d\).
Below \(d\) its off-diagonal entries would force
\(y_d\mid y_v\), contradicting monotonicity,
and at \(d\) the inequality \(3y_d<x_d-1<4y_d\)
excludes a return.
Thus the literal modulus above has full order
\(k=1429326908257530\).
At
\[
                      j=207637349933719443449612143817570609040
\]
the original residuals at shifts \(2,6,10\) have
units \(92,1897042743,236\) and all depths are one.
Adjoining \(y_{529}\) gives actual order \(23k\).
Neither phase of \(p\) is zero modulo \(23^2\),
so the new prime fails at that actual boundary
before lifting.

The predecessor basis was
\(\{423,1551,4717,95715,26491785,349127236995\}\).
Keeping the previous menus, the new unreflected
phase matches 283's phase 42 and 1187's phase 21
on their common 3-clock. It cannot pair with 107
at shift 10, whose phases are \(1\bmod3\).
The reflected branch can only add cases with
\(3\nmid k\), already covered. All shift-2
periods are coprime to the new period.
Thus the new route applies exactly under
\[
  23^2\nmid k,\quad 4717\nmid k,\quad
  \bigl[47\nmid k\ \text{or}\ (9\nmid k,\ 11\nmid k)\bigr],
\]
up to the already covered \(3\nmid k\) cases.
There are no odd-lift exclusions on these
compatible phases, by the exact zero prime
digits, including digits of the retained primes.

The intrinsic unchanged-menu obstructions
423, 1551 and 4717 persist. The other three
entries acquire a factor \(23^2\); additional
intersections with 423 or 1551 are absorbed.
All six entries are incomparable, so the
minimized exact basis is
\[
 \boxed{\{423,\ 1551,\ 4717,\ 50633235,\ 14014154265,\
              184688308370355\}} .
\]
The new mark does not supply a fully smooth
witness. The \(23^2\)-divisible portion of the
target slice remains outside this panel's repair,
and other primes remain outside the exclusion.

## Replay and sources

Run python3 -I -B -O replay.py. It verifies the primitive
23 factor and scalar conductor comparison, the actual
full order and all three depth-one residuals, the ending
boundary and the minimized basis. No prime search is
repeated. Predecessor JR3_698471_primitive25_repair.zip,
SHA-256 17e072705764e0f0b5694feaaaa51c4aae819404a326cc247ddc7880d875b0f8.
For standard finite-field and cyclotomic facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

For the reciprocity guard involving 7, the nonzero trace-plus-two of an element x in the common split or norm-one torus is a square exactly when x is a square in that torus: for a squared element this is the square of the trace of its square root; conversely use (x+1) divided by a square root of trace-plus-two. At a genuine root the square characters of lambda and beta agree since eta=lambda^(2j). Their trace-plus-two values 10 and 2/7 give (35/p)=+1.

Public immutable [#3686 predecessor](https://github.com/Samsen879/a303656/blob/47eb5c2d45cb16f43ea2eaa70195232f810cd7af/analysis/jr3-698471-primitive25-repair/PROOF.md).
