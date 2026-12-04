# Shift 6: what the parity and two native norms can detect

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), and \(j\ge0\).
An inert prime means a rational prime \(p\equiv3\bmod4\). Write the
original positive shift-6 residual as
\[
 R_6(j)=n_j-6=4W_j,\qquad
 W_j=(35u_j^2-1)/2=(21v_j^2+13)/2 .
\]

## 1. The native dyadic square class

Modulo 8, \(T^4=I\) and the first coordinates for \(j=0,1,2,3\) are
\(1,7,7,1\). Hence \(u_j^2=1\bmod16\) and \(W_j=1\bmod8\) for every \(j\).
In particular \(R_6(j)\) has 2-adic valuation 2 and its normalized odd
part is a square in \(\mathbb Q_2\). Removing an odd square factor leaves
the same residue modulo 8. The number of inert primes to odd depth in
\(R_6(j)\) is even on every native phase, including \(j=8\bmod16\).
This allows a second prime once one is known. It supplies no initial
prime through the dyadic parity of the residual.

## 2. Exact equivalence of the two norm tests

Let \(L_1=\mathbb Q(\sqrt{35})\), \(L_2=\mathbb Q(\sqrt{-273})\) and
\[
 A_j=1+u_j\sqrt{35},\qquad
 B_j=13+v_j\sqrt{-273}.
\]
The native identities yield
\[
 N_{L_1/\mathbb Q}(A_j)=-2W_j,\qquad
 N_{L_2/\mathbb Q}(B_j)=26W_j.
\]
At odd places test the Hilbert symbol with \(-1\), equivalently the
local norm from \(L_i(\sqrt{-1})\). At a rational prime \(p=1\bmod4\)
the symbol is trivial since \(-1\) is already a square in \(\mathbb Q_p\).
An odd inert prime \(p\) dividing \(W_j\) satisfies \(p\ne3,5,7,13\).
Indeed \(W_j\) is a unit at 3 and 7, and 5 and 13 are split in the
Gaussian field. The two displayed forms for \(W_j\) give
\((35/p)=(-273/p)=1\) for such a \(p\), so it splits in both \(L_1\)
and \(L_2\). At precisely one of the two primes above \(p\) in each
field, \(A_j\) or \(B_j\), respectively, has valuation \(v_p(W_j)\).
The conjugate factor is a unit because the sums of conjugates are
2 and 26, both prime to \(p\). The local extension by \(\sqrt{-1}\) is
unramified quadratic at each of these places. Its norm group contains
all units and exactly the even valuations. At an inert odd prime
not dividing \(W_j\) both elements are units at all its places, by
the displayed norms. It follows that in either field the odd-place
non-norms correspond one for one to inert primes of odd depth in
the original residual.

There is one dyadic place in each field, because the discriminants
are 140 and \(-1092\). The product of the odd-place Hilbert symbols
is \(+1\) by the parity in Section 1. In \(L_1\), \(A_j\) has one
positive and one negative real embedding, so its dyadic symbol is
\(-1\) by Hilbert reciprocity. This is already true at \(j=0\) when
the integer \(R_6(0)=68=2^2+8^2\) has no odd inert depth. In \(L_2\)
the infinite place is complex and the dyadic symbol is \(+1\).
Dividing \(A_j\) by \(A_0=1+\sqrt{35}\) removes the fixed real and
dyadic defects. Its odd-place symbols are preserved, since \(A_0\)
has no odd-place defects: its norm is \(-34\) and 17 is Gaussian split.

Consequently the cyclic Hasse norm theorem gives exact equivalences:
\[
 \frac{A_j}{1+\sqrt{35}}\in N_{L_1(i)/L_1}(L_1(i)^\times)
 \quad\Longleftrightarrow\quad
 B_j\in N_{L_2(i)/L_2}(L_2(i)^\times)
 \quad\Longleftrightarrow\quad W_j\ \text{is a sum of two integer squares}.
\]
The last criterion is the two-square theorem, using the complete odd
valuations and \(W_j>0\). Thus the raw real norm defect is fixed, and
the two normalized norm tests carry exactly the same odd-prime
information as the rational two-square test.

Even passing to the compositum cannot separate these two normalized
tests by multiplying their arguments. At a bad inert \(p\), the four
places in the compositum are the independent two choices of signs of
the square roots. The pair of local symbols takes the four pairs of
signs exactly once. Each nontrivial product modulo squares has precisely
two negative symbols there. At the other places both elements are
already local norms and remain so after extension. This shows explicitly
why multiplying the two norm arguments supplies no additional seed.

## 3. A full-return family where six actual seeds are silent

Use the following primes and exact full orders. The replay checks
that each prime genuinely has a depth-one hit elsewhere on the
original orbit.

| Inert prime | Full order modulo the prime | Depth-one example index |
|---:|---:|---:|
| 23 | 24 | 4 |
| 59 | 58 | 8 |
| 67 | 33 | 3 |
| 107 | 54 | 8 |
| 139 | 140 | 11 |
| 479 | 239 | 10 |

Take \(M=23^{a_1}59^{a_2}67^{a_3}107^{a_4}139^{a_5}479^{a_6}\) with
all exponents positive. Write \(k=\operatorname{ord}_M(T)\).
At a prime power the order divides the base order times a power
of that odd prime, by the binomial matrix lift. Moreover the base
order divides the prime-power order. Thus \(v_2(k)=3\) and \(53\nmid k\).
On every complete return \(R_6(j)=68\bmod M\), so the whole displayed
panel is absent. More generally one may adjoin arbitrary powers of
any additional odd prime \(r\) with \(v_2(\operatorname{ord}_r(T))\le3\)
and \(53\nmid\operatorname{ord}_r(T)\) provided \(r\ne53\). Here the
extra restriction on the prime itself is needed because its own lifts
may introduce a factor 53. Every returning odd inert prime adjoined
to \(M\) is silent for shift 6.

The same family still allows a common actual witness for shifts 2 and
10. Impose
\[
 j=0\bmod k,\quad j=8\bmod16,\quad j=56\bmod106,\quad j=0\bmod211.
\]
These conditions are compatible by CRT. The only restriction from 106
at a shared prime with \(k\) or 16 is even parity, since \(53\nmid k\).
Modulo powers of 211 the imposed index digit is zero. The replay
verifies the locked shift-2 unit 92 at depth one and the period
\(106\cdot211\) for that residual. Also \(T^{16}=I\bmod64\), which gives
\(n_j-10=192\bmod256\) on \(j=8\bmod16\). The odd part of that residual
is \(3\bmod4\), so a distinct inert prime for shift 10 has actual odd
depth on the same original index. Taking a multiple of its full
return period modulo the prime to one more than its depth preserves
both exact depths.

There is an exact finite-modulus control even on this joint progression.
For every \(C=2^bD\) with \(b\ge0\) and odd \(D\mid M\), there are ordinary
integers \(x,y\) satisfying \(x^2+y^2=W_j\bmod C\). Use a square root of
\(W_j\) and zero modulo \(2^b\), and use \(1,4\bmod D\), since
\(W_j=17\bmod D\). Combine coordinates by CRT. This is indistinguishability
at these tested moduli with the real phase and return order held fixed.
It says nothing about equality with a sum of squares as an integer.

For base modulus \(M=647722139473\) the exact order is \(576381960\).
The replay verifies \(J=3770114400360\) and period \(12891358917360\),
with both complete returns, the shift-2 depth-one unit 92, and the
shift-10 residue \(192\bmod256\). At this same \(J\) all six shift-6
seeds miss, and the normalized shift-6 residual is congruent to an
explicit sum of two squares modulo \(256M\).

## 4. No rational-function Gaussian norm identity after finite decimation

There is a complementary obstruction to trying to explain away the
remaining actual-integer problem by a single Gaussian norm identity.
Let \(K=\mathbb Q(\sqrt{15})\), \(F=K(i)\), and \(\lambda=4+\sqrt{15}\).
The original shift-6 trace is \(12+7(Y+Y^{-1})\) with
\(Y=\lambda^{2j+1}\). This follows by squaring the native expression
\(5u_j+\sqrt{15}v_j\) of norm 10. For a fixed actual phase and geometric
step let \(c=\lambda^{2e+1}\) and use the variable \(Y=cZ^m\), \(m\ge1\),
where evaluation at \(Z=\lambda^{2Dt}\) gives \(j=e+Dmt\).
The numerator of the resulting trace is
\[
 P(Z)=7c^2Z^{2m}+12cZ^m+7 .
\]
Put \(\beta=(-6+\sqrt{-13})/7\). Since \(\sqrt{-13}\notin F\),
the root field \(E=F(\beta)\) is quadratic over \(F\).
At the two primes above 7 in \(\mathbb Q(\sqrt{-13})\), \(\beta\)
has valuations \(1,-1\): 7 splits, and the numerator of norm 49
vanishes at exactly one of the two residues. These depths are unchanged
on extending to \(E\), since the three quadratic generators of \(E\)
are unramified at 7. The element \(c\) is a unit. Thus \(Z^m-\beta/c\)
is Eisenstein at a place over 7 and irreducible over \(E\). If \(z\)
is a root, \(cz^m=\beta\), so \(F(z)\) contains \(E\) and has degree
\(2m\) over \(F\). Hence \(P\) is irreducible over \(K(i)\).

The trace \(P(Z)/(cZ^m)\) has valuation one at \(P\) in \(K(i)(Z)\).
A rational-function sum of two squares over \(K(Z)\) factors as
\((a+ib)(a-ib)\), whose valuations at \(P\) are equal by conjugation
and sum to an even number. This excludes such an identity after any
fixed phase, step, or finite decimation, and remains true after
division by 4 or multiplication by a square. It does not assert
anything about which specializations are Gaussian norms.

## Controls and scope

Run `python3 -I -B -O replay.py`. At the native index \(j=8\), a full
return modulo 496, the two fields each mark one prime ideal above
each of 59 and 107, with the original residual at exact depth one.
The same script checks the square-sum control at \(j=0\), the joint
blocked-panel return, and the explicit finite-modulus surrogate.
Existence of an odd-depth inert prime for shift 6 somewhere on the
blocked-panel family is left open by the parity and norm arguments.
There is no conclusion about the full original witness menu.

Read-only sources:
- J. S. Milne, Class Field Theory, the Hilbert symbol and cyclic Hasse norm theorem. https://www.jmilne.org/math/CourseNotes/CFT.pdf
- Pinned #3544, be1f46a91f2638798c0e97daebaa39e7cb7453cb, for the original 211 and 479 seeds. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
