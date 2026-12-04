# Removing the isolated 11891 obstruction and slicing the 709 cylinder

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4\).
Write \(R_b(j)=n_j-b\), \(\lambda=4+\sqrt{15}\),
and \(\lambda^h=x_h+y_h\sqrt{15}\).
The order \(k\) below is always the full matrix order
\(\operatorname{ord}_M(T)\). The original identity is
\(R_b(j)=18-b+7(Y+Y^{-1})\), \(Y=\lambda^{2j+1}\).
The shift-6 scalar roots are \(\beta_6^{\pm1}\)
with \(\beta_6=(-6+\sqrt{-13})/7\).
We keep the shift-2 menu \(\{211,179\}\) and shift-10
menu \(\{107,1187,283\}\) throughout.

The predecessor obstruction basis with shift-6 menu
\(\{97843\}\) is
\(\{423,709,1551,4717,11891\}\).
The shift-2 condition alone is \(4717=53\cdot89\nmid k\).
The two active routes for the other shifts have original
phases
\[
\begin{array}{c|r|r|r}
 &p&h=\operatorname{ord}_p(\lambda^2)&a\\\hline
6&97843&48921&48645,\ 275\\
10&1187&297&21,\ 275\\
10&283&141&42,\ 98\\
10&107&27&1,\ 25 .
\end{array}
\]
These reflect by \(a\mapsto-1-a\bmod h\), and the full
return and lift data are replayed below.

## 1. Two uniform repairs with no change to the other menus

Admit 23 at shift 6, from the original residual
\(R_6(4)=813489668=4\cdot23\cdot8842279\).
Its exact scalar period is 12, with addresses 4 and 7.
Both are \(1\bmod3\), so the only compatible shift-10
prime of the unchanged menu is 107. Choose
\[
 j\equiv4\bmod12,\quad j\equiv1\bmod27,\quad
 j\equiv0\bmod23,\quad j\equiv0\bmod107 .
\]
These combine with \(j=0\bmod k\) precisely when
\(3\nmid k\); the 2-part is unrestricted because
\(4\) is zero modulo the full 2-part of 12.
The original units at the two zero-digit addresses
are 6 and 13. Thus the result holds at exact depth one,
also when \(k\) contains either witness prime.
The chosen shift-2 clock and its zero prime digit
combine too whenever \(4717\nmid k\): for 211
take the even phase 56, period 106; for 179 take
phase 32, period 89. The only period overlap with
these two new clocks can be 2, paid by 56 and 4.

This removes **every order divisible by \(11891=
47\cdot11\cdot23\) and free of the other four original
obstructions**. Indeed \(1551=47\cdot3\cdot11\nmid k\)
then forces \(3\nmid k\). It also pays the \(709\)-divisible
3-unit orders outside the shift-2 obstruction. With just
this admission the exact replacement basis is
\[
                        \{423,\ 1551,\ 2127,\ 4717\}.
\]
For the joint shift-6/10 part, lcm each original
obstruction with 3, since the new route works
exactly when \(3\nmid k\). The old 11891 entry is
absorbed by 1551; 709 becomes \(2127=3\cdot709\).
The shift-2 obstruction is unaffected.

One can also use **107 at shift 6**, from the literal
\(R_6(8)=12007889899609028\).
Its exact scalar period is 27 with addresses 8 and
18. Its shift-6 role is distinct from its shift-10
role, and the same prime cannot serve both at a
common index since the residuals differ by 4.
It cannot pair with 1187 either, whose two residues
modulo 27 are 21 and 5. With 283 it yields the route
\[
 j\equiv18\bmod27,\quad j\equiv42\bmod141,\quad
 j\equiv0\bmod107,\quad j\equiv0\bmod283 .
\]
This combines with the full return precisely when
\(27\nmid k\) and \(47\nmid k\).
The other matching pair, 8 and 98, is already
covered by these conditions.
The original units at the displayed addresses are
16 and 122. All additions of the shift-2 and digit
locks are compatible as above. The step \(p h\)
holds the actual residual modulo \(p^2\) at each
prime by binomial lifting of \(\lambda^{2h}\).
Thus with both admissions 23 and 107 at shift 6
the exact minimal basis becomes
\[
            \boxed{\{423,\ 1551,\ 4717,\ 19143,\ 99969\}}.
\]
Here \(19143=27\cdot709,\ 99969=3\cdot47\cdot709\).
This follows by lcm with the two new route failures;
equivalently intersect the old joint-failure set
with \(3\mid k\) and \((27\mid k\text{ or }47\mid k)\).
The argument proves these bases for every actual
full order and all powers, not just sampled moduli.

For actual controls \(M=y_{k/2}\), the full order is
\(k\) at each of the following \(k\). The units are
for shifts \(2,6,10\).

| Full order \(k\) | Original index | Witness primes | Units |
|---:|---:|---|---|
| 23782 | 529409247004 | 211,23,107 | 92,6,13 |
| 4254 | 51533363260944 | 211,107,283 | 92,16,122 |
| 12762 | 51533363260944 | 211,107,283 | 92,16,122 |

The first order isolates the old 11891 obstruction.
The other two have \(709\mid k\) with \(v_3(k)=1,2\).
To see that the moduli really have those orders,
\(\operatorname{ord}_{y_m}(T)=2m\) for \(m\ge2\):
the norm identity gives the full return at \(2m\),
and any smaller order divides \(2m\), so is \(\le m\).
Below \(m\) off-diagonal entries would force
\(y_m\mid y_v\), impossible; at \(m\) one has
\(3y_m<x_m-1<4y_m\).

## 2. A structural restriction on a remaining cofinal slice

Consider the still open cofinal slice of even genuine orders
\[
  3\cdot47\cdot89\cdot709\mid k,\qquad
  9\nmid k,\quad11\nmid k,\quad53\nmid k.
\]
It lies outside the other original four cylinders.
With the unchanged shift-2 and shift-10 menus,
the selected original phases must satisfy
\(j=56\bmod106\) and \(j=21\bmod297\).
Indeed 179 is blocked by 89, 107 is blocked by 3
in its shift-10 role, and 283 is blocked by 47.
The reflected 1187 phase is blocked by 3.
In particular \(v_3(j)=1\), \(j=10\bmod11\),
and \(j=3\bmod53\).

For a good inert shift-6 witness, let \(h\) be its
actual scalar period and \(m=\operatorname{ord}(\lambda^{2j})\)
the order of the selected marked ratio in the torus.
Then \(m=h/\gcd(h,j)\). For any finite proposed list
of shift-6 witnesses, the slice permits us to pay
the full clocks of every prime outside \(\{3,11,53\}\)
in that list: just adjoin their maximum powers to
\(k\) and take the resulting even order at \(y_{k/2}\).
No forbidden 3, 11 or 53 power is thereby added.
It follows that a finite list covering the whole
slice must contain a genuine candidate with
\[
           m=3^A11^B53^C>1 .
\]
The strict inequality holds since \(\lambda^{2j}=1\)
at a shift-6 root would require \(p\mid R_6(0)=68\),
which has no good inert prime factor.
This reduction concerns coverage of a cofinal slice,
not a restriction on the marked orders at every
single unsaturated modulus.

There is an infinite obstruction to one natural
way of generating these candidates. No good inert
shift-6 hit has **split** torus order
\(p-1=2q^u\) for \(q=11\) or \(53\), \(u\ge1\).
If \(u\) is even then \(3\mid p\).
If \(u\) is odd then \(p=2\bmod3\), hence
\((3/p)=+1\) by reciprocity and \(p=3\bmod4\).
Splitting of \(\sqrt{15}\) forces \((5/p)=+1\).
For \(q=11\), however, \(p=3\bmod5\).
For \(q=53\) the odd powers modulo 5 are 2 or 3,
so \(p=0\) or \(2\bmod5\). All contradict the
prime and split requirements. The same proof rules
out the split \(q=47\) construction.
For \(q=11\) a nonsplit torus order \(p+1=2^w11^u\)
forces \(w=1\bmod4\) and \(w\ge5\):
primality modulo 3 forces \(w,u\) of opposite parity,
then \(p=1\bmod3\) and \((3/p)=-1\).
The nonsplit character \((15/p)=-1\) requires
\((5/p)=+1\). Since \(p=2^w-1\bmod5\), only
\(w=1\bmod4\) survives. A nonsplit inert torus
has \(w\ge2\), giving the claim.
These exclusions concern the stated prime-power
torus constructions; larger mixed torus orders
remain possible.

## 3. Complete first-label exclusions with the locked shift 10

The first labels \(m=3,9,11\) in the cofinal
reduction cannot work with the forced 1187 phase.
For a selected shift-6 marked ratio of order \(m\),
the rational prime divides the integer
\[
 C_m=7^m(\lambda^m+\lambda^{-m}-\beta_6^m-\beta_6^{-m}).
\]
This follows by the two reciprocal factors, one of
which vanishes. The trace recurrences with product
49 and traces 56 and \(-12\) give the exact identities
\[
 C_9=4\cdot17\cdot23\cdot107\cdot28023077629,\qquad
 C_{11}=4\cdot17\cdot67\cdot3126276495189607 .
\]
The two large factors have complete Lucas primality
certificates in the replay. In the first equation
the only good inert primes are 23 and 107.
For 23 the original shift-6 phases are \(1\bmod3\);
for 107 they are 8 and 18 modulo 27, both distinct
from the forced 21. The same argument applies to
label 3 since it divides 9 and its primes divide
\(C_9\).

For label 11 the good inert primes are 67 and
\(3126276495189607\). The former has actual shift-6
period 33 and phases 3 and \(-4\).
The latter has exact scalar period
\(521046082531601=11\cdot19^2\cdot137\cdot957757763\)
and actual phase \(331574779792837\), with its
reflected mate. Their complete root addresses
modulo 11 are \(\{3,7\}\) and \(\{9,1\}\), respectively.
Neither pair contains 10, which is forced by the
unchanged shift-10 witness. In particular a
genuine shift-6 mark of exact order 11 at the large
prime still fails synchronization. These factor
identities close the three labels with no prime
scan. They leave higher and mixed marked labels
open and do not rule out other shift-6 primes on
the remaining actual orders.

## Replay and source

Run python3 -I -B -O replay.py. It recomputes both
replacement obstruction bases by the scalar compiler
with certified unit lifts, checks all original
positive controls, and checks the complete
first-label factor and phase certificates.
Predecessor JR3_full_return_order_obstruction_basis.zip,
SHA-256 a2f5cf5704ebe1aacb8b20f726fce632ecf79d7404050bcac149efd2c4177048.
For standard finite-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

The even-order slice is essential for forcing phase 56 rather than its reflected phase 49; it is enough for the cofinal finite-panel necessity argument. This additional restriction is not used in either all-order replacement basis of Section 1.

[Immutable public predecessor #3660](https://github.com/Samsen879/a303656/blob/6af7972aadd02dda25e8da1d866ec3ff02036e53/analysis/jr3-full-return-order-obstruction-basis/PROOF.md). Run `python3 -I -B independent.py` for a separate finite cross-check using direct CRT compatibility and considering every native scalar orientation; this is not the proof of arbitrary-order coverage.
