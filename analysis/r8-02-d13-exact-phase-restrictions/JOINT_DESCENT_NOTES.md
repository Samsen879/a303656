# R8-02: simultaneous integer descent and supported lattices

This note records the mathematics developed jointly with `/root` during this
turn. The generators are exploratory; every asserted exclusion needs an exact
integer certificate and an independently reconstructed source/box check.

## 1. Original objects and quantifiers

The pinned `axes.json`, `bridge_case.json`, and `compact_stock.txt` define the
first receiver, tag 1694572635. Set

\[
m=22610,\quad g=3^m,\quad B=3^{92378},\quad
A=(B-g)/2,\quad S=(B+g)/2,
\]
\[
\alpha=52A,\quad\beta=26(U-B),\quad\gamma=\beta+52S,
\qquad a_0=\alpha/g.
\]

The two original squares are **both** required:

\[
L^2=\beta-(t-13d)^2,\qquad M^2=L^2+\alpha,
\qquad L_0\le L\le L_1<0<M,
\]

with `dt=S`. The original stock is

\[
d=3^{m-\tau}Je,\quad t=3^\tau(FG/J)k,\quad ek=N,
\quad J\in\{F=f_{34},G=f_{36}\}.
\]

Writing a selected small side as `E*u` always retains `E*u | N`; none of
the proofs changes this to a formal label on a rational elliptic point.
The proofs exclude a larger integer box containing these original axes,
which is a valid necessary-condition argument, not a replacement of the
mother quantifier by a local existence statement.

The two physical endpoints are reconstructed exactly as `t0,t1`; the
source verifier proves the necessary phase bounds

\[
0\le\tau\le4732\quad(J=F),\qquad
17881\le\tau\le22610\quad(J=G).
\]

## 2. A joint integer coordinate from the two original quotients

In every band treated here, `r=min(tau,m-tau)>0`. Thus the two original
squares are units congruent to 1 modulo 3. Choose their signed integer
roots `ell,mu` so both are 1 modulo 3. Since

\[
(\mu-\ell)(\mu+\ell)=\alpha=g a_0,
\qquad\mu+\ell\equiv2\pmod3,
\]

the integer

\[
q=(\mu-\ell)/g
\]

exists, satisfies `q | a0`, and is 2 modulo 3 because the actual
`a0` is 1 modulo 3. This uses both original squares. It is unrelated to
membership in any known Mordell--Weil subgroup.

For

\[
H=|L_0|,\qquad
Q=\left\lfloor\frac{H+\lfloor\sqrt{H^2+\alpha}\rfloor}{g}\right\rfloor,
\]

every original candidate satisfies `|q| <= Q`. Here `Q` has 37375 bits.
No decimal or floating rounding enters this bound.

This auxiliary sign normalization does not change the original physical
`L<0`, the Gaussian direction, or the stock axis. It uses auxiliary
symbols `ell=+-L`, `mu=+-M`; every original candidate supplies one such
pair. To relate it directly to the inherited genus-two model, put
`W=mu+ell=a0/q`. Then

\[
X=2\ell W=W^2-\alpha,\qquad X+\alpha=(a_0/q)^2,
\qquad Y=4W^3TV.
\]

These are the same integral genus-two map on a signed four-root point,
and both original elliptic projections retain the same `x=L^2`.
The normalized auxiliary genus-two point need not lie in the original
physical `X,Y` sign chart; the physical endpoints are retained on the
unchanged original `L,t` and supply the absolute height bounds above.
No normalized auxiliary point is declared to be an original witness.

The exact identity is

\[
\boxed{g^2q^4-\bigl(104U-4t^2-4(13d)^2\bigr)q^2+a_0^2=0.}
\]

For example, derive it by substituting `mu-ell=gq` and
`mu+ell=a0/q` into the sum of the two square equations. The identity
`A+S=B` gives the coefficient `104U`; replacing it by a nearby receiver
or dropping either original square invalidates this step.

## 3. One supported congruence for a whole genuine phase band

Fix `r0 <= r <= rmax`, with `r=tau` in the F branch and `r=m-tau`
in the G branch. Define

| Branch | Integer `w` | `c` | Physical box |
|---|---|---|---|
| F | `3^(tau-r0) k` | `3^r0 G` | `ceil(t0/c) <= w <= floor(t1/c)` |
| G | `3^(m-tau-r0) e` | `13*3^r0 G` | `ceil(S/(3^r0 G t1)) <= w <= floor(S/(3^r0 G t0))` |

Then `t=cw` in the F branch and `13d=cw` in the G branch.
The complementary square has 3-adic valuation at least
`2*(m-rmax)`. If

\[
K\le\min\{2m,2(m-r_{\max})\},\quad\mathfrak m=3^K,
\]

the exact identity implies

\[
(104U-4c^2 w^2)q^2\equiv a_0^2\pmod{\mathfrak m}.
\]

Choose a polynomial `P(z)` such that, coefficient by coefficient,

\[
P(z)^2(104U-4c^2z)\equiv a_0^2\pmod{\mathfrak m},
\qquad P(z)\equiv2\pmod3.
\]

The multiplier and `q+P(w^2)` are 3-adic units, so

\[
\boxed{q\equiv P(w^2)\pmod{\mathfrak m}.}
\]

This deduction does **not** require `w` to be a 3-adic unit. That is why
one certificate can cover the whole band, instead of one separate
certificate per phase.

One generator uses `h^2=26U`, `h=1 mod3`,
`q0=a0/(2h)`, `a=c^2/(26U)`, and the finite truncation

\[
P(z)=q_0\sum_{j=0}^{D}\frac{\binom{2j}{j}}{4^j}a^jz^j
\pmod{\mathfrak m}.
\]

The usual sufficient truncation condition is `2*r0*(D+1) >= K`.
The replay never has to trust this derivation: it checks the displayed
polynomial identity directly. The original two endpoint boxes remain
in every resulting coefficient bound.

## 4. Exact short-relation certificate

Let `z=w^2`, `f=q-P(z)`, and let `s` be a positive integer. A polynomial
`R(q,z)` belongs to `(mathfrak_m,f)^s` precisely when, after replacing
`q=P(z)+f`, the coefficient polynomial of `f^h` is divisible coefficient
by coefficient by `mathfrak_m^(s-h)` for each `0 <= h < s`.

Consequently every original candidate gives

\[
\mathfrak m^s\mid R(q,w^2).
\]

For `R=sum r_ij q^i z^j`, let `W` be the true upper endpoint of the
integer `w` box. If

\[
\boxed{\sum_{i,j}|r_{ij}|Q^iW^{2j}<\mathfrak m^s,}
\]

then the original candidate satisfies the **exact integer equation**
`R(q,w^2)=0`. This is the step that turns local 3-adic compatibility
into an archimedean/integer obstruction.

Several such equations can be contradicted by either of the following
fully exact final gates:

1. a modular linear combination of their coefficient rows equals the
   constant polynomial 1;
2. their simultaneous zero set on all required `(q,z)` residue classes
   modulo a small auxiliary modulus is empty.

The second method is applied **after** the equations have been proved
to vanish over the integers. It is not an assertion that local roots of
the original two square equations are global points. When using the
original unit/square classes, verify `q|a0`, the prime support of `w`
inside `3N`, and `z=w^2` from the original data.

For all eight accepted stages through F3682/G3680, the root agent found
an even shorter final contradiction: a single short row has
`R(0,1)=R(1,1)=1 mod 2`. The original stock makes `w` odd, so
`z=w^2=1 mod 2`; consequently no integer `q` can satisfy the exact
equation. This is not a parity test of the original two square equations:
those equations have already produced the high-precision relation,
and the archimedean strict bound has made that relation an integer zero.

A stronger optional original congruence is `4 | q` and `z=1 mod 8`.
Indeed `S=1 mod 4` and `d,t` are odd, whence `t= d mod 4` and
`T=t-13d=0 mod 4`. The actual `beta=4 mod 16` and `alpha=0 mod 16`
force both signed square roots to be 2 modulo 4. Their difference,
divided by odd `g`, is therefore a multiple of 4. Thus a short row that
is nonzero at both `(q,z)=(0,1),(4,1) mod 8` also excludes every original
candidate. The source replay must check these constant residues before
using this stronger gate. No accepted stage above requires it.

The LLL reducer may use floating GSO. It is only an untrusted generator.
The proof consists of source reconstruction, coefficient divisibility,
the strict integer norm inequality, and the explicit final contradiction.
An early low-precision F3682 reduction was correctly rejected; increasing
generator precision repaired it. The failed reduction is not a
mathematical obstruction to the family.

## 5. Supported intersection: why the highest coefficients matter

Suppose `P` has degree `D`, and put `a=P_D`, `v=v3(a)<K`. On the support

\[
\mathcal S=\{q^i z^j:0\le i\le s,\ j+(D-1)i\le(D-1)s+t\},
\]

make the integer polynomial change `Qvar=q-P_<D(z)`. It preserves this
support and is unimodular on its coefficient lattice. The ideal becomes
`(mathfrak_m,Qvar-a z^D)^s`.

Coefficients split into independent blocks indexed by `n=j+D i`.
Each block has the consecutive indices

\[
b=\max(0,n-((D-1)s+t)),\qquad
c=\min(s,\lfloor n/D\rfloor),\qquad d=c-b+1.
\]

Its Taylor conditions are

\[
\sum_{i=b}^{c}\binom{i}{h}a^{i-h}x_i
\equiv0\pmod{3^{(s-h)K}},\qquad0\le h<s,
\]

where terms `h>i` vanish. The first `d` conditions suffice. To see this,
multiply condition `h` by `a^h`. The matrix with rows `h=0,...,d-1`
and columns `i=b,...,c`, entries `binom(i,h)`, has determinant 1.
Every later row is therefore an integer combination of these rows.
Since `K>v`, the earlier divisibility requirements are stronger in
3-adic valuation than the later ones.
If `d=s+1`, the condition with `h=s` has modulus 1 and is automatic;
including it only makes the square coefficient matrix convenient.

The inverse coefficient matrix has entries of the form
`integer * a^(h-i)`. Multiplication by `3^((s-h)K)` makes every such
entry 3-integral, since `i<=s` and

\[
(s-h)K+(h-i)v\ge(s-h)(K-v)\ge0.
\]

Thus the exact index of this block, not just a heuristic volume, is

\[
\boxed{3^{\{d s-d(d-1)/2\}K-d b v}.}
\]

The full intersection index is the product of these block indices.
The original q-height weights must be applied **after transforming back
from Qvar to q**. Giving Qvar the small q-height would be invalid.

### Degree four, power two, support slope three

There are twelve monomials `z^0,...,z^6`, `q z^0,...,q z^3`, `q^2`.
For actual `K=10r`, the leading coefficient has `v3(P4)=8r`. Set
`v0=3^(K-8r)`; the complete intersection is parametrized by

\[
A_2=v_0^2 h,\quad
A_{1,j}=-2A_2P_j+\mathfrak m B_j\ (0\le j\le3),\quad B_3=v_0 b_3,
\]
\[
A_{0,j}=-[A_1P+A_2P^2]_j+\mathfrak m^2C_j\quad(0\le j\le6).
\]

The omitted coefficients `z^7,z^8,qz^4` satisfy the ideal conditions
automatically. Its determinant before box scaling is

\[
\mathfrak m^{18}v_0^3=3^{21K-24r}.
\]

This is completeness of the intersection on this stated support. It
does not assert that every useful short polynomial has this support.

### Degree four, power three, support slope three

There are 22 monomials. The exceptional high blocks are `n=10,11,12`.
For `n=10`, indices `i=1,2`, a basis is

\[
x_2=3^{2K-v}y,\qquad x_1=-a x_2+3^{3K-v}z.
\]

For `n=11`, only `i=2`, use `x2=3^(3K-2v)y`. For `n=12`, only `i=3`,
use `x3=3^(3(K-v))y`. The lower blocks have the triangular Taylor bases.
The resulting determinant before box scaling is

\[
\boxed{3^{55K-7v}=3^{55K-56r}.}
\]

The generator checks that determinant exactly. The determinant estimate
is a planning condition for finding short relations; it is never used
as a sufficient condition for an exclusion.

### Closed support sums, only when `D >= s` and `t=0`

Summing the independent blocks gives the following useful exact planning
formulas. Write the unweighted index as `3^(A K - B v)` and write
`Si=sum i`, `Sj=sum j` over the supported monomials. Then

\[
N=(s+1)\left(1+\frac{(D-1)s}{2}\right),\qquad
A=\frac{s\{D(s+1)(2s+1)+7-s^2\}}6,\qquad
B=\frac{s(s^2+5)}6,
\]
\[
S_i=\frac{s(s+1)\{(D-1)(s-1)+3\}}6,
\qquad
S_j=\frac{(D-1)^2s(s+1)(2s+1)}{12}
       +\frac{(D-1)s(s+1)}4.
\]

For example `(D,s)=(4,3)` gives `(N,A,B,Si,Sj)=(22,55,7,18,72)`;
`(5,3)` gives `(28,69,7,22,124)`; `(4,4)` gives
`(35,114,14,40,150)`. These agree with the explicit block enumeration in
`support_budget.py`. The restriction `D>=s` matters: these closed forms
must not be used to take a fixed-D, `s -> infinity` limit. The general
block sum remains valid outside that restriction.

If every row of a full lattice basis were strictly short, Hadamard
would force

\[
S_i\log_2 Q+2S_j\log_2 W <
\{sN K-AK+Bv\}\log_2 3.
\]

This is a **necessary** gate for a full short basis, not sufficient and
not a barrier to one-short-row certificates. For the inverse-square-root
series, the degree-five coefficient has valuation `10r+2`, since
`binom(10,5)/4^5 = 63/256`; omitting the extra 2 changes the block index.
The degree-four truncation can sometimes use `K=10r+2` rather than
`10r`, but only after checking the polynomial identity and the untouched
reverse-square precision bound. Every budget output is labelled
`PLANNING_NOT_A_CERTIFICATE`.

## 6. Exact transfer of a certificate between the two stock branches

At the same depth `r`, the two congruence coefficients satisfy
`c_G=13 c_F`. Therefore make the formal substitution

\[
z_G=z_F/169.
\]

If `P_G` is the accepted polynomial modulo `M=3^K`, define the integral
residue polynomial `P_F` coefficientwise by
`(P_F)_j=(P_G)_j*169^(-j) mod M`. Since 13 is a unit modulo M,

\[
P_F(z)^2(104U-4c_F^2z)\equiv a_0^2\pmod M.
\]

For a short relation `R_G(q,z)=sum r_ij q^i z^j`, let `J` be its maximum
supported z degree and put

\[
R_F(q,z)=169^J R_G(q,z/169)
        =\sum r_{ij}169^{J-j}q^iz^j\in\mathbf Z[q,z].
\]

The ideal-power membership transports over `Z[1/13]`. After clearing
the displayed denominator, the resulting coefficientwise divisibility
conditions by powers of 3 hold over Z as well, because 13 is coprime to
3. The replay checks these divisibilities directly, so the proof does
not need to trust this transport explanation or the producer.

The height bound **must be recomputed using the F branch's two actual
endpoints**; the G height bound cannot be reused. The finite parity
contradiction is unchanged because all powers of 169 are odd.

There is also an exact useful upper bound for the loss. If `W_F,W_G`
are the two true integer upper endpoints, each monomial's norm multiplier
is `169^(J-j)*(W_F/W_G)^(2j)`. Hence

\[
\|R_F\|_F\le\|R_G\|_G
\max\{169^J,(W_F/W_G)^{2J}\}.
\]

In the present box `W_F>=13W_G`, so the second term is the maximum.
For `r=3578,J=9`, the integer ceiling of that multiplier has only 95
bits, and the exact sufficient inequality
`norm_G*W_F^18 < M^3*W_G^18` holds. For the proposed degree-five,
power-three support (`J=12`, `r=3535`), the corresponding ceiling has
127 bits. That is only a planning/pre-screening loss bound; a new row
and its exact target norm are still required.

At 08:53 UTC the G22 generator produced a final pure-parity row at
`r=3578, rmax=3679, K=35780, s=3`. Its strict box norm has 169772 bits,
while `M^3` has 170130 bits. The transformed F row, with `J=9`, has
169860 bits in the true F box and passes the same strict bound. Both
source-bound exact checks passed; the root and a separate agent then
perform their own independent cold acceptance. The stopped F22 numerical
run itself yielded no accepted row and is not the evidence for the F
result. Any further downward rescaling is a separate exact certificate.

The root subsequently produced separate exact rescalings to F depth
`3573..3679` and G depth `3571..3679`. This child cold-checked both at
09:03 UTC, reconstructing the source, both endpoints, the P identity,
all three ideal-power Taylor divisibilities, strict norms and parity.
The receipt is `late_pullback_independent_receipt.json`. Together with
the already accepted upper bands, these give the necessary original
bounds `r<=3572` in F and `r<=3570` in G. The F certificate has norm
169860 bits against a 169893-bit bound; G has norm 169772 bits against
a 169798-bit bound. These comparisons were made as exact integer strict
inequalities, not inferred merely from bit lengths.

This transfers an auxiliary polynomial certificate. It does **not**
identify the original F and G stock problems: `w_F/13` need not be an
integer, and no original curve point, stock allocation, endpoint, or
Gaussian inverse gate is transported as a witness. Each branch retains
its original ordinary-integer quantifiers and its own source box.

For a concrete next experiment, a common prospective band is
`r=3535..3572`, degree five, power three, support slope four, `K=38076`.
It has 28 monomials, leading coefficient valuation `v=35352`, and
unweighted index `3^(69K-7v)`. Generate G first, seek one exact short
parity row, then try the `169^12` transfer to F and cold-check its real
box. The common K respects the F reverse-square bound exactly and is
also valid on G; the top two G depths are already excluded, so overlap
does not create a gap. The approximate full-basis Hadamard budget is
only a generation guide. This 28-dimensional experiment has **not**
been run or certified in the present turn.

## 7. Source and independence boundary

`generate_lattice.py` reconstructs the receiver and endpoints from the
three pinned original input byte strings. `check_power.py` now also
reconstructs all original parameters and weights, then checks the
integer ideal conditions and the final contradiction. It shares this
input loader with the generator and must not be called fully independent.

The root and `genus2_local_height` agents have separate cold replays and
independent mathematical checks. Those independently source-bound
replays are the appropriate final entry points. Neither a second run of
the same reducer nor an unverified producer `status` is evidence.

Each individual certificate covers its explicitly stated `[r0,rmax]`.
Combining a lower phase certificate with an earlier upper band requires
checking that the closed intervals meet without gaps. The source/box
checker must not silently assume a previously unverified upper closure.

All assertions concern exclusion families of the original fixed receiver.
They do not classify all genus-two rational points, do not certify a
rank or saturation, and do not prove that every original stock axis is
absent. The lower phase region remains unresolved.
