# R8-01: independently oriented residual blocks and a universal physical-window obstruction

This note is an independent derivation from the original circle and the
three byte-pinned input files.  It does not assume the R7-01 group theorem.
It does not factor the actual residual integer R.  Its statements about
the original square roots and stock are deliberately separated from the
circle and physical-window statements.

## 1. Fixed objects and conventions

Use the original constants

\[
g=3^{22610},\quad B=3^{92378},\quad
A=(B-g)/2,\quad S=(B+g)/2,
\]

and the complete receiver U reconstructed from the first original axis in
`axes.json`.  The label `1694572635` is only U modulo 2^32.  The reconstruction
in `exact_arc_cover.py` checks

\[
26U=169a_*^2+b_*^2+169d_*^2+t_*^2,
\quad a_*b_*=A,\quad d_*t_*=S.
\]

The full receiver has hexadecimal SHA256

`484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf`.

Write

\[
L_*=b_*-13a_*,\quad T_*=t_*-13d_*,\quad
\sigma=26(U-B),\quad C=\sigma/676,
\]

\[
\beta_*=u_*+iv_*,\quad
u_*=(5L_*+12T_*)/338,\quad v_*=(5T_*-12L_*)/338.
\]

Thus

\[
N(\beta_*)=C,\quad\gcd(u_*,v_*)=1,\quad
u_*\text{ odd},\quad v_*\equiv2\pmod4,
\]

and original coordinates are always recovered by

\[
L+iT=(10+24i)\beta.
\tag{1}
\]

Set

\[
D_7=5\cdot53\cdot1697\cdot4289\cdot5501\cdot87613\cdot5301533
=4928280609526098125606605,
\]

\[
R=C/D_7,\qquad\gcd(R,ASD_7)=1,\qquad\gcd(R,26)=1.
\]

The actual R has 146328 bits and hexadecimal SHA256

`a0f276f2c644f57abc3f4a4a918fc44c63fe7c159d55c666268e47ae9146b9e2`.

The squarefreeness of R is neither asserted nor needed.  Primitive seed
plus odd norm imply that each rational prime dividing C splits in Z[i],
and that the seed contains only one Gaussian direction over each such
prime.  For every h dividing C, define

\[
\gamma_h=\gcd_{\mathbf Z[i]}(\beta_*,h),\quad
N(\gamma_h)=h,\quad
\beta_h=(\beta_*/\gamma_h)\overline{\gamma_h}.
\tag{2}
\]

Gaussian unit choices change beta_h only by sign.  A positive original
trace T selects the sign uniquely, since 13 does not divide C and T=0
would force C to be 169 times a square.  Nonprimitive target beta_h is
retained throughout.

## 2. Exact denominator law for two independent blocks

Let r be any positive divisor of R, and s=R/r.  Coprimality of r and s is
not assumed.  Choose gamma_r and gamma_s with

\[
\gamma_r\gamma_s=\gamma_R,\qquad N(\gamma_r)=r,
\qquad N(\gamma_s)=s,
\]

where gamma_R is in the original Gaussian orientation.  Define

\[
\rho_r=\gamma_r/\bar\gamma_r,\qquad
\rho_s=\gamma_s/\bar\gamma_s.
\]

Let U_R be all rational norm-one Gaussian numbers whose reduced common
denominator is coprime to R.  For arbitrary eta in U_R and arbitrary
integers m,n, consider

\[
\beta'=\eta\rho_r^m\rho_s^n\beta_*.
\tag{3}
\]

Reduce the positive rational number r^m s^n to X/Y with coprime positive
integers X,Y.  Then the part supported on rational primes dividing R of
the reduced denominator of **each** of Re(beta'), Im(beta'), L' and T' is
exactly

\[
\boxed{D_R(m,n)=X\,Y/\gcd(Y,R).}
\tag{4}
\]

Consequently the two-block word is integral at all primes dividing R if
and only if

\[
\boxed{X=1,\qquad Y\mid R.}
\tag{5}
\]

This is a factorization-free test: form the rational power product using
integer powers and gcd reduction, then use one further gcd with R.

### Proof

At a rational prime p dividing R, write e=v_p(R), f=v_p(r),
g=v_p(s), so f+g=e.  Choose p=pi*bar(pi) in the original seed direction.
The two Gaussian valuations of (3) are

\[
(e+w,-w),\qquad w=mf+ng.
\]

Eta is a unit at both places.  If w>0, the two ordinary coordinates both
have valuation -w; if w<-e, both have valuation e+w; otherwise both are
p-integral.  In the negative cases the two Gaussian valuations differ,
so the least valuation cannot cancel in either real or imaginary part.
The multiplier 10+24i has norm 676, coprime to R, so the same assertion
holds for both original coordinates L and T.

The p exponent in X is max(w,0), that in Y is max(-w,0).  The p exponent
of the right side of (4) is therefore

\[
\max(0,w,-e-w),
\]

which is exactly the denominator exponent just obtained.  This proves
(4) and (5).  No point has been made primitive.

If (5) holds and the **global** endpoint is integral, its two original
ordinary gcd projections are

\[
\boxed{E_+=R/Y,\qquad E_-=Y.}
\tag{6}
\]

The R-external denominator of eta still has to be checked.  Passing (5)
does not make an arbitrary eta-output globally integral.

Complex conjugation creates no omitted word type.  Indeed

\[
\bar\beta_*/\beta_*
=(\bar\gamma_{D_7}/\gamma_{D_7})\rho_r^{-1}\rho_s^{-1},
\]

and the first factor belongs to U_R.  Every finite word in U_R, the two
independent phases, their inverses and conjugation therefore has form
(3), with no bound on word length and with noninteger intermediate points
allowed.

### A necessary caution about nonunitary blocks

For a unitary split gcd(r,s)=1, (5) allows precisely

\[
(m,n)\in\{0,-1\}^2,
\qquad Y\in\{1,r,s,R\}.
\tag{7}
\]

This four-corner conclusion is false for a nonunitary split.  For example,
R=5*17^3, r=17 and s=5*17^2 have R not a perfect power and are coprime to
the original direction norm 676.  The independent word (m,n)=(1,-1)
has r^m s^n=1/85 and hence an integer endpoint with
E_-=85, E_+=289.  Its two exponent coordinates differ by 2.  Thus a
parity-restricted exponent subgroup does not automatically reduce to
synchronized endpoints in the nonunitary problem.

The actual statement that R is not a perfect power does not imply that
each separately selected block is not a perfect power.  If arbitrary
rational normalized block phases are allowed, block saturation must also
be proved or retained; it cannot be inherited from a global gcd of all
prime exponents.

## 3. Finite endpoint reduction without factoring r or s

A gcd-free basis of r,s consists of pairwise coprime integers b_i>1 and
nonnegative integer pairs (alpha_i,beta_i), not both zero, such that

\[
r=\prod_i b_i^{\alpha_i},\qquad
s=\prod_i b_i^{\beta_i}.
\]

It can be produced by repeatedly splitting two overlapping bases using
their ordinary gcd, combining equal bases, and omitting bases 1.  Each
proper split decreases the product of the displayed bases, so the
process terminates.  It is not prime factorization.

With j=m+1 and k=n+1, the complete R-integrality conditions are

\[
\boxed{0\le\alpha_i j+\beta_i k\le\alpha_i+\beta_i
\quad\text{for every i}.}
\tag{8}
\]

If r,s are proper factors of an R that is not a perfect power, their two
exponent columns are linearly independent.  Otherwise r=t^a,s=t^b for
one integer t>1 and positive a,b, making R=t^(a+b).  Therefore two
nonparallel strips in (8) already bound a finite polygon.  All remaining
strips merely cut it down.  Exact rational vertices and integer interval
bounds give the finite set without imposing a heuristic exponent cap.

The full integer endpoint set of the group in (3), after canonical parity
and positive T, is exactly

\[
\boxed{\{\beta_h: h=qY,\quad q\mid D_7,\quad
Y\mid R,\quad Y\in\langle r,s\rangle\}.}
\tag{9}
\]

Here the angle brackets on the right mean the multiplicative subgroup of
positive rationals generated by r and s.  For necessity use (6) and
the primitive-seed divisor classification (2).  For sufficiency, choose
a pair m,n giving 1/Y and then apply the D7-supported phase for q.
Every globally integral endpoint with a given R-profile differs from
this point by a phase whose denominator first divides C and then, by
R-unitness, divides a power supported on D7.  Thus no additional integral
endpoints are lost by (9).

This gives an exact finite **gate** for closing a particular two-block
group.  It does not assert that its newly appearing mixed endpoints fail
the original square and stock tests.

## 4. New theorem: D7 always moves each R allocation into the original physical windows

Let the original literal negative endpoints be L0<L1<0.  Define

\[
\Delta=\left\lceil(L_1-L_0)/16\right\rceil,\quad
\ell_0=L_0+\Delta,\quad\ell_1=L_1-\Delta.
\tag{10}
\]

Let t0 and t1 be the **original rounded integer endpoints**

\[
t_0=\left\lceil\frac{\sqrt{\sigma-L_0^2}+
\sqrt{\sigma-L_0^2+52S}}2\right\rceil,
\quad
t_1=\left\lfloor\frac{\sqrt{\sigma-L_1^2}+
\sqrt{\sigma-L_1^2+52S}}2\right\rfloor.
\]

**For every positive divisor r of the actual R**, with no squarefree or
unitary restriction, there exist q dividing D7 and a sign such that the
exact point beta_(q r) from (2) satisfies all of

\[
\ell_0<L<\ell_1,\qquad L_0<L<L_1<0<T,\qquad L^2+T^2=\sigma,
\tag{11}
\]

\[
u\text{ odd},\quad v\equiv2\pmod4,\quad
(3L+2T)/26,(3T-2L)/26\in\mathbf Z,
\tag{12}
\]

\[
\boxed{t_0<\frac{T+\sqrt{T^2+52S}}2<t_1,}
\qquad
\boxed{E_+=R/r,\quad E_-=r.}
\tag{13}
\]

The expression in the middle is a real height function.  The theorem
does not declare its square root or its value integral.

### Exact finite certificate for all r at once

For the 128 divisors q of D7 compute gamma_q=x_q+i y_q.  The phase
bar(gamma_q)/gamma_q has direction vector

\[
w_q=(x_q^2-y_q^2,-2x_qy_q).
\]

Choose its sign so it lies in the upper half-plane, including the
positive real axis.  Sort these 128 directions using integer
determinants.  For each consecutive pair, including the cyclic last-to-
negative-first pair, the replay verifies

\[
\boxed{\det(w_q,w_{q'})>0,\qquad
w_q\cdot w_{q'}>16\det(w_q,w_{q'}).}
\tag{14}
\]

Thus every cyclic angular gap modulo pi is strictly less than
alpha=arctan(1/16).  The largest tangent is exactly

\[
\frac{262445616231662992086684}{4921287642960093420271237}<\frac1{16},
\tag{15}
\]

at masks 95 and 32 in the explicitly ordered prime list above.

For the inner physical arc, put a=-ell0, b=-ell1, Q=sigma-b^2 and
D=257a^2-sigma-255b^2.  The exact actual input checks are

\[
256\sigma>257b^2,\qquad D>0,\qquad D^2>1024b^2 Q.
\tag{16}
\]

Rotation by alpha sends (-b,sqrt(Q)) to

\[
\bigl((-16b-\sqrt Q)/\sqrt{257},
(-b+16\sqrt Q)/\sqrt{257}\bigr).
\]

The second coordinate is positive by the first inequality in (16).
The other two inequalities give 16b+sqrt(Q)<sqrt(257)a, so its first
coordinate is greater than -a.  Therefore the inner physical arc has
angular width strictly **greater** than alpha.

For any r, all points beta_(q r) are obtained by translating the same
128 phase directions.  Translation does not change the largest cyclic
gap.  An open arc longer than that largest gap contains one of the
points.  This proves (11).  Since gcd(r,D7)=1, the q factor still divides
the same original D7 Gaussian support, so the transformed point is an
integer and its R orientation is unchanged.  This proves the E-pair in
(13), including nonprimitive targets.

The odd denominators and even imaginary numerators of these phases
preserve canonical parity.  The original direction conditions follow
directly from (1): their quotients are 3u-2v and 2u+3v.  This proves (12).

Finally the replay verifies, using the original t0 and t1,

\[
t_0^2>13S,\quad t_1^2>13S,
\]

\[
(t_0^2-13S)^2<(\sigma-\ell_0^2)t_0^2,
\quad
(t_1^2-13S)^2>(\sigma-\ell_1^2)t_1^2.
\tag{17}
\]

Because x -> x-13S/x is strictly increasing for x>0, (17) proves that
the entire inner arc is strictly inside the literal t0,t1 window.  No
continuous endpoint has replaced a rounded endpoint.

### Meaning for the unresolved mother problem

This theorem applies to every R divisor, without obtaining any of them
by a factor search.  In particular, if r is a proper R allocation, it
cannot be ruled out uniformly by the original L window, the original
real t window, canonical parity, or the original 13 direction: one of
the genuine D7 redistributions passes all of these exact gates and
retains that same proper E-pair.

It remains possible that all such points fail one of the original
remaining square or stock gates.  No counterexample to that assertion
is given here.

### Counting corollary: distinct residual classes are not merged

Let tau_div(R) be the number of positive divisors of the actual R.
There are at least

\[
\boxed{\tau_{\rm div}(R)+2}
\]

distinct canonical integer circle points in the strict inner arc which
also pass both original real physical-height gates and the original
direction.  For each r dividing R, the theorem gives one such point
whose ordinary gcd E_- is exactly r.  Points from different r classes
are distinct because a single point has only one E_- value.  This
argument includes nonunitary r; it does not merge r with R/r or discard
nonprimitive targets.

The actual replay supplies two distinct strict-inner points for r=1
and two for r=R, rather than just one in each class.  The other
tau_div(R)-2 classes contribute at least one each, giving the bound.
No factor of R or point from a proper r class has been numerically
recovered in this proof.

If the separate certificates that the actual R is composite and is
not a perfect power are both replayed, R has at least two distinct
rational prime supports.  Therefore tau_div(R)>=4 and the displayed
lower bound is at least 6.  At least two of those points lie outside
the synchronized residual classes r=1,R.  This is a rigorous
nonconstructive existence statement on the original circle.  It
does not supply four original integer roots, a stock allocation, or
a complete mother-axis candidate.

### Stronger count from complementary classes: at least seven points

There is a further exact geometric improvement which keeps the r and
R/r classes distinct.  In canonical beta-angle coordinates choose the
open arc

\[
I'=\bigl(\arg(200+209i),\ \arg(50+61i)\bigr).
\tag{18a}
\]

Both endpoints, normalized to radius sqrt(C) and multiplied by
lambda=10+24i, lie strictly inside the original inner L arc.  The
certificate checks, for each endpoint e,

\[
\ell_0^2N(e)>
C\bigl(\operatorname{Re}(\lambda e)\bigr)^2
>\ell_1^2N(e),
\]

with Re(lambda e)<0<Im(lambda e).  The endpoint numerator vectors are
(-3016,6890) and (-964,1810).  Every point of I' therefore also lies
strictly inside the literal real t window already certified in (17).

For each q dividing D7, define the **centered** D7 vector

\[
\alpha_q=(\gamma_{D_7}/\gamma_q)\bar\gamma_q,
\qquad N(\alpha_q)=D_7.
\]

The set of its 128 directions modulo pi is denoted by A.  Replacing q
by D7/q takes alpha_q to plus or minus its conjugate, so A is closed
under negating angles.  This centering is explicit: the uncentered
quotients bar(gamma_q)/gamma_q differ by the fixed gamma_D7 angle.

The following finite certificate holds for **every real shift b**:

\[
\boxed{\#\bigl((A+b)\cap(I'\cup(-I'))\bigr)\ge3,}
\tag{18b}
\]

where angles are considered modulo pi and both arcs are open.  The
reflected arc -I' has direction endpoints (-50,61) and (-200,209).
There are exactly 512 distinct event directions e*bar(alpha_q), one
for each of the four arc endpoints e and each q.  The replay sorts
their primitive integer vectors by determinants.  It counts points
at every event itself using **strict** inequalities, and in every
open interval between consecutive events.  For the latter, a positive
vector sum of the two endpoint directions gives a strict interior
test angle; the cyclic last-to-first interval uses the negative first
vector.  Membership is constant in each such interval because every
possible endpoint crossing is already an event.  The minimum is 3
at event angles and 3 on the open intervals.  All 512 event vectors,
all interior test directions and all counts are saved in
`exact_complement_pair_cover.receipt.json`.  No floating angle enters
this certificate.

To apply (18b), for any r dividing R write

\[
\zeta_r=(\gamma_R/\gamma_r)\bar\gamma_r,
\qquad N(\zeta_r)=R,
\qquad \beta_{qr}=\alpha_q\zeta_r
\]

up to an irrelevant canonical sign.  The complementary residual class
s=R/r satisfies zeta_s=plus or minus conjugate(zeta_r).  Thus the two
class directions are A+b and A-b, and A=-A shows that their counts in
I' add to the count in (18b).  This is equivalently the exact identity
beta_(C/h)=plus or minus conjugate(beta_h), with q replaced by D7/q.
It applies without a unitary assumption: the overlapping prime
exponents are retained in gamma_r and gamma_s.

The positive-T rule selects a unique representative of each direction
modulo pi.  Since lambda I' lies in L<0<T, each counted direction gives
an actual canonical integer circle point in the original inner arc.
Different q give different directions; different r classes give
different E_-=r and therefore different points.  The use of a
complementary **pair** for counting does not identify its two classes.

The separately replayed non-perfect-power certificate implies that R
is not a square, so no divisor equals its complement.  There are
tau_div(R)/2 pairs.  Every pair contributes at least 3 inner-arc points.
The actual pair {1,R} contributes 4, as rechecked by the same replay.
Consequently

\[
\boxed{\#\{\text{original-inner canonical integer circle points}\}
\ \ge\ \frac32\tau_{\rm div}(R)+1\ \ge\ 7.}
\tag{18c}
\]

The last inequality also uses the actual compositeness certificate,
which together with non-perfect-power gives tau_div(R)>=4.  This
improves the preceding tau_div(R)+2 bound but leaves the same scope:
neither a proper divisor nor a complete four-root mother-axis point
has been numerically obtained.

The replay also supplies one exact arbitrary angular shift for which
the two conjugate classes have exactly 3 points even in the full old
inner arc.  That shift is not asserted to arise from an actual divisor
of R.  It shows only that narrowing the inner arc cannot improve this
all-real-shifts geometric argument to a uniform 4 points per pair;
it is not an upper bound on the actual mother-circle point count.

## 5. Original controls and the four-root gate

The actual identity seed is an original full integer axis but is below
L0.  The cover replay recovers two strictly inner-arc points for r=1 and
two for r=R.  These are the four known Q6c circle controls, not new axes.

| R allocation | q | Remaining A and S radicands | Consequence |
|---|---:|---|---|
| 1 | 145818665165 | both 6 modulo 11 | both nonsquare |
| 1 | 54794594339912810905 | 11 and 19 modulo 23 | both nonsquare |
| R | 247454274785005 | both 6 modulo 11 | both nonsquare |
| R | 9960842454083405 | 10 and 2 modulo 11 | both nonsquare |

The SHA256 values of their full L,T integers are recorded in the replay
receipt.  These controls verify the actual window and orientation
arithmetic while rejecting an attempted promotion of a circle point to
an original axis.

For a prospective point from (9) or (11), the complete original lifting
gate is still

\[
M^2=L^2+52A,\qquad V^2=T^2+52S,
\quad M,V\in\mathbf Z_{>0},
\]

\[
26\mid M-L,\quad2\mid M+L,\quad
26\mid V-T,\quad2\mid V+T.
\]

Then and only then the recovered roots

\[
a=(M-L)/26,\quad b=(M+L)/2,
\quad d=(V-T)/26,\quad t=(V+T)/2
\]

are positive integers with ab=A, dt=S, and the original complete U.
The two original A-side squares are L^2=sigma-T^2 and M^2; V^2 is
auxiliary and must not replace either of them.

One must still impose the actual F=f[34]=Phi_15504(3),
G=f[36]=Phi_139536(3)/5302369, H=FG, J in {F,G}, the exact ternary
decomposition d=3^(22610-tau)Je and t=3^tau(H/J)k with ek=N, the signed
CRT conditions, and every original head/valuation/inert condition of U.
The present angular theorem asserts none of those missing square or
stock decisions.

## 6. Same-quantifier saturation boundary

Let r vary over **all** divisors of R, including nonunitary ones, and
allow the two independent phases for r and R/r, with D7-supported
coefficients.  Every h dividing C occurs: write h=q r with q dividing
D7 and r=gcd(h,R), then apply exactly the single r flip and the q flip.

Consequently, after the four-root and stock gate of section 5, this
union of two-block source families is exactly the original unresolved
integer-axis search.  A proof excluding every such independently
flippable split would settle that same mother slice.  A proof that only
uses the geometric and direction gates cannot do so, by section 4.

This is an exact obstruction and an exact continuation interface.  It
is not an assertion that a mixed split passes the complete mother gate.

## 7. Sharp critical boundary for a unitary two-block phase

This section assumes a genuine unitary decomposition R=r s with
r,s>1 and gcd(r,s)=1.  It must not be applied to the nonunitary example
in section 2.

Suppose a rational circle point has, at every p^e exactly dividing r,
the original Gaussian valuations (j_r e,(1-j_r)e), and at every p^e
exactly dividing s the valuations (j_s e,(1-j_s)e), where j_r,j_s are
integers.  A synchronized phase adds the same integer t to both states.
Conjugation replaces the pair by (1-j_r,1-j_s).  Multiplication by an
R-unit norm-one phase does not change either state.  Thus

\[
d=|j_r-j_s|
\]

is preserved by every combination of these operations.

If d>=1, the minimum possible R-supported denominator after arbitrary
synchronized shifts and conjugation is exactly

\[
\boxed{\min(r,s)^{d-1}.}
\tag{18}
\]

To prove this, arrange j_r-j_s=d and shift the second state to 0.
For the remaining shift t with 1-d<=t<=0, the denominator is
r^(d+t-1)s^(-t).  These are all the monomials r^a s^(d-1-a) with
0<=a<=d-1; their minimum is the displayed expression.  The first step
above that interval multiplies the endpoint denominator by r, and
each subsequent step multiplies it by R.  The first step below the
interval multiplies the endpoint denominator by s, and each subsequent
step multiplies it by R.  None can improve the minimum.  Conjugation
only reverses the two states and gives the same minimum.

For d>=2, the resulting obstruction is strict and remains valid after
all synchronized repairs.  At d=1 it becomes 1, and the unique possible
R-integral state pair is (1,0), or (0,1) with the opposite orientation.
These are precisely the residual divisor allocations

\[
h_R=s\quad\text{or}\quad h_R=r.
\tag{19}
\]

There is no unmentioned R-external obstruction at the group level: an
arbitrary R-unit norm-one coefficient can be canceled by its inverse,
also an allowed R-unit coefficient.  The resulting integer seed for
(19) is beta_s or beta_r, with a D7-supported coefficient allowed.
Section 4 then gives, for each of these two allocations, at least one
genuine D7 choice strictly inside both original physical windows,
with the canonical parity and original 13 direction, and with its
proper ordinary E-pair unchanged.

Therefore the d>=2 denominator exclusion is sharp at d=1 even after
the original physical gates are included.  The boundary does not
produce a full mother axis: the M,V square roots and J=F/G stock tests
remain exactly the unresolved tests of section 5.  In particular one
cannot close d=1 merely by continuing the synchronized denominator
argument or by claiming that all mixed flips miss the physical arc.

## 8. A four-root transfer barrier from the complementary positive-root norm

This additional lemma is a restriction on a specified transfer mechanism,
not on all possible independent new points.

The original positive roots form

\[
W_*=M_*+iV_*,\qquad
\Omega=N(W_*)=\sigma+52B=26(U+B).
\]

Since R divides sigma, R is odd, 13 does not divide R, and B is a power
of 3 coprime to R,

\[
\boxed{\gcd(R,\Omega)=1.}
\tag{20}
\]

At every Gaussian place above p dividing R, W_* is therefore a unit.
For any eta in U_R and the two-block phases above, put

\[
W'=\eta\rho_r^m\rho_s^nW_*.
\]

Writing r^m s^n=X/Y in lowest terms, the R-supported denominator of each
of Re(W') and Im(W') is exactly

\[
\boxed{X Y.}
\tag{21}
\]

Indeed the two Gaussian valuations are now (w,-w), rather than
(e+w,-w); their minimum is -|w|, and no coordinate cancellation is
possible when w is nonzero.  Thus if the blocks are independent,
M',V' can both be integers only when m=n=0.  In particular, a mixed
flip that is integral on the negative-root circle does not transfer the
positive-root circle by that same residual phase.

There is no way to hide such a pole by taking sums and differences of
the two circle vectors while retaining all four original roots.  The
linear formulas a=(M-L)/26, b=(M+L)/2, d=(V-T)/26, t=(V+T)/2 are
invertible over the ring of rationals integral at the primes dividing R.
If a,b,d,t were all integral there, then L,T,M,V would all be integral
there as well.

More generally, for any actual integer positive-root target W of the
same norm, its phase W/W_* has reduced denominator dividing Omega,
because W/W_*=W*bar(W_*)/Omega.  Such a phase is necessarily an R-unit.
Consequently a successful general construction must obtain the positive
roots by their own R-unit phase and must still solve the original
differences M^2-L^2=52A and V^2-T^2=52S.  The lemma does not forbid this
independent construction.

## Replay

```
python exact_arc_cover.py --inputs fixed_inputs --receipt exact_arc_cover.receipt.json
```

The runtime for the independent frozen-data run was about ten seconds.
This runtime is not described as the total mathematical research time.
The receipt has 128 exact small direction vectors, the maximal rational
gap, four literal endpoint inequalities, input hashes, and all four
original circle controls.  No floating-point call occurs in the proof
or verifier.
