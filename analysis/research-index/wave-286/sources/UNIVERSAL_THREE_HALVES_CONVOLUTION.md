# A universal three-halves finite-amplitude convolution bound

This theorem is independent of the frozen order-filter domain. It applies
to actual finite prefixes on any finite additive group, with a stated
separate payment for nonunit preperiods. It does not assert factor one.

## 1. Exact quantifiers and theorem

Let `G` be any finite additive abelian group. Let `A,B` be nonempty
subsets, `a=|A|`, `b=|B|`, and let `P,Q` be their uniform probability
laws. Let `mu,nu` be **arbitrary** probability laws supported on `A,B`.
For ordinary counting norms put

\[
 D_A=\|\mu-P\|_2^2,\qquad D_B=\|\nu-Q\|_2^2.
\]

Then

\[
 \boxed{\|\mu*\nu-P*Q\|_2^2
          \le\frac32(D_A+D_B).}                         \tag{1}
\]

No orbit-size comparison, completed period, independent prime coordinate,
or lower bound on the modulus is required.

## 2. Proof by two complementary bounds

Interchange the axes if necessary so `a<=b`, and write `S=D_A+D_B`.
For independent uniform `X in A`, `Y in B`, let `Z=X+Y`,
`r=P*Q`, `U=a(mu(X)-P(X))`, `V=b(nu(Y)-Q(Y))`.
Every fiber of addition has at most `a` pairs, so `r(z)<=1/b`.
The full, nonlinear output error is exactly

\[
 \mu*\nu(z)-P*Q(z)
 =r(z)\,\mathbb E[U+V+UV\mid Z=z].
\]

Conditional Jensen, independence, and `EU=EV=0` imply

\[
 \begin{aligned}
 D_{\rm out}
 &\le\frac1b\mathbb E[(U+V+UV)^2]\\
 &=\frac abD_A+D_B+aD_AD_B\\
 &\le S+\frac a4S^2.                                  \tag{2}
 \end{aligned}
\]

This is a finite-amplitude identity and bound, not a linearization.
All mixed terms besides `E[U^2V^2]` vanish by the zero means.

For the second bound, positivity allows us to drop the nonpositive
cross term in the squared distance. Young contraction gives

\[
 \begin{aligned}
 D_{\rm out}
 &\le\|\mu*\nu\|_2^2+\|P*Q\|_2^2\\
 &\le\min(D_A+1/a,D_B+1/b)+1/b\\
 &\le\frac S2+\frac1{2a}+\frac3{2b}
 \le\frac S2+\frac2a.                                \tag{3}
 \end{aligned}
\]

If `S<=2/a`, (2) gives `D_out<=3S/2`. If `S>=2/a`, (3)
gives the same conclusion. This proves (1), including `S=0`.

The pair of bounds (2),(3) is sometimes stronger than the single
constant in (1), so their minimum can be retained in future refinements.

## 3. Literal powers with one nonunit preperiod

Let the first native axis have an eventual cycle `A` of distinct states
and a preperiod of `e>=0` distinct states outside `A`; powers of 3
modulo an arbitrary integer have this property. Let `L>=1` be its
**literal** prefix length, starting at exponent zero. Write its law
as `mu` and its eventual uniform law as `P`.

If `L>e`, set `epsilon=e/L`, let `nu_0` be the actual remaining cycle
prefix law of length `L-e`, and let `tau` be the uniform law on the
`e` transient states (omit this term when `e=0`). Then

\[
 \mu=(1-\epsilon)\nu_0+\epsilon\tau.
\]

The transient support is disjoint from `A`. Since `nu_0-P` has sum
zero on `A`, its scalar product with `tau-P` is zero. Therefore

\[
 \|\mu-P\|_2^2
 =(1-\epsilon)^2\|\nu_0-P\|_2^2
   +\epsilon^2\bigl(\|\tau\|_2^2+1/|A|\bigr)
 \ge(1-\epsilon)^2\|\nu_0-P\|_2^2.                    \tag{4}
\]

Let the second law `nu` be supported on its uniform eventual cycle
`Q` (in particular this holds for the base-5 axis on every signed
inert conductor). Decompose the actual output as

\[
 \mu*\nu-P*Q
 =(1-\epsilon)(\nu_0*\nu-P*Q)
       +\epsilon(\tau*\nu-P*Q).
\]

A difference of two probability laws has norm at most `sqrt(2)`.
Apply (1) to the first term and (4) to obtain

\[
 \boxed{\|\mu*\nu-P*Q\|_2
 \le\sqrt{\tfrac32(\|\mu-P\|_2^2+\|\nu-Q\|_2^2)}
       +\sqrt2\,e/L.}                                 \tag{5}
\]

If `L<=e`, the rightmost term is at least `sqrt(2)`, so (5) remains
valid without inventing a completed or longer prefix. Thus (5) holds
for every positive literal length.

## 4. Both preperiods and the complete Gaussian direct sum

For two native axes with preperiods `e_3(d),e_5(d)` at the **whole**
conductor `d`, the same argument gives

\[
 \|\mu_d-P_d\|_2
 \le\sqrt{\tfrac32(D_{3,d}+D_{5,d})}
       +\sqrt2\left(\frac{e_3(d)}{L_3}
                    +\frac{e_5(d)}{L_5}\right).        \tag{6}
\]

When both `L_j>e_j`, expand the two mixtures. The mass of the
cycle-by-cycle term is `(1-e_3/L_3)(1-e_5/L_5)`; all remaining terms
form a probability mixture with total mass at most
`e_3/L_3+e_5/L_5`. Equation (4) on each axis proves (6). If either
`L_j<=e_j`, the right side already exceeds `sqrt(2)`.

Let `c_d>=0` be any finite family of weights, and put

\[
 E_j=\sum_d c_dD_{j,d},\qquad M_{2,j}=\sum_d c_de_j(d)^2.
\]

Taking a single direct-sum triangle inequality in (6) yields

\[
 \boxed{\sum_d c_d\|\mu_d-P_d\|_2^2
 \le\left[\sqrt{\tfrac32(E_3+E_5)}
       +\frac{\sqrt{2M_{2,3}}}{L_3}
       +\frac{\sqrt{2M_{2,5}}}{L_5}\right]^2.}          \tag{7}
\]

For the project Gaussian bridge, exact primitive Parseval followed by
full additive Parseval gives precisely `c_d=w(d)/d`, with
`w(d)=1,0,4` according as `d` is odd, `v2(d)=1`, or `v2(d)>=2`.
Thus the right side of (7) is a valid upper bound on the actual
Gaussian Haar squared error. Every `d|Q` stays in the sum, and the
same exponent is used at every prime coordinate of each `d`.

For the signed inert modulus, `e_5(d)=0` and `e_3(d)=v3(d)<=3`.
Using the actual weighted second preperiod moment gives a particularly
small additional term. This theorem changes only the finite-to-periodic
bridge; the physical endpoints, diagonal, and positive-shift AP error
must still be paid in the complete integer-window theorem.

## 5. Verification status

The theorem (1) and its two complementary inequalities were independently
audited algebraically by the tail referee in this research turn. No
floating-point maximization is used in the proof. The exact controls in
`verify_three_halves.py` enumerate probability laws on small supports,
then verify literal native powers including nonunit preperiods.

The sharp factor-one problem remains unresolved for general native mixed
conductors. The three-halves bound does not claim optimality.

## 6. A complete-orbit flatness refinement

The same two estimates yield an explicit correlation criterion when the
**whole-modulus** eventual convolution is known more precisely. Set
`r=P*Q` and define

\[
 \tau=\max_z r(z),\qquad
 m=\min_{z\in A+B}r(z),\qquad
 \sigma=\|r\|_2^2,\qquad \zeta=2m-\sigma.
\]

Every possible finite-prefix output stays in `A+B`. Consequently
`<mu*nu,r>>=m`, and the two bounds become

\[
 \begin{split}
 D_{\rm out}&\le\tau(aD_A+bD_B+abD_AD_B),\\
 D_{\rm out}&\le\min(D_A+1/a,D_B+1/b)-\zeta.
 \end{split}                                           \tag{8}
\]

Since `sigma>=m` and `m<=tau<=1/max(a,b)`, the number
`T=1/a-zeta` is nonnegative. If `D_B>=T`, the second line gives
`D_out<=D_A+D_B`. If `D_B<T`, the first line gives

\[
 D_{\rm out}
 \le\tau(a+b-ab\zeta)D_A+\tau bD_B.
\]

It follows that

\[
 \boxed{D_{\rm out}\le C_{\rm flat}(D_A+D_B),\qquad
 C_{\rm flat}=\max\{1,\tau[a+b-ab(2m-\sigma)]\}.}       \tag{9}
\]

This can be combined by taking a minimum with (1), the order-ratio
refinement, and other valid bounds. It is not a primewise product rule:
`tau,m,sigma` concern the actual shared-exponent eventual law at the
entire conductor.

If `r` is uniform on `A+B`, of size `c`, then `tau=m=sigma=1/c`.
As `a,b<=c`,

\[
 \tau(a+b-ab\zeta)=\frac{a+b-ab/c}{c}
 =1-\frac{(c-a)(c-b)}{c^2}\le1.
\]

Thus **factor one is proved whenever the eventual convolution is
uniform on its sumset**, even if neither individual support is an
additive coset.

For a second explicit example, suppose both actual cyclic supports are
all units modulo `p^e`, with `p` odd. Put `t=p-1`, `n=p^(e-1)`.
Then `a=b=nt` and literal counting gives

\[
 \tau=\frac1{nt},\quad m=\frac{t-1}{nt^2},\quad
 \sigma=\frac{t^2-t+1}{nt^3}.
\]

Hence (9) yields, for all finite prefix lengths,

\[
 \boxed{D_{\rm out}
 \le\left(1+\frac1{p-1}+\frac1{(p-1)^2}\right)(D_A+D_B).} \tag{10}
\]

The hypothesis that both bases generate all units must actually be
proved. It is satisfied for native bases 3 and 5 modulo every `7^e`
and every `17^e`: check the orders at the prime, and check
`b^(p-1)!=1 mod p^2`, then use elementary binomial lifting.
The resulting constants are `43/36` and `273/256`, respectively.
These valid but weaker bounds are superseded for full unit supports by
the exact factor-one theorem and quotient lifting in
`FULL_UNIT_FACTOR_ONE.md`. The general flatness criterion remains useful
for other actual supports, including the quadratic-residue family.
None of these optional refinements is used in the frozen main cap.
