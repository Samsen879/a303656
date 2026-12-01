# A complete mixed-conductor tail from global prime packing

## Quantified conclusion

For every integer `z >= 3^99`, put `q_z=lcm(1,...,z)` and `L=log z`.
For an integer `d>=1`, remove its 3-power and set
`k3(d)=ord_(d/3^v3(d))(3)`, with `ord_1(3)=1`. Define

    B_pack(z) = [231/200 + 251/(20L)]/sqrt(z) +219/(500zL).

The final finite stopping gate uses the stronger function

    B_final(z) = [227/200 + 547/(100L)]/sqrt(z)
                +427/(1000zL)+5*3^40/(4z).            (0)

Every R/G/C bound below is valid with B_final in place of B_pack. The
additional proofs are in Sections 6 and 7; they retain every small-prime
deep power and certify the finer cyclotomic logarithm by a separate exact
standard-library verifier.

The following are rigorous bounds for complete positive divisor sums:

    R(q_z) := sum_(d not dividing q_z) 1/[d k3(d)]
       < 3 B_pack(z)+246/(25z) <4/sqrt(z),

    G(q_z) := sum_(d not dividing q_z) w(d)/[d k3(d)]
       < (9/2) B_pack(z)+1353/(50z) <6/sqrt(z),

    C(q_z) := [4 sum_(d odd, d not dividing q_z) 1/[d k3(d)]
              +24 sum_(4|d, d not dividing q_z) 1/[d k3(d)]]/pi^2
       < [24 B_pack(z)+3936/(25z)]/pi^2 <16/[5 sqrt(z)].

Here `w(d)=1` for odd d, `0` for `d=2 mod4`, and `4` for `4|d`.
Every mixed conductor and every prime power is included. The primitive
Gaussian energy omitted by q_z is at most G(q_z), since its primitive
energy E_d is at most d/k3(d). The quantity C is the positive coefficient
budget for the established actual shifted-correlation formula. Its use
in a finite integer window still requires the separate period, lattice,
shifted-correlation remainder, and finite-window normalization budgets.

These statements do not prove a Boolean covariance estimate, a pointwise
representation theorem, or an effective integer exception bound alone.
The reference modulus has `log q_z < 1.03883 z` by Rosser--Schoenfeld.

## 1. Whole-cofactor lemma

For odd m coprime to 3, write k(m)=ord_m(3). The preceding independently
audited note PRIME_LCM_MIXED_TAIL.md proves, for every real t,

    F(t) = sum_((m,6)=1, k(m)<=t) 1/m =1,     1<=t<3,
    F(t) < (6/5) log t +2/5,                 t>=3.

Its proof uses the uniform Rosser--Schoenfeld Theorem 15 bound for n/phi(n),
not an independence assertion. Define

    I(K)=sum_((m,6)=1) 1/[m max(K,k(m))]
        = integral_K^infinity F(t)/t^2 dt.

Then `I(1)<41/25` and `I(K)<[(6/5)log K+8/5]/K` for K>=3. In particular
`I(k(p))<1` for every prime p>=5.

For any q divisible by 6 and any prime p>=5, writing an omitted odd
integer as `p^nu m`, with `nu>v_p(q)` and `(p,m)=1`, gives

    k(p^nu m)=lcm(k(p^nu),k(m)) >=max(k(p),k(m)).

Sum over nu and then extend the positive cofactor sum to every (m,6)=1.
The complete odd omitted sum is therefore bounded by

    B_q = sum_(p>=5) I(k(p))/[(p-1)p^v_p(q)].             (1)

Multiple counting is permitted because every term is nonnegative. All
remaining prime factors of m are retained inside I; they are never
replaced by an independent Euler product of omitted single-prime tails.

## 2. A single order budget for the whole half-line of primes

Let h>=100 be an integer. Since every `3^j-1` divides the product of the
cyclotomic values `Phi_r(3)` for r<=h, and

    log Phi_r(3) <= phi(r) log3 +3/4,

we have

    log lcm(3^j-1: 1<=j<=h) <= log3 sum_(r<=h)phi(r)+3h/4.

The correction 3/4 follows from
`sum_(j>=1) 1/(3^j-1) <= (3/2)sum_(j>=1)3^-j=3/4` in the Möbius formula.
The exact verifier sieves phi up to 40000 and proves
`sum_(r<=h)phi(r)<(31/100)h^2` for 100<=h<=40000; its worst ratio is
3676/11881 at h=109. For h>=40000, the elementary Möbius identity gives

    sum_(r<=h)phi(r)
      <=(3/pi^2)h^2+h log h+(3/2)h+1/2 <(61/200)h^2.

For completeness, the first inequality follows from
`2 sum phi-1=sum_(r<=h)mu(r)floor(h/r)^2`,
`|floor(x)^2-x^2|<=2x`, and `sum_(r>h)r^-2<=1/h`.
The final gate follows at h=40000 from pi>3.14 and log40000<11;
all remainder ratios decrease afterwards. Thus for every h>=100,

    log lcm(3^j-1:j<=h) <(7/20)h^2.                    (2)

Fix real t>=1 and y>=z. Write

    M_t(y)=sum_(z<p<=y, k(p)<=t) log p.

Because z>=3^99, every p>z has k(p)>=100. Thus M_t=0 for t<100. For
t>=100 apply (2) with h=floor(t) to all these distinct primes at once.
Rosser--Schoenfeld Theorem 9 and the table in Theorem 10 give
`theta(y)<1.01624y` for y>0 and `theta(z)>.980z` for z>=7481. Hence, with

    A=7/20, c=51/50, ell=49/50,

    M_t(y) <=min(A t^2, c y-ell z).                    (3)

The crucial change from a dyadic prime split is that the budget A t^2
is spent once over the whole half-line p>z.

## 3. Exact packing integral

Let K>=0 and delta=c-ell. Direct integration gives

    integral_z^infinity min(K,c y-ell z)/y^2 dy =h(K/z),

where `h(u)=u` for 0<=u<=delta, and
`h(u)=c log((u+ell)/c)+delta` for u>=delta. In both ranges

    h(u)<=c log(1+u/ell).                              (4)

For u<=delta compare derivatives c/(ell+u)>=1. For u>=delta the
difference is `c log(c/ell)-delta>=0`, from log x>=1-1/x.
The prime set for fixed t is finite, so Abel summation has zero boundary
at infinity. Using log p>=L and p/(p-1)<=z/(z-1), (3)-(4) imply

    W_z(t):=sum_(p>z,k(p)<=t)1/(p-1)
      <=[z/(z-1)] c/L *log(1+A t^2/(ell z)).           (5)

Tonelli now yields the actual complete-cofactor large-prime budget

    sum_(p>z) I(k(p))/(p-1)
      =integral_1^infinity F(t)W_z(t)/t^2 dt.           (6)

There is no prime-wise independence in either (5) or (6).

## 4. Two elementary integrals and the lower-end correction

Put a=6/5, b=2/5 and D=A/(ell z)=5/(14z). Since W_z(t)=0 below 100,
the integrand in (6) can use `a log t+b` everywhere it is nonzero.
Integration by parts gives

    integral_0^infinity log(1+x^2)/x^2 dx =pi,
    integral_0^infinity log x log(1+x^2)/x^2 dx =pi.

For the second identity the additional integral
`2 integral_0^infinity log x/(1+x^2) dx` is zero under x ->1/x.
After substituting x=sqrt(D)t,

    integral_0^infinity (a log t+b)log(1+D t^2)/t^2 dt
      =pi sqrt(D)[(a/2)log(1/D)+a+b].

Extending the lower integration endpoint to zero introduces a negative
part only for t<exp(-b/a). Pay it in the upper bound using
`log(1+D t^2)<=D t^2`:

    negative magnitude <=a D exp(-b/a)<aD.

Consequently the large-prime budget in (6) is strictly less than

    [z/(z-1)] c/L *{pi sqrt(D)[(a/2)log(1/D)+a+b]+aD}. (7)

This lower-end payment is required; simply extending a signed majorant
to zero without it would have the wrong direction.

## 5. All small-prime deep powers and all 2/3 powers

For q_z, the p<=z part of (1) is the already audited deep-power bound

    sum_(5<=p<=z) I(k(p))/[(p-1)p^floor(log_p z)]
      <33/[4 sqrt(z)L].                               (8)

It follows by splitting p at sqrt(z), using I(k(p))<1 and the uniform
prime bound pi(x)<(63/50)x/log x. The coefficient is
`(63/50)(5/2+4*200/199)<33/4`; no assertion about orders of p^nu is used.

In (7), use pi<22/7, sqrt(5/14)<3/5 and log(14/5)<21/20. A slightly
sharper, still rational, version than the theorem's B_pack is

    B_exact(z) = [z/(z-1)]{
       [5049/4375+375309/(87500L)]/sqrt(z)+153/(350zL)}
       +33/[4 sqrt(z)L].                              (9)

Since z>=3^99>1000001, z/(z-1)<1000001/1000000. The exact scalar gates
in the verifier prove B_exact<B_pack. Restoring arbitrary 2-adic and
3-adic powers in the positive union (1), using I(1)<41/25 and
`2^-v2(q_z)<2/z`, `3^-v3(q_z)<3/z`, gives precisely the three quantified
conclusions at the start of this note. Their complete geometric sums
are detailed in PRIME_LCM_MIXED_TAIL.md.

## Verification and status

Run `python verify_packed_prime_tail.py` (standard library). It verifies
the complete small phi range, all analytic endpoint gates, every rounded
constant in B_pack, and the convenient final R/G/C constants. The two
finite norm controls in verify_prime_lcm_tail.py separately verify the
Gaussian normalization and expose false multiplication of shared-label
prime collisions. Neither finite test substitutes for the infinite
positive-union and packing proofs above.

The full argument, including the global packing integral and the signed
lower-end payment, was independently audited before this note was frozen.

## 6. Refined deep-power budget used in the final stopping arithmetic

Let P=3^40. For every prime p>P, k(p)>=41. The function
`[(6/5)log K+8/5]/K` decreases for K>=3, and log41<15/4, so

    I(k(p)) < [(6/5)(15/4)+8/5]/41=61/410<3/20.

Apply this factor to the complete deep-power estimate (8), restricted to
p>P; extending its positive coefficient sum back to all p only increases
the bound. For the remaining primes 5<=p<=P, the exact prime-power cutoff
implies

    1/[(p-1)p^floor(log_p z)] <p/[z(p-1)]<=5/(4z).

Here I(k(p))<1 remains valid, and the number of such primes is at most P.
Hence the entire deep-power budget, with no hypothesis on lifting orders,
is bounded by

    99/[80 sqrt(z)L]+5*3^40/(4z).                     (10)

Combining this with the same packing bound (7), and using the exact scalar
gate

    (1000001/1000000)*(375309/87500)+99/80 <277/50,

gives the intermediate function

    B_deep(z)=[231/200+277/(50L)]/sqrt(z)
               +219/(500zL)+5*3^40/(4z).

The constant 3^40 is fixed; it is not an omitted or
uncontrolled tail. At the effective z values the term 5*3^40/(4z) is paid
explicitly as a positive rational number.

## 7. Final certified cyclotomic constant A=341/1000

Let `M(n)=sum_(j<=n) mu(j)` be the Mertens prefix, and
`b_j=-log(1-3^-j)>0`. Möbius inversion gives the exact identity

    log product_(d<=h) Phi_d(3)
      =log3 sum_(d<=h)phi(d)-sum_(j<=h)b_j M(floor(h/j)).

Root's exact gate and verify_cyclotomic_log_gate_independent.py independently
enclose the first 20 b_j on a 10^-6 rational grid, retaining the sign of
each Mertens prefix. The remaining absolute error is less than

    h sum_(j>20)b_j/j < h/(2*3^20).

The final inequality uses `b_j<=3^-j/(1-3^-j)` and
`j(1-3^-j)>1`. Exact sieves of phi and mu, exact logarithm enclosures, and
outward integer rounding verify

    log product_(d<=h) Phi_d(3) <(341/1000)h^2,
                                  100<=h<=40000.

The worst certified ratio occurs at h=109. For h>=40000 the preceding
coarse phi-sum bound gives `(61/200)(11/10)+3/(4h)<.34<.341`.
Thus (2), and hence the global packing proof, can use A=341/1000 for
every h>=100. The domain z>=3^99 is unchanged.

Now `D=341/(980z)`, `sqrt(341/980)<59/100`, and
`log(980/341)<53/50`. With the same c=51/50, pi<22/7, and
`z/(z-1)<1000001/1000000`, exact rational arithmetic gives

    leading coefficient <227/200,
    logarithmic coefficient, including 99/80 from (10), <547/100,
    final 1/(zL) coefficient <427/1000.

This proves B_final in (0), which is the version selected by the final
finite stopping program. Both the complete cyclotomic-log gate and these
scalar margins have been independently rerun. The optional stronger
constant A=.34 holds from h>=110, but it is not used in the final gate.
