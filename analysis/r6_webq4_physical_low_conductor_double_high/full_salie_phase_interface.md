# Q4: exact full-conductor Salié interface for the genuine row remainder

This note proves a finite arithmetic identity. It preserves the original
modulo-216 phase and every shared prime power in `q` and the Brun divisor
`d`. It does not prove cancellation of the resulting endpoint sum.

## 1. Primitive rows are actual Gaussian generators, four to one

For a primitive integer row `v=(a,b)`, set `q=a²+b²`. Except for q=1,
both a and b are invertible modulo q, and

\[
 z=-ab^{-1}\pmod q,\qquad z^2\equiv-1\pmod q.
\]

Conversely, for any q>=1 and any such root z, the ideal

\[
 I_{q,z}=(q,i-z)\subset\mathbf Z[i]
\]

is the kernel of the surjection `Z[i] -> Z/q`, `i -> z`, and therefore has
index q. Euclideanity of the Gaussian norm makes this ideal principal,
say `(a+bi)`. Its generator has norm exactly q. It is primitive because
the ideal contains `i-z`, whose imaginary coefficient is 1; an ordinary
common divisor of a and b could not divide that coefficient. There are
exactly four generators of this norm, the Gaussian unit multiples.
For q=1, the unique root z=0 corresponds to the four units directly.

This proves actual integral lifting with the required norm. It is not
an inference from local solubility alone. In particular q has no inert
prime factor and has 2-adic valuation at most one.

For any content g|24 put k=24/g, choose `r=kz mod q`, `0<=r<q`, and set

\[
 c_0=(ar-bk)/q,\qquad d_0=(br+ak)/q.
\]

Both are integers, `ad0-bc0=k`, and `ac0+bd0=r`. The whole genuine row
family is

\[
 M_t=\begin{pmatrix}ga&gb\\c_0+at&d_0+bt\end{pmatrix},
 \qquad t\in\mathbf Z.
\]

Right multiplication by a quarter-turn sends the four inverse
representation coordinates to `(-v,u,-y,x)`. It preserves the two
original norms, parity, m, the phase, and every Brun divisor flag.
Consequently the exact matrix count is four times the count indexed by
q, z and t.

## 2. Remove only the forced dyadic content of the row phase

Write `e=v2(q) in {0,1}`, `Q=q/2^e` (odd), and `P=216d`. On every
genuine parity-admissible row, put

\[
 s=r+qt,\qquad k_0=k/2^e,\qquad u=s/2^e.
\]

For e=1, parity-admissibility forces k even, so these are integers.
The exact additive phase and the two exact norm identities are

\[
 \frac{hs}{Pq}=\frac{hu}{216dQ},                \tag{1}
\]
\[
 2^{2-e}Qm=u^2+(gQ-k_0)^2,
 \qquad 2^{2-e}Q(m+24)=u^2+(gQ+k_0)^2.         \tag{2}
\]

The necessary and sufficient inverse-coordinate parity conditions are:

* e=0: `g=k (mod 2)` and u even. For g|24 this permits g=2,4,6,12.
* e=1: k even and `u+k0=g (mod 2)`.

They follow by substituting
`c=(as-bk)/q`, `d=(bs+ak)/q` into `c=gb,d=ga (mod 2)`.
This formulation uses no choice of Gaussian generator.

## 3. The original 216 factor

Q is odd and has no factor 3. Define `N_{e,g,Q,alpha}` to be the set of
u modulo 216 satisfying the preceding parity condition and

\[
 \left[\frac{u^2+(gQ-k_0)^2}{2^{2-e}}\right]Q^{-1}
       \equiv\alpha\pmod{216},\qquad \alpha=73,181.          \tag{3}
\]

The bracket is an ordinary integer on the parity-admissible residues.
Replacing u by u+216 changes the bracket by a multiple of 216: for e=0
use u even, and for e=1 this is immediate. Thus (3) is a well-defined
finite local gate for the original integer m. Write

\[
 F_{e,g,Q,\alpha}(b)=\sum_{u_0\in N_{e,g,Q,\alpha}}e_{216}(bu_0),
 \qquad e_M(x)=\exp(2\pi i x/M).
\]

No phase average is taken. There is a separate factor for each alpha.

## 4. The full odd conductor, including every shared q,d prime

Let `L=dQ`. For every `tau mod d` with `tau²=1 mod d`, set

\[
 A_\tau=k_0+gQ\tau,\quad
 D_\tau=\gcd(A_\tau,L),\quad L_\tau=L/D_\tau.
\]

When d=1 the single residue tau=0 is used. Since
`gcd(k0,Q)=1`, `D_tau` divides d, is squarefree, has no prime factor in Q,
and is coprime to `L_tau`.

For a fixed tau, the branch of the actual condition `d|m(m+24)` is

\[
 u^2\equiv-A_\tau^2\pmod L.                  \tag{4}
\]

To check a shared prime explicitly, if `p^a || Q`, `p|d`, a>=1, then
the required modulus in (4) is `p^(a+1)`, not p or p^a. The two branches
are `u²=-(k0-gQ)²` and `u²=-(k0+gQ)²` modulo p^(a+1). Both bases are
p-adic units and their squares differ by `4gQk0`, of valuation exactly a.
The branches are disjoint, and the four roots are distinct.

For `p|d,p∤Q`, there are four roots unless one of `k0±gQ` vanishes
modulo p, in which case the zero root occurs once and there are three
roots. This collision is exactly what the factor `D_tau` records.

Different tau branches are disjoint at every prime of d, because they
encode m=0 and m=-24, and p never divides 24. Therefore (4) partitions
the actual divisibility gate, including its degenerate rows.

The roots in (4) can be parameterized without a false loss of conductor:

\[
 u=D_\tau x\pmod L,\qquad
 x=(A_\tau/D_\tau)z\pmod{L_\tau},\qquad
 z^2\equiv-1\pmod{L_\tau}.                   \tag{5}
\]

This deflation removes only the squarefree primes where the root is
literally zero. In particular it never removes a shared prime power
`p^(a+1)` from the q,d block.

## 5. Exact all-frequency identity

For the genuine row-residue set of the row-remainder note, define

\[
 \mathcal C_{g,q,d,\alpha}(h)=
 \sum_{z^2=-1\ (q)}\ \sum_{t_0\in A_{g,q,z}(d,\alpha)}
 e\!\left(\frac{h(r+qt_0)}{216dq}\right).     \tag{6}
\]

Define the complete root sum

\[
 R(a;n)=\sum_{z^2=-1\ (n)}e_n(az),\qquad R(a;1)=1.
\]

Then, for every integer h, including h=0,

\[
 \boxed{
 \mathcal C_{g,q,d,\alpha}(h)=
 F_{e,g,Q,\alpha}\!\left(hL^{-1}\bmod216\right)
 \sum_{\tau^2=1\ (d)}
 R\!\left(h216^{-1}\frac{A_\tau}{D_\tau};L_\tau\right).
 }                                                          \tag{7}
\]

Here `216^{-1}` is taken modulo L, then reduced modulo `L_tau`.
Every inverse is at its stated true modulus. Invalid parity cases have
both sides zero.

**Proof.** `(z,t0)` maps bijectively to u modulo `216dQ` satisfying
`u²+k0²=0 mod Q`. This follows from `u=k0 z (mod Q)` and the actual
Gaussian lifting established in section 1; q=2Q has a unique odd lift
of each root modulo Q. Apply (2), then partition by tau as in (4).
CRT gives

\[
 e_{216L}(hu)
   =e_{216}(hL^{-1}u)\,e_L(h216^{-1}u).
\]

The first factor sums over exactly (3). Substituting (5) in the second
factor gives the root sum in (7). This proves the identity, with no
assumption that d and q are coprime.

All sets in (7) are invariant under negation; the coefficients are real.
The exact sawtooth formula may therefore use the real part of (7)
without introducing a phase average.

## 6. Genuine Salié sums and exact frequency deflation

For an odd modulus n supported on split primes and `gcd(a,n)=1`, define

\[
 T(A,B;n)=\sum_{x\bmod n}^{*}\left(\frac{x}{n}\right)
                e_n(Ax+B\bar x).
\]

The elementary quadratic-Gauss identity is

\[
 T(A,B;n)=\sqrt n\left(\frac{B}{n}\right)
       \sum_{v^2=4AB\ (n)}e_n(v),\qquad (B,n)=1.             \tag{8}
\]

One proof inserts the congruence with additive characters and completes
the square. Terms whose quadratic coefficient is not a unit vanish
because the linear coefficient is one. The remaining quadratic Gauss
sums are `sqrt(n) (x|n)`, since n=1 mod4. This argument works for the
prime powers in (7), not only squarefree moduli.

In particular, writing `a/2` for a times the inverse of 2 modulo n,

\[
 R(a;n)=\frac{(a/2\mid n)}{\sqrt n}
                 T(a/2,-a/2;n),\qquad (a,n)=1.              \tag{9}
\]

If a is not coprime to n, put `b=gcd(a,n)` and `n'=n/b`. Hensel's
uniqueness for roots of -1 at split odd primes gives the exact identity

\[
 R(a;n)=2^{\omega(n)-\omega(n')}
                 R(a/b;n').                               \tag{10}
\]

The new frequency is coprime to its new modulus. The fully constant
root phase occurs precisely when n'=1, i.e. n divides a. Equations
(9)--(10) therefore expose rather than conceal every actual conductor.

The Salié arguments in (9) have opposite signs. This identifies an
exact Kloosterman-type interface; it does not supply an estimate for
the sum over q and h with the curved endpoint kernel. The ordinary
Weil bound for (9), after division by sqrt(n), gives only the trivial
root-count scale and does not pay the critical Boolean gate.

## 7. What remains analytic

For each q,g set

\[
 \Delta_Y=q(4Y+48-g^2q)-k^2,\quad
 \eta_Y=1_{\Delta_Y\ge0},\quad
 u_Y=\frac{\sqrt{\max(\Delta_Y,0)}}{216dq}.
\]

These endpoints depend only on q,g, not on z. Let

\[
 J_{d,\alpha}(Y)=
 \begin{cases}
 r(Y)r(Y+24)1_{d\mid Y(Y+24)},
       &Y\text{ is an integer with }Y\equiv\alpha\pmod{216},\\
 0,&\text{otherwise}.
 \end{cases}
\]

The actual signed row error of the companion row-decomposition note is
exactly

\[
\begin{split}
 E_{d,\alpha}(Z,H)
  ={}&\frac8\pi\lim_{T\to\infty}
   \sum_{g\mid24}\sum_{q\le(4(Z+H)+48)/g^2}
   \sum_{h=1}^{T}
   \frac{\eta_{Z+H}\sin(2\pi h u_{Z+H})
            -\eta_Z\sin(2\pi h u_Z)}{h}
       \mathcal C_{g,q,d,\alpha}(h)\\
 &+\frac12\big[J_{d,\alpha}(Z+H)-J_{d,\alpha}(Z)\big].       \tag{11}
\end{split}
\]

q with no root of -1 have zero coefficient. The factor **8/pi** includes
the four Gaussian units and the paired sine identity. Neither C nor F
is normalized by a modulus, and neither includes those four units.

Here is an exact endpoint check. With the convention `psi(n)=-1/2`,

\[
 \psi(x)=-\lim_{T\to\infty}\sum_{h=1}^{T}
                 \frac{\sin(2\pi hx)}{\pi h}
              -\tfrac12 1_{x\in\mathbf Z}.
\]

The pair `-psi(u-theta)-psi(u+theta)` therefore has Fourier coefficient
`2/pi` plus one half of each endpoint atom. A tangency could in principle
make the two atoms coincide. In the actual two native phases this never
occurs: s=0 implies q|k, so q is 1 or 2 because k has only prime factors
2 and 3 while q has no inert primes and no factor 4. Substituting the
original parity conditions gives actual tangent m only in `{1,8,25}`.
None belongs to phase 73 or 181 modulo 216. Thus the endpoint term in
(11) is exactly one half of the displayed original integer endpoint
weights. This retains upper inclusion and lower exclusion.

For each fixed X the g,q sums are finite, so the symmetric Fourier
limits may be taken after these finite sums. Equation (11) is an exact
identity, not an unproved interchange with an infinite q range.

After signed Brun summation, its endpoint term is

\[
 \tfrac12\big[r(Z+H)r(Z+H+24)w_v((Z+H)(Z+H+24))
       -r(Z)r(Z+24)w_v(Z(Z+24))\big]
\]

with each term included only if its endpoint is an integer in the
specified phase. It is `O_epsilon(X^epsilon)` uniformly in v: one has
`|w_v(N)|<=tau(N)` and, in the two native phases, `gcd(m,m+24)=1`, hence
`r(m)r(m+24)<=16 tau(m(m+24))`. This proves the endpoint payment rather
than discarding those atoms.

The unresolved analytic term is precisely the first line of (11),
summed with the actual signed Brun coefficients at a polynomial sieve
level. Neither the finite identity, the zero-frequency check, the Weil
bound for each individual Salié sum, nor an average over starts proves
the required one-sided every-window lower bound.

`verify_shared_phase.py` verifies the entire phase polynomial by exact
integer residue counters, so its equalities hold simultaneously for all
h. It independently reconstructs the four actual Gaussian generators
for each tested q. These are finite controls of the identity, not
evidence for a new asymptotic cancellation theorem.

## 8. The actual conductor-one root modes are payable

There is an additional exact simplification of the unresolved first line
of (11). It concerns nonzero Fourier frequencies whose **arithmetic root
phase** has become constant, and is distinct from the h=0 term.

For one branch put `n=L_tau=dQ/D_tau`. Since `A_tau/D_tau` and 216 are
units modulo n, the frequency in (7) is a unit times h. For n>1, the
root phase is constant on all roots of -1 if and only if n divides h:
the two roots z and -z already force `2hz=0 (mod n)`, and n and z are
odd and invertible respectively. Its constant value is then 1. For
n=1 the assertion uses the convention `R(a;1)=1`.

Define E_const to be the part of the real signed Fourier remainder in
(11), including the actual coefficients `rho(d)y0(d)`, obtained by
retaining h divisible by n in each branch. For all sufficiently large
v, every X>=100, every X/3<=Z<=X, every 0<H<=X, and either native phase,

\[
 |E_{\rm const}|\le
 27648\,\log v\,(1+\log M)^2
   \max_{1\le b\le576M^2+576}\tau(b),\qquad M=8X+48.       \tag{12}
\]

In particular, for every epsilon>0 this is `O_epsilon(X^epsilon)`
uniformly when `v_0<=v<=X^(1/4)`. No averaging of Z and no sign assumption
about the actual Brun weight is used.

**Proof of the Fourier payment.** Write h=n*l. The elementary symmetric
Fourier limit `sum_{l>=1} sin(2*pi*l*x)/l` exists for every real x and
has absolute value at most pi/2. Since the native set N is invariant
under negation, F is real; product-to-sum therefore gives, for every u,

\[
 \left|\lim_{K\to\infty}\sum_{\ell=1}^{K}
     \frac{\sin(2\pi n\ell u)F(n\ell L^{-1})}{\ell}\right|
       \le \frac\pi2 |N|.
\]

The coefficient 8/pi in (11) and the two endpoints consequently bound
this branch by `8|N| 2^omega(n)/n`. Each fixed X has only finitely many
g,q,d,tau, so taking these separate limits is legitimate.

For the remaining finite sum define `A_q=(gQ)^2-k0^2`. This integer is
nonzero: equality would force `g^2 Q=24/2^e`, whose 3-adic valuation
is odd, while the left side has even 3-adic valuation because 3 does
not divide Q. The exact local factorization is

\[
 \sum_{\tau^2=1\ (d)}\frac{2^{\omega(dQ/D_\tau)}}{dQ/D_\tau}
   =\frac{2^{\omega(Q)}}Q\prod_{p\mid d}c_p(Q,g),          \tag{13}
\]

where

\[
 c_p(Q,g)=
 \begin{cases}
 2/p,&p\mid Q,\\
 1+2/p,&p\nmid Q,\ p\mid A_q,\\
 4/p,&p\nmid Q A_q.
 \end{cases}
\]

Indeed, a shared prime p|Q has two tau choices, neither deflating p,
and raises the existing prime-power denominator by p. A prime outside
Q has two choices giving two roots each, except that if p|A_q one
choice has the single zero root and drops p from n. These are exactly
the three displayed factors; they include all shared prime powers.

Use `|rho(d)|<=1` and enlarge the finite d support to all squarefree
products of split primes at most v. For p|A_q,
`1+y0(p)(1+2/p)<2`; for all other p, the Euler factor is at most
`1+a_p`, with `a_p=4(p+1)/(p(2p-1))`. The exact inequality

\[
 (1+a_p)(1-2/p)
   =1-\frac{2p+8}{p^2(2p-1)}<1
\]

and the already established `prod_{p<=v, split}(1-2/p)>=1/log v`
for sufficiently large v show that

\[
 \sum_d |\rho(d)|y_0(d)\prod_{p\mid d}c_p(Q,g)
       \le 2^{\omega(|A_q|)}\log v
       \le \tau(|A_q|)\log v.                             \tag{14}
\]

Finally |N|<=216, there are eight possible g and two possible e, and
`2^omega(Q)<=tau(Q)`. Since `|A_q|<=576M^2+576` and
`sum_{Q<=M} tau(Q)/Q<=(1+log M)^2`, (12) follows. The standard divisor
bound, with its exponent reduced before absorbing the logarithms,
proves the stated `O_epsilon(X^epsilon)` consequence.

### 8.1 Every bounded effective root conductor is payable

The same argument pays a larger, exactly defined block. For any real
B>=1, let E_<=B retain, in every branch of the true Fourier sum, just
the frequencies whose effective root conductor is

\[
 c=\frac n{\gcd(h,n)}\le B.
\]

Then the right side of (12), multiplied by B^2, bounds |E_<=B|. Keeping
the original Brun support before enlarging its absolute Euler product
gives the stronger result: for every epsilon>0,

\[
 E_{\le B}=O_\epsilon(B X^\epsilon).                         \tag{12a}
\]

uniformly in B>=1, `v_0<=v<=X^(1/4)`, either phase, and every original
window `X/3<=Z<=X`, `0<H<=X`. The same estimate, with the same constant,
holds for every finite Fourier cutoff T>=1 before taking the limit.

To verify this assertion write `h=(n/c)l`, `(l,c)=1`, and let gamma be
the unit modulo n multiplying h in the root frequency. Equation (10)
gives exactly

\[
 R(\gamma h;n)=2^{\omega(n)-\omega(c)}R(\gamma\ell;c).
\]

The elementary unit-frequency Fourier series satisfies

\[
 \begin{split}
 S_c(x)&=\lim_{K\to\infty}\sum_{\substack{1\le\ell\le K\\(\ell,c)=1}}
           \frac{\sin(2\pi\ell x)}\ell\\
 &=\sum_{a\mid c}\frac{\mu(a)}a
       \lim_{K\to\infty}\sum_{j\le K/a}
           \frac{\sin(2\pi a jx)}j,
 \qquad |S_c(x)|\le\frac\pi2\sum_{a\mid c}\frac1a.
 \end{split}
\]

Expand F and R into their native residues and roots. Their product is
real because both sets are closed under negation; pair the exponential
phases into cosines before applying product-to-sum. This point matters:
one does not separately bound a complex harmonic series at a jump.
There are |N|*2^omega(c) terms. Including the true 8/pi coefficient and
both endpoints gives the bound

\[
 8|N|\,\frac{2^{\omega(n)}}n\,c\sum_{a\mid c}\frac1a
   =8|N|\,\frac{2^{\omega(n)}}n\,\sigma(c)
\]

for this exact effective conductor c. Here sigma(c) is the ordinary
sum of divisors. Summing only the allowed divisors of n is bounded by

\[
 \sum_{\substack{c\mid n\\c\le B}}\sigma(c)
 \le\sum_{c\le B}\sigma(c)
 =\sum_{a\le B}a\left\lfloor B/a\right\rfloor\le B^2.
\]

The remaining q,d,tau sum is exactly the one in (13)-(14), proving
the preliminary B^2 bound without any new spectral estimate.

For the sharper bound retain that c divides the original n. Then

\[
 \sum_{\substack{c\mid n\\c\le B}}\sigma(c)
   \le B\tau(n)\sigma_{-1}(n)\le B\tau(n)^2.
\]

On the original Brun support, before any enlargement, one has
`n<=dQ<=v^29(8X+48)=O(X^(33/4))`. For each fixed epsilon>0 the ordinary
divisor bound therefore bounds `tau(n)^2` uniformly by a constant
times a sufficiently small power of X. Pull this factor outside the
original finite sum, and only then enlarge the remaining d support as
in (14). The divisor bound for A_q and the logarithms in (12) can be
absorbed into the rest of epsilon. This proves (12a). Enlarging first
and asserting a polynomial bound for all new n would be invalid; the
stated order is part of the proof.

For completeness the finite-cutoff estimate does not use the pi/2
limit bound. One has uniformly in K and real theta

\[
 \left|\sum_{j\le K}\frac{\sin(j\theta)}j\right|<5.
\]

Reduce theta modulo 2pi and by reflection to [0,pi]. If theta=0 the
sum is zero. Otherwise put m=floor(1/theta). The first min(m,K) terms
have total absolute value at most 1. The geometric-sum bound and
partial summation bound the remaining terms by
`1/((m+1)sin(theta/2))<=pi`, because `(m+1)theta>1` and
`sin(theta/2)>=theta/pi`. Inserting this bound in the finite Mobius
identity gives `5 sigma_-1(c)` in place of `pi sigma_-1(c)/2`.
The double-endpoint contribution is consequently less than
`32|N| 2^omega(n) sigma(c)/n`, uniformly in T. The same divisor and
Euler bounds prove the asserted finite-cutoff version of (12a).

Consequently, at H=C X^(2/3), every fixed 0<=kappa<2/3 gives
`E_<=X^kappa=o_C(H/log v)` uniformly in the same quantifiers. Choose
epsilon<2/3-kappa in (12a). The endpoint atoms have already been
paid by the preceding section.

Thus a sharper exact formulation of the missing gate can retain only
the modes with

\[
 n/\gcd(h,n)>X^\kappa,\qquad 0\le\kappa<2/3.              \tag{15}
\]

Both these low effective conductor modes and the literal endpoint
atoms have now been paid uniformly. The remaining modes still require
the real signed, paired, every-window estimate. No claim about their
sign or their required cancellation follows from (12a).

For example, fixing kappa=3/5, a lower bound
`E_>X^(3/5)>=-H/(28 log v)` for every original window and each phase
would imply the companion note's full gate
`E>=-H/(27 log v)` for all sufficiently large X. This leaves fixed
slack for the two terms just paid; it is a sufficient unproved
high-conductor gate with the same window and Boolean quantifiers.

### 8.2 Final form: an elementary logarithmic bound

The sharper version avoids the maximum-divisor bound altogether.
There are absolute constants K and v0 such that, for every X>=100,
`v0<=v<=X^(1/4)`, B>=1, T>=1, either alpha=73 or 181, and every
`X/3<=Z<=X`, `0<H<=X`,

\[
 \sum_{g,q}|E^{g,q}_{\le B}(T)|
       \le K B\,[\log(2X)]^{19}.                           \tag{17}
\]

Here T is any finite positive-frequency Fourier cutoff and each
`E^{g,q}` retains the actual signed Brun coefficients, all Gaussian
roots and units at that g,q, and the paired original endpoints.
The absolute value of their total is consequently bounded as well.
The same bound holds for their convergent limits as T tends to infinity.
This is the main low-effective-conductor payment theorem; (12a) is a
coarser consequence and an independent shorter route to power cutoffs.

Keep the stronger divisor estimate already available in the proof,

\[
 \sum_{\substack{c\mid n\\c\le B}}\sigma(c)
       \le B\tau(n)\sigma_{-1}(n),
\]

instead of replacing sigma_-1(n) by tau(n). After the uniform finite
sine-sum bound, the required absolute branch mass is a constant times

\[
 B\frac{2^{\omega(n)}\tau(n)\sigma_{-1}(n)}n.
\]

For fixed Q,g, summing this mass over the two tau choices at each
prime divides out the base factor
`2^omega(Q) tau(Q) sigma_-1(Q)/Q`. The exact new local factors are

\[
 b_p(Q,g)=
 \begin{cases}
 \displaystyle\frac2p\frac{a+2}{a+1}
    \frac{\sigma_{-1}(p^{a+1})}{\sigma_{-1}(p^a)},
       &p^a\Vert Q,\ a\ge1,\\[4pt]
 \displaystyle1+\frac{4(p+1)}{p^2},&p\nmid Q,\ p\mid A_q,\\[4pt]
 \displaystyle\frac{8(p+1)}{p^2},&p\nmid Q A_q.
 \end{cases}                                             \tag{18}
\]

The shared-prime factor is at most `3(p+1)/p^2`, hence no greater than
the generic factor. For the generic factor, direct multiplication
gives

\[
 \left(1+y_0(p)\frac{8(p+1)}{p^2}\right)(1-2/p)^2\le1.
\]

After positive denominators are cleared, the difference is
`p^3+7p^2-8p-8>0` for p>=5. At an exceptional prime the Euler factor
is less than 2 for every split p>=13, while at p=5 it is exactly
173/75. Consequently, with `V(v)=prod_{p<=v, split}(1-2/p)`,

\[
 \begin{split}
 \sum_d|\rho(d)|y_0(d)\prod_{p\mid d}b_p(Q,g)
  &\le\frac{173}{150}\,2^{\omega(|A_q|)} V(v)^{-2}\\
  &\le\frac{173}{150}\,\tau(|A_q|)(\log v)^2              \tag{19}
 \end{split}
\]

for v>=v0. The support may be enlarged to all squarefree products of
the split primes up to v in this argument; no bound for an enlarged
modulus n is being asserted or needed.

Write `L_-(Q)=gQ-k0` and `L_+(Q)=gQ+k0`. They are nonzero on the
admissible Q set, by the 3-adic argument for A_q above, and
`tau(|A_q|)<=tau(|L_-(Q)|)tau(L_+(Q))`. Also
`2^omega(Q)<=tau(Q)` and `sigma_-1(Q)<=1+log M`. Thus the remaining
q sum is bounded, up to this last logarithm, by

\[
 \sum_{Q\le M}\frac{
       \tau(Q)^2\tau(|gQ-k_0|)\tau(gQ+k_0)}Q.             \tag{20}
\]

The sum may be enlarged to all positive Q except any single value
where gQ-k0=0. That value is absent from the original admissible set.
Holder with exponents (2,4,4) bounds (20) using fourth divisor moments
with weight 1/Q. The elementary pointwise inequality
`tau(n)^4<=d_16(n)` gives

\[
 \sum_{n\le M}\frac{\tau(n)^4}n
        \le(1+\log M)^{16}.                              \tag{21}
\]

For clarity, the prime-power inequality behind it is
`(a+1)^4<=binom(a+15,15)`: the ratio of the right side to the left
starts at 1 and is nondecreasing, since its successive-ratio numerator
minus denominator equals `11a^3+27a^2+17a>=0`.

The same bound, up to an absolute constant, holds for each shifted
linear fourth moment `sum tau(|gQ+-k0|)^4/Q`. When
`Q>=2k0/g`, the nonzero linear value has size between `gQ/2` and
`3gQ/2`, so changing variables and enlarging to all integers reduces
it to (21) with upper limit gM+k0. The smaller positive Q form an
absolute finite set (g,k0 come from the fixed determinant 24); omit
the possible zero value. Thus Holder gives `O(log(2M)^16)` in (20).
The factor sigma_-1(Q) costs one additional logarithm and (19) costs
two. Since M=8X+48, this proves the exponent 19 in (17). All estimates
first take absolute values inside the fixed g,q block and then sum the
resulting nonnegative bounds. They therefore prove the displayed L1
form, not only the absolute value of the aggregate sum. The same proof
also applies to any selected subset of the g,q blocks.

For the original critical windows fix any C>0 and let

\[
 H=CX^{2/3},\qquad B_X=\frac H{[\log(2X)]^{21}}.           \tag{22}
\]

For sufficiently large X, B_X>=1 and (17) gives
`E_<=B_X=O(H/log(2X)^2)=o(H/log v)` uniformly for every original
start and each phase. The literal endpoint atoms are also negligible.
Therefore a sufficient remaining gate, with fixed slack, is precisely

\[
 E_{>B_X,\alpha}(Z,H)\ge-\frac H{28\log v}                 \tag{23}
\]

for every sufficiently large X, every Z in [X/3,X], both native
phases separately, and v=X^eta for any fixed 0<eta<=1/4.
The exact definition of the left side is the Fourier expression (11)
with the restriction `n/gcd(h,n)>B_X` inside each genuine CRT branch,
followed by its convergent Fourier limit. It is not an average in Z,
an unsigned spectral norm, or an R2 count in place of the Boolean
conversion. Establishing (23) remains open in this work.

## 9. The native phase translation keeps the odd frequencies

The actual native residue sets in (3) satisfy the exact identity
`N_181=N_73+108 (mod216)`. In the q odd case, the phase condition forces
u divisible by 4; in the q even case it forces u odd. Substitution in
(2) shows that replacing u by u+108 in the native residue condition
preserves its parity condition and increases m by 108 modulo 216.
In the full CRT lift the corresponding shift is 108L modulo 216L,
which also preserves the separate modulus-L data. Therefore

\[
 F_{181}(h)=(-1)^h F_{73}(h),\qquad
 \mathcal C_{g,q,d,181}(h)=(-1)^h
                  \mathcal C_{g,q,d,73}(h).                \tag{16}
\]

The second formula uses that L is odd, so its inverse modulo 216 is
odd. The two phases have exactly equal continuous row contributions,
not merely equal limiting main terms. Their nonzero Fourier errors
split into a common even-frequency part and opposite odd-frequency
parts, with their separate endpoint atoms retained.

In particular a lower bound for the sum of the two phases controls
only the common part. If `E_even=(E_73+E_181)/2` and
`E_odd=(E_73-E_181)/2`, requiring `E_alpha>=-A` for both phases is
exactly the condition `E_even-|E_odd|>=-A`. Dropping the odd part would
change the required quantifiers.

## 10. A completely finite form of the remaining high-conductor gate

No Fourier truncation theorem is needed to define or independently check
the remaining arithmetic object. For each original branch and each
c|n, put `r(c)=2^omega(c)` and, for u0 in N and z^2=-1 modulo c, let
v0 be the unique residue modulo 216c with

\[
 v_0\equiv D^{-1}u_0\pmod{216},\qquad
 v_0\equiv(A/D)z\pmod c.
\]

All inverses here exist. In particular D is supported on split primes,
and `gcd(A/D,c)=1`. Let psi0 be the centered sawtooth with value zero
at integers, as in the finite verifier. The exact cumulative effective
conductor contribution is

\[
 \begin{split}
 \mathcal K_{g,q,d,\tau,c,\alpha}(Y)
 ={}&-8\,\eta_Y\frac c n\frac{r(n)}{r(c)}
 \sum_{u_0\in N}\sum_{z^2=-1\ (c)}\sum_{a\mid c}\frac{\mu(a)}a\\
 &\hspace{8mm}\cdot\psi_0\left(
   \frac{a}{216c}\left[\frac{\sqrt{\max(\Delta_Y,0)}}{2^eD}+v_0\right]
                        \right).                         \tag{24}
 \end{split}
\]

Indeed the finite native and root phase in the preceding proof has
common denominator 216c; its numerator has exactly these two CRT
residues. The Mobius identity for S_c then gives (24). All sums in
(24), and all sums over g,q,d,tau,c at fixed X and v, are finite.

The left side of the remaining gate (23) equals

\[
 \sum_d\rho(d)y_0(d)\sum_{g,q}\sum_{\tau^2=1\ (d)}
  \sum_{\substack{c\mid n\\c>B_X}}
  [\mathcal K_{g,q,d,\tau,c,\alpha}(Z+H)
       -\mathcal K_{g,q,d,\tau,c,\alpha}(Z)].              \tag{25}
\]

The endpoint atoms are added separately as in (11); they have already
been bounded. Thus (25) is also an exact finite, unambiguous formulation
of the missing one-sided theorem with both physical endpoints retained.

### Why a new H/c factor has not been proved

For c>1 the unit-frequency function
`S_c(x)=-pi sum_{a|c} mu(a)psi0(ax)/a` is a step function: its
derivative away from jumps is `-pi sum_{a|c}mu(a)=0`. If r is a
squarefree divisor of the radical of c, the jump at b/r with
gcd(b,r)=1 is exactly

\[
 \pi\frac{\mu(r)}r\prod_{\substack{p\mid c\\p\nmid r}}(1-1/p).
                                                               \tag{26}
\]

For example, c=5p with an arbitrarily large split prime p has a
negative jump tending to -pi/5 at x=1/5. Large effective conductor
alone therefore does not give a uniform Lipschitz estimate for this
raw unit-frequency function. Differentiating the paired endpoints
while ignoring these jumps cannot justify an extra H/c factor.

The true native/root sums and the signed Brun coefficients may create
additional cancellations between these jumps. This note has not proved
the required cancellation. Equation (26) is a check on that proposed
analytic step, not a counterexample to (23) or to Boolean density.

### Independent literal controls

Run `python verify_effective_conductor.py`. One engine
uses actual primitive Gaussian vectors, Bezout second rows, inverse
integer representations, and exact interval floors. The other uses
(24) and its full CRT branches. With Fraction arithmetic they agree at
54 physical endpoints and 54 paired windows. The controls include
proper divisors c, shared p^2 and p^3 conductors, literal zero-root
deflation D>1, and 18 positive and 18 negative endpoint-atom differences.

The half-period windows use exactly C=1 and X=H^(3/2); the code checks
`Z^2<=H^3<=9Z^2`, which is the exact original start range. The full
period controls use C=2. For q=26,g=1,d=65 the same C=1 window has
Z=525875242636619014381074001 and H=820852544927434500. Its actual
restricted row count is 184 in phase 73 and 200 in phase 181, while
the row continuum is 192 in each. The oscillatory and atom differences
are respectively (-4,-4) and (+4,+4). Both endpoints are literal
two-square pairs with the original difference 24. These are positive
and negative controls of the exact arithmetic decomposition, not counts
of the entire Q4 window and not counterexamples to the aggregate gate.

## 11. A genuine high-conductor component cannot uniformly gain H/c

The preceding failed Lipschitz step has a countercontrol inside the
actual native arithmetic, including the fixed critical scale C=1.
This is a statement about one fully specified component, not the sum
in (23).

**Proposition.** For every fixed C>0, each alpha=73 or 181, and every
constant K0>0,
there are arbitrarily large real X, starts Z in [X/3,X], H=CX^(2/3),
and genuine components with g=2, d=1, q=c=5^a, such that c>H and

\[
 \mathcal K_{g,q,1,0,q,\alpha}(Z+H)
    -\mathcal K_{g,q,1,0,q,\alpha}(Z)
       =-\frac85<-K_0\frac Hc.                            \tag{27}
\]

These components are present in the original Brun sum because
rho(1)y0(1)=1. In particular they lie above the effective-conductor
cutoff in (22), and eventually above any fixed row cutoff
X^(2/3-delta) with delta>0. The proposition does not give the sign of
the total double-high block after summing the other q,d,c components.

**Proof.** Restrict a to a=1 modulo 18, so q=5^a=5 modulo 216.
The actual Gaussian primitive vectors of norm q exist: the generator
`(2+i)^a`, its conjugate, and their four units give the eight vectors.
For g=2, k=12, d=1, one has n=q and D=1. The native sets are exactly
`N_73={76,140}` and `N_181={32,184}` modulo 216. Since the inverse
of q modulo 216 is 173, their normalized phases are

\[
 \{\pm7/54\}\quad\hbox{and}\quad\{1/2\pm7/54\}.
\]

Choose coherent Hensel lifts z_a of one root of -1 modulo 5^a and put
`w_a=18^(-1)z_a (mod 5^a)`, `t_a=w_a/5^a` in [0,1). Thus
`324w_a^2+1=0 (mod 5^a)`, and the two root phases are +/-t_a. Writing
s_alpha=0 or 1/2 respectively, the actual four phases are

\[
 \Theta_a=\{s_\alpha\pm7/54\pm t_a\} \pmod1.
\]

The effective-conductor condition c=q is exactly 5 not dividing h.
Consequently the genuine cumulative component equals

\[
 \frac8\pi\sum_{\theta\in\Theta_a}S_5(u_Y+\theta),
 \qquad u_Y=\frac{\sqrt{\Delta_Y}}{216q}.                  \tag{28}
\]

Here S_5(x)=S_1(x)-S_1(5x)/5. Its jump at an integer is 4pi/5 and
at each other fifth is -pi/5. Between these jumps it is constant.

There are infinitely many a=1 modulo 18 for which t_a is a fixed
positive distance from the rational grid `(1/270)Z`. To prove this,
put L=5^18 and choose `epsilon0=1/(4*270*(L+1))`. Suppose instead
that all sufficiently large such a admit
`t_a=m_a/270+e_a`, `|e_a|<=epsilon0`. Coherent Hensel lifting gives
`t_(a+18)=(t_a+j_a)/L` for an integer j_a. The quantity
`L*m_(a+18)/270-m_a/270-j_a` is a multiple of 1/270 whose absolute
value is less than 1/270, so it is zero. Hence `e_(a+18)=e_a/L`.
The integer

\[
 A=270w_a-m_a5^a
\]

is then constant for all sufficiently large a in this progression.
But `324A^2+270^2` is a positive fixed integer divisible by 5^a for
all those a, a contradiction. This proves the asserted infinite
subsequence with distance greater than epsilon0.

On this subsequence choose one theta in Theta_a and a negative jump
`u_*=1+{1/5-theta}` in [1,2). All other jump locations of (28) are
separated from u_* by a fixed positive amount. Indeed, differences
involving the opposite root have the form `2t_a` or
`2t_a+-14/54`, modulo fifths, whose collision set is contained in
the grid just excluded; the same-root native difference 14/54 is
also separated from every fifth.

The exact inverse radius relation for this actual row is

\[
 Y(u)=q-12+36/q+11664q u^2.
\]

Set X=Y(u_*), H=CX^(2/3), and Z=X-H/2. Then X is comparable with q,
Z belongs to [X/3,X] for sufficiently large q, and the two u-endpoints
differ from u_* by O_C(q^(-1/3)). They eventually cross just the chosen
negative jump and no other jump of (28). Their exact component
difference is `(8/pi)(-pi/5)=-8/5`. Since H/c=O_C(q^(-1/3)) tends to
zero, (27) follows for every fixed K0. The common shift s_alpha does
not change the separation argument, so it proves the assertion for
each original phase separately.

The standard-library replay `verify_high_conductor_jump.py` checks
a=19 and 37. It independently scans the literal eight Gaussian
vectors and their true inverse integer representations to verify
the phase multiset (each of the four phases occurs four times).
The paired jump calculation uses exact rational sawtooths, and the
critical-window radius bounds use integer powers. For a=19 and
alpha=73 one certificate is

\[
 q=c=19073486328125,\quad
 X=1254501816087939197/5,\quad H=X^{2/3},\quad Z=X-H/2.
\]

The component is exactly -8/5 and c>H. This is a negative control
against a universal per-component H/c gain. It remains fully
compatible with a successful signed estimate after the necessary
arithmetic components are combined.
