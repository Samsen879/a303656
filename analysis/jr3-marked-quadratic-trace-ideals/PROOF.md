# Marked strong gcd for the shift-10 trace

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\).
A full return modulo \(M\) means \(T^j=I\bmod M\), with \(j\ge0\).
Write \(R_s(j)=n_j-s\). A witness is a rational prime
\(p\equiv3\bmod4\) at finite odd depth in the original \(R_s(j)\).

## 1. Two marked factors in the quadratic subfield

Set
\[
s=\sqrt{15},\quad t=\sqrt{-33},\quad r=st/3,\quad r^2=-55,\quad
E=\mathbb Q(s,t),\quad F=\mathbb Q(r),
\]
\[
\lambda=4+s,\quad \beta=(-4+t)/7,\quad
\eta_+=\beta/\lambda,\quad\eta_-=\beta^{-1}/\lambda.
\]
The simultaneous sign reversal of \(s,t\) sends each \(\eta\) to
its inverse and fixes \(F\). The sign reversal of \(t\) alone
exchanges the two \(\eta\)'s and restricts to conjugation on \(F\).
The respective traces are \((-32\mp6r)/7\).

The integer trace from the shift-10 test is
\[
K_m=7^m(\lambda^m+\lambda^{-m}-\beta^m-\beta^{-m})
    =(7\lambda)^m(\eta_+^m-1)(\eta_-^m-1).
\]
The factorization follows from \(\eta_+\eta_-=\lambda^{-2}\).
The traces are integral after scaling by \(7^m\). Specifically,
\(7\lambda\) and \(7\lambda^{-1}\) give a trace recurrence with
coefficients \(56,49\), and \(7\beta\) and \(7\beta^{-1}\) give
coefficients \(-8,49\). Thus \(K_1=64\).

For odd \(m=2d+1>0\), retain the marks by setting
\[
U_m^\pm=7^d\sum_{i=-d}^d\eta_\pm^i.
\]
Writing \(c_\pm=-32\mp6r\), the symmetric sum recurrence gives
\(U_1^\pm=1,\ U_3^\pm=c_\pm+7\) and
\[
U_{m+2}^\pm=c_\pm U_m^\pm-49U_{m-2}^\pm\qquad(m\ge3,\ m\text{ odd}).
\]
Consequently \(U_m^+\) and \(U_m^-\) are conjugate algebraic integers
in \(\mathbb Z[r]\subset\mathcal O_F\). Each \(\eta\) is a unit in
\(\mathcal O_E[1/7]\). In fact neither is a root of unity, since
its trace \(c_\pm/7\) is not integral at any prime of \(F\) over 7.
Here \(N_{F/\mathbb Q}(c_\pm)=3004\) is prime to 7.
Finally
\[
 U_m^\pm=7^d\eta_\pm^{-d}\frac{\eta_\pm^m-1}{\eta_\pm-1},
 \qquad
 U_m^+U_m^-=N_{F/\mathbb Q}(U_m^+)=K_m/64 .
\]
The second identity uses \((\eta_+\eta_-)^{-d}=\lambda^{m-1}\)
and the factored formula for \(K_m\) and \(K_1\).

## 2. Exact ideal gcd and exact loss under the norm

For all positive \(m,n\), the Euclidean identity in
\(\mathcal O_E[1/7]\) gives
\[
(\eta_\pm^m-1)+(\eta_\pm^n-1)=(\eta_\pm^{\gcd(m,n)}-1).
\]
For example, if \(m>n\) subtract
\(\eta_\pm^{m-n}(\eta_\pm^n-1)\) from \(\eta_\pm^m-1\)
and use the Euclidean algorithm. Here and below \(+\) is ideal sum.

For odd positive \(m,n\), this yields the global marked identity
\[
\boxed{(U_m^\pm)+(U_n^\pm)=(U_{\gcd(m,n)}^\pm)
       \quad\text{in }\mathcal O_F.}
\]
At a prime \(\mathfrak P\) of \(E\) away from 7, the valuation of
\(U_m^\pm\) is \(v_{\mathfrak P}(\eta_\pm^m-1)-
v_{\mathfrak P}(\eta_\pm-1)\). A common subtraction commutes with
the minimum. Restricting to \(\mathcal O_F\) divides each of the
three valuations by the same ramification index. At every prime
of \(F\) above 7 the recurrence gives \(U_{2d+1}^\pm\equiv
c_\pm^d\), a unit, so the same identity holds there.

Let \(g=\gcd(m,n)\) with \(m,n\) odd. At a rational prime with
only one prime of \(F\) above it, valuation of the norm is the
ideal valuation multiplied by the residue degree. Therefore
\(v_p(\gcd(K_m,K_n))=v_p(K_g)\). If \(p\) splits, fix its primes
\(\mathfrak p,\bar{\mathfrak p}\). Write
\(a_m=v_\mathfrak p(U_m^+)\), \(b_m=v_{\bar{\mathfrak p}}(U_m^+)\).
With \(A=a_m-a_n\), \(B=b_m-b_n\), the excess is exactly
\[
\boxed{v_p(\gcd(K_m,K_n))-v_p(K_g)=
 \frac{|A|+|B|-|A+B|}{2}.}
\]
Indeed \(v_p(K_m)=v_p(64)+a_m+b_m\), while the two separate
contributions for \(g\) are minima. This holds at every split
prime, including 2. The excess is positive precisely when \(A,B\)
have opposite signs, and then equals \(\min(|A|,|B|)\).
After removing 64, a shared rational prime with no shared marked
ideal occurs exactly when one label hits only \(\mathfrak p\)
and the other hits only \(\bar{\mathfrak p}\). Opposite strict
inequalities can also give excess depth at a prime already shared.

## 3. Exact 1187 control and its infinite local rule

The rational prime \(p=1187\equiv3\bmod4\) is unramified in \(E\).
Both 15 and \(-33\) are nonsquares modulo \(p\), so \(F\) splits
and its primes are given by \(r=124,-124\bmod p\).
Choose \(\mathfrak p\) to have \(r=124\). A lift of this root
modulo \(p^2\) is 1221547. The other lift is its negative.

At the selected place write \(s^2=15\), so \(t=(124/5)s\)
in the residue field. The two \(\beta\)'s are
\(169+614s\) and \(169+573s\). Direct ring powers give
\[
 \lambda^{43}=\beta,\quad \lambda^{551}=\beta^{-1}\pmod{\mathfrak P}.
\]
The order of \(\lambda\) modulo this prime is 297,
and so is the order of \(\lambda^2\). The orders of \(\eta_+\)
and \(\eta_-\) are \(297/\gcd(297,21)=99\) and
\(297/\gcd(297,275)=27\), respectively. The conjugate place
exchanges these two orders. Substituting the two roots of
\(r^2=-55\bmod p^2\) in the integral recurrence gives the
least residues of \(U_m^+\).

| \(m\) | At \(\mathfrak p\), mod \(p^2\) | At \(\bar{\mathfrak p}\), mod \(p^2\) | Pair of valuations |
|---:|---:|---:|---:|
| 9 | 1026795 | 1202745 | \((0,0)\) |
| 27 | 935489 | \(518p\) | \((0,1)\) |
| 99 | \(1134p\) | 951296 | \((1,0)\) |

At both primes the denominator \(\eta_+-1\) is a unit.
For an unramified place at odd \(p\), if \(x-1\) has depth \(d\ge1\),
then raising \(x\) to a power prime to \(p\) preserves \(d\),
and raising it to \(p\) increases \(d\) by one. Expand
\((1+(x-1))^u\) for a unit exponent \(u\), or for \(u=p\):
the first term has strictly smaller valuation than all others.
Thus the complete rule for odd \(m>0\) is
\[
(a_m,b_m)=(1+v_p(m))(\mathbf1_{99\mid m},\mathbf1_{27\mid m}).
\]
For \((27,99)\) the integer gcd gains precisely one power of 1187
over \(K_9\). For all \(m=27u,\ n=99v\) with \(u,v\) positive odd,
\(11\nmid u\) and \(3\nmid v\), the loss is exactly
\(1+\min(v_p(u),v_p(v))\). These are trace labels.

The individual marked ideal cannot be obtained by extension of a
rational ideal. Indeed \(U_{99}^+\) has unequal valuations over 1187,
whereas a rational ideal extends with equal valuations. The same
argument rules out extension to \(E\) from either of its other
quadratic subfields, \(\mathbb Q(s)\) and \(\mathbb Q(t)\), since
1187 is inert in each and both extensions are unramified there.
Thus \(F\) is the smallest subfield of \(E\) supporting this entire
marked ideal sequence. This assertion concerns ideal descent.

## 4. Original return and exact odd depth

The exact Pell identity is
\[
 (5u_j+s v_j)^2=10\lambda^{2j+1},\qquad
 R_{10}(j)=8+7(Y+Y^{-1}),\quad Y=\lambda^{2j+1}.
\]
This follows by multiplying \((5u_j+s v_j)\) by \(\lambda\) under
\(T\), and by taking its initial value \(5+s\).
So the targets \(Y=\beta,\beta^{-1}\) exhaust the \(p=1187\)
roots, at the actual indices \(21,275\bmod297\). More generally
for every odd \(p\nmid 3\cdot5\cdot7\cdot11\), an original root
forces the characters of 15 and \(-33\) to agree: if their signs
differ, the Frobenius action on equality \(Y=\beta^{\pm1}\)
forces \(\beta=\beta^{-1}\). The roots are distinct at these
primes. In particular any such original root occurs at a
rational prime split in \(F\).

Suppose \(3\mid k=\operatorname{ord}_M(T)\). The phase 275 is then
excluded at full returns. Phase 21 is reachable exactly when
\(\gcd(k,297)=3\), equivalent to \(9\nmid k\) and \(11\nmid k\).
In that case the simultaneous congruences \(j=0\bmod k\),
\(j=21\bmod297\) and \(j=0\bmod1187\) are compatible. Here the
lift is a different calculation: at the smallest nonnegative
solution to the last two conditions, \(j=327612\), the original
\(R_{10}(j)\) is \(236p\bmod p^2\), and \(T^{297p}=I\bmod p^2\).
Thus the selected phase has an exact depth-one witness at a full
return, irrespective of the power of \(p\) in \(k\).

The exact common-return replay takes \(M=2^{11}29^2 47^2=
3804710912\) and \(k=10467840\). At
\(j=19957768089026388943065600\) it checks the original depth-one
units \(92,47538,236\) at \(211,97843,1187\) for shifts \(2,6,10\).
Multiplying this same modulus by 27 changes the full order to
31403520. Both 1187 phases are then lost, while the two earlier
depth-one locks can still be imposed at one full return.
This is a selected-prime obstruction. It gives no exclusion
of all possible witnesses to shift 10.

## Replay and sources

Run python3 -I -B -O replay.py. All certificate checks are active
with -O. The replay uses integer recurrences and modular powers.
The ideal identities and the infinite local rule follow from
the proofs above. They do not convert a trace factor
automatically into a root, a full return, or an odd residual
valuation.

Predecessor certificate JR3_rank99_1187_strong_gcd.zip,
SHA-256 15d07957944a19af34a539eb1f83aeaa491ff73178ef0119033dc0067ca032c2.
For the standard ideal facts see Chapter 3 of
[J.S. Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

Published native 1187 predecessor: [#3634](https://github.com/Samsen879/a303656/blob/99123f10574c2167e3d94fd974827c0db3ff23b1/analysis/jr3-unpaid99-native-witness/PROOF.md).
